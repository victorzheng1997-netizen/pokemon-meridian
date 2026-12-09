"""Seed a disposable save and drive native field inputs in headless mGBA."""
import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import re
import struct

from common import (DEFAULT_RUNNER, SAVE, Format, Game, add_build_arguments, emulator,
                    load_pair, output_dir, require)
from save_lock import probe, read_maps, save_geometry

KEYS = {"a": 1, "b": 2, "select": 4, "start": 8, "right": 16, "left": 32,
        "up": 64, "down": 128, "r": 256, "l": 512}
DIRECTIONS = ("up", "down", "left", "right")


def map_id(fmt, name):
    for location, (label, _) in fmt.maps.items():
        if name == label:
            return location
    raise ValueError(f"Unknown map {name}")


def flag_storage(fmt, flag):
    first = fmt.const.get("MERIDIAN_LENGTH_FLAGS_START")
    if first is not None and first <= flag <= fmt.const["MERIDIAN_LENGTH_FLAGS_END"]:
        offset, width = fmt.field("SaveBlock3", "meridianLengthFlags")
        index = (flag - first) // 8
        block = "SaveBlock3"
    elif (story := fmt.const.get("MERIDIAN_STORY_FLAGS_START")) is not None and story <= flag <= fmt.const["MERIDIAN_STORY_FLAGS_END"]:
        offset, width = fmt.field("SaveBlock3", "meridianStoryFlags")
        index = (flag - story) // 8
        block = "SaveBlock3"
    else:
        require(0 < flag < fmt.const["FLAGS_COUNT"], f"Flag {flag:#x} has no saved flag bank")
        offset, width = fmt.field("SaveBlock1", "flags")
        index = flag // 8
        block = "SaveBlock1"
    require(index < width, f"Flag {flag:#x} exceeds its saved flag bank")
    return block, offset + index, 1 << (flag % 8)


def make_fixture(fmt, source, name, coordinates, slot, flags, clock_hour=None):
    """Edit the latest checksummed slot. Preserve the remaining flash and RTC footer."""
    map_id(fmt, name)
    require((slot is None) != (coordinates is None), "Provide exactly one seed point or pending warp slot")
    if slot is None:
        require(len(coordinates) == 2 and all(isinstance(n, int) and 0 <= n <= 32767 for n in coordinates),
                "Seed point must contain two nonnegative signed 16-bit coordinates")
        slot = -1
    else:
        require(isinstance(slot, int) and 0 <= slot <= 127, "Pending warp slot must be in 0–127")
    point = tuple(coordinates) if coordinates is not None else None
    data = fmt.pending_fixture(source, name, slot, point)
    _, entries, _, _ = fmt.flash(data)
    chunk_ids = range(fmt.const["SECTOR_ID_SAVEBLOCK1_START"],
                      fmt.const["SECTOR_ID_SAVEBLOCK1_END"] + 1)
    touched = set()
    for flag, enabled in flags.items():
        block, relative, mask = flag_storage(fmt, flag)
        if block == "SaveBlock3":
            sector, offset = divmod(relative, fmt.const["SAVE_BLOCK_3_CHUNK_SIZE"])
            # SaveBlock3 lives in a sector footer outside the checked payload.
            address = entries[sector] + fmt.field("SaveSector", "saveBlock3Chunk")[0] + offset
        else:
            for sector in chunk_ids:
                start, width = fmt.chunks[sector]
                if start <= relative < start + width:
                    address = entries[sector] + relative - start
                    touched.add(sector)
                    break
            else:
                raise ValueError(f"Flag {flag:#x} is outside the saved sector layout")
        data[address] = data[address] | mask if enabled else data[address] & ~mask
    if clock_hour is not None:
        require(type(clock_hour) is int and 0 <= clock_hour < 24, "Clock hour must be in 0–23")
        require(flags.get(fmt.const["FLAG_SYS_CLOCK_SET"]), "A clock seed requires FLAG_SYS_CLOCK_SET")
        # Discard mGBA's optional RTC footer so the runner's fixed noon is the
        # clock origin instead of inheriting the source save's RTC offset.
        del data[0x20000:]
        sector = fmt.const["SECTOR_ID_SAVEBLOCK2"]
        time, _ = fmt.field("SaveBlock2", "localTimeOffset")
        for member, value in (("days", 0), ("hours", (12 - clock_hour) % 24),
                              ("minutes", 0), ("seconds", 0)):
            offset, width = fmt.field("Time", member)
            address = entries[sector] + time + offset
            data[address:address + width] = value.to_bytes(width, "little")
        touched.add(sector)
    for sector in touched:
        base = entries[sector]
        checksum = SAVE["checksum"](data[base:base + fmt.chunks[sector][1]])
        struct.pack_into("<H", data, base + fmt.field("SaveSector", "checksum")[0], checksum)
    return data


def load_format(build):
    values, categories, layouts = probe(build)
    _, maps = read_maps(build, layouts, values)
    return Format({
        "constants": values, "maps": maps, "flash": save_geometry(build, layouts, values),
        "flags": {name: values[name] for name in categories["flags"]},
        "vars": {name: values[name] for name in categories["vars"]},
    }, layouts)


class NativeGame(Game):
    def __init__(self, emu, build, fmt, output):
        super().__init__(emu, build, fmt)
        self.output = output
        self.build = build

    def step(self, frames, key=None):
        self.emu.command(f"run {KEYS[key] if key else 0:x} {frames}")

    def number_at(self, address, width=1):
        return int.from_bytes(self.emu.read(address, width), "little")

    def where(self):
        block = self.number("gSaveBlock1Ptr", 4)
        offset, width = self.fmt.field("SaveBlock1", "location")
        location, _, _ = self.fmt.warp(self.emu.read(block + offset, width))
        avatar = self.read("gPlayerAvatar", self.fmt.layout["PlayerAvatar"]["size"])
        index = self.fmt.number(avatar, "PlayerAvatar", "objectEventId")
        obj = self.addr("gObjectEvents") + index * self.fmt.layout["ObjectEvent"]["size"]
        offset, width = self.fmt.field("ObjectEvent", "currentCoords")
        margin = self.fmt.const["MAP_OFFSET"]
        point = tuple(value - margin for value in struct.unpack("<hh", self.emu.read(obj + offset, width)))
        return location, point

    def flag(self, flag):
        block, offset, mask = flag_storage(self.fmt, flag)
        base = self.addr("gSaveblock3") if block == "SaveBlock3" else self.number("gSaveBlock1Ptr", 4)
        return bool(self.number_at(base + offset) & mask)

    def expect_flag(self, identifier, enabled):
        require(isinstance(enabled, bool), "Expected flag value must be true or false")
        flag = self.fmt.const[identifier] if identifier.startswith("FLAG_") else int(identifier, 0)
        require(self.flag(flag) == enabled, f"Expected flag {identifier} to be {enabled}")

    def expect_weather(self, name):
        expected = self.fmt.const[name]
        require(name.startswith("WEATHER_") and expected < self.fmt.const["WEATHER_COUNT"],
                f"Unknown overworld weather {name}")
        offset, width = self.fmt.field("Weather", "currWeather")
        next_offset, next_width = self.fmt.field("Weather", "nextWeather")
        address = self.number("gWeatherPtr", 4)
        for _ in range(60):
            actual = self.number_at(address + offset, width)
            queued = self.number_at(address + next_offset, next_width)
            if actual == queued == expected:
                return
            self.step(12)
        raise ValueError(f"Expected {name} ({expected}), got weather {actual} -> {queued} at {self.where()}")

    def expect(self, name, point):
        expected = map_id(self.fmt, name), tuple(point)
        actual = self.where()
        require(self.idle() and actual == expected, f"Expected idle at {name} {tuple(point)}, got {actual}")

    def walk(self, direction, name, point):
        require(direction in DIRECTIONS and self.idle(), f"Cannot walk {direction} from {self.where()}")
        origin = self.where()
        target = map_id(self.fmt, name), tuple(point)
        for _ in range(25):
            self.step(1, direction)
            if self.where() != origin:
                require(target != origin, f"Expected {direction} to be blocked at {origin}")
                break
        self.step(24)
        for _ in range(60):
            if self.idle() and (target == origin or self.where() == target):
                break
            self.step(12)
        self.expect(name, point)

    def interact(self, text):
        require(self.idle(), "Interact requires an idle player facing the object")
        self.tap("a", 58)
        source = (self.build.engine / "charmap.txt").read_text()
        charmap = {int(code, 16): char for char, code in
                   reversed(re.findall(r"^'(.)'\s+=\s+([0-9A-F]{2})\b", source, re.M))}
        charmap.update({0x00: " ", 0xFA: " ", 0xFB: " ", 0xFE: " "})
        message = "".join(charmap.get(byte, "") for byte in self.read("gStringVar4", 512).split(b"\xff", 1)[0])
        require(not self.idle() and text.casefold() in " ".join(message.split()).casefold(),
                f"Expected dialogue {text!r}, got {message!r}")

    def capture(self, filename, tileset_phase=None, samples=1):
        name = Path(filename)
        require(name.name == filename and name.suffix == ".png", "Use a plain PNG filename")
        if tileset_phase is not None:
            period = self.number("sPrimaryTilesetAnimCounterMax", 2)
            require(0 <= tileset_phase < period, "Invalid primary tileset animation phase")
            current = self.number("sPrimaryTilesetAnimCounter", 2)
            delay = (tileset_phase - current) % period
            if delay:
                self.step(delay)
        else:
            require(samples == 1, "Multiple samples require a fixed tileset phase")
        self.emu.capture(self.output / name)
        for sample in range(2, samples + 1):
            self.step(period)
            self.emu.capture(self.output / f"{name.stem}-{sample}.png")


@contextmanager
def boot(runner, rom, build, fmt, save, output):
    counter, *_ = fmt.flash(save.read_bytes())
    with emulator(runner, rom, save) as emu:
        game = NativeGame(emu, build, fmt, output)
        game.continue_game(counter)
        yield game


def run_actions(runner, rom, build, fmt, save, output, actions):
    remaining = iter(actions)
    while True:
        with boot(runner, rom, build, fmt, save, output) as game:
            for operation, *args in remaining:
                if operation == "continue":
                    require(not args, "Continue takes no arguments")
                    break
                if operation == "save":
                    require(not args and game.idle(), "Save requires an idle player and takes no arguments")
                    game.save(game.number("gSaveCounter", 4))
                elif operation == "flag":
                    number, enabled = args
                    require(game.flag(number) == enabled, f"Unexpected value for flag {number:#x}")
                elif operation in ("expect", "expect_flag", "expect_weather",
                                   "walk", "tap", "step", "capture", "interact"):
                    getattr(game, operation)(*args)
                else:
                    raise ValueError(f"Unknown action {operation}")
            else:
                return


def run_case(args, build, fmt, plan, output, data):
    save = output / "field.sav"
    if seed := plan.get("seed"):
        flags = {fmt.const[flag] if flag.startswith("FLAG_") else int(flag, 0): enabled
                 for flag, enabled in seed.get("flags", {}).items()}
        data = make_fixture(fmt, data, seed["map"], seed.get("point"), seed.get("slot"),
                            flags, seed.get("clock_hour"))
    save.write_bytes(data)
    counter, _, block1, block2 = fmt.flash(data)
    print("Initial flash", counter, fmt.location(block1, block2), flush=True)
    run_actions(args.runner, args.rom, build, fmt, save, output, plan["actions"])
    counter, _, block1, block2 = fmt.flash(save.read_bytes())
    print("PASS final flash", counter, fmt.location(block1, block2), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_build_arguments(parser)
    parser.add_argument("--runner", type=Path, default=DEFAULT_RUNNER)
    parser.add_argument("--fixture", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True, help="JSON seed and input/assertion steps")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text())
    output = output_dir(args.out)
    build = load_pair(args.rom, args.elf, args.engine)
    for special in plan.get("requires_specials", []):
        require(build.matching_symbols(special), f"Unknown special {special}")
    fmt = load_format(build)
    data = args.fixture.read_bytes()
    if "cases" in plan:
        for name, case in plan["cases"].items():
            require(re.fullmatch(r"[a-z0-9-]+", name), f"Invalid case name {name!r}")
            case_output = output_dir(output / name)
            print(f"Case {name}", flush=True)
            defaults, seed = plan.get("seed", {}), case.get("seed", {})
            if defaults or seed:
                flags = defaults.get("flags", {}) | seed.get("flags", {})
                case = case | {"seed": defaults | seed | {"flags": flags}}
            run_case(args, build, fmt, case, case_output, data)
    else:
        run_case(args, build, fmt, plan, output, data)


if __name__ == "__main__":
    main()

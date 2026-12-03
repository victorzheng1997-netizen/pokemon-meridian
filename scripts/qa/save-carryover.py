#!/usr/bin/env python3
"""Replay native and pending Continue fixtures through two builds in mGBA."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
from shutil import copyfile
import struct

from save_lock import Build, DEFAULT_ENGINE, DEFAULT_LOCK, ROOT, changes, extract

CAPTURE = run_path(str(ROOT / "scripts/qa/capture-maps.py"))
KEYS = {"a": 1, "start": 8, "up": 64, "down": 128}
CONTENTS = ("party", "bag", "PC boxes", "story vars")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checksum(payload):
    words = struct.iter_unpack("<I", payload[:len(payload) // 4 * 4])
    total = sum(word for (word,) in words) & 0xffffffff
    return (total + (total >> 16)) & 0xffff


class Format:
    def __init__(self, contract, layouts):
        self.layout = layouts
        self.const = contract["constants"]
        self.chunks = contract["flash"]["chunks"]
        self.clock_flag = contract["flags"]["FLAG_SYS_CLOCK_SET"]
        self.day_var = contract["vars"]["VAR_DAYS"]
        self.flag_names = {}
        for name, flag in contract["flags"].items():
            self.flag_names.setdefault(flag, []).append(name)
        self.map_reset_flags = {"FLAG_SYS_ENC_UP_ITEM", "FLAG_SYS_ENC_DOWN_ITEM", "FLAG_SYS_USE_STRENGTH",
                                "FLAG_SYS_CTRL_OBJ_DELETE", "FLAG_NURSE_UNION_ROOM_REMINDER"}
        self.maps = {tuple(row["id"]): (name, row) for name, row in contract["maps"].items()}

    def field(self, kind, name):
        return self.layout[kind]["fields"][name][:2]

    def read(self, data, kind, name):
        offset, width = self.field(kind, name)
        return data[offset:offset + width]

    def number(self, data, kind, name):
        return int.from_bytes(self.read(data, kind, name), "little")

    def warp(self, value):
        group, number, slot = struct.unpack_from("<bBb", value)
        coords = struct.unpack_from("<hh", value, self.field("WarpData", "x")[0])
        return (group, number), slot, coords

    def location(self, block1, block2):
        mode = "native"
        if self.number(block2, "SaveBlock2", "specialSaveWarpFlags") & self.const["CONTINUE_GAME_WARP"]:
            where, slot, position = self.warp(self.read(block1, "SaveBlock1", "continueGameWarp"))
            mode = "pending-coordinate" if slot < 0 else "pending-slot"
            if slot >= 0:
                position = tuple(self.maps[where][1]["warps"][slot][:2])
        else:
            where, _, _ = self.warp(self.read(block1, "SaveBlock1", "location"))
            position = struct.unpack("<hh", self.read(block1, "SaveBlock1", "pos"))
        return mode, (where, position)

    def snapshot(self, block1, block2, live_party=None):
        count = self.number(block1, "SaveBlock1", "playerPartyCount")
        width = self.layout["Pokemon"]["size"]
        saved_party = self.read(block1, "SaveBlock1", "playerParty")
        party = (saved_party if live_party is None else live_party)[:count * width]
        key = self.number(block2, "SaveBlock2", "encryptionKey")
        bag = self.read(block1, "SaveBlock1", "bag")
        slots = tuple((item, quantity ^ (key & 0xffff))
                      for item, quantity in struct.iter_unpack("<HH", bag) if item)
        flags = self.read(block1, "SaveBlock1", "flags")
        # Continue clears the map-local flag bank on entry.
        temporary_bytes = (self.const["TEMP_FLAGS_END"] + 1) // 8
        flags = flags[temporary_bytes:]
        vars_bank = self.read(block1, "SaveBlock1", "vars")
        story_vars = {
            var: value for var, (value,) in enumerate(struct.iter_unpack("<H", vars_bank), self.const["VARS_START"])
            if not self.const["TEMP_VARS_START"] <= var <= self.const["TEMP_VARS_END"]
        }
        hours = self.number(block2, "SaveBlock2", "playTimeHours")
        minutes = self.number(block2, "SaveBlock2", "playTimeMinutes")
        seconds = self.number(block2, "SaveBlock2", "playTimeSeconds")
        frames = self.number(block2, "SaveBlock2", "playTimeVBlanks")
        time = ((hours * 60 + minutes) * 60 + seconds) * 60 + frames
        require(count <= len(saved_party) // width and len(party) == count * width,
                f"Invalid saved party count {count}")
        require(all(quantity > 0 for _, quantity in slots), "Bag contains an occupied slot with zero quantity")
        return {"party": party, "bag": slots, "flags": flags, "story vars": story_vars, "clock": time}

    def pc_snapshot(self, storage):
        return tuple(self.read(storage, "PokemonStorage", field)
                     for field in ("currentBox", "boxes", "boxNames", "boxWallpapers"))

    def flash_block(self, data, entries, start, end):
        return b"".join(data[entries[i]:entries[i] + self.chunks[i][1]]
                        for i in range(start, end + 1))

    def flash_snapshot(self, data, entries, block1, block2):
        result = self.snapshot(block1, block2)
        storage = self.flash_block(data, entries, self.const["SECTOR_ID_PKMN_STORAGE_START"],
                                   self.const["SECTOR_ID_PKMN_STORAGE_END"])
        result["PC boxes"] = self.pc_snapshot(storage)
        return result

    def flash(self, data):
        c = self.const
        sector_size = c["SECTOR_SIZE"]
        require(len(data) in (sector_size * c["SECTORS_COUNT"], sector_size * c["SECTORS_COUNT"] + 16),
                "Expected a 128 KiB mGBA flash save, optionally with its RTC footer")
        sectors = c["NUM_SECTORS_PER_SLOT"]
        id_offset = self.field("SaveSector", "id")[0]
        valid = {}
        for bank in range(c["NUM_SAVE_SLOTS"]):
            entries = {}
            serial = set()
            for offset in range(bank * sectors * sector_size, (bank + 1) * sectors * sector_size, sector_size):
                slot, check, signature, counter = struct.unpack_from("<HHII", data, offset + id_offset)
                if signature == c["SECTOR_SIGNATURE"] and slot < sectors:
                    length = self.chunks[slot][1]
                    if checksum(data[offset:offset + length]) == check:
                        entries[slot] = offset
                        serial.add(counter)
            if len(entries) == sectors and len(serial) == 1:
                valid[serial.pop()] = entries
        require(bool(valid), "Fixture has no complete, checksummed save slot")
        latest = 0 if set(valid) == {0, 0xffffffff} else max(valid)
        entries = valid[latest]

        return (latest, entries,
                self.flash_block(data, entries, c["SECTOR_ID_SAVEBLOCK1_START"], c["SECTOR_ID_SAVEBLOCK1_END"]),
                self.flash_block(data, entries, c["SECTOR_ID_SAVEBLOCK2"], c["SECTOR_ID_SAVEBLOCK2"]))

    def pending_fixture(self, source, map_name, slot, point):
        (group, number), row = next((ids, row) for ids, (name, row) in self.maps.items() if name == map_name)
        if slot >= 0:
            require(slot < len(row["warps"]) and slot <= 127, f"{map_name} has no saved warp slot {slot}")
            point = (-1, -1)
        # Copy the earned flash slot, following the cleanup fixture's technique.
        # Change only the Continue flag and warp payload, then fix both checksums.
        data = bytearray(source)
        _, entries, _, _ = self.flash(data)
        sector1 = self.const["SECTOR_ID_SAVEBLOCK1_START"]
        sector2 = self.const["SECTOR_ID_SAVEBLOCK2"]
        warp = entries[sector1] + self.field("SaveBlock1", "continueGameWarp")[0]
        struct.pack_into("<bBb", data, warp, group, number, slot)
        struct.pack_into("<hh", data, warp + self.field("WarpData", "x")[0], *point)
        flag = entries[sector2] + self.field("SaveBlock2", "specialSaveWarpFlags")[0]
        data[flag] |= self.const["CONTINUE_GAME_WARP"]
        check_offset = self.field("SaveSector", "checksum")[0]
        for sector in (sector1, sector2):
            base = entries[sector]
            struct.pack_into("<H", data, base + check_offset,
                             checksum(data[base:base + self.chunks[sector][1]]))
        return data


class Game:
    """Use the cleanup's mGBA command runner with normal title and Save inputs."""

    def __init__(self, emulator, build, fmt):
        self.emu = emulator
        self.addr = build.address
        # B_TRAINER_PLAYER is the first entry in both arrays. The deprecated
        # gPlayerParty*Ptr aliases are stripped from the release ELF by LTO.
        self.player_party = build.address("gParties")
        self.player_party_count = build.address("gPartiesCount")
        self.fmt = fmt

    def read(self, symbol, size):
        return self.emu.read(self.addr(symbol), size)

    def number(self, symbol, size=1):
        return int.from_bytes(self.read(symbol, size), "little")

    def step(self, frames, key=None):
        self.emu.command(f"run {KEYS.get(key, 0):x} {frames}")

    def tap(self, key, delay):
        self.step(1, key)
        self.step(delay)

    def wait(self, predicate, key, delay, attempts):
        for _ in range(attempts):
            if predicate():
                return
            self.tap(key, delay)
        require(predicate(), f"mGBA stopped progressing after {attempts} presses of {key}")

    def task(self, name):
        target = self.addr(name) & ~1
        width = self.fmt.layout["Task"]["size"]
        tasks = self.read("gTasks", width * self.fmt.const["NUM_TASKS"])
        for offset in range(0, len(tasks), width):
            task = tasks[offset:offset + width]
            if (self.fmt.number(task, "Task", "func") & ~1) == target and self.fmt.number(task, "Task", "isActive"):
                return task
        return None

    def idle(self):
        offset, width = self.fmt.field("Main", "callback2")
        callback = int.from_bytes(self.emu.read(self.addr("gMain") + offset, width), "little")
        return callback & ~1 == self.addr("CB2_Overworld") and not self.number("sLockFieldControls")

    def continue_game(self, counter):
        self.step(420)
        title = lambda: self.task("Task_HandleMainMenuInput")
        self.wait(title, "a", 60, 30)
        require(struct.unpack_from("<hh", title(), self.fmt.field("Task", "data")[0]) == (1, 0),
                "Title menu did not offer Continue as its selected first action")
        self.tap("a", 70)
        self.wait(self.idle, "a", 45, 70)
        require(self.number("gSaveCounter", 4) == counter, "Continue fell back to another save generation")

    def blocks(self):
        return tuple(self.emu.read(self.number(f"g{name}Ptr", 4), self.fmt.layout[name]["size"])
                     for name in ("SaveBlock1", "SaveBlock2"))

    def snapshot(self):
        block1, block2 = self.blocks()
        count = self.fmt.number(block1, "SaveBlock1", "playerPartyCount")
        require(self.emu.read(self.player_party_count, 1)[0] == count, "Live party count differs from SaveBlock1")
        party = self.emu.read(self.player_party, self.fmt.field("SaveBlock1", "playerParty")[1])
        result = self.fmt.snapshot(block1, block2, party)
        storage = self.emu.read(self.number("gPokemonStoragePtr", 4), self.fmt.layout["PokemonStorage"]["size"])
        result["PC boxes"] = self.fmt.pc_snapshot(storage)
        where, _, _ = self.fmt.warp(self.fmt.read(block1, "SaveBlock1", "location"))
        avatar = self.read("gPlayerAvatar", self.fmt.layout["PlayerAvatar"]["size"])
        player_object = self.fmt.number(avatar, "PlayerAvatar", "objectEventId")
        obj = self.fmt.layout["ObjectEvent"]
        require(player_object < self.fmt.const["OBJECT_EVENTS_COUNT"], "Invalid player object")
        address = self.addr("gObjectEvents") + player_object * obj["size"]
        offset, width = self.fmt.field("ObjectEvent", "currentCoords")
        x, y = struct.unpack("<hh", self.emu.read(address + offset, width))
        margin = self.fmt.const["MAP_OFFSET"]
        result["position"] = where, (x - margin, y - margin)
        return result

    def save(self, counter):
        self.tap("start", 38)
        size = self.number("sNumStartMenuActions")
        # MENU_ACTION_SAVE is action 5 in the existing Start menu driver.
        actions = self.read("sCurrentStartMenuActions", size)
        desired = actions.index(5)
        for _ in range(size + 1):
            current = self.number("sStartMenuCursorPos")
            if current == desired:
                break
            self.tap("down" if current < desired else "up", 24)
        require(self.number("sStartMenuCursorPos") == desired, "Cannot select Save")
        self.tap("a", 60)
        self.wait(lambda: self.idle() and self.number("gSaveCounter", 4) == (counter + 1) & 0xffffffff,
                  "a", 110, 28)


def check_arrival_vars(game, saved, live):
    fmt = game.fmt
    byte, bit = divmod(fmt.clock_flag - (fmt.const["TEMP_FLAGS_END"] + 1), 8)
    mask = 1 << bit
    clock_initialized = not (saved["flags"][byte] & mask) and bool(live["flags"][byte] & mask)
    for var, old in saved["story vars"].items():
        new = live["story vars"][var]
        if new == old:
            continue
        # Continue seeds VAR_DAYS from the RTC when an older fixture has no clock.
        if var == fmt.day_var and clock_initialized:
            rtc = game.read("gLocalTime", fmt.layout["Time"]["size"])
            require(new == fmt.number(rtc, "Time", "days"), "VAR_DAYS did not initialize from the RTC")
            continue
        raise ValueError(f"Story var {var:#06x} changed on Continue: flash {old:#06x}, live {new:#06x}")


def open_case(build, fmt, rom, runner, path, expected=None, resave=False, frame=None):
    data = path.read_bytes()
    counter, entries, block1, block2 = fmt.flash(data)
    mode, position = fmt.location(block1, block2)
    saved = fmt.flash_snapshot(data, entries, block1, block2)
    with CAPTURE["emulator"](runner, rom, path) as emulator:
        game = Game(emulator, build, fmt)
        game.continue_game(counter)
        live = game.snapshot()
        require(live["position"] == position, f"Expected {position}, landed at {live['position']}")
        for field in ("party", "bag", "PC boxes"):
            require(live[field] == saved[field], f"{field} differs from flash")
        check_arrival_vars(game, saved, live)
        if live["flags"] != saved["flags"]:
            updates = []
            start = fmt.const["TEMP_FLAGS_END"] + 1
            for index, (old, new) in enumerate(zip(saved["flags"], live["flags"])):
                for bit in range(8):
                    mask = 1 << bit
                    if not (old ^ new) & mask:
                        continue
                    flag = start + 8 * index + bit
                    names = fmt.flag_names.get(flag, [])
                    set_on_entry = any(name.startswith("FLAG_VISITED_") or name == "FLAG_SYS_CLOCK_SET"
                                       for name in names)
                    allowed = set_on_entry if new & mask else bool(fmt.map_reset_flags.intersection(names))
                    require(allowed, f"{path.name} changed persistent flag {flag:#x} on Continue: {names}")
                    updates.append(f"{flag:#x}")
            print(path.name, "expected arrival flag updates", ", ".join(updates), flush=True)
        if expected is not None:
            for field in (*CONTENTS, "flags", "position"):
                require(live[field] == expected[field], f"{field} differs from the build A Continue")
        # Menu/field loading can advance the running clock by a few seconds.
        require(saved["clock"] <= live["clock"] <= saved["clock"] + 360, "Loaded play clock differs from flash")
        game.step(120)
        advanced = game.snapshot()["clock"]
        clock_limit = ((999 * 60 + 59) * 60 + 59) * 60 + 59
        # A headless mGBA frame can straddle a VBlank or a field callback.
        lower = min(live["clock"] + 100, clock_limit)
        upper = min(live["clock"] + 120, clock_limit)
        require(lower <= advanced <= upper,
                f"Play clock did not resume: {live['clock']} -> {advanced} after 120 mGBA frames")
        if frame is not None:
            emulator.capture(frame)
        if resave:
            game.save(counter)
    if resave:
        data = path.read_bytes()
        next_counter, entries, block1, block2 = fmt.flash(data)
        written = fmt.flash_snapshot(data, entries, block1, block2)
        require(next_counter == (counter + 1) & 0xffffffff, "Save did not persist a new generation to flash")
        require(fmt.location(block1, block2) == ("native", position), "Save did not persist the arrival tile")
        for field in (*CONTENTS, "flags"):
            require(written[field] == live[field], f"{field} changed during Save")
        require(written["clock"] >= advanced, "Save moved the play clock backwards")
    return mode, live


def load_build(engine, rom, elf, manifest):
    image = Build(elf, engine)
    raw = rom.read_bytes()
    require(raw[:len(image.image)] == image.image, f"{rom} does not match {elf}")
    contract, layouts = extract(image)
    errors = changes(manifest, contract)
    require(not errors, "\n".join(errors))
    print(f"{sha256(raw).hexdigest()} ROM {rom}\n{sha256(elf.read_bytes()).hexdigest()} ELF {elf}", flush=True)
    return image, Format(contract, layouts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a-rom", type=Path, required=True)
    parser.add_argument("--b-rom", type=Path, required=True)
    for side in ("a", "b"):
        parser.add_argument(f"--{side}-engine", type=Path, default=DEFAULT_ENGINE)
        parser.add_argument(f"--{side}-elf", type=Path, help="Defaults to the ROM path with an .elf suffix")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_LOCK)
    parser.add_argument("--runner", type=Path, default=ROOT / ".local/qa/mgba-capture")
    parser.add_argument("--out", type=Path, required=True, help="New evidence directory")
    parser.add_argument("--fixture", type=Path, action="append", required=True,
                        help="Repeat for native or pending .sav files. Native seeds are first saved on A.")
    parser.add_argument("--pending-coordinate", nargs=3, metavar=("MAP", "X", "Y"),
                        help="Make a coordinate-pending fixture from the first resaved A seed")
    parser.add_argument("--pending-slot", nargs=2, metavar=("MAP", "SLOT"),
                        help="Make a warp-slot-pending fixture from the first resaved A seed")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    a, fmt_a = load_build(args.a_engine, args.a_rom, args.a_elf or args.a_rom.with_suffix(".elf"), manifest)
    b, fmt_b = load_build(args.b_engine, args.b_rom, args.b_elf or args.b_rom.with_suffix(".elf"), manifest)
    args.out.mkdir(parents=True)
    fixtures = []
    native_seed = None
    for index, source in enumerate(args.fixture, 1):
        label = f"{index:02}-{source.stem}"
        original = args.out / f"{label}-build-a.sav"
        copyfile(source, original)
        _, _, block1, block2 = fmt_a.flash(original.read_bytes())
        if fmt_a.location(block1, block2)[0] == "native":
            open_case(a, fmt_a, args.a_rom, args.runner, original, resave=True)
            if native_seed is None:
                native_seed = original.read_bytes()
        fixtures.append((label, original))
    for label, target in (("pending-coordinate", args.pending_coordinate), ("pending-slot", args.pending_slot)):
        if target is None:
            continue
        require(native_seed is not None, "Generating pending fixtures requires a native build A seed")
        name, *values = target
        slot, point = (-1, tuple(map(int, values))) if label == "pending-coordinate" else (int(values[0]), None)
        require(label != "pending-slot" or slot >= 0, "A pending warp slot must be nonnegative")
        original = args.out / f"{label}-build-a.sav"
        original.write_bytes(fmt_a.pending_fixture(native_seed, name, slot, point))
        fixtures.append((label, original))
    for label, original in fixtures:
        control = args.out / f"{label}-a-control.sav"
        candidate = args.out / f"{label}-build-b.sav"
        copyfile(original, control)
        copyfile(original, candidate)
        mode, expected = open_case(a, fmt_a, args.a_rom, args.runner, control)
        _, actual = open_case(b, fmt_b, args.b_rom, args.runner, candidate, expected=expected,
                              resave=True, frame=args.out / f"{label}.png")
        for _ in range(2):
            repeated, _ = open_case(b, fmt_b, args.b_rom, args.runner, candidate, expected=actual)
            require(repeated == "native", "Repeat Continue was still pending after Save")
        where, point = actual["position"]
        name = fmt_b.maps[where][0]
        party_count = len(actual["party"]) // fmt_b.layout["Pokemon"]["size"]
        bag_count = len(actual["bag"])
        print(f"PASS {label}: {mode} to {name} {point}; "
              f"{party_count} party members, {bag_count} bag stacks, flags, story vars, PC boxes and play clock verified; "
              "native Save and two repeat Continues", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, IndexError, ValueError, OSError) as error:
        raise SystemExit(f"Carry-over failed: {error}")

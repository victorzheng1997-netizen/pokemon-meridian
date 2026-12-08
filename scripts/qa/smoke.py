#!/usr/bin/env python3
"""Run a fresh Meridian opening and Continue smoke test in headless mGBA."""

import argparse
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from runpy import run_path
import struct
import subprocess
import sys
from tempfile import mkdtemp
from time import monotonic

from save_lock import Build, DEFAULT_ENGINE, DEFAULT_LOCK, ROOT, extract

CARRY = run_path(str(Path(__file__).with_name("save-carryover.py")))
KEYS = {"a": 1, "start": 8, "right": 16, "left": 32, "up": 64, "down": 128}


class SmokeError(Exception):
    pass


def check(condition, message):
    if not condition:
        raise SmokeError(message)


@contextmanager
def phase(label, game=None):
    start = monotonic()
    try:
        yield
    except (SmokeError, AssertionError, RuntimeError, ValueError, KeyError, OSError,
            subprocess.SubprocessError) as error:
        if game is not None:
            try:
                game.frame("failure")
            except (RuntimeError, OSError):
                pass
        raise SmokeError(f"{label} | {error}") from error
    print(f"PASS {label} ({monotonic() - start:.1f}s)", flush=True)


class Game(CARRY["Game"]):
    def __init__(self, emulator, build, fmt, contract, out):
        super().__init__(emulator, build, fmt)
        self.out = out
        self.maps = contract["maps"]
        self.flags = contract["flags"]
        self.vars = contract["vars"]
        self.species = contract["species"]
        battle_mons, array_size, _ = build.symbol("gBattleMons")
        self.enemy_species = battle_mons + array_size // 4
        controllers = ("HandleInputChooseAction", "HandleInputChooseMove")
        self.controller_addrs = {
            name: {address & ~1 for address, _, _ in build.matching_symbols(name)}
            for name in controllers
        }

    def step(self, frames, key=None):
        self.emu.command(f"run {KEYS.get(key, 0):x} {frames}")

    def here(self, name, point=None):
        where, tile = self.where()
        expected = tuple(self.maps[name]["id"])
        check(where == expected and (point is None or tile == point),
              f"expected {name} {point or ''}, got {where} {tile}")

    def where(self):
        block = self.number("gSaveBlock1Ptr", 4)
        offset, width = self.fmt.field("SaveBlock1", "location")
        where, _, _ = self.fmt.warp(self.emu.read(block + offset, width))
        avatar = self.read("gPlayerAvatar", self.fmt.layout["PlayerAvatar"]["size"])
        obj = self.fmt.number(avatar, "PlayerAvatar", "objectEventId")
        check(obj < self.fmt.const["OBJECT_EVENTS_COUNT"], f"invalid player object {obj}")
        offset, width = self.fmt.field("ObjectEvent", "currentCoords")
        address = self.addr("gObjectEvents") + obj * self.fmt.layout["ObjectEvent"]["size"] + offset
        x, y = struct.unpack("<hh", self.emu.read(address, width))
        border = self.fmt.const["MAP_OFFSET"]
        return where, (x - border, y - border)

    def flag(self, name):
        bit = self.flags[name]
        offset, _ = self.fmt.field("SaveBlock1", "flags")
        data = self.emu.read(self.number("gSaveBlock1Ptr", 4) + offset + bit // 8, 1)
        return bool(data[0] & (1 << (bit % 8)))

    def var(self, name):
        offset, _ = self.fmt.field("SaveBlock1", "vars")
        index = self.vars[name] - self.fmt.const["VARS_START"]
        return int.from_bytes(self.emu.read(self.number("gSaveBlock1Ptr", 4) + offset + index * 2, 2), "little")

    def walk(self, direction, steps=1):
        for _ in range(steps):
            origin, point = self.where()
            for _ in range(25):
                self.step(1, direction)
                if self.where() != (origin, point):
                    break
            self.step(24)
            where, landed = self.where()
            check(where == origin and landed != point, f"could not walk {direction} from {origin} {point}")

    def cross(self, direction, destination, point=None):
        origin, _ = self.where()
        for _ in range(100):
            self.step(1, direction)
            if self.where()[0] != origin:
                break
        else:
            raise SmokeError(f"{direction} exit to {destination} did not change maps from {self.where()}")
        self.step(42)
        for _ in range(32):
            if self.idle():
                break
            self.step(12)
        check(self.idle(), f"field controls did not return on arrival at {destination}")
        self.here(destination, point)

    def frame(self, name):
        self.emu.capture(self.out / f"{name}.png")

    def title_screen(self):
        for _ in range(240):
            if self.task("Task_TitleScreenPhase3"):
                return
            self.step(24)
        raise SmokeError("title screen did not reach its input task")

    def new_game(self):
        menu = lambda: self.task("Task_HandleMainMenuInput")
        self.wait(menu, "a", 60, 30)
        offset, _ = self.fmt.field("Task", "data")
        check(struct.unpack_from("<hh", menu(), offset) == (0, 0), "blank flash did not select New Game")
        self.tap("a", 70)
        self.wait(self.idle, "a", 45, 100)
        self.here("MeridianHome", (5, 4))
        check(not self.flag("FLAG_SYS_POKEMON_GET"), "new game already has a Pokémon")

    def starter(self):
        self.walk("right", 2)
        self.walk("down", 4)
        self.walk("left", 2)
        self.cross("down", "MeridianBreakwater", (6, 8))
        self.walk("right", 11)
        self.walk("up")
        self.cross("up", "MeridianLab")
        _, (x, y) = self.where()
        self.walk("up", y - 7)
        self.walk("right", 9 - x)
        self.here("MeridianLab", (9, 7))
        # Talk to the Froakie across the starter display and accept the choice.
        self.tap("up", 15)
        self.wait(lambda: self.task("Task_HandleMultichoiceInput"), "a", 100, 16)
        self.tap("up", 30)
        self.tap("a", 150)
        self.wait(lambda: self.task("Task_HandleScrollingMultichoiceInput"), "a", 100, 24)
        self.tap("down", 30)  # Protean preserves the opening battle path exercised here.
        self.tap("a", 150)
        self.wait(self.idle, "a", 125, 28)
        check(self.flag("FLAG_SYS_POKEMON_GET") and
              self.var("VAR_MERIDIAN_STARTER_CHOICE") == self.fmt.const["MERIDIAN_STARTER_FROAKIE"],
              "Froakie receipt flag or choice var was not written")
        check(self.emu.read(self.player_party_count, 1) == b"\x01", "the live party did not receive one starter")
        self.frame("02-starter")
        self.walk("left", 2)
        self.walk("down", 2)
        self.cross("down", "MeridianBreakwater", (17, 7))

    def battle(self):
        offset, width = self.fmt.field("Main", "callback2")
        current = int.from_bytes(self.emu.read(self.addr("gMain") + offset, width), "little")
        return current & ~1 == self.addr("BattleMainCB2")

    def win(self, *, trainer):
        def controller(name):
            return self.number("gBattlerControllerFuncs", 4) & ~1 in self.controller_addrs[name]

        # Scene 1 (flashback + flock + PIP) takes more presses before the battle starts.
        self.wait(lambda: self.battle() and controller("HandleInputChooseAction"), "a", 35, 90)
        check(bool(self.number("gBattleTypeFlags", 4) & (1 << 3)) == trainer,
              "battle type differs from the expected trainer or wild encounter")
        if not trainer:
            self.frame("04-wild-battle")
        self.tap("a", 18)
        check(controller("HandleInputChooseMove"), "Fight did not open manual move selection")
        # The wild seed can land on a Water type or a Water Absorb Wooper.
        # Use Pound on those Route 1 slots and Water Gun on the others.
        enemy = int.from_bytes(self.emu.read(self.enemy_species, 2), "little")
        pound_targets = {self.species[f"SPECIES_{name}"]
                         for name in ("WINGULL", "DEWPIDER", "SURSKIT", "WOOPER", "LOTAD")}
        if trainer or enemy not in pound_targets:
            self.tap("down", 18)
        self.tap("a", 100)
        check(not controller("HandleInputChooseMove"), "move input was not accepted")
        self.wait(self.idle, "a", 65, 150)
        check(self.number("gBattleOutcome") == 1, "battle did not end in a win")

    def opening_rival(self):
        self.walk("down", 6)
        self.walk("right", 13)
        self.here("MeridianBreakwater", (30, 13))
        self.tap("right", 20)
        self.win(trainer=True)
        check(self.flag("FLAG_MERIDIAN_RIVAL_RESOLVED"), "opening rival did not clear the Route 1 gate")

    def wild(self):
        self.walk("right", 5)
        self.walk("up", 4)
        for index in range(45):
            if self.battle():
                break
            self.tap("up" if index % 4 < 2 else "down", 21)
            if not self.battle() and self.where()[1][1] < 7:
                self.tap("down", 20)
        check(self.battle(), "walking Route 1 grass did not start a wild battle")
        self.win(trainer=False)
        self.here("MeridianBrackish")

    def soft_reset(self):
        check(self.idle(), "soft reset needs an idle overworld")
        check(not self.number("gSoftResetDisabled"), "soft reset is disabled in the overworld")
        # This is the engine's real A+B+SELECT+START chord.
        self.emu.command("run f 2")
        self.step(8)
        check(not self.idle(), "the soft-reset chord did not leave the field")
        self.title_screen()


def run_native(rom, build, fmt, contract, runner, out):
    native = out / "route1.sav"
    flash_size = fmt.const["SECTOR_SIZE"] * fmt.const["SECTORS_COUNT"]
    native.write_bytes(b"\xff" * flash_size)
    with CARRY["CAPTURE"]["emulator"](runner, rom, native) as emulator:
        game = Game(emulator, build, fmt, contract, out)
        with phase("boot and title", game):
            game.title_screen()
            game.frame("01-title")
        with phase("new game", game):
            game.new_game()
        with phase("receive starter", game):
            game.starter()
        with phase("opening rival", game):
            game.opening_rival()
        with phase("reach Route 1", game):
            game.cross("right", "MeridianBrackish", (0, 13))
            game.frame("03-route1")
        with phase("wild battle", game):
            game.wild()
        with phase("save", game):
            location = game.where()
            generation = game.number("gSaveCounter", 4)
            game.save(generation)
            expected = game.snapshot()
            check(expected["position"] == location and expected["party"],
                  "Save changed the player's tile or failed to serialize the starter")
            saved_generation, _, b1, b2 = fmt.flash(native.read_bytes())
            check(saved_generation == generation + 1, "flash did not contain the new native save")
            persisted = fmt.snapshot(b1, b2)
            for field in ("party", "bag", "flags"):
                check(persisted[field] == expected[field], f"flash {field} differs from the live save")
            # The live clock keeps ticking after the flash payload is serialized.
            expected["clock"] = persisted["clock"]
        generation += 1
        for label in ("soft reset and Continue", "repeat Continue"):
            with phase(label, game):
                game.soft_reset()
                game.continue_game(generation)
                actual = game.snapshot()
                for field in ("position", "party", "bag", "flags"):
                    check(actual[field] == expected[field], f"{field} changed after Continue")
                check(actual["clock"] >= expected["clock"], "play clock moved backwards")
        game.frame("05-repeat-continue")

    with phase("pending-warp Continue"):
        pending = out / "pending-shop.sav"
        pending.write_bytes(fmt.pending_fixture(native.read_bytes(), "MeridianFogwatchShop", 0, None))
        saved_counter, _, b1, b2 = fmt.flash(pending.read_bytes())
        mode, destination = fmt.location(b1, b2)
        check(mode == "pending-slot", "the fixture did not contain a pending warp slot")
        with CARRY["CAPTURE"]["emulator"](runner, rom, pending) as emulator:
            game = Game(emulator, build, fmt, contract, out)
            game.continue_game(saved_counter)
            game.here("MeridianFogwatchShop", (3, 7))
            actual = game.snapshot()
            check(actual["position"] == destination, "the pending slot resolved to the wrong location")
            check(actual["party"] == expected["party"] and actual["bag"] == expected["bag"],
                  "pending Continue changed the party or bag")
            game.frame("06-pending-continue")


def check_command(args, log, message):
    with log.open("w") as output:
        result = subprocess.run(args, stdout=output, stderr=subprocess.STDOUT, timeout=180)
    check(result.returncode == 0, f"{message}, see {log}")


def validate_content(source, engine, log):
    # The validator CLI defaults to its own checkout's engine. Bind the selected
    # engine so a per-ROM smoke run can also check an isolated build.
    loader = """
from pathlib import Path
import runpy
import sys
script, engine = sys.argv[1:]
sys.path.insert(0, str(Path(script).parent))
validate = runpy.run_path(script)["validate"]
validate.__globals__["ENGINE"] = Path(engine)
validate()
"""
    check_command([sys.executable, "-c", loader, source / "scripts/validate-content.py", engine],
                  log, "content validation failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, default=DEFAULT_ENGINE)
    parser.add_argument("--rom", type=Path, help="Defaults to ENGINE/pokeemerald.gba")
    parser.add_argument("--elf", type=Path, help="Defaults to the ROM path with an .elf suffix")
    parser.add_argument("--source", type=Path, default=ROOT, help="Project checkout matching the built game")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_LOCK)
    parser.add_argument("--runner", type=Path, default=ROOT / ".local/qa/mgba-capture")
    parser.add_argument("--out", type=Path, help="New evidence directory. Defaults to a new .local/qa/smoke-* folder.")
    args = parser.parse_args()
    start = monotonic()
    rom = args.rom or args.engine / "pokeemerald.gba"
    elf = args.elf or rom.with_suffix(".elf")
    out = args.out
    try:
        with phase("build inputs"):
            if out is None:
                parent = ROOT / ".local/qa"
                parent.mkdir(parents=True, exist_ok=True)
                out = Path(mkdtemp(prefix="smoke-", dir=parent))
            else:
                out.mkdir(parents=True)
            print(f"Evidence {out.resolve()}", flush=True)
            build = Build(elf, args.engine)
            image = rom.read_bytes()
            check(image[:len(build.image)] == build.image, f"{rom} does not match {elf}")
            print(f"ROM {sha256(image).hexdigest()}\nELF {sha256(elf.read_bytes()).hexdigest()}", flush=True)
            contract, layouts = extract(build)
            fmt = CARRY["Format"](contract, layouts)

        run_native(rom, build, fmt, contract, args.runner, out)
        with phase("content validator"):
            validate_content(args.source, args.engine.resolve(), out / "validate-content.log")
        with phase("save ID lock"):
            check_command([sys.executable, Path(__file__).with_name("save_lock.py"), "check",
                           "--engine", args.engine, "--elf", elf, "--manifest", args.manifest],
                          out / "save-lock.log", "save lock failed")
    except (SmokeError, ValueError, RuntimeError, OSError, subprocess.SubprocessError) as error:
        print(f"FAIL {error} ({monotonic() - start:.1f}s total)", file=sys.stderr, flush=True)
        return 1
    print(f"PASS smoke test ({monotonic() - start:.1f}s total)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

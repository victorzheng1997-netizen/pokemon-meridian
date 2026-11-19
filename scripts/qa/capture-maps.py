#!/usr/bin/env python3
"""Capture fixed-position mGBA frames from disposable Meridian save fixtures."""

import argparse
from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image

SCENES = {
    "home": (1, 5, 4),
    "home-exit": (1, 5, 8),
    "breakwater-square": (0, 15, 12),
    "breakwater-dock": (0, 18, 17),
    "breakwater-dock-end": (0, 18, 19),
    "seabell-pier-tip": (0, 18, 21),
    "seabell-quay": (0, 23, 17),
    "breakwater-beacon": (0, 10, 17),
    "breakwater-home-lane": (0, 7, 10),
    "breakwater-lab": (0, 17, 8),
    "breakwater-gate": (0, 27, 13),
    "lab": (2, 7, 8),
    "lab-counter": (2, 7, 7),
    "lab-wall": (2, 6, 5),
    "brackish-west": (3, 8, 14),
    "brackish-pool": (3, 16, 11),
    "brackish-bank": (3, 11, 11),
    "brackish-cove": (3, 25, 19),
    "brackish-station": (3, 29, 10),
    "brackish-station-front": (3, 30, 8),
    "route1-east-beach": (3, 34, 19),
    "route1-east-seam": (3, 34, 8),
    "station": (4, 7, 5),
    "station-door": (4, 7, 9),
    "causeway-west": (5, 13, 10),
    "route2-west-seam": (5, 2, 8),
    "causeway-bridge": (5, 23, 8),
    "causeway-landing": (5, 25, 12),
    "causeway-east": (5, 34, 14),
    "causeway-south-bank": (5, 30, 17),
    "causeway-south-grove": (5, 10, 17),
    "saltwick-entry": (6, 5, 16),
    "saltwick-square": (6, 17, 12),
    "saltwick-gym-front": (6, 17, 9),
    "saltbloom-gym-facade": (6, 17, 11),
    "saltwick-beds": (6, 17, 21),
    "saltwick-saltworks": (6, 8, 17),
    "saltbloom-sluice": (6, 14, 21),
    "saltbloom-drying-beds": (6, 28, 21),
    "saltbloom-south-bank": (6, 30, 20),
    "saltwick-cave": (6, 30, 9),
    "mart": (7, 6, 6),
    "clinic": (8, 7, 5),
    "gym-entry": (9, 7, 14),
    "gym-side-lane": (9, 6, 7),
    "gym-right-lane": (9, 13, 8),
    "gym-leader": (9, 7, 5),
    "gym-sparring-dais": (9, 6, 8),
    "cave-entry": (10, 14, 19),
    "cave-pool": (10, 13, 15),
    "cave-pool-north": (10, 15, 9),
    "cave-gate": (10, 24, 6),
    "cave-ledger": (10, 27, 3),
    "tidepool-shelf": (10, 7, 6),
    "tidetop-cave-mouth": (11, 7, 7),
    "tidetop-west-bank": (11, 16, 12),
    "tidetop-east-bank": (11, 27, 12),
    "tidetop-east-seam": (11, 40, 12),
    "reedbud-west-seam": (12, 1, 12),
    "reedbud-spine": (12, 16, 12),
    "reedbud-gym-facade": (12, 25, 11),
    "reedbud-sluice": (12, 20, 17),
    "reedbud-open-sluice": (12, 20, 17),
    "reedbud-sluice-tip": (12, 20, 22),
    "reedbud-east-seam": (12, 35, 12),
    "reedbud-clinic": (13, 7, 5),
    "reedbud-supply": (14, 6, 6),
    "reedbud-gym-entry": (15, 9, 13),
    "reedbud-gym-leader": (15, 9, 4),
    "sedge-west-seam": (16, 2, 12),
    "sedge-old-gauge": (16, 15, 7),
    "sedge-west-bank": (16, 18, 12),
    "sedge-east-bank": (16, 26, 12),
    "sedge-backwater": (16, 35, 9),
    "sedge-east-seam": (16, 44, 12),
    "cinder-west-seam": (17, 2, 12),
    "cinder-street": (17, 21, 12),
    "cinder-shed-facade": (17, 22, 11),
    "cinder-gym-facade": (17, 32, 11),
    "cinder-loading": (17, 21, 21),
    "cinder-freight": (17, 22, 17),
    "cinder-dock-tip": (17, 22, 25),
    "cinder-road-closure": (17, 36, 12),
    "cinder-north-cut": (17, 37, 8),
    "cinder-north-cut-open": (17, 37, 5),
    "cinder-clinic": (18, 7, 5),
    "cinder-supply": (19, 6, 6),
    "cinder-shed-entrance": (20, 9, 9),
    "cinder-shed-dispatch": (20, 9, 5),
    "cinder-gym-closed": (21, 9, 13),
    "cinder-gym-upper": (21, 13, 8),
    "cinder-gym-leader": (21, 9, 4),
    "saltbloom-brine-lane": (6, 3, 11),
    "saltbloom-brine-house": (22, 5, 4),
    "reedbud-field-lane": (12, 18, 9),
    "reedbud-field-house": (23, 7, 4),
    "reedbud-nursery": (12, 21, 24),
    "cinder-crew-yard": (17, 9, 18),
    "cinder-crew-house": (24, 8, 7),
    "kiln-road-south-seam": (25, 10, 24),
    "kiln-road-yard": (25, 20, 12),
    "kiln-road-north-seam": (25, 24, 2),
    "bellmouth-arrival": (26, 10, 23),
    "bellmouth-office-front": (26, 22, 17),
    "bellmouth-harbor": (26, 15, 10),
    "bellmouth-foghorn-gate": (26, 30, 19),
    "bellmouth-clinic": (27, 7, 5),
    "bellmouth-office": (28, 8, 6),
    "bellmouth-gym-front": (26, 28, 16),
    "bellmouth-gym-signal-rail": (29, 7, 11),
    "bellmouth-gym-arena": (29, 7, 5),
    "bellmouth-foghorn-open": (26, 32, 20),
    "foghorn-west-seam": (30, 1, 12),
    "foghorn-signal": (30, 9, 7),
    "foghorn-coast": (30, 21, 10),
    "foghorn-east-seam": (30, 34, 9),
    "wrackford-arrival": (31, 2, 13),
    "wrackford-clinic-front": (31, 7, 13),
    "wrackford-gym-front": (31, 22, 12),
    "wrackford-freight": (31, 32, 15),
    "wrackford-yard-closure": (31, 35, 10),
    "wrackford-dock-seam": (31, 38, 16),
    "dry-dock-arrival": (32, 2, 16),
    "dry-dock-sling": (32, 16, 14),
    "dry-dock-berth": (32, 12, 18),
    "dry-dock-device": (32, 14, 20),
    "wrackford-clinic": (33, 7, 5),
    "wrackford-gym-entry": (34, 8, 14),
    "wrackford-gym-closed": (34, 8, 11),
    "wrackford-gym-open": (34, 8, 11),
    "wrackford-gym-arena": (34, 8, 5),
    "wrackford-yard-open": (31, 35, 10),
    "wrackford-yard-seam": (31, 35, 1),
    "wrackyard-south-seam": (35, 6, 22),
    "wrackyard-lift": (35, 11, 10),
    "wrackyard-hull-turnout": (35, 6, 10),
    "wrackyard-cut": (35, 15, 14),
    "wrackyard-grass": (35, 29, 10),
    "wrackyard-east-seam": (35, 38, 9),
    "copperhold-west-seam": (36, 1, 22),
    "copperhold-clinic-front": (36, 11, 20),
    "copperhold-tram-closed": (36, 20, 19),
    "copperhold-tram-open": (36, 20, 19),
    "copperhold-relay-east": (36, 29, 21),
    "copperhold-tram-landing": (36, 20, 8),
    "copperhold-gym-front": (36, 15, 9),
    "copperhold-copperline": (36, 31, 9),
    "copperhold-clinic": (37, 7, 5),
    "copperhold-clinic-edge": (37, 12, 9),
    "copperhold-gym-entry": (38, 8, 14),
    "copperhold-gym-closed": (38, 8, 9),
    "copperhold-gym-open": (38, 8, 9),
    "copperhold-gym-arena": (38, 8, 5),
}

# These offsets belong to the pinned expansion save format. Extract sector
# lengths from the matching ELF/ROM pair instead of relying on struct sizes.
MAP_GROUP = 75
FLASH_SIZE = 0x20000
SAVE_SECTOR_COUNT = 28
SECTOR_SIZE = 0x1000
SECTOR_FOOTER = 0xFF4
SECTOR_SIGNATURE = 0x8012025
CONTINUE_WARP = 0xC
SAVE_FLAGS = 0x1270
BEFORE_STARTER = {"home", "home-exit", "lab", "lab-counter", "lab-wall", "breakwater-gate"}
ANIMATED = {
    "breakwater-dock", "seabell-pier-tip", "brackish-pool",
    "causeway-bridge", "causeway-landing", "causeway-south-bank", "saltwick-saltworks", "saltbloom-sluice",
    "cave-entry", "cave-pool", "cave-pool-north", "cave-gate",
    "tidetop-west-bank", "tidetop-east-bank", "reedbud-sluice", "reedbud-open-sluice",
    "sedge-west-bank", "sedge-east-bank", "cinder-loading", "bellmouth-harbor",
    "foghorn-signal", "foghorn-coast", "dry-dock-device",
    "wrackford-gym-closed", "wrackford-gym-open", "wrackford-gym-arena",
    "copperhold-gym-closed", "copperhold-gym-open", "copperhold-gym-arena",
}
DOCK_SCENES = {"wrackford-gym-open", "wrackford-gym-arena"}
COPPER_SCENES = {
    "copperhold-tram-open", "copperhold-tram-landing", "copperhold-gym-front",
    "copperhold-copperline", "copperhold-gym-open", "copperhold-gym-arena",
}
YARD_SCENES = {"wrackford-yard-open", "wrackford-yard-seam"} | {
    name for name in SCENES if name.startswith(("wrackyard-", "copperhold-")) and name not in COPPER_SCENES
}


def fixture(source, mapping, position, sector_sizes, early):
    data = bytearray(source[:FLASH_SIZE])
    if len(data) != FLASH_SIZE:
        raise ValueError("Expected a 128 KiB native flash save")
    slots = {}
    for base in range(0, SAVE_SECTOR_COUNT * SECTOR_SIZE, SECTOR_SIZE):
        sector, _, signature, counter = struct.unpack_from("<HHII", data, base + SECTOR_FOOTER)
        if signature == SECTOR_SIGNATURE:
            slots.setdefault(counter, {})[sector] = base
    complete = [counter for counter, sectors in slots.items() if set(sectors) == set(range(14))]
    if not complete:
        raise ValueError("No complete save slot")
    slot = slots[max(complete)]
    # Continue normally from the old save, then use the engine's continue
    # warp. This reloads the target map's native objects, layers and tiles.
    data[slot[0] + 9] |= 1
    data[slot[0] + 0x98:slot[0] + 0xA0] = bytes(8)
    struct.pack_into("<bbbxhh", data, slot[1] + CONTINUE_WARP, *mapping, -1, *position)
    touched = {0, 1}
    if early:
        for flag in (0x20, 0x860):
            # SaveBlock1 is split into full-size chunks across sectors 1-4, so
            # its flags do not sit at a fixed offset from sector 1.
            chunk, offset = divmod(SAVE_FLAGS + flag // 8, sector_sizes[1])
            data[slot[1 + chunk] + offset] &= ~(1 << (flag % 8))
            touched.add(1 + chunk)
    for sector in sorted(touched):
        base = slot[sector]
        words = struct.unpack_from(f"<{sector_sizes[sector] // 4}I", data, base)
        checksum = sum(words) & 0xFFFFFFFF
        struct.pack_into("<H", data, base + SECTOR_FOOTER + 2, ((checksum >> 16) + checksum) & 0xFFFF)
    return data


class Emulator:
    def __init__(self, process):
        self.process = process

    def command(self, command):
        self.process.stdin.write(command + "\n")
        self.process.stdin.flush()
        lines = []
        for line in self.process.stdout:
            if line.strip() == "done":
                return lines
            lines.append(line.strip())
        raise RuntimeError(f"mGBA stopped during {command}")

    def read(self, address, size):
        return bytes.fromhex(self.command(f"read {address:x} {size}")[-1])

    def capture(self, path):
        with TemporaryDirectory() as folder:
            ppm = Path(folder) / "frame.ppm"
            self.command(f"capture {ppm}")
            with Image.open(ppm) as frame:
                frame.save(path)


@contextmanager
def emulator(runner, rom, save):
    process = subprocess.Popen(
        [runner.resolve(), rom.resolve(), save.resolve()],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        env={**os.environ, "TZ": "UTC"},
    )
    try:
        if process.stdout.readline().strip() != "ready":
            raise RuntimeError("mGBA capture runner failed to start")
        yield Emulator(process)
    finally:
        if process.poll() is None:
            process.communicate("quit\n", timeout=5)


def capture(configuration):
    rom = configuration.rom.read_bytes()
    symbol_list = subprocess.check_output([configuration.nm, configuration.elf], text=True)
    symbols = {cols[2]: int(cols[0], 16) for line in symbol_list.splitlines() if len(cols := line.split()) == 3}
    overworld = {symbols["CB2_Overworld"], symbols["CB2_OverworldBasic"]}
    save_layout = symbols["sSaveSlotLayout"] - 0x08000000
    sizes = [struct.unpack_from("<HH", rom, save_layout + 4 * sector)[1] for sector in range(5)]
    early = configuration.save.read_bytes()
    shoal = configuration.badge_save.read_bytes()
    reed_path = getattr(configuration, "reed_save", None)
    kiln_path = getattr(configuration, "kiln_save", None)
    # Older callers supplied a single late-game fixture through --save
    # when selecting their own scenes.
    reed = reed_path.read_bytes() if reed_path else (early if not hasattr(configuration, "reed_save") else None)
    kiln = kiln_path.read_bytes() if kiln_path else (early if not hasattr(configuration, "kiln_save") else None)
    signal_path = getattr(configuration, "signal_save", None)
    dock_path = getattr(configuration, "dock_save", None)
    yard_path = getattr(configuration, "yard_save", None)
    copper_path = getattr(configuration, "copper_save", None)
    signal = signal_path.read_bytes() if signal_path else None
    dock = dock_path.read_bytes() if dock_path else None
    yard = yard_path.read_bytes() if yard_path else None
    copper = copper_path.read_bytes() if copper_path else None
    extra_fixtures = {name: (dock, "dock") for name in DOCK_SCENES}
    extra_fixtures.update({name: (yard, "yard") for name in YARD_SCENES})
    extra_fixtures.update({name: (copper, "copper") for name in COPPER_SCENES})
    output = configuration.output
    output.mkdir(parents=True, exist_ok=True)
    result = []
    with TemporaryDirectory() as folder:
        scenes = configuration.scenes or [
            name for name, (number, _, _) in SCENES.items()
            if (extra_fixtures[name][0] if name in extra_fixtures else
                signal if number >= 30 or name == "bellmouth-foghorn-open" else
                number <= 10 or reed and kiln)
        ]
        for scene in scenes:
            number, x, y = SCENES[scene]
            mapping = (MAP_GROUP, number)
            save = Path(folder) / "fixture.sav"
            if scene in extra_fixtures:
                source, stage = extra_fixtures[scene]
            elif number >= 30 or scene == "bellmouth-foghorn-open":
                source, stage = signal, "signal"
            elif number >= 25 or number == 21 or scene == "cinder-north-cut-open":
                source, stage = kiln, "kiln"
            elif scene == "cinder-gym-closed" or 16 <= number <= 20 or number == 24 or scene in {
                "reedbud-open-sluice", "reedbud-sluice-tip", "reedbud-east-seam", "reedbud-nursery",
            }:
                source, stage = reed, "reed"
            elif number == 15:
                source, stage = reed, "reed"
            elif number in (11, 12, 13, 14, 23) or scene == "cave-ledger":
                source, stage = shoal, "shoal"
            else:
                source, stage = early, "early"
            if source is None:
                raise ValueError(f"{scene} requires --{stage}-save")
            save.write_bytes(fixture(source, mapping, (x, y), sizes, scene in BEFORE_STARTER))
            with emulator(configuration.runner, configuration.rom, save) as gba:
                gba.command("run 0 200")
                gba.command("press 1 28 85")
                gba.command("run 0 115")
                block = int.from_bytes(gba.read(symbols["gSaveBlock1Ptr"], 4), "little")
                template = gba.read(symbols["gPlayerAvatar"] + 5, 1)[0]
                player = symbols["gObjectEvents"] + 36 * template + 16
                actual = tuple(coord - 7 for coord in struct.unpack("<hh", gba.read(player, 4)))
                if tuple(gba.read(block + 4, 2)) != mapping or actual != (x, y):
                    raise RuntimeError(f"{scene} did not load at {mapping} ({x}, {y})")
                names = []
                suffixes = ("", "-animation") if scene in ANIMATED else ("",)
                for suffix in suffixes:
                    if suffix:
                        # Capture a different phase of each native Gym animation.
                        if scene.startswith("copperhold-gym-"):
                            frames = 2
                        elif scene.startswith("wrackford-gym-"):
                            frames = 8
                        else:
                            frames = 24
                        gba.command(f"run 0 {frames}")
                    callback = int.from_bytes(gba.read(symbols["gMain"] + 4, 4), "little") & ~1
                    if callback not in overworld:
                        raise RuntimeError(f"{scene}{suffix} left the overworld before capture")
                    name = f"{scene}{suffix}.png"
                    gba.capture(output / name)
                    names.append(name)
                result.append({
                    "scene": scene, "map": mapping, "position": actual,
                    "fixture": "before-starter" if scene in BEFORE_STARTER else stage,
                    "images": names,
                })
    manifest = {"rom_sha256": sha256(rom).hexdigest(), "clock": "2025-01-01T12:00:00Z", "scenes": result}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Captured {len(result)} position-checked mGBA scenes to {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("rom", "elf", "save", "badge-save", "runner", "nm", "output"):
        parser.add_argument(f"--{name}", required=True, type=Path)
    parser.add_argument("--reed-save", type=Path, help="after the Reed Badge, before the gym shutters")
    parser.add_argument("--kiln-save", type=Path, help="after earning the Kiln Badge, with both gym shutters open")
    parser.add_argument("--signal-save", type=Path, help="after earning the Signal Badge and reading Pell's lead")
    parser.add_argument("--dock-save", type=Path, help="after opening Wrackford Gym's gangway")
    parser.add_argument("--yard-save", type=Path, help="after the Dock Badge, before repairing the tram or opening the test bay")
    parser.add_argument("--copper-save", type=Path, help="after repairing all three Copperhold relays and opening Halda's test bay")
    parser.add_argument("--scenes", nargs="+", choices=SCENES)
    capture(parser.parse_args())

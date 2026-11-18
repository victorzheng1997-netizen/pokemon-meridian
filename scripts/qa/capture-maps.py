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
    "station": (4, 7, 5),
    "station-door": (4, 7, 9),
    "causeway-west": (5, 13, 10),
    "causeway-bridge": (5, 23, 8),
    "causeway-landing": (5, 25, 12),
    "causeway-east": (5, 34, 14),
    "saltwick-entry": (6, 5, 16),
    "saltwick-square": (6, 17, 12),
    "saltwick-gym-front": (6, 17, 9),
    "saltwick-beds": (6, 17, 21),
    "saltwick-saltworks": (6, 8, 17),
    "saltbloom-sluice": (6, 14, 21),
    "saltbloom-drying-beds": (6, 28, 21),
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
    "causeway-bridge", "causeway-landing", "saltwick-saltworks", "saltbloom-sluice",
    "cave-entry", "cave-pool", "cave-pool-north", "cave-gate",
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
    if early:
        for flag in (0x20, 0x860):
            data[slot[1] + SAVE_FLAGS + flag // 8] &= ~(1 << (flag % 8))
    for sector, base in ((0, slot[0]), (1, slot[1])):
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
    sizes = [struct.unpack_from("<HH", rom, save_layout + 4 * sector)[1] for sector in (0, 1)]
    saves = (configuration.save.read_bytes(), configuration.badge_save.read_bytes())
    output = configuration.output
    output.mkdir(parents=True, exist_ok=True)
    result = []
    with TemporaryDirectory() as folder:
        for scene in configuration.scenes or SCENES:
            number, x, y = SCENES[scene]
            mapping = (MAP_GROUP, number)
            save = Path(folder) / "fixture.sav"
            source = saves[scene == "cave-ledger"]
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
                        gba.command("run 0 24")
                    callback = int.from_bytes(gba.read(symbols["gMain"] + 4, 4), "little") & ~1
                    if callback not in overworld:
                        raise RuntimeError(f"{scene}{suffix} left the overworld before capture")
                    name = f"{scene}{suffix}.png"
                    gba.capture(output / name)
                    names.append(name)
                result.append({"scene": scene, "map": mapping, "position": actual, "images": names})
    manifest = {"rom_sha256": sha256(rom).hexdigest(), "clock": "2025-01-01T12:00:00Z", "scenes": result}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Captured {len(result)} position-checked mGBA scenes to {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("rom", "elf", "save", "badge-save", "runner", "nm", "output"):
        parser.add_argument(f"--{name}", required=True, type=Path)
    parser.add_argument("--scenes", nargs="+", choices=SCENES)
    capture(parser.parse_args())

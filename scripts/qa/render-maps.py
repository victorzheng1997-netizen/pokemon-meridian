#!/usr/bin/env python3
"""Render complete, native-size Emerald layouts and stitch connected Meridian maps."""

import argparse
from collections import deque
from functools import cache
import json
from pathlib import Path
import re
import struct

from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[2]
TILE = 16
NAMES = {
    "MeridianBreakwater": "Seabell Town", "MeridianHome": "Player's Home",
    "MeridianLab": "Larch's Lab", "MeridianBrackish": "Route 1",
    "MeridianCenter": "Lantern Center", "MeridianCauseway": "Route 2",
    "MeridianSaltwick": "Saltbloom Town", "MeridianSaltwickMart": "Saltbloom Mart",
    "MeridianSaltwickClinic": "Saltbloom Clinic", "MeridianSaltwickGym": "Saltbloom Gym",
    "MeridianTideCaves": "Tidepool Cave", "MeridianTidetop": "Tidetop Trail",
    "MeridianReedbud": "Reedbud Town", "MeridianReedbudClinic": "Reedbud Clinic",
    "MeridianReedbudMart": "Reedbud Supply", "MeridianReedbudGym": "Reedbud Gym",
    "MeridianSedgeFlats": "Sedge Flats", "MeridianCinderQuay": "Cinder Quay",
    "MeridianCinderClinic": "Cinder Clinic", "MeridianCinderMart": "Quay Supply",
    "MeridianCinderShed": "Kiln Shed", "MeridianCinderGym": "Cinder Gym",
    "MeridianSaltwickBrineHouse": "Brine House", "MeridianReedbudFieldHouse": "Field House",
    "MeridianCinderCrewHouse": "Crew House",
    "MeridianKilnRoad": "Kiln Road", "MeridianBellmouth": "Bellmouth",
    "MeridianBellmouthClinic": "Bellmouth Clinic", "MeridianBellmouthOffice": "Shipping Records",
    "MeridianBellmouthGym": "Bellmouth Gym",
    "MeridianFoghornWalk": "Foghorn Walk", "MeridianWrackford": "Wrackford",
    "MeridianDryDock": "Dry Dock", "MeridianWrackfordClinic": "Wrackford Clinic",
    "MeridianWrackfordGym": "Wrackford Gym",
    "MeridianWrackyard": "Wrackyard", "MeridianCopperhold": "Copperhold",
    "MeridianCopperholdClinic": "Copperhold Clinic", "MeridianCopperholdGym": "Copperhold Gym",
    "MeridianCopperline": "Copperline", "MeridianHighmoor": "Highmoor",
    "MeridianHighmoorClinic": "Highmoor Clinic", "MeridianHighmoorGym": "Highmoor Gym",
    "MeridianSignalTower": "Signal Tower",
    "MeridianCloudstep": "Cloudstep Path", "MeridianColdrun": "Coldrun",
    "MeridianColdrunClinic": "Coldrun Clinic", "MeridianColdrunIcehouse": "Coldrun Icehouse",
    "MeridianColdrunGym": "Coldrun Gym",
}


@cache
def tileset(engine, name):
    definitions = engine / "src/data/tilesets/metatiles.h"
    symbol = name.removeprefix("gTileset_")
    # Building is an alias for InsideBuilding in the native tileset header.
    symbol = {"Building": "InsideBuilding"}.get(symbol, symbol)
    file = re.search(rf'gMetatiles_{symbol}\[\] = INCBIN_U16\("([^"]+)"\)', definitions.read_text())
    folder = (engine / file[1]).parent
    with Image.open(folder / "tiles.png") as image:
        pixels = image.copy()
    palettes = {}
    for path in (folder / "palettes").glob("*.pal"):
        palettes[int(path.stem)] = [
            tuple(map(int, line.split())) for line in path.read_text().splitlines()[3:]
        ]
    parts = tuple(struct.iter_unpack("<8H", (folder / "metatiles.bin").read_bytes()))
    return pixels, palettes, parts


@cache
def metatile(engine, primary, secondary, index):
    banks = [tileset(engine, name) for name in (primary, secondary)]
    bank, local = divmod(index, 512)
    parts = banks[bank][2][local]
    # This is a static, flattened background. Both native graphic layers are
    # drawn in order; priority against sprites and animated VRAM require mGBA.
    image = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 255))
    for slot, word in enumerate(parts):
        bank, tile = divmod(word & 0x3FF, 512)
        atlas = banks[bank][0]
        row, col = divmod(tile, atlas.width // 8)
        patch = atlas.crop((col * 8, row * 8, col * 8 + 8, row * 8 + 8))
        if word & 0x400:
            patch = ImageOps.mirror(patch)
        if word & 0x800:
            patch = ImageOps.flip(patch)
        palette = word >> 12
        colors = banks[palette >= 6][1][palette]
        layer = Image.new("RGBA", (8, 8))
        layer.putdata([(*colors[color], 255 if color else 0) for color in patch.tobytes()])
        image.alpha_composite(layer, (slot % 2 * 8, slot % 4 // 2 * 8))
    return image.convert("RGB")


def render(engine, source, layout):
    width, height = layout["width"], layout["height"]
    words = (source / layout["blockdata_filepath"]).read_bytes()
    if len(words) != width * height * 2:
        raise ValueError(f"{layout['id']}: layout size mismatch")
    image = Image.new("RGB", (width * TILE, height * TILE))
    for position, (word,) in enumerate(struct.iter_unpack("<H", words)):
        tile = metatile(engine, layout["primary_tileset"], layout["secondary_tileset"], word & 0x3FF)
        image.paste(tile, (position % width * TILE, position // width * TILE))
    return image


def stitch(maps, images, start):
    by_id = {area["id"]: area for area in maps.values()}
    positions = {start: (0, 0)}
    queue = deque([start])
    while queue:
        name = queue.popleft()
        x, y = positions[name]
        width, height = images[name].size
        for edge in maps[name]["connections"] or []:
            dest = by_id[edge["map"]]["name"]
            dest_width, dest_height = images[dest].size
            offset = edge["offset"] * TILE
            point = {
                "right": (x + width, y + offset), "left": (x - dest_width, y + offset),
                "up": (x + offset, y - dest_height), "down": (x + offset, y + height),
            }[edge["direction"]]
            if dest in positions:
                if positions[dest] != point:
                    raise ValueError(f"Contradictory placement for {dest}")
                continue
            positions[dest] = point
            queue.append(dest)
    left = min(x for x, _ in positions.values())
    top = min(y for _, y in positions.values())
    right = max(x + images[name].width for name, (x, _) in positions.items())
    bottom = max(y + images[name].height for name, (_, y) in positions.items())
    strip = Image.new("RGB", (right - left, bottom - top + 24), "#26343b")
    draw = ImageDraw.Draw(strip)
    for name, (x, y) in positions.items():
        strip.paste(images[name], (x - left, y - top + 24))
        draw.text((x - left + 5, 6), NAMES.get(name, name), fill="white")
    return strip


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--engine", type=Path, default=ROOT / ".local/engine")
    parser.add_argument("--reference", nargs="+", metavar="ENGINE_MAP")
    args = parser.parse_args()
    registry = json.loads((args.engine / "data/layouts/layouts.json").read_text())
    layouts = {layout["id"]: layout for layout in registry["layouts"]}
    source = args.engine if args.reference else ROOT / "game"
    folders = [source / "data/maps" / name for name in args.reference] if args.reference else (
        sorted((source / "data/maps").glob("Meridian*"))
    )
    maps = {folder.name: json.loads((folder / "map.json").read_text()) for folder in folders}
    args.output.mkdir(parents=True, exist_ok=True)
    images = {}
    for name, area in maps.items():
        layout = layouts[area["layout"]]
        layout_source = source if (source / layout["blockdata_filepath"]).exists() else args.engine
        images[name] = render(args.engine, layout_source, layout)
        images[name].save(args.output / f"{name}.png")
    if not args.reference:
        try:
            strips = [stitch(maps, images, start) for start in ("MeridianBreakwater", "MeridianTidetop")]
        except ValueError as exc:
            print(f"Skipping world-overview.png ({exc})")
            strips = None
        if strips:
            sides = [name for name, area in maps.items() if not area["connections"]]
            width = max(strip.width for strip in strips)
            columns = max(1, width // 180)
            rows = (len(sides) + columns - 1) // columns
            overview = Image.new("RGB", (width, sum(strip.height for strip in strips) + 56 + rows * 153), "#26343b")
            draw = ImageDraw.Draw(overview)
            overview.paste(strips[0], (0, 0))
            y = strips[0].height + 8
            draw.text((5, y), "Saltbloom cave entrance  >  Tidepool Cave & Shoal Badge gate  >  Tidetop Trail ladder", fill="white")
            y += 26
            overview.paste(strips[1], (0, y))
            y += strips[1].height + 22
            for index, name in enumerate(sides):
                row, column = divmod(index, columns)
                x, top = 5 + column * 180, y + row * 153
                thumbnail = ImageOps.contain(images[name], (170, 120))
                overview.paste(thumbnail, (x, top))
                draw.text((x, top + 124), NAMES.get(name, name), fill="white")
            overview.save(args.output / "world-overview.png")
    print(f"Rendered {len(images)} layouts to {args.output}")


if __name__ == "__main__":
    main()

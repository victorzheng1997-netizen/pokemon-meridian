#!/usr/bin/env python3
"""Advisory scan for incomplete native assemblies on Meridian's outdoor maps.

Run after `./scripts/build-rom --prepare`. Every finding is a candidate to
inspect in the full render and in mGBA, not an automatic failure.

Checks (General tileset):
  tree-cap        A complete 2x2 tree (0x1D4/1D5/1DC/1DD) with plain or tall
                  grass above and no canopy cap (0x1CE/0x1CF, tall grass
                  0x1C6/0x1C7). Native lone and edge trees always carry it.
  forest-tips     A 0x0C6/0x0C7 forest edge facing grass above without the
                  rounded tip row (0x00E/0x00F, tall grass 0x025).
  rock-base       A sand-base rock corner (0x090-0x092) standing on grass.
                  Use the grass-base row 0x078/0x079/0x07A instead.
  rock-mid-row    A mound side/bottom-left piece used in the middle of a run.
  hedge-fragment  A 0x0C7 cell with at most one forest neighbour.
  forest-in-sea   A 0x0C6/0x0C7 cell with open water (0x170) directly below and
                  no shore lip, which renders as trees growing in the sea.
  blocked-grass   Plain grass with collision that the player can see but never
                  enter (looks walkable, is not). Shown only when it touches
                  the map edge, where it reads as a path off the map.
"""

import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / ".local/engine"
GRASS, TALL = 0x001, 0x00D
TREE_TOP = (0x1D4, 0x1D5)
FOREST = {0x0C6, 0x0C7}
TREES = {0x1D4, 0x1D5, 0x1DC, 0x1DD, 0x1CE, 0x1CF, 0x1C6, 0x1C7}
WATER = {0x170}


def load(folder, registry):
    data = json.loads((folder / "map.json").read_text())
    layout = registry[data["layout"]]
    words = [w for (w,) in struct.iter_unpack("<H", (ROOT / "game" / layout["blockdata_filepath"]).read_bytes())]
    return data, layout, words


def scan(name, layout, words):
    w, h = layout["width"], layout["height"]

    def t(x, y):
        return words[y * w + x] & 0x3FF if 0 <= x < w and 0 <= y < h else None

    def col(x, y):
        return (words[y * w + x] >> 10) & 3

    found = []
    for y in range(h):
        for x in range(w):
            tile = t(x, y)
            if tile == 0x1D4 and t(x + 1, y) == 0x1D5 and y > 0 and t(x, y - 1) in (GRASS, TALL) and t(x + 1, y - 1) in (GRASS, TALL):
                found.append(("tree-cap", x, y))
            if tile in FOREST and y > 0 and t(x, y - 1) in (GRASS, TALL):
                found.append(("forest-tips", x, y))
            if tile in (0x090, 0x091, 0x092) and t(x, y + 1) in (GRASS, TALL, None):
                found.append(("rock-base", x, y))
            if tile == 0x078 and t(x - 1, y) in (0x079, 0x091) and t(x + 1, y) in (0x079, 0x091, 0x074):
                found.append(("rock-mid-row", x, y))
            if tile == 0x0C7:
                near = sum(t(x + dx, y + dy) in FOREST | TREES | {None} for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if near <= 1:
                    found.append(("hedge-fragment", x, y))
                if t(x, y + 1) in WATER:
                    found.append(("forest-in-sea", x, y))
            if tile == GRASS and col(x, y) and (x in (0, w - 1) or y in (0, h - 1)):
                found.append(("blocked-grass", x, y))
    return found


def main():
    registry = {l["id"]: l for l in json.loads((ENGINE / "data/layouts/layouts.json").read_text())["layouts"]}
    total = 0
    for folder in sorted((ROOT / "game/data/maps").glob("Meridian*")):
        data, layout, words = load(folder, registry)
        if layout["primary_tileset"] != "gTileset_General" or data["map_type"] == "MAP_TYPE_INDOOR" \
                or data["map_type"] == "MAP_TYPE_UNDERGROUND" or layout["secondary_tileset"] == "gTileset_Cave":
            continue
        found = scan(folder.name, layout, words)
        total += len(found)
        kinds = {}
        for kind, x, y in found:
            kinds.setdefault(kind, []).append((x, y))
        for kind, cells in sorted(kinds.items()):
            print(f"{folder.name} {kind}: {len(cells)} {cells[:12]}{' ...' if len(cells) > 12 else ''}")
    print(f"Assembly scan: {total} candidate(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

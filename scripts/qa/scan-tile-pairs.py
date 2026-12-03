#!/usr/bin/env python3
"""Advisory scan for broken assemblies on every Meridian layout, learned from native Emerald.

It learns which metatiles sit beside which in all native layouts (left/right and
above/below, keyed by tileset and tile id, ignoring collision and elevation). Then it
flags Meridian cells whose neighbour pairing never occurs natively, but only where the
native tile is an assembly piece, meaning it has few distinct neighbours on that side
(a desk half, a canopy tile, a rock cap). That's what catches half desks, cut trees,
props on the wrong floor colour and similar breaks that a whole-map score misses.

Tree rules. Tree tiles have too many native neighbours to count as assembly pieces, so
cut trees slip past the pair rule. For the General tileset's round trees and pines it also
learns each tile's structural sides: a side where at least 97% of its native neighbours are
from the same tree family (a body's cap above and base below, its other half beside it, a
pine top's trunk below). A Meridian neighbour on a structural side that occurs fewer than
twice natively is flagged: trunks with no crown, half trees, two left halves together,
floating pine tops and pine trunks under a cliff. A round tree's top crown directly under a path,
ledge, fence or roof is an accepted deviation (Vic, 2026-12-03) and isn't flagged.

Every finding is a candidate to inspect in a render crop and in mGBA, not a failure.

  scripts/qa/scan-tile-pairs.py [--strict N] [--min-uses N] [--either] [--no-trees] [--out report.md]
                                [--only NAME ...] [--override LAYOUT_NAME=path/to/map.bin]

By default a pair is flagged only when both tiles are assembly pieces that occur at least
5 times natively; on the old Kiln Shed that gives 10 hits including the half desk, and 0
on the rebuilt room. --either and a lower --min-uses widen the net.
--strict N  a tile counts as an assembly piece on a side when it has at most N
            distinct native neighbours there (default 4).
"""
import argparse
import json
import struct
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / ".local/engine"
DIRS = {"right": (1, 0), "down": (0, 1)}
SIDES = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
# Tree families by primary tileset. A tile's structural sides are learned, not listed.
ROUND_TREE = {0x1C6, 0x1C7, 0x1CE, 0x1CF, *range(0x1D4, 0x1E0), *range(0x1E4, 0x1F6), 0x1FC, 0x1FD}
PINE = {0x00E, 0x00F, 0x025, 0x0C6, 0x0C7, 0x0CE, 0x016, 0x017}
TREE_FAMILIES = {"gTileset_General": (ROUND_TREE, PINE)}
TREE_PURITY = 0.97  # share of native neighbours from the same family that makes a side structural
TREE_MIN_PAIR = 2  # a neighbour on a structural side needs this many native occurrences
# Sides checked whatever their purity: a trunk or body needs its crown above (pine stubs under cliffs).
FORCED_SIDES = {0x016: ["up"], 0x017: ["up"], 0x0C6: ["up"], 0x0C7: ["up"], 0x1DC: ["up"], 0x1DD: ["up"]}
# Accepted deviation (Vic, 2026-12-03): a round tree's top crown directly under a path, ledge, fence or
# roof, with no tip row. Emerald has no tip tile for most of those edges and it reads as a whole tree.
EXEMPT_SIDES = {(0x1D4, "up"), (0x1D5, "up"), (0x1D6, "up"), (0x1D7, "up")}


def words(path):
    b = path.read_bytes()
    return struct.unpack(f"<{len(b) // 2}H", b)


def layout_path(layout, key, overrides):
    if key == "blockdata_filepath" and layout["name"] in overrides:
        return Path(overrides[layout["name"]])
    rel = layout[key]
    for base in (ROOT / "game", ENGINE):
        p = base / rel
        if p.exists():
            return p
    return None


def tkey(layout, w):
    t = w & 0x3FF
    return (layout["primary_tileset"] if t < 0x200 else layout["secondary_tileset"], t)


def family(layout, t):
    for fam in TREE_FAMILIES.get(layout["primary_tileset"], ()):
        if t < 0x200 and t in fam:
            return fam
    return None


def tree_hits(layout, d, W, H, tree_sides, tree_nb):
    """Cells of a tree family with a neighbour on a structural side that native maps don't use."""
    ts = layout["primary_tileset"]
    hits = {}
    for y in range(H):
        for x in range(W):
            t = d[y * W + x] & 0x3FF
            for side in tree_sides.get((ts, t), ()):
                dx, dy = SIDES[side]
                X, Y = x + dx, y + dy
                if not (0 <= X < W and 0 <= Y < H):
                    continue
                u = d[Y * W + X] & 0x3FF
                if tree_nb[(ts, t, side)].get(u, 0) >= TREE_MIN_PAIR:
                    continue
                # written in reading order, like the pair findings
                pair = {"up": f"{u:03X}↓{t:03X}", "down": f"{t:03X}↓{u:03X}",
                        "left": f"{u:03X}→{t:03X}", "right": f"{t:03X}→{u:03X}"}[side]
                hits.setdefault((x, y), []).append(f"tree {pair}")
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", type=int, default=4)
    ap.add_argument("--either", action="store_true", help="flag when either tile is an assembly piece (many more, noisier hits)")
    ap.add_argument("--min-uses", type=int, default=5, help="a tile's neighbour rule counts only if it occurs this often natively")
    ap.add_argument("--no-trees", action="store_true", help="skip the tree and pine completeness rules")
    ap.add_argument("--out")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--override", nargs="*", default=[])
    a = ap.parse_args()
    overrides = dict(o.split("=", 1) for o in a.override)
    layouts = [l for l in json.loads((ENGINE / "data/layouts/layouts.json").read_text())["layouts"] if "name" in l]

    # learn native neighbours; nb[dir][tile] = set of neighbour tiles, rb = reverse direction
    nb = {d: defaultdict(set) for d in DIRS}
    rb = {d: defaultdict(set) for d in DIRS}
    seen = set()
    uses = defaultdict(int)
    tree_nb = defaultdict(lambda: defaultdict(int))  # (tileset, tile, side) -> neighbour -> native count
    for l in layouts:
        if l["name"].startswith("Meridian"):
            continue
        p = layout_path(l, "blockdata_filepath", {})
        if not p:
            continue
        W, H = l["width"], l["height"]
        d = words(p)
        if len(d) < W * H:
            continue
        for y in range(H):
            for x in range(W):
                k = tkey(l, d[y * W + x])
                seen.add(k)
                uses[k] += 1
                for dn, (dx, dy) in DIRS.items():
                    X, Y = x + dx, y + dy
                    if X < W and Y < H:
                        k2 = tkey(l, d[Y * W + X])
                        nb[dn][k].add(k2)
                        rb[dn][k2].add(k)
                t = d[y * W + x] & 0x3FF
                if family(l, t):
                    for side, (dx, dy) in SIDES.items():
                        X, Y = x + dx, y + dy
                        if 0 <= X < W and 0 <= Y < H:
                            tree_nb[(l["primary_tileset"], t, side)][d[Y * W + X] & 0x3FF] += 1
    tree_sides = defaultdict(list)
    if not a.no_trees:
        for (ts, t, side), c in list(tree_nb.items()):
            fam = next(f for f in TREE_FAMILIES[ts] if t in f)
            total = sum(c.values())
            if (t, side) in EXEMPT_SIDES:
                continue
            if side in FORCED_SIDES.get(t, ()) or (
                    uses[(ts, t)] >= a.min_uses and sum(v for u, v in c.items() if u in fam) >= TREE_PURITY * total):
                tree_sides[(ts, t)].append(side)

    lines = ["# Tile-pair scan", "", f"Assembly threshold: at most {a.strict} distinct native neighbours on a side.", ""]
    total = 0
    total_groups = [0]
    for l in sorted(layouts, key=lambda l: l["name"]):
        name = l["name"].removesuffix("_Layout")
        if not l["name"].startswith("Meridian") or (a.only and name not in a.only):
            continue
        p = layout_path(l, "blockdata_filepath", overrides)
        if not p:
            continue
        W, H = l["width"], l["height"]
        d = words(p)
        hits, unseen = {}, set()
        for y in range(H):
            for x in range(W):
                k = tkey(l, d[y * W + x])
                if k not in seen:
                    unseen.add((x, y, k[1]))
                    continue
                for dn, (dx, dy) in DIRS.items():
                    X, Y = x + dx, y + dy
                    if X >= W or Y >= H:
                        continue
                    k2 = tkey(l, d[Y * W + X])
                    if k2 not in seen or k2 in nb[dn][k]:
                        continue
                    # never paired natively; flag when either side is a constrained assembly piece
                    c1 = len(nb[dn][k]) <= a.strict and uses[k] >= a.min_uses
                    c2 = len(rb[dn][k2]) <= a.strict and uses[k2] >= a.min_uses
                    if (c1 or c2) if a.either else (c1 and c2):
                        hits.setdefault((x, y), []).append(f"{k[1]:03X}{'→' if dn == 'right' else '↓'}{k2[1]:03X}")
        if tree_sides:
            for cell, why in tree_hits(l, d, W, H, tree_sides, tree_nb).items():
                hits.setdefault(cell, []).extend(why)
        if not hits and not unseen:
            continue
        total += len(hits)
        lines.append(f"## {name} ({len(hits)} suspect cells, {len(unseen)} tiles never used natively)")
        total_groups[0] += len({w for why in hits.values() for w in why})
        groups = defaultdict(list)  # one finding per pairing, so a repeated seam is reviewed once
        for (x, y), why in hits.items():
            for w in why:
                groups[w].append((x, y))
        for w, cells in sorted(groups.items(), key=lambda kv: (min(c[1] for c in kv[1]), min(c[0] for c in kv[1]))):
            xs, ys = [c[0] for c in cells], [c[1] for c in cells]
            at = f"({cells[0][0]}, {cells[0][1]})" if len(cells) == 1 else f"×{len(cells)} in ({min(xs)}–{max(xs)}, {min(ys)}–{max(ys)})"
            lines.append(f"- {w} {at}")
        if unseen:
            lines.append("- never used natively: " + " ".join(f"({x},{y}) {t:03X}" for x, y, t in sorted(unseen)[:20]))
        lines.append("")
    lines.insert(3, f"Total suspect cells: {total}, in {total_groups[0]} distinct pairings")
    text = "\n".join(lines) + "\n"
    if a.out:
        Path(a.out).write_text(text)
        print(f"{total} suspect cells in {total_groups[0]} pairings; report at {a.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()

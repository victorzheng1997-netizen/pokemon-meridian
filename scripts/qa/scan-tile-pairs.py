#!/usr/bin/env python3
"""Advisory scan for broken assemblies on every Meridian layout, learned from native Emerald.

It learns which metatiles sit beside which in all native layouts (left/right and
above/below, keyed by tileset and tile id, ignoring collision and elevation). Then it
flags Meridian cells whose neighbour pairing never occurs natively, but only where the
native tile is an assembly piece, meaning it has few distinct neighbours on that side
(a desk half, a canopy tile, a rock cap). That's what catches half desks, cut trees,
props on the wrong floor colour and similar breaks that a whole-map score misses.

Every finding is a candidate to inspect in a render crop and in mGBA, not a failure.

  scripts/qa/scan-tile-pairs.py [--strict N] [--min-uses N] [--either] [--out report.md] [--only NAME ...]
                                [--override LAYOUT_NAME=path/to/map.bin]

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", type=int, default=4)
    ap.add_argument("--either", action="store_true", help="flag when either tile is an assembly piece (many more, noisier hits)")
    ap.add_argument("--min-uses", type=int, default=5, help="a tile's neighbour rule counts only if it occurs this often natively")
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

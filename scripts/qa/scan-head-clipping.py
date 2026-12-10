"""Walkable cells where a top-layer deck/bridge edge above would draw over the player.

The player sprite has priority 2 below height 4 and priority 1 at height 4; a NORMAL-layer
metatile's top layer is BG1 (priority 1), so standing below one at height != 4 hides the torso.
Checks every walkable cell whose north neighbour is a NORMAL-layer tile with an opaque top layer
that native Emerald never puts above a walkable height-3 cell.
"""
import json, struct, sys, importlib.util
from collections import Counter
from pathlib import Path
spec = importlib.util.spec_from_file_location('scan', Path(__file__).with_name('scan-blocked-steps.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
def top_opaque(l, mt):
    ts = l['primary_tileset'] if mt < 512 else l['secondary_tileset']
    if ts not in S._meta: S._meta[ts] = S.tileset_meta(ts)
    if ts not in S._attr: S._attr[ts] = S.tileset_attrs(ts)
    i = mt % 512
    if i >= len(S._meta[ts]): return False
    return (S._attr[ts][i] >> 12) == 0 and any(w & 0x3FF for w in S._meta[ts][i][4:])
# native reference: (tileset, metatile above) pairs seen above walkable non-4 cells natively
native = Counter()
for name, m, l in S.maps(S.E / 'data/maps'):
    if name.startswith('Meridian'): continue
    try: v = S.words(l)
    except Exception: continue
    W = l['width']
    for i, w in enumerate(v):
        y = i // W
        if y == 0 or (w >> 10) & 3 or (w >> 12) == 4: continue
        a = v[i - W] & 0x3FF
        if top_opaque(l, a): native[(l['primary_tileset'] if a < 512 else l['secondary_tileset'], a)] += 1
out = []
for name, m, l in S.maps(S.R / 'game/data/maps'):
    _, reach, v, W = S.scan(m, l)
    for (x, y) in sorted(reach):
        if y == 0: continue
        w = v[y * W + x]
        if (w >> 12) == 4: continue
        a = v[(y - 1) * W + x] & 0x3FF
        key = (l['primary_tileset'] if a < 512 else l['secondary_tileset'], a)
        if top_opaque(l, a) and native[key] == 0:
            out.append((name, x, y, '%03X' % a, w >> 12))
for r in out: print(*r)
print(len(out), 'cells')

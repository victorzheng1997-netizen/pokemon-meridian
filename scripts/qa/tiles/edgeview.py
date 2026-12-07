"""Cells near a map connection that look different when drawn with the neighbour's tilesets.
Emerald draws the neighbour's cells with the CURRENT map's tilesets, and keeps those tilemap
entries after you cross, so such cells show garbage. Usage: seams.py [REV]  (REV = git rev for layouts, default working tree)"""
import json, re, struct, subprocess, sys, glob
from pathlib import Path
from PIL import Image
REV = sys.argv[1] if len(sys.argv) > 1 else None
E = Path('.local/engine'); G = Path('game')
layouts = {l['id']: l for l in json.load(open(E/'data/layouts/layouts.json'))['layouts'] if 'id' in l}
def tsdir(sym): return re.sub(r'(?<!^)(?=[A-Z])', '_', sym.replace('gTileset_', '')).lower()
def tsfile(kind, d, f):
    g = G/'data/tilesets'/kind/d/f
    return g if g.exists() else E/'data/tilesets'/kind/d/f
cache = {}
def tileset(kind, d):
    k = (kind, d)
    if k in cache: return cache[k]
    m = tsfile(kind, d, 'metatiles.bin').read_bytes()
    im = Image.open(tsfile(kind, d, 'tiles.png')); w, h = im.size; px = im.load()
    tiles = [bytes(px[tx*8+x, ty*8+y] & 15 for y in range(8) for x in range(8)) for ty in range(h//8) for tx in range(w//8)]
    pals = []
    for i in range(16):
        p = tsfile(kind, d, f'palettes/{i:02}.pal')
        pals.append(p.read_text().split('\n')[3:19] if p.exists() else None)
    cache[k] = (m, tiles, pals); return cache[k]
def look(L, mt):
    """What metatile mt looks like under layout L's tilesets: tuple of (pixels, palette colours) per entry."""
    P = tileset('primary', tsdir(L['primary_tileset'])); S = tileset('secondary', tsdir(L['secondary_tileset']))
    src = P if mt < 0x200 else S; idx = mt if mt < 0x200 else mt - 0x200
    m = src[0]
    if idx*16+16 > len(m): return ('missing',)
    img = [[None]*16 for _ in range(16)]
    for n, t in enumerate(struct.unpack('<8H', m[idx*16:idx*16+16])):
        ti, pal = t & 0x3ff, t >> 12
        tl = P[1][ti] if ti < 512 else (S[1][ti-512] if ti-512 < len(S[1]) else None)
        pc = (P if pal < 6 else S)[2][pal] or []
        hf, vf = t & 0x400, t & 0x800
        ox, oy = (n % 2) * 8, ((n % 4) // 2) * 8
        for y in range(8):
            for x in range(8):
                c = tl[(7-y if vf else y)*8 + (7-x if hf else x)] if tl else 0
                if n >= 4 and c == 0: continue   # top layer: colour 0 is transparent
                img[oy+y][ox+x] = pc[c] if c < len(pc) else None
    return tuple(tuple(r) for r in img)
def blocks(L):
    p = L['blockdata_filepath']
    for base in (G, E):
        f = base/p
        if f.exists():
            if REV and base == G:
                try: return subprocess.run(['git', 'show', f'{REV}:{f}'], capture_output=True, check=True).stdout
                except subprocess.CalledProcessError: pass
            return f.read_bytes()
maps = {}
for f in glob.glob(str(G/'data/maps/*/map.json')):
    j = json.load(open(f)); maps[j['id']] = j
# Drawn region seen from the neighbour: 7 metatiles sideways, 5 below the player, 4 above, plus a 1-cell
# drawing margin that matters only without a redraw on crossing. --visible drops the margin.
VIS = '--visible' in sys.argv
if VIS: sys.argv.remove('--visible')
REV = sys.argv[1] if len(sys.argv) > 1 else None
DH = 7 if VIS else 8
DOWN_INTO = 5 if VIS else 6   # player in the map above looks down into this map
UP_INTO = 4 if VIS else 5     # player in the map below looks up into this map
def standable(bb, w, h):
    """Collision-free cells the player can reach: components that hold some land (not only water,
    elevation 1), so a walled-in moat with no shore to surf from doesn't count."""
    val = lambda x, y: struct.unpack('<H', bb[(y*w+x)*2:(y*w+x)*2+2])[0]
    free = {(x, y) for y in range(h) for x in range(w) if not (val(x, y) >> 10) & 3}
    seen, keep = set(), set()
    for c in free:
        if c in seen: continue
        comp, stack = [], [c]; seen.add(c)
        while stack:
            x, y = stack.pop(); comp.append((x, y))
            for n in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if n in free and n not in seen: seen.add(n); stack.append(n)
        if any(val(x, y) >> 12 != 1 for x, y in comp): keep.update(comp)
    return keep

bad = {}
for j in maps.values():
    A = layouts[j['layout']]; ab = blocks(A); W, H = A['width'], A['height']
    for c in j.get('connections') or []:
        nb = maps.get(c['map'])
        if not nb: continue
        B = layouts[nb['layout']]; o = int(c['offset']); d = c['direction']
        bw, bh = B['width'], B['height']
        if VIS:
            # cells of A on screen while the player stands on a walkable cell of B
            bb = blocks(B); cells = set()
            open_ = standable(bb, bw, bh)
            for by in range(bh):
                for bx in range(bw):
                    if (bx, by) not in open_: continue
                    if d == 'left': px, py = bx - bw, by + o
                    elif d == 'right': px, py = W + bx, by + o
                    elif d == 'up': px, py = bx + o, by - bh
                    else: px, py = bx + o, H + by
                    if px < -DH - 1 or px > W + DH or py < -6 or py > H + 5: continue
                    for y in range(max(0, py - 4), min(H, py + 6)):
                        for x in range(max(0, px - 7), min(W, px + 8)):
                            cells.add((x, y))
            xs = ys = None
        elif d in ('left', 'right'):
            xs = range(0, DH) if d == "left" else range(W - DH, W); ys = range(max(0, o - 5), min(H, o + bh + 5))
        else:
            ys = range(0, DOWN_INTO) if d == "up" else range(H - UP_INTO, H); xs = range(max(0, o - DH), min(W, o + bw + DH))
        if xs is not None: cells = {(x, y) for y in ys for x in xs}
        for x, y in sorted(cells, key=lambda c: (c[1], c[0])):
                mt = struct.unpack('<H', ab[(y*W+x)*2:(y*W+x)*2+2])[0] & 0x3ff
                if look(A, mt) != look(B, mt):
                    bad.setdefault((j['id'], c['map']), []).append((x, y, hex(mt)))
json.dump({f"{a}|{b}": v for (a, b), v in bad.items()}, open(".local/qa/tiles/edgeview-" + (REV or "now") + ".json", "w"))
for (a, b), cells in sorted(bad.items()):
    print(f"{a[13:]} seen from {b[13:]}: {len(cells)} cells  e.g. {cells[:6]}")
print('TOTAL', sum(len(v) for v in bad.values()), 'cells on', len(bad), 'seams')

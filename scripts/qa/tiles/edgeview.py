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
    out = []
    for t in struct.unpack('<8H', m[idx*16:idx*16+16]):
        ti, pal = t & 0x3ff, t >> 12
        tl = P[1][ti] if ti < 512 else (S[1][ti-512] if ti-512 < len(S[1]) else None)
        pc = (P if pal < 6 else S)[2][pal]
        out.append((tl, tuple(pc) if pc else None, t & 0xc00))
    return tuple(out)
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
D = 8
bad = {}
for j in maps.values():
    A = layouts[j['layout']]; ab = blocks(A); W, H = A['width'], A['height']
    for c in j.get('connections') or []:
        nb = maps.get(c['map'])
        if not nb: continue
        B = layouts[nb['layout']]; o = int(c['offset']); d = c['direction']
        bw, bh = B['width'], B['height']
        if d in ('left', 'right'):
            xs = range(0, D) if d == 'left' else range(W - D, W); ys = range(max(0, o - D), min(H, o + bh + D))
        else:
            ys = range(0, D) if d == 'up' else range(H - D, H); xs = range(max(0, o - D), min(W, o + bw + D))
        for y in ys:
            for x in xs:
                mt = struct.unpack('<H', ab[(y*W+x)*2:(y*W+x)*2+2])[0] & 0x3ff
                if look(A, mt) != look(B, mt):
                    bad.setdefault((j['id'], c['map']), []).append((x, y, hex(mt)))
json.dump({f"{a}|{b}": v for (a, b), v in bad.items()}, open(".local/qa/tiles/edgeview-" + (REV or "now") + ".json", "w"))
for (a, b), cells in sorted(bad.items()):
    print(f"{a[13:]} seen from {b[13:]}: {len(cells)} cells  e.g. {cells[:6]}")
print('TOTAL', sum(len(v) for v in bad.values()), 'cells on', len(bad), 'seams')

"""Find tiles that the engine overwrites at runtime: door animations (last 16 secondary tiles)
and tileset animations. Flags tiles whose art differs from native Emerald inside those zones,
and lists the metatiles and layouts that show them."""
import re, struct, json, sys
from pathlib import Path
from PIL import Image
R = Path('.'); NAT = Path('.local/qa/tiles/native')  # git -C .local/engine archive HEAD data/tilesets | tar -x -C .local/qa/tiles/native
anims = Path('.local/engine/src/tileset_anims.c').read_text()
# map anim function -> (tileset key, start, count)
zones = {}
FRLG_ONLY = ('Frlg', 'Water_Current_LandWatersEdge', 'SandWatersEdge')
for m in re.finditer(r'QueueAnimTiles_(([A-Za-z]+?)_[A-Za-z0-9_]+)\(u16 timer\)\s*\{(.*?)\n\}', anims, re.S):
    if any(f in m.group(1) for f in FRLG_ONLY): continue
    name, body = m.group(2), m.group(3)
    for o in re.finditer(r'TILE_OFFSET_4BPP\((NUM_TILES_IN_PRIMARY \+ )?(\d+)\)\), *(\d+) \* TILE_SIZE_4BPP', body):
        sec = bool(o.group(1)); start = int(o.group(2)); n = int(o.group(3))
        zones.setdefault(name.lower(), []).append((sec, start, n))
def tiles(p):
    im = Image.open(p); w, h = im.size; px = im.load() if im.mode == 'P' else im.convert('P').load()
    out = []
    for ty in range(h // 8):
        for tx in range(w // 8):
            out.append(bytes(px[tx*8+x, ty*8+y] & 15 for y in range(8) for x in range(8)))
    return out
def key(name):  # tileset dir -> anim key
    return name.replace('_', '').lower()
layouts = json.load(open('.local/engine/data/layouts/layouts.json'))['layouts']
def tsdir(sym):  # gTileset_Slateport -> slateport
    return re.sub(r'(?<!^)(?=[A-Z])', '_', sym.replace('gTileset_', '')).lower()
report = []
for kind in ('primary', 'secondary'):
    for d in sorted((Path('.local/engine/data/tilesets')/kind).iterdir()):
        if not d.is_dir(): continue
        def src(f):
            g = R/'game/data/tilesets'/kind/d.name/f
            return g if g.exists() else d/f
        if not src('tiles.png').exists() or not src('metatiles.bin').exists(): continue
        mine = tiles(src('tiles.png')); nat_p = NAT/'data/tilesets'/kind/d.name/'tiles.png'
        nat = tiles(nat_p) if nat_p.exists() else []
        changed = {i for i in range(len(mine)) if i >= len(nat) or mine[i] != nat[i]}
        risky = {}
        if kind == 'secondary':
            for i in range(496, 512):
                if i in changed: risky[i] = 'door animation'
        k = key(d.name)
        for sec, start, n in zones.get(k, []):
            if sec != (kind == 'secondary'): continue
            for i in range(start, start + n):
                if i in changed: risky[i] = f'{d.name} tile animation'
        if kind == 'secondary' and len(mine) > 512: report.append((d.name, 'TOO MANY TILES', len(mine)))
        if not risky: continue
        m = src('metatiles.bin').read_bytes(); base = 0 if kind == 'primary' else 512
        mts = {}
        for j in range(len(m)//16):
            for t in struct.unpack('<8H', m[j*16:j*16+16]):
                ti = (t & 0x3ff) - base
                if ti in risky: mts.setdefault(j + (0 if kind == 'primary' else 0x200), set()).add(ti)
        # which layouts use those metatiles
        users = {}
        for L in layouts:
            if not L.get('blockdata_filepath'): continue
            if tsdir(L['primary_tileset' if kind == 'primary' else 'secondary_tileset']) != d.name: continue
            bp = R/'game'/L['blockdata_filepath']
            if not bp.exists(): bp = Path('.local/engine')/L['blockdata_filepath']
            if not bp.exists(): continue
            b = bp.read_bytes(); w = L['width']
            for c in range(len(b)//2):
                mt = struct.unpack('<H', b[c*2:c*2+2])[0] & 0x3ff
                if mt in mts: users.setdefault(L['name'].replace('_Layout',''), []).append((c % w, c // w, hex(mt)))
        report.append((d.name, kind, sorted(risky.items()), {hex(k): sorted(v) for k, v in mts.items()}, {u: v[:6] + (['...%d' % len(v)] if len(v) > 6 else []) for u, v in users.items()}))
for r in report: print(json.dumps(r, default=list)); print()

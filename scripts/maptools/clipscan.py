"""Whole-game invisible-wall scan.

Simulates the engine's land movement rules (collision bits, elevation mismatch,
ledges, water) from every reachable cell of every Meridian map, records each
blocked step, and flags the ones that look walkable using native Emerald usage
as the reference. Run once over native maps to calibrate.
"""
import json, re, struct, sys
from collections import defaultdict, deque, Counter
from pathlib import Path

R = Path(__file__).resolve().parents[2]
E = R / '.local/engine'

def behaviors():
    src = (E / 'include/constants/metatile_behaviors.h').read_text()
    body = src[src.index('enum'):]
    names, n = {}, 0
    for line in body.splitlines():
        m = re.match(r'\s*(MB_\w+)(\s*=\s*(\w+))?,', line)
        if m:
            if m.group(3): n = int(m.group(3), 0)
            names[m.group(1)] = n; n += 1
    return names
MB = behaviors()
INV = {v: k for k, v in MB.items()}
WATER = {k for k in MB if any(s in k for s in ('WATER', 'WATERFALL', 'CURRENT', 'NO_SURFACING'))} - {'MB_SHALLOW_WATER', 'MB_PUDDLE'}
JUMP = {'MB_JUMP_EAST': (1, 0), 'MB_JUMP_WEST': (-1, 0), 'MB_JUMP_NORTH': (0, -1), 'MB_JUMP_SOUTH': (0, 1)}

HDR = (E / 'src/data/tilesets/metatiles.h').read_text()
def tileset_attrs(name):
    sym = {'Building': 'InsideBuilding'}.get(name.removeprefix('gTileset_'), name.removeprefix('gTileset_'))
    m = re.search(rf'gMetatileAttributes_{sym}\[\] = INCBIN_U16\("([^"]+)"\)', HDR)
    if not m: return ()
    rel = m[1]
    over = R / 'game' / rel
    b = (over if over.exists() else E / rel).read_bytes()
    return struct.unpack('<%dH' % (len(b) // 2), b)
def tileset_meta(name):
    sym = {'Building': 'InsideBuilding'}.get(name.removeprefix('gTileset_'), name.removeprefix('gTileset_'))
    m = re.search(rf'gMetatiles_{sym}\[\] = INCBIN_U16\("([^"]+)"\)', HDR)
    if not m: return []
    over = R / 'game' / m[1]
    b = (over if over.exists() else E / m[1]).read_bytes()
    return list(struct.iter_unpack('<8H', b))
_meta = {}
def overhang(layout, mt):
    """True when the metatile draws a top layer over sprites (roof edges, treetops):
    natively passable because the player walks behind it, so never an invisible wall."""
    ts = layout['primary_tileset'] if mt < 512 else layout['secondary_tileset']
    if ts not in _meta: _meta[ts] = tileset_meta(ts)
    if ts not in _attr: _attr[ts] = tileset_attrs(ts)
    i = mt % 512
    if i >= len(_meta[ts]): return False
    layer = _attr[ts][i] >> 12
    top = _meta[ts][i][4:]
    return layer in (0, 2) and any(w & 0x3FF for w in top)
_attr = {}
def behavior(layout, mt):
    ts = layout['primary_tileset'] if mt < 512 else layout['secondary_tileset']
    if ts not in _attr: _attr[ts] = tileset_attrs(ts)
    a = _attr[ts]; i = mt % 512
    return INV.get(a[i] & 0xFF, '?') if i < len(a) else '?'

LAYOUTS = {l['id']: l for l in json.load(open(E / 'data/layouts/layouts.json'))['layouts'] if 'id' in l}
def words(l):
    p = R / 'game' / l['blockdata_filepath']
    if not p.exists(): p = E / l['blockdata_filepath']
    b = p.read_bytes(); return struct.unpack('<%dH' % (len(b) // 2), b)

DIRS = {'N': (0, -1), 'S': (0, 1), 'W': (-1, 0), 'E': (1, 0)}
EDGE = {'up': 'N', 'down': 'S', 'left': 'W', 'right': 'E'}

def scan(mapjson, layout):
    W, H = layout['width'], layout['height']; v = words(layout)
    def cell(x, y):
        w = v[y * W + x]; return w & 0x3FF, (w >> 10) & 3, w >> 12
    starts = set()
    for wp in mapjson.get('warp_events', []): starts.add((wp['x'], wp['y']))
    for o in mapjson.get('object_events', []) + mapjson.get('coord_events', []):
        if 'x' in o: starts.add((o['x'], o['y']))
    for c in mapjson.get('connections') or []:
        d = EDGE.get(c['direction'])
        if not d: continue
        rng = [(x, 0) for x in range(W)] if d == 'N' else [(x, H - 1) for x in range(W)] if d == 'S' else [(0, y) for y in range(H)] if d == 'W' else [(W - 1, y) for y in range(H)]
        starts.update(rng)
    seen = set(); q = deque()
    for (x, y) in starts:
        if 0 <= x < W and 0 <= y < H:
            mt, col, z = cell(x, y)
            if col == 0 and behavior(layout, mt) not in WATER:
                s = (x, y, z if z != 15 else 3); seen.add(s); q.append(s)
    blocked = []
    while q:
        x, y, z = q.popleft()
        for d, (dx, dy) in DIRS.items():
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H): continue
            mt, col, tz = cell(nx, ny); b = behavior(layout, mt)
            if b in JUMP:
                if JUMP[b] == (dx, dy):
                    jx, jy = nx + dx, ny + dy
                    if 0 <= jx < W and 0 <= jy < H:
                        m2, c2, z2 = cell(jx, jy)
                        if c2 == 0:
                            s = (jx, jy, z2 if z2 != 15 else z)
                            if s not in seen: seen.add(s); q.append(s)
                continue
            if b in WATER: continue
            if b.startswith('MB_IMPASSABLE'): continue
            cb = behavior(layout, cell(x, y)[0])
            if cb.startswith('MB_IMPASSABLE'):
                pass
            if col:
                blocked.append(('COLL', x, y, d, nx, ny, mt, tz, z)); continue
            if z not in (0,) and tz not in (0, 15) and tz != z:
                blocked.append(('ELEV', x, y, d, nx, ny, mt, tz, z)); continue
            s = (nx, ny, tz if tz != 15 else z)
            if s not in seen: seen.add(s); q.append(s)
    reach = {(x, y) for x, y, _ in seen}
    return blocked, reach, v, W

def maps(root):
    for p in sorted(root.glob('*/map.json')):
        m = json.load(open(p)); l = LAYOUTS.get(m.get('layout'))
        if l and 'blockdata_filepath' in l: yield p.parent.name, m, l

def native_stats():
    """How native Emerald uses each (tileset, metatile): passable vs blocked, as a blocked-step target."""
    st = defaultdict(lambda: [0, 0]); elev = Counter(); elevpair = Counter()
    for name, m, l in maps(E / 'data/maps'):
        if name.startswith('Meridian'): continue
        try: v = words(l)
        except Exception: continue
        for w in v:
            mt = w & 0x3FF; st[(l['primary_tileset'] if mt < 512 else l['secondary_tileset'], mt)][1 if (w >> 10) & 3 else 0] += 1
        try: blocked, _, _, _ = scan(m, l)
        except Exception: continue
        for r in blocked:
            if r[0] == 'ELEV':
                key = (l['primary_tileset'] if r[6] < 512 else l['secondary_tileset'], r[6])
                elev[key] += 1
    return st, elev

if __name__ == '__main__':
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    st, nelev = native_stats()
    # calibration: native ELEV blocked-step count
    print('native ELEV blocked steps (distinct target metatiles):', len(nelev), 'total', sum(nelev.values()))
    rows = []; perm = {}
    for name, m, l in maps(R / 'game/data/maps'):
        blocked, reach, v, W = scan(m, l)
        for kind, x, y, d, nx, ny, mt, tz, z in blocked:
            ts = l['primary_tileset'] if mt < 512 else l['secondary_tileset']
            p, b = st.get((ts, mt), (0, 0)); n = p + b
            if kind == 'COLL':
                if overhang(l, mt): continue
                if n >= 5 and p / n >= 0.9: grade = 'HIGH'
                elif n >= 3 and p / n >= 0.6: grade = 'MED'
                else: continue
                why = f'collision on a tile Emerald uses as floor {p}/{n}'
            else:
                ne = nelev.get((ts, mt), 0)
                grade = 'HIGH' if ne == 0 else 'MED'
                why = f'height {z}->{tz}; native height-blocks on this tile: {ne}'
            rows.append(dict(map=name, layout=l['name'], kind=kind, grade=grade, x=x, y=y, dir=d, tx=nx, ty=ny, metatile='%03X' % mt, why=why))
    # one row per target cell
    uniq = {}
    for r in rows:
        k = (r['map'], r['tx'], r['ty'])
        if k not in uniq or (r['grade'] == 'HIGH' and uniq[k]['grade'] != 'HIGH'): uniq[k] = r
    rows = sorted(uniq.values(), key=lambda r: (r['map'], r['ty'], r['tx']))
    json.dump(rows, open(out / 'suspects.json', 'w'), indent=1)
    c = Counter((r['kind'], r['grade']) for r in rows); print(c)
    bymap = Counter(r['map'] for r in rows); print(len(bymap), 'maps;', bymap.most_common(25))

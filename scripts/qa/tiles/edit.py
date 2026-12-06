"""Set cells: edit.py MAP x,y,TILE[,ELEV[,COLL]] ...  (tile hex; elevation and collision kept unless given)."""
import sys, struct, json
from pathlib import Path
m = sys.argv[1]
l = [x for x in json.load(open('.local/engine/data/layouts/layouts.json'))['layouts'] if x.get('name') == m + '_Layout'][0]
W = l['width']; p = Path('game/data/layouts') / m / 'map.bin'
d = list(struct.unpack('<%dH' % (p.stat().st_size // 2), p.read_bytes()))
for a in sys.argv[2:]:
    f = a.split(','); x, y, t = int(f[0]), int(f[1]), int(f[2], 16)
    v = d[y * W + x]; v = (v & ~0x3FF) | t
    if len(f) > 3 and f[3] != '': v = (v & 0x0FFF) | (int(f[3]) << 12)
    if len(f) > 4: v = (v & ~0xC00) | (int(f[4]) << 10)
    d[y * W + x] = v
p.write_bytes(struct.pack('<%dH' % len(d), *d)); print('ok', len(sys.argv) - 2)

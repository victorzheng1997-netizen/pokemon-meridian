"""Stitch a candidate layout with its neighbors at registered offsets (static, own tilesets)."""
import sys, struct; sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from mapkit import *
from PIL import Image
name, binpath, out = sys.argv[1], sys.argv[2], sys.argv[3]
w0, lay, m = load_words(name)
cand = list(struct.unpack(f'<{len(w0)}H', open(binpath,'rb').read()))
sec = sys.argv[4] if len(sys.argv) > 4 else lay['secondary_tileset']
W, H = lay['width'], lay['height']
center = render_words(cand, W, H, lay['primary_tileset'], sec)
parts = [(center, 0, 0)]
for c in m['connections']:
    nm = c['map'].replace('MAP_', '')
    import json
    folder = next(p for p in (ROOT/'game/data/maps').iterdir() if json.loads((p/'map.json').read_text())['id'] == c['map'])
    ww, l2, _ = load_words(folder.name)
    img = render_words(ww, l2['width'], l2['height'], l2['primary_tileset'], l2['secondary_tileset'])
    o = c['offset'] * 16
    pos = {'left': (-img.width, o), 'right': (W*16, o), 'up': (o, -img.height), 'down': (o, H*16)}[c['direction']]
    parts.append((img, *pos))
x0 = min(p[1] for p in parts); y0 = min(p[2] for p in parts)
x1 = max(p[1]+p[0].width for p in parts); y1 = max(p[2]+p[0].height for p in parts)
sheet = Image.new('RGB', (x1-x0, y1-y0), '#223')
for img, x, y in parts: sheet.paste(img, (x-x0, y-y0))
sheet.save(out)

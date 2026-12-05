"""variants.py map.bin W H x0 y0 x1 y1 out "x,y=ID|ID|ID" ... : render a crop per candidate"""
import sys, struct; sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from mapkit import *
from PIL import Image, ImageDraw
import os
PRIM = os.environ.get('PRIM', 'gTileset_General'); SEC = os.environ.get('SEC', 'gTileset_Sootopolis')
path, W, H, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:8]), sys.argv[8]
base = list(struct.unpack(f'<{W*H}H', open(path,'rb').read()))
specs = []
for a in sys.argv[9:]:
    k, v = a.split('='); x, y = map(int, k.split(',')); specs.append(((x, y), [int(t, 16) for t in v.split('|')]))
n = len(specs[0][1]); tiles=[]
for i in range(n):
    w = base[:]
    for (x, y), c in specs: w[y*W+x] = c[i] | 0x400
    img = render_words(w, W, H, PRIM, SEC).crop((x0*16, y0*16, (x1+1)*16, (y1+1)*16))
    img = img.resize((img.width*3, img.height*3), Image.NEAREST); tiles.append(img)
sheet = Image.new('RGB', (sum(t.width+8 for t in tiles), tiles[0].height+16), '#202')
d = ImageDraw.Draw(sheet); x = 0
for i, t in enumerate(tiles):
    sheet.paste(t, (x, 16)); d.text((x+2, 2), ' '.join(f'{c[i]:03X}' for _, c in specs), fill='white'); x += t.width + 8
sheet.save(out)

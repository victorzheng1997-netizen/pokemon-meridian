"""sheet.py OUT SRC SCALE 'MAP x0 y0 x1 y1' ...  : labelled zoom crops in a grid (3 per row)."""
import sys
from PIL import Image, ImageDraw
T = '.local/qa/tiles/'
out, src, s = sys.argv[1], sys.argv[2], int(sys.argv[3])
ims = []
for spec in sys.argv[4:]:
    m, x0, y0, x1, y1 = spec.split(); x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
    im = Image.open(T + src + '/' + m + '.png').convert('RGB').crop((x0*16, y0*16, x1*16, y1*16))
    im = im.resize((im.width*s, im.height*s), Image.NEAREST); dr = ImageDraw.Draw(im)
    for x in range(x0, x1):
        for y in range(y0, y1):
            dr.text(((x-x0)*16*s+1, (y-y0)*16*s+1), f'{x},{y}', fill='yellow')
    ims.append((m[8:], im))
cols = 3; cw = max(i.width for _, i in ims) + 6; rows = [ims[i:i+cols] for i in range(0, len(ims), cols)]
H = sum(max(i.height for _, i in r) + 14 for r in rows)
o = Image.new('RGB', (cw*cols, H), 'white'); dr = ImageDraw.Draw(o); y = 0
for r in rows:
    for k, (n, i) in enumerate(r):
        dr.text((k*cw, y), n, fill='black'); o.paste(i, (k*cw, y+12))
    y += max(i.height for _, i in r) + 14
o.save(T + out)

"""dump.py MAP x0 y0 x1 y1: metatile:collision elevation per cell (x1,y1 inclusive)."""
import struct, json, sys
m, x0, y0, x1, y1 = sys.argv[1], *map(int, sys.argv[2:6])
l = [x for x in json.load(open('.local/engine/data/layouts/layouts.json'))['layouts'] if x.get('name') == m + '_Layout'][0]
W = l['width']; b = open(f'game/data/layouts/{m}/map.bin', 'rb').read(); d = struct.unpack('<%dH' % (len(b) // 2), b)
print('    ' + ' '.join('%6d' % x for x in range(x0, x1 + 1)))
for y in range(y0, y1 + 1):
    print('%3d ' % y + ' '.join('%03X:%d%d' % (d[y*W+x] & 0x3FF, (d[y*W+x] >> 10) & 3, d[y*W+x] >> 12) for x in range(x0, x1 + 1)))

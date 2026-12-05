"""Small composition kit for Meridian layouts: materials -> native metatiles."""
import struct, json, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[2]
ENG = ROOT / '.local/engine'
spec = importlib.util.spec_from_file_location('rm', ROOT / 'scripts/qa/render-maps.py')
rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)

class Grid:
    def __init__(s, w, h, fill='T'):
        s.w, s.h = w, h
        s.m = [[fill] * w for _ in range(h)]
        s.tile = [[None] * w for _ in range(h)]
        s.walk = [[None] * w for _ in range(h)]
    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if 0 <= x < s.w and 0 <= y < s.h: s.m[y][x] = c
    def cells(s, pts, c):
        for x, y in pts: s.m[y][x] = c
    def at(s, x, y, edge=None):
        if 0 <= x < s.w and 0 <= y < s.h: return s.m[y][x]
        return edge
    def set(s, x, y, t, walk):
        s.tile[y][x] = t; s.walk[y][x] = walk
    def text(s):
        return '\n'.join(f'{y:>2} ' + ''.join(r) for y, r in enumerate(s.m))

GRASS = {'.': 0x001, ',': 0x00D}

def autotile(g, edge_tree=True, seam_path=(), topdown=lambda x, y: False, pairs=False):
    w, h = g.w, g.h
    done = [[False] * w for _ in range(h)]
    T = lambda x, y: g.at(x, y, 'T' if edge_tree else None) == 'T'
    # Tree masses as 2x2 native blocks, greedy from the top-left.
    blocks = set()
    if pairs:
        # Column-pair tiling: trees sit on even columns. Each vertical run in a
        # pair is tiled from the open end; an odd run must touch a map edge.
        for x in range(int(pairs) - 1 if pairs is not True else 0, w - 1, 2):
            y = 0
            while y < h:
                if not (T(x, y) and T(x + 1, y)): y += 1; continue
                y0 = y
                while y < h and T(x, y) and T(x + 1, y): y += 1
                y1 = y - 1; n = y1 - y0 + 1
                if y0 == 0 and n % 2:            # trunks of trees above the map
                    g.set(x, 0, 0x1DC, False); g.set(x + 1, 0, 0x1DD, False); done[0][x] = done[0][x + 1] = True; y0 = 1
                elif y1 == h - 1 and n % 2:      # tops of trees below the map
                    g.set(x, y1, 0x1D4, False); g.set(x + 1, y1, 0x1D5, False); done[y1][x] = done[y1][x + 1] = True; y1 -= 1
                for yy in range(y0, y1, 2):
                    if yy + 1 > y1: break
                    blocks.add((x, yy))
                    for dx in (0, 1):
                        for dy in (0, 1): done[yy + dy][x + dx] = True
    # Regions marked top-down pair rows from their top edge (for masses that
    # hang below a path); the bottom map row then shows tree tops.
    for y in range(h):
        for x in range(w):
            if done[y][x] or not T(x, y) or not topdown(x, y): continue
            if x + 1 < w and y + 1 < h and T(x + 1, y) and T(x, y + 1) and T(x + 1, y + 1) and topdown(x + 1, y) \
               and not done[y][x + 1] and not done[y + 1][x] and not done[y + 1][x + 1]:
                blocks.add((x, y))
                for dx in (0, 1):
                    for dy in (0, 1): done[y + dy][x + dx] = True
            elif y == h - 1 and x + 1 < w and T(x + 1, y) and not done[y][x + 1]:
                g.set(x, y, 0x1D4, False); g.set(x + 1, y, 0x1D5, False)
                done[y][x] = done[y][x + 1] = True
    # Bottom-up so masses line up with the open ground below them; caps go on top.
    for y in range(h - 1, -1, -1):
        for x in range(w):
            if done[y][x] or not T(x, y): continue
            if x + 1 < w and y - 1 >= 0 and T(x + 1, y) and T(x, y - 1) and T(x + 1, y - 1) \
               and not done[y][x + 1] and not done[y - 1][x] and not done[y - 1][x + 1]:
                blocks.add((x, y - 1))
                for dx in (0, 1):
                    for dy in (0, -1): done[y + dy][x + dx] = True
            elif y == 0 and x + 1 < w and T(x + 1, y) and not done[y][x + 1]:
                # top map row: lower halves of trees that continue off-map
                g.set(x, y, 0x1DC, False); g.set(x + 1, y, 0x1DD, False)
                done[y][x] = done[y][x + 1] = True
            else:
                g.set(x, y, 0x0C7, False); done[y][x] = True
    blk = lambda x, y: (x, y) in blocks or (not (0 <= x < w and 0 <= y < h))
    def treeish(x, y):  # any blocked tree cell incl. hedge filler or off map
        return not (0 <= x < w and 0 <= y < h) or g.m[y][x] == 'T'
    for (x, y) in blocks:
        below_open = not treeish(x, y + 2) or not treeish(x + 1, y + 2)
        left_open = not treeish(x - 1, y) and not treeish(x - 1, y + 1)
        right_open = not treeish(x + 2, y) and not treeish(x + 2, y + 1)
        above_open = not treeish(x, y - 1) and not treeish(x + 1, y - 1)
        tl, tr = 0x1D4, 0x1D5
        if above_open and left_open: tl = 0x1D6
        if above_open and right_open: tr = 0x1D7
        bl, br = 0x1DC, 0x1DD
        if below_open:
            bl, br = 0x1E4, 0x1E5
            if left_open: bl = 0x1E6
            if right_open: br = 0x1E7
        g.set(x, y, tl, False); g.set(x + 1, y, tr, False)
        g.set(x, y + 1, bl, False); g.set(x + 1, y + 1, br, False)
    # Paths
    P = lambda x, y: g.at(x, y) in ('=', '^')
    for y in range(h):
        for x in range(w):
            c = g.m[y][x]
            if c in GRASS: g.set(x, y, GRASS[c], True)
            elif c == '=':
                if (x, y) in seam_path: g.set(x, y, 0x121, True); continue
                n, s_, wv, e = P(x, y - 1) or y == 0, P(x, y + 1) or y == h - 1, P(x - 1, y) or x == 0, P(x + 1, y) or x == w - 1
                if not n: t = 0x118 if not wv else (0x11A if not e else 0x119)
                elif not s_: t = 0x128 if not wv else (0x12A if not e else 0x129)
                elif not wv: t = 0x120
                elif not e: t = 0x122
                else: t = 0x121
                g.set(x, y, t, True)
    # Tree caps on open ground above a block's top row
    for (x, y) in blocks:
        if y - 1 < 0: continue
        for dx, cap, tallcap in ((0, 0x1CE, 0x1C6), (1, 0x1CF, 0x1C7)):
            c = g.m[y - 1][x + dx]
            if c == '.': g.set(x + dx, y - 1, cap, True)
            elif c == ',': g.set(x + dx, y - 1, tallcap, True)
    return blocks

def words(g, overrides=None):
    out = []
    for y in range(g.h):
        for x in range(g.w):
            t, wk = g.tile[y][x], g.walk[y][x]
            if overrides and (x, y) in overrides:
                t, wk = overrides[(x, y)]
            if t is None: raise ValueError(f'unassigned cell {(x, y)} material {g.m[y][x]!r}')
            out.append(t | (0x3000 if wk else 0x0400))
    return out

def save(words_, path):
    Path(path).write_bytes(struct.pack(f'<{len(words_)}H', *words_))

def render_words(words_, w, h, prim, sec, grid=False, scale=1):
    img = Image.new('RGB', (w * 16, h * 16))
    for i, v in enumerate(words_):
        img.paste(rm.metatile(ENG, prim, sec, v & 0x3FF), (i % w * 16, i // w * 16))
    if scale != 1: img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
    if grid:
        pad = 18; c = Image.new('RGB', (img.width + pad, img.height + pad), '#111'); c.paste(img, (pad, pad))
        d = ImageDraw.Draw(c); t = 16 * scale
        for x in range(w):
            X = pad + x * t; d.line([(X, pad), (X, c.height)], fill=(255, 0, 0) if x % 5 == 0 else (70, 70, 70)); d.text((X + 2, 3), str(x), fill='yellow')
        for y in range(h):
            Y = pad + y * t; d.line([(pad, Y), (c.width, Y)], fill=(255, 0, 0) if y % 5 == 0 else (70, 70, 70)); d.text((1, Y + 2), str(y), fill='yellow')
        img = c
    return img

def load_words(name):
    reg = {l['id']: l for l in json.loads((ENG / 'data/layouts/layouts.json').read_text())['layouts'] if 'id' in l}
    m = json.loads((ROOT / 'game/data/maps' / name / 'map.json').read_text()); lay = reg[m['layout']]
    b = (ROOT / 'game' / lay['blockdata_filepath']).read_bytes()
    return list(struct.unpack(f'<{len(b)//2}H', b)), lay, m

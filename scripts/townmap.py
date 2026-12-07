"""Meridian Town Map generator (Phase 7 slice 6c).

Draws the peninsula from docs/maps/meridian-region-plan.svg onto the 240x160 region-map screen,
then writes the engine assets (8bpp tiles, affine tilemap, palette), the cursor grid and section rects.

Usage: .local/venv/bin/python scripts/townmap.py [write]  (needs Pillow; previews go to .local/qa/claude-p7-townmap/)
"""
import re, sys, json, math
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / '.local/qa/claude-p7-townmap'
SVG = (ROOT / 'docs/maps/meridian-region-plan.svg').read_text()
ENG = ROOT / '.local/engine'

KX, KY, C0, R0 = 33.0, 45.0, 13.0, 1.0
def P(X, Y):
    return (8 + 8 * (C0 + (X - 330) / KX) + 4, 16 + 8 * (R0 + (Y - 111) / KY) + 4)

# ---------------------------------------------------------------- SVG path parsing
def parse_path(d, step=4.0):
    toks = re.findall(r'[A-Za-z]|-?\d*\.?\d+', d)
    subs, cur, i, cmd = [], [], 0, None
    x = y = sx = sy = 0.0; lc = None
    def num():
        nonlocal i; v = float(toks[i]); i += 1; return v
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]): cmd = toks[i]; i += 1
        rel = cmd.islower(); C = cmd.upper()
        if C == 'Z':
            if cur: subs.append(cur); cur = []
            x, y = sx, sy; lc = None
            if i < len(toks) and not re.match(r'[A-Za-z]', toks[i]): cmd = 'l' if rel else 'L'
            continue
        if C == 'M':
            a, b = num(), num()
            if rel: a += x; b += y
            if cur: subs.append(cur)
            x, y = sx, sy = a, b; cur = [(x, y)]; cmd = 'l' if rel else 'L'; lc = None; continue
        if C == 'L':
            a, b = num(), num(); x, y = (x + a, y + b) if rel else (a, b); cur.append((x, y)); lc = None
        elif C == 'H':
            a = num(); x = x + a if rel else a; cur.append((x, y)); lc = None
        elif C == 'V':
            a = num(); y = y + a if rel else a; cur.append((x, y)); lc = None
        elif C in 'QT':
            if C == 'Q':
                qx, qy = num(), num()
                if rel: qx += x; qy += y
            else:
                qx, qy = (2 * x - lc[0], 2 * y - lc[1]) if lc and lc[2] == 'q' else (x, y)
            ex, ey = num(), num()
            if rel: ex += x; ey += y
            n = max(2, int(math.dist((x, y), (ex, ey)) / step))
            for k in range(1, n + 1):
                t = k / n; cur.append(((1-t)**2*x + 2*(1-t)*t*qx + t*t*ex, (1-t)**2*y + 2*(1-t)*t*qy + t*t*ey))
            lc = (qx, qy, 'q'); x, y = ex, ey
        elif C in 'CS':
            if C == 'C':
                c1x, c1y = num(), num()
                if rel: c1x += x; c1y += y
            else:
                c1x, c1y = (2 * x - lc[0], 2 * y - lc[1]) if lc and lc[2] == 'c' else (x, y)
            c2x, c2y, ex, ey = num(), num(), num(), num()
            if rel: c2x += x; c2y += y; ex += x; ey += y
            n = max(2, int(math.dist((x, y), (ex, ey)) / step))
            for k in range(1, n + 1):
                t = k / n; u = 1 - t
                cur.append((u**3*x + 3*u*u*t*c1x + 3*u*t*t*c2x + t**3*ex, u**3*y + 3*u*u*t*c1y + 3*u*t*t*c2y + t**3*ey))
            lc = (c2x, c2y, 'c'); x, y = ex, ey
        else:
            raise ValueError(cmd)
    if cur: subs.append(cur)
    return subs

def svg_d(pattern):
    return re.search(pattern, SVG).group(1)

PENINSULA = parse_path(svg_d(r'id="meridian-peninsula" d="([^"]*)"'))
PENINSULA = [[(x, -90.0 if y == 0 else y) for x, y in s] for s in PENINSULA]  # run the land off the top edge
ISLANDS = []
for m in re.finditer(r'<path class="shore" d="([^"]*)"', SVG): ISLANDS += parse_path(m.group(1))
LAKES = []
for m in re.finditer(r'<path fill="#1a2d34" stroke="#7dac9f"[^>]*d="([^"]*)"', SVG): LAKES += parse_path(m.group(1))
BIOME_FILL = {'#55686c': 'alpine', '#496954': 'forest', '#5b5640': 'moor', '#78563f': 'clay', '#4b6549': 'green', '#435a43': 'wet'}
BIOMES = []
for m in re.finditer(r'<path fill="(#[0-9a-f]{6})" d="([^"]*)"', SVG):
    if m.group(1) in BIOME_FILL:
        BIOMES.append((BIOME_FILL[m.group(1)], [[(x, -90.0 if y <= 0 else y) for x, y in sp] for sp in parse_path(m.group(2))]))

# ---------------------------------------------------------------- palette (index -> RGB); engine index = 112 + i
PAL = [
    (0, 0, 0),        # 0 unused
    (144, 200, 248),  # 1 sea light
    (120, 176, 240),  # 2 sea dark
    (208, 236, 255),  # 3 foam
    (96, 152, 224),   # 4 deep sea (unused for now)
    (40, 96, 56),     # 5 land outline
    (104, 192, 80),   # 6 green
    (152, 216, 104),  # 7 green light
    (72, 160, 64),    # 8 green dark
    (64, 152, 88),    # 9 forest
    (104, 184, 112),  # 10 forest light
    (184, 176, 104),  # 11 moor
    (216, 208, 144),  # 12 moor light
    (216, 144, 96),   # 13 clay
    (240, 184, 128),  # 14 clay light
    (200, 212, 224),  # 15 alpine
    (248, 248, 248),  # 16 snow
    (248, 232, 168),  # 17 road
    (176, 128, 72),   # 18 road edge
    (255, 255, 255),  # 19 white
    (232, 56, 40),    # 20 red
    (136, 16, 16),    # 21 red dark
    (64, 136, 240),   # 22 blue
    (24, 56, 152),    # 23 blue dark
    (248, 200, 48),   # 24 gold
    (160, 104, 8),    # 25 gold dark
    (64, 56, 64),     # 26 cave dark
    (160, 152, 144),  # 27 cave light
    (240, 248, 255),  # 28 sea-route dot
    (144, 136, 72),   # 29 moor dark
    (176, 104, 64),   # 30 clay dark
    (144, 160, 176),  # 31 alpine dark
]
BIOME_COL = {  # base, light, dark
    'land': (6, 7, 8), 'green': (6, 7, 8), 'wet': (8, 6, 5), 'forest': (9, 10, 8),
    'moor': (11, 12, 29), 'clay': (13, 14, 30), 'alpine': (15, 16, 31)}
TEXTURE = {  # tile-periodic light/dark specks (x, y) within 8x8; keeps interiors to one tile per biome
    'land': [(1, 2, 'l'), (5, 6, 'l')], 'green': [(1, 2, 'l'), (5, 6, 'l')], 'wet': [(2, 1, 'l'), (6, 5, 'l'), (3, 6, 'd')],
    'forest': [(2, 2, 'd'), (2, 1, 'l'), (6, 6, 'd'), (6, 5, 'l')], 'moor': [(1, 3, 'l'), (2, 3, 'l'), (5, 7, 'd'), (6, 7, 'd')],
    'clay': [(2, 2, 'l'), (6, 6, 'd')], 'alpine': [(1, 1, 'l'), (5, 5, 'l')]}

# ---------------------------------------------------------------- cursor grid design
# cell = (col, row) on the 28x15 cursor grid; screen pixel = (8*(col+1), 8*(row+2))
TOWNS = {  # section: (cell, marker)
    'BREAKWATER': ((6, 13), 'free'), 'LANTERN_TOWN': ((10, 13), 'free'), 'SALTWICK': ((14, 13), 'gym'),
    'REEDCROSS': ((17, 12), 'free'), 'REEDBUD': ((18, 12), 'gym'), 'CINDER_QUAY': ((21, 12), 'gym'),
    'CLAYTURN': ((17, 8), 'free'), 'BELLMOUTH': ((17, 7), 'gym'), 'FOGWATCH': ((20, 7), 'free'),
    'WRACKFORD': ((21, 7), 'gym'), 'COPPERHOLD': ((18, 5), 'gym'), 'WINDBREAK': ((15, 4), 'free'),
    'HIGHMOOR': ((14, 4), 'gym'), 'SLEETFOLD': ((13, 2), 'free'), 'COLDRUN': ((12, 1), 'gym'),
    'CROWN_LANDING': ((8, 2), 'free'),
    'GULLS_REST': ((6, 9), 'free'), 'LEAGUE_GATE': ((6, 5), 'league'),
}
POIS = {  # section: (cell, marker)
    'TIDE_CAVES': ((15, 12), 'cave'), 'LANTERN_TUNNEL': ((12, 12), 'cave'), 'DRY_DOCK': ((22, 7), 'poi'),
    'NEWMOON_ISLET': ((4, 10), 'islet'), 'SALVAGE_RIG': ((9, 10), 'rig'), 'DROWNED_GAUGE': ((10, 5), 'cave'),
    'CLAY_RIDGES': ((18, 8), 'poi'),
}
ROUTES = {  # section: (polyline from end to end, the section's own cells, 'land'|'sea')
    'BRACKISH': ([(6, 13), (7, 13), (8, 13), (9, 13), (10, 13)], 'land'),
    'CAUSEWAY': ([(10, 13), (11, 13), (12, 13), (13, 13), (14, 13)], 'land'),
    'TIDETOP': ([(15, 12), (16, 12), (17, 12)], 'land'),
    'REEDWATER_LOOP': ([(16, 12), (16, 13), (17, 13), (18, 13), (18, 12)], 'land'),
    'SEDGE_FLATS': ([(18, 12), (19, 12), (20, 12), (21, 12)], 'land'),
    'KILN_ROAD': ([(21, 12), (21, 11), (21, 10), (20, 9), (19, 9), (18, 9), (17, 8)], 'land'),
    'OLD_QUARRY_ROAD': ([(21, 12), (20, 11), (19, 10), (18, 10), (17, 10), (16, 10), (15, 10), (14, 10), (13, 10), (12, 11), (12, 12)], 'land'),
    'FOGHORN_WALK': ([(17, 7), (18, 7), (19, 7), (20, 7)], 'land'),
    'WRACKYARD': ([(21, 7), (21, 6), (20, 5), (19, 5), (18, 5)], 'land'),
    'COPPERLINE': ([(18, 5), (17, 4), (16, 4), (15, 4)], 'land'),
    'CLOUDSTEP_PATH': ([(14, 4), (13, 3), (13, 2)], 'land'),
    'FROSTLINE_TRAIL': ([(13, 2), (12, 2), (12, 1)], 'land'),
    'COLDRUN_PASS': ([(12, 1), (11, 1), (10, 1), (9, 2), (8, 2)], 'land'),
    'MOOR_ROAD': ([(14, 4), (13, 5), (13, 6), (14, 7), (15, 7), (16, 7), (17, 7)], 'land'),
    'VICTORY_STRAIT': ([(8, 2), (7, 3), (6, 4), (6, 5)], 'sea'),
    'ROUTE17_FARWATER_SHOALS': ([(8, 2), (8, 3), (8, 4), (8, 5), (8, 6), (8, 7), (8, 8), (9, 9), (9, 10)], 'sea'),
    'HUSH_TRENCH': ([(8, 2), (9, 3), (10, 4), (10, 5)], 'sea'),
    'FERRY_RUN': ([(8, 2), (7, 2), (6, 2), (5, 3), (4, 4), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (4, 10)], 'sea'),
}
EXTRA_LINKS = [  # direct town-to-town or town-to-POI joins drawn as road (no cells of their own)
    ((14, 13), (15, 12), 'land'), ((17, 12), (18, 12), 'land'), ((17, 7), (17, 8), 'land'), ((20, 7), (21, 7), 'land'),
    ((21, 7), (22, 7), 'land'), ((14, 4), (15, 4), 'land'), ((17, 8), (18, 8), 'land'), ((12, 12), (12, 13), 'land'),
    ((8, 8), (7, 9), 'sea'), ((4, 8), (5, 9), 'sea'),
]
EXTRA_CELLS = {'GULLS_REST': [(5, 9), (7, 9)]}  # more cursor cells for a section (island)
SHARED = {  # sections with no cell of their own: json position borrowed from another section
    'COLDRUN_ICEHOUSE': 'COLDRUN', 'VICTORY_ROAD_1F': 'LEAGUE_GATE', 'HEADLAND_LEDGE': 'LEAGUE_GATE',
    'VICTORY_ROAD_UPPER': 'LEAGUE_GATE',
    'VICTORY_ROAD_DEPTHS': 'LEAGUE_GATE',
}
NEWMOON_ISLAND = [(4, 10)]

def cell_px(c):
    return 8 * (c[0] + 1) + 4, 8 * (c[1] + 2) + 4

# ---------------------------------------------------------------- drawing
W, H = 240, 160
def build():
    land = Image.new('L', (W, H), 0); dl = ImageDraw.Draw(land)
    for s in PENINSULA: dl.polygon([P(*p) for p in s], fill=255)
    for s in ISLANDS: dl.polygon([P(*p) for p in s], fill=255)
    for s in LAKES: dl.polygon([P(*p) for p in s], fill=0)
    # Newmoon: a tiny islet under its marker
    for c in NEWMOON_ISLAND:
        x, y = cell_px(c); dl.ellipse([x - 4, y - 3, x + 3, y + 3], fill=255)
    biome = Image.new('L', (W, H), 0); db = ImageDraw.Draw(biome)
    names = ['land', 'alpine', 'forest', 'moor', 'clay', 'green', 'wet']
    for name, subs in BIOMES:
        for s in subs: db.polygon([P(*p) for p in s], fill=names.index(name))
    L = land.load(); B = biome.load()
    img = [[0] * W for _ in range(H)]
    def island(x, y): return 0 <= x < W and 0 <= y < H and L[x, y]
    for y in range(H):
        for x in range(W):
            if island(x, y):
                b = names[B[x, y]]
                base, light, dark = BIOME_COL[b]
                v = base
                for tx, ty, k in TEXTURE[b]:
                    if x % 8 == tx and y % 8 == ty: v = light if k == 'l' else dark
                if not all(island(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): v = 5
                img[y][x] = v
            else:
                near = any(island(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                img[y][x] = 3 if near else (1 if y % 2 == 0 else 2)
    def put(x, y, v):
        if 0 <= x < W and 0 <= y < H: img[y][x] = v
    def seg_points(a, b):
        (x0, y0), (x1, y1) = cell_px(a), cell_px(b)
        n = max(abs(x1 - x0), abs(y1 - y0))
        return [(round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)) for k in range(n + 1)]
    land_segs, sea_segs = [], []
    for sec, (line, kind) in ROUTES.items():
        for a, b in zip(line, line[1:]): (land_segs if kind == 'land' else sea_segs).append((a, b))
    for a, b, kind in EXTRA_LINKS: (land_segs if kind == 'land' else sea_segs).append((a, b))
    # sea routes: dotted
    for a, b in sea_segs:
        for k, (x, y) in enumerate(seg_points(a, b)):
            if (x + y) % 4 == 0 and not island(x, y): put(x, y, 28); put(x - 1, y, 28)
    # land roads: edge then core
    for a, b in land_segs:
        for x, y in seg_points(a, b):
            for dx in range(-2, 2):
                for dy in range(-2, 2): put(x + dx, y + dy, 18)
    for a, b in land_segs:
        for x, y in seg_points(a, b):
            for dx in range(-1, 1):
                for dy in range(-1, 1): put(x + dx, y + dy, 17)
    # markers
    SHAPES = {
        'gym': ['..DDDD..', '.DFFFFD.', 'DFWFFFFD', 'DFFFFFFD', 'DFFFFFFD', 'DFFFFFFD', '.DFFFFD.', '..DDDD..'],
        'free': ['.DDDDDD.', 'DFFFFFFD', 'DFWFFFFD', 'DFFFFFFD', 'DFFFFFFD', 'DFFFFFFD', 'DFFFFFFD', '.DDDDDD.'],
        'league': ['...DD...', '..DFFD..', '.DFWFFD.', 'DFFFFFFD', 'DFFFFFFD', '.DFFFFD.', '..DFFD..', '...DD...'],
        'cave': ['........', '...DD...', '..DFFD..', '.DFFFFD.', '.DFFFFD.', '..DFFD..', '...DD...', '........'],
        'poi': ['........', '........', '..DDDD..', '..DFFD..', '..DFFD..', '..DDDD..', '........', '........'],
        'islet': ['........', '........', '..DDDD..', '..DFFD..', '..DFFD..', '..DDDD..', '........', '........'],
        'rig': ['........', '.D....D.', '.DDDDDD.', '.DFFFFD.', '.DDDDDD.', '.D....D.', '........', '........'],
    }
    COLS = {'gym': (20, 21), 'free': (22, 23), 'league': (24, 25), 'cave': (27, 26), 'poi': (27, 26), 'islet': (27, 26), 'rig': (27, 26)}
    for sec, (c, m) in list(TOWNS.items()) + list(POIS.items()):
        x0, y0 = 8 * (c[0] + 1), 8 * (c[1] + 2); f, d = COLS[m]
        for yy, row in enumerate(SHAPES[m]):
            for xx, ch in enumerate(row):
                if ch != '.': put(x0 + xx, y0 + yy, {'D': d, 'F': f, 'W': 19}[ch])
    # landmark glyphs: stamped only on cells whose tile is still a plain biome interior
    GLYPHS = {
        'alpine': ['........', '...D....', '..DWD...', '.DWGGD..', '.DGGGGD.', 'DGGGGGGD', '........', '........'],
        'forest': ['...DD...', '..DLLD..', '.DLLLLD.', '.DLLLLD.', '..DDDD..', '...TT...', '........', '........'],
        'clay': ['........', '........', '..D.....', '.DLD..D.', 'DLLLDDLD', '........', '........', '........'],
        'moor': ['........', '........', '...DD...', '..DLLD..', '..DDDD..', '........', '........', '........'],
    }
    GCOL = {'alpine': {'D': 5, 'W': 16, 'G': 31}, 'forest': {'D': 5, 'L': 10, 'T': 18},
            'clay': {'D': 30, 'L': 14}, 'moor': {'D': 29, 'L': 12}}
    interior = {}
    for b in BIOME_COL:
        base, light, dark = BIOME_COL[b]
        t = [[base] * 8 for _ in range(8)]
        for tx, ty, k in TEXTURE[b]: t[ty][tx] = light if k == 'l' else dark
        interior[b] = t
    placed = []
    for b in GLYPHS:
        ok = set(BIOME_COL[b])
        def fits(tx, ty):
            return all(img[ty * 8 + yy][tx * 8 + xx] in ok
                       for yy in range(8) for xx in range(8)
                       if any(GLYPHS[b][y2][x2] != '.' for y2 in range(max(0, yy - 1), min(8, yy + 2))
                              for x2 in range(max(0, xx - 1), min(8, xx + 2))))
        cands = [(tx, ty) for ty in range(20) for tx in range(30) if fits(tx, ty)]
        cands.sort(key=lambda t: (t[0] * 7 + t[1] * 3) % 5)
        n = 0
        for tx, ty in cands:
            if n >= GLYPH_MAX[b]: break
            if any(abs(tx - px_) + abs(ty - py_) < 3 for px_, py_ in placed): continue
            n += 1
            placed.append((tx, ty))
            x0, y0 = tx * 8, ty * 8
            for yy, row in enumerate(GLYPHS[b]):
                for xx, ch in enumerate(row):
                    if ch != '.': img[y0 + yy][x0 + xx] = GCOL[b][ch]
    return img

GLYPH_MAX = {'alpine': 6, 'forest': 6, 'clay': 6, 'moor': 5}
GLYPH_CELLS = {
    'alpine': [(10, 0), (13, 0), (15, 0), (14, 1), (16, 1), (11, -1), (15, -1)],
    'forest': [(9, 1), (10, 2), (14, 2), (15, 2), (16, 2), (11, 3), (17, 3)],
    'clay': [(18, 10), (19, 11), (16, 9), (15, 9), (14, 11), (20, 10)],
    'moor': [(15, 5), (17, 6), (12, 5), (16, 5), (18, 6)],
}

def cells_by_section():
    out = {}
    for sec, (c, _) in TOWNS.items(): out.setdefault(sec, []).append(c)
    for sec, (c, _) in POIS.items(): out.setdefault(sec, []).append(c)
    ends = {c for c, _ in TOWNS.values()} | {c for c, _ in POIS.values()}
    for sec, (line, kind) in ROUTES.items():
        own = [c for c in line[1:-1] if c not in ends]
        out.setdefault(sec, []).extend(own)
    for sec, cs in EXTRA_CELLS.items(): out[sec].extend(cs)
    seen = {}
    for sec, cs in out.items():
        for c in cs:
            assert c not in seen, f'{c} in {sec} and {seen[c]}'
            seen[c] = sec
    return out

def to_rgb(img):
    im = Image.new('RGB', (W, H))
    im.putdata([PAL[v] for row in img for v in row])
    return im

def tiles(img):
    uniq, tmap = {}, []
    for ty in range(20):
        for tx in range(30):
            t = tuple(img[ty * 8 + y][tx * 8 + x] for y in range(8) for x in range(8))
            if t not in uniq: uniq[t] = len(uniq)
            tmap.append(uniq[t])
    return uniq, tmap

def preview(img, path, grid=True, zoom=3):
    im = to_rgb(img).resize((W * zoom, H * zoom), Image.NEAREST)
    if grid:
        d = ImageDraw.Draw(im)
        for c in range(29): d.line([((c + 1) * 8 * zoom, 16 * zoom), ((c + 1) * 8 * zoom, 136 * zoom)], fill=(0, 0, 0))
        for r in range(16): d.line([(8 * zoom, (r + 2) * 8 * zoom), (232 * zoom, (r + 2) * 8 * zoom)], fill=(0, 0, 0))
        for sec, cs in cells_by_section().items():
            for c in cs:
                d.text(((c[0] + 1) * 8 * zoom + 1, (c[1] + 2) * 8 * zoom + 1), sec[:4], fill=(0, 0, 0))
    im.save(path)

STRAIGHT = {'BRACKISH', 'CAUSEWAY', 'FOGHORN_WALK', 'SEDGE_FLATS'}  # in-game left/right matches the map, so the rect can span

def write(img):
    uniq, tmap = tiles(img)
    n = len(uniq); assert n <= 256, n
    gdir = ROOT / 'game/graphics/pokenav/region_map'; gdir.mkdir(parents=True, exist_ok=True)
    rows = (n + 15) // 16
    sheet = Image.new('P', (128, rows * 8), 0)
    pal = [0] * 768
    for i, c in enumerate(PAL): pal[(112 + i) * 3:(112 + i) * 3 + 3] = list(c)
    sheet.putpalette(pal)
    px = sheet.load()
    for t, i in uniq.items():
        ox, oy = (i % 16) * 8, (i // 16) * 8
        for k, v in enumerate(t): px[ox + k % 8, oy + k // 8] = 112 + v
    sheet.save(gdir / 'meridian_map.png')
    sea = uniq[tuple(1 if y % 2 == 0 else 2 for y in range(8) for x in range(8))]
    tm = bytearray([sea]) * (64 * 64)
    for ty in range(20):
        for tx in range(30): tm[ty * 64 + tx] = tmap[ty * 30 + tx]
    (gdir / 'meridian_map.bin').write_bytes(bytes(tm))
    (gdir / 'meridian_map.pal').write_text('JASC-PAL\r\n0100\r\n32\r\n' + ''.join(f'{r} {g} {b}\r\n' for r, g, b in PAL))
    # Pokédex AREA copy: same tiles, 32x32 text-BG tilemap (u16 entries, no flips, palette 0)
    ddir = ROOT / 'game/graphics/pokedex'; ddir.mkdir(parents=True, exist_ok=True)
    sheet.save(ddir / 'meridian_region_map.png')
    dm = [sea] * (32 * 32)
    for ty in range(20):
        for tx in range(30): dm[ty * 32 + tx] = tmap[ty * 30 + tx]
    (ddir / 'meridian_region_map.bin').write_bytes(b''.join(v.to_bytes(2, 'little') for v in dm))
    (ddir / 'meridian_region_map.pal').write_bytes((gdir / 'meridian_map.pal').read_bytes())
    # cursor grid
    secs = cells_by_section()
    grid = [['MAPSEC_NONE'] * 28 for _ in range(15)]
    for sec, cs in secs.items():
        for c in cs: grid[c[1]][c[0]] = 'MAPSEC_MERIDIAN_' + sec
    lay = 'static const mapsec_u8_t sRegionMap_MapSectionLayout[MAP_HEIGHT][MAP_WIDTH] = {\n'
    lay += ''.join('    {' + ', '.join(r) + '},\n' for r in grid) + '};\n'
    (ENG / 'src/data/region_map/region_map_layout.h').write_text(lay)
    # section rects
    jp = ENG / 'src/data/region_map/region_map_sections.json'
    data = json.loads(jp.read_text())
    rect = {}
    for sec, cs in secs.items():
        own = cs if sec in STRAIGHT else [ (TOWNS.get(sec) or POIS.get(sec) or (None,))[0] or cs[len(cs) // 2] ]
        xs = [c[0] for c in own]; ys = [c[1] for c in own]
        rect[sec] = (min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)
    for a, b in SHARED.items(): rect[a] = rect[b][:2] + (1, 1)
    seen = set()
    for e in data['map_sections']:
        k = e['id'].replace('MAPSEC_MERIDIAN_', '')
        if e['id'].startswith('MAPSEC_MERIDIAN_'):
            x, y, w, h = rect[k]; e['x'], e['y'], e['width'], e['height'] = x, y, w, h; seen.add(k)
    assert seen == set(rect), set(rect) ^ seen
    text = json.dumps(data, indent=2, ensure_ascii=False) + '\n'
    jp.write_text(text)
    print('wrote', n, 'tiles; sea tile', sea)
    return n

if __name__ == '__main__':
    img = build()
    uniq, tmap = tiles(img)
    print('unique tiles', len(uniq))
    preview(img, HERE / 'preview.png', grid=False)
    preview(img, HERE / 'preview-grid.png', grid=True, zoom=4)
    if sys.argv[1:] == ['write']: write(img)

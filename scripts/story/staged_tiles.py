"""Story stakes staged metatiles (Claude, 2026-12-08). Run from the repo root.

Writes game-side tileset overrides, starting from the pinned engine's originals
(Slateport from its existing game override):
  Slateport (Copperhold): dark-window copies of General 0x013 and Slateport 0x251/0x253 (school).
  Lab (Storm Station 1F): red-screen copies of the forecast monitor 0x290/0x291.
New tiles go in unused blank tile slots (never the last 16 slots, never Slateport's
balloon slots 224-227). New metatiles are appended. Prints the new IDs.
Idempotent: it always rebuilds from the originals and appends at the same IDs.
"""
import io, struct, subprocess, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
ENG = ROOT / '.local/engine/data/tilesets'
GAME = ROOT / 'game/data/tilesets'
# Original sources, read from git so a rerun never stacks on its own output.
BASE = {
    'slateport': (['git', '-C', str(ROOT), 'show'], '31ef42ce:game/data/tilesets/secondary/slateport/', ENG / 'secondary/slateport'),
    'lab': (['git', '-C', str(ROOT / '.local/engine'), 'show'], 'HEAD:data/tilesets/secondary/lab/', ENG / 'secondary/lab'),
}

def original(ts, name):
    cmd, prefix, _ = BASE[ts]
    return subprocess.run(cmd + [prefix + name], check=True, capture_output=True).stdout

def load(ts):
    mt = bytearray(original(ts, 'metatiles.bin'))
    at = bytearray(original(ts, 'metatile_attributes.bin'))
    im = Image.open(io.BytesIO(original(ts, 'tiles.png'))); im.load()
    return mt, at, im

def pal(path, n):
    lines = (path / 'palettes' / f'{n:02d}.pal').read_text().split('\n')[3:19]
    return [tuple(map(int, l.split())) for l in lines]

def get_tile(im, t):
    w = im.size[0] // 8; x, y = t % w * 8, t // w * 8
    return [[im.getpixel((x + i, y + j)) for i in range(8)] for j in range(8)]

def put_tile(im, t, px):
    w = im.size[0] // 8; x, y = t % w * 8, t // w * 8
    for j in range(8):
        for i in range(8):
            im.putpixel((x + i, y + j), px[j][i])

def free_slots(mt, im, avoid=()):
    used = set()
    for k in range(len(mt) // 2):
        e = struct.unpack_from('<H', mt, k * 2)[0] & 0x3FF
        if e >= 512: used.add(e - 512)
    n = (im.size[0] // 8) * (im.size[1] // 8)
    out = []
    for t in range(min(n, 496)):
        if t in used or t in avoid: continue
        if all(v == 0 for r in get_tile(im, t) for v in r): out.append(t)
    return out

PRIMARY = {'general': ENG / 'primary/general', 'building': ENG / 'primary/building'}

def src_tile(ts_img, prim_img, t):
    return get_tile(prim_img, t) if t < 512 else get_tile(ts_img, t - 512)

def build(ts, jobs, prim, avoid=()):
    """jobs: list of (source_metatile_entries, source_attr, recolor(tile_index, palette, px) -> px or None)."""
    mt, at, im = load(ts)
    pim = Image.open(PRIMARY[prim] / 'tiles.png'); pim.load()
    slots = free_slots(mt, im, avoid)
    made = {}
    new_ids = []
    for entries, attr, recolor in jobs:
        out = []
        for e in entries:
            t, p = e & 0x3FF, e >> 12
            key = (t, p, recolor.__name__)
            if key not in made:
                px = recolor(t, p, src_tile(im, pim, t))
                if px is None:
                    made[key] = None
                else:
                    px, np_ = px if isinstance(px, tuple) else (px, p)
                    slot = slots.pop(0)
                    put_tile(im, slot, px)
                    made[key] = (slot + 512, np_)
            nt = made[key]
            out.append(e if nt is None else (e & 0x0C00) | nt[0] | nt[1] << 12)
        mid = 0x200 + len(mt) // 16
        mt += struct.pack('<8H', *out)
        at += struct.pack('<H', attr)
        new_ids.append(mid)
    dst = GAME / 'secondary' / ts
    dst.mkdir(parents=True, exist_ok=True)
    (dst / 'metatiles.bin').write_bytes(bytes(mt))
    (dst / 'metatile_attributes.bin').write_bytes(bytes(at))
    im.save(dst / 'tiles.png')
    return new_ids

def entries_of(path_or_ts, local):
    if isinstance(path_or_ts, str):
        b, a = original(path_or_ts, 'metatiles.bin'), original(path_or_ts, 'metatile_attributes.bin')
    else:
        b, a = (path_or_ts / 'metatiles.bin').read_bytes(), (path_or_ts / 'metatile_attributes.bin').read_bytes()
    return list(struct.unpack_from('<8H', b, local * 16)), struct.unpack_from('<H', a, local * 2)[0]

# Window glass: light blue colors in the tile's palette become dark navy night glass.
def dark_glass(t, p, px):
    if t == 0: return None
    path = PRIMARY['general'] if p < 6 else BASE['slateport'][2]
    cols = pal(path, p)
    def glass(c): r, g, b = c; return b > r + 25 and b > 170 and b > g
    glassy = {i for i, c in enumerate(cols) if glass(c)}
    used = {v for r in px for v in r}
    if not (glassy & used): return None
    def near(target):
        return min(range(1, 16), key=lambda i: sum((a - b) ** 2 for a, b in zip(cols[i], target)))
    hi, lo = near((70, 80, 115)), near((35, 45, 85))
    # Brighter glass gets the lighter of the two dark tones, so the pane keeps its shape.
    return [[(hi if sum(cols[v]) > 600 else lo) if v in glassy else v for v in r] for r in px]

# Lit window glass, for the lights-on moment. Glow tiles move to Slateport palette 12
# (unused), whose glass colors are listed in 12.pla as light colors: the engine skips
# the night tint for them and blends them toward lamp yellow, so they glow after dark.
GLOW_PAL = 12
GLOW_HI, GLOW_LO = (255, 246, 197), (246, 213, 115)
glow_colors = [(0, 0, 0), GLOW_HI, GLOW_LO]   # index 0 transparent; 1-2 light colors

def glow_index(c):
    if c not in glow_colors:
        glow_colors.append(c)
        assert len(glow_colors) <= 16, 'glow palette full'
    return glow_colors.index(c)

def glow_glass(t, p, px):
    if t == 0: return None
    path = PRIMARY['general'] if p < 6 else BASE['slateport'][2]
    cols = pal(path, p)
    def glass(c): r, g, b = c; return b > r + 25 and b > 170 and b > g
    glassy = {i for i, c in enumerate(cols) if glass(c)}
    used = {v for r in px for v in r}
    if not (glassy & used): return None
    def to12(v):
        if v == 0: return 0
        if v in glassy: return 1 if sum(cols[v]) > 600 else 2
        return glow_index(cols[v])
    return [[to12(v) for v in r] for r in px], GLOW_PAL

def write_glow_palette():
    d = GAME / 'secondary/slateport/palettes'
    d.mkdir(parents=True, exist_ok=True)
    rows = glow_colors + [(0, 0, 0)] * (16 - len(glow_colors))
    (d / f'{GLOW_PAL:02d}.pal').write_text('JASC-PAL\r\n0100\r\n16\r\n' + ''.join(f'{r} {g} {b}\r\n' for r, g, b in rows))
    # gbagfx reads .pla lines in 64-character chunks: keep comments short.
    (d / f'{GLOW_PAL:02d}.pla').write_text('# Lit window glass (story stakes)\n1\n2\n')

# Forecast screen: dark gray interior (index 2) turns red (8), its glare (3) light red (12).
SCREEN = {951: (range(2, 7), range(4, 8)), 952: (range(2, 7), range(0, 6))}
def red_screen(t, p, px):
    if t not in SCREEN: return None
    rows, cols = SCREEN[t]
    out = [r[:] for r in px]
    for j in rows:
        for i in cols:
            if out[j][i] == 2: out[j][i] = 8
            elif out[j][i] == 3 and t == 951: out[j][i] = 12
    return out

if __name__ == '__main__':
    gen = entries_of(PRIMARY['general'], 0x013)
    s59, s5b = entries_of('slateport', 0x51), entries_of('slateport', 0x53)
    # Order matters: appended IDs and tile slots are assigned in this order.
    win = build('slateport', [(gen[0], gen[1], dark_glass), (s59[0], s59[1], dark_glass), (s5b[0], s5b[1], dark_glass),
                              (gen[0], gen[1], glow_glass), (s59[0], s59[1], glow_glass), (s5b[0], s5b[1], glow_glass)],
                'general', avoid=range(224, 228))
    write_glow_palette()
    m90, m91 = entries_of('lab', 0x90), entries_of('lab', 0x91)
    red = build('lab', [(m90[0], m90[1], red_screen), (m91[0], m91[1], red_screen)], 'building')
    print('Copperhold dark windows: 0x013 ->', hex(win[0]), ' 0x251 ->', hex(win[1]), ' 0x253 ->', hex(win[2]))
    print('Copperhold glowing windows: 0x013 ->', hex(win[3]), ' 0x251 ->', hex(win[4]), ' 0x253 ->', hex(win[5]))
    print('Station board red: 0x290 ->', hex(red[0]), ' 0x291 ->', hex(red[1]))

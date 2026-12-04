#!/usr/bin/env python3
"""Draw the launcher icon: a pixel-art beacon on a headland at dusk (original art).

Usage: make-app-icon.py OUT_DIR  -> OUT_DIR/icon-1024.png and OUT_DIR/AppIcon.icns
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

N = 32
def hexc(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))

SKY = [(0, "#141a40"), (5, "#232560"), (9, "#43307d"), (12, "#7a3c86"), (14, "#c0507a"),
       (16, "#ee7a4e"), (18, "#ffab55"), (19, "#ffd27a")]
SEA, SEA_HI, SEA_LIP, WAVE = hexc("#173670"), hexc("#25509a"), hexc("#ffcf86"), hexc("#5b8fd0")
SUN, SUN_CORE = hexc("#ffd77e"), hexc("#fff4c8")
ROCK, ROCK_DK, GRASS, GRASS_HI = hexc("#4a3a4c"), hexc("#2d2333"), hexc("#3d7a4c"), hexc("#69a85a")
WHITE, WHITE_SH, RED, RED_SH = hexc("#efe9de"), hexc("#c9c0b4"), hexc("#d13a3f"), hexc("#99262e")
IRON, LAMP, LAMP_HI = hexc("#262434"), hexc("#ffe58f"), hexc("#fffbe0")

def sky_color(y, x):
    for i, (row, col) in enumerate(SKY):
        nxt = SKY[i + 1][0] if i + 1 < len(SKY) else 99
        if row <= y < nxt:
            c = hexc(col)
            if y == nxt - 1 and i + 1 < len(SKY) and (x + y) % 2 == 0:  # checker dither into next band
                c = hexc(SKY[i + 1][1])
            return c
    return hexc(SKY[-1][1])

px = [[(0, 0, 0)] * N for _ in range(N)]
HORIZON = 20
for y in range(N):
    for x in range(N):
        if y < HORIZON:
            px[y][x] = sky_color(y, x)
        else:
            px[y][x] = SEA_HI if y < 22 else SEA

# stars
for x, y in ((3, 1), (9, 3), (17, 1), (21, 4), (13, 6), (2, 7), (30, 2)):
    px[y][x] = hexc("#f6f1ff") if (x + y) % 3 else hexc("#bfc6ff")

# sun sitting on the horizon
cx, cy, r = 10, HORIZON, 5
for y in range(HORIZON - r, HORIZON):
    for x in range(cx - r, cx + r + 1):
        d = (x - cx) ** 2 + (y - cy + 0.5) ** 2
        if d <= r * r:
            px[y][x] = SUN_CORE if d <= (r - 2) ** 2 else SUN

# sun path on the water
for y in range(HORIZON, N):
    half = max(0, 4 - (y - HORIZON) // 3)
    for x in range(cx - half, cx + half + 1):
        if (x + y) % 2 == 0 or y == HORIZON:
            px[y][x] = SEA_LIP
# waves
for x0, y in ((1, 23), (14, 24), (3, 27), (16, 28), (7, 30), (0, 25)):
    for x in range(x0, x0 + 3):
        if px[y][x] in (SEA, SEA_HI):
            px[y][x] = WAVE

# headland (right side)
edge = {17: 24, 18: 23, 19: 22, 20: 21, 21: 20, 22: 19, 23: 19, 24: 18, 25: 18, 26: 18, 27: 19, 28: 19, 29: 20, 30: 20, 31: 21}
for y, xl in edge.items():
    for x in range(xl, N):
        px[y][x] = ROCK if (x + y) % 5 else ROCK_DK
    px[y][xl] = ROCK_DK
for x in range(23, N):  # grassy cap
    y = min(yy for yy, xl in edge.items() if xl <= x)
    px[y][x] = GRASS_HI if x % 3 else GRASS
    if y + 1 < N: px[y + 1][x] = GRASS
# foam where the rock meets the sea
for y in range(HORIZON, N):
    xl = edge.get(y)
    if xl and xl - 1 >= 0 and (y % 2 == 0):
        px[y][xl - 1] = WHITE

# light beam: two soft tints of the sky (outer cone, brighter core), warm right at the lamp
lx, ly = 25, 6
BEAM, HAZE = hexc("#fff0b0"), hexc("#c8c2f4")
for x in range(0, lx):
    dist = lx - x
    spread = 0.5 + dist * 0.3
    for y in range(HORIZON):
        dy = abs(y - ly)
        if dy > spread:
            continue
        fade = 1 - dist / (lx + 10)
        if dist <= 2 and dy <= 1:
            px[y][x] = BEAM
        elif dy <= spread * 0.45:
            px[y][x] = mix(px[y][x], HAZE, 0.5 * fade + 0.1)
        else:
            px[y][x] = mix(px[y][x], HAZE, 0.25 * fade + 0.05)

# beacon tower
for y in range(9, 18):
    w0, w1 = (25, 28) if y < 14 else (24, 29)
    band = WHITE if ((y - 9) // 2) % 2 == 0 else RED
    shade = WHITE_SH if band == WHITE else RED_SH
    for x in range(w0, w1 + 1):
        px[y][x] = shade if x == w1 else band
for x in (26, 27):  # door
    px[16][x] = px[17][x] = IRON
for x in range(24, 30):  # gallery
    px[8][x] = IRON
for y in range(5, 8):  # lantern room
    for x in range(25, 29):
        px[y][x] = IRON if x in (25, 28) and y != 6 else (LAMP_HI if y == 6 else LAMP)
for x in range(25, 29): px[4][x] = RED
for x in range(26, 28): px[3][x] = RED_SH
px[2][26] = IRON

# gulls, dark against the dusk glow
GULL = hexc("#2a1d3e")
for gx, gy in ((3, 14), (14, 12), (19, 15)):
    px[gy][gx] = px[gy][gx + 2] = GULL
    px[gy + 1][gx + 1] = GULL

def render(out):
    out.mkdir(parents=True, exist_ok=True)
    art = Image.new("RGB", (N, N))
    art.putdata([c for row in px for c in row])
    side, cell = 1024, 26
    tile = art.resize((N * cell, N * cell), Image.NEAREST)          # 832 px, Apple's ~824 icon body
    mask = Image.new("L", tile.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, tile.width - 1, tile.height - 1), radius=186, fill=255)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    off = ((side - tile.width) // 2, (side - tile.height) // 2 - 6)
    shadow = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 90), (off[0], off[1] + 12), mask)
    canvas = Image.alpha_composite(canvas, shadow.filter(ImageFilter.GaussianBlur(14)))
    body = Image.new("RGBA", tile.size)
    body.paste(tile.convert("RGBA"), (0, 0))
    body.putalpha(mask)
    canvas.alpha_composite(body, off)
    canvas.save(out / "icon-1024.png")
    iconset = out / "AppIcon.iconset"
    iconset.mkdir(exist_ok=True)
    for s in (16, 32, 128, 256, 512):
        canvas.resize((s, s), Image.LANCZOS).save(iconset / f"icon_{s}x{s}.png")
        canvas.resize((s * 2, s * 2), Image.LANCZOS).save(iconset / f"icon_{s}x{s}@2x.png")
    subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(out / "AppIcon.icns")], check=True)

if __name__ == "__main__":
    render(Path(sys.argv[1]))

"""Tips for trees under the snowy cliff rim (Sootopolis-secondary maps).

The rim metatiles use both layers, so the tip has no free slot. For each rim metatile above a
crown, merge every quadrant's top tile into its bottom tile (same palette only) as a new
Sootopolis tile, then the top layer holds only the tip. Layer type becomes split, so the merged
rim stays under sprites and the tip draws over them, as native tips do.
Usage: snowtip.py [--apply]
"""
import json, struct, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
E = ROOT / ".local/engine"
APPLY = "--apply" in sys.argv
SEC = "data/tilesets/secondary/sootopolis"
OK = {0x1D4: {0x1DC, 0x1CE, 0x1F2, 0x1C6, 0x1F0, 0x1E8, 0x1EE, 0x1DE},
      0x1D5: {0x1DD, 0x1CF, 0x1F3, 0x1C7, 0x1F1, 0x1E9, 0x1EF}}
# Lone-tree crowns (1D6/1D7) take the same tips as the forest crowns in native maps.
OK[0x1D6], OK[0x1D7] = OK[0x1D4], OK[0x1D5]
def pick(rel, f):
    g = ROOT / "game" / rel / f
    return g if g.exists() else E / rel / f
m = bytearray(pick(SEC, "metatiles.bin").read_bytes())
a = bytearray(pick(SEC, "metatile_attributes.bin").read_bytes())
sec_png = Image.open(pick(SEC, "tiles.png")); sec_pal = sec_png.getpalette()
sec_px = sec_png.load(); sec_w, sec_h = sec_png.size
pri_png = Image.open(pick("data/tilesets/primary/general", "tiles.png")); pri_px = pri_png.load()
gm = pick("data/tilesets/primary/general", "metatiles.bin").read_bytes()
TIP = {0x1D4: (7, struct.unpack_from("<8H", gm, 0x1CE * 16)[7]), 0x1D5: (6, struct.unpack_from("<8H", gm, 0x1CF * 16)[6])}
TIP[0x1D6], TIP[0x1D7] = TIP[0x1D4], TIP[0x1D5]

def tile_pixels(entry):
    t = entry & 0x3FF; hf = entry >> 10 & 1; vf = entry >> 11 & 1
    src, i = (pri_px, t) if t < 512 else (sec_px, t - 512)
    ox, oy = (i % 16) * 8, (i // 16) * 8
    return [[src[ox + (7 - x if hf else x), oy + (7 - y if vf else y)] for x in range(8)] for y in range(8)]

new_tiles = []  # list of 8x8 index grids appended to the secondary sheet
def _existing(i):
    ox, oy = (i % 16) * 8, (i // 16) * 8
    return [[sec_px[ox + x, oy + y] for x in range(8)] for y in range(8)]
def tile_slot(grid):
    n_existing = (sec_w // 8) * (sec_h // 8)
    for i in range(n_existing):  # reuse a tile from an earlier run
        if _existing(i) == grid:
            return 512 + i
    for k, g in enumerate(new_tiles):
        if g == grid:
            return 512 + n_existing + k
    new_tiles.append(grid)
    return 512 + n_existing + len(new_tiles) - 1

made, flags, total = {}, [], 0
layouts = [l for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"] if "name" in l]
for l in layouts:
    if not l["name"].startswith("Meridian") or l["secondary_tileset"] != "gTileset_Sootopolis":
        continue
    p = ROOT / "game/data/layouts" / l["name"].removesuffix("_Layout") / "map.bin"
    if not p.exists():
        continue
    d = list(struct.unpack("<%dH" % (p.stat().st_size // 2), p.read_bytes())); W, H = l["width"], l["height"]
    changed = False
    for y in range(1, H):
        for x in range(W):
            t = d[y * W + x] & 0x3FF
            if t not in OK:
                continue
            above = d[(y - 1) * W + x] & 0x3FF
            if above in OK[t] or above < 0x200:
                continue
            key = (above, t)
            if key not in made:
                ent = list(struct.unpack_from("<8H", m, (above - 0x200) * 16))
                at = struct.unpack_from("<H", a, (above - 0x200) * 2)[0]
                if not any(ent[4:]):
                    continue  # tipper handles a free top layer
                ok = True
                for q in range(4):
                    b, tp = ent[q], ent[q + 4]
                    if tp & 0x3FF == 0:
                        continue
                    if (b >> 12) != (tp >> 12):
                        ok = False; break
                    gb, gt = tile_pixels(b), tile_pixels(tp)
                    merged = [[gt[yy][xx] if gt[yy][xx] else gb[yy][xx] for xx in range(8)] for yy in range(8)]
                    ent[q] = (b & 0xF000) | tile_slot(merged)
                    ent[q + 4] = 0
                if not ok:
                    flags.append((l["name"], x, y - 1, f"{above:03X} mixes palettes")); continue
                q, tip = TIP[t]
                ent[q] = tip
                at = (at & 0x0FFF) | 0x2000  # split: bottom under sprites, tip over
                for i in range(len(a) // 2):  # reuse a metatile from an earlier run
                    if list(struct.unpack_from("<8H", m, i * 16)) == ent and struct.unpack_from("<H", a, i * 2)[0] == at:
                        made[key] = 0x200 + i; break
                else:
                    made[key] = 0x200 + len(a) // 2
                    m += struct.pack("<8H", *ent); a += struct.pack("<H", at)
            d[(y - 1) * W + x] = (d[(y - 1) * W + x] & ~0x3FF) | made[key]
            changed = True; total += 1
    if APPLY and changed:
        p.write_bytes(struct.pack("<%dH" % len(d), *d))
if APPLY and new_tiles or APPLY and len(a) // 2 > len(pick(SEC, 'metatile_attributes.bin').read_bytes()) // 2:
    rows = (len(new_tiles) + 15) // 16
    out = Image.new("P", (sec_w, sec_h + rows * 8)); out.putpalette(sec_pal)
    out.paste(sec_png, (0, 0)); px = out.load()
    n0 = (sec_w // 8) * (sec_h // 8)
    for k, g in enumerate(new_tiles):
        i = n0 + k; ox, oy = (i % 16) * 8, (i // 16) * 8
        for yy in range(8):
            for xx in range(8):
                px[ox + xx, oy + yy] = g[yy][xx]
    g = ROOT / "game" / SEC
    out.save(g / "tiles.png"); (g / "metatiles.bin").write_bytes(m); (g / "metatile_attributes.bin").write_bytes(a)
print("new metatiles", len(made), "new tiles", len(new_tiles), "cells", total)
for f in flags:
    print("FLAG", *f)

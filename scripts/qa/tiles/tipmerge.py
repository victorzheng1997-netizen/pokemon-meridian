"""Tips for the crowns the other tools can't reach: under fences, ledges, hedges and props.

For the quarter where the tip goes, paint the native tip into the bottom (grass) tile when it
shares the tip's palette. If the top tile there also shares that palette (a hedge), it is merged
in underneath the tip and the top slot is cleared. Otherwise the top content (fence, ledge rock)
keeps drawing over the merged tip. New tiles and metatiles go into the map's secondary tileset;
identical ones already there are reused, so reruns don't grow the sheet.
Usage: tipmerge.py [--apply]
"""
import json, re, struct, subprocess, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
(ROOT / ".local/qa/tiles").mkdir(parents=True, exist_ok=True)
E = ROOT / ".local/engine"
APPLY = "--apply" in sys.argv
OK = {0x1D4: {0x1DC, 0x1CE, 0x1F2, 0x1C6, 0x1F0, 0x1E8, 0x1EE, 0x1DE},
      0x1D5: {0x1DD, 0x1CF, 0x1F3, 0x1C7, 0x1F1, 0x1E9, 0x1EF}}
# Lone-tree crowns (1D6/1D7) take the same tips as the forest crowns in native maps.
OK[0x1D6], OK[0x1D7] = OK[0x1D4], OK[0x1D5]
hdr = (E / "src/data/tilesets/headers.h").read_text()
mts = (E / "src/data/tilesets/metatiles.h").read_text()
gfx = (E / "src/data/tilesets/graphics.h").read_text()
def rel_of(ts):
    body = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % ts, hdr, re.S).group(1)
    sym = re.search(r"\.metatiles = (\w+)", body).group(1)
    return re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles.bin\"\)" % sym, mts).group(1)
def pick(rel, f):
    g = ROOT / "game" / rel / f
    return g if g.exists() else E / rel / f
def vanilla_count(rel):
    b = subprocess.run(["git", "-C", str(E), "show", f"HEAD:{rel}/metatiles.bin"], capture_output=True).stdout
    return len(b) // 16

GEN = "data/tilesets/primary/general"
gm = pick(GEN, "metatiles.bin").read_bytes()
ga = pick(GEN, "metatile_attributes.bin").read_bytes()
pri_px = Image.open(pick(GEN, "tiles.png")).load()
TIP = {0x1D4: (7, struct.unpack_from("<8H", gm, 0x1CE * 16)[7]), 0x1D5: (6, struct.unpack_from("<8H", gm, 0x1CF * 16)[6])}
TIP[0x1D6], TIP[0x1D7] = TIP[0x1D4], TIP[0x1D5]

class Sec:
    def __init__(self, ts):
        self.rel = rel_of(ts)
        self.m = bytearray(pick(self.rel, "metatiles.bin").read_bytes())
        self.a = bytearray(pick(self.rel, "metatile_attributes.bin").read_bytes())
        self.png = Image.open(pick(self.rel, "tiles.png")); self.png.load()
        self.w, self.h = self.png.size
        self.grids = [self.grid_at(i) for i in range((self.w // 8) * (self.h // 8))]
        self.added_tiles = 0; self.dirty = False
        self.vanilla = vanilla_count(self.rel)
    def grid_at(self, i):
        px = self.png.load(); ox, oy = (i % 16) * 8, (i // 16) * 8
        return tuple(tuple(px[ox + x, oy + y] for x in range(8)) for y in range(8))
    def used(self):
        u = set()
        for i in range(len(self.m) // 2):
            t = struct.unpack_from("<H", self.m, i * 2)[0] & 0x3FF
            if t >= 512: u.add(t - 512)
        return u
    def tile(self, grid):
        grid = tuple(tuple(r) for r in grid)
        for i, g in enumerate(self.grids):
            if g == grid and any(any(r) for r in g):
                return 512 + i
        used = self.used()
        for i, g in enumerate(self.grids):  # an unreferenced blank slot first
            if i and i not in used and not any(any(r) for r in g):
                self.grids[i] = grid; self.added_tiles += 1; self.dirty = True
                return 512 + i
        if len(self.grids) >= 512:
            return None
        self.grids.append(grid); self.added_tiles += 1; self.dirty = True
        return 512 + len(self.grids) - 1
    def metatile(self, ent, at):
        for i in range(len(self.a) // 2):
            if list(struct.unpack_from("<8H", self.m, i * 16)) == ent and struct.unpack_from("<H", self.a, i * 2)[0] == at:
                return 0x200 + i
        self.m += struct.pack("<8H", *ent); self.a += struct.pack("<H", at); self.dirty = True
        return 0x200 + len(self.a) // 2 - 1
    def palette(self, n):
        rel = GEN if n < 6 else self.rel
        f = pick(rel, "palettes/%02d.pal" % n)
        return [tuple(map(int, r.split())) for r in f.read_text().split("\n")[3:19]]
    def pixels(self, entry):
        t = entry & 0x3FF; hf = entry >> 10 & 1; vf = entry >> 11 & 1
        if t < 512:
            src, ox, oy = pri_px, (t % 16) * 8, (t // 16) * 8
            return [[src[ox + (7 - x if hf else x), oy + (7 - y if vf else y)] for x in range(8)] for y in range(8)]
        g = self.grids[t - 512]
        return [[g[7 - y if vf else y][7 - x if hf else x] for x in range(8)] for y in range(8)]
    def save(self):
        if not self.dirty:
            return
        rows = (len(self.grids) + 15) // 16
        out = Image.new("P", (self.w, rows * 8)); out.putpalette(self.png.getpalette())
        px = out.load()
        for i, g in enumerate(self.grids):
            ox, oy = (i % 16) * 8, (i // 16) * 8
            for y in range(8):
                for x in range(8):
                    px[ox + x, oy + y] = g[y][x]
        d = ROOT / "game" / self.rel; d.mkdir(parents=True, exist_ok=True)
        if self.added_tiles:
            out.save(d / "tiles.png")
        (d / "metatiles.bin").write_bytes(self.m); (d / "metatile_attributes.bin").write_bytes(self.a)

secs = {}; flags = []; total = 0; done = []; notes = []
layouts = [l for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"] if "name" in l]
for l in layouts:
    if not l["name"].startswith("Meridian") or l["primary_tileset"] != "gTileset_General":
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
            a = d[(y - 1) * W + x] & 0x3FF
            if a in OK[t]:
                continue
            ts = l["secondary_tileset"]
            if ts not in secs:
                secs[ts] = Sec(ts)
            S = secs[ts]
            if l["secondary_tileset"] == "gTileset_Lilycove" and a in (0x2C3, 0x2C4):
                continue  # Lilycove's own native tips
            if a >= 0x200 and a - 0x200 >= S.vanilla:
                continue  # already one of ours
            if a < 0x200:
                ent = list(struct.unpack_from("<8H", gm, a * 16)); at = struct.unpack_from("<H", ga, a * 2)[0]
            else:
                ent = list(struct.unpack_from("<8H", S.m, (a - 0x200) * 16)); at = struct.unpack_from("<H", S.a, (a - 0x200) * 2)[0]
            q, tip = TIP[t]; qb = q - 4
            if ent[qb] >> 12 != tip >> 12:
                # flatten: the quadrant's top over its bottom, in the top's palette, then the tip on top
                if not ent[q] & 0x3FF:
                    flags.append((l["name"], x, y - 1, f"{a:03X} base palette {ent[qb] >> 12}, no top")); continue
                tpal, bpal = ent[q] >> 12, ent[qb] >> 12
                top, bot, tp = S.pixels(ent[q]), S.pixels(ent[qb]), S.pixels(tip)
                P, Q = S.palette(tpal), S.palette(bpal)
                grid = [r[:] for r in top]; worst = 0; filled = 0
                for yy in range(8):
                    for xx in range(8):
                        if top[yy][xx] or tp[yy][xx]:
                            continue
                        c = Q[bot[yy][xx]] if bot[yy][xx] else None
                        if c is None:
                            continue
                        j, dist = min(((j, sum((u - v) ** 2 for u, v in zip(P[j], c))) for j in range(1, 16)), key=lambda z: z[1])
                        if dist > 1200:  # no close colour: extend the nearest opaque top pixel instead
                            j = min(((abs(yy - v) + abs(xx - u), top[v][u]) for v in range(8) for u in range(8) if top[v][u]), default=(0, 0))[1]
                            dist = 0; filled += 1
                        grid[yy][xx] = j; worst = max(worst, dist)
                if worst > 1200:
                    flags.append((l["name"], x, y - 1, f"{a:03X} flatten colour distance {worst}")); continue
                ti = S.tile(grid)
                if ti is None or len(S.a) // 2 >= 512:
                    flags.append((l["name"], x, y - 1, f"{ts} full")); continue
                ent[qb] = (tpal << 12) | ti; ent[q] = tip
                if at >> 12 == 1:
                    at = (at & 0x0FFF) | 0x2000
                new = S.metatile(ent, at)
                d[(y - 1) * W + x] = (d[(y - 1) * W + x] & ~0x3FF) | new
                changed = True; total += 1; done.append((l['name'].removesuffix('_Layout'), x, y - 1)); notes.append((l["name"], x, y - 1, f"flattened, colour distance {worst}, filled {filled}"))
                continue
            grid = S.pixels(ent[qb])
            if ent[q] & 0x3FF and ent[q] >> 12 == tip >> 12:
                top = S.pixels(ent[q])
                grid = [[top[yy][xx] or grid[yy][xx] for xx in range(8)] for yy in range(8)]
                ent[q] = 0
            tp = S.pixels(tip)
            grid = [[tp[yy][xx] or grid[yy][xx] for xx in range(8)] for yy in range(8)]
            if ent[q] & 0x3FF:  # other-palette top (fence, ledge): cut the tip's outline out of it
                top = S.pixels(ent[q])
                cut = [[0 if tp[yy][xx] else top[yy][xx] for xx in range(8)] for yy in range(8)]
                if any(any(r) for r in cut):
                    ct = S.tile(cut)
                    if ct is None:
                        flags.append((l["name"], x, y - 1, f"{ts} full")); continue
                    ent[q] = (ent[q] & 0xF000) | ct
                else:
                    ent[q] = 0
            ti = S.tile(grid)
            if ti is None or len(S.a) // 2 >= 512:
                flags.append((l["name"], x, y - 1, f"{ts} full")); continue
            ent[qb] = (tip & 0xF000) | ti
            new = S.metatile(ent, at)
            d[(y - 1) * W + x] = (d[(y - 1) * W + x] & ~0x3FF) | new
            changed = True; total += 1; done.append((l['name'].removesuffix('_Layout'), x, y - 1))
    if APPLY and changed:
        p.write_bytes(struct.pack("<%dH" % len(d), *d))
if APPLY:
    for S in secs.values():
        S.save()
json.dump(done, open((ROOT / '.local/qa/tiles' / "merge-cells.json"), "w"))
print("cells", total, {k: v.added_tiles for k, v in secs.items() if v.added_tiles})
for f in notes:
    print("NOTE", *f)
for f in flags:
    print("FLAG", *f)

"""Give every General round-tree crown its tip, whatever surface sits above it.

Grass above a crown becomes the native tip tile (1CE/1CF). Any other surface gets a new
metatile in the layout's secondary tileset: the surface's own metatile with the native tip
tile laid on its top layer (1CE's bottom-right quarter over a left crown, 1CF's bottom-left
quarter over a right crown). A covered surface becomes split, so the tip draws over sprites
the way native tips do. Collision and elevation bits are kept.
Usage: tipper.py [--apply]
"""
import json, shutil, struct, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
E = ROOT / ".local/engine"
APPLY = "--apply" in sys.argv
OK = {0x1D4: {0x1DC, 0x1CE, 0x1F2, 0x1C6, 0x1F0, 0x1E8, 0x1EE, 0x1DE},
      0x1D5: {0x1DD, 0x1CF, 0x1F3, 0x1C7, 0x1F1, 0x1E9, 0x1EF}}
# Lone-tree crowns (1D6/1D7) take the same tips as the forest crowns in native maps.
OK[0x1D6], OK[0x1D7] = OK[0x1D4], OK[0x1D5]

def ts_dir(name):
    hdr = (E / "src/data/tilesets/headers.h").read_text()
    import re
    body = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % name, hdr, re.S).group(1)
    sym = re.search(r"\.metatiles = (\w+)", body).group(1)
    mts = (E / "src/data/tilesets/metatiles.h").read_text()
    path = re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles.bin\"\)" % sym, mts).group(1)
    return path  # e.g. data/tilesets/secondary/sootopolis

class TS:
    def __init__(self, rel):
        self.rel = rel
        g = ROOT / "game" / rel
        pick = lambda f: (g / f) if (g / f).exists() else (E / rel / f)  # the game overlay wins file by file
        self.m = bytearray(pick("metatiles.bin").read_bytes())
        self.a = bytearray(pick("metatile_attributes.bin").read_bytes())
        self.dirty = False
    def entries(self, i):
        return list(struct.unpack_from("<8H", self.m, i * 16))
    def attr(self, i):
        return struct.unpack_from("<H", self.a, i * 2)[0]
    def add(self, entries, attr):
        for i in range(len(self.a) // 2):  # reuse an identical metatile from an earlier run
            if self.entries(i) == list(entries) and self.attr(i) == attr:
                return i
        self.m += struct.pack("<8H", *entries); self.a += struct.pack("<H", attr); self.dirty = True
        return len(self.a) // 2 - 1
    def save(self):
        g = ROOT / "game" / self.rel
        g.mkdir(parents=True, exist_ok=True)
        (g / "metatiles.bin").write_bytes(self.m); (g / "metatile_attributes.bin").write_bytes(self.a)

gen = TS("data/tilesets/primary/general")
TIP = {0x1D4: (7, gen.entries(0x1CE)[7]), 0x1D5: (6, gen.entries(0x1CF)[6])}
TIP[0x1D6], TIP[0x1D7] = TIP[0x1D4], TIP[0x1D5]
tsets = {}
made = {}  # (secondary, base id, crown) -> new id
layouts = [l for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"] if "name" in l]
def words(p):
    b = Path(p).read_bytes(); return list(struct.unpack("<%dH" % (len(b) // 2), b))

flags = []; total = defaultdict(int)
for l in layouts:
    if not l["name"].startswith("Meridian") or l["primary_tileset"] != "gTileset_General":
        continue
    p = ROOT / "game/data/layouts" / l["name"].removesuffix("_Layout") / "map.bin"
    if not p.exists():
        continue
    d = words(p); W, H = l["width"], l["height"]; changed = False
    sec = l["secondary_tileset"]
    for y in range(1, H):
        for x in range(W):
            t = d[y * W + x] & 0x3FF
            if t not in OK:
                continue
            a = d[(y - 1) * W + x] & 0x3FF
            if a in OK[t]:
                continue
            if a == 0x001:
                new = 0x1CE if t == 0x1D4 else 0x1CF
            else:
                key = (sec, a, t)
                if key not in made:
                    if sec not in tsets:
                        tsets[sec] = TS(ts_dir(sec))
                    S = tsets[sec]
                    base = gen if a < 0x200 else S
                    i = a if a < 0x200 else a - 0x200
                    ent = base.entries(i); at = base.attr(i)
                    q, tip = TIP[t]
                    snow = sec == "gTileset_Sootopolis" and a in (0x2E1, 0x2FD, 0x2D9, 0x2DA, 0x2DC)
                    if ent[q] & 0x3FF and ent[q] != ent[q - 4]:
                        flags.append((l["name"], x, y - 1, f"top layer of {a:03X} already used")); continue
                    ent[q] = tip
                    if (at >> 12) == 1:  # covered -> split
                        at = (at & 0x0FFF) | 0x2000
                    if len(S.a) // 2 >= 512:
                        if a in (0x118, 0x119, 0x11A, 0x120, 0x121, 0x122, 0x128, 0x129, 0x12A):
                            new = 0x1CE if t == 0x1D4 else 0x1CF  # tileset full: grass tip, path loses a cell
                            d[(y - 1) * W + x] = (d[(y - 1) * W + x] & ~0x3FF) | new
                            changed = True; total[l["name"]] += 1; continue
                        flags.append((l["name"], x, y - 1, f"{sec} full")); continue
                    made[key] = 0x200 + S.add(ent, at)
                new = made[key]
            d[(y - 1) * W + x] = (d[(y - 1) * W + x] & ~0x3FF) | new
            changed = True; total[l["name"]] += 1
    if APPLY and changed:
        p.write_bytes(struct.pack("<%dH" % len(d), *d))
if APPLY:
    for S in tsets.values():
        if S.dirty:
            S.save()
for k, v in made.items():
    print(f"new {k[0]} {v:03X} = {k[1]:03X} + tip over {k[2]:03X}")
for f in flags:
    print("FLAG", *f)
print(dict(total), sum(total.values()))

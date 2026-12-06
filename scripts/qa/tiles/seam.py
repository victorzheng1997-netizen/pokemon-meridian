"""Seam check: where two neighbouring cells meet, sand on one side must not meet water on the other.

Classes each edge pixel as sand, water or other from the native sand (124) and water (170) colours,
then counts border positions where one side is sand and the other water. Usage:
seam.py [--native] [--min N] [MAP ...]   (writes seam.json for Meridian runs)
"""
import importlib.util, json, struct, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; E = ROOT / ".local/engine"
(ROOT / ".local/qa/tiles").mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location("rm", ROOT / "scripts/qa/render-maps.py")
rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
NATIVE = "--native" in sys.argv
MIN = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 3
only = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()]
_e = {}
def edges(l, t):
    key = (l["primary_tileset"], l["secondary_tileset"], t)
    if key not in _e:
        im = rm.metatile(E, key[0], key[1], t).convert("RGB"); px = im.load()
        cl = lambda p: "S" if p in SAND else "W" if p in WATER else "O"
        _e[key] = {"N": [cl(px[i, 0]) for i in range(16)], "S": [cl(px[i, 15]) for i in range(16)],
                   "W": [cl(px[0, i]) for i in range(16)], "E": [cl(px[15, i]) for i in range(16)]}
    return _e[key]
SAND = WATER = None
out = {}; tot = 0
for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"]:
    if "name" not in l or l["primary_tileset"] != "gTileset_General" or l["name"].startswith("Meridian") == NATIVE:
        continue
    name = l["name"].removesuffix("_Layout")
    if only and name not in only:
        continue
    p = E / l["blockdata_filepath"] if NATIVE else ROOT / "game/data/layouts" / name / "map.bin"
    if not p.exists():
        continue
    b = p.read_bytes(); W, H = l["width"], l["height"]; d = struct.unpack("<%dH" % (len(b) // 2), b)
    if len(d) < W * H:
        continue
    if SAND is None:
        SAND = set(rm.metatile(E, "gTileset_General", l["secondary_tileset"], 0x124).convert("RGB").getdata())
        WATER = set(rm.metatile(E, "gTileset_General", l["secondary_tileset"], 0x170).convert("RGB").getdata())
    hits = []
    try:
        edges(l, 0x001)
    except Exception:
        continue
    for y in range(H):
        for x in range(W):
            a = edges(l, d[y * W + x] & 0x3FF)
            for dx, dy, ea, eb in ((1, 0, "E", "W"), (0, 1, "S", "N")):
                X, Y = x + dx, y + dy
                if X >= W or Y >= H:
                    continue
                bb = edges(l, d[Y * W + X] & 0x3FF)
                n = sum(1 for u, v in zip(a[ea], bb[eb]) if {u, v} == {"S", "W"})
                if n >= MIN:
                    hits.append([x, y, "E" if dx else "S", n])
    if hits:
        out[name] = hits; tot += len(hits)
for n, h in sorted(out.items(), key=lambda kv: -len(kv[1])):
    print(f"{n}: {len(h)}", " ".join(f"({x},{y}){s}{k}" for x, y, s, k in h[:12]))
print("total", tot, file=sys.stderr)
if not NATIVE:
    json.dump(out, open((ROOT / '.local/qa/tiles' / "seam.json"), "w"))

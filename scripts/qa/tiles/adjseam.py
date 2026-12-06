"""General seam check for every terrain and interior.

A pair of neighbouring metatiles is suspicious when Emerald never places that pair that way round
AND the colours across the shared border jump much more than they do just inside either tile.
Usage: adjseam.py [--ratio R] [--min D] [MAP ...]   writes adjseam.json
"""
import importlib.util, json, struct, sys
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; E = ROOT / ".local/engine"
(ROOT / ".local/qa/tiles").mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location("adj_rm", ROOT / "scripts/qa/render-maps.py")
rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
arg = lambda k, v: type(v)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else v
RATIO, MIN = arg("--ratio", 2.5), arg("--min", 40.0)
only = [a for a in sys.argv[1:] if a.startswith("Meridian")]
layouts = [l for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"] if "name" in l]
def key(l, t):
    return (l["primary_tileset"], t) if t < 0x200 else (l["primary_tileset"], l["secondary_tileset"], t)
def load(l, mer):
    name = l["name"].removesuffix("_Layout")
    p = ROOT / "game/data/layouts" / name / "map.bin" if mer else E / l["blockdata_filepath"]
    if not p.exists():
        p = E / l["blockdata_filepath"]
        if not p.exists():
            return None
    b = p.read_bytes(); d = struct.unpack("<%dH" % (len(b) // 2), b)
    return d if len(d) >= l["width"] * l["height"] else None
seen = set()
for l in layouts:
    if l["name"].startswith("Meridian"):
        continue
    d = load(l, False)
    if not d:
        continue
    W, H = l["width"], l["height"]
    for y in range(H):
        for x in range(W):
            a = d[y * W + x] & 0x3FF
            if x + 1 < W: seen.add((key(l, a), key(l, d[y * W + x + 1] & 0x3FF), "E"))
            if y + 1 < H: seen.add((key(l, a), key(l, d[(y + 1) * W + x] & 0x3FF), "S"))
_px = {}
def px(l, t):
    k = (l["primary_tileset"], l["secondary_tileset"], t)
    if k not in _px:
        _px[k] = rm.metatile(E, *k).convert("RGB").load()
    return _px[k]
dist = lambda p, q: sum((u - v) ** 2 for u, v in zip(p, q)) ** 0.5
def score(pa, pb, dirn):
    if dirn == "E":
        seam = sum(dist(pa[15, i], pb[0, i]) for i in range(16)) / 16
        base = (sum(dist(pa[14, i], pa[15, i]) for i in range(16)) + sum(dist(pb[0, i], pb[1, i]) for i in range(16))) / 32
    else:
        seam = sum(dist(pa[i, 15], pb[i, 0]) for i in range(16)) / 16
        base = (sum(dist(pa[i, 14], pa[i, 15]) for i in range(16)) + sum(dist(pb[i, 0], pb[i, 1]) for i in range(16))) / 32
    return seam, base
out = defaultdict(list)
for l in layouts:
    name = l["name"].removesuffix("_Layout")
    if not name.startswith("Meridian") or (only and name not in only):
        continue
    d = load(l, True)
    if not d:
        continue
    try:
        px(l, 0)
    except Exception:
        continue
    W, H = l["width"], l["height"]
    for y in range(H):
        for x in range(W):
            a = d[y * W + x] & 0x3FF
            for dx, dy, dirn in ((1, 0, "E"), (0, 1, "S")):
                X, Y = x + dx, y + dy
                if X >= W or Y >= H:
                    continue
                b = d[Y * W + X] & 0x3FF
                if (key(l, a), key(l, b), dirn) in seen or a == b:
                    continue
                seam, base = score(px(l, a), px(l, b), dirn)
                if seam >= MIN and seam >= RATIO * max(base, 8):
                    out[name].append([x, y, dirn, f"{a:03X}", f"{b:03X}", round(seam)])
json.dump(out, open((ROOT / '.local/qa/tiles' / "adjseam.json"), "w"))
for n, h in sorted(out.items(), key=lambda kv: -len(kv[1])):
    print(f"{n}: {len(h)}", " ".join(f"({x},{y}){s}" for x, y, s, *_ in h[:10]))
print("total", sum(len(h) for h in out.values()))

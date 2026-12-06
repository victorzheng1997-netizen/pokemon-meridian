"""Data-driven sand auto-tiler for the General tileset (grass and water shores).

Learns from native General layouts which sand piece Emerald uses for each neighbourhood:
the class of the four neighbours (Sand, Grass, Water, Other), plus the four diagonals when all
four sides are sand (inner corners). Then re-pieces every Meridian sand cell to the native
choice. Also gives tree crowns under sand their tip, and widens one-tile sand strips along their
whole run into plain grass. Collision and elevation bits are never touched.
Usage: autotile.py [--apply] [MAP ...]
"""
import importlib.util, json, struct, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
(ROOT / ".local/qa/tiles").mkdir(parents=True, exist_ok=True)
E = ROOT / ".local/engine"
GRASS_SAND = {0x118, 0x119, 0x11A, 0x120, 0x121, 0x122, 0x128, 0x129, 0x12A}
WATER_SAND = {0x11B, 0x11C, 0x11D, 0x123, 0x124, 0x125, 0x12B, 0x12C, 0x12D, 0x13D, 0x13E}
FAMILY = GRASS_SAND | WATER_SAND
GREENERY = {0x001, 0x002, 0x003, 0x004, 0x00D, 0x01B} | set(range(0x1C0, 0x200))
ORTH = [("N", 0, -1), ("S", 0, 1), ("W", -1, 0), ("E", 1, 0)]
DIAG = [("NW", -1, -1), ("NE", 1, -1), ("SW", -1, 1), ("SE", 1, 1)]
STRIP = {"N": (0, 13, 16, 16), "S": (0, 0, 16, 3), "W": (13, 0, 16, 16), "E": (0, 0, 3, 16),
         "NW": (12, 12, 16, 16), "NE": (0, 12, 4, 16), "SW": (12, 0, 16, 4), "SE": (0, 0, 4, 4)}

spec = importlib.util.spec_from_file_location("rm", ROOT / "scripts/qa/render-maps.py")
rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
_img = {}
def img(l, t):
    key = (l["primary_tileset"], l["secondary_tileset"], t)
    if key not in _img:
        _img[key] = rm.metatile(E, key[0], key[1], t).convert("RGB")
    return _img[key]
_cls = {}
GR = WA = None
def cls(l, t, side):
    """Class of neighbour tile t, seen from the sand cell on the given side of it."""
    global GR, WA
    if t in FAMILY:
        return "S"
    if t in GREENERY:
        return "G"
    key = (l["secondary_tileset"] if t >= 0x200 else "P", t, side)
    if key not in _cls:
        if GR is None:
            GR = set(img(l, 0x001).get_flattened_data())
            WA = set(img(l, 0x170).get_flattened_data())
        px = list(img(l, t).crop(STRIP[side]).get_flattened_data())
        g = sum(p in GR for p in px) / len(px); w = sum(p in WA for p in px) / len(px)
        _cls[key] = "G" if g >= 0.6 else "W" if w >= 0.6 else "O"
    return _cls[key]

def words(p):
    b = Path(p).read_bytes(); return list(struct.unpack("<%dH" % (len(b) // 2), b))
layouts = [l for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"] if "name" in l]

def keyof(l, d, W, H, x, y):
    t = d[y * W + x] & 0x3FF
    k = []
    for s, dx, dy in ORTH:
        X, Y = x + dx, y + dy
        k.append(cls(l, d[Y * W + X] & 0x3FF, s) if 0 <= X < W and 0 <= Y < H else "S")
    if all(c == "S" for c in k):
        for s, dx, dy in DIAG:
            X, Y = x + dx, y + dy
            k.append(cls(l, d[Y * W + X] & 0x3FF, s) if 0 <= X < W and 0 <= Y < H else "S")
    return tuple(k)

# learn
learn = defaultdict(Counter)
for l in layouts:
    if l["name"].startswith("Meridian") or l["primary_tileset"] != "gTileset_General":
        continue
    p = E / l["blockdata_filepath"]
    if not p.exists():
        continue
    d = words(p); W, H = l["width"], l["height"]
    if len(d) < W * H:
        continue
    for y in range(H):
        for x in range(W):
            if d[y * W + x] & 0x3FF in FAMILY:
                learn[keyof(l, d, W, H, x, y)][d[y * W + x] & 0x3FF] += 1
_ga = (ROOT / "game/data/tilesets/primary/general/metatile_attributes.bin").read_bytes()
def beh(t):
    return struct.unpack_from("<H", _ga, t * 2)[0] & 0xFF
def native(k, cur):
    """Most common native piece for this neighbourhood with the same behaviour as the cell now."""
    c = learn.get(k)
    if c:
        LAND = {0x00, 0x21}  # MB_NORMAL and MB_SAND: both plain walkable ground, only footprints differ
        ok = lambda t: beh(t) == beh(cur) or (beh(t) in LAND and beh(cur) in LAND and '--land' in sys.argv)
        same = [(n, t) for t, n in c.items() if ok(t)]
        if same and sum(n for n, _ in same) >= 2:
            return max(same)[1]
    if len(k) == 8:  # unseen diagonal mix: keep a plain centre of the same behaviour
        for t in (0x121, 0x124):
            if beh(t) == beh(cur):
                return t
    return None

if __name__ == "__main__":
    APPLY = "--apply" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    maps = {}
    for f in (ROOT / "game/data/maps").glob("*/map.json"):
        j = json.load(open(f)); maps[j["layout"]] = j
    total = Counter(); allflags = {}
    for l in layouts:
        if not l["name"].startswith("Meridian") or l["primary_tileset"] != "gTileset_General":
            continue
        j = maps.get(l["id"])
        if not j or (only and j["name"] not in only):
            continue
        src = ROOT / "game/data/layouts" / l["name"].removesuffix("_Layout") / "map.bin"
        if not src.exists():
            continue
        d = words(src); W, H = l["width"], l["height"]
        T = lambda x, y: d[y * W + x] & 0x3FF
        def put(x, y, t, why):
            if T(x, y) != t:
                d[y * W + x] = (d[y * W + x] & ~0x3FF) | t; total[why] += 1; return True
            return False
        for y in range(1, H):
            for x in range(W):
                if False and T(x, y) in (0x1D4, 0x1D5) and T(x, y - 1) in GRASS_SAND:
                    put(x, y - 1, 0x1CE if T(x, y) == 0x1D4 else 0x1CF, "tip")
        flags = {}
        for _ in range(10):
            moved = False; thin = []; flags = {}
            for y in range(H):
                for x in range(W):
                    if T(x, y) not in FAMILY:
                        continue
                    k = keyof(l, d, W, H, x, y)
                    t = native(k, T(x, y))
                    if t is None:
                        n = dict(zip("NSWE", k[:4]))
                        if (n["N"] in "GW" and n["S"] in "GW") or (n["W"] in "GW" and n["E"] in "GW"):
                            thin.append((x, y, n))
                        flags[(x, y)] = "".join(k)
                        continue
                    moved |= put(x, y, t, "piece")
            # widen one-tile strips along their whole run, into plain grass only
            for x, y, n in ([] if '--widen' not in sys.argv else thin):
                if n["N"] in "GW" and n["S"] in "GW":
                    for dy in (1, -1):
                        if 0 <= y + dy < H and T(x, y + dy) == 0x001:
                            moved |= put(x, y + dy, 0x121, "widen"); break
                elif n["W"] in "GW" and n["E"] in "GW":
                    for dx in (1, -1):
                        if 0 <= x + dx < W and T(x + dx, y) == 0x001:
                            moved |= put(x + dx, y, 0x121, "widen"); break
            if not moved:
                break
        allflags[j["name"]] = flags
        if APPLY:
            src.write_bytes(struct.pack("<%dH" % len(d), *d))
    json.dump({n: [[x, y, k] for (x, y), k in sorted(f.items())] for n, f in allflags.items() if f}, open((ROOT / '.local/qa/tiles' / 'a2-flags.json'), 'w'))
    for n, f in sorted(allflags.items(), key=lambda kv: -len(kv[1])):
        if f:
            print(f"## {n}: {len(f)} flags")
            for (x, y), k in sorted(f.items())[:10]:
                print(f"   ({x},{y}) {k}")
    print(dict(total), "flags", sum(len(f) for f in allflags.values()), file=sys.stderr)

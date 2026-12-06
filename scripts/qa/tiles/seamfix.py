"""Fix sand/water seams: for each cell on a bad seam, try every water-sand piece with the same
behaviour and keep the one with the fewest sand-against-water border pixels to its four neighbours.
Collision, elevation and behaviour never change. Usage: seamfix.py [--apply] [MAP ...]
"""
import importlib.util, json, struct, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; E = ROOT / ".local/engine"
spec = importlib.util.spec_from_file_location("seam_rm", ROOT / "scripts/qa/render-maps.py")
rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
APPLY = "--apply" in sys.argv
only = [a for a in sys.argv[1:] if not a.startswith("--")]
CAND = [0x11B, 0x11C, 0x11D, 0x123, 0x124, 0x125, 0x12B, 0x12C, 0x12D, 0x13D, 0x13E, 0x145, 0x146, 0x170]
ga = (ROOT / "game/data/tilesets/primary/general/metatile_attributes.bin").read_bytes()
beh = lambda t: struct.unpack_from("<H", ga, t * 2)[0] & 0xFF if t < 0x200 else None
_e = {}; SAND = WATER = None
def edges(l, t):
    key = (l["secondary_tileset"], t)
    if key not in _e:
        px = rm.metatile(E, l["primary_tileset"], key[0], t).convert("RGB").load()
        cl = lambda p: "S" if p in SAND else "W" if p in WATER else "O"
        _e[key] = {"N": [cl(px[i, 0]) for i in range(16)], "S": [cl(px[i, 15]) for i in range(16)],
                   "W": [cl(px[0, i]) for i in range(16)], "E": [cl(px[15, i]) for i in range(16)]}
    return _e[key]
OPP = {"N": "S", "S": "N", "W": "E", "E": "W"}; DIRS = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
def bad(l, d, W, H, x, y, t):
    c = 0
    for s, (dx, dy) in DIRS.items():
        X, Y = x + dx, y + dy
        if 0 <= X < W and 0 <= Y < H:
            c += sum(1 for u, v in zip(edges(l, t)[s], edges(l, d[Y * W + X] & 0x3FF)[OPP[s]]) if {u, v} == {"S", "W"})
    return c
report = {}
for l in json.load(open(E / "data/layouts/layouts.json"))["layouts"]:
    if "name" not in l or not l["name"].startswith("Meridian") or l["primary_tileset"] != "gTileset_General":
        continue
    name = l["name"].removesuffix("_Layout")
    p = ROOT / "game/data/layouts" / name / "map.bin"
    if (only and name not in only) or not p.exists():
        continue
    if SAND is None:
        SAND = set(rm.metatile(E, "gTileset_General", l["secondary_tileset"], 0x124).convert("RGB").get_flattened_data())
        WATER = set(rm.metatile(E, "gTileset_General", l["secondary_tileset"], 0x170).convert("RGB").get_flattened_data())
    b = p.read_bytes(); W, H = l["width"], l["height"]; d = list(struct.unpack("<%dH" % (len(b) // 2), b))
    changes = []
    for _ in range(6):
        moved = False
        for y in range(H):
            for x in range(W):
                t = d[y * W + x] & 0x3FF
                if t not in CAND:
                    continue
                now = bad(l, d, W, H, x, y, t)
                if not now:
                    continue
                best = min((bad(l, d, W, H, x, y, c), c != t, c) for c in CAND if beh(c) == beh(t))
                if best[0] < now:
                    d[y * W + x] = (d[y * W + x] & ~0x3FF) | best[2]; moved = True
                    changes.append((x, y, t, best[2], now, best[0]))
        if not moved:
            break
    if changes:
        report[name] = changes
        print(name, len(changes), " ".join(f"({x},{y}){a:03X}>{c:03X}:{n}>{m}" for x, y, a, c, n, m in changes[:10]))
    if APPLY and changes:
        p.write_bytes(struct.pack("<%dH" % len(d), *d))

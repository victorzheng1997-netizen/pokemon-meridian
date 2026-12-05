"""Find invisible walls: cells marked solid whose metatile the vanilla maps treat as walkable.

Builds per-tileset statistics of how often each metatile appears with the
collision bit in vanilla layouts, then flags Meridian cells that disagree.
"""
import json, struct, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
(ROOT / ".local/qa/maptools").mkdir(parents=True, exist_ok=True)
ENG = ROOT / ".local/engine"
layouts = [l for l in json.load(open(ENG / "data/layouts/layouts.json"))["layouts"] if "name" in l]

def words(path):
    b = Path(path).read_bytes()
    return struct.unpack("<%dH" % (len(b) // 2), b)

def key(l, mid):
    return (l["primary_tileset"], mid) if mid < 0x200 else (l["secondary_tileset"], mid)

stats = defaultdict(lambda: [0, 0])  # key -> [walkable, solid]
for l in layouts:
    if l["name"].startswith("Meridian"):
        continue
    p = ENG / l["blockdata_filepath"]
    if not p.exists():
        continue
    for w in words(p):
        s = stats[key(l, w & 0x3FF)]
        s[1 if w & 0xC00 else 0] += 1

MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 8
RATIO = 0.97
out = []
for l in layouts:
    if not l["name"].startswith("Meridian"):
        continue
    name = l["name"].removesuffix("_Layout")
    p = ROOT / "game/data/layouts" / name / "map.bin"
    if not p.exists():
        continue
    W = l["width"]
    for i, w in enumerate(words(p)):
        mid = w & 0x3FF
        walk, solid = stats.get(key(l, mid), (0, 0))
        n = walk + solid
        if n < MIN:
            continue
        if w & 0xC00 and walk / n >= RATIO:
            out.append(dict(map=name, x=i % W, y=i // W, word=hex(w), mid=hex(mid), kind="invisible-wall", vanilla=f"{walk}w/{solid}s"))
        elif not (w & 0xC00) and solid / n >= RATIO:
            out.append(dict(map=name, x=i % W, y=i // W, word=hex(w), mid=hex(mid), kind="walk-through", vanilla=f"{walk}w/{solid}s"))
json.dump(out, open(Path(".local/qa/maptools/wallscan-findings.json"), "w"), indent=1)
from collections import Counter
print(len(out), Counter(o["kind"] for o in out))
for (m, k), c in sorted(Counter((o["map"], o["kind"]) for o in out).items()):
    print(f"{c:4} {k:15} {m}")

# --- reachability filter: keep only cells next to ground the player can reach
reach_out = []
for l in layouts:
    if not l["name"].startswith("Meridian"):
        continue
    name = l["name"].removesuffix("_Layout")
    p = ROOT / "game/data/layouts" / name / "map.bin"
    mj = None
    for d in (ROOT / "game/data/maps").iterdir():
        j = d / "map.json"
        if j.exists():
            m = json.load(open(j))
            if m.get("layout") == l["id"]:
                mj = m; break
    if mj is None or not p.exists():
        continue
    W = l["width"]; v = words(p); H = len(v) // W
    walk = lambda x, y: 0 <= x < W and 0 <= y < H and not (v[y * W + x] & 0xC00)
    seeds = [(e["x"], e["y"]) for e in mj.get("warp_events", [])]
    seeds += [(x, y) for x in range(W) for y in (0, H - 1)] + [(x, y) for y in range(H) for x in (0, W - 1)] if mj.get("connections") else []
    seen = set(); stack = [s for s in seeds if 0 <= s[0] < W and 0 <= s[1] < H]
    # warps sit on doors that may be solid; step off them
    while stack:
        x, y = stack.pop()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if walk(nx, ny) and (nx, ny) not in seen:
                stack.append((nx, ny))
    for o in out:
        if o["map"] == name and o["kind"] == "invisible-wall":
            if any((o["x"] + dx, o["y"] + dy) in seen and walk(o["x"] + dx, o["y"] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                reach_out.append(o)
json.dump(reach_out, open(Path(".local/qa/maptools/wallscan-reachable.json"), "w"), indent=1)
print("\nreachable invisible walls:", len(reach_out))
for (m, mid, va), c in sorted(Counter((o["map"], o["mid"], o["vanilla"]) for o in reach_out).items()):
    print(f"{c:4} {m:28} {mid:6} {va}")

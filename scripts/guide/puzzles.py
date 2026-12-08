"""Gym puzzle route pictures for the player's guide (Vic, 2026-12-07: "put pics in the guide for all puzzles").

Each route is found by a search over the real map data (layout collision, elevation, tile
behaviours, objects, warps), with the Gym's own mechanic added where it has one:
- Cinder Gym: holes and vents are warps between 1F and B1F.
- Reedbud Gym: Fortree one-way ledges.
- Wrackford Gym: hatch warps between the hull's rooms, then the arena.
- Copperhold Gym: floor switches swap the red and green beams (field_specials.c,
  MeridianCopperholdGymUpdateBeam): only the lower beam tiles of the lit colour block.
- Highmoor Gym: rotating gates, an exact port of rotating_gate.c (checked against Fortree in
  .local/qa/claude-highmoorgym), with the gate table from the engine.
- Coldrun Gym: cracked ice. Each field is solved exactly (every tile once, end under the stairs),
  with the landing juniors standing on their posts, then joined by floor walks.

If a search fails the build stops, so a Gym change that breaks a picture can't ship silently.
Pictures go to assets/puzzles/<Map>.png and are shown in the Gym's "Stuck?" task.
"""

from __future__ import annotations

from collections import deque
import importlib.util
import json
import math
from pathlib import Path
import re
import struct
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
CELL = 32  # drawn cell size (layouts render at 16 px, scaled 2x)
DIRS = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}


# ---------------------------------------------------------------- map data

class Area:
    def __init__(self, engine: Path, name: str, registry: dict, behaviors: dict, layout_id: str | None = None):
        self.name = name
        self.json = json.loads((ROOT / "game/data/maps" / name / "map.json").read_text())
        self.layout = registry[layout_id or self.json["layout"]]
        self.w, self.h = self.layout["width"], self.layout["height"]
        src = ROOT / "game" if (ROOT / "game" / self.layout["blockdata_filepath"]).exists() else engine
        raw = (src / self.layout["blockdata_filepath"]).read_bytes()
        self.words = list(struct.unpack(f"<{self.w * self.h}H", raw))
        self.attrs = _attributes(engine, self.layout["primary_tileset"]) + _attributes(engine, self.layout["secondary_tileset"])
        self.mb = behaviors
        self.objects = {(o["x"], o["y"]): o for o in self.json.get("object_events", []) if (o["x"], o["y"]) not in ((0, 0), (1, 0), (2, 0))}
        self.warps = {(w["x"], w["y"]): (w["dest_map"], w["dest_warp_id"]) for w in self.json.get("warp_events", [])}
        self.warp_list = [(w["x"], w["y"]) for w in self.json.get("warp_events", [])]
        self.coords = [(c["x"], c["y"]) for c in self.json.get("coord_events", [])]

    def apply(self, changes):
        """changes: {(x, y): ('id', metatile, impassable) or ('entry', word)} as the scripts write them."""
        for (x, y), ch in changes.items():
            i = y * self.w + x
            if ch[0] == "entry": self.words[i] = ch[1]
            else: self.words[i] = (self.words[i] & 0xF000) | ch[1] | (0x0C00 if ch[2] else 0)

    def tile(self, x, y): return self.words[y * self.w + x] & 0x3FF
    def collision(self, x, y): return (self.words[y * self.w + x] >> 10) & 3
    def elevation(self, x, y): return self.words[y * self.w + x] >> 12
    def behavior(self, x, y):
        t = self.tile(x, y)
        return self.attrs[t] & 0xFF if t < len(self.attrs) else 0
    def inside(self, x, y): return 0 <= x < self.w and 0 <= y < self.h


def _attributes(engine, symbol):
    text = (engine / "src/data/tilesets/metatiles.h").read_text()
    name = {"Building": "InsideBuilding"}.get(symbol.removeprefix("gTileset_"), symbol.removeprefix("gTileset_"))
    path = re.search(rf'gMetatileAttributes_{name}\[\] = INCBIN_U16\("([^"]+)"\)', text)[1]
    data = (engine / path).read_bytes()
    words = list(struct.unpack(f"<{len(data) // 2}H", data))
    return words + [0] * (512 - len(words))  # primary is padded to 512 so secondary indices line up


def _behaviors(engine):
    text = (engine / "include/constants/metatile_behaviors.h").read_text()
    body = text[text.index("enum {") + 6:text.index("};")]
    out, n = {}, 0
    for line in body.splitlines():
        m = re.match(r"\s*(MB_\w+)\s*(?:=\s*(\w+))?\s*,", line)
        if m:
            if m[2]: n = int(m[2], 0)
            out[m[1]] = n; n += 1
    return out


def _map_const(name):
    return "MAP_" + re.sub(r"(?<=[a-z])(?=[A-Z0-9])", "_", name).upper()


def _metatile_label(engine, name):
    text = (engine / "include/constants/metatile_labels.h").read_text()
    return int(re.search(rf"#define {name}\s+(0x[0-9A-Fa-f]+)", text)[1], 16)


# ---------------------------------------------------------------- generic search

WATER = ("MB_POND_WATER", "MB_INTERIOR_DEEP_WATER", "MB_DEEP_WATER", "MB_SEMI_DEEP_WATER", "MB_OCEAN_WATER",
         "MB_NO_SURFACING", "MB_SOOTOPOLIS_DEEP_WATER", "MB_EASTWARD_CURRENT", "MB_WESTWARD_CURRENT",
         "MB_NORTHWARD_CURRENT", "MB_SOUTHWARD_CURRENT")


def search(areas, start, goal, mech=None, ext0=(), forbid=lambda a, x, y: False, surf=False):
    """Shortest route over (map, x, y, elevation, ext). Returns a list of steps
    (map, x, y, kind) with kind in walk/jump/warp/start."""
    a0, x0, y0 = start
    s0 = (a0, x0, y0, areas[a0].elevation(x0, y0), ext0)
    prev = {s0: None}; q = deque([s0])
    while q:
        s = q.popleft()
        m, x, y, z, ext = s
        if (m, x, y) == goal:
            path = []
            while s:
                path.append((s[0], s[1], s[2], prev[s][1] if prev[s] else "start"))
                s = prev[s][0] if prev[s] else None
            return path[::-1]
        a = areas[m]
        for d, (dx, dy) in DIRS.items():
            nx, ny = x + dx, y + dy
            if not a.inside(nx, ny) or forbid(a, nx, ny): continue
            kind = "walk"
            b = a.behavior(nx, ny)
            jump = {"N": "MB_JUMP_NORTH", "S": "MB_JUMP_SOUTH", "E": "MB_JUMP_EAST", "W": "MB_JUMP_WEST"}[d]
            if b in [a.mb[k] for k in ("MB_JUMP_NORTH", "MB_JUMP_SOUTH", "MB_JUMP_EAST", "MB_JUMP_WEST")]:
                if b != a.mb[jump]: continue
                nx, ny, kind = nx + dx, ny + dy, "jump"
                if not a.inside(nx, ny) or (nx, ny) in a.objects or a.collision(nx, ny): continue
            warp = a.warps.get((nx, ny))
            if kind == "walk":
                if (nx, ny) in a.objects: continue
                if a.collision(nx, ny) and not warp: continue
                wet = {a.mb[k] for k in WATER if k in a.mb}
                if a.behavior(nx, ny) in wet and not surf: continue
                te = a.elevation(nx, ny)
                into, outof = a.behavior(nx, ny) in wet, a.behavior(x, y) in wet
                # Emerald: Surf starts only from height 3 ground and ends only onto height 3 ground.
                if into and not outof and z != 3: continue
                if outof and not into and te != 3: continue
                if not (into != outof) and te not in (0, 15) and z not in (0, 15) and te != z: continue
            nz = a.elevation(nx, ny) if a.elevation(nx, ny) != 15 else z
            next_ext = ext
            if mech:
                r = mech(a, x, y, nx, ny, d, ext)
                if r is None: continue
                next_ext = r
            if warp and kind == "walk":
                dest = next((n for n in areas if _map_const(n) == warp[0]), None)
                if dest is None: continue
                da = areas[dest]; wx, wy = da.warp_list[int(warp[1])]
                t = (dest, wx, wy, da.elevation(wx, wy), next_ext)
                if t not in prev: prev[t] = (s, "warp"); q.append(t)
                continue
            t = (m, nx, ny, nz, next_ext)
            if t not in prev: prev[t] = (s, kind); q.append(t)
    raise RuntimeError(f"puzzles.py: no route from {start} to {goal}")


# ---------------------------------------------------------------- mechanics

def copperhold_mech(engine):
    beams = {}
    for i, colour in enumerate(("Red", "Red", "Red", "Red", "Green", "Green", "Green", "Green")):
        h = i % 4 + 1
        for state in ("On", "Off"):
            beams[_metatile_label(engine, f"METATILE_MauvilleGym_{colour}BeamH{h}_{state}")] = (colour == "Green", h >= 3)
    def mech(a, x, y, nx, ny, d, ext):
        green, last = ext
        t = a.tile(nx, ny)
        if t in beams:
            is_green, lower = beams[t]
            if lower and is_green == green: return None
        elif a.collision(nx, ny):
            return None
        if (nx, ny) in a.coords:
            sid = a.coords.index((nx, ny)) + 1
            if sid != last: return (not green, sid)
        return ext
    return mech


def beam_collision_free(engine, area):
    """Beam cells carry collision in map.bin for one state; the mech decides them instead."""
    ids = {_metatile_label(engine, f"METATILE_MauvilleGym_{c}BeamH{h}_{s}") for c in ("Red", "Green") for h in (1, 2, 3, 4) for s in ("On", "Off")}
    area.words = [w & ~0x0C00 if (w & 0x3FF) in ids else w for w in area.words]


# Exact port of rotating_gate.c (see .local/qa/claude-highmoorgym/gates.py, checked against Fortree).
_X = 255
def _rot(d, arm, long_): return (d << 4) | (arm << 1) | long_
_N, _E, _S, _W = 0, 1, 2, 3
_ACW, _CW = 1, 2
_TABLE = {
    "N": [_X] * 4 + [_rot(_CW, _W, 1), _rot(_CW, _W, 0), _rot(_ACW, _E, 0), _rot(_ACW, _E, 1)] + [_X] * 8,
    "S": [_X] * 8 + [_rot(_ACW, _W, 1), _rot(_ACW, _W, 0), _rot(_CW, _E, 0), _rot(_CW, _E, 1)] + [_X] * 4,
    "W": [_X, _rot(_ACW, _N, 1), _X, _X, _X, _rot(_ACW, _N, 0), _X, _X, _X, _rot(_CW, _S, 0), _X, _X, _X, _rot(_CW, _S, 1), _X, _X],
    "E": [_X, _X, _rot(_CW, _N, 1), _X, _X, _X, _rot(_CW, _N, 0), _X, _X, _X, _rot(_ACW, _S, 0), _X, _X, _X, _rot(_ACW, _S, 1), _X],
}
_ARM_CW = [(0, -1), (1, -2), (0, 0), (1, 0), (-1, 0), (-1, 1), (-1, -1), (-2, -1)]
_ARM_ACW = [(-1, -1), (-1, -2), (0, -1), (1, -1), (0, 0), (0, 1), (-1, 0), (-2, 0)]
_SHAPES = {
    "L1": [1, 0, 1, 0, 0, 0, 0, 0], "L2": [1, 1, 1, 0, 0, 0, 0, 0],
    "L3": [1, 0, 1, 1, 0, 0, 0, 0], "L4": [1, 1, 1, 1, 0, 0, 0, 0],
    "T1": [1, 0, 1, 0, 1, 0, 0, 0], "T2": [1, 1, 1, 0, 1, 0, 0, 0],
    "T3": [1, 0, 1, 1, 1, 0, 0, 0], "T4": [1, 0, 1, 0, 1, 1, 0, 0],
}


def highmoor_gates(engine):
    text = (engine / "src/rotating_gate.c").read_text()
    body = text[text.index("sRotatingGate_HighmoorPuzzleConfig[] ="):]
    body = body[:body.index("};")]
    return [(int(x), int(y), s, int(o) // 90) for x, y, s, o in
            re.findall(r"\{\s*(\d+),\s*(\d+),\s*GATE_SHAPE_(\w+),\s*GATE_ORIENTATION_(\d+)\s*\}", body)]


def highmoor_mech(gates):
    def blocked_cell(a, x, y): return not a.inside(x, y) or a.collision(x, y) != 0
    def can_rotate(a, i, orient, rot):
        x, y, shape, _ = gates[i]
        pos = _ARM_ACW if rot == _ACW else _ARM_CW
        lay = _SHAPES[shape]
        for arm in range(4):
            for j in range(2):
                if lay[2 * arm + j]:
                    dx, dy = pos[2 * ((orient + arm) % 4) + j]
                    if blocked_cell(a, x + dx, y + dy): return False
        return True
    def mech(a, x, y, nx, ny, d, orients):
        for i, (gx, gy, shape, _) in enumerate(gates):
            if gx - 2 <= nx <= gx + 1 and gy - 2 <= ny <= gy + 1:
                info = _TABLE[d][(ny - gy + 2) * 4 + (nx - gx + 2)]
                if info == _X: continue
                rot, ai = info >> 4, info & 0xF
                arm, long_ = ai // 2, ai % 2
                if _SHAPES[shape][((arm - orients[i] + 4) % 4) * 2 + long_]:
                    if not can_rotate(a, i, orients[i], rot): return None
                    o = list(orients); o[i] = (o[i] - 1) % 4 if rot == _ACW else (o[i] + 1) % 4
                    return tuple(o)
        return orients
    return mech


def gate_segments(gates, orients):
    vec = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    segs = []
    for (x, y, shape, _), o in zip(gates, orients):
        lay = _SHAPES[shape]
        for arm in range(4):
            length = lay[2 * arm] + lay[2 * arm + 1]
            if length:
                dx, dy = vec[(arm + o) % 4]
                segs.append(((x, y), (x + dx * length, y + dy * length)))
    return segs


# ---------------------------------------------------------------- cracked ice (Coldrun)

def ice_solve(ice, end, entry):
    """First solution (sorted) that steps on every ice cell once and ends on `end`. Between ice
    steps the player may step down from an entry cell, walk the landing, and step up onto another
    entry cell ('F' hops). Same rules as .local/qa/claude-coldrungym/icesolve.py."""
    nb = {c: [m for m in ((c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)) if m in ice] for c in ice}
    def ok(cur, vis):
        un = ice - vis
        for c in un:
            deg = sum(1 for m in nb[c] if m not in vis or m == cur) + (2 if c in entry else 0)
            if deg < (1 if c == end else 2): return False
        seen = set(); comps = []
        for c in un:
            if c in seen: continue
            comp = {c}; q = deque([c])
            while q:
                p = q.popleft()
                for m in nb[p]:
                    if m not in vis and m not in comp: comp.add(m); q.append(m)
            seen |= comp
            comps.append((any(cur in nb[p] for p in comp), bool(comp & entry)))
        floor = cur in entry or any(adj and ent for adj, ent in comps)
        return not any(not adj and not (ent and floor) for adj, ent in comps)
    def dfs(cur, vis, path):
        if len(vis) == len(ice): return list(path) if cur == end else None
        if cur == end or not ok(cur, vis): return None
        for m in sorted(nb[cur]):
            if m not in vis:
                vis.add(m); path.append(m); r = dfs(m, vis, path); path.pop(); vis.discard(m)
                if r: return r
        if cur in entry:
            for m in sorted(entry - vis):
                vis.add(m); path.append(("F", m)); r = dfs(m, vis, path); path.pop(); vis.discard(m)
                if r: return r
        return None
    for s in sorted(entry):
        r = dfs(s, {s}, [s])
        if r: return r
    raise RuntimeError("puzzles.py: an ice field has no solution")


def coldrun_route(areas):
    a = areas["MeridianColdrunGym"]
    thin = a.mb["MB_THIN_ICE"]
    ice_all = {(x, y) for y in range(a.h) for x in range(a.w) if a.behavior(x, y) == thin}
    juniors = set(a.objects)
    stairs_col = 8
    route = []  # (x, y, kind) kind: floor / ice / stairs
    def go(cells, kind):
        for c in cells: route.append((c[0], c[1], kind))
    def floor_walk(src, dst):
        # BFS on walkable floor (no ice, no objects); stairs cells allowed.
        q = deque([src]); prev = {src: None}
        while q:
            c = q.popleft()
            if c == dst: break
            for dx, dy in DIRS.values():
                n = (c[0] + dx, c[1] + dy)
                if not a.inside(*n) or n in prev or n in juniors or n in ice_all: continue
                if a.collision(*n) and n[0] != stairs_col: continue
                prev[n] = c; q.append(n)
        if dst not in prev: raise RuntimeError(f"puzzles.py: Coldrun floor walk {src}->{dst}")
        out = []; c = dst
        while c != src: out.append(c); c = prev[c]
        return out[::-1]
    # Fields, bottom to top: rows of ice grouped by gaps.
    rows = sorted({y for _, y in ice_all}, reverse=True)
    fields = []
    for y in rows:
        if fields and fields[-1][-1] == y + 1: fields[-1].append(y)
        else: fields.append([y])
    door = a.warp_list[0]
    cur = door; route.append((door[0], door[1], "start"))
    for rows_ in fields:
        top, bottom = min(rows_), max(rows_)
        ice = {c for c in ice_all if c[1] in rows_}
        end = (stairs_col, top)
        entry = set()
        for (x, y) in ice:
            if y == bottom and (x, y + 1) not in juniors and not a.collision(x, y + 1) and (x, y + 1) not in ice_all:
                entry.add((x, y))
        sol = ice_solve(ice, end, entry)
        first = sol[0]
        go(floor_walk(cur, (first[0], first[1] + 1)), "floor")
        go([first], "ice")
        last = first
        for step in sol[1:]:
            if isinstance(step, tuple) and step[0] == "F":
                tgt = step[1]
                hop = [(last[0], last[1] + 1)]
                xs = range(last[0], tgt[0], 1 if tgt[0] > last[0] else -1)
                hop += [(x + (1 if tgt[0] > last[0] else -1), last[1] + 1) for x in xs]
                go(hop, "floor"); go([tgt], "ice"); last = tgt
            else:
                go([step], "ice"); last = step
        go([(stairs_col, top - 1), (stairs_col, top - 2)], "stairs")
        cur = (stairs_col, top - 2)
    petra = next(c for c, o in a.objects.items() if "PETRA" in o.get("local_id", ""))
    go(floor_walk(cur, (petra[0], petra[1] + 1)), "floor")
    for (x0, y0, _), (x1, y1, _) in zip(route, route[1:]):
        if abs(x0 - x1) + abs(y0 - y1) != 1: raise RuntimeError(f"puzzles.py: Coldrun route jump {(x0, y0)}->{(x1, y1)}")
    return route, fields


# ---------------------------------------------------------------- drawing

def _font(size):
    for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if Path(f).exists(): return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def _base(renderer, engine, area):
    src = ROOT / "game" if (ROOT / "game" / area.layout["blockdata_filepath"]).exists() else engine
    im = renderer.render(engine, src, area.layout).convert("RGBA")
    return im.resize((im.width * CELL // 16, im.height * CELL // 16), Image.NEAREST)


def _c(x, y): return (x * CELL + CELL // 2, y * CELL + CELL // 2)


def _arrow(d, p0, p1, col, size=13):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    tip = (mx + size * 0.6 * math.cos(a), my + size * 0.6 * math.sin(a))
    d.polygon([tip, (tip[0] - size * math.cos(a - 0.55), tip[1] - size * math.sin(a - 0.55)),
               (tip[0] - size * math.cos(a + 0.55), tip[1] - size * math.sin(a + 0.55))], fill=col)


def _badge(d, xy, text, fill, ring=(255, 255, 255, 255), r=13, size=15):
    x, y = xy
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill, outline=ring, width=3)
    f = _font(size); w = d.textlength(text, font=f)
    d.text((x - w / 2, y - size * 0.6), text, font=f, fill="white")


def _star(d, xy, r=17):
    x, y = xy
    pts = [(x + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=(255, 214, 0, 255), outline=(60, 40, 0, 255), width=3)


ROUTE = (230, 30, 60, 235)
FLOOR = (255, 200, 0, 235)
HOP = (40, 150, 255, 240)


def draw_maps(renderer, engine, areas, steps, title, notes, extra=None, marks=()):
    """steps: list of (map, x, y, kind). One panel per map, in order of first visit."""
    order = []
    for m, *_ in steps:
        if m not in order: order.append(m)
    panels = {m: _base(renderer, engine, areas[m]) for m in order}
    overlays = {m: Image.new("RGBA", panels[m].size, (0, 0, 0, 0)) for m in order}
    draws = {m: ImageDraw.Draw(overlays[m]) for m in order}
    letter = iter("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    run, badges = [], []
    def flush():
        if len(run) > 1:
            m = run[0][0]; pts = [_c(x, y) for _, x, y in run]
            draws[m].line(pts, fill=ROUTE, width=7, joint="curve")
            for i in range(0, len(pts) - 1, 3): _arrow(draws[m], pts[i], pts[i + 1], (255, 255, 255, 255))
        run.clear()
    for i, (m, x, y, kind) in enumerate(steps):
        if kind == "warp":
            flush()
            pm, px, py, _ = steps[i - 1]
            L = next(letter)
            badges.append((pm, _c(px, py), L)); badges.append((m, _c(x, y), L))
        elif kind == "jump":
            pm, px, py, _ = steps[i - 1]
            run.append((m, x, y))
            continue
        run.append((m, x, y))
    flush()
    if extra: extra(draws, panels)
    for m, xy, L in badges: _badge(draws[m], xy, L, (240, 140, 0, 255), r=15, size=17)
    m0, x0, y0, _ = steps[0]; _badge(draws[m0], _c(x0, y0), "GO", (30, 150, 60, 255), r=17, size=13)
    for m, (x, y), n in marks:
        if (m, x, y) != steps[-1][:3]: _badge(draws[m], _c(x, y), str(n), (130, 70, 200, 255), r=15, size=17)
    mz, xz, yz, _ = steps[-1]; _star(draws[mz], _c(xz, yz))
    return _compose([(areas[m], Image.alpha_composite(panels[m], overlays[m])) for m in order], title, notes)


def _compose(panels, title, notes):
    pad, head = 16, 56
    f, fs = _font(26), _font(19)
    names = {"B1F": "Basement", "Arena": "Leader's platform"}
    labels = []
    for area, _ in panels:
        n = area.name
        labels.append(getattr(area, "label", None) or next((v for k, v in names.items() if n.endswith(k)), "Gym floor"))
    width = sum(im.width for _, im in panels) + pad * (len(panels) + 1)
    lines = []
    for n in notes:
        words, line = n.split(), ""
        for w in words:
            if _font(19).getlength(line + " " + w) > width - 2 * pad and line: lines.append(line); line = w
            else: line = (line + " " + w).strip()
        lines.append(line)
    height = head + max(im.height for _, im in panels) + 30 + pad + 26 * len(lines) + pad
    out = Image.new("RGB", (width, height), (25, 28, 45))
    d = ImageDraw.Draw(out)
    d.text((pad, 14), title, font=f, fill="white")
    x = pad
    for (area, im), lab in zip(panels, labels):
        if len(panels) > 1: d.text((x, head - 4), lab, font=fs, fill=(200, 210, 230))
        out.paste(im, (x, head + 22 if len(panels) > 1 else head))
        x += im.width + pad
    y = head + max(im.height for _, im in panels) + 30 + pad
    for line in lines:
        d.text((pad, y), line, font=fs, fill=(235, 235, 245)); y += 26
    return out


# ---------------------------------------------------------------- the eight Gyms

GYMS = [
    # (key, maps, start map, leader local_id substring, title, notes)
    ("MeridianSaltwickGym", ["MeridianSaltwickGym"], "MICA", "Saltbloom Gym: the salt cuts",
     ["Follow the red line from GO to the star in front of Gemma. Either cut works; this is the shortest."]),
    ("MeridianReedbudGym", ["MeridianReedbudGym"], "ISLA", "Reedbud Gym: the terraced marsh",
     ["Follow the red line from GO to the star in front of Isla.",
      "Ledges only let you hop down, so climb by the ramps. The side ramps lead to item pockets with no way up."]),
    ("MeridianCinderGym", ["MeridianCinderGym", "MeridianCinderGymB1F"], "TILDA", "Cinder Gym: the sand pits",
     ["Follow the red line from GO. Orange letters are holes and vents: step on A on one floor and you come out at A on the other, and so on.",
      "The star is the spot in front of Tilda."]),
    ("MeridianBellmouthGym", ["MeridianBellmouthGym"], "ORRIN", "Bellmouth Gym: the fog wharf",
     ["Follow the red line from GO to the star in front of Orrin. Each trainer you beat makes the fog lift a little."]),
    ("MeridianWrackfordGym", ["MeridianWrackfordGym", "MeridianWrackfordGymArena"], "RENN", "Wrackford Gym: Renn's ship",
     ["Follow the red line from GO. Orange letters are hatches: go through A and you come out at A, and so on.",
      "Any hatch on each deck leads down, so other routes work too. This is the shortest."]),
    ("MeridianCopperholdGym", ["MeridianCopperholdGym"], "HALDA", "Copperhold Gym: the relay hall",
     ["Follow the red line from GO to the star in front of Halda.",
      "The numbered squares are the floor switches, in the order you step on them. Each one swaps which beams are on, so the line crosses beams that are off by the time you get there. The picture shows the beams as the Gym starts."]),
    ("MeridianHighmoorGym", ["MeridianHighmoorGym"], "CORWIN", "Highmoor Gym: the weather vanes",
     ["Follow the red line from GO to the star in front of Corwin. Walking into a vane's arm turns it.",
      "The blue bars show the vanes as they start. If you've already turned some, leave the Gym and come back to reset them."]),
    ("MeridianColdrunGym", ["MeridianColdrunGym"], "PETRA", "Coldrun Gym: the frozen intake",
     []),
]


# ---------------------------------------------------------------- puzzles outside the Gyms (Vic, 2026-12-07)

def script_changes(map_name, script, branch=None):
    """Metatile changes a script makes, read from its scripts.pory: setmetatile(x, y, TILE, TRUE/FALSE)
    and setmetatileinrange(x0, y0, x1, y1, WORD). branch 'if' or 'else' picks one side of the script's
    first if/else."""
    text = (ROOT / "game/data/maps" / map_name / "scripts.pory").read_text()
    m = re.search(rf"script(?:\(local\))?\s+{script}\s*\{{", text)
    if not m: raise RuntimeError(f"puzzles.py: no script {script} in {map_name}")
    i, depth = m.end(), 1
    while depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0); i += 1
    body = text[m.end():i - 1]
    if branch:
        k = body.index("} else {")
        body = body[:k] if branch == "if" else body[k:]
    labels = (ROOT / ".local/engine/include/constants/metatile_labels.h")
    def val(tok):
        tok = tok.strip()
        if tok.startswith("0x"): return int(tok, 16)
        return int(re.search(rf"#define {tok}\s+(0x[0-9A-Fa-f]+)", labels.read_text())[1], 16)
    out = {}
    for x, y, t, imp in re.findall(r"setmetatile\(\s*(\d+),\s*(\d+),\s*(\w+),\s*(TRUE|FALSE)\s*\)", body):
        out[(int(x), int(y))] = ("id", val(t), imp == "TRUE")
    for x0, y0, x1, y1, w in re.findall(r"setmetatileinrange\(\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\w+)\s*\)", body):
        for yy in range(int(y0), int(y1) + 1):
            for xx in range(int(x0), int(x1) + 1):
                out[(xx, yy)] = ("entry", val(w))
    if not out: raise RuntimeError(f"puzzles.py: {script} changes no metatiles")
    return out


EXTRA = [
    # key (picture name), maps, layouts override, start warp map, cell size, surf, title, notes,
    # initial script changes, avoid cells {map: cells}, legs [(map, goal, label, changes after)]
    dict(key="MeridianWindbreakMastGallery", maps=["MeridianWindbreakMastGallery"], cell=32, surf=False,
         title="Windbreak Mast: the cable gallery",
         init=[("MeridianWindbreakMastGallery", "MeridianWindbreakMastGallery_DrawCircuits", "else")],
         avoid={"MeridianWindbreakMastGallery": [(6, 15), (14, 13), (15, 9), (24, 9), (24, 2)]},
         legs=[("MeridianWindbreakMastGallery", (6, 15), "Step on the green button. The green bar opens and a blue bar closes.",
                [("MeridianWindbreakMastGallery", "MeridianWindbreakMastGallery_DrawCircuits", "if")]),
               ("MeridianWindbreakMastGallery", (15, 9), "Step on the blue button. The blue bar opens again.",
                [("MeridianWindbreakMastGallery", "MeridianWindbreakMastGallery_DrawCircuits", "else")]),
               ("MeridianWindbreakMastGallery", (27, 6), "Face up and press A on the generator.", []),
               ("MeridianWindbreakMastGallery", (24, 2), "Step onto the lift.", [])]),
    dict(key="MeridianCopperholdRelayHq1F", maps=["MeridianCopperholdRelayHq1F", "MeridianCopperholdRelayHqB1F"], cell=32, surf=False,
         title="Copperhold Relay HQ: the power",
         labels={"MeridianCopperholdRelayHq1F": "1F", "MeridianCopperholdRelayHqB1F": "B1F"},
         init=[], avoid={"MeridianCopperholdRelayHqB1F": [(17, 12)]},
         legs=[
               ("MeridianCopperholdRelayHqB1F", (17, 12), "Step on the green button. The green barriers drop.",
                [("MeridianCopperholdRelayHqB1F", "MeridianCopperholdRelayHqB1F_GreenDown", None)]),
               ("MeridianCopperholdRelayHqB1F", (24, 3), "Beat Vern and Rusk, then face up and use the console by the generator. (The LOBBY SHORTCUT switch on 1F only opens a shortcut. You don't need it.)", [])]),
    dict(key="MeridianDrownedGauge1F", maps=["MeridianDrownedGauge1F", "MeridianDrownedGaugeB1F", "MeridianDrownedGaugeB2F"],
         labels={"MeridianDrownedGauge1F": "1F", "MeridianDrownedGaugeB1F": "B1F, flooded", "MeridianDrownedGaugeB2F": "B2F"},
         cell=24, surf=True, title="Drowned Gauge Station: down to the transmitter",
         init=[], avoid={},
         legs=[("MeridianDrownedGauge1F", (23, 2), "Go down the left stairs, Surf across the flooded well to the far stairs and come back up. Face up, press A on a pump switch and drain the wells.",
                [("layout", "MeridianDrownedGaugeB1F", "LAYOUT_MERIDIAN_DROWNED_GAUGE_B1F_DRAINED", "B1F, drained")]),
               ("MeridianDrownedGaugeB2F", (14, 4), "Walk the drained floor to the stairs down. Battle Vane, then face up and press A on the switch to cut the power.", [])]),
    dict(key="MeridianVictoryRoad1F", maps=["MeridianVictoryRoad1F", "MeridianVictoryRoadDepths", "MeridianHeadlandLedge", "MeridianVictoryRoadUpper"],
         labels={"MeridianVictoryRoad1F": "1F", "MeridianVictoryRoadDepths": "Depths", "MeridianHeadlandLedge": "Headland Ledge", "MeridianVictoryRoadUpper": "Upper"},
         cell=16, surf=False, title="Victory Road: the way through",
         init=[], avoid={},
         legs=[("MeridianVictoryRoadUpper", (31, 2), "The exit to the League Gate.", [])]),
]


def _render_extra(renderer, engine, registry, mb, cfg):
    global CELL
    CELL = cfg["cell"]
    lay, labels = cfg.get("layouts", {}), cfg.get("labels", {})
    areas = {m: Area(engine, m, registry, mb, lay.get(m)) for m in cfg["maps"]}
    for m, a in areas.items(): a.label = labels.get(m)
    for m, scr, br in cfg["init"]: areas[m].apply(script_changes(m, scr, br))
    shown, renames = dict(areas), {}
    pos = (cfg["maps"][0], *areas[cfg["maps"][0]].warp_list[0])
    steps, marks = [], []
    for n, (m, goal, label, after) in enumerate(cfg["legs"], 1):
        avoid = {(am, c) for am, cs in cfg["avoid"].items() for c in cs} - {(m, goal)}
        leg = search(areas, pos, (m, *goal), forbid=lambda a, x, y, avoid=avoid: (a.name, (x, y)) in avoid, surf=cfg["surf"])
        leg = [(renames.get(lm, lm), x, y, k) for lm, x, y, k in leg]
        steps += leg if not steps else leg[1:]
        marks.append((renames.get(m, m), goal, n))
        for act in after:
            if act[0] == "layout":
                _, am, lid, lab = act
                new = Area(engine, am, registry, mb, lid); new.label = lab
                areas[am] = new; renames[am] = f"{am}@{n}"; shown[f"{am}@{n}"] = new
            else:
                am, scr, br = act
                areas[am].apply(script_changes(am, scr, br))
        pos = (m, *goal)
    notes = [f"{n}. {label}" for n, (_, _, label, _) in enumerate(cfg["legs"], 1)] if len(cfg["legs"]) > 1 else [cfg["legs"][0][2]]
    multi = len(cfg["legs"]) > 1
    notes = ["Follow the red line from GO." + (" Numbered purple circles are the things to do, in order." if multi else "")
             + (" Orange letters are stairs and doors: go in at A and you come out at A." if any(k == "warp" for *_, k in steps) else "")] + notes
    img = draw_maps(renderer, engine, shown, steps, cfg["title"], notes, None, marks=marks if len(cfg["legs"]) > 1 else [])
    CELL = 32
    return img


def render_all(engine: Path, out_dir: Path) -> list[str]:
    engine = engine.resolve()
    spec = importlib.util.spec_from_file_location("meridian_render_maps", ROOT / "scripts/qa/render-maps.py")
    renderer = importlib.util.module_from_spec(spec); sys.modules["meridian_render_maps"] = renderer
    spec.loader.exec_module(renderer)
    registry = {l["id"]: l for l in json.loads((engine / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
    mb = _behaviors(engine)
    out_dir.mkdir(parents=True, exist_ok=True)
    made = []
    for key, maps, leader, title, notes in GYMS:
        areas = {m: Area(engine, m, registry, mb) for m in maps}
        if key == "MeridianColdrunGym":
            img = _coldrun_picture(renderer, engine, areas, title)
        else:
            lm = next(m for m in maps for o in areas[m].objects.values() if leader in o.get("local_id", ""))
            lx, ly = next(c for c, o in areas[lm].objects.items() if leader in o.get("local_id", ""))
            start = (maps[0], *areas[maps[0]].warp_list[0])
            mech, ext0, extra = None, (), None
            if key == "MeridianCopperholdGym":
                mech, ext0 = copperhold_mech(engine), (False, 0)
                beam_collision_free(engine, areas[key])
            if key == "MeridianHighmoorGym":
                gates = highmoor_gates(engine)
                mech, ext0 = highmoor_mech(gates), tuple(g[3] for g in gates)
                def extra(draws, panels, gates=gates, o=ext0):
                    for (p0, p1) in gate_segments(gates, o):
                        draws["MeridianHighmoorGym"].line([(p0[0] * CELL, p0[1] * CELL), (p1[0] * CELL, p1[1] * CELL)], fill=(40, 120, 255, 255), width=7)
            steps = search(areas, start, (lm, lx, ly + 1), mech, ext0)
            if key == "MeridianCopperholdGym":
                a = areas[key]
                def extra(draws, panels, steps=steps, a=a):
                    n = 0; seen_last = 0
                    for m, x, y, _ in steps:
                        if (x, y) in a.coords:
                            sid = a.coords.index((x, y)) + 1
                            if sid != seen_last:
                                n += 1; seen_last = sid
                                cx, cy = _c(x, y)
                                draws[m].rectangle((cx - 14, cy - 14, cx + 14, cy + 14), fill=(20, 20, 40, 235), outline=(255, 214, 0, 255), width=3)
                                f = _font(17); t = str(n); w = draws[m].textlength(t, font=f)
                                draws[m].text((cx - w / 2, cy - 11), t, font=f, fill="white")
            img = draw_maps(renderer, engine, areas, steps, title, notes, extra)
        img.save(out_dir / f"{key}.png", optimize=True)
        made.append(key)
    for cfg in EXTRA:
        _render_extra(renderer, engine, registry, mb, cfg).save(out_dir / f"{cfg['key']}.png", optimize=True)
        made.append(cfg["key"])
    return made


def _coldrun_picture(renderer, engine, areas, title):
    a = areas["MeridianColdrunGym"]
    route, fields = coldrun_route(areas)
    base = _base(renderer, engine, a)
    ov = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # floor runs in yellow, ice in red; a hop back onto the landing in blue
    segs, cur = [], []
    for (x, y, kind) in route:
        k = "ice" if kind == "ice" else "floor"
        if cur and cur[-1][2] != k:
            segs.append(cur); cur = [cur[-1][:2] + (k,)]
        cur.append((x, y, k))
    segs.append(cur)
    for seg in segs:
        pts = [_c(x, y) for x, y, _ in seg]
        col = ROUTE if seg[-1][2] == "ice" else FLOOR
        if len(pts) > 1:
            d.line(pts, fill=col, width=7, joint="curve")
            for i in range(0, len(pts) - 1, 2): _arrow(d, pts[i], pts[i + 1], (255, 255, 255, 255), 11)
    n = 0; field_of = {}
    for i, rows in enumerate(fields):
        for r in rows: field_of[r] = i
    counts = {}
    for (x, y, kind) in route:
        if kind == "ice":
            f = field_of[y]; counts[f] = counts.get(f, 0) + 1
            _badge(d, _c(x, y), str(counts[f]), (20, 20, 40, 235), ring=ROUTE, r=12, size=13)
    x0, y0, _ = route[0]; _badge(d, _c(x0, y0), "GO", (30, 150, 60, 255), r=17, size=13)
    xz, yz, _ = route[-1]; _star(d, _c(xz, yz))
    notes = ["Ice cracks the first time you step on it and gives way the second time. Step on every ice tile once, in the numbered order, and the stairs above open.",
             "Yellow is plain floor: stepping back down onto the floor between ice tiles is always safe. Red is ice.",
             "Before this, get the pressure log from Mina at the Icehouse and set the WINTER INTAKE panel on the right of the entrance stairs. Fall through? Climb the cellar ladder and try again."]
    return _compose([(a, Image.alpha_composite(base, ov))], title, notes)


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--engine", type=Path, default=ROOT / ".local/engine")
    args = p.parse_args()
    for k in render_all(args.engine, args.out): print("wrote", args.out / f"{k}.png")

#!/usr/bin/env python3
"""Inventory Meridian softlock test sites and audit directed exits."""

from argparse import ArgumentParser
from collections import Counter, defaultdict, deque
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys


def load_sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


gates = load_sibling("check-progression-gates")
ROOT = gates.ROOT
DROP_BEHAVIORS = {
    0x0F: "hole",
    0x20: "ice",
    0x26: "thin ice",
    0x27: "cracked ice",
    0x29: "Lavaridge vent",
    0x68: "Lavaridge hole",
    **dict.fromkeys(range(0x38, 0x40), "ledge"),
    **dict.fromkeys(range(0x40, 0x44), "forced walk"),
    **dict.fromkeys(range(0x44, 0x48), "slide"),
    **dict.fromkeys(range(0x50, 0x54), "current"),
    **dict.fromkeys(range(0x54, 0x58), "spin tile"),
    0x66: "floor hole",
    0xD2: "cracked floor",
}
BATTLE_OPS = {"trainerbattle", "dotrainerbattle", "setwildbattle", "dowildbattle",
              "settagbattle", "dotagbattle", "setmultitrainerbattle", "multi_do_fixed"}
SCENE_SPECIALS = {"MeridianPlayRayquazaDescent", "StartGroudonKyogreBattle", "ChooseStarter"}
TRAVEL_OPS = gates.WARP | {"setwarp", "setdynamicwarp", "setescape", "setrespawn", "setmaplayoutindex"}


def inventory(audit, engine):
    """Index test targets using compiled instructions and registered metatile behaviors."""
    program = audit.program
    reports = {}
    for area in audit.original.values():
        events = area.data
        drops_by_layout = {}
        area_layout = events["layout"]
        declared_layouts = {op.args[0] for op in program.instructions_by_source[area.name]
                            if op.op == "setmaplayoutindex"}
        for layout in sorted({area_layout} | declared_layouts):
            variant = audit.v.Map(gates.MAPS / area.name / "map.json", audit.layouts, layout)
            drop_tiles = {}
            for y in range(variant.height):
                for x in range(variant.width):
                    behavior = variant.behavior(x, y)
                    if kind := DROP_BEHAVIORS.get(behavior):
                        drop_tiles.setdefault(kind, []).append([x, y, behavior])
            drops_by_layout[layout] = drop_tiles
        effects = []
        for op in program.instructions_by_source[area.name]:
            kind = None
            if op.op == "applymovement":
                kind = "scripted movement"
            elif op.op in BATTLE_OPS or op.op.startswith("trainerbattle_"):
                kind = "battle script"
            elif op.op in TRAVEL_OPS:
                kind = "scripted travel / respawn"
            elif op.op == "special" and op.args[0] in SCENE_SPECIALS:
                kind = "scripted scene"
            if kind:
                effects.append({"kind": kind, "line": op.source.line,
                                "command": op.op, "args": op.args})
        reports[area.name] = {
            "region": events["region_map_section"],
            "map_type": events["map_type"],
            "allow_escaping": events["allow_escaping"],
            "warps": [w for w in area.warps if not audit.v.reserved_warp(w)],
            "connections": area.connections,
            "objects": [{k: obj[k] for k in ("local_id", "x", "y", "flag", "trainer_type", "script")}
                        for obj in area.objects],
            "coord_events": events["coord_events"],
            "bg_events": events["bg_events"],
            "hooks": program.hooks[area.name],
            "script_sites": effects,
            "drop_tiles": drops_by_layout,
        }
    heal_locations = json.loads((engine / "src/data/heal_locations.json").read_text())["heal_locations"]
    return {
        "maps": reports,
        "heal_locations": [heal for heal in heal_locations if heal["id"].startswith("HEAL_LOCATION_MERIDIAN_")],
        "native_gauntlet_entries": list(audit.v.GULLS_REST_NATIVE_ROOMS),
        "native_scope": [
            "Surf field move, story-map seams and guarded warps",
            "Gauntlet facility parties, save/reload, forfeit, challenge exits and followers",
            "Safari entry fee, no-save session, exhausted steps or balls, voluntary leave and whiteout",
            "Whiteout, Continue, pending warps, Escape Rope, Fly and Hall of Fame recovery",
        ],
    }


def inventory_totals(report):
    maps = report["maps"].values()
    total = Counter(maps=len(maps), heal_points=len(report["heal_locations"]),
                    regions=len({m["region"] for m in maps}))
    for area in maps:
        for key in ("warps", "connections", "objects", "coord_events", "bg_events", "hooks"):
            total[key] += len(area[key])
        total.update(site["kind"] for site in area["script_sites"])
        total["maps_with_directed_tiles"] += any(area["drop_tiles"].values())
        total["trainer_objects"] += sum(obj["trainer_type"] != "TRAINER_TYPE_NONE" for obj in area["objects"])
    return dict(total)


ARROW_WARPS = {0x62: (1, 0), 0x63: (-1, 0), 0x64: (0, -1),
               0x65: (0, 1), 0x6D: (0, 1)}
STEP_WARPS = {0x0F, 0x1B, 0x29, 0x60, 0x61, 0x67, 0x68, 0x6A, 0x6B, 0x6C}
ICE = {0x20}
DIRECTED = {
    0x40: (1, 0), 0x41: (-1, 0), 0x42: (0, -1), 0x43: (0, 1),
    0x44: (1, 0), 0x45: (-1, 0), 0x46: (0, -1), 0x47: (0, 1),
    0x54: (1, 0), 0x55: (-1, 0), 0x56: (0, -1), 0x57: (0, 1),
}
OPPOSED = {0x30: {(1, 0)}, 0x31: {(-1, 0)}, 0x32: {(0, -1)}, 0x33: {(0, 1)},
           0x34: {(1, 0), (0, -1)}, 0x35: {(-1, 0), (0, -1)},
           0x36: {(1, 0), (0, 1)}, 0x37: {(-1, 0), (0, 1)},
           0xC0: {(0, -1), (0, 1)}, 0xC1: {(-1, 0), (1, 0)}}


class EscapeGraph:
    """Fixed-state player-input graph with momentum on forced floors.

    Nodes carry a map ID, coordinates, current elevation and ice direction.
    A map transition loads its destination's layout and tile elevation.
    Interactive changes to the state belong in separate snapshots.
    """

    def __init__(self, validator, maps, flags, moved, blocked, *, surf=False, included=None, opened=(),
                 hatch_routes=None):
        self.v, self.maps = validator, maps
        self.surf = surf
        self.included = set(maps) if included is None else included
        self.blocked = set(blocked)
        self.opened = set(opened)
        self.hatches = {tile: warp for tile, (guard, warp) in (hatch_routes or {}).items() if guard in flags}
        self.old_pair_doors = {tile: door for tile, (_, flag, _, door) in validator.OLD_PAIR_ENTRANCES.items()
                               if flag in flags}
        for area in maps.values():
            self.blocked.update(
                (area.id, *moved.get((area.id, obj["local_id"]), (obj["x"], obj["y"])))
                for obj in area.objects
                if obj["flag"] not in flags
            )
            self.blocked.update(
                (area.id, event["x"], event["y"])
                for event in area.data["coord_events"]
                if (guard := validator.GATE_TRIGGERS.get(event["script"])) and guard not in flags
            )

    def geometry(self, tile):
        area = self.maps[tile[0]]
        x, y = tile[1:]
        if not area.in_bounds(x, y):
            return None
        if tile in self.opened:
            behavior = self.v.ANIMATED_DOOR if tile[1:] in area.warp_tiles else 0
            return (behavior, False, 3)
        block = area.blocks[y * area.width + x]
        if tile in self.old_pair_doors:
            return area.metatile_behavior(self.old_pair_doors[tile]), False, block >> 12
        return area.behavior(x, y), bool(block & 0xC00), block >> 12

    def move(self, tile, heading, elevation):
        if tile[0] not in self.included or tile in self.blocked:
            return None
        geometry = self.geometry(tile)
        if not geometry:
            return None
        behavior, solid, target_z = geometry
        if solid:
            return None
        water = self.v.ocean_surfable(self.maps[tile[0]], *tile[1:])
        if target_z == 1 and not (self.maps[tile[0]].walkable(*tile[1:]) or (water and self.surf)):
            return None
        if water and not self.surf:
            return None
        if target_z == 15 and elevation is not None:
            target_z = elevation
        if elevation is not None and not self.v.compatible_elevations(elevation, target_z):
            if not self.surf or {elevation, target_z} != {1, 3}:
                return None
        return (*tile, target_z, heading if behavior in ICE else None)

    def warp(self, event, elevation):
        if event["dest_map"] not in self.included or int(event["elevation"]) not in (0, elevation):
            return None
        return self.move(self.v.warp_landing(self.maps, event), None, None)

    def directed_step(self, node, direction, behavior):
        aid, x, y, elevation, _ = node
        dx, dy = direction
        area = self.maps[aid]
        source_warp = area.warp_tiles.get((x, y))
        if source_warp and ARROW_WARPS.get(behavior) == direction:
            return self.warp(source_warp, elevation)
        nx, ny = x + dx, y + dy
        if not area.in_bounds(nx, ny):
            for link in area.connections:
                if link["map"] not in self.included:
                    continue
                target = self.maps[link["map"]]
                landing = self.v.crossing(area, target, link, nx, ny)
                if landing is not None and (seam := self.move((target.id, *landing), direction, elevation)):
                    return seam
            return None
        tile = aid, nx, ny
        target_behavior, solid, target_z = self.geometry(tile)
        opposite = -dx, -dy
        if direction in OPPOSED.get(behavior, ()) or opposite in OPPOSED.get(target_behavior, ()):
            return None
        jump = self.v.LEDGE_JUMPS.get(target_behavior)
        if jump == direction:
            return self.move((aid, nx + dx, ny + dy), direction, elevation)
        if tile in self.blocked:
            return None
        event = area.warp_tiles.get((nx, ny))
        if event and target_behavior == self.v.ANIMATED_DOOR:
            if self.v.wrackford_hatch(area, nx, ny):
                return None
            return self.warp(event, elevation) if direction == (0, -1) else None
        if event and not solid and target_behavior in STEP_WARPS:
            if self.move(tile, direction, elevation):
                return self.warp(event, elevation if target_z in (0, 15) else target_z)
            return None
        return self.move(tile, direction, elevation)

    def neighbors(self, node):
        behavior, _, _ = self.geometry(node[:3])
        forced = self.v.SURF_CURRENTS.get(behavior) or DIRECTED.get(behavior) or node[4]
        if forced:
            if target := self.directed_step(node, forced, behavior):
                yield target
                return
        if (hatch := self.hatches.get(node[:3])) and (target := self.warp(hatch, node[3])):
            yield target
        for direction in self.v.DIRECTIONS.values():
            if target := self.directed_step(node, direction, behavior):
                yield target

    def route(self, start, goal):
        """Return native directional inputs for a reachable tile, without scripted hatches."""
        origin = self.move(start, None, None)
        if origin is None:
            return None
        pending = deque([origin])
        parents = {origin: None}
        while pending:
            node = pending.popleft()
            if node[:3] == goal:
                result = []
                while parents[node] is not None:
                    previous, direction = parents[node]
                    result.append((direction, node[:3]))
                    node = previous
                return result[::-1]
            behavior, _, _ = self.geometry(node[:3])
            forced = self.v.SURF_CURRENTS.get(behavior) or DIRECTED.get(behavior) or node[4]
            directions = (forced,) if forced and self.directed_step(node, forced, behavior) else self.v.DIRECTIONS.values()
            for direction in directions:
                target = self.directed_step(node, direction, behavior)
                if target is not None and target not in parents:
                    parents[target] = node, direction
                    pending.append(target)
        return None

    def escape(self, starts, exits):
        seeds = {node for xy in starts if (node := self.move(xy, None, None))}
        if not seeds:
            raise ValueError(f"No passable start in the directed graph: {sorted(starts)}")
        edges_back = defaultdict(list)
        reached = set(seeds)
        pending = list(seeds)
        for node in pending:
            for target in self.neighbors(node):
                edges_back[target].append(node)
                if target not in reached:
                    reached.add(target)
                    pending.append(target)
        safe = self.v.flood({node for node in reached if node[:3] in exits}, edges_back.__getitem__)
        bad = defaultdict(set)
        for aid, x, y, _, _ in reached - safe:
            bad[self.maps[aid].name].add((x, y))
        return {"starts": sorted(starts), "reachable_nodes": len(reached), "exit_reachable_nodes": len(safe),
                "reached_maps": sorted({aid for aid, *_ in reached}),
                "suspect_cells": {area: sorted(cells) for area, cells in sorted(bad.items())}}


def check_wrackford_gym(v, maps):
    hull, arena = maps[v.WRACKFORD_GYM], maps[v.WRACKFORD_ARENA]
    routes = v.wrackford_hatch_routes(maps)
    town = {v.warp_landing(maps, hull.warps[0])}
    included = {hull.id, arena.id, "MAP_MERIDIAN_WRACKFORD"}
    gangway = {(hull.id, event["x"], event["y"]) for event in hull.warps[:2]}
    mats = {(area.id, warp["x"], warp["y"]) for area in (hull, arena)
            for warp in area.warps if area.behavior(warp["x"], warp["y"]) == 0x65}
    results = {}
    trainer = "TRAINER_MERIDIAN_WRACKFORD_JUNIOR_"
    # With no forward edges, every entry lane must still return to town.
    cases = [("return_from_every_mat", set(), mats, False),
             ("closed_no_logs", set(), gangway, False),
             ("logs_before_winch", {v.DOCK_LOGS}, gangway, False)]
    for deck_one, deck_two in (("IVA", "NERI"), ("IVA", "MARA"), ("ORLA", "MARA"), ("ORLA", "DAX")):
        for deck_three in ("INEZ", "BRAM"):
            label = f"{deck_one.lower()}_{deck_two.lower()}_{deck_three.lower()}"
            flags = {v.DOCK_LOGS, v.DOCK_BRIDGE}
            for name in (deck_one, deck_two, deck_three):
                cases.append((f"{label}_before_{name.lower()}", flags.copy(), gangway, False))
                flags.add(trainer + name)
            cases.append((label, flags, gangway, True))

    for label, flags, seeds, should_reach_arena in cases:
        graph = EscapeGraph(v, maps, flags, {}, (), included=included, hatch_routes=routes)
        result = graph.escape(seeds, town)
        if label != "return_from_every_mat":
            if (arena.id in result["reached_maps"]) != should_reach_arena:
                raise ValueError(f"Wrackford Gym {label}: unexpected arena reachability")
            if v.DOCK_BRIDGE not in flags and result["reachable_nodes"] != EscapeGraph(
                v, maps, flags, {}, (), included=included
            ).escape(gangway, town)["reachable_nodes"]:
                raise ValueError(f"Wrackford Gym {label}: a hatch bypasses the winch")
        result["flags"] = sorted(flags)
        result["reason"] = "No directed path back to Wrackford through the return mats."
        results["wrackford_gym_" + label] = result
    print(f"Wrackford Gym: {len(cases)} directed hatch and return states, including all eight routes.", flush=True)
    return results


def check_copperhold_relay_hall(v, maps):
    area = maps["MAP_MERIDIAN_COPPERHOLD_GYM"]
    hall = v.CopperholdRelayHall(area)

    def escape(starts):
        reached = v.flood(starts, hall.neighbors)
        back = defaultdict(set)
        for node in reached:
            for target in hall.neighbors(node):
                back[target].add(node)
        exit_nodes = {node for node in reached if node[:2] in hall.doors}
        leader_nodes = {node for node in reached if node[:2] in hall.goals}
        can_exit = v.flood(exit_nodes, back.__getitem__)
        can_reach_halda = v.flood(leader_nodes, back.__getitem__)
        suspects = reached - (can_exit & can_reach_halda)
        return {"starts": sorted(starts), "reachable_nodes": len(reached), "exit_reachable_nodes": len(can_exit),
                "halda_reachable_nodes": len(can_reach_halda), "reached_maps": [area.id],
                "reason": "No directed route from this switch state to the entrance or Halda.",
                "suspect_cells": {area.name: sorted(suspects)} if suspects else {}}

    def reach_switch(starts, switch_id):
        def take_step(node):
            return (target for target in hall.neighbors(node) if target[3] in (node[3], switch_id))

        reached = v.flood(starts, take_step)
        targets = {node for node in reached if hall.switches.get(node[:2]) == switch_id and node[3] == switch_id}
        if not targets:
            raise ValueError(f"Copperhold Gym: cannot reach switch {switch_id} next")
        return targets

    starts = hall.starts()
    normal = escape(starts)
    recovery = starts
    for switch_id in (1, 3, 4, 1, 2):
        recovery = reach_switch(recovery, switch_id)
    after_recovery = escape(recovery)
    post_badge = escape(hall.starts(2))
    if not post_badge["halda_reachable_nodes"]:
        raise ValueError("Copperhold Gym: Halda is unreachable with all beams off")

    trainers = ("Coil", "Mica", "Ohm", "Tansy", "Cato", "Ada", "Leni")
    sights = {name: {point[1:] for point in v.trainer_sight_tiles(area, f"{area.name}_{name}", "0")}
              for name in trainers}

    def can_reach_halda(allowed):
        forbidden = set().union(*(sight for name, sight in sights.items() if name not in allowed))
        reached = v.flood(starts, lambda node: (target for target in hall.neighbors(node)
                                               if target[:2] not in forbidden))
        return any(node[:2] in hall.goals for node in reached)

    if any(can_reach_halda(allowed) for allowed in combinations(trainers, 3)):
        raise ValueError("Copperhold Gym: a route reaches Halda while bypassing a required fourth junior")
    for lane in (("Mica", "Ohm"), ("Tansy", "Cato")):
        for alcove in ("Ada", "Leni"):
            if not can_reach_halda(("Coil", *lane, alcove)):
                raise ValueError(f"Copperhold Gym: no four-fight route via {lane} and {alcove}")

    print(f"Copperhold Gym: {normal['reachable_nodes']} directed states, "
          "all four junior routes and the Hall 2 recovery verified.", flush=True)
    return {"copperhold_relay_hall": normal, "copperhold_hall_two_recovery": after_recovery,
            "copperhold_all_beams_off": post_badge}


def check_highmoor_vanes(v, maps):
    area = maps["MAP_MERIDIAN_HIGHMOOR_GYM"]
    puzzle = v.HighmoorVanes(area, v.ENGINE)
    starts = puzzle.starts()
    reached = v.flood(starts, puzzle.neighbors)
    back = defaultdict(set)
    blocked_pushes = Counter()
    legal_pushes = Counter()
    for node in reached:
        for direction in v.DIRECTIONS:
            target, gate = puzzle.step(node, direction)
            if target:
                back[target].add(node)
            if gate is not None:
                (legal_pushes if target else blocked_pushes)[gate] += 1
    exits = {node for node in reached if node[:2] in puzzle.doors}
    safe = v.flood(exits, back.__getitem__)
    can_reach_corwin = v.flood({node for node in reached if node[:2] == puzzle.goal}, back.__getitem__)
    # Native Continue preserves the temporary vane orientations.
    # Entry from town resets at the mats, the same starts used by this sweep.
    suspects = reached - (safe & can_reach_corwin)

    required = ("Finch", "Shear", "Kite", "Sidra")
    trainers = (*required, "Eider")
    sights = {name: {point[1:] for point in v.trainer_sight_tiles(area, f"{area.name}_{name}", "0")}
              for name in trainers}

    def can_reach(allowed, avoid=()):
        forbidden = set(avoid).union(*(sight for name, sight in sights.items() if name not in allowed))
        reachable = v.flood(starts, lambda node: (target for direction in v.DIRECTIONS
                                               if (target := puzzle.step(node, direction, forbidden)[0])))
        return any(node[:2] == puzzle.goal for node in reachable)

    for name in required:
        if can_reach(set(trainers) - {name}):
            raise ValueError(f"Highmoor Gym: a route skips {name}'s required fight")
    if not can_reach(required):
        raise ValueError("Highmoor Gym: Eider cannot be skipped")
    idle = set(range(len(puzzle.gates))) - legal_pushes.keys()
    if idle:
        raise ValueError(f"Highmoor Gym: vanes without a legal push: {[(i, puzzle.gates[i][:2]) for i in sorted(idle)]}")

    route = puzzle.path(min(starts), lambda node: node[:2] == puzzle.goal, sights["Eider"])
    print(f"Highmoor Gym: {len(reached)} directed states, route of {len(route)} steps and "
          f"{sum(gate is not None for _, _, gate in route)} pushes, "
          f"{sum(blocked_pushes.values())} blocked pushes, {len(suspects)} suspect states.", flush=True)
    return {
        "starts": sorted(starts), "reachable_nodes": len(reached),
        "exit_reachable_nodes": len(safe), "corwin_reachable_nodes": len(can_reach_corwin),
        "shortest_route_steps": len(route), "pushes_on_shortest_route": sum(gate is not None for _, _, gate in route),
        "legal_pushes_by_vane": dict(legal_pushes), "blocked_pushes_by_vane": dict(blocked_pushes),
        "reached_maps": [area.id], "reason": "No directed route to town or Corwin after a push or Continue.",
        "suspect_cells": {area.name: sorted(suspects)} if suspects else {},
    }


def check_coldrun_intake(v, maps):
    floor = maps["MAP_MERIDIAN_COLDRUN_GYM"]
    cellar = maps["MAP_MERIDIAN_COLDRUN_GYM_B1F"]
    fields = v.coldrun_ice_fields(floor, cellar)
    ladder = (cellar.warps[0]["x"], cellar.warps[0]["y"])
    cellar_crew = {(obj["x"], obj["y"]) for obj in cellar.objects}

    def cellar_predecessors(point):
        x, y = point
        # Entering an icy stair can only carry the player south.
        sliding = cellar.behavior(x, y) == 0x47
        for dx, dy in v.DIRECTIONS.values():
            px, py = x + dx, y + dy
            if ((px, py) not in cellar_crew and cellar.walkable(px, py)
                and v.compatible_elevations(cellar.elevation(x, y), cellar.elevation(px, py))
                and (not sliding or dy == -1)):
                yield px, py

    exits = v.flood({ladder}, cellar_predecessors)
    all_ice = set().union(*fields)
    if not all_ice <= exits:
        raise ValueError(f"Coldrun cellar: fall cells cannot reach the ladder: {sorted(all_ice - exits)}")

    stages = []
    for index, ice in enumerate(fields, 1):
        top, bottom = min(y for _, y in ice), max(y for _, y in ice) + 1
        entry, goal = (8, bottom), (8, top - 1)
        bits = {point: 1 << bit for bit, point in enumerate(sorted(ice))}
        full = (1 << len(bits)) - 1
        trainers = [obj for obj in floor.objects if obj["y"] == bottom
                    and obj["trainer_type"] == "TRAINER_TYPE_NORMAL"]
        anchors = tuple((obj["x"], obj["y"]) for obj in trainers)
        sights = [
            {point[1:] for point in v.trainer_sight_tiles(floor, obj["script"], "0")}
            for obj in trainers
        ]
        all_defeated = (1 << len(trainers)) - 1

        def enter(point, cleared, positions):
            before_battle = cleared
            for i, (anchor, sight) in enumerate(zip(anchors, sights, strict=True)):
                if not (cleared & (1 << i)) and point in sight:
                    x, y = point
                    stop = (x - (1 if x > anchor[0] else -1), y)
                    positions = positions[:i] + (stop,) + positions[i + 1:]
                    cleared |= 1 << i
            # Shared sight starts the landing double. The return-to-field script
            # sends both defeated trainers home unless the player is on an anchor.
            if len(anchors) == 2 and cleared == all_defeated and cleared != before_battle:
                positions = tuple(position if point == anchor else anchor
                                  for anchor, position in zip(anchors, positions, strict=True))
            return cleared, positions

        cleared, positions = enter(entry, 0, anchors)
        start = (*entry, 0, cleared, positions)
        parent = {start: None}
        back = defaultdict(set)
        queue = deque([start])
        successes, falls, fall_from = set(), set(), set()
        while queue:
            state = queue.popleft()
            x, y, mask, cleared, positions = state
            for direction, (dx, dy) in v.DIRECTIONS.items():
                point = (x + dx, y + dy)
                if point == goal and mask == full:
                    successes.add(state)
                    continue
                if not top <= point[1] <= bottom or point in positions or not floor.walkable(*point):
                    continue
                bit = bits.get(point, 0)
                if mask & bit:
                    falls.add(point)
                    fall_from.add(state)
                    continue
                after, occupied = enter(point, cleared, positions)
                target = (*point, mask | bit, after, occupied)
                back[target].add(state)
                if target not in parent:
                    parent[target] = (state, direction)
                    queue.append(target)
        if not successes or any(state[3] != all_defeated for state in successes):
            raise ValueError(f"Coldrun stage {index}: no clear, or a clear skips a landing junior")
        if falls != ice:
            raise ValueError(f"Coldrun stage {index}: no fall path from {sorted(ice - falls)}")
        safe = v.flood(successes | fall_from, back.__getitem__)
        if len(safe) != len(parent):
            raise ValueError(f"Coldrun stage {index}: {len(parent) - len(safe)} trapped ice states")
        solved = next(node for node in parent if node in successes)
        route = [("up", goal)]
        while solved != start:
            previous, direction = parent[solved]
            route.append((direction, solved[:2]))
            solved = previous
        stages.append({"stage": index, "reachable_nodes": len(parent), "fall_cells": sorted(falls),
                       "clear_states": len(successes), "route": route[::-1]})
    print("Coldrun Gym: verified all three ice stages, falls to the cellar, and cellar stairs to the ladder.",
          flush=True)
    reached = sum(stage["reachable_nodes"] for stage in stages)
    return {"reachable_nodes": reached, "exit_reachable_nodes": reached,
            "reached_maps": [floor.id, cellar.id], "stages": stages, "suspect_cells": {}}


def check_reedbud_terraces(v, maps):
    area = maps["MAP_MERIDIAN_REEDBUD_GYM"]
    local = {area.id: area}
    mats = {(area.id, warp["x"], warp["y"]) for warp in area.warps}
    sights = {name: v.trainer_sight_tiles(area, f"{area.name}_{name}", "0")
              for name in ("Basil", "Sorrel", "Mallow", "Taiga")}
    if any(len(line) != 1 for line in sights.values()):
        raise ValueError("Reedbud Gym: the juniors must stay out of the ramps after battles")
    middle = sights["Sorrel"] | sights["Mallow"]
    goal = (area.id, 9, 3)
    ledges = [(x, y) for y in range(area.height) for x in range(area.width)
              if v.LEDGE_JUMPS.get(area.behavior(x, y)) == (0, 1)]
    if {y for _, y in ledges} != {8, 15}:
        raise ValueError("Reedbud Gym: expected ledges from terrace three and out of the pockets")

    def tiles(graph):
        starts = {graph.move(mat, None, None) for mat in mats}
        return {node[:3] for node in v.flood(starts, graph.neighbors)}

    for blocked, beyond in (
        (sights["Basil"], middle | sights["Taiga"] | {goal}),
        (middle, sights["Taiga"] | {goal}),
        (sights["Taiga"], {goal}),
    ):
        if beyond & tiles(EscapeGraph(v, local, (), {}, blocked)):
            raise ValueError("Reedbud Gym: a route bypasses a required terrace battle")
    for side in ("Sorrel", "Mallow"):
        if goal not in tiles(EscapeGraph(v, local, (), {}, sights[side])):
            raise ValueError(f"Reedbud Gym: no route around {side}'s ramp")

    items = sorted(obj["flag"] for obj in area.objects if obj["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL")
    if len(items) != 2 or len(set(items)) != 2:
        raise ValueError("Reedbud Gym: pocket items need separate pickup flags")
    results = {}
    for count in range(3):
        for picked in combinations(items, count):
            graph = EscapeGraph(v, local, picked, {}, ())
            reached = tiles(graph)
            floor = {(area.id, x, y) for y in range(area.height) for x in range(area.width)
                     if area.walkable(x, y) and (area.id, x, y) not in graph.blocked}
            if reached != floor:
                raise ValueError(f"Reedbud Gym: unreachable floor with pickups {picked}: {sorted(floor - reached)}")
            for x, y in ledges:
                top = graph.move((area.id, x, y - 1), None, None)
                bottom = graph.move((area.id, x, y + 1), None, None)
                if (top is None or bottom is None or bottom not in graph.neighbors(top)
                    or graph.directed_step(bottom, (0, -1), area.behavior(x, y + 1)) is not None):
                    raise ValueError(f"Reedbud Gym: ledge {(x, y)} cannot be used only going south")
            result = graph.escape(mats, mats)
            result["pickup_flags"] = list(picked)
            result["ledges"] = ledges
            tag = "_".join(flag.rsplit("_GYM_", 1)[-1].lower() for flag in picked) or "unclaimed"
            results["reedbud_terraces_" + tag] = result
    print(f"Reedbud Gym: {len(ledges)} directed ledges, both ramps, and returns in four pickup states.",
          flush=True)
    return results


def check_cinder_ash_pits(v, maps):
    floor, cellar = (maps[name] for name in ("MAP_MERIDIAN_CINDER_GYM", "MAP_MERIDIAN_CINDER_GYM_B1F"))
    local = {area.id: area for area in (floor, cellar)}
    mats = {(floor.id, warp["x"], warp["y"]) for warp in floor.warps[:2]}
    goal = (floor.id, 9, 3)

    pairs = []
    for area, other, offset, other_offset, behavior in (
        (floor, cellar, 2, 0, v.LAVARIDGE_HOLE),
        (cellar, floor, 0, 2, v.LAVARIDGE_VENT),
    ):
        events = area.warps[offset:]
        tiles = {(x, y) for y in range(area.height) for x in range(area.width)
                 if area.behavior(x, y) == behavior}
        if len(events) != 9 or tiles != {(event["x"], event["y"]) for event in events}:
            raise ValueError(f"{area.name}: every pit or vent must have one warp")
        for index, event in enumerate(events, start=other_offset):
            point = event["x"], event["y"]
            if (event["dest_map"], event["dest_warp_id"]) != (other.id, str(index)) or (
                v.warp_landing(local, event) != (other.id, *point)
            ):
                raise ValueError(f"{area.name}: unpaired pit or vent at {point}")
            pairs.append(((area.id, *point), (other.id, *point)))

    def tiles(graph):
        starts = {graph.move(mat, None, None) for mat in mats}
        return {node[:3] for node in v.flood(starts, graph.neighbors)}

    buried = {}
    for obj in cellar.objects:
        if (obj["trainer_type"], obj["movement_type"], obj["trainer_sight_or_berry_tree_id"], obj["flag"]) != (
            "TRAINER_TYPE_BURIED", "MOVEMENT_TYPE_BURIED", "1", "0"
        ):
            raise ValueError(f"{cellar.name}: {obj['local_id']} must be a stationary buried trainer")
        x, y = obj["x"], obj["y"]
        sight = {(cellar.id, x + dx, y + dy) for dx, dy in v.DIRECTIONS.values()
                 if cellar.walkable(x + dx, y + dy) and cellar.elevation(x + dx, y + dy) == obj["elevation"]}
        if not sight or sight.intersection(source for source, _ in pairs):
            raise ValueError(f"{cellar.name}: {obj['local_id']} has no sight or sees a landing")
        buried[obj["local_id"]] = sight
    asha, dune, clay = (buried[f"LOCALID_MERIDIAN_CINDER_GYM_B1F_{name}"] for name in ("ASHA", "DUNE", "CLAY"))
    kit, pyra = (v.trainer_sight_tiles(floor, f"{floor.name}_{name}", "0") for name in ("Kit", "Pyra"))
    if len(kit) != 1 or len(pyra) != 1:
        raise ValueError(f"{floor.name}: side room juniors must stay in place")
    for blocked, beyond in (
        (asha | dune, kit | pyra | clay | {goal}),
        (kit | pyra, clay | {goal}),
        (clay, {goal}),
    ):
        if beyond & tiles(EscapeGraph(v, local, (), {}, blocked)):
            raise ValueError(f"{floor.name}: a route bypasses a required battle")
    for blocked in (asha | kit, dune | pyra):
        if goal not in tiles(EscapeGraph(v, local, (), {}, blocked)):
            raise ValueError(f"{floor.name}: both branches must reach Tilda")

    items = sorted(obj["flag"] for obj in floor.objects if obj["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL")
    if len(set(items)) != 2 or "0" in items:
        raise ValueError(f"{floor.name}: the items need separate pickup flags")
    results = {}
    for count in range(3):
        for picked in combinations(items, count):
            graph = EscapeGraph(v, local, picked, {}, ())
            reached = tiles(graph)
            free = {(area.id, x, y) for area in local.values() for y in range(area.height) for x in range(area.width)
                    if area.walkable(x, y) and (area.id, x, y) not in graph.blocked}
            if reached != free:
                raise ValueError(f"{floor.name}: unreachable floor with pickups {picked}: {sorted(free - reached)}")
            for source, target in pairs:
                landing = graph.move(source, None, None)
                destination = graph.move(target, None, None)
                exits = list(graph.neighbors(landing))
                if destination in exits or not any(destination in graph.neighbors(out) for out in exits):
                    raise ValueError(f"{floor.name}: {source} must warp only after stepping off and back on")
            for x in (9, 10):
                top = graph.move((floor.id, x, 6), None, None)
                bottom = graph.move((floor.id, x, 8), None, None)
                if (top is None or bottom is None or bottom not in graph.neighbors(top)
                    or graph.directed_step(bottom, (0, -1), floor.behavior(x, 8)) is not None):
                    raise ValueError(f"{floor.name}: the court ledge at x={x} must only jump south")
            result = graph.escape(mats, mats)
            result.update(pickup_flags=list(picked), directed_hole_vent_edges=pairs)
            if result["suspect_cells"]:
                raise ValueError(f"{floor.name}: trapped with pickups {picked}: {result['suspect_cells']}")
            tag = "_".join(flag.split("_GYM_", 1)[-1].lower() for flag in picked) or "unclaimed"
            results["cinder_ash_pits_" + tag] = result
    print("Cinder Gym: all nine pairs both ways, both branches, required battles and escape in four pickup states.",
          flush=True)
    return results


def check_bellmouth_fog_wharf(v, maps):
    area = maps["MAP_MERIDIAN_BELLMOUTH_GYM"]
    local = {area.id: area}
    mats = {(area.id, warp["x"], warp["y"]) for warp in area.warps}
    names = ("Mara", "Rue", "Nico", "Fia", "Bramley")
    juniors = [next(obj for obj in area.objects if obj["script"] == f"{area.name}_{name}") for name in names]
    anchors = tuple((obj["x"], obj["y"]) for obj in juniors)
    facing = [v.DIRECTIONS[obj["movement_type"].removeprefix("MOVEMENT_TYPE_FACE_").lower()] for obj in juniors]
    sight = [v.trainer_sight_tiles(area, obj["script"], "0") for obj in juniors]
    leader = next(obj for obj in area.objects if obj["script"] == f"{area.name}_Orrin")
    platforms = {(area.id, leader["x"] + dx, leader["y"] + dy) for dx, dy in v.DIRECTIONS.values()
                 if area.walkable(leader["x"] + dx, leader["y"] + dy)}
    items = sorted(obj["flag"] for obj in area.objects if obj["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL")
    if len(items) != 3 or len(set(items)) != 3 or "0" in items:
        raise ValueError(f"{area.name}: three items must have separate pickup flags")
    required = (1 << 3) - 1  # Mara, Rue and Nico
    results = {}

    for count in range(len(items) + 1):
        for picked in combinations(items, count):
            graph = EscapeGraph(v, local, picked, {}, ())
            graph.blocked.difference_update((area.id, *anchor) for anchor in anchors)
            starts = {(graph.move(mat, None, None), 0, anchors) for mat in mats}
            back = defaultdict(set)
            moved_to = [set() for _ in juniors]

            def neighbors(state):
                node, defeated, positions = state
                for dst in graph.neighbors(node):
                    _, x, y = dst[:3]
                    if (x, y) in positions:
                        continue
                    for slot, line in enumerate(sight):
                        if not defeated & (1 << slot) and dst[:3] in line:
                            dx, dy = facing[slot]
                            stop = (x - dx, y - dy)
                            moved_to[slot].add(stop)
                            yield (dst, defeated | (1 << slot), (*positions[:slot], stop, *positions[slot + 1:]))
                            break
                    else:
                        yield dst, defeated, positions
                # A direct challenge from beside an unfought trainer leaves them in place.
                for slot, (x, y) in enumerate(positions):
                    if not defeated & (1 << slot) and abs(x - node[1]) + abs(y - node[2]) == 1:
                        yield node, defeated | (1 << slot), positions

            reached = set(starts)
            queue = deque(starts)
            while queue:
                state = queue.popleft()
                for target in neighbors(state):
                    back[target].add(state)
                    if target not in reached:
                        reached.add(target)
                        queue.append(target)
            exits = {state for state in reached if state[0][:3] in mats}
            safe = v.flood(exits, back.__getitem__)
            goals = {defeated for node, defeated, _ in reached if node[:3] in platforms}
            floor = {(area.id, x, y) for y in range(area.height) for x in range(area.width)
                     if area.walkable(x, y) and (area.id, x, y) not in graph.blocked}
            hidden_stubs = floor - {node[:3] for node, _, _ in reached}
            trainer_tiles = set().union(*sight, {(area.id, x, y) for x, y in anchors})
            if safe != reached or not all(moved_to) or hidden_stubs - trainer_tiles:
                raise ValueError(f"{area.name}: trapped state, unreachable floor or missing walk-up with {picked}")
            if required not in goals or any(mask & required != required for mask in goals):
                raise ValueError(f"{area.name}: juniors on the main route cannot be skipped or trap the player")
            tag = "_".join(flag.split("_GYM_", 1)[1].lower() for flag in picked) or "unclaimed"
            results["bellmouth_fog_wharf_" + tag] = {
                "reachable_nodes": len(reached), "exit_reachable_nodes": len(safe),
                "reached_maps": [area.id], "suspect_cells": {}, "pickup_flags": list(picked),
                "walk_up_stops": dict(zip(names, map(sorted, moved_to), strict=True)),
                "blocked_trainer_stubs": sorted(hidden_stubs),
                "junior_masks_at_orrin": sorted(goals),
            }
    print("Bellmouth Gym: all junior walk-ups and escape with every item combination; three mandatory battles.",
          flush=True)
    return results


def check_story(audit):
    v = audit.v
    results = {}
    requirements = {}
    # Program-specific geometry uses independent checks. Do not use these
    # areas as safe destinations for the regional proof.
    excluded = {*v.SAFARI_INSIDE,
                *v.GULLS_REST_MAPS, *v.POSTGAME_MAPS, *v.OLD_PAIR_MAPS, *v.DROWNED_GAUGE_FLOORS,
                *v.VICTORY_ROAD_MAPS, *v.LEAGUE_MAPS, v.VICTORY_STRAIT,
                "MAP_MERIDIAN_HUSH_TRENCH", "MAP_MERIDIAN_COLDRUN_GYM_B1F"}

    def check(label, maps, start, heals, flags, moved, blocked, validator_reach):
        included = set(maps) - excluded
        options = {"opened": {v.QUARRY_LATCH} if v.QUARRY_LATCH_FLAG in flags else set()}
        # A clinic only counts after this same snapshot's New Game start
        # can reach it. Escape Rope and Fly are optional and excluded.
        graph = EscapeGraph(v, maps, flags, moved, blocked, included=included, **options)
        result = graph.escape({start}, {*heals.values()})
        result["flags"] = sorted(flags)
        result["validator_only_maps"] = sorted({tile[0] for tile in validator_reach} & included
                                               - set(result["reached_maps"]))
        result["reason"] = "Reachable input state has no directed path to a heal point in this snapshot."
        results[label] = result
        print(f"{label}: {result['reachable_nodes']} reached, {result['exit_reachable_nodes']} can escape, "
              f"{sum(map(len, result['suspect_cells'].values()))} suspect cells", flush=True)
        requirements[label] = (maps, start, heals, flags, moved, blocked)

    v.validate(on_story_state=check)
    maps, start, heals, flags, moved, blocked = requirements["after_glacier"]
    # The surf receipt and transmitter state require separate checkpoints.
    crown = "MAP_MERIDIAN_CROWN_LANDING"
    trench = "MAP_MERIDIAN_HUSH_TRENCH"
    stage_maps = {crown, trench, v.VICTORY_STRAIT, *v.DROWNED_GAUGE_FLOORS}
    for label, stage_flags, drained in (
        ("surf_receipt", set(), False),
        ("wells_drained", set(), True),
        ("transmitter_shutdown", {"FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN",
                                   "FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN", "FLAG_TEMP_1"}, True),
    ):
        shutdown = "FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN" in stage_flags
        allowed = stage_maps | set(v.VICTORY_ROAD_MAPS) if shutdown else stage_maps - {v.VICTORY_STRAIT}
        current = maps.copy()
        if drained:
            area = maps[v.DROWNED_GAUGE_B1F]
            current[area.id] = v.Map(gates.MAPS / area.name / "map.json", audit.layouts,
                                     "LAYOUT_MERIDIAN_DROWNED_GAUGE_B1F_DRAINED")
        opened = {v.QUARRY_LATCH, v.TRENCH_STATION_DOOR}
        if "FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN" in stage_flags:
            opened |= {(aid, x + dx, y + dy) for aid, x, y in
                       ((v.DROWNED_GAUGE_1F, 15, 10), (v.DROWNED_GAUGE_B2F, 19, 12))
                       for dx in (0, 1) for dy in (0, 1)}
        # The pump can change layouts while standing in either 1F hall.
        # A dry east-hall arrival remains reachable even though the new
        # configuration has partitioned the B1F water crossing.
        starts = {start}
        if drained:
            starts.add((v.DROWNED_GAUGE_1F, 23, 2))
        graph = EscapeGraph(v, current, flags | stage_flags, moved, blocked,
                            surf=True, included=(set(current) - excluded) | allowed, opened=opened)
        exits = {*heals.values()}
        if drained:
            # Only count a pump interaction that goes to a matching flooded
            # state with a proved path to a heal point.
            flooded = EscapeGraph(v, maps, flags | stage_flags, moved, blocked,
                                   surf=True, included=graph.included, opened=opened)
            pump_front = {(v.DROWNED_GAUGE_1F, 23, 2)}
            pump_return = flooded.escape(pump_front, exits)
            if pump_return["reachable_nodes"] and not pump_return["suspect_cells"]:
                exits |= pump_front
        result = graph.escape(starts, exits)
        result["flags"] = sorted(flags | stage_flags | {"FLAG_MERIDIAN_SURF_RECEIVED"})
        result["reason"] = "No directed path to a heal point without changing the pump or transmitter state."
        results[label] = result
    # The ferry's scripted arrival is a legal start after entering the Hall
    # of Fame. No credit is given for taking a scripted ferry back.
    harbor, heights, clinic, rematch, ferry = v.GULLS_REST_MAPS
    for label, unlocked, stage_flags, blocked_tiles in (
        ("ferry_after_hall_of_fame", set(), set(),
         {(ferry, x, 54) for x in range(9, 17)}),
        ("newmoon_after_feather", {v.NEWMOON_ISLET}, {"FLAG_MERIDIAN_LUNAR_FEATHER_RECEIVED"}, set()),
        ("farwater_chapter_four", {v.NEWMOON_ISLET, v.FARWATER_SHOALS},
         {"FLAG_MERIDIAN_LUNAR_FEATHER_RECEIVED"}, set()),
        ("rig_chapter_five", {v.NEWMOON_ISLET, v.FARWATER_SHOALS, v.SALVAGE_RIG},
         {"FLAG_MERIDIAN_LUNAR_FEATHER_RECEIVED"}, set()),
    ):
        stage_flags |= flags | {"FLAG_IS_CHAMPION", "FLAG_MERIDIAN_SURF_RECEIVED"}
        graph = EscapeGraph(v, maps, stage_flags, moved, blocked_tiles, surf=True,
                            included={crown, harbor, heights, clinic, rematch, ferry,
                                      "MAP_MERIDIAN_CROWN_LANDING_CLINIC", *unlocked})
        result = graph.escape({(harbor, 26, 44), heals["HEAL_LOCATION_MERIDIAN_CROWN_LANDING_CLINIC"]},
                              {*heals.values()})
        result["flags"] = sorted(stage_flags)
        result["reason"] = "No directed path to the island or mainland clinic in this chapter."
        results[label] = result
    old_pair_flags = {door[1] for door in v.OLD_PAIR_ENTRANCES.values()}
    approaches = {(parent, x, y + 1) for parent, x, y in v.OLD_PAIR_ENTRANCES}
    for open_ in (False, True):
        stage_flags = flags | {"FLAG_IS_CHAMPION", "FLAG_MERIDIAN_SURF_RECEIVED"}
        if open_:
            stage_flags |= old_pair_flags | {"FLAG_MERIDIAN_OLD_PAIR_UNLOCKED"}
        graph = EscapeGraph(v, maps, stage_flags, moved, blocked, surf=True,
                            included=(set(maps) - excluded) | {trench, *v.OLD_PAIR_MAPS},
                            opened={v.QUARRY_LATCH})
        result = graph.escape(approaches, {*heals.values()})
        actual = v.OLD_PAIR_MAPS.intersection(result["reached_maps"])
        expected = v.OLD_PAIR_MAPS if open_ else set()
        if actual != expected:
            raise ValueError(f"Old Pair open={open_}: expected reachable caves {expected}, got {actual}")
        result["flags"] = sorted(stage_flags)
        result["reason"] = "No directed path from the Old Pair approaches or chambers to a mainland heal point."
        results["old_pair_open" if open_ else "old_pair_closed"] = result
    results.update(check_wrackford_gym(v, maps))
    results.update(check_copperhold_relay_hall(v, maps))
    results["highmoor_weather_vanes"] = check_highmoor_vanes(v, maps)
    results["coldrun_frozen_intake"] = check_coldrun_intake(v, maps)
    results.update(check_reedbud_terraces(v, maps))
    results.update(check_cinder_ash_pits(v, maps))
    results.update(check_bellmouth_fog_wharf(v, maps))
    return results, sorted(excluded - {*v.VICTORY_ROAD_MAPS, *v.GULLS_REST_MAPS,
                                       v.FARWATER_SHOALS, v.NEWMOON_ISLET, v.SALVAGE_RIG,
                                       v.VICTORY_STRAIT, trench, *v.DROWNED_GAUGE_FLOORS, *v.OLD_PAIR_MAPS})


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--engine", type=Path, default=ROOT / ".local/engine")
    cli.add_argument("--poryscript", type=Path, default=gates.PORYSCRIPT)
    cli.add_argument("--inventory", required=True, type=Path, help="write the machine-readable sweep inventory")
    cli.add_argument("--escape", type=Path, help="also run directed escape checks and write the results")
    args = cli.parse_args()
    engine = args.engine.resolve()
    audit = gates.Audit(gates.Program(args.poryscript.resolve(), engine), engine)
    report = inventory(audit, engine)
    args.inventory.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(inventory_totals(report), indent=2))
    if args.escape:
        results, excluded = check_story(audit)
        args.escape.write_text(json.dumps({"states": results, "specialized_maps": excluded}, indent=2) + "\n")
        return int(any(result["suspect_cells"] for result in results.values()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

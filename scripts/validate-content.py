#!/usr/bin/env python3
"""Check the opening's native map data and on-foot connectivity."""

from collections import Counter, deque
import json
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"
ENGINE = ROOT / ".local/engine"
DIRECTIONS = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}
OPPOSITE = {"left": "right", "right": "left", "up": "down", "down": "up"}
TERN = "FLAG_MERIDIAN_RIVAL_RESOLVED"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text())


class Map:
    def __init__(self, path, layouts):
        self.data = read_json(path)
        self.name = self.data["name"]
        self.id = self.data["id"]
        require(self.name == path.parent.name, f"Wrong folder for {self.name}")
        layout = layouts[self.data["layout"]]
        self.width, self.height = layout["width"], layout["height"]
        self.warps = self.data["warp_events"]
        self.connections = self.data["connections"] or []
        self.objects = self.data["object_events"]
        self.warp_tiles = {(event["x"], event["y"]): event for event in self.warps}

        blocks = (GAME / layout["blockdata_filepath"]).read_bytes()
        border = (GAME / layout["border_filepath"]).read_bytes()
        require(len(blocks) == self.width * self.height * 2, f"{self.name}: incorrect layout size")
        require(len(border) == 8, f"{self.name}: expected a 2 × 2 border")
        self.blocks = tuple(word for (word,) in struct.iter_unpack("<H", blocks))

        for key in ("object_events", "warp_events", "coord_events", "bg_events"):
            for event in self.data[key]:
                require(self.in_bounds(event["x"], event["y"]), f"{self.name}: {key} outside the map: {event}")

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def walkable(self, x, y):
        if not self.in_bounds(x, y):
            return False
        block = self.blocks[y * self.width + x]
        collision = (block >> 10) & 3
        elevation = block >> 12
        return collision == 0 and elevation in (0, 3, 15)


def crossing(source, dest, connection, x, y):
    direction = connection["direction"]
    offset = connection["offset"]
    if direction == "left" and x == -1:
        return dest.width - 1, y - offset
    if direction == "right" and x == source.width:
        return 0, y - offset
    if direction == "up" and y == -1:
        return x - offset, dest.height - 1
    if direction == "down" and y == source.height:
        return x - offset, 0
    return None


def destination(maps, warp):
    target = maps[warp["dest_map"]]
    target_id = int(warp["dest_warp_id"])
    require(0 <= target_id < len(target.warps), f"Invalid warp index: {warp}")
    event = target.warps[target_id]
    return target.id, event["x"], event["y"]


def walk(maps, start, hidden_flags):
    blocked = {
        (area.id, event["x"], event["y"])
        for area in maps.values()
        for event in area.objects
        if event["flag"] not in hidden_flags
    }
    seen = {start}
    queue = deque([start])
    while queue:
        map_id, x, y = queue.popleft()
        area = maps[map_id]
        neighbors = set()
        if (x, y) in area.warp_tiles:
            neighbors.add(destination(maps, area.warp_tiles[x, y]))

        for dx, dy in DIRECTIONS.values():
            nx, ny = x + dx, y + dy
            if area.in_bounds(nx, ny):
                neighbors.add((map_id, nx, ny))
                continue
            for connection in area.connections:
                dest = maps[connection["map"]]
                landing = crossing(area, dest, connection, nx, ny)
                if landing is not None:
                    neighbors.add((dest.id, *landing))

        for node in neighbors - seen - blocked:
            dest_id, nx, ny = node
            if maps[dest_id].walkable(nx, ny):
                seen.add(node)
                queue.append(node)
    return seen


def validate_dex(source_maps):
    header = (GAME / "include/constants/meridian_dex.h").read_text()
    order = re.findall(r"^\s+F\(([A-Z0-9_]+)\)", header, re.MULTILINE)
    require(order and len(order) == len(set(order)), "Regional Pokédex is empty or contains duplicates")
    roster = set(order)

    lab = (GAME / "data/maps/MeridianLab/scripts.pory").read_text()
    starters = re.findall(r"\bgivemon\(SPECIES_([A-Z0-9_]+),\s*5\)", lab)
    require(len(set(starters)) == 3 and set(starters) <= roster, "Starter choices must be in the regional Pokédex")

    encounters = read_json(ENGINE / "src/data/wild_encounters.json")["wild_encounter_groups"]
    wild = next(group for group in encounters if group["label"] == "gWildMonHeaders")
    weights = next(field["encounter_rates"] for field in wild["fields"] if field["type"] == "land_mons")
    require(sum(weights) == 100, "Land encounter weights must sum to 100")
    tables = {entry["map"]: entry["land_mons"] for entry in wild["encounters"] if "land_mons" in entry}
    print(f"Regional Pokédex: {len(order)} ordered entries. Starter choice: {', '.join(starters)}.")
    for area in source_maps:
        if not any(block & 0x3FF == 0x00D for block in area.blocks):
            continue
        slots = tables[area.id]["mons"]
        require(len(slots) == len(weights), f"{area.name}: incorrect land encounter slot count")
        rates = Counter()
        for slot, weight in zip(slots, weights):
            species = slot["species"].removeprefix("SPECIES_")
            require(species in roster, f"{area.name}: {species} absent from regional Pokédex")
            require(1 <= slot["min_level"] <= slot["max_level"] <= 100, f"{area.name}: invalid encounter level")
            rates[species] += weight
        levels = f"Lv. {min(slot['min_level'] for slot in slots)}–{max(slot['max_level'] for slot in slots)}"
        summary = ", ".join(f"{species} {rate}%" for species, rate in rates.most_common())
        print(f"{area.name} ({levels}): {summary}")


def validate():
    groups = read_json(ENGINE / "data/maps/map_groups.json")
    require("gMapGroup_Meridian" in groups["group_order"], "Meridian map group is unregistered")
    registered = set(groups["gMapGroup_Meridian"])
    registry = read_json(ENGINE / "data/layouts/layouts.json")
    layouts = {layout["id"]: layout for layout in registry["layouts"]}
    source_maps = [Map(path, layouts) for path in sorted((GAME / "data/maps").glob("Meridian*/map.json"))]
    require(registered == {area.name for area in source_maps}, "Source maps and Meridian registry differ")
    maps = {area.id: area for area in source_maps}
    require(len(maps) == len(source_maps), "Duplicate map ID")
    require(len({area.data["layout"] for area in source_maps}) == len(source_maps), "Duplicate opening layout ID")

    for area in source_maps:
        for warp in area.warps:
            require(area.walkable(warp["x"], warp["y"]), f"{area.name}: impassable warp tile: {warp}")
            target_id, x, y = destination(maps, warp)
            target = maps[target_id]
            require(target.walkable(x, y), f"{area.name}: impassable destination in {target.name}")
            require(target.warp_tiles[x, y]["dest_map"] == area.id, f"{area.name}: no return warp from {target.name}")
        for connection in area.connections:
            target = maps[connection["map"]]
            opposite = OPPOSITE[connection["direction"]]
            offset = -connection["offset"]
            require(
                {"map": area.id, "direction": opposite, "offset": offset} in target.connections,
                f"{area.name}: no reciprocal connection from {target.name}",
            )

    heals = read_json(ENGINE / "src/data/heal_locations.json")["heal_locations"]
    checkpoints = {}
    for heal in heals:
        if heal["id"].startswith("HEAL_LOCATION_MERIDIAN_"):
            map_id, x, y = heal["map"], heal["x"], heal["y"]
            require(maps[map_id].walkable(x, y), f"Impassable heal location: {heal['id']}")
            checkpoints[heal["id"]] = map_id, x, y
    start = checkpoints["HEAL_LOCATION_MERIDIAN_HOME"]

    before = walk(maps, start, set())
    after = walk(maps, start, {TERN, "FLAG_SYS_POKEMON_GET"})
    opening = {"MAP_MERIDIAN_HOME", "MAP_MERIDIAN_BREAKWATER", "MAP_MERIDIAN_LAB"}
    require({map_id for map_id, _, _ in before} == opening, "Unexpected reachability before Tern")
    require({map_id for map_id, _, _ in after} == set(maps), "Opening has an unreachable map after Tern")
    for checkpoint, location in checkpoints.items():
        require(location in after, f"Unreachable heal point: {checkpoint}")
    for area in source_maps:
        for x, y in area.warp_tiles:
            require((area.id, x, y) in after, f"Unreachable warp in {area.name} at ({x}, {y})")
    gate = maps["MAP_MERIDIAN_BREAKWATER"]
    tern = next(event for event in gate.objects if event["local_id"] == "LOCALID_MERIDIAN_TERN")
    require(tern["flag"] == TERN, "Tern is missing the gate state flag")
    require(any((gate.id, tern["x"] + dx, tern["y"] + dy) in before for dx, dy in DIRECTIONS.values()),
            "Player cannot reach Tern")
    for area in source_maps:
        for event in area.data["bg_events"] + area.objects:
            if event["script"] in ("MeridianCauseway_WestGauge", "MeridianCauseway_EastGauge", "MeridianSaltwick_Neri"):
                require(any((area.id, event["x"] + dx, event["y"] + dy) in after for dx, dy in DIRECTIONS.values()),
                        f"Unreachable survey interaction: {event['script']}")
    validate_dex(source_maps)
    print(f"PASS: {len(maps)} registered native maps, valid warps and connections, and Tern gate reachability.")


if __name__ == "__main__":
    try:
        validate()
    except (OSError, ValueError, KeyError, StopIteration) as error:
        print(f"Map validation failed: {error}", file=sys.stderr)
        sys.exit(1)

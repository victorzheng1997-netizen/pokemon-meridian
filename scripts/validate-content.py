#!/usr/bin/env python3
"""Validate Meridian's map data, on-foot progression and regional encounters."""

from argparse import ArgumentParser
from collections import Counter, deque
from contextlib import redirect_stdout
from functools import cache
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from availability import dex_entry  # noqa: E402  (regional forms count toward their species' entry)
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"
ENGINE = ROOT / ".local/engine"
DIRECTIONS = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}
OPPOSITE = {"left": "right", "right": "left", "up": "down", "down": "up"}
LEDGE_JUMPS = {0x38: (1, 0), 0x39: (-1, 0), 0x3A: (0, -1), 0x3B: (0, 1)}
TERN = "FLAG_MERIDIAN_RIVAL_RESOLVED"
GATE_TRIGGERS = {"MeridianBreakwater_TernTrigger": TERN,
                 "MeridianSignalTower_HaleTrigger": "FLAG_BADGE07_GET"}
FIRST_BADGE = "FLAG_BADGE01_GET"
REED_BADGE = "FLAG_BADGE02_GET"
KILN_BADGE = "FLAG_BADGE03_GET"
QUARRY_LATCH_FLAG = "FLAG_MERIDIAN_QUARRY_LATCH_OPEN"
QUARRY_LATCH = ("MAP_MERIDIAN_LANTERN_TUNNEL", 19, 2)
QUARRY_PORTAL = ("MAP_MERIDIAN_OLD_QUARRY_ROAD", 11, 9)
SIGNAL_BADGE = "FLAG_BADGE04_GET"
DOCK_BADGE = "FLAG_BADGE05_GET"
DOCK_LOGS = "FLAG_MERIDIAN_DOCK_LOGS"
DOCK_BRIDGE = "FLAG_MERIDIAN_DOCK_BRIDGE"
WRACKFORD_GYM = "MAP_MERIDIAN_WRACKFORD_GYM"
WRACKFORD_ARENA = "MAP_MERIDIAN_WRACKFORD_GYM_ARENA"
COPPER_BADGE = "FLAG_BADGE06_GET"
SUMMIT_BADGE = "FLAG_BADGE07_GET"
HIGHMOOR_SURVEY = "FLAG_MERIDIAN_HIGHMOOR_SURVEY"
COLDRUN_PRESSURE_LOG = "FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG"
GLACIER_BADGE = "FLAG_BADGE08_GET"
DROWNED_GAUGE_1F = "MAP_MERIDIAN_DROWNED_GAUGE_1F"
DROWNED_GAUGE_B1F = "MAP_MERIDIAN_DROWNED_GAUGE_B1F"
DROWNED_GAUGE_B2F = "MAP_MERIDIAN_DROWNED_GAUGE_B2F"
DROWNED_GAUGE_FLOORS = {DROWNED_GAUGE_1F, DROWNED_GAUGE_B1F, DROWNED_GAUGE_B2F}
VICTORY_STRAIT = "MAP_MERIDIAN_VICTORY_STRAIT"
VICTORY_ROAD_1F = "MAP_MERIDIAN_VICTORY_ROAD_1F"
HEADLAND_LEDGE = "MAP_MERIDIAN_HEADLAND_LEDGE"
VICTORY_ROAD_UPPER = "MAP_MERIDIAN_VICTORY_ROAD_UPPER"
VICTORY_ROAD_DEPTHS = "MAP_MERIDIAN_VICTORY_ROAD_DEPTHS"
CLOUDBREAK_SUMMIT = "MAP_MERIDIAN_CLOUDBREAK_SUMMIT"
LEAGUE_GATE = "MAP_MERIDIAN_LEAGUE_GATE"
VICTORY_ROAD_MAPS = (VICTORY_ROAD_1F, HEADLAND_LEDGE, VICTORY_ROAD_UPPER, LEAGUE_GATE)
LEAGUE_MAPS = tuple("MAP_MERIDIAN_LEAGUE_" + suffix for suffix in (
    "LOBBY", "ENTRY_HALL", "MIRA", "MIRA_ANVIL_HALL", "ANVIL", "ANVIL_SABLE_HALL",
    "SABLE", "SABLE_LISS_HALL", "LISS", "LONG_HALL", "CHAMPION", "HALL_OF_FAME",
))
LEAGUE_BATTLE_MAPS = LEAGUE_MAPS[2:11:2]
GULLS_REST_MAPS = tuple("MAP_MERIDIAN_" + suffix for suffix in (
    "GULLS_REST_HARBOR", "GULLS_REST_HEIGHTS", "GULLS_REST_CLINIC", "GULLS_REST_REMATCH_HALL",
    "ROUTE16_FERRY_RUN",
))
FERRY_RUN = GULLS_REST_MAPS[-1]
FARWATER_SHOALS = "MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS"
NEWMOON_ISLET = "MAP_MERIDIAN_NEWMOON_ISLET"
SALVAGE_RIG = "MAP_MERIDIAN_SALVAGE_RIG"
SAFARI_GATE, SAFARI_PONDS, SAFARI_SCRUB, SAFARI_KILN, SAFARI_HUT = (
    "MAP_MERIDIAN_CLAY_RIDGES_" + suffix
    for suffix in ("GATE", "PIT_PONDS", "RIDGE_SCRUB", "KILN_RUINS", "REST_HUT")
)
SAFARI_MAPS = (SAFARI_GATE, SAFARI_PONDS, SAFARI_SCRUB, SAFARI_KILN, SAFARI_HUT)
SAFARI_INSIDE = SAFARI_MAPS[1:]
SAFARI_DESK = (SAFARI_GATE, 8, 4)
SAFARI_LANDING = (SAFARI_PONDS, 32, 23)
SAFARI_HABITATS = {SAFARI_PONDS: "Pit Ponds", SAFARI_SCRUB: "Ridge Scrub", SAFARI_KILN: "Kiln Ruins"}
REGI_CHAMBER_MAPS = tuple(f"MAP_MERIDIAN_{species}_CHAMBER"
                           for species in ("REGIROCK", "REGICE", "REGISTEEL"))
REGI_PARENT_DOORS = {
    ("MAP_MERIDIAN_TIDE_CAVES", 15, 6): (REGI_CHAMBER_MAPS[0], 2, "LAYOUT_DESERT_RUINS"),
    ("MAP_MERIDIAN_COLDRUN_ICEHOUSE", 11, 3): (REGI_CHAMBER_MAPS[1], 1, "LAYOUT_ISLAND_CAVE"),
    ("MAP_MERIDIAN_WRACKYARD", 23, 7): (REGI_CHAMBER_MAPS[2], 0, "LAYOUT_ANCIENT_TOMB"),
}
POSTGAME_MAPS = (FARWATER_SHOALS, *REGI_CHAMBER_MAPS, NEWMOON_ISLET, SALVAGE_RIG)
OLD_PAIR_ENTRANCES = {
    ("MAP_MERIDIAN_HUSH_TRENCH", 27, 22): (
        "MAP_MERIDIAN_TRENCH_HOLLOW", "FLAG_MERIDIAN_TRENCH_HOLLOW_OPEN", 0x064, 0x0A7),
    ("MAP_MERIDIAN_OLD_QUARRY_ROAD", 38, 9): (
        "MAP_MERIDIAN_QUARRY_DEEP", "FLAG_MERIDIAN_QUARRY_DEEP_OPEN", 0x347, 0x34F),
}
OLD_PAIR_MAPS = {door[0] for door in OLD_PAIR_ENTRANCES.values()}
HALL_OF_FAME_STAGE = 9
NATIVE_LAYOUT_MAPS = (*LEAGUE_MAPS, *GULLS_REST_MAPS[2:4], *REGI_CHAMBER_MAPS, SAFARI_GATE, SAFARI_HUT)
GULLS_REST_NATIVE_ROOMS = (
    "BattlePikeLobby", "BattleDomeLobby", "BattleFactoryLobby", "Lounge4",
    "BattleTowerLobby", "BattleArenaLobby", "BattlePalaceLobby", "BattlePyramidLobby",
    "RankingHall", "ExchangeServiceCorner", "Lounge7", "Lounge1", "Lounge5", "ScottsHouse",
)
TRENCH_STATION_DOOR = ("MAP_MERIDIAN_HUSH_TRENCH", 18, 72)
TIDE_WELLS_DOOR = (DROWNED_GAUGE_B1F, 30, 25)
# Emerald encounter behaviors with no surfable-water flag.
LAND_ENCOUNTER_BEHAVIORS = {0x02, 0x03, 0x05, 0x06, 0x08, 0x0B, 0x24, 0x25}
# These interiors have no wild encounters, including on native encounter tiles.
NO_WILD_ENCOUNTERS = {
    # The Hull's InsideShip grating has the indoor encounter behavior.
    WRACKFORD_GYM,
    "MAP_MERIDIAN_SALVAGE_BARGE_DECK",
    "MAP_MERIDIAN_SALVAGE_BARGE_HOLD",
    "MAP_MERIDIAN_SALVAGE_BARGE_CABIN",
    # The native Mauville bike shop floor (BikeShop 0x23F) is an indoor-encounter tile with no table.
    "MAP_MERIDIAN_COPPERHOLD_BIKE_SHOP",
    # The relay HQ and Mast Gallery reuse BikeShop floors without land tables.
    "MAP_MERIDIAN_COPPERHOLD_RELAY_HQ_B1F",
    "MAP_MERIDIAN_WINDBREAK_MAST_GALLERY",
    *DROWNED_GAUGE_FLOORS,
    *LEAGUE_MAPS,
    *REGI_CHAMBER_MAPS,
    *OLD_PAIR_MAPS,
    SAFARI_GATE,
    SAFARI_HUT,
}
# Native Emerald behaviors used by Meridian's doors, ladders, and exit mats.
ANIMATED_DOOR = 0x69
COUNTER = 0x80
RESERVED_WARP_ELEVATION = 255
INTENTIONAL_DISCONNECTED_AREAS = {
    ("MeridianBellmouthStore1F", (3, 2), 4): "staff space behind Mae's counter",
    ("MeridianCrownLandingChartHouse", (6, 7), 4): "inside the west display counter",
    ("MeridianCrownLandingFerryOffice", (0, 0), 72): "the native harbor's upper wall band, out of reach",
    ("MeridianCrownLandingHouseA", (8, 1), 2): "the corner behind the native house's furniture",
    ("MeridianCrownLandingMarket", (7, 2), 4): "staff space behind the market counter",
    ("MeridianCrownLandingChartHouse", (12, 7), 4): "inside the east display counter",
    ("MeridianFogwatchShop", (0, 2), 4): "staff space behind the Fogwatch counter",
    ("MeridianCopperholdBikeShop", (3, 2), 3): "staff space behind the bike shop counter",
    ("MeridianBellmouthFerry", (7, 1), 31): "boarding area closed until postgame ferry service",
    ("MeridianReedbudPumpHouse", (2, 4), 15): "intake water surrounded by railing",
    ("MeridianClayturn", (35, 14), 40): "fenced Day Care paddock where deposited Pokémon roam",
    ("MeridianClayturnDayCare", (2, 1), 5): "staff space behind the Day Care counter",
}
SHIP_BOARDING_STAIRS = 0x1B
EAST_ARROW_WARP = 0x62
LAVARIDGE_VENT = 0x29
LAVARIDGE_HOLE = 0x68
LAVARIDGE_WARPS = {LAVARIDGE_VENT, LAVARIDGE_HOLE}
WARP_BEHAVIORS = {0x60, 0x61, EAST_ARROW_WARP, 0x65, ANIMATED_DOOR, SHIP_BOARDING_STAIRS} | LAVARIDGE_WARPS
# Behaviors that allow both launching from a bank and rolling a Surf encounter.
SURF_ENCOUNTER_BEHAVIORS = {0x10, 0x11, 0x12, 0x15}
SURF_CURRENTS = {0x50: (1, 0), 0x51: (-1, 0), 0x52: (0, -1), 0x53: (0, 1)}
FISHABLE_BEHAVIORS = SURF_ENCOUNTER_BEHAVIORS | {0x14} | SURF_CURRENTS.keys()
ROD_GIFTS = {
    "old_rod": ("MeridianLanternTown", "MeridianLanternTown_Angler", 0),
    "good_rod": ("MeridianBellmouth", "MeridianBellmouth_DockWatch", 3),
    "super_rod": ("MeridianWrackford", "MeridianWrackford_Salvager", 5),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text())


def reserved_warp(event):
    # A door awaiting its interior keeps its index without a triggerable elevation.
    return event["dest_map"] == "MAP_UNDEFINED" and event["elevation"] == RESERVED_WARP_ELEVATION


def compatible_elevations(source, target):
    # Static reachability treats transition and multilevel tiles as compatible.
    return source in (0, 15) or target in (0, 15) or source == target


@cache
def tileset_data(tileset):
    definitions = (ENGINE / "src/data/tilesets/metatiles.h").read_text()
    name = tileset.removeprefix("gTileset_")
    attributes = re.search(rf'gMetatileAttributes_{name}\[\] = INCBIN_U16\("([^"]+)"\)', definitions)
    graphics = re.search(rf'gMetatiles_{name}\[\] = INCBIN_U16\("([^"]+)"\)', definitions)
    require(attributes is not None and graphics is not None, f"Missing Emerald tileset data for {tileset}")
    behaviors = tuple(value & 0xFF for (value,) in struct.iter_unpack("<H", (ENGINE / attributes[1]).read_bytes()))
    used = tuple(any(tiles) for tiles in struct.iter_unpack("<8H", (ENGINE / graphics[1]).read_bytes()))
    require(len(behaviors) == len(used), f"{tileset}: graphics and attribute counts disagree")
    return behaviors, used


class Map:
    def __init__(self, path, layouts, layout_id=None):
        self.data = read_json(path)
        self.name = self.data["name"]
        self.id = self.data["id"]
        require(self.name == path.parent.name, f"Wrong folder for {self.name}")
        layout = layouts[layout_id or self.data["layout"]]
        self.width, self.height = layout["width"], layout["height"]
        self.warps = self.data["warp_events"]
        self.connections = self.data["connections"] or []
        self.objects = self.data["object_events"]
        active_warps = [event for event in self.warps if not reserved_warp(event)]
        self.warp_tiles = {(event["x"], event["y"]): event for event in active_warps}
        require(len({(event["x"], event["y"]) for event in self.warps}) == len(self.warps),
                f"{self.name}: duplicate warp coordinates")
        require(len({event["local_id"] for event in self.objects}) == len(self.objects),
                f"{self.name}: duplicate object local ID")
        primary, secondary = (tileset_data(layout[key]) for key in ("primary_tileset", "secondary_tileset"))
        self.primary_tileset = layout["primary_tileset"]
        self.secondary_tileset = layout["secondary_tileset"]
        self.behaviors = primary[0], secondary[0]
        used = primary[1], secondary[1]

        layout_source = ENGINE if self.id in NATIVE_LAYOUT_MAPS else GAME
        blocks = (layout_source / layout["blockdata_filepath"]).read_bytes()
        border = (layout_source / layout["border_filepath"]).read_bytes()
        require(len(blocks) == self.width * self.height * 2, f"{self.name}: incorrect layout size")
        require(len(border) == 8, f"{self.name}: expected a 2 × 2 border")
        self.blocks = tuple(word for (word,) in struct.iter_unpack("<H", blocks))
        self.border = struct.unpack("<4H", border)
        # Empty native metatiles have rendered as bright debug fill in mGBA.
        for section, words in (("layout", self.blocks), ("border", self.border)):
            for metatile in sorted({word & 0x3FF for word in words}):
                bank, index = divmod(metatile, 512)
                require(index < len(used[bank]) and used[bank][index],
                        f"{self.name}: empty or undefined metatile 0x{metatile:03X} in {section}")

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
        # Dewford's dry maze floors use elevation 1 as well as transition tiles.
        dry_dewford_floor = (elevation == 1 and self.secondary_tileset == "gTileset_DewfordGym"
                             and not ocean_surfable(self, x, y))
        return collision == 0 and (elevation in (0, 3, 4, 7, 15) or dry_dewford_floor)

    def elevation(self, x, y):
        return self.blocks[y * self.width + x] >> 12

    def behavior(self, x, y):
        metatile = self.blocks[y * self.width + x] & 0x3FF
        return self.metatile_behavior(metatile)

    def metatile_behavior(self, metatile):
        tileset, index = divmod(metatile, 512)
        return self.behaviors[tileset][index]

    def land_encounter(self, x, y):
        return self.behavior(x, y) in LAND_ENCOUNTER_BEHAVIORS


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
    require(not reserved_warp(event), f"Warp returns to a reserved slot: {warp}")
    return target.id, event["x"], event["y"]


def blocked_door(area, x, y):
    return (x, y) in area.warp_tiles and area.behavior(x, y) == ANIMATED_DOOR and not area.walkable(x, y)


def wrackford_hatch(area, x, y):
    return area.id == WRACKFORD_GYM and blocked_door(area, x, y)


def warp_access_position(area, x, y):
    # These doors return one tile south of the registered warp.
    if (blocked_door(area, x, y) or (area.id, x, y) in (QUARRY_PORTAL, QUARRY_LATCH, TRENCH_STATION_DOOR)
            or (area.id, x, y) in REGI_PARENT_DOORS
            or (area.id, x, y) in OLD_PAIR_ENTRANCES
            or (area.id in LEAGUE_BATTLE_MAPS and (x, y) == (6, 2))
            or (area.id in (*VICTORY_ROAD_MAPS, VICTORY_STRAIT) and area.behavior(x, y) == 0x60)):
        return x, y + 1
    return x, y


def warp_landing(maps, warp):
    map_id, x, y = destination(maps, warp)
    return (map_id, *warp_access_position(maps[map_id], x, y))


def walk(maps, start, hidden_flags, moved_objects=None, blocked_tiles=(), *, external_maps=(),
         scripted_warps=None):
    moved_objects = moved_objects or {}
    blocked = {
        (area.id, *moved_objects.get((area.id, event["local_id"]), (event["x"], event["y"])))
        for area in maps.values()
        for event in area.objects
        if event["flag"] not in hidden_flags
    }
    # Step triggers that turn the player back act as walls until their state flag is set.
    blocked.update(
        (area.id, event["x"], event["y"])
        for area in maps.values()
        for event in area.data["coord_events"]
        if event["script"] in GATE_TRIGGERS and GATE_TRIGGERS[event["script"]] not in hidden_flags
    )
    blocked.update(blocked_tiles)
    seen = {start}
    queue = deque([start])
    while queue:
        map_id, x, y = queue.popleft()
        area = maps[map_id]
        neighbors = set()
        warp = area.warp_tiles.get((x, y))
        if (warp and area.behavior(x, y) not in LAVARIDGE_WARPS
                and warp["dest_map"] not in external_maps and warp["dest_map"] != SAFARI_PONDS):
            neighbors.add(warp_landing(maps, warp))
        if (map_id, x, y) == SAFARI_DESK and SIGNAL_BADGE in hidden_flags:
            neighbors.add(SAFARI_LANDING)
        if scripted_warps and (warp := scripted_warps.get((map_id, x, y))):
            neighbors.add(warp_landing(maps, warp))

        for dx, dy in DIRECTIONS.values():
            nx, ny = x + dx, y + dy
            if area.in_bounds(nx, ny):
                if LEDGE_JUMPS.get(area.behavior(nx, ny)) == (dx, dy):
                    neighbors.add((map_id, nx + dx, ny + dy))
                    continue
                opens_quarry_latch = ((area.id, nx, ny) == QUARRY_LATCH
                                      and QUARRY_LATCH_FLAG in hidden_flags)
                automatic_door = blocked_door(area, nx, ny) and not wrackford_hatch(area, nx, ny)
                if dy == -1 and (automatic_door or opens_quarry_latch):
                    warp = area.warp_tiles[nx, ny]
                    if warp["dest_map"] not in external_maps:
                        neighbors.add(warp_landing(maps, warp))
                elif compatible_elevations(area.elevation(x, y), area.elevation(nx, ny)):
                    warp = area.warp_tiles.get((nx, ny))
                    if warp and area.behavior(nx, ny) in LAVARIDGE_WARPS:
                        if (map_id, nx, ny) not in blocked and warp["dest_map"] not in external_maps:
                            neighbors.add(warp_landing(maps, warp))
                    else:
                        neighbors.add((map_id, nx, ny))
                continue
            for connection in area.connections:
                dest = maps[connection["map"]]
                landing = crossing(area, dest, connection, nx, ny)
                if landing is not None and dest.in_bounds(*landing) and compatible_elevations(
                    area.elevation(x, y), dest.elevation(*landing)
                ):
                    neighbors.add((dest.id, *landing))

        for node in neighbors - seen - blocked:
            dest_id, nx, ny = node
            if maps[dest_id].walkable(nx, ny):
                seen.add(node)
                queue.append(node)
    return seen


def trainer_sight_tiles(area, script, flag, *, surf=False, optional_after=None):
    trainer = next((event for event in area.objects if event.get("script") == script), None)
    require(trainer is not None, f"{area.name}: missing required battle {script}")
    require(trainer["trainer_type"] == "TRAINER_TYPE_NORMAL" and trainer["flag"] == flag,
            f"{area.name}: {script} has the wrong sight type or visibility flag")
    if optional_after:
        guard = f'if (flag({optional_after}) && var(VAR_LAST_TALKED) != {trainer["local_id"]})'
        require(re.search(rf"script {script} \{{\s+vsseeker_rematchid\(\w+\)\s+{re.escape(guard)}\s+\{{\s+end",
                          map_script(area)),
                f"{area.name}: {script} must remain available by interaction after {optional_after}")
    prefix = "MOVEMENT_TYPE_FACE_"
    facing = trainer["movement_type"].removeprefix(prefix).lower()
    require(trainer["movement_type"].startswith(prefix) and facing in DIRECTIONS,
            f"{area.name}: {script} needs a fixed facing direction")
    dx, dy = DIRECTIONS[facing]
    x, y = trainer["x"], trainer["y"]
    length = int(trainer["trainer_sight_or_berry_tree_id"])

    def passable(px, py):
        return area.walkable(px, py) or (surf and ocean_surfable(area, px, py))

    require(length > 0 and passable(x, y) and trainer["elevation"] == area.elevation(x, y),
            f"{area.name}: invalid placement for {script}")
    sight = {(x + dx * step, y + dy * step) for step in range(1, length + 1)}
    require(all(passable(px, py) and compatible_elevations(area.elevation(px, py), trainer["elevation"])
                for px, py in sight)
            and not sight.intersection((obj["x"], obj["y"]) for obj in area.objects),
            f"{area.name}: an obstacle blocks {script}'s sight")
    return {(area.id, px, py) for px, py in sight}


def encounter_shores(area, behaviors):
    for y in range(area.height):
        for x in range(area.width):
            if not area.walkable(x, y) or area.elevation(x, y) != 3:
                continue
            for dx, dy in DIRECTIONS.values():
                tx, ty = x + dx, y + dy
                if (area.in_bounds(tx, ty)
                        and area.behavior(tx, ty) in behaviors
                        and not compatible_elevations(3, area.elevation(tx, ty))
                        and not ((area.blocks[ty * area.width + tx] >> 10) & 3)):
                    yield area.id, x, y
                    break


def ocean_surfable(area, x, y):
    if not area.in_bounds(x, y) or area.elevation(x, y) not in (0, 1):
        return False
    return ((area.blocks[y * area.width + x] >> 10) & 3) == 0 and (
        area.behavior(x, y) in SURF_ENCOUNTER_BEHAVIORS or area.behavior(x, y) in SURF_CURRENTS
    )


def flood(seeds, neighbors):
    reached = set(seeds)
    pending = deque(seeds)
    while pending:
        for tile in neighbors(pending.popleft()):
            if tile not in reached:
                reached.add(tile)
                pending.append(tile)
    return reached


def ocean_neighbors(area, blocked, tile):
    x, y = tile
    push = SURF_CURRENTS.get(area.behavior(x, y))
    source_z = area.elevation(x, y)
    for dx, dy in (push,) if push else DIRECTIONS.values():
        u, v = x + dx, y + dy
        if (u, v) in blocked or not area.in_bounds(u, v):
            continue
        target_z = area.elevation(u, v)
        if ocean_surfable(area, u, v):
            if source_z in (0, 1, 3):
                yield u, v
        elif area.walkable(u, v) and (target_z == 3 or compatible_elevations(source_z, target_z)):
            yield u, v


def surf_tiles_from_shores(source_maps, reachable, badges, *, trench_clearance):
    # A water connection can reach a map before its land route opens.
    closed = set()
    if not trench_clearance:
        closed.add(TRENCH_STATION_DOOR[0])
    if badges < 8:
        closed.add(VICTORY_STRAIT)
    if badges < HALL_OF_FAME_STAGE:
        closed.update((FERRY_RUN, *POSTGAME_MAPS))
    maps = {area.id: area for area in source_maps if area.id not in closed}
    blocked = {area.id: {(event["x"], event["y"]) for event in area.objects} for area in maps.values()}
    seeds = {
        (area.id, x + dx, y + dy)
        for area in maps.values()
        for _, x, y in set(encounter_shores(area, SURF_ENCOUNTER_BEHAVIORS)) & reachable
        for dx, dy in DIRECTIONS.values()
        if ocean_surfable(area, x + dx, y + dy) and (x + dx, y + dy) not in blocked[area.id]
    }
    # The later checkpoints include separately validated water-only routes.
    seeds.update((map_id, x, y) for map_id, x, y in reachable if map_id in maps
                 and ocean_surfable(maps[map_id], x, y) and (x, y) not in blocked[map_id])

    def neighbors(tile):
        map_id, x, y = tile
        area = maps[map_id]
        for u, v in ocean_neighbors(area, blocked[map_id], (x, y)):
            if ocean_surfable(area, u, v):
                yield map_id, u, v
        push = SURF_CURRENTS.get(area.behavior(x, y))
        for connection in area.connections:
            target = maps.get(connection["map"])
            dx, dy = DIRECTIONS[connection["direction"]]
            if target is None or (push and push != (dx, dy)):
                continue
            landing = crossing(area, target, connection, x + dx, y + dy)
            if landing and landing not in blocked[target.id] and ocean_surfable(target, *landing):
                yield target.id, *landing

    return flood(seeds, neighbors)


def validate_ferry_run(crown, harbor, ferry, before_hof):
    require((ferry.width, ferry.height) == (32, 56) and not ferry.warps,
            "Ferry Run must keep its 32 × 56 layout without door warps")
    require(ferry.connections == [{"map": crown.id, "direction": "right", "offset": -41},
                                  {"map": harbor.id, "direction": "right", "offset": 4},
                                  {"map": NEWMOON_ISLET, "direction": "down", "offset": -22}],
            "Ferry Run: wrong Crown Landing, Harbor or Newmoon seam")
    require(not any(map_id == ferry.id for map_id, _, _ in before_hof),
            "Ferry Run must be outside the eight-badge availability stage")
    fieldmap = (ENGINE / "src/fieldmap.c").read_text()
    require(re.search(r"static bool32 IsConnectionOpen\([^)]*\)\s*\{\s*"
                      r"if \(connection->mapGroup == MAP_GROUP\(MAP_MERIDIAN_ROUTE16_FERRY_RUN\)"
                      r"\s*&& connection->mapNum == MAP_NUM\(MAP_MERIDIAN_ROUTE16_FERRY_RUN\)\)"
                      r"\s*return FlagGet\(FLAG_IS_CHAMPION\);", fieldmap),
            "Ferry Run: incoming connections must be gated by the Hall of Fame")
    east = ferry.width - 1
    seams = []
    for neighbor, offset, expected in ((crown, -41, range(4)), (harbor, 4, range(42, 52))):
        rows = {y for y in range(ferry.height)
                if ocean_surfable(ferry, east, y) and ocean_surfable(neighbor, 0, y - offset)}
        require(rows == set(expected), f"Ferry Run: wrong Surf seam to {neighbor.name}")
        require(not any(ferry.walkable(east, y) and neighbor.walkable(0, y - offset)
                        for y in range(ferry.height)),
                f"Ferry Run: unexpected foot seam to {neighbor.name}")
        seams.append({(east, y) for y in rows})
    crown_seeds = {(x + dx, y + dy) for _, x, y in
                   set(encounter_shores(crown, SURF_ENCOUNTER_BEHAVIORS)) & before_hof
                   for dx, dy in DIRECTIONS.values() if ocean_surfable(crown, x + dx, y + dy)}
    crown_water = flood(crown_seeds, lambda p: ocean_neighbors(crown, set(), p))
    require({(0, y + 41) for _, y in seams[0]} <= crown_water,
            "Ferry Run: Crown's Surf shore must reach every seam row")
    blocked = {(obj["x"], obj["y"]) for obj in ferry.objects}
    reached = flood(seams[0], lambda p: ocean_neighbors(ferry, blocked, p))
    require(seams[1] <= reached and seams[0] <= flood(seams[1], lambda p: ocean_neighbors(ferry, blocked, p)),
            "Ferry Run: Surf must connect Crown and the Harbor both ways")
    require(4 <= len(ferry.objects) <= 6, "Ferry Run needs four to six optional trainers")
    reach = {(ferry.id, x, y) for x, y in reached}
    for event in ferry.objects:
        if event["trainer_type"] != "TRAINER_TYPE_NORMAL":
            continue
        require(trainer_sight_tiles(ferry, event["script"], "0", surf=True) <= reach,
                f"Ferry Run: unreachable sight line {event['script']}")
    print(f"Ferry Run after Hall of Fame: {len(reach)} reachable cells and two reciprocal Surf seams.")
    return reach


def validate_postgame_coast(maps, groups, registry, crown, heights, ferry):
    farwater, newmoon, rig = (maps[key] for key in (FARWATER_SHOALS, NEWMOON_ISLET, SALVAGE_RIG))
    require(groups[133:139] == [maps[key].name for key in POSTGAME_MAPS], "Postgame map IDs moved")
    require([layout["id"] for layout in registry[905:908]] == [area.data["layout"] for area in (farwater, newmoon, rig)],
            "Postgame coast layout IDs moved")
    for area, width, height, secondary in ((farwater, 32, 64, "BattleFrontierOutsideEast"),
                                           (newmoon, 40, 36, "Pacifidlog"), (rig, 32, 34, "Facility")):
        require((area.width, area.height) == (width, height) and area.primary_tileset == "gTileset_General"
                and area.secondary_tileset == f"gTileset_{secondary}", f"{area.name}: wrong size or tilesets")
    require(farwater.connections == [{"map": crown.id, "direction": "left", "offset": -41},
                                     {"map": heights.id, "direction": "left", "offset": 4},
                                     {"map": rig.id, "direction": "down", "offset": 0}]
            and newmoon.connections == [{"map": ferry.id, "direction": "up", "offset": 22}]
            and rig.connections == [{"map": farwater.id, "direction": "up", "offset": 0}],
            "Postgame coast: changed connections or offsets")

    def passable(area, position):
        return area.walkable(*position) or ocean_surfable(area, *position)

    def seam_positions(area, neighbor, outside_edge):
        connection = next(link for link in area.connections if link["map"] == neighbor.id)
        cells = set()
        dx, dy = DIRECTIONS[connection["direction"]]
        for x, y in outside_edge:
            dest = crossing(area, neighbor, connection, x, y)
            if passable(area, (x-dx, y-dy)) and passable(neighbor, dest):
                cells.add((x-dx, y-dy))
        return cells

    require(seam_positions(farwater, crown, ((-1, y) for y in range(64))) == {(0, y) for y in range(4)}
            and all(ocean_surfable(farwater, 0, y) and ocean_surfable(crown, 59, y+41) for y in range(4)),
            "Farwater: expected four continuous Crown Surf lanes")
    require(seam_positions(farwater, heights, ((-1, y) for y in range(64))) == {(0, 51)}
            and farwater.behavior(0, 51) == 0x17 and ocean_surfable(heights, 55, 47),
            "Farwater: expected one Heights crossing onto the shallows")
    for area, boundary in ((crown, {(59, y) for y in range(41, 45)}), (heights, {(55, 47)})):
        gates = [event for event in area.data["coord_events"] if event["script"] == "MeridianFarwater_TurnBack"]
        require({(event["x"], event["y"]) for event in gates} == boundary
                and all(event["elevation"] == 1 and event["var"] == "VAR_TEMP_4" and event["var_value"] == "0"
                        for event in gates)
                and all(ocean_surfable(area, x-1, y) for x, y in boundary),
                f"{area.name}: the Farwater gate must cover every Surf lane and leave space to turn back")
    require(seam_positions(ferry, newmoon, ((x, 56) for x in range(32))) == {(x, 55) for x in range(10, 17)}
            and seam_positions(farwater, rig, ((x, 64) for x in range(32))) == {(x, 63) for x in range(32)},
            "Postgame coast: changed Newmoon channel or rig seam cells")
    mist = [event for event in ferry.data["coord_events"] if event["script"] == "MeridianRoute16FerryRun_Mist"]
    require(len(mist) == 8 and {(event["x"], event["y"], event["elevation"]) for event in mist}
            == {(x, 54, 1) for x in range(9, 17)}
            and all(ocean_surfable(ferry, x, 53) for x in range(9, 17)),
            "Newmoon: the mist must cover the channel and turn the player back onto surfable water")

    reach = set()
    for area, seed, landmarks in ((farwater, (0, 2), {(0, 51), (11, 58), (16, 63)}),
                                   (newmoon, (35, 0), {(16, 33), (16, 12)}),
                                   (rig, (16, 0), {(16, 29), (16, 14)})):
        reached = flood({seed}, lambda tile: ocean_neighbors(area, set(), tile))
        require(landmarks <= reached, f"{area.name}: missing route between entry, landing and destination")
        reach.update((area.id, x, y) for x, y in reached)
    trainers = [event for event in farwater.objects if event["trainer_type"] == "TRAINER_TYPE_NORMAL"]
    require(4 <= len(trainers) <= 6, "Farwater: expected four to six swimmers in the open lane")
    for event in farwater.objects:
        if event in trainers:
            require(5 <= event["x"] <= 20 and ocean_surfable(farwater, event["x"], event["y"])
                    and trainer_sight_tiles(farwater, event["script"], "0", surf=True) <= reach,
                    f"Farwater: unreachable swimmer or sight line {event['script']}")
        else:
            require(interaction_position_reachable(farwater, event, reach),
                    f"Farwater: unreachable interaction {event['script']}")
    for event in rig.objects:
        if event["trainer_type"] == "TRAINER_TYPE_NORMAL":
            require(trainer_sight_tiles(rig, event["script"], "0") <= reach,
                    f"Salvage rig: unreachable crew sight line {event['script']}")
        elif event["script"] != "0":
            require(interaction_position_reachable(rig, event, reach),
                    f"Salvage rig: unreachable interaction {event['script']}")
    print("Postgame coast: six stable map IDs, four reciprocal seams, and reachable piers and landmarks.")
    return reach


def validate_regi_chambers(maps, parent_reach):
    reach = set()
    for (parent_id, x, y), (chamber_id, slot, layout) in REGI_PARENT_DOORS.items():
        parent, chamber = maps[parent_id], maps[chamber_id]
        require(slot == len(parent.warps) - 1, f"{parent.name}: Regi door must follow the existing warp slots")
        entrance = parent.warps[slot]
        require((entrance["x"], entrance["y"]) == (x, y)
                and entrance["dest_map"] == chamber.id and entrance["dest_warp_id"] == "0"
                and not parent.walkable(x, y) and (parent.id, x, y + 1) in parent_reach,
                f"{parent.name}: expected a sealed door with an accessible approach")
        expected = [((8, 29), parent.id, str(slot)), ((8, 20), chamber.id, "2"), ((8, 11), chamber.id, "1")]
        require(chamber.data["layout"] == layout and (chamber.width, chamber.height) == (17, 33)
                and not chamber.connections
                and [(cell, w["dest_map"], w["dest_warp_id"]) for cell, w in chamber.warp_tiles.items()] == expected
                and chamber.behavior(8, 20) == 0x60,
                f"{chamber.name}: wrong native layout, return warp or inner passage")
        lower, upper = (floor_reach(chamber, start) for start in ((8, 28), (8, 10)))
        require({(8, 20), (8, 29)} <= lower and {(8, 8), (8, 11)} <= upper and not lower & upper,
                f"{chamber.name}: one of the chamber halls has no safe return")
        reach.update((chamber.id, a, b) for a, b in lower | upper)
    print("Regi chambers: three sealed parent doors, native inner passages and reciprocal exits.")
    return reach


def validate_hush_trench(crown, trench, glacier_reach):

    def crown_neighbors(tile):
        x, y = tile
        return ((x + dx, y + dy) for dx, dy in DIRECTIONS.values() if ocean_surfable(crown, x + dx, y + dy))

    crown_sea = {water for map_id, x, y in glacier_reach if map_id == crown.id and crown.elevation(x, y) == 3
                 for water in crown_neighbors((x, y)) if crown.behavior(*water) in SURF_ENCOUNTER_BEHAVIORS}
    crown_water = flood(crown_sea, crown_neighbors)
    require(crown.connections and crown.connections[0] == {"map": trench.id, "direction": "down", "offset": 30}
            and trench.connections == [{"map": crown.id, "direction": "up", "offset": -30}],
            "Hush Trench: Crown must be the only connection and the trench Crown's first connection")
    seam = {(x, 0) for x in range(trench.width)
            if ocean_surfable(trench, x, 0) and (x + 30, crown.height - 1) in crown_water}
    require(seam == {(x, 0) for x in range(2, 30)}, "Hush Trench: wrong Crown Surf seam")
    fieldmap = (ENGINE / "src/fieldmap.c").read_text()
    require(re.search(r"static bool32 IsConnectionOpen\([^)]*\)[^}]*"
                      r"if \(connection->mapGroup == MAP_GROUP\(MAP_MERIDIAN_HUSH_TRENCH\)"
                      r"\s*&& connection->mapNum == MAP_NUM\(MAP_MERIDIAN_HUSH_TRENCH\)\)"
                      r"\s*return FlagGet\(FLAG_MERIDIAN_TRENCH_CLEARANCE\);", fieldmap),
            "Hush Trench: the engine must close incoming connections until Iona's clearance")
    patrol = [e for e in crown.data["coord_events"] if e["script"] == "MeridianCrownLanding_TrenchPatrol"]
    require({(e["x"], e["y"], e["elevation"], e["var"], e["var_value"]) for e in patrol}
            == {(x + 30, crown.height - 1, 1, "FLAG_MERIDIAN_TRENCH_CLEARANCE", "0") for x, _ in seam},
            "Hush Trench: every Crown seam approach needs the pre-clearance patrol trigger")

    blocked = {(obj["x"], obj["y"]) for obj in trench.objects}

    def neighbors(tile):
        return ocean_neighbors(trench, blocked, tile)

    reached = flood(seam, neighbors)
    exits = {(x, y) for x, y in reached if x in (0, trench.width - 1) or y in (0, trench.height - 1)}
    require(exits == seam and [(event["x"], event["y"], event["dest_map"], event["dest_warp_id"])
                              for event in trench.warps if event["dest_map"] not in OLD_PAIR_MAPS]
            == [(18, 72, DROWNED_GAUGE_1F, "0")],
            "Hush Trench: unexpected edge or station warp")
    reverse = {tile: [] for tile in reached}
    for tile in reached:
        for dest in neighbors(tile):
            reverse[dest].append(tile)
    require(flood(seam, reverse.__getitem__) == reached, "Hush Trench: a reachable cell has no path back to Crown")
    require((18, 73) in reached and not trench.walkable(18, 72), "Hush Trench: wrong shutter access")
    reachable = {(trench.id, x, y) for x, y in reached}
    for event in trench.objects + trench.data["bg_events"]:
        require(interaction_position_reachable(trench, event, reachable),
                f"Hush Trench: unreachable event {event.get('script', event.get('item'))}")
    print(f"Hush Trench after Iona's clearance: {len(reached)} reachable cells and {len(seam)} reciprocal Crown seam cells.")
    return reachable


def validate_old_pair(maps, existing_reach):
    reached = set()
    for (parent_id, x, y), (cave_id, flag, top, door) in OLD_PAIR_ENTRANCES.items():
        parent, cave = maps[parent_id], maps[cave_id]
        require((parent_id, x, y + 1) in existing_reach and not parent.walkable(x, y)
                and parent.behavior(x, y) not in WARP_BEHAVIORS
                and parent.metatile_behavior(door) == 0x60 and parent.elevation(x, y) == 0,
                f"{parent.name}: Old Pair mouth must be closed until its load overlay and have an accessible apron")
        require(re.search(rf"MAP_SCRIPT_ON_LOAD\s*\{{\s*if \(flag\({flag}\)\)\s*\{{\s*"
                          rf"setmetatile\({x}, {y - 1}, 0x{top:03X}, TRUE\)\s*"
                          rf"setmetatile\({x}, {y}, 0x{door:03X}, FALSE\)",
                          map_script(parent)),
                f"{parent.name}: missing flag-guarded Old Pair entrance overlay")
        entrance = parent.warp_tiles[(x, y)]
        require(entrance["elevation"] == 0 and entrance["dest_map"] == cave_id and entrance["dest_warp_id"] == "0",
                f"{parent.name}: wrong Old Pair entrance warp")
        require(len(cave.warps) == 1 and not cave.connections, f"{cave.name}: expected one exit")
        exit_warp = cave.warps[0]
        require(cave.behavior(exit_warp["x"], exit_warp["y"]) == 0x65 and (
                exit_warp["dest_map"], exit_warp["dest_warp_id"]) == (parent_id, str(parent.warps.index(entrance))),
                f"{cave.name}: exit must be a reciprocal south-arrow warp")
        obj, *orb = cave.objects
        require(len(orb) <= 1 and all(o["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL" and (o["x"], o["y"]) != (9, 12)
                                      and o["flag"].startswith("FLAG_ITEM_MERIDIAN_") and o["flag"].endswith("_ORB")
                                      for o in orb),
                f"{cave.name}: only the postgame Orb ball may join the encounter")
        trigger, = cave.data["coord_events"]
        require((obj["x"], obj["y"], obj["elevation"]) == (9, 8, 1)
                and (trigger["x"], trigger["y"], trigger["elevation"]) == (9, 12, 3)
                and trigger["var"] == "VAR_TEMP_1" and trigger["var_value"] == "1"
                and obj["script"] == trigger["script"],
                f"{cave.name}: wrong stationary encounter or beach trigger")
        cave_reach = walk(maps, warp_landing(maps, entrance), set(), external_maps={parent_id})
        require((cave_id, 9, 12) in cave_reach, f"{cave.name}: encounter trigger is unreachable")
        reached |= cave_reach
    print("Old Pair: two closed approaches, reciprocal cave exits and reachable encounter triggers.")
    return reached


def validate_victory_strait(crown, trench, strait, groups, registry):
    seam = (35, 0)
    require(groups[111] == strait.name and registry[897]["id"] == strait.data["layout"],
            "Victory Strait: map 111 or layout 898 moved")
    require(crown.connections[:2] == [{"map": trench.id, "direction": "down", "offset": 30},
                                      {"map": strait.id, "direction": "down", "offset": -11}]
            and strait.connections == [{"map": crown.id, "direction": "up", "offset": 11}],
            "Victory Strait: wrong reciprocal seam or Crown connection order")
    require({(x, 0) for x in range(strait.width) if not ((strait.blocks[x] >> 10) & 3)} == {seam}
            and ocean_surfable(strait, *seam) and ocean_surfable(crown, 24, crown.height - 1),
            "Victory Strait: the reef needs a single surfable seam cell on both sides")
    boat = next(obj for obj in crown.objects if obj["local_id"] == "LOCALID_MERIDIAN_CROWN_PATROL_BOAT")
    require((boat["x"], boat["y"], boat["elevation"], boat["flag"])
            == (24, 43, 1, "FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN"),
            "Victory Strait: the Crown patrol boat must guard the lane until shutdown")

    door, approach = (19, 73), (19, 74)
    flyover = next(obj for obj in strait.objects if obj["local_id"] == "LOCALID_MERIDIAN_STRAIT_RAYQUAZA")
    require(flyover["flag"] == "FLAG_TEMP_1", "Victory Strait: the flyover actor must be hidden during traversal")
    blocked = {(obj["x"], obj["y"]) for obj in strait.objects if obj != flyover}

    def neighbors(tile):
        return ocean_neighbors(strait, blocked, tile)

    reached = flood({seam}, neighbors)
    edges = {(x, y) for x, y in reached if x in (0, strait.width - 1) or y in (0, strait.height - 1)}
    require(edges == {seam} and list(strait.warp_tiles) == [door] and approach in reached,
            "Victory Strait: unexpected edge, warp, or inaccessible cave approach")
    triggers = strait.data["coord_events"]
    arrival_row = {(x, 56) for x in range(strait.width) if ocean_surfable(strait, x, 56)}
    require(len(triggers) == len(arrival_row) and {(event["x"], event["y"]) for event in triggers} == arrival_row
            and all(event["type"] == "trigger" and event["elevation"] == strait.elevation(event["x"], event["y"])
                    and event["var"] == "FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN" and event["var_value"] == "1"
                    and event["script"] == "MeridianVictoryStrait_RayquazaArrival" for event in triggers),
            "Victory Strait: cover every Surf cell on row 56 with the post-shutdown flyover trigger")
    require(approach not in flood({seam}, lambda tile: ocean_neighbors(strait, blocked | arrival_row, tile)),
            "Victory Strait: the cave approach bypasses the arrival row")
    reverse = {tile: [] for tile in reached}
    for tile in reached:
        for dest in neighbors(tile):
            reverse[dest].append(tile)
    require(flood({seam}, reverse.__getitem__) == reached,
            "Victory Strait: a reachable cell has no path back to Crown")

    currents = {(x, y) for x, y in reached if strait.behavior(x, y) in SURF_CURRENTS}
    require(currents and all(strait.behavior(x, y) == 0x53 and ocean_surfable(strait, x, y + 1)
                             and (x, y + 1) not in blocked for x, y in currents),
            "Victory Strait: every current must push south into current or open water")
    for name in ("Eda", "Tavis", "Merrit", "Naia"):
        sight = {(x, y) for _, x, y in trainer_sight_tiles(strait, f"MeridianVictoryStrait_{name}", "0", surf=True)}
        require(sight <= reached and sight.isdisjoint(currents),
                f"Victory Strait: {name}'s sight must be accessible and clear of current tiles")
        covered = flood({seam}, lambda tile: ocean_neighbors(strait, blocked | sight, tile))
        require((approach not in covered) == (name == "Eda"),
                f"Victory Strait: {name}'s sight must match the required and optional routes")
    reachable = {(strait.id, x, y) for x, y in reached}
    for event in [obj for obj in strait.objects if obj != flyover] + strait.data["bg_events"]:
        require(interaction_position_reachable(strait, event, reachable),
                f"Victory Strait: unreachable event {event.get('script', event.get('item'))}")
    print(f"Victory Strait: {len(reached)} reachable cells, one Crown seam, and southward currents with a return.")
    return reachable


def floor_reach(area, start, *, surf=False, blocked=(), opened=()):
    """Flood one layout while preserving the travel elevation across bridges."""
    blocked, opened = set(blocked), set(opened)
    queue = deque([(start, area.elevation(*start))])
    seen = set(queue)
    while queue:
        (x, y), elevation = queue.popleft()
        for dx, dy in DIRECTIONS.values():
            target = x + dx, y + dy
            if not area.in_bounds(*target) or target in blocked:
                continue
            ledge = LEDGE_JUMPS.get(area.behavior(*target))
            if ledge:
                if ledge != (dx, dy):
                    continue
                target = target[0] + dx, target[1] + dy
                if not area.in_bounds(*target) or target in blocked:
                    continue
            tx, ty = target
            if target in opened:
                next_elevation = 3
            elif (area.blocks[ty * area.width + tx] >> 10) & 3:
                continue
            else:
                next_elevation = area.elevation(*target)
            if not compatible_elevations(elevation, next_elevation):
                if not surf or {elevation, next_elevation} != {1, 3}:
                    continue
                if next_elevation == 1 and area.behavior(*target) not in SURF_ENCOUNTER_BEHAVIORS:
                    continue
            node = target, elevation if next_elevation == 15 else next_elevation
            if node not in seen:
                seen.add(node)
                queue.append(node)
    return {tile for tile, _ in seen}


def validate_victory_road(maps, groups, registry):
    first, ledge, upper, gate = (maps[map_id] for map_id in VICTORY_ROAD_MAPS)
    route = (first, ledge, upper, gate)
    require(groups[112:116] == [area.name for area in route]
            and [entry["id"] for entry in registry[898:902]] == [area.data["layout"] for area in route],
            "Victory Road: a map or layout ID moved")
    depths = maps[VICTORY_ROAD_DEPTHS]
    require(groups[177] == depths.name and registry[945]["id"] == depths.data["layout"],
            "Victory Road Depths: its map or layout ID moved")
    summit = maps[CLOUDBREAK_SUMMIT]
    require(groups[178] == summit.name and registry[946]["id"] == summit.data["layout"],
            "Cloudbreak Summit: its map or layout ID moved")
    cases = (
        (maps[VICTORY_STRAIT], [(19, 73, 3, first.id, "0")]),
        (first, [(13, 34, 3, VICTORY_STRAIT, "0"), (16, 3, 4, depths.id, "0")]),
        (depths, [(10, 34, 3, first.id, "1"), (28, 1, 4, ledge.id, "0")]),
        (ledge, [(11, 30, 3, depths.id, "1"), (24, 10, 3, upper.id, "0"), (6, 4, 3, summit.id, "0")]),
        (summit, [(11, 19, 3, ledge.id, "2")]),
        (upper, [(8, 27, 3, ledge.id, "1"), (31, 1, 4, gate.id, "0")]),
        (gate, [(8, 31, 0, upper.id, "1"), (15, 5, 0, LEAGUE_MAPS[0], "0")]),
    )
    for area, expected in cases:
        require([(event["x"], event["y"], event["elevation"], event["dest_map"], event["dest_warp_id"])
                 for event in area.warps] == expected, f"{area.name}: Victory Road warp slots changed")

    all_tiles = set()
    for area, start, goal, required, optional in (
        (first, (13, 34), (16, 4), ("Bram", "Iris"), ("Marl",)),
        (depths, (10, 34), (28, 2), (), ("Darien", "Osric", "Kane", "Vesper", "DoubleA", "DoubleB", "Halvard")),
        (ledge, (11, 31), (24, 11), (), ("Nell",)),
        (upper, (8, 27), (31, 2), ("Garran",), ("Vera",)),
        (gate, (8, 32), (15, 6), (), ()),
        (summit, (11, 19), (11, 9), (), ()),
    ):
        require(not area.connections and not area.data["requires_flash"],
                f"{area.name}: Victory Road uses only warps and needs no Flash")
        blocked = {(obj["x"], obj["y"]) for obj in area.objects if obj["flag"] == "0"}
        reached = floor_reach(area, start, blocked=blocked)
        require(goal in reached and start in floor_reach(area, goal, blocked=blocked),
                f"{area.name}: the main climb needs a walkable path in both directions")
        for label in required + optional:
            script = f"{area.name}_{label}"
            sight = {(x, y) for _, x, y in trainer_sight_tiles(area, script, "0")}
            require(sight <= reached and (goal not in floor_reach(area, start, blocked=blocked | sight))
                    == (label in required), f"{area.name}: {label}'s sight doesn't match the route")
        if area is depths:
            pair = set()
            for label in ("DoubleA", "DoubleB"):
                pair |= {(x, y) for _, x, y in trainer_sight_tiles(area, f"{area.name}_{label}", "0")}
            require(goal not in floor_reach(area, start, blocked=blocked | pair),
                    "Victory Road Depths: the shore double must hold the south shore together")
            water = floor_reach(area, start, blocked=blocked, surf=True)
            require({(x, y) for _, x, y in trainer_sight_tiles(area, f"{area.name}_Nerissa", "0", surf=True)} <= water,
                    "Victory Road Depths: Nerissa's sight must stay on reachable water")
        if area is gate:
            for script, cells, gate_state in (
                ("FinnApproach", {(11, y) for y in (32, 33, 34)}, "VAR_MERIDIAN_VR_FINN_STATE"),
                ("BadgeCheck", {(x, 25) for x in (14, 15, 16)}, "FLAG_TEMP_2"),
            ):
                events = [event for event in gate.data["coord_events"]
                          if event["script"] == f"MeridianLeagueGate_{script}"]
                require(len(events) == len(cells) and {(event["x"], event["y"]) for event in events} == cells
                        and all(event["elevation"] == 7 and event["var"] == gate_state
                                and event["var_value"] == "0" for event in events)
                        and cells <= reached and goal not in floor_reach(gate, start, blocked=blocked | cells),
                        f"League Gate: {script} must cover the whole choke")
        reached |= floor_reach(area, start, blocked=blocked, surf=True)
        all_tiles.update((area.id, x, y) for x, y in reached)
    print("Victory Road: five registered maps plus Cloudbreak Summit, reciprocal warps, optional Surf, three required trainer lanes and the Depths shore double.")
    return all_tiles


def validate_league(maps, groups):
    league = [maps[map_id] for map_id in LEAGUE_MAPS]
    require(groups[116:128] == [area.name for area in league], "Meridian League map IDs moved")
    layouts = (
        "POKEMON_LEAGUE_1F", "SHORT_HALL", "PHOEBES_ROOM", "SHORT_HALL",
        "SIDNEYS_ROOM", "SHORT_HALL", "DRAKES_ROOM", "SHORT_HALL", "GLACIAS_ROOM",
        "HALL4", "CHAMPIONS_ROOM", "HALL_OF_FAME",
    )
    require([area.data["layout"] for area in league] == ["LAYOUT_EVER_GRANDE_CITY_" + name for name in layouts],
            "Meridian League must use the existing room and hall layouts in order")
    lobby = league[0]
    lobby_warps = [(9, 11, LEAGUE_GATE, "1"), (10, 11, LEAGUE_GATE, "1"),
                   (9, 1, LEAGUE_MAPS[1], "0"), (10, 1, LEAGUE_MAPS[1], "0")]
    require([(w["x"], w["y"], w["dest_map"], w["dest_warp_id"]) for w in lobby.warps] == lobby_warps,
            "League Lobby: unexpected door or escalator warp")
    gates = {(9, 3), (10, 3)}
    require({(e["x"], e["y"]) for e in lobby.data["coord_events"]
             if e["var"] == "FLAG_ENTERED_ELITE_FOUR" and e["var_value"] == "0"} == gates,
            "League Lobby: the guards must cover both entry lanes")
    require(not ({(9, 1), (10, 1)} & floor_reach(lobby, (9, 11), blocked={(9, 2), (10, 2)})),
            "League Lobby: the guards can be bypassed")

    accessible = set()
    for index, area in enumerate(league):
        require(not area.connections and area.data["map_type"] == "MAP_TYPE_INDOOR"
                and not area.data["allow_escaping"], f"{area.name}: the League uses indoor doors only")
        if index:
            last_room = index == len(league) - 1
            expected = [(LEAGUE_MAPS[index - 1], "2" if index == 1 else "1")]
            if not last_room:
                expected.append((LEAGUE_MAPS[index + 1], "0"))
            require([(w["dest_map"], w["dest_warp_id"]) for w in area.warps] == expected
                    and area.warps[0]["elevation"] == RESERVED_WARP_ELEVATION,
                    f"{area.name}: unexpected routing out of the League")
        entry = area.warps[0]
        start = (entry["x"], entry["y"])
        occupied = {(obj["x"], obj["y"]) for obj in area.objects}
        reached = floor_reach(area, start, blocked=occupied)
        require(all(warp_access_position(area, w["x"], w["y"]) in reached for w in area.warps),
                f"{area.name}: a League room entrance or exit is inaccessible")
        accessible.update((area.id, x, y) for x, y in reached)
    print("League: twelve ordered native layouts, gated lobby, and a single route through all five battles.")
    return accessible


def validate_drowned_gauge(maps, layouts, groups, registry):
    hall, flooded, transmitter = (maps[key] for key in (DROWNED_GAUGE_1F, DROWNED_GAUGE_B1F, DROWNED_GAUGE_B2F))
    drained_id = "LAYOUT_MERIDIAN_DROWNED_GAUGE_B1F_DRAINED"
    drained = Map(GAME / "data/maps" / flooded.name / "map.json", layouts, drained_id)
    require(groups[108:111] == [hall.name, flooded.name, transmitter.name]
            and [entry["id"] for entry in registry[893:897]]
            == [hall.data["layout"], flooded.data["layout"], transmitter.data["layout"], drained_id],
            "Drowned Gauge: station map or layout IDs moved")
    ladder_a, ladder_b, door = (6, 10), (20, 11), (30, 25)
    for area, expected in (
        (hall, [((3, 1), TRENCH_STATION_DOOR[0], "0"), ((15, 1), flooded.id, "0"),
                ((20, 1), flooded.id, "1"), ((16, 7), transmitter.id, "1")]),
        (flooded, [(ladder_a, hall.id, "1"), (ladder_b, hall.id, "2"), (door, transmitter.id, "0")]),
        (transmitter, [((2, 1), flooded.id, "2"), ((20, 9), hall.id, "3")]),
    ):
        require([(tile, event["dest_map"], event["dest_warp_id"]) for tile, event in area.warp_tiles.items()] == expected,
                f"{area.name}: station warp slots changed")
    require(all(area.walkable(*tile) and area.behavior(*tile) == 0x61
                for area in (flooded, drained) for tile in (ladder_a, ladder_b))
            and flooded.behavior(*door) in SURF_ENCOUNTER_BEHAVIORS
            and drained.walkable(*door) and drained.behavior(*door) in WARP_BEHAVIORS,
            "Drowned Gauge: ladders must work in both states, and the lower door only when drained")
    flood_west, flood_east = (floor_reach(flooded, tile, surf=True) for tile in (ladder_a, ladder_b))
    dry_west, dry_east = (floor_reach(drained, tile) for tile in (ladder_a, ladder_b))
    require(ladder_b in flood_west and ladder_a in flood_east and ladder_b not in floor_reach(flooded, ladder_a)
            and door in flood_east and ladder_b not in dry_west and door not in dry_west and door in dry_east,
            "Drowned Gauge: the wells must require Surf west to east, then a drained approach to the lower door")

    west = floor_reach(hall, (3, 2))
    east = floor_reach(hall, (20, 2))
    lower = floor_reach(transmitter, (2, 2))
    require(not west & east and (16, 7) not in east
            and {(15, 1), (11, 2), (12, 2)} <= west and {(23, 2), (24, 2)} <= east,
            "Drowned Gauge: the two 1F halls must stay separate and reach both pumps")
    vane = next(obj for obj in transmitter.objects if obj["local_id"] == "LOCALID_MERIDIAN_DROWNED_GAUGE_VANE")
    vane_triggers = {(event["x"], event["y"]) for event in transmitter.data["coord_events"]
                     if event["script"] == "MeridianDrownedGaugeB2F_VaneApproach"}
    panel_approaches = {(14, 4), (15, 4)}
    require(vane["flag"] == "FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN" and panel_approaches <= lower
            and not panel_approaches & floor_reach(transmitter, (2, 2),
                                                     blocked=vane_triggers | {(vane["x"], vane["y"])}),
            "Drowned Gauge: both approaches to the transmitter must pass Vane's scene")
    for area, start, reach, stair, x, y in (
        (hall, (3, 2), west, (16, 7), 15, 10),
        (transmitter, (2, 2), lower, (20, 9), 19, 12),
    ):
        shutter = {(x + dx, y + dy) for dx in (0, 1) for dy in (0, 1)}
        require(stair not in reach and stair in floor_reach(area, start, opened=shutter),
                f"{area.name}: reaching the return stair must require the shutdown")

    for area, start, goal, name, mandatory in (
        (hall, (3, 2), (15, 1), "Lenn", True),
        (hall, (3, 2), (15, 1), "Nera", False),
        (drained, ladder_b, door, "Tarn", True),
        (drained, ladder_b, door, "Pella", False),
        (drained, ladder_b, door, "Carys", False),
        (transmitter, (2, 2), (14, 4), "Iven", False),
    ):
        script = area.name + "_" + name
        obj = next(obj for obj in area.objects if obj["script"] == script)
        blocked = {(x, y) for _, x, y in trainer_sight_tiles(area, script, "0")} | {(obj["x"], obj["y"])}
        require((goal not in floor_reach(area, start, blocked=blocked)) == mandatory,
                f"{area.name}: required and optional crew routes must match the floor plan for {name}")

    reachable = {(area.id, x, y) for area, coords in ((hall, west | east), (flooded, flood_west | dry_east),
                                                    (transmitter, lower)) for x, y in coords}
    for area in (hall, drained, transmitter):
        for event in area.objects + area.data["bg_events"]:
            require(interaction_position_reachable(area, event, reachable),
                    f"{area.name}: station event is unreachable: {event.get('script', event.get('item'))}")
    print("Drowned Gauge: reciprocal floor warps, two wells states, crew paths and both shutter gates.")
    return reachable


def validate_dex(source_maps, badge_stages):
    header = (GAME / "include/constants/meridian_dex.h").read_text()
    order = re.findall(r"^\s+F\(([A-Z0-9_]+)\)", header, re.MULTILINE)
    require(order and len(order) == len(set(order)), "Regional Pokédex is empty or contains duplicates")
    expected = re.search(r"(?m)^#define MERIDIAN_DEX_EXPECTED_COUNT (\d+)$", header)
    require(expected is not None and len(order) == int(expected[1]), "Unexpected regional Pokédex size")
    roster = set(order)

    lab = (GAME / "data/maps/MeridianLab/scripts.pory").read_text()
    starters = re.findall(r"\bgivemon\(SPECIES_([A-Z0-9_]+),\s*5\s*(?=[,)])", lab)
    require(len(starters) == len(set(starters)) == 3 and set(starters) <= roster,
            "Starter choices must be in the regional Pokédex")

    encounters = read_json(ENGINE / "src/data/wild_encounters.json")["wild_encounter_groups"]
    wild = next(group for group in encounters if group["label"] == "gWildMonHeaders")
    fields = {field["type"]: field for field in wild["fields"]}
    weights = fields["land_mons"]["encounter_rates"]
    fishing = fields["fishing_mons"]
    surf_weights = fields["water_mons"]["encounter_rates"]
    five_slots = [25, 25, 25, 20, 5]
    require(weights == [10] * 6 + [9] * 4 + [2] * 2, "Unexpected land encounter weights")
    require(surf_weights == fields["rock_smash_mons"]["encounter_rates"] == five_slots,
            "Unexpected Surf or Rock Smash encounter weights")
    require(fishing["encounter_rates"] == [50, 50, 40, 35, 25] + five_slots,
            "Unexpected fishing encounter weights")
    meridian_ids = {area.id for area in source_maps}
    tables = {}
    fishing_tables = {}
    surf_tables = {}
    for entry in wild["encounters"]:
        if entry["map"] not in meridian_ids:
            continue
        require(set(entry) <= {"map", "base_label", "land_mons", "water_mons", "fishing_mons"},
                f"{entry['map']}: model the new encounter method in the availability report")
        night = entry["base_label"].endswith("_Night")
        if "land_mons" in entry:
            periods = tables.setdefault(entry["map"], {})
            require(night not in periods, f"{entry['map']}: duplicate land encounter period")
            periods[night] = entry["land_mons"]
        if "fishing_mons" in entry:
            fishing_tables.setdefault(entry["map"], {})[night] = entry["fishing_mons"]
        if "water_mons" in entry:
            periods = surf_tables.setdefault(entry["map"], {})
            require(night not in periods, f"{entry['map']}: duplicate Surf encounter period")
            periods[night] = entry["water_mons"]

    sources = {area.name: area for area in source_maps}
    trader = sources["MeridianBreakwaterCottage"]
    require(order[183:186] == ["CHARMANDER", "CHARMELEON", "CHARIZARD"],
            "Chartard's evolutionary line must retain regional numbers 184–186")
    require(any(obj["script"] == "MeridianBreakwaterCottage_ChartardTrade" for obj in trader.objects)
            and any(count == 0 and interaction_reachable(trader, "MeridianBreakwaterCottage_ChartardTrade", tiles)
                    for count, tiles in badge_stages),
            "The Chartard trade must be reachable before the Shoal Badge")
    for rod, (name, script, stage) in ROD_GIFTS.items():
        require(f"giveitem(ITEM_{rod.upper()})" in map_script(sources[name]),
                f"{name}: missing {rod} gift")
        require(any(count == stage and interaction_reachable(sources[name], script, tiles)
                    for count, tiles in badge_stages), f"{name}: inaccessible {rod} gift")
    print(f"Regional Pokédex: {len(order)} ordered entries. Starter choice: {', '.join(starters)}.")
    reachable_tables = []
    for area in source_maps:
        if area.id in NO_WILD_ENCOUNTERS:
            require(area.id not in tables and area.id not in fishing_tables and area.id not in surf_tables,
                    f"{area.name}: this interior must have no wild encounters")
            continue
        encounter_tiles = {
            (area.id, x, y)
            for y in range(area.height)
            for x in range(area.width)
            if area.walkable(x, y) and area.land_encounter(x, y)
        }
        require(bool(encounter_tiles) == (area.id in tables),
                f"{area.name}: encounter tiles and land table disagree")
        if not encounter_tiles:
            continue
        first_badge_count = next((badges for badges, tiles in badge_stages if encounter_tiles & tiles), None)
        require(first_badge_count is not None, f"{area.name}: no reachable land encounter tile")
        periods = tables[area.id]
        require(False in periods, f"{area.name}: land encounters need a daytime fallback")
        for night, table in periods.items():
            require(1 <= table["encounter_rate"] <= 100, f"{area.name}: invalid land encounter rate")
            slots = table["mons"]
            require(len(slots) == len(weights), f"{area.name}: incorrect land encounter slot count")
            rates = Counter()
            for slot, weight in zip(slots, weights):
                species = slot["species"].removeprefix("SPECIES_")
                require(dex_entry(species) in roster, f"{area.name}: {species} absent from regional Pokédex")
                require(1 <= slot["min_level"] <= slot["max_level"] <= 100, f"{area.name}: invalid encounter level")
                rates[species] += weight
            require(max(rates.values()) <= 25, f"{area.name}: land species exceeds 25%")
            period = ("night" if night else "day") if len(periods) > 1 else ""
            method = "Pass Tunnel" if area.id == "MAP_MERIDIAN_PASS_TUNNEL" else SAFARI_HABITATS.get(area.id, period)
            if area.id == SAFARI_SCRUB:
                require(rates["GIBLE"] == 2, "Ridge Scrub: Gible must occupy one rare land slot")
            reachable_tables.append((area.data["region_map_section"], first_badge_count, slots, weights, method))
            levels = f"Lv. {min(slot['min_level'] for slot in slots)}–{max(slot['max_level'] for slot in slots)}"
            summary = ", ".join(f"{species} {rate}%" for species, rate in rates.most_common())
            print(f"{area.name} ({period + ', ' if period else ''}{levels}): {summary}")
    catchable_before_badge = {
        dex_entry(slot["species"].removeprefix("SPECIES_"))
        for _, badges, slots, _, _ in reachable_tables if badges == 0
        for slot in slots
    }
    require({"MAKUHITA", "SHELLOS", "WOOPER"} <= catchable_before_badge,
            "Missing a pre-badge Rock-type counter")
    print(f"Available before badge 1 on land: {len(catchable_before_badge)} wild species, plus the starter choice.")
    hm_stage = 5
    surf_stages = {}
    surf_fishing_stages = {}
    if surf_tables:
        arena = sources["MeridianWrackfordGymArena"]
        renn = "MeridianWrackfordGym_Renn"
        script = map_script(arena)
        require(re.search(r"script\(local\) MeridianWrackfordGym_GiveSurf \{[^}]*"
                          r"giveitem\(ITEM_HM_SURF\)\s+if \(var\(VAR_RESULT\) == TRUE\) \{\s+"
                          r"setflag\(FLAG_MERIDIAN_SURF_RECEIVED\)", script),
                "Renn must set the Surf authorization flag after giving HM03")
        dialogue = script.split(f"script {renn} {{", 1)[-1].split("\n}", 1)[0]
        require(next((badges for badges, reach in badge_stages if interaction_reachable(arena, renn, reach)), None)
                in (hm_stage - 1, hm_stage) and re.search(rf"setflag\({DOCK_BADGE}\).*?"
                    r"if \(!flag\(FLAG_MERIDIAN_SURF_RECEIVED\)\) \{\s*call\(MeridianWrackfordGym_GiveSurf\)",
                    dialogue, re.S),
                "Renn must give HM03 when awarding the Dock Badge")
        chart_house = sources["MeridianCrownLandingChartHouse"]
        require("setflag(FLAG_MERIDIAN_TRENCH_CLEARANCE)" in map_script(chart_house)
                and "ITEM_HM_SURF" not in map_script(chart_house), "Iona must grant trench clearance")
    if surf_tables or fishing_tables:
        maps = {area.id: area for area in source_maps}
        for badges, reach in badge_stages:
            if badges < hm_stage:
                continue
            for map_id, x, y in surf_tiles_from_shores(source_maps, reach, badges, trench_clearance=badges >= 8):
                area = maps[map_id]
                if area.behavior(x, y) in SURF_ENCOUNTER_BEHAVIORS:
                    surf_stages.setdefault(map_id, badges)
                if any(ocean_surfable(area, x + dx, y + dy) and area.behavior(x + dx, y + dy) in FISHABLE_BEHAVIORS
                       for dx, dy in DIRECTIONS.values()):
                    surf_fishing_stages.setdefault(map_id, badges)
    for area in source_maps:
        periods = surf_tables.get(area.id)
        if periods is None:
            continue
        stage = surf_stages.get(area.id)
        require(stage is not None, f"{area.name}: no reachable Surf encounter approach")
        require(False in periods, f"{area.name}: Surf needs a daytime fallback")
        for night, table in periods.items():
            slots = table["mons"]
            require(table["encounter_rate"] == 4 and len(slots) == len(surf_weights),
                    f"{area.name}: invalid Surf table")
            rates = Counter()
            for slot, weight in zip(slots, surf_weights):
                require(dex_entry(slot["species"].removeprefix("SPECIES_")) in roster
                        and 1 <= slot["min_level"] <= slot["max_level"] <= 100,
                        f"{area.name}: invalid Surf slot {slot}")
                rates[slot["species"]] += weight
            require(max(rates.values()) <= 25, f"{area.name}: Surf species exceeds 25%")
            label = "Surf, night" if night else "Surf, day" if True in periods else "Surf"
            reachable_tables.append((area.data["region_map_section"], stage, slots, surf_weights, label))
    if surf_tables:
        print(f"Surf after HM03: {len(surf_tables)} reachable encounter tables.")
    for area in source_maps:
        if area.id not in fishing_tables:
            continue
        spots = set(encounter_shores(area, FISHABLE_BEHAVIORS))
        # A cast while Surfing can be earlier than the first legal bank.
        surf_stage = surf_fishing_stages.get(area.id)
        shore_stage = next((badges for badges, tiles in badge_stages if badges == surf_stage or spots & tiles), None)
        require(shore_stage is not None, f"{area.name}: no reachable fishing position")
        period_tables = fishing_tables[area.id]
        require(False in period_tables, f"{area.name}: fishing needs a daytime fallback")
        for night, table in period_tables.items():
            slots = table["mons"]
            require(1 <= table["encounter_rate"] <= 100
                    and len(slots) == len(fishing["encounter_rates"]), f"{area.name}: invalid fishing table")
            for slot in slots:
                require(dex_entry(slot["species"].removeprefix("SPECIES_")) in roster
                        and 1 <= slot["min_level"] <= slot["max_level"] <= 100,
                        f"{area.name}: invalid fishing slot {slot}")
            for rod, indices in fishing["groups"].items():
                rates = [fishing["encounter_rates"][i] for i in indices]
                if area.id == SAFARI_PONDS and rod == "good_rod":
                    # The reserve splits the last Good Rod slot with the last Super Rod slot.
                    rates[-1] -= 5
                    indices = [*indices, fishing["groups"]["super_rod"][-1]]
                    rates.append(5)
                if area.id == SAFARI_PONDS:
                    dratini = sum(rate for i, rate in zip(indices, rates) if slots[i]["species"] == "SPECIES_DRATINI")
                    require(dratini == (0 if rod == "old_rod" else 5), f"Pit Ponds: wrong {rod} Dratini rate")
                require(sum(rates) == 100, f"{rod}: encounter weights must sum to 100")
                species_rates = Counter()
                for i, rate in zip(indices, rates):
                    species_rates[slots[i]["species"]] += rate
                cap = {"old_rod": 50, "good_rod": 40, "super_rod": 25}[rod]
                require(max(species_rates.values()) <= cap, f"{area.name}: {rod} species exceeds {cap}%")
                stage = max(shore_stage, ROD_GIFTS[rod][2])
                label = rod.replace("_", " ").title()
                if True in period_tables:
                    label += ", night" if night else ", day"
                reachable_tables.append((area.data["region_map_section"], stage,
                                            [slots[i] for i in indices], rates, label))
    return order, starters, reachable_tables


def interaction_position_reachable(area, event, reachable, position=None):
    x, y = position if position is not None else (event["x"], event["y"])
    is_object = "local_id" in event
    facing = event.get("player_facing_dir", "BG_EVENT_PLAYER_FACING_ANY")
    elevation = int(event.get("elevation", 0))
    directions = {(0, -1): "NORTH", (0, 1): "SOUTH", (1, 0): "EAST", (-1, 0): "WEST"}
    for (dx, dy), name in directions.items():
        if not is_object and facing not in ("BG_EVENT_PLAYER_FACING_ANY", "BG_EVENT_PLAYER_FACING_" + name):
            continue
        # dx,dy is the direction the player faces towards the event.
        for distance in ((1, 2) if is_object else (1,)):
            px, py = x - dx * distance, y - dy * distance
            if (area.id, px, py) not in reachable or not compatible_elevations(area.elevation(px, py), elevation):
                continue
            if distance == 2 and (not area.in_bounds(x - dx, y - dy) or area.behavior(x - dx, y - dy) != COUNTER):
                continue
            return True
    return False


def interaction_reachable(area, script, reachable):
    event = next(event for event in area.data["bg_events"] + area.objects if event.get("script") == script)
    return interaction_position_reachable(area, event, reachable)


def map_script(area):
    return (GAME / "data/maps" / area.name / "scripts.pory").read_text()


def wrackford_hatch_routes(maps):
    """Read the gated A-button routes separately from the automatic return warps."""
    hull = maps[WRACKFORD_GYM]
    source = map_script(hull)
    signs = {(event["x"], event["y"]): event for event in hull.data["bg_events"]}
    routes = {}
    for (x, y), warp in hull.warp_tiles.items():
        if not wrackford_hatch(hull, x, y):
            continue
        event = signs.get((x, y))
        require(event and event["player_facing_dir"] == "BG_EVENT_PLAYER_FACING_NORTH",
                f"Wrackford hatch ({x}, {y}) needs a north-facing sign script")
        script = re.search(rf"^script {event['script']} {{\n(.*?)^}}", source, re.M | re.S)
        body = script[1] if script else ""
        guard = re.search(r"if \(!(?:flag\((?P<flag>FLAG_\w+)\)|defeated\((?P<trainer>TRAINER_\w+)\))\)", body)
        jump = re.search(r"warpdoor\((MAP_\w+), (\d+), (\d+)\)", body)
        require(guard and jump and "MSGBOX_YESNO" in body and "if (var(VAR_RESULT) == YES)" in body,
                f"Wrackford hatch ({x}, {y}) needs a gate and a confirmed YES/NO warp")
        target, mx, my = destination(maps, warp)
        require((jump[1], int(jump[2]), int(jump[3])) == (target, mx, my),
                f"Wrackford hatch ({x}, {y}) script and entry warp disagree")
        landing = maps[target]
        slot = str(hull.warps.index(warp))
        for mat_x in (mx, mx + 1):
            back = landing.warp_tiles.get((mat_x, my))
            require(back and back["dest_map"] == hull.id and back["dest_warp_id"] == slot
                    and landing.behavior(mat_x, my) == 0x65,
                    f"Wrackford hatch ({x}, {y}) needs two south-arrow mats returning to its own slot")
        routes[hull.id, x, y + 1] = (guard["flag"] or guard["trainer"], warp)
    require(len(routes) == 14 and Counter(guard for guard, _ in routes.values()) == {
        DOCK_BRIDGE: 2,
        **{"TRAINER_MERIDIAN_WRACKFORD_JUNIOR_" + name: count
           for name, count in (("IVA", 2), ("ORLA", 2), ("NERI", 2), ("MARA", 2),
                               ("DAX", 2), ("INEZ", 1), ("BRAM", 1))},
    }, "Wrackford must have two gangway hatches and outgoing hatches for all seven juniors")
    require(re.search(rf"elif \(!flag\({DOCK_LOGS}\)\).*?else {{\s+playse\(SE_PIN\)\s+setflag\({DOCK_BRIDGE}\)",
                      source.split(f"script {hull.name}_Winch {{", 1)[-1].split("\n}", 1)[0], re.S),
            "Wrackford's winch needs the dock logs to open the gangway")
    return routes


class CopperholdRelayHall:
    """Directed walking model with the active beam colour and pressed switch."""

    def __init__(self, area):
        self.area = area
        self.switches = {(event["x"], event["y"]): index
                         for index, event in enumerate(area.data["coord_events"], 1)}
        self.doors = {(event["x"], event["y"]) for event in area.warps[:2]}
        self.objects = {(event["x"], event["y"]) for event in area.objects}
        leader = next(event for event in area.objects if event["script"] == f"{area.name}_Halda")
        adjacent = {(leader["x"] + dx, leader["y"] + dy) for dx, dy in DIRECTIONS.values()}
        self.goals = {point for point in adjacent - self.objects if area.walkable(*point)}
        self.gates = {}
        for i, block in enumerate(area.blocks):
            tile = block & 0x3FF
            point = i % area.width, i // area.width
            if tile in (0x22A, 0x22B, 0x238, 0x239):
                self.gates[point] = int(tile in (0x238, 0x239))
            require(tile not in (0x21A, 0x240, 0x241, 0x248, 0x249),
                    f"{area.name}: unexpected old floor or vertical beam at {point}")
        require(Counter(self.gates.values()) == {0: 8, 1: 8}
                and all(area.walkable(*point) == bool(colour) for point, colour in self.gates.items()),
                f"{area.name}: state A needs eight blocked red and eight open green lower beam tiles")
        source = map_script(area)
        require(len(self.switches) == 6, f"{area.name}: expected six relay switches")
        for index, event in enumerate(area.data["coord_events"], 1):
            x, y = event["x"], event["y"]
            prefix = f"script {event['script']} {{"
            body = source.split(prefix, 1)[-1].split("\n}", 1)[0]
            require(area.blocks[y * area.width + x] == 0x3205 and event["elevation"] == 3
                    and f"setvar(VAR_MERIDIAN_COPPERHOLD_LAST_SWITCH, {index})" in body,
                    f"{area.name}: switch {index} does not match its tile or saved ID")

    def neighbors(self, node):
        x, y, state, last = node
        for dx, dy in DIRECTIONS.values():
            point = x + dx, y + dy
            if point in self.objects:
                continue
            if point in self.gates:
                if self.gates[point] == state:
                    continue
            elif not self.area.walkable(*point):
                continue
            if not compatible_elevations(self.area.elevation(x, y), self.area.elevation(*point)):
                continue
            switch = self.switches.get(point)
            if state != 2 and switch and switch != last:
                yield (*point, 1 - state, switch)
            else:
                yield (*point, state, last)

    def starts(self, state=0):
        return {(*door, state, 0) for door in self.doors}


class HighmoorVanes:
    """Model native gate motion from the pinned engine's actual tables."""

    def __init__(self, area, engine):
        self.area = area
        source = (engine / "src/rotating_gate.c").read_text()

        def table(name):
            return source.split(name, 1)[1].split("=", 1)[1].split("};", 1)[0]

        config = re.findall(r"{\s*(\d+),\s*(\d+),\s*GATE_SHAPE_(\w+),\s*GATE_ORIENTATION_(\d+)\s*}",
                            table("sRotatingGate_HighmoorPuzzleConfig"))
        shapes = re.findall(r"\bGATE_SHAPE_(\w+),", source.split("GATE_ORIENTATION_0", 1)[0])
        arm_indices = {name: i for i, name in enumerate(("NORTH", "EAST", "SOUTH", "WEST"))}
        self.gates = tuple((int(x), int(y), shapes.index(shape), int(angle) // 90)
                           for x, y, shape, angle in config)
        require(0 < len(self.gates) < 12, f"{area.name}: invalid vane count")
        self.initial = tuple(gate[3] for gate in self.gates)
        self.arms = [tuple(int(value) for value in re.findall(r"[01]", row))
                     for row in re.findall(r"{([\s01,]+)}", table("sRotatingGate_ArmLayout"))]
        self.sweep = {turn: tuple((int(x), int(y)) for x, y in re.findall(r"{\s*(-?\d+),\s*(-?\d+)\s*}",
                       table("sRotatingGate_ArmPositions" + label + "Rotation")))
                      for turn, label in ((-1, "AntiClockwise"), (1, "Clockwise"))}
        self.contact = {}
        for direction, compass in zip(("up", "down", "left", "right"), ("North", "South", "West", "East")):
            entries = re.findall(r"GATE_ROT_(?:NONE|A?CW\(GATE_ARM_\w+,\s*[01]\))",
                                 table("sRotatingGate_RotationInfo" + compass))
            require(len(entries) == 16, f"{area.name}: invalid native {compass} gate table")
            for i, entry in enumerate(entries):
                if entry == "GATE_ROT_NONE":
                    continue
                turn, arm, long_arm = re.search(r"_(A?CW)\(GATE_ARM_(\w+),\s*([01])\)", entry).groups()
                self.contact[direction, i % 4 - 2, i // 4 - 2] = (
                    1 if turn == "CW" else -1, arm_indices[arm], int(long_arm)
                )

        self.occupied = {(obj["x"], obj["y"]) for obj in area.objects}
        self.doors = {(warp["x"], warp["y"]) for warp in area.warps[:2]}
        leader = next(obj for obj in area.objects if obj["script"] == f"{area.name}_Corwin")
        facing = leader["movement_type"].removeprefix("MOVEMENT_TYPE_FACE_").lower()
        dx, dy = DIRECTIONS[facing]
        self.goal = leader["x"] + dx, leader["y"] + dy
        self.blocked_sweeps = set()
        for i, (x, y, shape, _) in enumerate(self.gates):
            for orientation in range(4):
                for turn, offsets in self.sweep.items():
                    if any(
                        not area.in_bounds(x + dx, y + dy)
                        or area.blocks[(y + dy) * area.width + x + dx] & 0xC00
                        for arm, present in enumerate(self.arms[shape]) if present
                        for dx, dy in (offsets[(arm + 2 * orientation) % 8],)
                    ):
                        self.blocked_sweeps.add((i, orientation, turn))

    def step(self, node, direction, avoid=()):
        x, y, orientations = node
        dx, dy = DIRECTIONS[direction]
        destination = x + dx, y + dy
        if not self.area.walkable(*destination) or destination in self.occupied or destination in avoid:
            return None, None
        for i, (gx, gy, shape, _) in enumerate(self.gates):
            info = self.contact.get((direction, destination[0] - gx, destination[1] - gy))
            if info:
                turn, arm, long_arm = info
                orientation = orientations[i]
                if self.arms[shape][2 * ((arm - orientation) % 4) + long_arm]:
                    if (i, orientation, turn) in self.blocked_sweeps:
                        return None, i
                    orientations = orientations[:i] + ((orientation + turn) % 4,) + orientations[i + 1:]
                    return (*destination, orientations), i
        return (*destination, orientations), None

    def neighbors(self, node):
        for direction in DIRECTIONS:
            target, _ = self.step(node, direction)
            if target:
                yield target

    def starts(self):
        return {(*door, self.initial) for door in self.doors}

    def path(self, start, goal, avoid=()):
        """Return ordered inputs and resulting states to the first matching goal."""
        previous = {start: None}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if goal(node):
                path = []
                while previous[node]:
                    parent, direction, gate = previous[node]
                    path.append((direction, node, gate))
                    node = parent
                return path[::-1]
            for direction in DIRECTIONS:
                target, gate = self.step(node, direction, avoid)
                if target and target not in previous:
                    previous[target] = (node, direction, gate)
                    queue.append(target)
        return None


def validate_salt_cuts(area):
    """Check both routes while treating undefeated sight tiles as closed."""
    west, east, last = (trainer_sight_tiles(area, f"{area.name}_{name}", "0")
                        for name in ("Ellis", "Nava", "Flint"))
    require(all(len(sight) == 1 for sight in (west, east, last)),
            "Saltbloom Gym: longer sights let the juniors walk into the cuts")
    external = {warp["dest_map"] for warp in area.warps}
    floor = {(area.id, x, y) for y in range(area.height) for x in range(area.width)
             if area.walkable(x, y)}
    floor.difference_update((area.id, obj["x"], obj["y"]) for obj in area.objects)
    gemma = f"{area.name}_Mica"
    for mat in area.warps:
        start = (area.id, mat["x"], mat["y"])

        def reach(blocked=()):
            return walk({area.id: area}, start, set(), blocked_tiles=blocked, external_maps=external)

        reached = reach()
        require(reached == floor, "Saltbloom Gym: a walkable cell cannot reach both mats")
        require(all(interaction_reachable(area, gemma, reach(other)) for other in (west, east)),
                "Saltbloom Gym: each cut must reach Gemma without the other cut's battle")
        require(not any(interaction_reachable(area, gemma, reach(blocked)) for blocked in (west | east, last)),
                "Saltbloom Gym: a route bypasses the side battles or Cole")
        require(not last & reach(west | east),
                "Saltbloom Gym: Cole must wait beyond the side battles")


def coldrun_ice_fields(area, cellar):
    """Verify the layout and script match the native ice callback's save region."""
    tracked = (ENGINE / "src/field_tasks.c").read_text().split(
        "sSootopolisGymIceRowVars[] =", 1
    )[1].split("};", 1)[0]
    tracked = re.findall(r"\b(?:0|VAR_TEMP_[0-9A-F])\b", tracked)
    raw_fields = [
        {(x, y) for y in rows for x in range(area.width) if area.behavior(x, y) == 0x26}
        for rows in (range(17, 20), range(12, 14), range(6, 9))
    ]
    all_ice = {(x, y) for y in range(area.height) for x in range(area.width)
               if area.behavior(x, y) == 0x26}
    require(set().union(*raw_fields) == all_ice and
            all(3 <= x <= 13 and y < len(tracked) and tracked[y] != "0"
                and area.walkable(x, y) and cellar.walkable(x, y) for x, y in all_ice),
            "Coldrun: ice is outside the native tracking region or lacks a walkable cellar landing")
    require(not all_ice.intersection((obj["x"], obj["y"]) for obj in cellar.objects),
            "Coldrun: an ice fall lands on a cellar trainer")
    script = map_script(area)
    count = 1
    for name, field in zip(("FIRST", "SECOND", "THIRD"), raw_fields, strict=True):
        count += len(field)
        require(f"const {name}_STAIRS = {count}\n" in script,
                f"Coldrun: {name.lower()} stair threshold must match the ice count")
        count += 1
        top = min(y for _, y in field)
        require(all(area.behavior(8, y) == 0x47
                    and f"setmetatile(8, {y}, METATILE_SootopolisGym_Stairs, FALSE)" in script
                    for y in (top - 1, top - 2)),
                "Coldrun: both ice stairs must slide south until the stage clears")
    require(f"warphole({cellar.id})" in script
            and "setstepcallback(STEP_CB_SOOTOPOLIS_ICE)" in script
            and "special(SetSootopolisGymCrackedIceMetatiles)" in script,
            "Coldrun: the cracked-ice callback, restore, and cellar fall must be wired")
    return raw_fields


def moved_object(area, local_id):
    move = re.search(rf"setobjectxyperm\({local_id},\s*(\d+),\s*(\d+)\)", map_script(area))
    require(move is not None, f"{area.name}: missing moved position for {local_id}")
    position = tuple(map(int, move.groups()))
    require(area.walkable(*position), f"{area.name}: {local_id} moves to an impassable tile")
    return {(area.id, local_id): position}



def deep_map_warnings(source_maps, maps, states, limit):
    """Advisory static audit. Story snapshots are not a full script interpreter.

    Coordinates are map-local. Dynamic tiles and mobile/conditional objects make
    these candidates for emulator review, not proof of a playability defect.
    """
    findings = {}
    # Native pairs used in Meridian. Report the suspect placement so an
    # intentional variant can be checked against the tileset and emulator.
    required_neighbors = {
        "gTileset_PokemonCenter": {0x25E: (0, 1, 0x266)},
        "gTileset_Shop": {0x233: (1, 0, 0x234), 0x234: (-1, 0, 0x233)},
        "gTileset_Slateport": {0x2DC: (0, -1, 0x2D4)},
    }

    def warn(kind, text):
        findings.setdefault(kind, []).append(text)

    def z(area, x, y):
        return area.elevation(x, y)

    def tile(area, x, y):
        return area.blocks[y * area.width + x] & 0x3FF

    scripts = {area.id: map_script(area) for area in source_maps}
    mutable_tiles = {
        map_id: {(int(x), int(y)) for x, y in re.findall(r"setmetatile\(\s*(\d+)\s*,\s*(\d+)\s*,", script)}
        for map_id, script in scripts.items()
    }
    union = set().union(*(seen for seen, _, _ in states))
    for area in source_maps:
        script = scripts[area.id]
        mutable = mutable_tiles[area.id]
        for x, y in sorted(mutable):
            require(area.in_bounds(x, y), f"{area.name}: scripted tile outside the layout at ({x}, {y})")
        positions = {}
        for local_id, x, y in re.findall(r"setobjectxyperm\(\s*(\w+)\s*,\s*(\d+)\s*,\s*(\d+)", script):
            positions.setdefault(local_id, set()).add((int(x), int(y)))
        # Check each event against a snapshot in which it is actually visible.
        for event in area.objects + area.data["bg_events"]:
            is_object = "local_id" in event
            if is_object and event["script"] == "0x0":
                continue
            candidates = {(event["x"], event["y"])}
            if is_object:
                candidates |= positions.get(event["local_id"], set())
            accessible = False
            for seen, hidden, moved in states:
                if is_object and event["flag"] in hidden:
                    continue
                location = moved.get((area.id, event["local_id"]), (event["x"], event["y"])) if is_object else (event["x"], event["y"])
                if interaction_position_reachable(area, event, seen, location):
                    accessible = True
                    break
            if not accessible:
                label = event.get("local_id", event.get("script") or event.get("item", "background event"))
                extra = " (scripted positions: " + ", ".join(map(str, sorted(candidates))) + ")" if len(candidates) > 1 else ""
                warn("interaction", f"{area.name} ({event['x']}, {event['y']}): {label}{extra}")

        # The native General tree is a fixed four-metatile assembly.
        # Native tree masses use edge variants in the same slots: 0x1D6/0x1D7
        # for exposed top corners, 0x1E4-0x1E7 for a mass's bottom row.
        slots = {(0, 0): (0x1D4, 0x1D6), (1, 0): (0x1D5, 0x1D7),
                 (0, 1): (0x1DC, 0x1E4, 0x1E6), (1, 1): (0x1DD, 0x1E5, 0x1E7)}
        tree = {piece: slot for slot, pieces in slots.items() for piece in pieces}
        tile_pairs = required_neighbors.get(area.secondary_tileset, {})
        for y in range(area.height):
            for x in range(area.width):
                t = tile(area, x, y)
                if (x, y) in mutable:
                    continue
                if t in tile_pairs:
                    dx, dy, neighbor = tile_pairs[t]
                    nx, ny = x + dx, y + dy
                    if not area.in_bounds(nx, ny) or tile(area, nx, ny) != neighbor:
                        warn("assembly joint", f"{area.name} ({x}, {y}): 0x{t:03X} expects 0x{neighbor:03X} at ({nx}, {ny})")
                if area.primary_tileset != "gTileset_General":
                    continue
                if t == 0x1CD and (y == 0 or tile(area, x, y - 1) != 0x1C5):
                    warn("assembly joint", f"{area.name} ({x}, {y}): native Gym door is missing its entrance header")
                if t in (0x1BA, 0x1BB) and area.in_bounds(x, y + 1) and z(area, x, y + 1) == 1:
                    warn("dock edge", f"{area.name} ({x}, {y}): branch piece 0x{t:03X} ends over water")
                if (t == 0x1B9 and area.walkable(x, y) and 1 < area.height - y <= 5
                        and z(area, x, y + 1) == 1 and any(word & 0x3FF != 0x170 for word in area.border)):
                    warn("camera border", f"{area.name} ({x}, {y}): waterfront may expose the non-water map border")
                if t not in tree:
                    continue
                ox, oy = tree[t]
                root = (x - ox, y - oy)
                for (tx, ty), wanted in slots.items():
                    nx, ny = root[0] + tx, root[1] + ty
                    if not area.in_bounds(nx, ny):
                        # A tree may continue past the top or bottom map edge.
                        if 0 <= nx < area.width:
                            continue
                        warn("tree joint", f"{area.name} ({x}, {y}): 0x{t:03X} is cut off at the map edge")
                    elif (nx, ny) not in mutable and tile(area, nx, ny) not in wanted:
                        warn("tree joint", f"{area.name} ({x}, {y}): 0x{t:03X} expects 0x{wanted[0]:03X} at ({nx}, {ny})")
                if (area.blocks[y * area.width + x] >> 10) & 3 != 1:
                    warn("tree collision", f"{area.name} ({x}, {y}): 0x{t:03X} has collision {(area.blocks[y * area.width + x] >> 10) & 3}, expected 1")

        # Geometric components intentionally ignore temporary object blockers.
        stationary_objects = {
            (obj["x"], obj["y"]) for obj in area.objects
            if obj["flag"] == "0" and obj["movement_type"].startswith("MOVEMENT_TYPE_FACE_")
            and obj["local_id"] not in positions
        }
        remaining = {(x, y) for y in range(area.height) for x in range(area.width) if area.walkable(x, y)}
        while remaining:
            start = min(remaining, key=lambda point: (point[1], point[0]))
            component = {start}
            remaining.remove(start)
            queue = deque([start])
            while queue:
                x, y = queue.popleft()
                for dx, dy in DIRECTIONS.values():
                    q = (x + dx, y + dy)
                    if q in remaining and compatible_elevations(z(area, x, y), z(area, *q)):
                        remaining.remove(q)
                        component.add(q)
                        queue.append(q)
            if not component <= stationary_objects and not any((area.id, x, y) in union for x, y in component):
                reason = INTENTIONAL_DISCONNECTED_AREAS.get((area.name, start, len(component)))
                if reason:
                    warn("intentional disconnected component", f"{area.name} {start}: {reason}")
                else:
                    dynamic = bool(component & mutable)
                    warn("disconnected component", f"{area.name} {start}: {len(component)} walkable tiles, no sampled story-state access" + ("; contains scripted tiles" if dynamic else ""))

        # A short, one-tile-wide spur is only suspicious if no event, warp,
        # encounter, map edge, or scripted tile can give it a purpose.
        walkable = {(x, y) for y in range(area.height) for x in range(area.width) if area.walkable(x, y)}
        def neighbors(point):
            x, y = point
            return {(x + dx, y + dy) for dx, dy in DIRECTIONS.values()} & walkable
        event_points = {(e["x"], e["y"]) for e in area.objects + area.data["bg_events"] + area.data["coord_events"] + area.warps}
        for endpoint in sorted(walkable, key=lambda p: (p[1], p[0])):
            if (area.id, *endpoint) not in union or len(neighbors(endpoint)) != 1:
                continue
            path, prev, cur = [], None, endpoint
            while len(path) < 20:
                path.append(cur)
                options = neighbors(cur) - ({prev} if prev else set())
                if len(options) != 1:
                    break
                prev, cur = cur, next(iter(options))
                if len(neighbors(cur)) != 2:
                    break
            if len(path) < 3 or cur in path or len(path) >= 20:
                continue
            vicinity = set(path)
            for point in path:
                vicinity |= {(point[0] + dx, point[1] + dy) for dx, dy in DIRECTIONS.values()}
            if vicinity & event_points or vicinity & mutable or any(area.land_encounter(*p) or p[0] in (0, area.width - 1) or p[1] in (0, area.height - 1) for p in path):
                continue
            warn("possible dead-end", f"{area.name} {endpoint}: {len(path)}-tile spur, no nearby event or land encounter")

        for connection in area.connections:
            target = maps[connection["map"]]
            if area.id > target.id:
                continue
            direction = connection["direction"]
            edges = ([(0, y, -1, y) for y in range(area.height)] if direction == "left" else
                     [(area.width - 1, y, area.width, y) for y in range(area.height)] if direction == "right" else
                     [(x, 0, x, -1) for x in range(area.width)] if direction == "up" else
                     [(x, area.height - 1, x, area.height) for x in range(area.width)])
            for x, y, nx, ny in edges:
                landing = crossing(area, target, connection, nx, ny)
                if landing is None or not target.in_bounds(*landing):
                    continue
                lx, ly = landing
                reverse = next((c for c in target.connections if c["map"] == area.id and c["direction"] == OPPOSITE[direction] and c["offset"] == -connection["offset"]), None)
                back = crossing(target, area, reverse, lx + DIRECTIONS[OPPOSITE[direction]][0], ly + DIRECTIONS[OPPOSITE[direction]][1]) if reverse else None
                if back != (x, y):
                    warn("seam geometry", f"{area.name} ({x}, {y}) to {target.name} ({lx}, {ly}): reverse crossing is {back}")
                if (x, y) in mutable or (lx, ly) in mutable_tiles[target.id]:
                    continue
                if area.walkable(x, y) != target.walkable(lx, ly):
                    warn("seam collision", f"{area.name} ({x}, {y}) to {target.name} ({lx}, {ly}): walkability differs")
                elif area.walkable(x, y) and not compatible_elevations(z(area, x, y), z(target, lx, ly)):
                    warn("seam elevation", f"{area.name} ({x}, {y}) to {target.name} ({lx}, {ly}): elevations {z(area, x, y)}/{z(target, lx, ly)}")
                # Compare only unambiguous material IDs/behaviors, not arbitrary
                # ground graphics, bridge edges, or path-like normal behaviors.
                def material(a, px, py):
                    behavior = a.behavior(px, py)
                    if behavior in (0x10, 0x11, 0x12, 0x15):
                        return "water"
                    if tile(a, px, py) in (0x00D, 0x015):
                        return "vegetation"
                    if behavior == 0x21:
                        return "sand/path"
                    return None
                a, b = material(area, x, y), material(target, lx, ly)
                if a and b and a != b:
                    warn("seam material", f"{area.name} ({x}, {y}) {a} to {target.name} ({lx}, {ly}) {b}")

    print("Deep map QA: advisory static checks; verify candidates in mGBA (dynamic scripts, Z, and one-way terrain may affect results).")
    for kind, entries in sorted(findings.items()):
        print(f"  {kind}: {len(entries)} candidate(s)")
        for entry in entries[:limit]:
            print(f"    {entry}")
        if limit is not None and len(entries) > limit:
            print(f"    ... {len(entries) - limit} more omitted")
    if not findings:
        print("  No candidates found in sampled states.")

# The doubles rematch bank intentionally reclaims these dormant Emerald pickups.
DOUBLE_REMATCH_EMERALD_ITEM_ALIASES = """
FLAG_ITEM_ROUTE_102_POTION
FLAG_ITEM_ROUTE_116_X_SPECIAL
FLAG_ITEM_ROUTE_104_PP_UP
FLAG_ITEM_ROUTE_105_IRON
FLAG_ITEM_ROUTE_106_PROTEIN
FLAG_ITEM_ROUTE_109_PP_UP
FLAG_ITEM_ROUTE_110_RARE_CANDY
FLAG_ITEM_ROUTE_110_DIRE_HIT
FLAG_ITEM_ROUTE_111_TM_SANDSTORM
FLAG_ITEM_ROUTE_111_STARDUST
FLAG_ITEM_ROUTE_111_HP_UP
FLAG_ITEM_ROUTE_112_NUGGET
FLAG_ITEM_ROUTE_113_MAX_ETHER
FLAG_ITEM_ROUTE_113_SUPER_REPEL
FLAG_ITEM_ROUTE_114_RARE_CANDY
FLAG_ITEM_ROUTE_114_PROTEIN
FLAG_ITEM_ROUTE_115_SUPER_POTION
FLAG_ITEM_ROUTE_115_TM_FOCUS_PUNCH
FLAG_ITEM_ROUTE_115_IRON
FLAG_ITEM_ROUTE_116_ETHER
FLAG_ITEM_ROUTE_116_REPEL
FLAG_ITEM_ROUTE_116_HP_UP
FLAG_ITEM_ROUTE_117_GREAT_BALL
FLAG_ITEM_ROUTE_117_REVIVE
FLAG_ITEM_ROUTE_119_SUPER_REPEL
FLAG_ITEM_ROUTE_119_ZINC
FLAG_ITEM_ROUTE_119_ELIXIR_1
FLAG_ITEM_ROUTE_119_LEAF_STONE
FLAG_ITEM_ROUTE_119_RARE_CANDY
FLAG_ITEM_ROUTE_119_HYPER_POTION_1
FLAG_ITEM_ROUTE_120_NUGGET
""".split()


def validate_save_flag_banks(engine, game):
    toolchain = os.environ.get("TOOLCHAIN") or os.environ.get("DEVKITARM")
    local_compilers = sorted((engine.parent / "tools").glob("arm-gnu-toolchain-*/bin/arm-none-eabi-gcc"))
    compiler = (Path(toolchain) / "bin" / "arm-none-eabi-gcc" if toolchain
                else local_compilers[0] if local_compilers else shutil.which("arm-none-eabi-gcc"))
    require(compiler is not None, "ARM GCC is required for the save flag audit")
    objcopy = Path(compiler).with_name("arm-none-eabi-objcopy")
    cc = [compiler, "-DEMERALD", "-I", "include", "-x", "c"]
    bank_symbols = (
        ("TRAINER_FLAGS_START", "TRAINER_FLAGS_END"),
        ("MERIDIAN_TRAINER_FLAGS_START", "MERIDIAN_TRAINER_FLAGS_END"),
        ("MERIDIAN_TRAINER_FLAGS_2_START", "MERIDIAN_TRAINER_FLAGS_2_END"),
        ("MERIDIAN_DOUBLE_REMATCH_FLAGS_START", "MERIDIAN_DOUBLE_REMATCH_FLAGS_END"),
    )
    header = '#include "constants/flags.h"\n'
    try:
        preprocessed = subprocess.run([*cc, "-E", "-dM", "-"], cwd=engine, input=header, text=True,
                                      capture_output=True, check=True).stdout
        definitions = dict(re.findall(r"^#define (FLAG_\w+)[ \t]+([^\n]+)", preprocessed, re.M))
        symbols = sorted(definitions) + [bound for bank in bank_symbols for bound in bank]
        declaration = header + "const unsigned short values[] = {" + ",".join(symbols) + "};\n"
        # Let the pinned compiler expand both aliases and arithmetic.
        with TemporaryDirectory() as scratch:
            obj = Path(scratch) / "flags.o"
            raw = Path(scratch) / "flags.bin"
            subprocess.run([*cc, "-c", "-", "-o", obj], cwd=engine, input=declaration, text=True,
                           capture_output=True, check=True)
            subprocess.run([objcopy, "-O", "binary", "-j", ".rodata", obj, raw],
                           capture_output=True, text=True, check=True)
            values = dict(zip(symbols, struct.unpack(f"<{len(symbols)}H", raw.read_bytes())))
    except subprocess.CalledProcessError as error:
        raise ValueError(f"Could not resolve save flag constants: {error.stderr.strip()}") from error

    banks = [(values[first], values[last]) for first, last in bank_symbols]
    rematch_start, rematch_end = banks[-1]
    allowed = dict(zip(DOUBLE_REMATCH_EMERALD_ITEM_ALIASES, range(rematch_start, rematch_end + 1)))
    require(len(allowed) == len(DOUBLE_REMATCH_EMERALD_ITEM_ALIASES) == rematch_end - rematch_start + 1,
            "Doubles rematch flag range changed. Audit its exact Emerald aliases.")
    require(all(values.get(name) == flag for name, flag in allowed.items()),
            "Doubles rematch Emerald alias changed")
    collisions = [f"{name} ({values[name]:#05x})" for name in definitions
                  if not name.startswith("FLAG_UNUSED_") and name not in allowed
                  and any(start <= values[name] <= end for start, end in banks)]
    require(not collisions, "Named flags overlap trainer defeat banks: " + ", ".join(collisions))

    tm_flags = [f"FLAG_MERIDIAN_TM_{i:02d}" for i in range(50)]
    tm_values = range(0x40A, 0x43C)
    require([values.get(name) for name in tm_flags] == list(tm_values),
            "TM pickup flags must remain contiguous at 0x40A-0x43B")
    tm_aliases = {definitions[name].strip() for name in tm_flags}
    require(len(tm_aliases) == len(tm_flags)
            and all(alias.startswith("FLAG_ITEM_") for alias in tm_aliases),
            "Each TM pickup flag must alias its dormant Emerald item flag")
    collisions = [f"{name} ({values[name]:#05x})" for name in definitions
                  if values[name] in tm_values and name not in tm_flags and name not in tm_aliases]
    require(not collisions, "Named flags overlap TM pickup flags: " + ", ".join(collisions))

    dormant = re.compile(r"\b(?:" + "|".join(sorted(allowed.keys() | tm_aliases)) + r")\b")
    paths = list((game / "data/maps").glob("Meridian*/*.pory"))
    paths += list((game / "data/maps").glob("Meridian*/map.json"))
    paths += list((game / "src").glob("*.c"))
    for path in paths:
        hit = dormant.search(path.read_text())
        require(not hit, f"{path}: dormant Emerald flag {hit[0] if hit else ''} is reserved")
    print("Trainer defeat banks: four checked, 31 dormant Emerald aliases verified.")
    print("TM pickup flags: 50 contiguous bits checked, 50 dormant Emerald aliases verified.")


def validate(warning_limit=12, *, on_story_state=None):
    validate_save_flag_banks(ENGINE, GAME)
    groups = read_json(ENGINE / "data/maps/map_groups.json")
    require("gMapGroup_Meridian" in groups["group_order"], "Meridian map group is unregistered")
    registered = set(groups["gMapGroup_Meridian"])
    registry = read_json(ENGINE / "data/layouts/layouts.json")
    layouts = {layout["id"]: layout for layout in registry["layouts"]}
    source_maps = [Map(path, layouts) for path in sorted((GAME / "data/maps").glob("Meridian*/map.json"))]
    require(registered == {area.name for area in source_maps}, "Source maps and Meridian registry differ")
    maps = {area.id: area for area in source_maps}
    require(len(maps) == len(source_maps), "Duplicate map ID")
    layout_ids = [area.data["layout"] for area in source_maps
                  if area.id not in LEAGUE_MAPS[1:8:2]]
    require(len(set(layout_ids)) == len(layout_ids), "Duplicate map layout ID outside the League's shared hall")
    require(groups["gMapGroup_Meridian"][139:144] == [maps[map_id].name for map_id in SAFARI_MAPS],
            "Clay Ridges Reserve: map IDs moved")

    gulls_rest = [maps[map_id] for map_id in GULLS_REST_MAPS]
    require(groups["gMapGroup_Meridian"][128:133] == [area.name for area in gulls_rest],
            "Gull's Rest map IDs moved")
    harbor, heights, clinic, rematch, ferry = gulls_rest
    native_rooms = {}
    for name in GULLS_REST_NATIVE_ROOMS:
        room = read_json(ENGINE / f"data/maps/BattleFrontier_{name}/map.json")
        native_rooms[room["id"]] = room
    crown = maps["MAP_MERIDIAN_CROWN_LANDING"]
    crown_link = {"map": ferry.id, "direction": "left", "offset": 41}
    require(crown.connections[2:] == [crown_link, {"map": FARWATER_SHOALS, "direction": "right", "offset": 41}],
            "Crown Landing: wrong Ferry Run or Farwater connection")
    require(all(link["map"] not in GULLS_REST_MAPS
                for area in source_maps if area not in gulls_rest for link in area.connections
                if (area != crown or link != crown_link) and area.id not in (FARWATER_SHOALS, NEWMOON_ISLET))
            and all(warp["dest_map"] not in GULLS_REST_MAPS
                    for area in source_maps if area not in gulls_rest for warp in area.warps),
            "Unexpected mainland connection to Gull's Rest")
    require(harbor.connections == [{"map": heights.id, "direction": "right", "offset": 0},
                                   {"map": ferry.id, "direction": "left", "offset": -4}]
            and heights.connections == [{"map": harbor.id, "direction": "left", "offset": 0},
                                        {"map": FARWATER_SHOALS, "direction": "right", "offset": -4}],
            "Gull's Rest: wrong Harbor, Heights or Farwater connections")
    seam_rows = {y for y in range(harbor.height) if harbor.walkable(harbor.width - 1, y)
                 and heights.walkable(0, y)
                 and compatible_elevations(harbor.elevation(harbor.width - 1, y), heights.elevation(0, y))}
    require(seam_rows == {34, 35, 36}, "Gull's Rest pedestrian seam must cross rows 34–36")
    island_reach = walk(maps, (harbor.id, 26, 44), set(), external_maps=native_rooms)
    require(all(any(node[0] == area.id for node in island_reach) for area in (heights, clinic, rematch)),
            "Ferry landing must connect to the Heights, clinic and rematch hall")
    require({warp["dest_map"] for area in (harbor, heights) for warp in area.warps
             if warp["dest_map"] in native_rooms} == native_rooms.keys(),
            "Each native Gauntlet lobby, service and home needs a Gull's Rest entrance")

    # Graphics after OBJ_EVENT_GFX_RED_NORMAL only exist in FRLG builds
    # (#if IS_FRLG in object_event_graphics.h); in Emerald they never draw.
    gfx_names = re.findall(r"^\s*(OBJ_EVENT_GFX_\w+),", (ENGINE / "include/constants/event_objects.h").read_text(), re.M)
    frlg_only = set(gfx_names[gfx_names.index("OBJ_EVENT_GFX_RED_NORMAL"):])
    for area in source_maps:
        for obj in area.data["object_events"]:
            require(obj["graphics_id"] not in frlg_only,
                    f"{area.name} ({obj['x']}, {obj['y']}): {obj['graphics_id']} is FRLG-only and never draws in Emerald")

    for area in source_maps:
        for warp in area.warp_tiles.values():
            x, y = warp["x"], warp["y"]
            conditional = ((area.id, x, y) == TIDE_WELLS_DOOR
                           or (area.id in LEAGUE_BATTLE_MAPS and (x, y) == (6, 2))
                           or (area.id in LEAGUE_MAPS and warp["elevation"] == RESERVED_WARP_ELEVATION)
                           or (area.id, x, y) in REGI_PARENT_DOORS
                           or (area.id, x, y) in OLD_PAIR_ENTRANCES)
            require(conditional or area.walkable(*warp_access_position(area, x, y)),
                    f"{area.name}: impassable warp tile: {warp}")
            require(conditional or area.behavior(x, y) in WARP_BEHAVIORS
                    or (area.id, x, y) == QUARRY_LATCH,
                    f"{area.name}: no warp behavior at ({warp['x']}, {warp['y']})")
            if warp["dest_map"] in native_rooms:
                room = native_rooms[warp["dest_map"]]
                door = str(area.warps.index(warp))
                entry = int(warp["dest_warp_id"])
                exits = room["warp_events"]
                require(area in (harbor, heights) and 0 <= entry < len(exits)
                        and exits[entry]["dest_map"] == area.id and exits[entry]["dest_warp_id"] == door,
                        f"{room['name']}: no reciprocal door back to {area.name}")
                require(all(exit["dest_map"] not in ("MAP_BATTLE_FRONTIER_OUTSIDE_WEST",
                                                    "MAP_BATTLE_FRONTIER_OUTSIDE_EAST")
                            and (exit["dest_map"] not in GULLS_REST_MAPS
                                 or (exit["dest_map"], exit["dest_warp_id"]) == (area.id, door))
                            for exit in exits),
                        f"{room['name']}: outdoor exits must all return to their own Gull's Rest door")
            else:
                target_id, x, y = destination(maps, warp)
                target = maps[target_id]
                require(target.warp_tiles[x, y]["dest_map"] == area.id,
                        f"{area.name}: no return warp from {target.name}")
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
    hatch_routes = wrackford_hatch_routes(maps)
    solved_hatches = {tile: warp for tile, (_, warp) in hatch_routes.items()}

    def sample(label, flags, moved=None, blocked=()):
        # From the post-winch story snapshot onward the player can solve the Hull.
        seen = walk(maps, start, flags, moved, blocked, scripted_warps=solved_hatches if DOCK_LOGS in flags else None)
        if on_story_state is not None:
            on_story_state(label, maps, start, checkpoints, flags, moved or {}, blocked, seen)
        return seen

    before = sample("before", set())
    opening_flags = {TERN, "FLAG_SYS_POKEMON_GET"}
    after = sample("after", opening_flags)
    caves = maps["MAP_MERIDIAN_TIDE_CAVES"]
    require(all(word & 0x3FF != 0x287 for word in caves.border),
            "Tidepool Cave: the 0x287 border repeats blue patterned fill outside the cave")
    reedbud = maps["MAP_MERIDIAN_REEDBUD"]
    pump = maps["MAP_MERIDIAN_REEDBUD_PUMP_HOUSE"]
    plank_tiles = {(reedbud.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x170,\s*TRUE\)", map_script(reedbud)
    )}
    require(sum(reedbud.walkable(x, y) for _, x, y in plank_tiles) == 2,
            "Reedbud's opened walkway must have two walkable plank tiles")
    moved = moved_object(caves, "LOCALID_MERIDIAN_CAVE_WARDEN")
    pump_crew_gone = "FLAG_MERIDIAN_REEDBUD_PUMP_CREW_GONE"
    drum_flags = opening_flags | {FIRST_BADGE, "FLAG_MERIDIAN_REEDBUD_DRUM_READ", pump_crew_gone}
    after_badge = sample("after_badge", opening_flags | {FIRST_BADGE}, moved, plank_tiles)
    tunnel = maps["MAP_MERIDIAN_LANTERN_TUNNEL"]
    require(not any(map_id == tunnel.id for map_id, _, _ in after),
            "Lantern Tunnel: both town mouths must require the Shoal Badge")
    require(all((tunnel.id, *exit_tile) in after_badge for exit_tile in ((4, 12), (35, 12))),
            "Lantern Tunnel: both exits must be reachable after the Shoal Badge")
    require(trainer_sight_tiles(tunnel, "MeridianLanternTunnel_Orlo", "0") <= after_badge,
            "Lantern Tunnel: the haul road must reach Orlo's sight lane")
    for script in ("Worker", "SuperPotion", "HardStone"):
        require(interaction_reachable(tunnel, f"MeridianLanternTunnel_{script}", after_badge),
                f"Lantern Tunnel: {script} must be reachable on foot")
    require(all((tunnel.id, 36, y) in after_badge for y in range(6, 9)),
            "Lantern Tunnel: the east shelf cut must be open on foot")
    after_sluice = sample("after_sluice", opening_flags | {FIRST_BADGE}, moved)
    after_drum = sample("after_drum", drum_flags, moved)
    sedge = maps["MAP_MERIDIAN_SEDGE_FLATS"]
    cinder = maps["MAP_MERIDIAN_CINDER_QUAY"]
    kiln_gate = {(cinder.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x1C[89C],\s*TRUE\)", map_script(cinder)
    )}
    require(len(kiln_gate) == 3 and all(cinder.walkable(x, y) for _, x, y in kiln_gate),
            "Cinder north cut must open three walkable freight gate tiles")
    shed = maps["MAP_MERIDIAN_CINDER_SHED"]
    cinder_gym = maps["MAP_MERIDIAN_CINDER_GYM"]
    cinder_basement = maps["MAP_MERIDIAN_CINDER_GYM_B1F"]
    moved |= moved_object(reedbud, "LOCALID_MERIDIAN_REEDBUD_GATE")
    reed_flags = drum_flags | {REED_BADGE}
    after_reed = sample("after_reed", reed_flags, moved, kiln_gate)
    loop = maps["MAP_MERIDIAN_REEDWATER_LOOP"]
    closed_loop = {(x, y) for map_id, x, y in after_drum if map_id == loop.id}
    mouth_lanes = {(x, y) for x in (4, 5, 72, 73) for y in range(4)}
    require(closed_loop == mouth_lanes and not any(loop.land_encounter(*xy) for xy in closed_loop),
            "Reedwater Loop: both pre-badge mouths must stop at the wardens before the grass")
    for trainer in ("Moss", "Nico"):
        script = f"MeridianReedwaterLoop_{trainer}"
        require(trainer_sight_tiles(loop, script, "0") <= after_reed, f"Unreachable sight line: {script}")
    for event in loop.objects[2:] + loop.data["bg_events"]:
        require(interaction_position_reachable(loop, event, after_reed), f"Unreachable Reedwater event: {event}")
    finn_id = "LOCALID_MERIDIAN_FINN_REMATCH"
    finn = next(event for event in sedge.objects if event["local_id"] == finn_id)
    finn_lookout = moved_object(sedge, finn_id)
    require(finn["elevation"] == sedge.elevation(finn["x"], finn["y"]) == sedge.elevation(*finn_lookout[sedge.id, finn_id]),
            "Sedge Flats: Finn must share the bridge and lookout elevation")
    moved |= finn_lookout
    after_rematch = sample("after_rematch", reed_flags, moved, kiln_gate)
    moved |= moved_object(cinder, "LOCALID_MERIDIAN_CINDER_FOREMAN")
    moved |= moved_object(shed, "LOCALID_MERIDIAN_RUSK")
    after_manifest = sample("after_manifest", reed_flags, moved, kiln_gate)
    kiln_flags = reed_flags | {KILN_BADGE}
    quarry = maps[QUARRY_PORTAL[0]]
    closed_tiles = {(quarry.id, x, y) for x in (44, 45) for y in range(23, 27)}
    require({cell for cell in after_manifest if cell[0] == quarry.id} == closed_tiles
            and not any(quarry.land_encounter(x, y) for _, x, y in closed_tiles),
            "Old Quarry Road: the foreman must hold both grass-free approach lanes before the Kiln Badge")
    _, latch_x, latch_y = QUARRY_LATCH
    require(tunnel.blocks[latch_y * tunnel.width + latch_x] == 0x3637,
            "Lantern Tunnel: the quarry latch must default to its solid elevation-3 slab")
    require(len(tunnel.warps) == 3 and (tunnel.warps[2]["x"], tunnel.warps[2]["y"]) == (latch_x, latch_y),
            "Lantern Tunnel: the quarry exit must append at slot 2")
    require(tunnel.warps[2]["dest_warp_id"] == "0" and quarry.warps[0]["dest_warp_id"] == "2",
            "Old Quarry Road: the new doors must connect quarry slot 0 and tunnel slot 2")
    moved |= moved_object(quarry, "LOCALID_MERIDIAN_QUARRY_FOREMAN")
    from_cinder = sample("from_cinder", kiln_flags, moved)
    require(QUARRY_PORTAL in from_cinder, "Old Quarry Road: the haul tunnel must be reachable from Cinder before unlatching")
    tunnel_approach = (tunnel.id, latch_x, latch_y + 1)
    cinder_mouth = {(cinder.id, x, 0) for x in (15, 16)}
    from_tunnel = walk(maps, tunnel_approach, kiln_flags, moved, cinder_mouth)
    require(not any(map_id == quarry.id for map_id, _, _ in from_tunnel),
            "Lantern Tunnel: the latch must prevent entry before the first quarry-side arrival")
    kiln_flags.add(QUARRY_LATCH_FLAG)
    from_tunnel = walk(maps, tunnel_approach, kiln_flags, moved, cinder_mouth)
    require((quarry.id, 11, 10) in from_tunnel,
            "Lantern Tunnel: the released latch must allow the return to Old Quarry Road")
    bellmouth_gym = maps["MAP_MERIDIAN_BELLMOUTH_GYM"]
    bellmouth = maps["MAP_MERIDIAN_BELLMOUTH"]
    foghorn_gate = {(bellmouth.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x33[EF],\s*TRUE\)", map_script(bellmouth)
    )}
    require(len(foghorn_gate) == 2 and all(bellmouth.walkable(x, y) for _, x, y in foghorn_gate),
            "Bellmouth's east gate must open both lanes to Foghorn Walk")
    wrackford_gym = maps[WRACKFORD_GYM]
    wrackford = maps["MAP_MERIDIAN_WRACKFORD"]
    yard_gate = {(wrackford.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x14[89A],\s*TRUE\)", map_script(wrackford)
    )}
    require(len(yard_gate) == 3 and all(wrackford.walkable(x, y) for _, x, y in yard_gate),
            "Wrackford's north gate must open all three yard road tiles")
    copperhold = maps["MAP_MERIDIAN_COPPERHOLD"]
    tram_gate = {(copperhold.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x2D4,\s*TRUE\)", map_script(copperhold)
    )}
    require(len(tram_gate) == 1 and all((x, y) in copperhold.warp_tiles for _, x, y in tram_gate),
            "Copperhold's shutter must block the lower tram door before repairs")
    copperhold_gym = maps["MAP_MERIDIAN_COPPERHOLD_GYM"]
    relay_hall = CopperholdRelayHall(copperhold_gym)
    copperline_gate = {(copperhold.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x14[89A],\s*TRUE\)", map_script(copperhold)
    )}
    require(len(copperline_gate) == 3 and all(copperhold.walkable(x, y) for _, x, y in copperline_gate),
            "Copperhold's north fence must open all three Copperline tiles")
    copperline = maps["MAP_MERIDIAN_COPPERLINE"]
    storm_gap = {(copperline.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x0A1,\s*TRUE\)", map_script(copperline)
    )}
    require(len(storm_gap) == 4 and all(copperline.walkable(x, y) for _, x, y in storm_gap),
            "The rescue must repair the full Copperline footbridge")
    highmoor_gym = maps["MAP_MERIDIAN_HIGHMOOR_GYM"]
    vanes = HighmoorVanes(highmoor_gym, ENGINE)
    highmoor = maps["MAP_MERIDIAN_HIGHMOOR"]
    mast_yard = maps["MAP_MERIDIAN_WINDBREAK_MAST_YARD"]
    mast_gallery = maps["MAP_MERIDIAN_WINDBREAK_MAST_GALLERY"]
    mast_deck = maps["MAP_MERIDIAN_WINDBREAK_MAST_DECK"]
    mast_gate = {(mast_yard.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x04E,\s*TRUE\)", map_script(mast_yard)
    )}
    require(len(mast_gate) == 2 and all(mast_yard.walkable(x, y) for _, x, y in mast_gate),
            "Windbreak Mast must open both lanes of the yard gate")
    mast_gym_door = {(highmoor.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x1CB,\s*TRUE\)", map_script(highmoor)
    )}
    require(len(mast_gym_door) == 1 and all(highmoor.warp_tiles[x, y]["dest_map"] == highmoor_gym.id
            for _, x, y in mast_gym_door), "The Mast gate must close the Highmoor Gym door")
    cloudstep_gate = {(highmoor.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x234,\s*TRUE\)", map_script(highmoor)
    )}
    require(len(cloudstep_gate) == 2 and all(highmoor.walkable(x, y) for _, x, y in cloudstep_gate),
            "Highmoor must open both lanes to Cloudstep Path")
    cold_gym = maps["MAP_MERIDIAN_COLDRUN_GYM"]
    cold_cellar = maps["MAP_MERIDIAN_COLDRUN_GYM_B1F"]
    coldrun_ice_fields(cold_gym, cold_cellar)
    ice_crossing = {(cold_gym.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x20F,\s*FALSE\)", map_script(cold_gym)
    )}
    require(ice_crossing == {(cold_gym.id, 8, 21)} and cold_gym.walkable(8, 21)
            and cold_gym.behavior(8, 21) == 0,
            "Coldrun Gym: the winter intake must melt the entrance stairs")
    cloudstep_closed = cloudstep_gate | ice_crossing
    sluice_1f = maps["MAP_MERIDIAN_BELLMOUTH_SLUICE_1F"]
    sluice_2f = maps["MAP_MERIDIAN_BELLMOUTH_SLUICE_2F"]
    before_jory_moved = moved
    moved = moved | moved_object(sluice_1f, "LOCALID_MERIDIAN_SLUICE_JORY")
    after_kiln = sample("after_kiln", kiln_flags, moved, foghorn_gate)
    quarry_trainer_lanes = set().union(*(trainer_sight_tiles(quarry, f"MeridianOldQuarryRoad_{name}", "0")
                                        for name in ("Lorne", "Dene", "Pia", "Soren", "Marn")))
    require(quarry_trainer_lanes <= after_kiln, "Old Quarry Road: a trainer sight lane is unreachable")
    require(QUARRY_PORTAL in walk(maps, (quarry.id, 45, 26), kiln_flags, moved, quarry_trainer_lanes),
            "Old Quarry Road: the haul tunnel must have a route around all trainer sight lanes")
    for event in quarry.objects[1:] + quarry.data["bg_events"]:
        require(interaction_position_reachable(quarry, event, after_kiln), f"Unreachable Old Quarry event: {event}")
    jory_sight = trainer_sight_tiles(sluice_1f, "MeridianBellmouthSluice1F_Jory", "0")
    arden_sight = trainer_sight_tiles(sluice_2f, "MeridianBellmouthSluice2F_Arden", "0")
    vault_gate = {(sluice_2f.id, int(x), int(y)) for x, y in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x269,\s*TRUE\)", map_script(sluice_2f)
    )}
    require(len(vault_gate) == 1 and all(sluice_2f.walkable(x, y) for _, x, y in vault_gate),
            "Sluice vault gate needs an open base tile")
    before_jory = sample("before_jory", kiln_flags, before_jory_moved, foghorn_gate | jory_sight)
    require(not any(map_id == sluice_2f.id for map_id, _, _ in before_jory),
            "Jory must guard every path to the Sluice stairs")
    before_arden = sample("before_arden", kiln_flags, moved, foghorn_gate | vault_gate | arden_sight)
    copy = "MeridianBellmouthSluice2F_CarbonCopy"
    require(not interaction_reachable(sluice_2f, copy, before_arden)
            and interaction_reachable(sluice_2f, copy, after_kiln),
            "Arden must guard the vault copy, with a reachable path once the gate opens")
    signal_flags = kiln_flags | {SIGNAL_BADGE, "FLAG_MERIDIAN_PELL_RECORD_READ"}
    kiln_road = maps["MAP_MERIDIAN_KILN_ROAD"]
    ivo_sight = trainer_sight_tiles(kiln_road, "MeridianKilnRoad_Ivo", "0")
    before_ivo = sample("before_ivo", kiln_flags, moved, foghorn_gate | ivo_sight)
    require(not any(map_id == "MAP_MERIDIAN_CLAYTURN" for map_id, _, _ in before_ivo),
            "Ivo must guard every route to Clayturn")
    beck_sight = trainer_sight_tiles(kiln_road, "MeridianKilnRoad_Beck", "0")
    before_beck = sample("before_beck", kiln_flags, moved, foghorn_gate | beck_sight)
    require(beck_sight <= after_kiln and not any(map_id == "MAP_MERIDIAN_CLAYTURN" for map_id, _, _ in before_beck)
            and any(map_id == "MAP_MERIDIAN_CLAYTURN" for map_id, _, _ in after_kiln),
            "Beck must guard every route to Clayturn, with a reachable road after the fight")
    hold = maps["MAP_MERIDIAN_SALVAGE_BARGE_HOLD"]
    deck = maps["MAP_MERIDIAN_SALVAGE_BARGE_DECK"]
    barge_gate = {(hold.id, x, y) for x in (4, 5) for y in (9, 10)}
    require(all(hold.walkable(x, y) for _, x, y in barge_gate),
            "Salvage Barge: the crate gate must default to walkable grate")
    before_breck = sample("before_breck", signal_flags, moved, yard_gate | barge_gate)
    before_bridge = sample("before_bridge", signal_flags, moved, yard_gate)
    report_flags = signal_flags | {DOCK_LOGS}
    after_bridge = sample("after_bridge", report_flags, moved, yard_gate)
    dock_flags = report_flags | {DOCK_BADGE}
    before_tram = sample("before_tram", dock_flags, moved, tram_gate | copperline_gate)
    after_tram = sample("after_tram", dock_flags, moved, copperline_gate)
    solved_relay_hall = after_tram | {(copperhold_gym.id, x, y)
                                     for x, y, _, _ in flood(relay_hall.starts(), relay_hall.neighbors)}
    copper_flags = dock_flags | {COPPER_BADGE}
    # The yard transition hides both entry guards after the rescue.
    rescue_flags = copper_flags | {"FLAG_MERIDIAN_COPPERLINE_RESCUE", "FLAG_TEMP_4"}
    before_rescue = sample("before_rescue", copper_flags, moved, storm_gap | cloudstep_closed)
    after_rescue = sample("after_rescue", rescue_flags, moved, cloudstep_closed | mast_gate | mast_gym_door)
    after_mast_gate = sample("after_mast_gate", rescue_flags, moved, cloudstep_closed | mast_gym_door)
    legacy_summit = sample("legacy_summit", rescue_flags | {SUMMIT_BADGE}, moved, cloudstep_closed | mast_gate)
    require(any(map_id == mast_gallery.id for map_id, _, _ in after_mast_gate)
            and not any(map_id == highmoor_gym.id for map_id, _, _ in after_mast_gate)
            and any(map_id == highmoor_gym.id for map_id, _, _ in legacy_summit),
            "The yard gate must open the gallery without opening Highmoor Gym, and Badge 7 saves must keep Gym access")
    mast_flags = rescue_flags | {"FLAG_MERIDIAN_LENGTH_MAST_DONE"}
    after_mast = sample("after_mast", mast_flags, moved, cloudstep_closed)
    solved_vanes = {(highmoor_gym.id, x, y) for x, y, _ in flood(vanes.starts(), vanes.neighbors)}
    summit_flags = mast_flags | {SUMMIT_BADGE}
    after_summit = sample("after_summit", summit_flags, moved, cloudstep_closed)
    survey_flags = summit_flags | {HIGHMOOR_SURVEY, "FLAG_TEMP_5"}
    after_survey = sample("after_survey", survey_flags, moved, ice_crossing)
    # Both sentries share a local hide flag set when the Station is cleared.
    station_flags = survey_flags | {"FLAG_MERIDIAN_LENGTH_STATION_DONE", "FLAG_TEMP_9"}
    after_station = sample("after_station", station_flags, moved, ice_crossing)
    after_intake = sample("after_intake", station_flags | {COLDRUN_PRESSURE_LOG}, moved)
    glacier_flags = station_flags | {COLDRUN_PRESSURE_LOG, GLACIER_BADGE}
    after_glacier = sample("after_glacier", glacier_flags, moved)
    require(SAFARI_DESK in after_kiln and not any(tile[0] in SAFARI_INSIDE for tile in after_kiln),
            "Clay Ridges Reserve: only the desk may be reached before the Signal Badge")
    require(set(SAFARI_INSIDE) <= {tile[0] for tile in before_bridge},
            "Clay Ridges Reserve: all habitats and the hut must open after the Signal Badge")
    for map_id in SAFARI_MAPS:
        area = maps[map_id]
        require(not area.data["allow_escaping"] and area.data["region_map_section"] == "MAPSEC_MERIDIAN_CLAY_RIDGES",
                f"{area.name}: wrong escape or map section setting")
        for event in area.data["bg_events"]:
            require(interaction_position_reachable(area, event, before_bridge),
                    f"{area.name}: unreachable Safari sign or item at ({event['x']}, {event['y']})")
    wrackyard = maps["MAP_MERIDIAN_WRACKYARD"]
    venn_sight = trainer_sight_tiles(wrackyard, "MeridianWrackyard_Venn", "0", optional_after=COPPER_BADGE)
    tram_closed = tram_gate | copperline_gate
    before_venn = walk(maps, start, dock_flags, moved, tram_closed | venn_sight)
    require(venn_sight <= before_tram and not any(map_id == copperhold.id for map_id, _, _ in before_venn)
            and any(map_id == copperhold.id for map_id, _, _ in before_tram),
            "Wrackyard must require Venn's battle to reach Copperhold")
    require(all(interaction_reachable(wrackyard, f"MeridianWrackyard_{event}", before_tram)
                for event in ("Entrance", "BreakersYard", "RockyHelmet")),
            "Wrackyard's signs and rewards need reachable approaches")
    scrap = next(event for event in wrackyard.data["bg_events"]
                 if event.get("flag") == "FLAG_HIDDEN_ITEM_MERIDIAN_WRACKYARD_IRON")
    require(interaction_position_reachable(wrackyard, scrap, before_tram), "Wrackyard's scrap pit reward is unreachable")
    mack_sight = trainer_sight_tiles(wrackyard, "MeridianWrackyard_Mack", "0", optional_after=COPPER_BADGE)
    before_mack = walk(maps, start, dock_flags, moved, tram_closed | mack_sight)
    require(not any(map_id == copperhold.id for map_id, _, _ in before_mack)
            and any(map_id == copperhold.id for map_id, _, _ in before_tram),
            "Mack's sight needs to cover every path to Copperhold before his battle")
    require(interaction_reachable(wrackyard, "MeridianWrackyard_Dax", before_mack),
            "Dax's optional turnout must remain reachable before Mack")
    # Relay HQ B1F: the green button (FLAG_MERIDIAN_RELAY_HQ_GREEN_PRESSED) drops G1 and G2 and raises B1.
    relay_hq = maps["MAP_MERIDIAN_COPPERHOLD_RELAY_HQ_B1F"]
    hq_script = map_script(relay_hq)
    green_down = hq_script.split("script(local) MeridianCopperholdRelayHqB1F_GreenDown {")[1].split("return")[0]
    green_tiles = {(int(x), int(y)): impassable == "TRUE" for x, y, impassable in re.findall(
        r"setmetatile\((\d+),\s*(\d+),\s*0x[0-9A-Fa-f]+,\s*(TRUE|FALSE)\)", green_down)}
    hq_crew = {(event["x"], event["y"]) for event in relay_hq.objects}
    hq_stairs = (relay_hq.warps[0]["x"], relay_hq.warps[0]["y"])

    def relay_hq_reach(pressed, closed=frozenset()):
        def open_tile(x, y):
            if (x, y) in closed or (x, y) in hq_crew:
                return False
            if pressed and (x, y) in green_tiles:
                return not green_tiles[x, y]
            return relay_hq.walkable(x, y)
        seen, queue = {hq_stairs}, deque([hq_stairs])
        while queue:
            x, y = queue.popleft()
            for dx, dy in DIRECTIONS.values():
                q = (x + dx, y + dy)
                if q not in seen and open_tile(*q):
                    seen.add(q)
                    queue.append(q)
        return seen

    hq_button = next((event["x"], event["y"]) for event in relay_hq.data["coord_events"]
                     if event["script"] == "MeridianCopperholdRelayHqB1F_GreenButton")
    vern_cells = frozenset((event["x"], event["y"]) for event in relay_hq.data["coord_events"]
                           if event["script"] == "MeridianCopperholdRelayHqB1F_VernTrigger")
    room_r = ("MeridianCopperholdRelayHqB1F_Vern", "MeridianCopperholdRelayHqB1F_Rusk",
              "MeridianCopperholdRelayHqB1F_PowerLog")

    def hq_tiles(points):
        return {(relay_hq.id, x, y) for x, y in points}

    def room_r_open(points):
        return [interaction_reachable(relay_hq, script, hq_tiles(points)) for script in room_r]

    hq_before, hq_after = relay_hq_reach(False), relay_hq_reach(True)
    require(hq_button in hq_before and len(vern_cells) == 2 and not any(room_r_open(hq_before - vern_cells)),
            "Relay HQ: the green button must be reachable from the stairs with the generator room closed")
    require(all(room_r_open(hq_after)) and vern_cells <= hq_after and hq_button in hq_after,
            "Relay HQ: after the green button, the generator room and the return stairs must be reachable")
    require(not any(room_r_open(relay_hq_reach(True, vern_cells))[1:]),
            "Relay HQ: VERN's triggers must cover every way to RUSK and the power log")
    require("elif (!defeated(TRAINER_MERIDIAN_RELAY_HQ_RUSK))" in hq_script.split("MeridianCopperholdRelayHqB1F_PowerLog {")[1],
            "Relay HQ: the power log must start RUSK's battle until he is beaten")
    require(map_script(copperhold).count("if (!flag(FLAG_MERIDIAN_COPPERHOLD_FEED_RESTORED)) {\n"
                                        "        msgbox(format(\"The switch won't click in. No power is coming from the power station.\"))") == 3,
            "Copperhold: all three relays must wait for the relay HQ feed")
    hq_after_green = hq_tiles(hq_after)
    cloudstep = maps["MAP_MERIDIAN_CLOUDSTEP_PATH"]
    sleetfold = maps["MAP_MERIDIAN_SLEETFOLD"]
    sleetfold_clinic = maps["MAP_MERIDIAN_SLEETFOLD_CLINIC"]
    sleetfold_clerk, = [obj for obj in sleetfold_clinic.objects if obj["script"] == "MeridianSleetfoldClinic_Clerk"]
    x, y = sleetfold_clerk["x"], sleetfold_clerk["y"]
    counter_approach = {(sleetfold_clinic.id, x, y + 2)}
    require(sleetfold_clerk["movement_type"] == "MOVEMENT_TYPE_FACE_DOWN"
            and not sleetfold_clinic.walkable(x, y + 1)
            and counter_approach <= after_survey
            and interaction_position_reachable(sleetfold_clinic, sleetfold_clerk, counter_approach),
            "Sleetfold Clinic: the clerk must be reachable from the south across the counter")
    tess_sight = trainer_sight_tiles(cloudstep, "MeridianCloudstep_Tess", "0", optional_after="FLAG_BADGE08_GET")
    before_tess = walk(maps, start, survey_flags, moved, ice_crossing | tess_sight)
    require(not any(map_id == sleetfold.id for map_id, _, _ in before_tess)
            and any(map_id == sleetfold.id for map_id, _, _ in after_survey),
            "Tess's sight needs to cover every path to Sleetfold before her battle")
    siv_sight = trainer_sight_tiles(cloudstep, "MeridianCloudstep_Siv", "0")
    before_siv = walk(maps, start, survey_flags, moved, ice_crossing | siv_sight)
    require(siv_sight <= after_survey
            and not any(map_id == sleetfold.id for map_id, _, _ in before_siv),
            "Siv's sight needs to cover every path to Sleetfold")
    for event in ("Cairn", "CairnItem", "East"):
        require(interaction_reachable(cloudstep, f"MeridianCloudstep_{event}", after_survey),
                f"Cloudstep's {event} is unreachable after Pell's survey")
    hush_trench = maps["MAP_MERIDIAN_HUSH_TRENCH"]
    surf_ready = after_glacier | validate_hush_trench(maps["MAP_MERIDIAN_CROWN_LANDING"], hush_trench, after_glacier)
    surf_ready |= validate_drowned_gauge(maps, layouts, groups["gMapGroup_Meridian"], registry["layouts"])
    surf_ready |= validate_victory_strait(maps["MAP_MERIDIAN_CROWN_LANDING"], hush_trench, maps[VICTORY_STRAIT],
                                         groups["gMapGroup_Meridian"], registry["layouts"])
    surf_ready |= validate_victory_road(maps, groups["gMapGroup_Meridian"], registry["layouts"])
    surf_ready |= validate_league(maps, groups["gMapGroup_Meridian"])
    ferry_reach = validate_ferry_run(crown, harbor, ferry, surf_ready)
    coast_reach = validate_postgame_coast(maps, groups["gMapGroup_Meridian"], registry["layouts"], crown, heights, ferry)
    regi_reach = validate_regi_chambers(maps, surf_ready)
    old_pair_reach = validate_old_pair(maps, surf_ready)
    states = [
        (hq_after_green, dock_flags, moved),
        (before, set(), {}),
        (after, opening_flags, {}),
        (after_badge, opening_flags | {FIRST_BADGE}, moved_object(caves, "LOCALID_MERIDIAN_CAVE_WARDEN")),
        (after_sluice, opening_flags | {FIRST_BADGE}, moved_object(caves, "LOCALID_MERIDIAN_CAVE_WARDEN")),
        (after_drum, drum_flags, moved_object(caves, "LOCALID_MERIDIAN_CAVE_WARDEN")),
        (after_reed, reed_flags, moved_object(caves, "LOCALID_MERIDIAN_CAVE_WARDEN") | moved_object(reedbud, "LOCALID_MERIDIAN_REEDBUD_GATE")),
        (after_rematch, reed_flags, {k: v for k, v in moved.items() if k[0] not in (cinder.id, shed.id)}),
        (after_manifest, reed_flags, moved),
        (after_kiln, kiln_flags, moved),
        (before_breck, signal_flags, moved),
        (before_bridge, signal_flags, moved),
        (after_bridge, report_flags, moved),
        (before_tram, dock_flags, moved),
        (after_tram, dock_flags, moved),
        (solved_relay_hall, dock_flags, moved),
        (before_rescue, copper_flags, moved),
        (after_rescue, rescue_flags, moved),
        (after_mast_gate, rescue_flags, moved),
        ((after_mast - {tile for tile in after_mast if tile[0] == highmoor_gym.id}) | solved_vanes, mast_flags, moved),
        (after_summit, summit_flags, moved),
        (after_survey, survey_flags, moved),
        (after_station, station_flags, moved),
        (after_intake, station_flags | {COLDRUN_PRESSURE_LOG}, moved),
        (after_glacier, glacier_flags, moved),
        (surf_ready, glacier_flags, moved),
        (island_reach, set(), {}),
        (ferry_reach | coast_reach | regi_reach | old_pair_reach, set(), {}),
    ]
    deep_map_warnings(source_maps, maps, states, warning_limit)
    opening = {"MAP_MERIDIAN_HOME", "MAP_MERIDIAN_BREAKWATER", "MAP_MERIDIAN_LAB",
               "MAP_MERIDIAN_BREAKWATER_RIVAL_HOUSE", "MAP_MERIDIAN_BREAKWATER_COTTAGE"}
    require({map_id for map_id, _, _ in before} == opening, "Unexpected reachability before the opening rival")
    second_badge_maps = {sedge.id, quarry.id} | {name for name in maps if name.startswith("MAP_MERIDIAN_CINDER")}
    first_badge_maps = {"MAP_MERIDIAN_TIDETOP", tunnel.id, loop.id} | {
        name for name in maps if name.startswith(("MAP_MERIDIAN_REEDBUD", "MAP_MERIDIAN_REEDCROSS"))
    }
    # Moor Road's pocket outside the latched drovers' gate is reachable from Bellmouth.
    third_badge_maps = {"MAP_MERIDIAN_KILN_ROAD", "MAP_MERIDIAN_MOOR_ROAD", SAFARI_GATE} | {
        name for name in maps if name.startswith(("MAP_MERIDIAN_BELLMOUTH", "MAP_MERIDIAN_CLAYTURN"))
    }
    fourth_badge_maps = {"MAP_MERIDIAN_FOGHORN_WALK", "MAP_MERIDIAN_DRY_DOCK", *SAFARI_INSIDE} | {
        name for name in maps if name.startswith(("MAP_MERIDIAN_FOGWATCH", "MAP_MERIDIAN_WRACKFORD", "MAP_MERIDIAN_SALVAGE_BARGE"))
    }
    fifth_badge_maps = {"MAP_MERIDIAN_WRACKYARD"} | {
        name for name in maps if name.startswith("MAP_MERIDIAN_COPPERHOLD")
    }
    sixth_badge_maps = {copperline.id} | {
        name for name in maps if name.startswith(("MAP_MERIDIAN_HIGHMOOR", "MAP_MERIDIAN_WINDBREAK",
                                                  "MAP_MERIDIAN_SIGNAL_TOWER"))
    }
    station_gated_maps = {"MAP_MERIDIAN_FROSTLINE_TRAIL"} | {
        name for name in maps if name.startswith("MAP_MERIDIAN_COLDRUN")
    }
    seventh_badge_maps = {"MAP_MERIDIAN_CLOUDSTEP_PATH"} | station_gated_maps | {
        name for name in maps if name.startswith(("MAP_MERIDIAN_SLEETFOLD", "MAP_MERIDIAN_STORM_STATION"))
    }
    # Past the pass crew: the tunnel and Crown Landing. The pass lane at x 0-3 is reachable before the badge.
    post_surf_maps = {hush_trench.id, VICTORY_STRAIT, VICTORY_ROAD_DEPTHS, CLOUDBREAK_SUMMIT, *VICTORY_ROAD_MAPS, *LEAGUE_MAPS} | DROWNED_GAUGE_FLOORS
    eighth_badge_maps = post_surf_maps | {
        name for name in maps if name.startswith(("MAP_MERIDIAN_PASS_TUNNEL", "MAP_MERIDIAN_CROWN_LANDING"))
    }
    mainland_maps = set(maps) - set(GULLS_REST_MAPS) - set(POSTGAME_MAPS) - OLD_PAIR_MAPS
    through_highmoor = mainland_maps - seventh_badge_maps - eighth_badge_maps
    through_copperhold = through_highmoor - sixth_badge_maps
    first_act = through_copperhold - third_badge_maps - fourth_badge_maps - fifth_badge_maps
    require({map_id for map_id, _, _ in after} == first_act - first_badge_maps - second_badge_maps,
            "Unexpected map reachability before the Shoal Badge")
    reed_gym = "MAP_MERIDIAN_REEDBUD_GYM"
    require({map_id for map_id, _, _ in after_badge} == first_act - second_badge_maps - {reed_gym, pump.id}
            and {map_id for map_id, _, _ in after_sluice} == first_act - second_badge_maps - {reed_gym},
            "Unexpected map reachability before inspecting the old drum")
    require({map_id for map_id, _, _ in after_drum} == first_act - second_badge_maps,
            "Unexpected reachability before the Reed Badge")
    require({map_id for map_id, _, _ in after_reed} == first_act - (second_badge_maps - {sedge.id}),
            "Unexpected reachability before the rematch")
    require({map_id for map_id, _, _ in after_rematch} == first_act - {cinder_gym.id, cinder_basement.id},
            "Unexpected reachability before the manifest")
    require({map_id for map_id, _, _ in after_manifest} == first_act, "Unexpected reachability after the manifest")
    require({map_id for map_id, _, _ in after_kiln} == through_copperhold - fourth_badge_maps - fifth_badge_maps,
            "Foghorn Walk must be the next stretch after the Signal Badge")
    require({map_id for map_id, _, _ in after_bridge} == through_copperhold - fifth_badge_maps,
            "The Dock Badge must gate Wrackyard and Copperhold")
    require({map_id for map_id, _, _ in before_tram} == through_copperhold - {copperhold_gym.id}
            and {map_id for map_id, _, _ in after_tram} == through_copperhold,
            "The repaired tram must open the route to Copperhold Gym")
    tower_upper = {"MAP_MERIDIAN_SIGNAL_TOWER_2F", "MAP_MERIDIAN_SIGNAL_TOWER_3F", "MAP_MERIDIAN_SIGNAL_TOWER_4F"}
    # The gallery lift is a scripted warp, outside the ordinary door graph.
    scripted_mast = {mast_deck.id}
    require({map_id for map_id, _, _ in before_rescue} == through_copperhold | {copperline.id}
            and {map_id for map_id, _, _ in after_rescue}
            == through_highmoor - tower_upper - scripted_mast - {highmoor_gym.id, mast_gallery.id}
            and {map_id for map_id, _, _ in after_mast} == through_highmoor - tower_upper - scripted_mast,
            "The repaired bridge must open Highmoor and the yard, and the Mast must open Highmoor Gym")
    require({map_id for map_id, _, _ in after_summit} == through_highmoor - scripted_mast
            and {map_id for map_id, _, _ in after_survey}
            == mainland_maps - eighth_badge_maps - scripted_mast - station_gated_maps
            and {map_id for map_id, _, _ in after_station} == mainland_maps - eighth_badge_maps - scripted_mast
            and {map_id for map_id, _, _ in after_intake} == mainland_maps - eighth_badge_maps - scripted_mast
            and {map_id for map_id, _, _ in after_glacier} == mainland_maps - post_surf_maps - scripted_mast,
            "Pell's survey must gate Cloudstep, the Station must gate Frostline and Coldrun, and the Glacier Badge must gate Crown Landing")
    for name in ("Guide", "Orrin", "Mara", "Rue", "Nico", "Fia", "Bramley", "EscapeRope", "SuperPotion", "Awakening"):
        require(interaction_reachable(bellmouth_gym, "MeridianBellmouthGym_" + name, after_kiln),
                f"Bellmouth Gym: {name} must be reachable after the Kiln Badge")
    dry_dock = maps["MAP_MERIDIAN_DRY_DOCK"]
    foghorn = maps["MAP_MERIDIAN_FOGHORN_WALK"]
    for area, names, reached in (
        (loop, ("Sana", "Pike"), after_reed),
        (foghorn, ("Eno", "Kell"), before_bridge),
        (wrackyard, ("Bryn", "Ned", "Gus"), before_tram),
        (maps["MAP_MERIDIAN_FROSTLINE_TRAIL"], ("Kjell",), after_station),
    ):
        for name in names:
            event = next(obj for obj in area.objects if obj["script"] == f"{area.name}_{name}")
            require(event["trainer_type"] == "TRAINER_TYPE_NONE" and int(event["trainer_sight_or_berry_tree_id"]) == 0
                    and interaction_position_reachable(area, event, reached),
                    f"{area.name}: {name} must be reachable as a regular NPC")
    fogwatch = maps["MAP_MERIDIAN_FOGWATCH"]
    shop = maps["MAP_MERIDIAN_FOGWATCH_SHOP"]
    cottage = maps["MAP_MERIDIAN_FOGWATCH_COTTAGE"]
    require({fogwatch.id, shop.id, cottage.id} <= {map_id for map_id, _, _ in before_bridge},
            "Fogwatch and both interiors must be reachable before raising the Wrackford gangway")
    for area, script in (
        (fogwatch, "MeridianFogwatch_BeachResident"),
        (cottage, "MeridianFogwatchCottage_Keeper"),
    ):
        require(interaction_reachable(area, script, before_bridge),
                f"{area.name}: {script} unreachable on first arrival from Foghorn")
    clerk, = [obj for obj in shop.objects if obj["script"] == "MeridianFogwatchShop_Clerk"]
    x, y = clerk["x"], clerk["y"]
    require(shop.behavior(x, y + 1) == COUNTER and (shop.id, x, y + 2) in before_bridge,
            "Fogwatch Shop: the clerk must be reachable across the counter")
    for area, label in (
        (dry_dock, "MeridianDryDock_Device"),
        (dry_dock, "MeridianDryDock_Finn"),
        (wrackford_gym, "MeridianWrackfordGym_Winch"),
        (foghorn, "MeridianFoghornWalk_Magnet"),
    ):
        require(interaction_reachable(area, label, before_bridge),
                f"{area.name}: {label} unreachable before raising the gym gangway")
    device = "MeridianSalvageBargeHold_Device"
    require(not interaction_reachable(hold, device, before_breck)
            and interaction_reachable(hold, device, before_bridge)
            and interaction_reachable(hold, device, after_bridge),
            "Salvage Barge: Breck must guard the device until defeated or the old report is present")
    require(interaction_reachable(hold, "MeridianSalvageBargeHold_Breck", before_breck),
            "Salvage Barge: Breck must be reachable with the crate gate closed")
    barge_sides = trainer_sight_tiles(deck, "MeridianSalvageBargeDeck_Tove", DOCK_LOGS)
    barge_sides |= trainer_sight_tiles(deck, "MeridianSalvageBargeDeck_Hob", DOCK_LOGS)
    barge_sides |= trainer_sight_tiles(hold, "MeridianSalvageBargeHold_Gann", DOCK_LOGS)
    barge_short_path = walk(maps, start, signal_flags, moved, yard_gate | barge_gate | barge_sides)
    require(barge_sides <= before_breck
            and interaction_reachable(hold, "MeridianSalvageBargeHold_Breck", barge_short_path),
            "Salvage Barge: all crew must be reachable, with an optional-free route to Breck")
    cabin = maps["MAP_MERIDIAN_SALVAGE_BARGE_CABIN"]
    require(all(interaction_reachable(cabin, f"{cabin.name}_{event}", barge_short_path)
                for event in ("Note", "Ether")),
            "Salvage Barge: the cabin note and item must be reachable before reporting to the dock")
    require(cabin.walkable(12, 6) and not cabin.walkable(12, 8)
            and {(cabin.id, x, 8) for x in (3, 4, 9, 10)} <= barge_short_path,
            "Salvage Barge: the bin must clear the aisle and leave all four cabin exit mats reachable")
    hatch_approaches = {tile for tile, (guard, _) in hatch_routes.items() if guard == DOCK_BRIDGE}
    require(hatch_approaches <= before_bridge
            and before_bridge.intersection(hatch_routes) == hatch_approaches
            and not any(map_id == WRACKFORD_ARENA for map_id, _, _ in before_bridge),
            "Wrackford: walking must reach both gangway hatches without bypassing them")
    for relay in ("RelayOne", "RelayTwo", "RelayThree"):
        require(interaction_reachable(copperhold, f"MeridianCopperhold_{relay}", before_tram),
                f"Copperhold {relay} unreachable before repairing the tram")
    require(interaction_reachable(wrackyard, "MeridianWrackyard_SoftSand", before_tram),
            "Wrackyard's lift turnout reward is unreachable")
    halda = "MeridianCopperholdGym_Halda"
    require(interaction_reachable(copperhold_gym, "MeridianCopperholdGym_Guide", after_tram)
            and not interaction_reachable(copperhold_gym, halda, after_tram)
            and interaction_reachable(copperhold_gym, halda, solved_relay_hall),
            "The relay switches must gate Halda after the tram opens")
    for event in ("Finn", "Winch", "HardStone"):
        require(interaction_reachable(copperline, f"MeridianCopperline_{event}", before_rescue),
                f"Copperline {event} unreachable before the footbridge repair")
    require(interaction_reachable(highmoor_gym, "MeridianHighmoorGym_Guide", solved_vanes)
            and interaction_reachable(highmoor_gym, "MeridianHighmoorGym_Corwin", solved_vanes),
            "Highmoor's vane routes must reach the guide and Corwin after the mast opens the Gym")
    # Signal Tower: HALE's stair trigger holds 1F until the Summit Badge and his battle;
    # LARK's sight covers the 2F catwalk to the 3F stairs; Pell and the reset are on 3F.
    tower = maps["MAP_MERIDIAN_SIGNAL_TOWER"]
    tower_2f = maps["MAP_MERIDIAN_SIGNAL_TOWER_2F"]
    tower_3f = maps["MAP_MERIDIAN_SIGNAL_TOWER_3F"]
    for event in ("Hale", "Log"):
        require(interaction_reachable(tower, f"MeridianSignalTower_{event}", after_rescue),
                f"Signal Tower {event} is unreachable before the Summit Badge")
    require(not any(map_id in (tower_2f.id, tower_3f.id) for map_id, _, _ in after_rescue),
            "Signal Tower: HALE must hold the stairs until the Summit Badge")
    hale_cells = {(tower.id, event["x"], event["y"]) for event in tower.data["coord_events"]
                  if event["script"] == "MeridianSignalTower_HaleTrigger"}
    before_hale = walk(maps, start, summit_flags, moved, cloudstep_closed | hale_cells)
    require(hale_cells and not any(map_id == tower_2f.id for map_id, _, _ in before_hale),
            "Signal Tower: HALE's trigger must cover every way to the stairs")
    resume = map_script(tower).split("script MeridianSignalTower_ResumeOnTrigger {")
    require(len(hale_cells) == 1 and "VAR_TEMP_2, 0: MeridianSignalTower_ResumeOnTrigger" in resume[0]
            and len(resume) == 2
            and "var(VAR_TEMP_3) == {} && var(VAR_TEMP_4) == {}".format(*next(iter(hale_cells))[1:]) in resume[1]
            and "goto(MeridianSignalTower_HaleTrigger)" in resume[1].split("\n}")[0],
            "Signal Tower: a save resumed on HALE's trigger cell must run the trigger on load")
    lark_sight = trainer_sight_tiles(tower_2f, "MeridianSignalTower2F_Lark", "0")
    before_lark = walk(maps, start, summit_flags, moved, cloudstep_closed | lark_sight)
    require(lark_sight <= after_summit and not any(map_id == tower_3f.id for map_id, _, _ in before_lark),
            "Signal Tower: LARK's sight must cover every way to the 3F stairs")
    for area, event in ((tower_3f, "Reset"), (tower_3f, "Pell"), (tower_3f, "WatchLog"),
                        (tower_2f, "Magnet"), (tower_2f, "Board"),
                        (maps["MAP_MERIDIAN_SIGNAL_TOWER_4F"], "Bearing")):
        require(interaction_reachable(area, f"{area.name}_{event}", after_summit),
                f"Signal Tower {event} is unreachable after the Summit Badge")
    icehouse = maps["MAP_MERIDIAN_COLDRUN_ICEHOUSE"]
    for event in ("Mina", "Ice", "ShelfSign", "TreasureStarPiece"):
        require(interaction_reachable(icehouse, f"MeridianColdrunIcehouse_{event}", after_station),
                f"Coldrun Icehouse {event} is unreachable")
    for event in ("Upstream", "Downstream"):
        gauge = next(bg for bg in icehouse.data["bg_events"] if bg["script"] == f"{icehouse.name}_{event}")
        x, y = gauge["x"], gauge["y"]
        approach = {(icehouse.id, x, y + 1)}
        require(not icehouse.walkable(x, y) and approach <= after_station
                and interaction_position_reachable(icehouse, gauge, approach),
                f"Coldrun Icehouse: {event} gauge must be readable from its south side")
    petra = "MeridianColdrunGym_Petra"
    require(interaction_reachable(cold_gym, "MeridianColdrunGym_Winter", after_station)
            and not interaction_reachable(cold_gym, petra, after_station)
            and interaction_reachable(cold_gym, petra, after_intake),
            "Coldrun's winter intake must gate Petra")
    # Moor Road: the warden holds the Highmoor end until the Summit Badge, and the drovers' gate holds
    # the Bellmouth end until it is unlatched from the moor side.
    moor = maps["MAP_MERIDIAN_MOOR_ROAD"]
    moor_before = {(x, y) for map_id, x, y in after_rescue if map_id == moor.id}
    require(moor_before and all(y <= 5 or x >= 34 for x, y in moor_before)
            and not moor.walkable(33, 72) and not moor.walkable(33, 73),
            "Moor Road must stay closed between its gates until the Summit Badge")
    require("setmetatile(33, 72, 0x119, FALSE)" in map_script(moor).split("MAP_SCRIPT_ON_LOAD")[1].split("}")[0]
            and (moor.id, 32, 72) in after_summit and (moor.id, 20, 7) in after_summit,
            "Moor Road must open from Highmoor with the Summit Badge and unlatch from the moor side")
    for event in ("NorthSign", "StonesSign", "SouthSign", "StonesItem", "OutlookItem", "Gate"):
        require(interaction_reachable(moor, f"MeridianMoorRoad_{event}", after_summit),
                f"Moor Road {event} is unreachable after the Summit Badge")
    # Slice 5: the pass crew holds the road until the Glacier Badge; SANDER holds the top of the first
    # stairs and FINN the road below the tunnel mouth; IONA's clearance is reachable after the badge.
    cold_pass = maps["MAP_MERIDIAN_COLDRUN_PASS"]
    crown = maps["MAP_MERIDIAN_CROWN_LANDING"]
    chart = maps["MAP_MERIDIAN_CROWN_LANDING_CHART_HOUSE"]
    pass_before = {(x, y) for map_id, x, y in after_intake if map_id == cold_pass.id}
    require(pass_before and all(x <= 3 for x, y in pass_before),
            "Coldrun Pass must stay closed past the crew until the Glacier Badge")
    sander = trainer_sight_tiles(cold_pass, "MeridianColdrunPass_Sander", "0")
    before_sander = walk(maps, start, glacier_flags, moved, sander)
    require(sander <= after_glacier and not any(m == "MAP_MERIDIAN_PASS_TUNNEL" for m, _, _ in before_sander),
            "Coldrun Pass: SANDER's sight must cover every way up the first stairs")
    finn_crown = trainer_sight_tiles(crown, "MeridianCrownLanding_Finn", "0")
    before_finn = walk(maps, start, glacier_flags, moved, finn_crown)
    require(finn_crown <= after_glacier and not any(m == chart.id for m, _, _ in before_finn),
            "Crown Landing: FINN's sight must cover the road from the tunnel mouth")
    require(interaction_reachable(chart, "MeridianCrownLandingChartHouse_Iona", after_glacier),
            "Crown Landing: IONA is unreachable after the Glacier Badge")
    require(interaction_reachable(chart, "MeridianCrownLandingChartHouse_Clerk", after_glacier),
            "Crown Landing: the chart keeper must be reachable to accept BRIGID's log after the shutdown")
    # The Late Market has three floors (Vic note 60): every counter must be reachable once Crown Landing opens.
    for floor, clerks in (("", ("Clerk", "Loto", "Guide")), ("_2F", ("2F_Clerk", "2F_VitaminClerk")),
                          ("_3F", ("3F_TMClerk", "3F_MintClerk"))):
        market = maps[f"MAP_MERIDIAN_CROWN_LANDING_MARKET{floor}"]
        for clerk in clerks:
            script = f"MeridianCrownLandingMarket{'_' if floor == '' else ''}{clerk}"
            require(interaction_reachable(market, script, after_glacier), f"Crown Landing: {script} is unreachable")
    daycare = maps["MAP_MERIDIAN_CLAYTURN_DAY_CARE"]
    require(interaction_reachable(daycare, "Route117_PokemonDayCare_EventScript_DaycareWoman", after_kiln)
            and interaction_reachable(maps["MAP_MERIDIAN_CLAYTURN"], "MeridianClayturn_DayCareKeeper", after_kiln),
            "Clayturn: both Day Care attendants must be reachable after the Kiln Badge")
    cold_juniors = set().union(*(trainer_sight_tiles(cold_gym, f"MeridianColdrunGym_{name}", "0")
                                 for name in ("Elsie", "Neve", "Ross", "Vail")))
    require(cold_juniors <= after_intake
            and all(interaction_reachable(cold_gym, f"MeridianColdrunGym_{sign}", after_station)
                    for sign in ("Summer", "Winter", "Guide")),
            "Coldrun Gym: both intakes must be reachable before the log and all sights after it")
    require(interaction_reachable(reedbud, "MeridianReedbud_Lever", after_badge), "Sluice wheel unreachable")
    require(not interaction_reachable(reedbud, "MeridianReedbud_Drum", after_badge), "Old drum reachable before the wheel")
    require(interaction_reachable(reedbud, "MeridianReedbud_Drum", after_sluice), "Old drum unreachable after the wheel")
    require(all((pump.id, *mat) in after_sluice for mat in ((4, 13), (5, 13))),
            "The wheel must open the route to both Pump House exit mats")
    for name in ("Noll", "Etta", "Nibs"):
        script = f"MeridianReedbudPumpHouse_{name}"
        require(trainer_sight_tiles(pump, script, pump_crew_gone) <= after_sluice,
                f"Pump House: unreachable sight lane for {name}")
    require((pump.id, 18, 5) in after_sluice and (pump.id, 18, 5) in after_drum,
            "The Pump House desk approach must work before and after reading the drum")
    require(interaction_reachable(pump, "MeridianReedbudPumpHouse_Ether", after_sluice),
            "Pump House Ether is unreachable")
    nursery = "MeridianReedbud_NurseryKeeper"
    require(not interaction_reachable(reedbud, nursery, after_badge)
            and interaction_reachable(reedbud, nursery, after_sluice),
            "Reedbud's south bank must be reachable after lowering the plank")
    require(interaction_reachable(sedge, "MeridianSedgeFlats_Finn", after_reed), "Finn's rematch unreachable")
    require(interaction_reachable(sedge, "MeridianSedgeFlats_Gauge", after_reed), "Sedge Flats gauge unreachable")
    require(interaction_reachable(shed, "MeridianCinderShed_Manifest", after_rematch), "Cinder manifest unreachable")
    require(interaction_reachable(cinder, "MeridianCinderQuay_Cargo", after_rematch), "Cinder pier cache unreachable")
    for area, scripts in (
        (cinder_gym, ("MeridianCinderGym_" + name for name in
                      ("Guide", "Tilda", "Kit", "Pyra", "BurnHeal", "SuperPotion"))),
        (cinder_basement, ("MeridianCinderGym_Clay", "MeridianCinderGymB1F_Asha", "MeridianCinderGymB1F_Dune")),
    ):
        for script in scripts:
            require(interaction_reachable(area, script, after_manifest), f"Unreachable Cinder event: {script}")
    for checkpoint, location in checkpoints.items():
        reached = island_reach if location[0] in GULLS_REST_MAPS else (
            surf_ready if location[0] in LEAGUE_MAPS else after_glacier)
        require(location in reached, f"Unreachable heal point: {checkpoint}")
    for area in source_maps:
        # The station's conditional warps are checked in both well and shutter states above.
        if area.id in DROWNED_GAUGE_FLOORS or area.id in REGI_CHAMBER_MAPS or area.id in OLD_PAIR_MAPS:
            continue
        reachable = island_reach if area.id in GULLS_REST_MAPS else (
            surf_ready if area.id in post_surf_maps else after_glacier)
        for x, y in area.warp_tiles:
            require((area.id, *warp_access_position(area, x, y)) in reachable,
                    f"Unreachable warp in {area.name} at ({x}, {y})")
    gate = maps["MAP_MERIDIAN_BREAKWATER"]
    tern = next(event for event in gate.objects if event["local_id"] == "LOCALID_MERIDIAN_TERN")
    require(tern["flag"] == TERN, "Finn is missing the gate state flag")
    require(any((gate.id, tern["x"] + dx, tern["y"] + dy) in before for dx, dy in DIRECTIONS.values()),
            "Player cannot reach Finn")
    required_interactions = {
        "MAP_MERIDIAN_CAUSEWAY": ("MeridianCauseway_WestGauge", "MeridianCauseway_EastGauge"),
        "MAP_MERIDIAN_SALTWICK": ("MeridianSaltwick_Neri",),
        "MAP_MERIDIAN_SALTWICK_GYM": (
            "MeridianSaltwickGym_Mica", "MeridianSaltwickGym_Flint",
            "MeridianSaltwickGym_Ellis", "MeridianSaltwickGym_Nava",
        ),
        "MAP_MERIDIAN_TIDE_CAVES": (
            "MeridianTideCaves_Warden", "MeridianTideCaves_ShelfCache", "MeridianTideCaves_TideMarks",
        ),
    }
    for map_id, interactions in required_interactions.items():
        for script in interactions:
            require(interaction_reachable(maps[map_id], script, after), f"Unreachable interaction: {script}")
    validate_salt_cuts(maps["MAP_MERIDIAN_SALTWICK_GYM"])
    for map_id, script, stage in (
        ("MAP_MERIDIAN_SALTWICK_BRINE_HOUSE", "MeridianSaltwickBrineHouse_Etta", after),
        (reed_gym, "MeridianReedbudGym_Isla", after_drum),
        (reed_gym, "MeridianReedbudGym_Basil", after_drum),
        (reed_gym, "MeridianReedbudGym_Sorrel", after_drum),
        (reed_gym, "MeridianReedbudGym_Mallow", after_drum),
        (reed_gym, "MeridianReedbudGym_ParalyzeHeal", after_drum),
        (reed_gym, "MeridianReedbudGym_SuperPotion", after_drum),
        ("MAP_MERIDIAN_REEDBUD_FIELD_HOUSE", "MeridianReedbudFieldHouse_Wren", after_badge),
        ("MAP_MERIDIAN_CINDER_CREW_HOUSE", "MeridianCinderCrewHouse_Milo", after_rematch),
        ("MAP_MERIDIAN_KILN_ROAD", "MeridianKilnRoad_Brickmaker", after_kiln),
        ("MAP_MERIDIAN_BELLMOUTH_OFFICE", "MeridianBellmouthOffice_Pell", after_kiln),
    ):
        require(interaction_reachable(maps[map_id], script, stage), f"Unreachable interaction: {script}")
    ledger = "MeridianTideCaves_FenrowLedger"
    require(not interaction_reachable(caves, ledger, after), "Tidepool Cave ledger reachable before badge 1")
    require(interaction_reachable(caves, ledger, after_badge), "Tidepool Cave ledger unreachable after badge 1")
    trail = maps["MAP_MERIDIAN_TIDETOP"]
    for trainer in ("Posy", "Oates", "Percy"):
        script = f"MeridianTidetop_{trainer}"
        require(trainer_sight_tiles(trail, script, "0") <= after_badge, f"Unreachable sight line: {script}")
    for area in source_maps:
        if area is trail or area.name.startswith("MeridianReedcross"):
            for event in area.objects + area.data["bg_events"]:
                label = event.get("script", event.get("flag"))
                require(interaction_position_reachable(area, event, after_badge), f"Unreachable interaction: {label}")
    badge_stages = (
        (0, after), (1, after_drum), (2, after_manifest), (3, after_kiln),
        (4, before_bridge), (5, before_tram), (6, after_rescue), (7, after_station), (8, surf_ready),
        (HALL_OF_FAME_STAGE, ferry_reach),
    )
    dex = validate_dex(source_maps, badge_stages)
    print(f"PASS: {len(maps)} native maps, reciprocal warps and connections, and gates through Coldrun Gym.")
    return dex, source_maps, badge_stages


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--availability", action="store_true", help="print the current regional availability report as Markdown")
    parser.add_argument("--all-advisories", action="store_true", help="print every coordinate flagged by the map audit")
    args = parser.parse_args()
    warning_limit = None if args.all_advisories else 12
    try:
        if args.availability:
            from availability import EVOLUTION_PICKUPS, EVOLUTION_SHOPS, render

            with redirect_stdout(sys.stderr):
                dex, maps, badge_stages = validate(warning_limit)
                source_stages = {}
                for area in maps:
                    if area.name in EVOLUTION_SHOPS:
                        _, _, script = EVOLUTION_SHOPS[area.name]
                    elif area.name in EVOLUTION_PICKUPS:
                        _, script, _ = EVOLUTION_PICKUPS[area.name]
                    else:
                        continue
                    stage = next((count for count, tiles in badge_stages if interaction_reachable(area, script, tiles)), None)
                    require(stage is not None, f"Unreachable evolution item source: {area.name}")
                    source_stages[area.name] = stage
            print(render(ENGINE, GAME, *dex, source_stages))
        else:
            validate(warning_limit)
    except (OSError, ValueError, KeyError, StopIteration) as error:
        print(f"Map validation failed: {error}", file=sys.stderr)
        sys.exit(1)

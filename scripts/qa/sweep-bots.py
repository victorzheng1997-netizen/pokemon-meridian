#!/usr/bin/env python3
"""Run the five native Meridian release-sweep probes on disposable saves."""

from argparse import ArgumentParser
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass
from functools import cache
import importlib.util
from itertools import islice
import json
from pathlib import Path
import re
import struct
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent / "harness"))
from common import ROOT, SAVE, add_build_arguments, emulator, load_pair, output_dir, require
from native import KEYS, NativeGame, load_format, make_fixture, map_id

MODES = ("touch", "continue", "whiteout", "travel", "follower")
DIRECTIONS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
FACE_CODES = {"down": 1, "up": 2, "left": 3, "right": 4}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}
NO_SCRIPT = {None, "0", "0x0", "NULL"}
FOLLOWERS_OFF = "FLAG_SYS_CAVE_BATTLE"
# Gen 3 secure substructure order, from sSubstructOffsets[SUBSTRUCT_TYPE_1].
MOVE_SUBSTRUCT = (1, 1, 2, 3, 2, 3, 0, 0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2)


class SkipCase(Exception):
    """The fixture or selected state cannot exercise this target."""


@dataclass(frozen=True)
class Case:
    label: str
    area: str
    point: tuple
    data: object = None


@dataclass(frozen=True)
class BattleApproach:
    point: tuple
    direction: str
    trigger: str
    trainer_flag: int | None = None


def read_json(path):
    return json.loads(path.read_text())


def add(point, delta, scale=1):
    return point[0] + delta[0] * scale, point[1] + delta[1] * scale


def companion_inventory(engine):
    spec = importlib.util.spec_from_file_location("meridian_softlocks", Path(__file__).with_name("check-softlocks.py"))
    softlocks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(softlocks)
    gates = softlocks.gates
    # Inventory and layout reads must follow the pinned engine, even when the
    # shared source checkout has already moved on to the fix batch.
    gates.MAPS = engine / "data/maps"
    load_validator = gates.load_validator

    def pinned_validator(engine):
        validator = load_validator(engine)
        validator.GAME = engine
        return validator

    gates.load_validator = pinned_validator
    audit = gates.Audit(gates.Program(gates.PORYSCRIPT, engine), engine)
    return audit, softlocks.inventory(audit, engine), softlocks.EscapeGraph


def runtime_offsets(build, folder):
    """Probe RAM layouts using headers from the paired engine, without a ROM build."""
    fields = (
        ("battle_size", "sizeof(struct BattlePokemon)"),
        ("battle_hp", "__builtin_offsetof(struct BattlePokemon, hp)"),
        ("battle_status", "__builtin_offsetof(struct BattlePokemon, status1)"),
        ("battle_moves", "__builtin_offsetof(struct BattlePokemon, moves)"),
        ("battle_pp", "__builtin_offsetof(struct BattlePokemon, pp)"),
        ("cursor_x", "__builtin_offsetof(struct RegionMap, cursorPosX)"),
        ("cursor_y", "__builtin_offsetof(struct RegionMap, cursorPosY)"),
        ("key_pocket", "POCKET_KEY_ITEMS"),
        ("rope_pocket", "I_KEY_ESCAPE_ROPE >= GEN_8 ? POCKET_KEY_ITEMS : POCKET_ITEMS"),
        ("bag_pocket", "__builtin_offsetof(struct BagPosition, pocket)"),
        ("bag_cursor", "__builtin_offsetof(struct BagPosition, cursorPosition)"),
        ("bag_scroll", "__builtin_offsetof(struct BagPosition, scrollPosition)"),
        ("fly_move", "FIELD_MOVE_FLY"),
    )
    source = ('#include "global.h"\n#include "battle.h"\n#include "item_menu.h"\n#include "region_map.h"\n'
              '#include "constants/field_move.h"\n')
    source += "const unsigned offsets[] = {" + ",".join(expr for _, expr in fields) + "};\n"
    obj, raw = folder / "abi.o", folder / "abi.bin"
    build.tool("gcc", "-DMODERN=1", "-DTESTING=0", "-DEMERALD", "-mthumb",
               "-mthumb-interwork", "-mabi=apcs-gnu", "-mtune=arm7tdmi", "-march=armv4t",
               "-std=gnu17", "-iquote", build.engine / "include", "-x", "c", "-", "-c", "-o", obj,
               input=source, text=True, cwd=build.engine)
    build.tool("objcopy", "-O", "binary", "-j", ".rodata", obj, raw)
    return dict(zip((key for key, _ in fields), struct.unpack(f"<{len(fields)}I", raw.read_bytes())))


class SweepGame(NativeGame):
    def write(self, address, value, width=1):
        self.emu.command(f"write {address:x} {width} {value:x}")

    def copy(self, address, data):
        for value, in struct.iter_unpack("<I", data):
            self.write(address, value, 4)
            address += 4

    def callback(self):
        offset, width = self.fmt.field("Main", "callback2")
        return self.number_at(self.addr("gMain") + offset, width) & ~1

    def where_name(self):
        name, point = self.where()
        return self.fmt.maps[name][0], point

    def saveblock(self, kind, field):
        return self.number(f"g{kind}Ptr", 4) + self.fmt.field(kind, field)[0]

    def warp_value(self, field):
        width = self.fmt.field("SaveBlock1", field)[1]
        location, slot, point = self.fmt.warp(self.emu.read(self.saveblock("SaveBlock1", field), width))
        return self.fmt.maps.get(location, (str(location),))[0], slot, point

    def write_warp(self, field, area, point):
        address = self.saveblock("SaveBlock1", field)
        group, number = map_id(self.fmt, area)
        self.write(address, group | (number << 8) | 0xFF0000, 4)
        offset = self.fmt.field("WarpData", "x")[0]
        self.write(address + offset, point[0] | (point[1] << 16), 4)

    def press(self, button, count, pause):
        self.emu.command(f"press {KEYS[button]:x} {count} {pause}")

    def move_one(self, direction):
        origin = self.where()
        for _ in range(22):
            self.step(1, direction)
            if self.where() != origin or not self.idle():
                break
        self.step(28)
        if not self.idle():
            self.step(90)
        return self.where() != origin

    def can_leave(self):
        self.emu.command("save")
        for direction in DIRECTIONS:
            moved = self.move_one(direction)
            state = self.idle() or self.in_battle()
            self.emu.command("load")
            if moved and state:
                return direction
        return None

    def in_battle(self):
        return bool(self.number_at(self.addr("gMain") + 0x439) & 2)

    def objects(self):
        layout = self.fmt.layout["ObjectEvent"]
        size = layout["size"]
        object_count = self.fmt.const["OBJECT_EVENTS_COUNT"]
        data = self.read("gObjectEvents", size * object_count)
        object_id = self.fmt.number(self.read("gPlayerAvatar", self.fmt.layout["PlayerAvatar"]["size"]),
                                    "PlayerAvatar", "objectEventId")
        margin = self.fmt.const["MAP_OFFSET"]
        for i in range(object_count):
            obj = data[i * size:(i + 1) * size]
            if i == object_id or not obj[0] & 1:
                continue
            local = self.fmt.number(obj, "ObjectEvent", "localId")
            x, y = struct.unpack("<hh", self.fmt.read(obj, "ObjectEvent", "currentCoords"))
            yield local, (x - margin, y - margin), bool(int.from_bytes(obj[:4], "little") & 0x4000)

    def live_tile(self, point):
        layout = self.addr("gBackupMapLayout")
        width, height, grid = struct.unpack("<III", self.emu.read(layout, 12))
        margin = self.fmt.const["MAP_OFFSET"]
        x, y = point[0] + margin, point[1] + margin
        if not (0 <= x < width and 0 <= y < height):
            return 0xC00
        return self.number_at(grid + 2 * (y * width + x), 2)

    def give_probe_move(self, move):
        """Set the field-probe move and repair the Gen 3 checksum in the disposable party."""
        box = self.emu.read(self.player_party, self.fmt.layout["BoxPokemon"]["size"])
        personality, trainer = struct.unpack_from("<II", box)
        require(box[19] & 2 and not box[19] & 4, "Field probe needs a non-Egg lead")
        offset, width = self.fmt.field("BoxPokemon", "secure")
        key = personality ^ trainer
        words = [word ^ key for word, in struct.iter_unpack("<I", box[offset:offset + width])]
        slot = MOVE_SUBSTRUCT[personality % 24] * (width // 16)
        words[slot] = (words[slot] & ~0x7FF) | self.fmt.const[move]
        checksum = sum((word & 0xFFFF) + (word >> 16) for word in words) & 0xFFFF
        self.write(self.player_party + self.fmt.field("BoxPokemon", "checksum")[0], checksum, 2)
        self.copy(self.player_party + offset, struct.pack(f"<{len(words)}I", *(word ^ key for word in words)))

    def face_target(self, direction, target):
        """Face an object using controller input and report any movement."""
        avatar = self.read("gPlayerAvatar", self.fmt.layout["PlayerAvatar"]["size"])
        player = self.fmt.number(avatar, "PlayerAvatar", "objectEventId")
        size = self.fmt.layout["ObjectEvent"]["size"]
        offset, width, shift, bits = self.fmt.layout["ObjectEvent"]["fields"]["facingDirection"]
        field = self.number_at(self.addr("gObjectEvents") + player * size + offset, width)
        facing = (field >> shift) & ((1 << bits) - 1)
        if facing == FACE_CODES[direction]:
            return
        origin = self.where()
        self.step(1, direction)
        self.step(22)
        require(self.where() == origin, f"Facing {direction} moved from {origin} toward {target}")

    def settle_scene(self, offsets, battle_keys, *, exit_bag=False):
        cancel_menus = {"CB2_BuyMenu", "CB2_PokeStorage"}
        if exit_bag:
            cancel_menus.add("CB2_BagMenuRun")
        cancel_callbacks = {address & ~1 for name in cancel_menus
                            for address, _, _ in self.build.matching_symbols(name)}
        for _ in range(130):
            if self.in_battle():
                self.resolve_battle(offsets, battle_keys)
                require(self.number("gBattleOutcome") == 1, "interaction test battle did not end in a win")
                return
            if self.callback() in cancel_callbacks or any(self.has_task(name) for name in (
                "Task_BagMenu_HandleInput", "Task_HandleChooseMonInput",
                "Task_HandleMainMenuInput", "Task_PCMainMenu", "Task_ShopMenu",
            )):
                self.press("b", 1, 25)
            elif self.idle():
                return
            else:
                self.press("a", 1, 22)
        raise ValueError(f"event did not return to field, callback {self.callback():#x}")

    def has_task(self, name):
        return bool(self.build.matching_symbols(name)) and self.task(name) is not None

    def resolve_battle(self, offsets, battle_keys, *, lose=False):
        """Drive real battle turns with deterministically depleted test battlers."""
        party_hp = self.fmt.field("Pokemon", "hp")[0]
        party_size = self.fmt.layout["Pokemon"]["size"]
        size = offsets["battle_size"]
        decisive_move = self.fmt.const["MOVE_SPLASH" if lose else "MOVE_DARK_PULSE"]
        already_set_reserves = False
        for _ in range(500):
            if self.idle() and not self.in_battle():
                return
            controllers = struct.unpack("<IIII", self.read("gBattlerControllerFuncs", 16))
            action = next((slot for slot in (0, 2) if (controllers[slot] & ~1) in battle_keys), None)
            if self.in_battle() and action is not None:
                if lose and not already_set_reserves:
                    for i in range(6):
                        self.write(self.player_party + party_size * i + party_hp, 0, 2)
                    already_set_reserves = True
                for slot in ((0, 2) if lose else (1, 3)):
                    address = self.addr("gBattleMons") + slot * size
                    if self.number_at(address + offsets["battle_hp"], 2):
                        self.write(address + offsets["battle_hp"], 1, 2)
                        self.write(address + offsets["battle_status"], 8, 4)
                address = self.addr("gBattleMons") + action * size
                for move in range(4):
                    self.write(address + offsets["battle_moves"] + 2 * move,
                               decisive_move, 2)
                    self.write(address + offsets["battle_pp"] + move, 20)
                cursor = self.number_at(self.addr("gActionSelectionCursor") + action)
                if cursor & 1:
                    self.press("left", 1, 8)
                if cursor & 2:
                    self.press("up", 1, 8)
            elif not lose and self.in_battle() and self.has_task("Task_HandleChooseMonInput"):
                # A forced switch on the victory probe can open the party
                # list with the active mon selected.
                cursor = self.number_at(self.addr("gPartyMenu") + 9)
                if cursor == 0:
                    self.press("right", 1, 10)
            self.press("a", 1, 20)
        outcome = self.number("gBattleOutcome")
        raise ValueError(f"battle did not return at {self.where_name()}, outcome {outcome}, callback "
                         f"{self.callback():#x}, controllers {[hex(current) for current in controllers]}")


class Sweep:
    def __init__(self, args, work):
        self.args, self.work = args, work
        self.build = load_pair(args.rom, args.elf, args.engine)
        self.fmt = load_format(self.build)
        self.offsets = runtime_offsets(self.build, work)
        self.source = args.fixture.read_bytes()
        self.audit, self.inventory, self.escape_graph = companion_inventory(args.engine)
        self.maps = {area.name: area for area in self.audit.original.values()}
        self.map_names = {area.id: area.name for area in self.maps.values()}
        self.flags = {}
        for entry in args.flag:
            name, raw = entry.split("=", 1)
            require(raw in ("0", "1"), f"Flag must end in =0 or =1: {entry}")
            self.flags[self.fmt.const[name]] = raw == "1"
        self.vars = {}
        for entry in args.var:
            name, raw = entry.split("=", 1)
            number, value = self.fmt.const[name], int(raw, 0)
            require(name.startswith("VAR_") and 0 <= value < 0x10000, f"Invalid saved var {entry}")
            self.vars[number] = value
        self.battle_keys = {addr & ~1 for addr, _, _ in self.build.matching_symbols("HandleInputChooseAction")}
        require(self.battle_keys, "Matched ELF has no battle action-controller symbol")
        self.battle_sites = {
            name: [op for op in area["script_sites"] if op["kind"] == "battle script"]
            for name, area in self.inventory["maps"].items()
        }
        self.trainers = self.read_trainer_flags()
        self.wild = self.read_wild_maps()
        self.fly = self.read_fly_targets()
        heal = self.inventory["heal_locations"]
        self.heals = {self.map_names[entry["map"]]: (entry["x"], entry["y"]) for entry in heal}
        require(not args.heal or args.heal in self.heals, f"Unregistered whiteout heal map {args.heal}")
        self.follower_flag = self.fmt.const[FOLLOWERS_OFF]

    def read_trainer_flags(self):
        constants = self.fmt.const
        c = (self.build.engine / "src/battle_setup.c").read_text()
        function = c.split("u16 GetTrainerDefeatFlag(u16 trainerId)", 1)[1].split("static u16 GetTrainerAFlag", 1)[0]
        explicit = dict(re.findall(r"case (TRAINER_\w+):\s*return (FLAG_\w+);", function))
        base = constants["LEGACY_TRAINER_FLAGS_COUNT_EMERALD"]
        bank_two = constants["MERIDIAN_TRAINER_BANK_2_FIRST_ID"]
        flags = {}
        for name, value in constants.items():
            if not name.startswith("TRAINER_MERIDIAN_"):
                continue
            if name in explicit:
                flags[name] = constants[explicit[name]]
            elif constants["MERIDIAN_LENGTH_TRAINER_FIRST"] <= value <= constants["MERIDIAN_LENGTH_TRAINER_LAST"]:
                flags[name] = constants["MERIDIAN_LENGTH_FLAGS_START"] + value - constants["MERIDIAN_LENGTH_TRAINER_FIRST"]
            elif bank_two <= value < constants["TRAINER_MERIDIAN_REMNANT_TERA"]:
                flags[name] = constants["MERIDIAN_TRAINER_FLAGS_2_START"] + value - bank_two
            elif base <= value < bank_two:
                flags[name] = constants["MERIDIAN_TRAINER_FLAGS_START"] + value - base
            elif value < base:
                flags[name] = constants["TRAINER_FLAGS_START"] + value
        return flags

    def read_wild_maps(self):
        table = read_json(self.build.engine / "src/data/wild_encounters.json")
        maps = {}
        for group in table["wild_encounter_groups"]:
            if not group.get("for_maps"):
                continue
            for encounter in group["encounters"]:
                if encounter["map"] not in self.map_names:
                    continue
                name = self.map_names[encounter["map"]]
                for key in ("land_mons", "water_mons", "fishing_mons"):
                    if encounter.get(key):
                        maps.setdefault(name, set()).add(key)
        return maps

    def read_fly_targets(self):
        c = (self.build.engine / "src/region_map.c").read_text()
        sections = {s["id"]: (s["x"] + 1, s["y"] + 2) for s in
                    read_json(self.build.engine / "src/data/region_map/region_map_sections.json")["map_sections"] if "x" in s and "y" in s}
        return {
            self.map_names["MAP_MERIDIAN_" + symbol]:
            (sections["MAPSEC_MERIDIAN_" + section], (int(x), int(y)), self.fmt.const[flag])
            for section, symbol, x, y, flag in re.findall(
                r"MERIDIAN_FLY\((\w+),\s*(\w+),\s*(\d+),\s*(\d+),\s*(FLAG_\w+)\)", c)
        }

    def points(self, name):
        area = self.maps[name]
        reachable = self.reachable_floor(name) if self.args.mode in ("continue", "touch", "follower") else None
        return [(x, y) for y in range(area.height) for x in range(area.width)
                if area.walkable(x, y) and (reachable is None or (x, y) in reachable)]

    @cache
    def entrances(self, name):
        area = self.maps[name]
        v = self.audit.v
        def stand_or_surf(layout, point):
            return layout.walkable(*point) or v.ocean_surfable(layout, *point)

        starts = {v.warp_access_position(area, *point) for point in area.warp_tiles}
        if name in self.heals:
            starts.add(self.heals[name])
        if name in self.fly:
            starts.add(self.fly[name][1])
        for connection in area.connections:
            neighbor_name = self.map_names.get(connection["map"])
            delta = DIRECTIONS.get(connection["direction"])
            if neighbor_name is None or delta is None:
                continue
            neighbor = self.maps[neighbor_name]
            if delta[0]:
                edge = ((0 if delta[0] < 0 else area.width - 1, y) for y in range(area.height))
            else:
                edge = ((x, 0 if delta[1] < 0 else area.height - 1) for x in range(area.width))
            for point in edge:
                other = v.crossing(area, neighbor, connection, *add(point, delta))
                if not (stand_or_surf(area, point) and stand_or_surf(neighbor, other)):
                    continue
                z, other_z = area.elevation(*point), neighbor.elevation(*other)
                if v.compatible_elevations(z, other_z) or {z, other_z} == {1, 3}:
                    starts.add(point)
        # Some rooms are entered directly by an event rather than through a map warp.
        for origin in self.inventory["maps"].values():
            for entry in origin["script_sites"]:
                args = entry["args"]
                if (entry["command"].startswith("warp") and len(args) == 3 and args[0] == area.id
                        and all(arg.isdecimal() for arg in args[1:])):
                    starts.add(tuple(map(int, args[1:])))
        return {point for point in starts if stand_or_surf(area, point)}

    @cache
    def reachable_floor(self, name):
        area = self.maps[name]
        # Conditional objects and gates may be open in another valid story state.
        open_flags = {obj["flag"] for obj in area.objects if obj["flag"] not in ("0", "0x0")}
        open_flags.update(self.audit.v.GATE_TRIGGERS.values())
        entries = self.entrances(name)
        land_entries = {point for point in entries if area.walkable(*point)}
        # Surf-only approaches can reach land on islands and offshore decks.
        graph = self.escape_graph(self.audit.v, {area.id: area}, open_flags, {}, (), surf=not land_entries)
        starts = {node for point in land_entries or entries if (node := graph.move((area.id, *point), None, None))}
        return {(x, y) for _, x, y, _, _ in self.audit.v.flood(starts, graph.neighbors)}

    def standing_point(self, name):
        area = self.maps[name]
        avoid = {(e["x"], e["y"]) for kind in ("coord_events", "object_events", "warp_events")
                 for e in area.data[kind]}
        center = (area.width // 2, area.height // 2)
        return min((p for p in self.points(name) if p not in avoid),
                   key=lambda p: abs(p[0] - center[0]) + abs(p[1] - center[1]), default=None)

    def approaches(self, name, event):
        area = self.maps[name]
        target = event["x"], event["y"]
        compass = {"NORTH": "up", "SOUTH": "down", "EAST": "right", "WEST": "left"}
        facing = compass.get(event.get("player_facing_dir", "").split("_")[-1])
        reachable = self.reachable_floor(name) if self.args.mode in ("touch", "follower") else None
        wanted = int(event.get("elevation", 0))

        def accessible(point):
            return (area.walkable(*point) and (reachable is None or point in reachable)
                    and self.audit.v.compatible_elevations(wanted, area.elevation(*point)))

        for direction, delta in DIRECTIONS.items():
            if facing and facing != direction:
                continue
            point = add(target, delta, -1)
            if accessible(point):
                yield point, direction
            if ("local_id" in event and area.in_bounds(*point)
                    and area.behavior(*point) == self.audit.v.COUNTER):
                across = add(target, delta, -2)
                if accessible(across):
                    yield across, direction
        # A walkable desk can repeat a north-facing script on its back row.
        # The engine still interacts with the event ahead, not the square underfoot.
        if facing == "up" and accessible(target) and any(
            (e["x"], e["y"]) == add(target, DIRECTIONS["up"])
            and e.get("script") == event.get("script")
            and e.get("player_facing_dir") == event["player_facing_dir"]
            for e in area.data["bg_events"]
        ):
            yield target, "up"

    def scene_names(self, name):
        """Include visible entry points and triggers on maps that run movement or scenes."""
        entries = self.inventory["maps"][name]["script_sites"]
        return any(entry["kind"] in ("scripted movement", "scripted scene") for entry in entries)

    def cases(self, names):
        for name in names:
            if self.args.mode == "continue":
                group = (Case(f"cell-{x}-{y}", name, (x, y)) for x, y in self.points(name))
            elif self.args.mode == "whiteout":
                if self.battle_sites[name] or name in self.wild or self.has_trainer(name):
                    group = iter((Case("whiteout", name, self.standing_point(name)),))
                else:
                    group = iter(())
            elif self.args.mode == "travel":
                group = self.travel_cases(name)
            else:
                group = self.touch_cases(name)
            matches = (case for case in group if not self.args.case or re.search(self.args.case, case.label))
            yield from islice(matches, self.args.limit) if self.args.limit is not None else matches

    def has_trainer(self, name):
        return any(e["trainer_type"] != "TRAINER_TYPE_NONE" for e in self.maps[name].objects)

    def touch_cases(self, name):
        follower = self.args.mode == "follower"
        if follower and not self.scene_names(name):
            return
        area = self.maps[name]
        if not follower:
            yield Case("walk", name, self.standing_point(name), ("walk", 0, None, None))
        kinds = ("object_events", "bg_events", "coord_events") if follower else ("object_events", "bg_events")
        for kind in kinds:
            for i, event in enumerate(area.data[kind], 1):
                # Hidden items have no script label. Decorations and inert
                # cutscene objects are still probed for native placement.
                label = f"{kind}-{i}-{event['x']}-{event['y']}"
                for off in ((False, True) if follower else (None,)):
                    suffix = "" if off is None else "-follower-off" if off else "-follower-on"
                    point = next((p for p, _ in self.approaches(name, event)), (event["x"], event["y"]))
                    yield Case(label + suffix, name, point, (kind, i, event, off))
        if follower:
            for hook, script, trigger in self.inventory["maps"][name]["hooks"]:
                for off in (False, True):
                    yield Case(f"{hook}-{script}-follower-{'off' if off else 'on'}", name,
                               self.standing_point(name), ("hook", 0, (hook, script, trigger), off))

    def travel_cases(self, name):
        if name in self.fly:
            for source in self.args.fly_from:
                point = self.standing_point(source)
                yield Case(f"fly-{source}-pre-badge", name, point, (source, False))
                yield Case(f"fly-{source}-post-badge", name, point, (source, True))
        area = self.maps[name]
        if area.data["map_type"] == "MAP_TYPE_UNDERGROUND" or area.data["allow_escaping"]:
            yield Case("escape-rope", name, self.standing_point(name))

    @contextmanager
    def game(self, path, area=None, point=None, flags=None):
        if area:
            data = make_fixture(self.fmt, self.source, area, point, None, self.flags | (flags or {}))
            if self.vars:
                self.seed_vars(data)
            path.write_bytes(data)
        counter, *_ = self.fmt.flash(path.read_bytes())
        with emulator(self.args.runner, self.args.rom, path) as emu:
            yield SweepGame(emu, self.build, self.fmt, self.args.out), counter

    def seed_vars(self, data):
        _, entries, _, _ = self.fmt.flash(data)
        offset, width = self.fmt.field("SaveBlock1", "vars")
        touched = set()
        for number, value in self.vars.items():
            relative = 2 * (number - self.fmt.const["VARS_START"])
            require(0 <= relative < width, f"Variable {number:#x} is outside the saved story bank")
            address = offset + relative
            start = self.fmt.const["SECTOR_ID_SAVEBLOCK1_START"]
            end = self.fmt.const["SECTOR_ID_SAVEBLOCK1_END"]
            sector = next(i for i in range(start, end + 1)
                          if self.fmt.chunks[i][0] <= address < sum(self.fmt.chunks[i]))
            struct.pack_into("<H", data, entries[sector] + address - self.fmt.chunks[sector][0], value)
            touched.add(sector)
        for sector in touched:
            base, size = entries[sector], self.fmt.chunks[sector][1]
            checksum = SAVE["checksum"](data[base:base + size])
            struct.pack_into("<H", data, base + self.fmt.field("SaveSector", "checksum")[0], checksum)

    @contextmanager
    def continued(self, path, capture, area=None, point=None, flags=None):
        with self.game(path, area, point, flags) as (game, counter):
            try:
                game.continue_game(counter)
                yield game
            except SkipCase:
                raise
            except Exception:
                game.emu.capture(capture)
                raise

    def continue_cell(self, case, path, capture):
        request = (case.area, case.point)
        with self.continued(path, capture, *request) as game:
            start = game.where_name()
            if start != request:
                require(game.can_leave(), f"engine redirected pending {request} to stuck position {start}")
                self.reach_redirected_cell(game, case, start)
            if game.live_tile(case.point) & 0xC00:
                raise SkipCase(f"cell is solid in fixture's live layout: {request}")
            if any(local < 0xFD and pos == case.point and not invisible
                   for local, pos, invisible in game.objects()):
                raise SkipCase(f"an active object occupies {request}")
            require(game.can_leave(), f"cannot move from requested position {request}")
            # Safari and native facility rooms explicitly restrict the Save menu.
            count = game.number("gSaveCounter", 4)
            game.tap("start", 29)
            actions = game.read("sCurrentStartMenuActions", game.number("sNumStartMenuActions"))
            game.tap("b", 30)
            if 5 not in actions:
                raise SkipCase(f"normal Save menu is disabled at {request}")
            game.save(count)
        landings = []
        for _ in range(2):
            with self.continued(path, capture) as game:
                landed = game.where_name()
                require(game.can_leave(), f"native Save reload cannot move from {landed}")
                landings.append(landed)
        require(landings[0] == landings[1], f"repeated Continues disagree: {landings}")
        return f"native Save and two movable Continues: {landings[0]}"

    def reach_redirected_cell(self, game, case, start):
        name, point = start
        route_maps = {name, case.area}
        cinder = {"MeridianCinderGym", "MeridianCinderGymB1F"}
        if route_maps & cinder:
            if not route_maps <= cinder:
                raise SkipCase(f"returned to a different story entrance at {start}")
            route_maps = cinder
        elif name != case.area:
            raise SkipCase(f"returned to a different story entrance at {start}")
        areas = {self.maps[n].id: self.maps[n] for n in route_maps}
        visible = {self.fmt.const.get(obj["flag"]) for area in areas.values() for obj in area.objects}
        hidden = {key for key in visible if key is not None and game.flag(key)}
        flags = {obj["flag"] for area in areas.values() for obj in area.objects
                 if self.fmt.const.get(obj["flag"]) in hidden}
        graph = self.escape_graph(self.audit.v, areas, flags, {}, ())
        route = graph.route((self.maps[name].id, *point), (self.maps[case.area].id, *case.point))
        if route is None:
            raise SkipCase(f"engine redirected pending position to movable {start}; no native path to requested cell")
        for delta, (area, x, y) in route:
            direction = next(d for d, vector in DIRECTIONS.items() if vector == delta)
            game.move_one(direction)
            if not game.idle():
                game.step(200)
            if self.args.mode == "whiteout" and game.in_battle() and game.where_name()[0] == case.area:
                return
            if game.where_name() != (self.map_names[area], (x, y)) or not game.idle():
                raise SkipCase(f"native route interrupted at {game.where_name()} before {case.area} {case.point}")

    def walk_face(self, game, name, point, direction, target):
        """Enter the approach square while facing the target, or turn into a solid object."""
        here, at = game.where_name()
        require(here == name, f"Continue entered {here} instead of {name}")
        if at == point:
            game.face_target(direction, target)
            return
        route = self.walk_to(game, name, point)
        if route is None:
            raise SkipCase(f"no sampled route to approach {point} from redirected Continue {at}")
        if not route or route[-1][0] != direction:
            game.face_target(direction, target)

    def walk_to(self, game, name, point):
        area = self.maps[name]
        blocks = {p for local, p, hidden in game.objects() if local < 0xFD and not hidden}
        blocks.update(area.warp_tiles)
        route = self.short_path(area, game.where_name()[1], point, blocks)
        if route is None:
            return None
        for key, expected in route:
            game.move_one(key)
            if game.where_name() != (name, expected) or not game.idle():
                raise SkipCase(f"native route interrupted at {game.where_name()}, target {point}")
        return route

    def short_path(self, area, start, end, blocks):
        queue = deque([(start, ())])
        seen = {start}
        while queue:
            point, route = queue.popleft()
            if point == end:
                return route
            for d, delta in DIRECTIONS.items():
                q = add(point, delta)
                if q in seen or q in blocks or not area.walkable(*q):
                    continue
                if not self.audit.v.compatible_elevations(area.elevation(*point), area.elevation(*q)):
                    continue
                seen.add(q)
                queue.append((q, route + ((d, q),)))
        return None

    def touch(self, case, path, capture):
        if case.point is None:
            raise SkipCase("no floor reachable from a registered entrance")
        kind, i, event, followers_off = case.data
        flags = {} if followers_off is None else {self.follower_flag: followers_off}
        name = case.area
        if kind == "walk":
            with self.continued(path, capture, name, case.point) as game:
                require(game.where_name()[0] == name, f"map load displaced player to {game.where_name()}")
                direction = game.can_leave()
                require(direction, f"no movement from {game.where_name()}")
                return f"from {game.where_name()}, native {direction} step worked"
        if kind == "hook":
            hook, script, trigger = event
            if hook not in ("MAP_SCRIPT_ON_TRANSITION", "MAP_SCRIPT_ON_LOAD", "MAP_SCRIPT_ON_RESUME"):
                raise SkipCase(f"{hook} {script}: requires in-story trigger {trigger}")
            with self.continued(path, capture, name, case.point, flags) as game:
                self.require_follower_setting(game, followers_off)
                require(game.can_leave(), f"controls stuck after {hook} {script}")
                return f"hook boot and movable at {game.where_name()}; {script}"
        target = (event["x"], event["y"])
        approaches = list(self.approaches(name, event))
        if not approaches:
            raise SkipCase(f"no matching-elevation land approach for {target}")
        attempts = []
        for approach, direction in approaches:
            previous = add(approach, DIRECTIONS[direction], -1)
            area = self.maps[name]
            route_from_behind = (area.walkable(*previous) and previous in self.reachable_floor(name)
                                 and previous not in area.warp_tiles)
            context = self.continued(path, capture, name, previous if route_from_behind else approach, flags)
            with context as game:
                self.require_follower_setting(game, followers_off)
                if game.where_name()[0] != name:
                    attempts.append(f"fixture redirected to {game.where_name()}")
                    continue
                if kind == "object_events":
                    local = event.get("local_id", str(i))
                    local = self.fmt.const.get(local, int(local) if local.isdigit() else i)
                    native = next(((p, hidden) for key, p, hidden in game.objects() if key == local), None)
                    if native is None or native[1]:
                        attempts.append(f"object {local} absent at {approach}")
                        continue
                    point, _ = native
                    require(not game.live_tile(point) & 0xC00, f"active object {local} in solid cell {point}")
                    if point != target:
                        attempts.append(f"object {local} moved from {target} to {point}")
                        continue
                try:
                    self.walk_face(game, name, approach, direction, target)
                except (ValueError, SkipCase) as exc:
                    attempts.append(str(exc))
                    continue
                if kind == "coord_events":
                    game.move_one(direction)
                else:
                    game.tap("a", 38)
                reacted = not game.idle() or game.where_name() != (name, approach)
                if not reacted and (event.get("script") not in NO_SCRIPT or event.get("type") == "hidden_item"):
                    attempts.append(f"no script response from {approach} facing {direction}")
                    continue
                game.settle_scene(self.offsets, self.battle_keys)
                self.require_follower_setting(game, followers_off)
                require(game.can_leave(), f"controls or movement stuck after interaction at {game.where_name()}")
                party_follower = any(local == 0xFE and not hidden for local, _, hidden in game.objects())
                return (f"{kind} {target} from {approach} {direction}: returned to field at {game.where_name()}; "
                        f"party follower visible={party_follower}")
        detail = "; ".join(attempts)
        if kind == "coord_events" or all("absent" in attempt or "moved" in attempt for attempt in attempts):
            raise SkipCase(f"fixture did not activate {target}: {detail}")
        raise ValueError(f"no suitable native interaction for {target}: {detail}")

    def require_follower_setting(self, game, expected):
        if expected is not None:
            require(game.flag(self.follower_flag) == expected, "follower option did not persist")

    @cache
    def battle_commands(self, label):
        program = self.audit.program
        pc = program.labels.get(label)
        if pc is None:
            return ()
        pending, seen, commands = [pc], set(), []
        stops = {"return", "end", "stop", "killscript"}
        while pending:
            pc = pending.pop()
            if pc in seen or not 0 <= pc < len(program.code):
                continue
            seen.add(pc)
            op = program.code[pc]
            if op.op in stops:
                continue
            if op.op in ("call", "goto") or op.op.startswith(("call_if", "goto_if")):
                if op.args and op.args[-1] in program.labels:
                    pending.append(program.labels[op.args[-1]])
            if op.op != "goto":
                pending.append(pc + 1)
            if op.op.startswith("trainerbattle") or op.op in {
                "setwildbattle", "dowildbattle", "settagbattle", "dotagbattle",
                "setmultitrainerbattle", "multi_do_fixed",
            }:
                commands.append(op)
        return tuple(commands)

    def event_battles(self, name):
        area = self.maps[name]
        for field in ("object_events", "coord_events", "bg_events"):
            for event in area.data[field]:
                battles = self.battle_commands(event.get("script", ""))
                if not battles:
                    continue
                trainer = next((arg for op in battles for arg in op.args if arg in self.trainers), None)
                trigger = "step" if field == "coord_events" else "interact"
                for point, direction in self.approaches(name, event):
                    yield BattleApproach(point, direction, trigger, self.trainers.get(trainer))

    def wild_attempts(self, name):
        kinds = self.wild.get(name, ())
        area = self.maps[name]
        for point in self.points(name):
            if "land_mons" in kinds and area.land_encounter(*point):
                for direction, delta in DIRECTIONS.items():
                    other = add(point, delta)
                    if area.walkable(*other) and area.land_encounter(*other):
                        yield BattleApproach(point, direction, "land")
                        break
            if "water_mons" in kinds or "fishing_mons" in kinds:
                for direction, delta in DIRECTIONS.items():
                    if not self.audit.v.ocean_surfable(area, *add(point, delta)):
                        continue
                    if "water_mons" in kinds:
                        yield BattleApproach(point, direction, "surf")
                    if "fishing_mons" in kinds:
                        yield BattleApproach(point, direction, "fish")

    def trigger_battle(self, game, approach):
        point, direction, trigger = approach.point, approach.direction, approach.trigger
        if trigger in ("interact", "fish", "surf"):
            try:
                game.face_target(direction, add(point, DIRECTIONS[direction]))
            except ValueError:
                return False
        if trigger == "interact":
            game.tap("a", 35)
        elif trigger == "step":
            game.move_one(direction)
        elif trigger == "surf":
            game.give_probe_move("MOVE_SURF")
            game.tap("a", 22)
            for _ in range(55):
                if game.in_battle() or game.idle():
                    break
                game.tap("a", 30)
            if game.where()[1] == point and not game.in_battle():
                return False
        elif trigger == "fish":
            self.register_key_item(game, "ITEM_SUPER_ROD")
            for _ in range(4):
                game.tap("select", 30)
                for _ in range(85):
                    if game.in_battle() or game.idle():
                        break
                    game.tap("a", 14)
                if game.in_battle():
                    return True
            return False

        if trigger in ("land", "surf"):
            for step in range(52):
                if not game.idle() or game.in_battle():
                    break
                # Alternate along the grass strip or from the Surf landing
                # through deeper water, without crossing a map boundary.
                next_key = direction if step % 2 == 0 else OPPOSITE[direction]
                game.move_one(next_key)
        for _ in range(40):
            if game.in_battle() or game.idle():
                return game.in_battle()
            game.tap("a", 22)
        return False

    def whiteout(self, case, path, capture):
        name = case.area
        response = []
        candidates = self.wild_attempts(name)
        groups = {"land": [], "surf": [], "fish": []}
        for approach in candidates:
            if len(groups[approach.trigger]) < 5:
                groups[approach.trigger].append(approach)
        attempts = list(islice(self.event_battles(name), 12)) + [a for group in groups.values() for a in group]
        if not attempts:
            raise SkipCase("battle requires an available scene, field encounter or battle-ready fixture")
        for approach in attempts:
            flag = approach.trainer_flag
            flags = {flag: False} if flag is not None else {}
            point = approach.point
            with self.continued(path, capture, name, point, flags) as game:
                if game.where_name() != (name, point):
                    try:
                        self.reach_redirected_cell(game, Case(case.label, name, point), game.where_name())
                    except SkipCase as exc:
                        response.append(str(exc))
                        continue
                if self.args.heal:
                    game.write_warp("lastHealLocation", self.args.heal, self.heals[self.args.heal])
                heal, _, expected_point = game.warp_value("lastHealLocation")
                if name.startswith("MeridianLeague") and name not in ("MeridianLeagueGate", "MeridianLeagueLobby"):
                    heal, expected_point = "MeridianLeagueLobby", self.heals["MeridianLeagueLobby"]
                if not game.in_battle() and not self.trigger_battle(game, approach):
                    response.append(f"no {approach.trigger} battle from {point} via {approach.direction}")
                    continue
                try:
                    game.resolve_battle(self.offsets, self.battle_keys, lose=True)
                except ValueError as exc:
                    raise ValueError(f"{name} {point} {approach.trigger} {approach.direction}: {exc}") from exc
                actual, landing = game.where_name()
                require(game.number("gBattleOutcome") == 2, f"expected loss, battle outcome {game.number('gBattleOutcome')}")
                require((actual, landing) == (heal, expected_point),
                        f"whiteout returned {actual} {landing}, expected {heal} {expected_point}")
                require(game.can_leave(), f"cannot leave whiteout respawn {actual} {landing}")
                return f"native loss at {name} {point}; respawn {actual} {landing}; heal record {expected_point}"
        raise SkipCase("; ".join(response))

    def escape_target(self, cave):
        queue = deque([cave])
        seen = {cave}
        while queue:
            name = queue.popleft()
            for warp in self.maps[name].warps:
                other = self.map_names.get(warp["dest_map"])
                if not other or other in seen:
                    continue
                area = self.maps[other]
                slot = int(warp["dest_warp_id"])
                if area.data["map_type"] in ("MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_ROUTE"):
                    if 0 <= slot < len(area.warps):
                        entry = area.warps[slot]
                        # UpdateEscapeWarp normally saves one square south of the exterior warp.
                        x, y = entry["x"], entry["y"] + 1
                        if area.walkable(x, y):
                            return other, (x, y)
                else:
                    seen.add(other)
                    queue.append(other)
        return None

    def ensure_bag_item(self, game, item_name, pocket_id, *, first_slot=False):
        item = self.fmt.const[item_name]
        pocket = game.addr("gBagPockets") + pocket_id * 8
        slots, count = game.number_at(pocket, 4), game.number_at(pocket + 4, 2) & 1023
        require(count > 0, f"Bag pocket {pocket_id} is absent")
        current = struct.unpack(f"<{count}I", game.emu.read(slots, 4 * count))
        index = next((i for i, slot in enumerate(current) if slot & 0xFFFF == item), None)
        if index is not None:
            stack = current[index]
        else:
            index = next((i for i, slot in enumerate(current) if slot & 0xFFFF == 0), count - 1)
            key = game.number_at(game.saveblock("SaveBlock2", "encryptionKey"), 2)
            stack = item | ((1 ^ key) << 16)
        if first_slot and index:
            game.write(slots + index * 4, current[0], 4)
            index = 0
        game.write(slots + index * 4, stack, 4)
        return item

    def register_key_item(self, game, item_name):
        item = self.ensure_bag_item(game, item_name, self.offsets["key_pocket"])
        game.write(game.saveblock("SaveBlock1", "registeredItem"), item, 2)

    def use_escape_rope(self, game):
        pocket = self.offsets["rope_pocket"]
        item = self.ensure_bag_item(game, "ITEM_ESCAPE_ROPE", pocket, first_slot=True)
        bag = game.addr("gBagPosition")
        game.write(bag + self.offsets["bag_pocket"], pocket)
        for position in ("bag_cursor", "bag_scroll"):
            game.write(bag + self.offsets[position] + 2 * pocket, 0, 2)
        self.start_menu_pick(game, 2)  # MENU_ACTION_BAG
        game.wait(lambda: game.has_task("Task_BagMenu_HandleInput"), None, 12, 60)
        game.step(25)
        game.tap("a", 35)
        require(game.number("gSpecialVar_ItemId", 2) == item, "Bag did not select Escape Rope")
        game.tap("a", 35)  # USE

    def escape(self, case, path, capture):
        with self.continued(path, capture, case.area, case.point) as game:
            start = game.where_name()
            require(start[0] == case.area, f"Continue redirects from cave to {start}")
            can_escape = self.maps[case.area].data["allow_escaping"]
            target = self.escape_target(case.area)
            if can_escape and target is None:
                raise SkipCase("no outdoor entrance warp found for the Escape Rope return probe")
            if target:
                game.write_warp("escapeWarp", *target)
            self.use_escape_rope(game)
            game.settle_scene(self.offsets, self.battle_keys, exit_bag=True)
            expected = target if can_escape else start
            require(game.where_name() == expected, f"Escape Rope from {start} landed at {game.where_name()}, expected {expected}")
            require(game.can_leave(), f"softlock after Escape Rope at {expected}")
            return f"Escape Rope {'landed at' if can_escape else 'refused at'} {expected}"

    def start_menu_pick(self, game, action):
        game.tap("start", 35)
        actions = game.read("sCurrentStartMenuActions", game.number("sNumStartMenuActions"))
        require(action in actions, f"start menu {list(actions)} has no action {action}")
        desired = actions.index(action)
        for _ in range(len(actions) + 1):
            cursor = game.number("sStartMenuCursorPos")
            if cursor == desired:
                game.tap("a", 45)
                return
            game.tap("up" if cursor > desired else "down", 20)
        raise ValueError(f"could not select start menu action {action}")

    def fly_menu_action(self):
        text = (self.build.engine / "src/party_menu.c").read_text()
        enum = next(block for block in re.findall(r"enum\s*\{([^}]+)\}", text) if "MENU_FIELD_MOVES" in block)
        clean = re.sub(r"//[^\n]*", "", enum)
        return [part.strip().split(" =")[0] for part in clean.split(",")].index("MENU_FIELD_MOVES") + self.offsets["fly_move"]

    def open_fly(self, game):
        game.give_probe_move("MOVE_FLY")
        self.start_menu_pick(game, 1)
        game.wait(lambda: game.has_task("Task_HandleChooseMonInput"), None, 14, 45)
        game.step(45)
        game.wait(lambda: game.has_task("Task_HandleSelectionMenuInput"), "a", 20, 12)
        # The pinned party UI stores eight action IDs followed by the count.
        pointer = game.number("sPartyMenuInternal", 4)
        actions, count = game.emu.read(pointer + 15, 8), game.number_at(pointer + 23)
        action = self.fly_menu_action()
        require(action in actions[:count], f"Fly is missing from lead action menu {list(actions[:count])}")
        desired = actions.index(action)
        # InitMenuInUpperLeftCorner starts this action list at index zero.
        if desired:
            game.press("down", desired, 20)
        game.tap("a", 108)

    def coordinate_cursor(self, game, target):
        pointer = game.number("sRegionMap", 4)
        require(pointer, "Fly map has no cursor state")
        def xy():
            return tuple(game.number_at(pointer + self.offsets["cursor_" + axis], 2) for axis in ("x", "y"))

        last = xy()
        for _ in range(80):
            point = xy()
            if point == target:
                return
            if point[0] != target[0]:
                direction = "left" if point[0] > target[0] else "right"
            else:
                direction = "up" if point[1] > target[1] else "down"
            game.tap(direction, 14)
            last = point
        raise ValueError(f"cannot navigate Fly cursor from {last} to {target}; at {xy()}")

    def fly_case(self, case, path, capture):
        source, unlocked = case.data
        cursor, arrival, visited = self.fly[case.area]
        flags = {self.fmt.const["FLAG_BADGE05_GET"]: unlocked, visited: True}
        with self.continued(path, capture, source, case.point, flags) as game:
            require(game.where_name()[0] == source, f"Fly source redirected to {game.where_name()}")
            self.open_fly(game)
            if not unlocked:
                require(game.has_task("Task_ReturnToChooseMonAfterText"), "Fly did not show Badge 5 refusal")
                game.press("b", 5, 32)
                if not game.idle():
                    game.press("b", 5, 32)
                require(game.idle() and game.where_name()[0] == source, "cannot return to field after Fly refusal")
                return f"Fly denied before Badge 5 at {source}"
            game.wait(lambda: game.callback() == game.addr("CB2_FlyMap"), None, 14, 45)
            self.coordinate_cursor(game, cursor)
            game.tap("a", 100)
            game.settle_scene(self.offsets, self.battle_keys)
            expected = case.area, arrival
            require(game.where_name() == expected, f"Fly landed at {game.where_name()}, expected {expected}")
            require(game.can_leave(), f"cannot move after Fly to {expected}")
            return f"Fly from {source} to {expected} after Badge 5"

    def execute(self, number, case):
        filename = f"{number:06d}-{case.area}-{case.label}"
        path = self.work / (filename + ".sav")
        capture = self.args.out / (filename + ".png")
        actions = {"continue": self.continue_cell, "whiteout": self.whiteout,
                   "touch": self.touch, "follower": self.touch,
                   "travel": self.escape if case.data is None else self.fly_case}
        try:
            detail = actions[self.args.mode](case, path, capture)
            status = "PASS"
        except SkipCase as exc:
            status, detail = "SKIP", str(exc)
        except (ValueError, RuntimeError, OSError) as exc:
            status, detail = "FAIL", str(exc)
        finally:
            path.unlink(missing_ok=True)
        return {"status": status, "map": case.area, "point": case.point, "case": case.label,
                "detail": detail, "frame": capture.name if capture.exists() else None}


def map_name(value):
    return value if value.startswith("Meridian") else "Meridian" + value


def parse_args():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    add_build_arguments(parser)
    parser.add_argument("--runner", required=True, type=Path, help="compiled harness/mgba-batch.c")
    parser.add_argument("--fixture", required=True, type=Path, help="read-only input save; uses disposable copies")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--case", help="only case labels matching this regular expression")
    parser.add_argument("--var", action="append", default=[], help="override saved VAR_NAME=VALUE in the copy")
    parser.add_argument("--heal", type=map_name, help="set the last clinic for whiteout probes")
    parser.add_argument("--map", action="append", type=map_name, help="repeat to restrict targets")
    parser.add_argument("--limit", type=int, help="first N cases per map for a smoke pass")
    parser.add_argument("--jobs", type=int, default=4, help="number of simultaneous emulator processes")
    parser.add_argument("--flag", action="append", default=[], help="override FLAG_NAME=0 or FLAG_NAME=1 in the copy")
    parser.add_argument("--fly-from", action="append", type=map_name,
                        help="repeat to set Fly origins (defaults to Breakwater, Bellmouth and Crown Landing)")
    args = parser.parse_args()
    if args.jobs < 1 or (args.limit is not None and args.limit < 1):
        parser.error("--jobs and --limit must be positive")
    args.fly_from = args.fly_from or ["MeridianBreakwater", "MeridianBellmouth", "MeridianCrownLanding"]
    args.rom, args.runner = args.rom.resolve(), args.runner.resolve()
    args.engine, args.out = args.engine.resolve(), output_dir(args.out)
    return args


def main():
    args = parse_args()
    log_path = args.out / f"{args.mode}.jsonl"
    require(not log_path.exists(), f"Use a new output directory for this run: {log_path} exists")
    with TemporaryDirectory(prefix="sweep-", dir=args.out) as folder:
        sweep = Sweep(args, Path(folder))
        maps = args.map or sorted(sweep.maps)
        require(set(maps) <= sweep.maps.keys(), f"Unknown maps: {set(maps) - sweep.maps.keys()}")
        require(set(args.fly_from) <= sweep.maps.keys(), f"Unknown Fly origins: {set(args.fly_from) - sweep.maps.keys()}")
        cases = list(sweep.cases(maps))
        require(cases, "No bot cases match the selected maps")
        totals = Counter()
        with log_path.open("x", buffering=1) as log, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for first in range(0, len(cases), max(args.jobs * 4, 1)):
                group = enumerate(cases[first:first + args.jobs * 4], first + 1)
                for result in pool.map(lambda pair: sweep.execute(*pair), group):
                    totals[result["status"]] += 1
                    log.write(json.dumps(result) + "\n")
    print(f"{args.mode}: {len(cases)} cases, {dict(totals)} | {log_path}")
    return int(bool(totals["FAIL"]) or not totals["PASS"])


if __name__ == "__main__":
    raise SystemExit(main())

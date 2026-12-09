#!/usr/bin/env python3
"""Extract and check the save contract of a built Meridian engine."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from guide.rom import ROOT, ROM_BASE, find_toolchain_bin

DEFAULT_ENGINE = ROOT / ".local/engine"
DEFAULT_LOCK = ROOT / "docs/phase7/save_lock.json"
SCHEMA_VERSION = 2
BLOCKED = "#"
UNUSED_FLAG = re.compile(r"FLAG_UNUSED_(0x[\dA-Fa-f]+)$")
# Keep this list in step with GetMeridianGymEntranceMap in the engine.
GYM_WALKABILITY_EXCEPTIONS = frozenset(
    "Meridian" + name for name in (
        "SaltwickGym", "ReedbudGym", "CinderGym", "BellmouthGym", "WrackfordGym",
        "CopperholdGym", "HighmoorGym", "ColdrunGym", "WrackfordGymArena",
        "ColdrunGymB1F", "CinderGymB1F",
    )
)

PREFIXES = {
    "flags": "FLAG_", "vars": "VAR_", "trainers": "TRAINER_",
    "frontier_trainers": "FRONTIER_TRAINER_", "rematch_ids": "REMATCH_",
    "items": "ITEM_", "species": "SPECIES_", "moves": "MOVE_",
    "national_dex": "NATIONAL_DEX_", "layout_ids": "LAYOUT_", "map_script_types": "MAP_SCRIPT_",
    "local_id_constants": "LOCALID_",
}
CONTRACT_CONSTANTS = """
    FLAGS_COUNT VARS_START VARS_COUNT SPECIAL_FLAGS_START SPECIAL_FLAGS_END
    SPECIAL_VARS_START DAILY_FLAGS_START DAILY_FLAGS_END
    TRAINER_FLAGS_START TRAINER_FLAGS_END LEGACY_TRAINER_FLAGS_COUNT_EMERALD
    MERIDIAN_TRAINER_BANK_2_FIRST_ID MERIDIAN_TRAINER_FLAGS_START MERIDIAN_TRAINER_FLAGS_END
    MERIDIAN_TRAINER_FLAGS_2_START MERIDIAN_TRAINER_FLAGS_2_END
    MERIDIAN_DOUBLE_REMATCH_FLAGS_START MERIDIAN_DOUBLE_REMATCH_FLAGS_END
    MERIDIAN_STARTER_TURTWIG MERIDIAN_STARTER_FENNEKIN MERIDIAN_STARTER_FROAKIE
    FLAG_SYS_POKEMON_GET CONTINUE_GAME_WARP MAP_DYNAMIC MAP_UNDEFINED
    WARP_ID_NONE WARP_ID_DYNAMIC WARP_ID_SECRET_BASE OBJ_KIND_CLONE
    TRAINERS_COUNT_EMERALD REMATCH_TABLE_ENTRIES ITEM_LIST_END
    SECTOR_DATA_SIZE SAVE_BLOCK_3_CHUNK_SIZE SECTOR_SIZE SECTOR_SIGNATURE
    NUM_SAVE_SLOTS NUM_SECTORS_PER_SLOT SECTORS_COUNT SECTOR_ID_SAVEBLOCK2
    SECTOR_ID_SAVEBLOCK1_START SECTOR_ID_SAVEBLOCK1_END SECTOR_ID_PKMN_STORAGE_START
    SECTOR_ID_PKMN_STORAGE_END SECTOR_ID_HOF_1 SECTOR_ID_HOF_2
    SECTOR_ID_TRAINER_HILL SECTOR_ID_RECORDED_BATTLE SPECIAL_SECTOR_SENTINEL
    OBJECT_EVENTS_COUNT NUM_TASKS MAP_OFFSET TEMP_FLAGS_END TEMP_VARS_START TEMP_VARS_END
    MAPGRID_COLLISION_MASK MAPGRID_ELEVATION_MASK MAPGRID_ELEVATION_SHIFT MAPGRID_UNDEFINED
""".split()
# The length pass adds one permanent bank without expanding SaveBlock1's flag
# array. These constants are absent from the paired RC1 and FB13 headers.
LENGTH_BANK_CONSTANTS = {
    "MERIDIAN_LENGTH_FLAGS_START": 0x960,
    "MERIDIAN_LENGTH_FLAGS_END": 0x99F,
    "MERIDIAN_LENGTH_TRAINER_FIRST": 1073,
    "MERIDIAN_LENGTH_TRAINER_LAST": 1107,
}
LENGTH_BANK_FIELD = "meridianLengthFlags"
RELAY_FLAG_END = 0x9DF
RELAY_SWITCH_VAR = "VAR_MERIDIAN_COPPERHOLD_LAST_SWITCH"
RELAY_SWITCH_FIELD = "copperholdLastSwitch"
DEXNAV_EXTRA_FIELD = "dexNavSearchLevelsExtra"
STORY_BANK_CONSTANTS = {
    "MERIDIAN_STORY_FLAGS_START": 0x9E0,
    "MERIDIAN_STORY_FLAGS_END": 0x9EF,
}
STORY_BANK_FIELD = "meridianStoryFlags"
OPTIONAL_BANK_CONSTANTS = LENGTH_BANK_CONSTANTS.keys() | STORY_BANK_CONSTANTS.keys()
SAVED_STRUCTS = """
    SaveBlock1 SaveBlock2 SaveBlock3 PokemonStorage Bag ItemSlot Pokemon BoxPokemon
    PokemonSubstruct0 PokemonSubstruct1 PokemonSubstruct2 PokemonSubstruct3
    Pokedex Coords16 WarpData ObjectEvent ObjectEventTemplate SaveSector
""".split()
RUNTIME_STRUCTS = "MapHeader MapLayout MapEvents WarpEvent Main PlayerAvatar Task Time RematchTrainer TmHmIndexKey Weather".split()
PROBE_HEADERS = """
    global.h pokemon.h pokemon_storage_system.h save.h save_location.h task.h fieldmap.h item.h battle_setup.h field_weather.h
    constants/flags.h constants/vars.h constants/trainers.h constants/items.h
    constants/species.h constants/moves.h constants/pokedex.h constants/maps.h
    constants/map_scripts.h constants/map_event_ids.h constants/event_objects.h constants/layouts.h
    constants/weather.h
""".split()


class Build:
    def __init__(self, elf, engine):
        self.elf = elf.resolve()
        self.engine = engine.resolve()
        self.tools = find_toolchain_bin(engine)
        listing = self.tool("nm", "-S", self.elf, text=True)
        self.symbols = defaultdict(set)
        for line in listing.splitlines():
            parts = line.split()
            if len(parts) not in (3, 4):
                continue
            address, *size, kind, name = parts
            # File-local functions can share a name. Identical assembler aliases
            # such as NULL can share the entire record.
            self.symbols[name].add((int(address, 16), int(size[0], 16) if size else 0, kind))
        with TemporaryDirectory() as folder:
            binary = Path(folder) / "image.bin"
            self.tool("objcopy", "-O", "binary", self.elf, binary)
            self.image = binary.read_bytes()

    def tool(self, executable, *args, **kwargs):
        return subprocess.check_output([self.tools / f"arm-none-eabi-{executable}", *args], **kwargs)

    def matching_symbols(self, name):
        prefix = name + ".lto_priv."
        return {row for key, rows in self.symbols.items() if key == name or key.startswith(prefix)
                for row in rows}

    def symbol(self, name):
        matches = self.symbols.get(name) or self.matching_symbols(name)
        if len(matches) == 1:
            return next(iter(matches))
        raise ValueError(f"Missing or ambiguous ELF symbol {name}")

    def address(self, name):
        return self.symbol(name)[0]

    def read(self, address, fmt):
        offset = address - ROM_BASE
        if offset < 0 or offset + struct.calcsize(fmt) > len(self.image):
            raise ValueError(f"ELF ROM address out of bounds: {address:#x}")
        return struct.unpack_from(fmt, self.image, offset)

    def word(self, address):
        return self.read(address, "<I")[0]


def probe(build):
    """Evaluate source constants and layouts with the pinned engine's ARM ABI."""
    command = ["-DMODERN=1", "-DTESTING=0", "-DEMERALD", "-mthumb", "-mthumb-interwork",
               "-mabi=apcs-gnu", "-mtune=arm7tdmi", "-march=armv4t", "-std=gnu17",
               "-iquote", build.engine / "include", "-x", "c", "-"]
    headers = "".join(f'#include "{path}"\n' for path in PROBE_HEADERS)
    # The ROM has no DWARF for C structures in a normal build. The probe emits
    # it from the paired engine's headers, then ELF tables cross-check sizes.
    options = {"input": headers, "text": True, "cwd": build.engine}
    macros = build.tool("gcc", *command, "-E", "-dM", **options)
    expanded = build.tool("gcc", *command, "-E", "-P", **options)
    names = set(re.findall(r"(?m)^#define (\w+)[ \t]+\S", macros))
    # Enum declarations include explicit and implicit enumerators. The macro list
    # also picks up aliases and the generated LOCALID definitions.
    for body in re.findall(r"\benum[^{;]*\{([^{}]*)\}", expanded):
        names.update(re.findall(r"(?:^|,)\s*(\w+)\s*(?==|,|$)", body))
    categories = {
        key: sorted(name for name in names if name.startswith(prefix))
        for key, prefix in PREFIXES.items()
    }
    categories["trainers"] = [
        name for name in categories["trainers"]
        if not name.startswith(("TRAINER_PIC_", "TRAINER_CLASS_", "TRAINER_BACK_PIC_",
                                "TRAINER_FLAGS_", "TRAINER_BATTLE_"))
    ]
    categories["moves"] = [name for name in categories["moves"] if name != "MOVE_UNAVAILABLE"]
    categories["items"] = [name for name in categories["items"]
                           if name not in {"ITEM_FIELD_ARROW", "ITEM_LIST_END"}
                           and not name.startswith(("ITEM_USE_", "ITEM_TYPE_"))]
    categories["rematch_ids"] = [name for name in categories["rematch_ids"]
                                  if name not in {"REMATCH_TABLE_ENTRIES", "REMATCHES_COUNT"}]
    constants = sorted(set(CONTRACT_CONSTANTS) | (OPTIONAL_BANK_CONSTANTS & names)
                       | {name for name in names if name.startswith("WEATHER_")}
                       | {name for group in categories.values() for name in group})
    map_header = (build.engine / "include/constants/map_groups.h").read_text()
    constants = sorted(set(constants) | set(re.findall(r"(?m)^\s*(MAP_\w+)\s*=", map_header)))
    source = headers + "\nconst unsigned save_probe[] = {\n"
    source += "".join(f"(unsigned)({name}),\n" for name in constants)
    source += "};\n"
    source += "".join(f"struct {name} *probe_{name};\n" for name in SAVED_STRUCTS + RUNTIME_STRUCTS)
    with TemporaryDirectory() as folder:
        obj = Path(folder) / "probe.o"
        raw = Path(folder) / "probe.bin"
        build.tool("gcc", *command, "-gdwarf-4", "-g", "-c", "-o", obj,
                   **(options | {"input": source}))
        build.tool("objcopy", "-O", "binary", "-j", ".rodata", obj, raw)
        values = dict(zip(constants, struct.unpack(f"<{len(constants)}I", raw.read_bytes())))
        dwarf = build.tool("readelf", "--debug-dump=info", obj, text=True)
    return values, categories, dwarf_layouts(dwarf)


def dwarf_layouts(dump):
    """Read compiler member offsets, sizes and bitfield locations."""
    entries = re.split(r"(?m)^\s*<(\d+)><([\da-f]+)>: Abbrev Number: \d+(?: \(DW_TAG_(\w+)\))?[^\n]*\n", dump)
    nodes = {}
    parents = {}
    for index in range(1, len(entries), 4):
        depth, address, kind, body = entries[index:index + 4]
        depth = int(depth)
        if not kind:
            continue
        attrs = dict(re.findall(r"(?m)^\s*<[\da-f]+>\s+DW_AT_(\w+)\s*:\s*(.*)$", body))
        node = {"kind": kind, "attrs": attrs, "children": []}
        nodes[address] = node
        parents[depth] = node
        if depth:
            parents[depth - 1]["children"].append(node)

    def name(node):
        return node["attrs"].get("name", "").rsplit("): ", 1)[-1]

    def number(node, key, default=None):
        value = node["attrs"].get(key)
        return int(value, 0) if value is not None else default

    def target(node):
        return nodes[re.search(r"<0x([\da-f]+)>", node["attrs"]["type"])[1]]

    def size(node):
        if (width := number(node, "byte_size")) is not None:
            return width
        if node["kind"] == "array_type":
            count = 1
            for child in node["children"]:
                count *= number(child, "upper_bound", -1) + 1
            return count * size(target(node))
        return size(target(node))

    def members(node, offset=0):
        fields = {}
        for child in node["children"]:
            if child["kind"] != "member":
                continue
            start = offset + number(child, "data_member_location", 0)
            member_type = target(child)
            label = name(child)
            if not label:
                fields.update(members(member_type, start))
                continue
            width = size(member_type)
            if (bits := number(child, "bit_size")) is not None:
                bit = width * 8 - number(child, "bit_offset") - bits
                fields[label] = [start, width, bit, bits]
            else:
                fields[label] = [start, width]
        return fields

    layouts = {
        name(node): {"size": size(node), "fields": members(node)}
        for node in nodes.values()
        if node["kind"] == "structure_type"
        and name(node) in SAVED_STRUCTS + RUNTIME_STRUCTS
        and "byte_size" in node["attrs"]
    }
    missing = set(SAVED_STRUCTS + RUNTIME_STRUCTS) - layouts.keys()
    if missing:
        raise ValueError(f"Missing compiler layouts: {', '.join(sorted(missing))}")
    return layouts


def read_map_events(build, address, layout, group, ids):
    header = layout["MapHeader"]["fields"]
    events = layout["MapEvents"]["fields"]
    obj = layout["ObjectEventTemplate"]
    warp = layout["WarpEvent"]
    layout_id = build.read(address + header["mapLayoutId"][0], "<H")[0]
    event_address = build.word(address + header["events"][0])
    if not event_address:
        if group.get("object_events", []) or group.get("warp_events", []):
            raise ValueError(f'{group["name"]} events missing from ELF')
        return layout_id, [], []
    obj_count = build.read(event_address + events["objectEventCount"][0], "<B")[0]
    warp_count = build.read(event_address + events["warpCount"][0], "<B")[0]
    if (obj_count, warp_count) != (len(group.get("object_events", [])), len(group.get("warp_events", []))):
        raise ValueError(f'{group["name"]} event counts disagree with ELF')
    objects = build.word(event_address + events["objectEvents"][0])
    warps = build.word(event_address + events["warps"][0])
    object_ids = []
    for index, entry in enumerate(group.get("object_events", [])):
        base = objects + index * obj["size"]
        local_id = build.read(base + obj["fields"]["localId"][0], "<B")[0]
        # Porymap permits names or explicit IDs. Omitted IDs use the event index.
        local_name = entry.get("local_id", str(index + 1))
        expected_local = ids[local_name] if local_name in ids else int(local_name)
        if expected_local != local_id:
            raise ValueError(f'{group["name"]} {local_name} disagrees with the ELF')
        flag = build.read(base + obj["fields"]["flagId"][0], "<H")[0]
        script = entry.get("script", "NULL")
        target = build.word(base + obj["fields"]["script"][0])
        if script in build.symbols and target != build.address(script):
            raise ValueError(f'{group["name"]} object {local_id} script disagrees with the ELF')
        identity = local_name if local_name in ids else ""
        # Unnamed objects with no script/flag still reserve their local ID.
        if not identity and script in ("0", "NULL", "") and flag == 0:
            identity = entry.get("graphics_id", "")
        record = [local_id, identity, script, flag]
        kind = build.read(base + obj["fields"]["kind"][0], "<B")[0]
        if kind == ids["OBJ_KIND_CLONE"]:
            for field, fmt in (("targetMapGroup", "<H"), ("targetMapNum", "<H"), ("targetLocalId", "<B")):
                record.append(build.read(base + obj["fields"][field][0], fmt)[0])
        object_ids.append(record)
    if len({row[0] for row in object_ids}) != len(object_ids):
        raise ValueError(f'{group["name"]} has duplicate object local IDs')
    warp_slots = [
        list(build.read(warps + index * warp["size"], "<hhBBBB"))
        for index in range(warp_count)
    ]
    for compiled, entry in zip(warp_slots, group.get("warp_events", [])):
        destination = ids[entry["dest_map"]]
        dest_slot = str(entry["dest_warp_id"])
        slot = ids[dest_slot] if dest_slot in ids else int(dest_slot, 0)
        if compiled != [entry["x"], entry["y"], entry["elevation"], slot & 255, destination & 255, destination >> 8]:
            raise ValueError(f'{group["name"]} warp order disagrees with the ELF')
    return layout_id, object_ids, warp_slots


def read_maps(build, layouts, values):
    map_source = build.engine / "data/maps"
    groups = json.loads((map_source / "map_groups.json").read_text())
    table = build.address("gMapGroups")
    if build.address(groups["group_order"][0]) + 4 * sum(
        len(groups[name]) for name in groups["group_order"] if name in build.symbols
    ) != table:
        raise ValueError("Map group table bounds disagree with the ELF")
    maps = {}
    map_groups = {}
    map_header = layouts["MapHeader"]["fields"]
    grids = {}
    for index, name in enumerate(groups["group_order"]):
        group_address = build.word(table + index * 4)
        if not group_address and name not in build.symbols:
            continue  # The Emerald build preserves the inactive FRLG slots as NULL.
        if group_address != build.address(name):
            raise ValueError(f"{name} group index disagrees with the ELF")
        map_groups[name] = index
        for number, name in enumerate(groups[name]):
            address = build.word(group_address + number * 4)
            if address != build.address(name):
                raise ValueError(f"{name} map index disagrees with the ELF")
            source = json.loads((map_source / name / "map.json").read_text())
            while "shared_events_map" in source:
                source = json.loads((map_source / source["shared_events_map"] / "map.json").read_text())
            layout, objects, warps = read_map_events(build, address, layouts, source, values)
            grid = build.word(address + map_header["mapLayout"][0])
            if grid not in grids:
                grids[grid] = read_walkability(build, grid, layouts["MapLayout"]["fields"], values)
            maps[name] = {"id": [index, number], "layout": layout, "objects": objects, "warps": warps,
                          "walkability": grids[grid]}
    return map_groups, maps


def read_walkability(build, address, fields, values):
    width = build.word(address + fields["width"][0])
    height = build.word(address + fields["height"][0])
    if not width or not height or width * height > len(build.image) // 2:
        raise ValueError(f"Invalid layout dimensions at {address:#x}: {width} × {height}")
    data = build.word(address + fields["map"][0])
    blocks = build.read(data, f"<{width * height}H")
    collision = values["MAPGRID_COLLISION_MASK"]
    elevation = values["MAPGRID_ELEVATION_MASK"]
    shift = values["MAPGRID_ELEVATION_SHIFT"]
    undefined = values["MAPGRID_UNDEFINED"]
    cells = "".join(BLOCKED if block & collision or block == undefined else format((block & elevation) >> shift, "x")
                    for block in blocks)
    return [cells[offset:offset + width] for offset in range(0, len(cells), width)]


def read_script_slots(build):
    special_base, special_size, _ = build.symbol("gSpecials")
    specials = {}
    source = (build.engine / "data/specials.inc").read_text()
    rows = re.findall(r"(?m)^\s*(?:def_special[ \t]+(\w+)([^\n]*)|\.4byte[ \t]+(0)[ \t]*$)", source)
    if special_size != len(rows) * 4:
        raise ValueError("Special slot count disagrees with the ELF")
    occurrences = Counter(name for name, _, _ in rows)
    for slot, (name, tail, reserve) in enumerate(rows):
        if reserve:
            key = f"reserved_{slot}"
            expected = effects = 0
        else:
            key = f"SPECIAL_{name}"
            effects = int(bool(re.search(r"requests_effects=(?:1|TRUE)\b", tail.split("@")[0])))
            expected = (build.address(name) | 1) + effects * 0x02000000
            # The assembler's SPECIAL_* symbol points at the last occurrence.
            symbol_slot = build.address(key)
            if occurrences[name] > 1 and slot != symbol_slot:
                key += f"@{slot}"
            elif slot != symbol_slot:
                raise ValueError(f"{key} slot disagrees with the ELF")
        if build.word(special_base + slot * 4) != expected:
            raise ValueError(f"{key} handler disagrees with the ELF (expected {expected:#x}, got {build.word(special_base + slot * 4):#x})")
        specials[key] = [slot, effects]
    source = (build.engine / "data/script_cmd_table.inc").read_text()
    commands = re.findall(r"(?m)^\s*script_cmd_table_entry\s+(\w+)\s+(\w+)([^\n]*)", source)
    base = build.address("gScriptCmdTable")
    if build.address("gScriptCmdTableEnd") - base != 4 * len(commands):
        raise ValueError("Script command count disagrees with the ELF")
    opcodes = {}
    for slot, (opcode, name, tail) in enumerate(commands):
        effects = int(bool(re.search(r"requests_effects=(?:1|TRUE)\b", tail.split("@")[0])))
        expected = (build.address(name) | 1) + effects * 0x02000000
        if build.word(base + slot * 4) != expected:
            raise ValueError(f"{opcode} handler disagrees with the ELF")
        opcodes[opcode] = [slot, name, effects]
    return specials, opcodes


def save_geometry(build, layouts, values):
    base, size, _ = build.symbol("sSaveSlotLayout")
    count = values["NUM_SECTORS_PER_SLOT"]
    if size != 4 * count:
        raise ValueError("Save sector count disagrees with the ELF")
    chunks = [list(build.read(base + 4 * slot, "<HH")) for slot in range(count)]
    blocks = {
        "SaveBlock2": [values["SECTOR_ID_SAVEBLOCK2"]],
        "SaveBlock1": list(range(values["SECTOR_ID_SAVEBLOCK1_START"], values["SECTOR_ID_SAVEBLOCK1_END"] + 1)),
        "PokemonStorage": list(range(values["SECTOR_ID_PKMN_STORAGE_START"], values["SECTOR_ID_PKMN_STORAGE_END"] + 1)),
        "SaveBlock3": list(range(count)),
    }
    budgets = {}
    for name, slots in blocks.items():
        used = layouts[name]["size"]
        limit = values["SECTOR_DATA_SIZE"] * len(slots)
        if name == "SaveBlock3":
            limit = values["SAVE_BLOCK_3_CHUNK_SIZE"] * count
            if used != build.symbol("gSaveblock3")[1]:
                raise ValueError("SaveBlock3 size disagrees with the ELF")
        elif used != sum(chunks[slot][1] for slot in slots):
            raise ValueError(f"{name} size disagrees with the ELF")
        if used > limit:
            raise ValueError(f"{name} exceeds its {limit}-byte budget")
        budgets[name] = [used, limit, limit - used]
    return {"chunks": chunks, "budgets": budgets}


def compiled_layout_ids(build, values):
    source = json.loads((build.engine / "data/layouts/layouts.json").read_text())
    base = build.address("gMapLayouts")
    for entry in source["layouts"]:
        index = values[entry["id"]]
        pointer = build.word(base + (index - 1) * 4)
        name = entry["name"]
        expected = build.address(name) if name in build.symbols else 0
        if pointer != expected:
            raise ValueError(f'{entry["id"]} layout index disagrees with the ELF')


def compiled_rows(build, symbol, width):
    address, size, _ = build.symbol(symbol)
    if size == 0 or size % width or width % 2:
        raise ValueError(f"Unexpected size for {symbol}")
    return [list(build.read(address + offset, f"<{width // 2}H")) for offset in range(0, size, width)]


def extract(build):
    values, categories, layouts = probe(build)
    group_ids, maps = read_maps(build, layouts, values)
    specials, opcodes = read_script_slots(build)
    compiled_layout_ids(build, values)
    constant_names = set(CONTRACT_CONSTANTS) | (values.keys() & OPTIONAL_BANK_CONSTANTS)
    contract = {"schema": SCHEMA_VERSION, "constants": {name: values[name] for name in constant_names}}
    for kind, names in categories.items():
        contract[kind] = {name: values[name] for name in names}
    contract.update(specials=specials, script_slots=opcodes, map_groups=group_ids, maps=maps,
                    gym_walkability_exceptions=sorted(GYM_WALKABILITY_EXCEPTIONS & maps.keys()),
                    structures={name: layouts[name] for name in SAVED_STRUCTS},
                    flash=save_geometry(build, layouts, values),
                    regional_dex=[row[0] | row[1] << 16 for row in compiled_rows(build, "sHoennToNationalOrder", 4)],
                    tmhm_items=compiled_rows(build, "gTMHMItemMoveIds", layouts["TmHmIndexKey"]["size"]),
                    rematch_slots=compiled_rows(build, "gRematchTable", layouts["RematchTrainer"]["size"]))
    # Some story trainers deliberately share a flag. Preserve those bindings
    # alongside the limits of the three arithmetic trainer flag banks.
    battle_setup = (build.engine / "src/battle_setup.c").read_text()
    defeat = battle_setup.split("u16 GetTrainerDefeatFlag(u16 trainerId)", 1)[1].split("\n}", 1)[0]
    overrides = re.findall(r"case\s+(TRAINER_\w+):\s+return\s+(FLAG_\w+);", defeat)
    contract["trainer_flag_overrides"] = {name: values[flag] for name, flag in overrides}
    return contract, layouts


def walkability_change(old, new):
    """Find the first previously occupiable cell that became unsafe."""
    if old == new:
        return None
    for y, row in enumerate(old):
        target = new[y] if y < len(new) else ""
        for x, elevation in enumerate(row):
            if elevation == BLOCKED:
                continue
            if x >= len(target):
                return f"removed walkable cell ({x}, {y})"
            if target[x] == BLOCKED:
                return f"blocked formerly walkable cell ({x}, {y})"
            if target[x] != elevation:
                return f"changed elevation at ({x}, {y}) from {elevation} to {target[x]}"
    return None


def renamed_unused_flags(locked, new):
    old = locked["flags"]
    bounds = locked["constants"]
    banks = ("TRAINER_FLAGS", "MERIDIAN_TRAINER_FLAGS", "MERIDIAN_TRAINER_FLAGS_2",
             "MERIDIAN_DOUBLE_REMATCH_FLAGS")
    object_flags = {obj[3] for row in locked["maps"].values() for obj in row["objects"]}
    old_counts = Counter(old.values())
    new_counts = Counter(new.values())
    additions = {value: name for name, value in new.items() if name not in old}
    renamed = {}
    for name, value in old.items():
        placeholder = UNUSED_FLAG.fullmatch(name)
        replacement = additions.get(value)
        if (name in new or not placeholder or value != int(placeholder[1], 16) or not replacement
                or UNUSED_FLAG.fullmatch(replacement) or old_counts[value] != 1 or new_counts[value] != 1):
            continue
        # Some numeric placeholders are used by arithmetic trainer banks.
        if (value <= bounds["TEMP_FLAGS_END"] or value in object_flags
                or any(bounds[f"{bank}_START"] <= value <= bounds[f"{bank}_END"] for bank in banks)):
            continue
        renamed[name] = replacement
    return renamed


def with_length_bank(locked):
    """Expected one-time growth of the FB13 contract. All other fields stay pinned."""
    constants = locked["constants"]
    first = LENGTH_BANK_CONSTANTS["MERIDIAN_LENGTH_TRAINER_FIRST"]
    last = LENGTH_BANK_CONSTANTS["MERIDIAN_LENGTH_TRAINER_LAST"]
    start = LENGTH_BANK_CONSTANTS["MERIDIAN_LENGTH_FLAGS_START"]
    end = LENGTH_BANK_CONSTANTS["MERIDIAN_LENGTH_FLAGS_END"]
    if (constants["TRAINERS_COUNT_EMERALD"] != first or constants["FLAGS_COUNT"] != start
            or constants["DAILY_FLAGS_END"] != start - 1):
        raise ValueError("Length bank expects the original Trainer count and a free range above the daily bank")
    block = locked["structures"]["SaveBlock3"]
    width = (end - start + 1) // 8
    used, limit, spare = locked["flash"]["budgets"]["SaveBlock3"]
    if block["size"] != 0x170 or used != block["size"] or width > spare:
        raise ValueError("Length bank expects the FB13 SaveBlock3 prefix and eight spare bytes")
    structures = locked["structures"] | {
        "SaveBlock3": {
            "size": used + width,
            "fields": block["fields"] | {LENGTH_BANK_FIELD: [used, width]},
        },
    }
    flash = locked["flash"] | {"budgets": locked["flash"]["budgets"] | {
        "SaveBlock3": [used + width, limit, spare - width],
    }}
    return locked | {
        "constants": constants | LENGTH_BANK_CONSTANTS | {"TRAINERS_COUNT_EMERALD": last + 1},
        "structures": structures,
        "flash": flash,
    }


def with_relay_storage(locked):
    """The Relay Hall appends eight flag bytes and one aligned saved variable."""
    constants = locked["constants"]
    block = locked["structures"]["SaveBlock3"]
    used, limit, spare = locked["flash"]["budgets"]["SaveBlock3"]
    offset, old_width = block["fields"][LENGTH_BANK_FIELD]
    width = (RELAY_FLAG_END - constants["MERIDIAN_LENGTH_FLAGS_START"] + 1) // 8
    var_offset = offset + width
    new_size = (var_offset + 2 + 3) & ~3
    added = new_size - used
    if (constants["MERIDIAN_LENGTH_FLAGS_END"] != 0x99F or old_width != 8
            or offset + old_width != used or block["size"] != used or added > spare):
        raise ValueError("Relay storage requires the FB22 SaveBlock3 tail and twelve spare bytes")
    structures = locked["structures"] | {
        "SaveBlock3": {
            "size": new_size,
            "fields": block["fields"] | {LENGTH_BANK_FIELD: [offset, width], RELAY_SWITCH_FIELD: [var_offset, 2]},
        },
    }
    flash = locked["flash"] | {"budgets": locked["flash"]["budgets"] | {
        "SaveBlock3": [new_size, limit, spare - added],
    }}
    return locked | {
        "constants": constants | {"MERIDIAN_LENGTH_FLAGS_END": RELAY_FLAG_END},
        "vars": locked.get("vars", {}) | {RELAY_SWITCH_VAR: 0x4100},
        "structures": structures,
        "flash": flash,
    }


def with_dexnav_extra(locked, block):
    """FB58 appends DexNav search levels for regional numbers past 255 after the SaveBlock3 tail."""
    old = locked["structures"]["SaveBlock3"]
    used, limit, spare = locked["flash"]["budgets"]["SaveBlock3"]
    offset, width = block["fields"][DEXNAV_EXTRA_FIELD]
    old_end = max(start + size for start, size in old["fields"].values())
    added = block["size"] - used
    if old["size"] != used or offset < old_end or offset + width > block["size"] or added > spare:
        raise ValueError("The DexNav overflow must follow the FB57 SaveBlock3 tail within the spare bytes")
    structures = locked["structures"] | {
        "SaveBlock3": {"size": block["size"], "fields": old["fields"] | {DEXNAV_EXTRA_FIELD: [offset, width]}},
    }
    flash = locked["flash"] | {"budgets": locked["flash"]["budgets"] | {
        "SaveBlock3": [block["size"], limit, spare - added],
    }}
    return locked | {"structures": structures, "flash": flash}


def with_story_flags(locked):
    """FB76 uses two trailing padding bytes without changing the SaveBlock3 size."""
    old = locked["structures"]["SaveBlock3"]
    offset = max(start + width for start, width in old["fields"].values())
    if offset + 2 != old["size"]:
        raise ValueError("The story flag bank must fit in the two SaveBlock3 padding bytes")
    return locked | {
        "constants": locked["constants"] | STORY_BANK_CONSTANTS,
        "structures": locked["structures"] | {
            "SaveBlock3": old | {"fields": old["fields"] | {STORY_BANK_FIELD: [offset, 2]}},
        },
    }


def changes(locked, current):
    """Compare existing entries and check additions against released ID tails."""
    if locked.get("schema") != current.get("schema"):
        return [f"schema: expected {locked.get('schema')!r}, got {current.get('schema')!r}"]
    errors = []
    expanding = bool(LENGTH_BANK_CONSTANTS.keys() & current["constants"].keys()
                     and not LENGTH_BANK_CONSTANTS.keys() & locked["constants"].keys())
    if expanding:
        locked = with_length_bank(locked)
    if (locked["constants"].get("MERIDIAN_LENGTH_FLAGS_END") == 0x99F
            and current["constants"].get("MERIDIAN_LENGTH_FLAGS_END") == RELAY_FLAG_END):
        locked = with_relay_storage(locked)
    block = current.get("structures", {}).get("SaveBlock3", {})
    if (DEXNAV_EXTRA_FIELD in block.get("fields", {})
            and DEXNAV_EXTRA_FIELD not in locked["structures"]["SaveBlock3"]["fields"]):
        locked = with_dexnav_extra(locked, block)
    if (STORY_BANK_CONSTANTS.keys() & current["constants"].keys()
            and not STORY_BANK_CONSTANTS.keys() & locked["constants"].keys()):
        locked = with_story_flags(locked)
    gym_exceptions = set(current.get("gym_walkability_exceptions", ()))
    if not set(locked.get("gym_walkability_exceptions", ())) <= gym_exceptions <= GYM_WALKABILITY_EXCEPTIONS:
        errors.append("gym_walkability_exceptions: unexpected or removed Gym exemption")
    has_length_bank = LENGTH_BANK_CONSTANTS.keys() <= locked["constants"].keys()
    trainer_count = locked["constants"].get("TRAINERS_COUNT_EMERALD", 0)
    old_trainers = locked.get("trainers", {})
    added_trainers = {name: number for name, number in current.get("trainers", {}).items()
                      if name not in old_trainers and number >= trainer_count}
    old_flag_values = set(locked.get("flags", {}).values())
    new_flag_values = set(current.get("flags", {}).values()) - old_flag_values
    defeat_flags = current.get("trainer_flag_overrides", {})
    override_counts = Counter(defeat_flags.values())
    length_bank_end = locked["constants"].get("MERIDIAN_LENGTH_FLAGS_END", 0)
    old_flag_tail = max((flag for flag in old_flag_values if flag <= length_bank_end), default=0)

    def appended_defeat_flag(name, flag):
        return (name in added_trainers and flag in new_flag_values
                and old_flag_tail < flag <= length_bank_end and override_counts[flag] == 1)

    count_extends = (bool(added_trainers)
                     and sorted(added_trainers.values()) == list(range(trainer_count, trainer_count + len(added_trainers)))
                     and all(appended_defeat_flag(name, defeat_flags.get(name)) for name in added_trainers))

    def fixed(path, old, new):
        if old != new:
            errors.append(f"{path}: expected {old!r}, got {new!r}")

    def mapping(path, old, new, added=None):
        for name, expected in old.items():
            if name not in new:
                errors.append(f"{path}.{name}: removed")
            else:
                fixed(f"{path}.{name}", expected, new[name])
        for name, value in new.items():
            if name not in old and (added is None or not added(name, value)):
                errors.append(f"{path}.{name}: new entry outside an append-only range ({value!r})")

    def tail(old, additions, index=lambda value: value, limit=None):
        last = max(map(index, old.values()), default=-1)
        new_ids = Counter(map(index, additions.values()))
        return lambda name, value: last < index(value) and new_ids[index(value)] == 1 and (
            limit is None or index(value) <= limit
        )

    def map_tail(old, new):
        tails = {}
        for group in current["map_groups"].values():
            select = lambda entries: {name: row["id"][1] for name, row in entries.items() if row["id"][0] == group}
            tails[group] = tail(select(old), select({name: row for name, row in new.items() if name not in old}),
                               limit=254)
        for name, row in old.items():
            if name not in new:
                errors.append(f"maps.{name}: removed")
                continue
            for key in ("id", "layout"):
                fixed(f"maps.{name}.{key}", row[key], new[name][key])
            if name not in gym_exceptions:
                issue = walkability_change(row["walkability"], new[name]["walkability"])
                if issue:
                    errors.append(f"maps.{name}.walkability: {issue}")
            prefix(f"maps.{name}.warps", row["warps"], new[name]["warps"], limit=128)
            prior = max((obj[0] for obj in row["objects"]), default=0)
            objects = new[name]["objects"]
            prefix(f"maps.{name}.objects", row["objects"], objects)
            for obj in objects[len(row["objects"]):]:
                if not prior < obj[0] < 255:
                    errors.append(f"maps.{name}.objects: invalid appended local ID {obj[0]}")
                prior = obj[0]
        for name, row in new.items():
            group, index = row["id"]
            if name not in old and not tails[group](name, index):
                errors.append(f"maps.{name}: new map outside its group's tail ({row['id']!r})")

    def prefix(path, old, new, limit=None):
        for slot, entry in enumerate(old):
            fixed(f"{path}[{slot}]", entry, new[slot] if slot < len(new) else None)
        if limit is not None and len(new) > max(limit, len(old)):
            errors.append(f"{path}: {len(new)} slots exceed the {limit}-slot range")

    limits = {"items": 2047, "species": 65535, "moves": 65535, "national_dex": 65535,
              "trainers": 0xFEFF, "specials": 65535, "script_slots": 255, "map_groups": 126,
              "map_script_types": 255, "frontier_trainers": 65535, "rematch_ids": 255, "layout_ids": 65535}
    # These pseudo IDs are pinned themselves, but don't define the occupied
    # tail of their normal ID range.
    sentinels = {
        "species": {"SPECIES_SHINY_TAG", "SPECIES_EGG", "SPECIES_CUSTOM_START", "SPECIES_CUSTOM_END"},
    }
    for key in (locked.keys() ^ current.keys()) - {"gym_walkability_exceptions"}:
        errors.append(f"{key}: save lock schema changed")
    for key in locked.keys() & current.keys():
        old, new = locked[key], current[key]
        additions = {name: value for name, value in new.items() if name not in old} if isinstance(old, dict) else {}
        if key == "maps":
            map_tail(old, new)
        elif key == "flags":
            bounds = locked["constants"]
            daily = bounds["DAILY_FLAGS_START"]
            end = bounds["DAILY_FLAGS_END"]
            used = {value for name, value in old.items() if daily <= value <= end and not UNUSED_FLAG.fullmatch(name)}
            renamed = renamed_unused_flags(locked, new)
            old = {renamed.get(name, name): value for name, value in old.items()}
            flag_ranges = []
            if has_length_bank:
                trainer_bits = bounds["MERIDIAN_LENGTH_TRAINER_LAST"] - bounds["MERIDIAN_LENGTH_TRAINER_FIRST"] + 1
                flag_ranges.append((bounds["MERIDIAN_LENGTH_FLAGS_START"] + trainer_bits,
                                    bounds["MERIDIAN_LENGTH_FLAGS_END"]))
            if STORY_BANK_CONSTANTS.keys() <= bounds.keys():
                flag_ranges.append((bounds["MERIDIAN_STORY_FLAGS_START"], bounds["MERIDIAN_STORY_FLAGS_END"]))
            allowed = [(daily, tail(dict(enumerate(used)), additions, limit=end))]
            for start, end in flag_ranges:
                occupied = {name: value for name, value in old.items() if start <= value <= end}
                allowed.append((start, tail(occupied, additions, limit=end)))
            mapping(key, old, new, lambda name, value: any(
                start <= value and append(name, value) for start, append in allowed))
        elif key == "vars":
            mapping(key, old, new)
        elif key in limits:
            index = (lambda row: row[0]) if key in {"specials", "script_slots"} else (lambda number: number)
            occupied = {name: value for name, value in old.items()
                        if name not in sentinels.get(key, ()) and index(value) <= limits[key]}
            # Existing sentinels still prohibit assigning a new ID on top of them.
            taken = {index(value) for value in old.values()}
            at_end = tail(occupied, additions, index, limits[key])
            if key == "trainers" and has_length_bank:
                first = locked["constants"]["MERIDIAN_LENGTH_TRAINER_FIRST"]
                last = locked["constants"]["MERIDIAN_LENGTH_TRAINER_LAST"]
                mapping(key, old, new, lambda name, value: at_end(name, value)
                        and (first <= value <= last or count_extends and name in added_trainers))
                if expanding and {value for value in additions.values() if value <= last} != set(range(first, last + 1)):
                    errors.append("trainers: the length bank must reserve every Trainer ID in its range")
            else:
                mapping(key, old, new, lambda name, value: index(value) not in taken and at_end(name, value))
        elif key in {"regional_dex", "tmhm_items"}:
            fields = locked["structures"]["SaveBlock3"]["fields"]
            limit = (fields["dexNavSearchLevels"][1] + fields.get(DEXNAV_EXTRA_FIELD, (0, 0))[1]
                     if key == "regional_dex" else None)
            prefix(key, old, new, limit=limit)
        elif key == "local_id_constants":
            # Map/object records above enforce the per-map tail, where IDs are scoped.
            ids = {(obj[0], obj[1]) for row in current["maps"].values() for obj in row["objects"]}
            mapping(key, old, new, lambda name, value: (value, name) in ids)
        elif key == "constants":
            if count_extends:
                old = old | {"TRAINERS_COUNT_EMERALD": trainer_count + len(added_trainers)}
            mapping(key, old, new)
        elif key == "trainer_flag_overrides":
            mapping(key, old, new, appended_defeat_flag)
        elif key == "gym_walkability_exceptions":
            continue
        elif key == "structures":
            for name in old.keys() | new.keys():
                if name not in old or name not in new:
                    fixed(f"structures.{name}", old.get(name), new.get(name))
                    continue
                fixed(f"structures.{name}.size", old[name]["size"], new[name]["size"])
                mapping(f"structures.{name}.fields", old[name]["fields"], new[name]["fields"])
        else:
            fixed(key, old, new)
    return sorted(errors)


def counts(contract):
    maps = contract["maps"].values()
    return ", ".join(f"{count} {section.replace('_', ' ')}" for section, count in {
        **{section: len(contract[section]) for section in PREFIXES},
        "map_groups": len(contract["map_groups"]), "maps": len(maps),
        "warp_slots": sum(len(row["warps"]) for row in maps),
        "object_ids": sum(len(row["objects"]) for row in maps),
        "specials": len(contract["specials"]), "script_slots": len(contract["script_slots"]),
        "structures": len(contract["structures"]), "regional_dex": len(contract["regional_dex"]),
        "tmhm_items": len(contract["tmhm_items"]) - 1, "rematch_slots": len(contract["rematch_slots"]),
        "trainer_flag_overrides": len(contract["trainer_flag_overrides"]),
    }.items())


def manifest_text(contract):
    # Keep short event tuples on one line and preserve line-by-line map grids.
    text = json.dumps(contract, indent=2, sort_keys=True)
    return re.sub(r'(?<!"walkability": )\[\n\s+([^\[\]{}\n]+(?:,\n\s+[^\[\]{}\n]+)*)\n\s*\]',
                  lambda match: "[" + " ".join(line.strip() for line in match[1].splitlines()) + "]", text) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "write"))
    parser.add_argument("--engine", type=Path, default=DEFAULT_ENGINE, help="Source tree used to build the ELF")
    parser.add_argument("--elf", type=Path, help="Defaults to ENGINE/pokeemerald.elf")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_LOCK)
    args = parser.parse_args()
    build = Build(args.elf or args.engine / "pokeemerald.elf", args.engine)
    current, _ = extract(build)
    if args.mode == "write":
        args.manifest.write_text(manifest_text(current))
        print(f"Wrote {args.manifest} ({counts(current)})")
        return 0
    errors = changes(json.loads(args.manifest.read_text()), current)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"PASS save lock ({counts(current)})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Save lock extraction failed: {error}")

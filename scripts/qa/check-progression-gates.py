#!/usr/bin/env python3
"""Find Meridian traversal gates and try to reach their open state from New Game.

Run after preparing the pinned engine. Poryscript compiles the tracked scripts in
a temporary directory. The check follows supported script branches and local
calls from reachable interactions and map hooks. See --help for report options.
"""
from __future__ import annotations

from argparse import ArgumentParser
from collections import defaultdict, deque
from dataclasses import dataclass
import importlib.util
import json
import operator
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[2]
MAPS = ROOT / "game/data/maps"
PORYSCRIPT = ROOT / ".local/tools/poryscript/poryscript-mac/poryscript"
COMPARE = {
    "lt": operator.lt, "eq": operator.eq, "gt": operator.gt,
    "le": operator.le, "ge": operator.ge, "ne": operator.ne,
}
COMPARE_BY_NUMBER = ("lt", "eq", "gt", "le", "ge", "ne")
PLAYER = {"LOCALID_PLAYER", "OBJ_EVENT_ID_PLAYER"}
VALUES = {"TRUE": 1, "FALSE": 0, "YES": 1, "NO": 0, "MALE": 0, "FEMALE": 1,
          "MON_GIVEN_TO_PARTY": 0, "PARTY_SIZE": 6, "FLAG_NONE": 0}
WARP = {"warp", "warpdoor", "warpsilent", "warpwalk", "warphole", "warpteleport"}
POSITION = {"setobjectxy", "setobjectxyperm", "copyobjectxytoperm", "removeobject", "addobject"}
PASSIVE_SPECIALS = {
    "HealPlayerParty", "SetUnlockedPokedexFlags", "WaitWeather", "ShakeCamera",
    "SpawnCameraObject", "RemoveCameraObject",
    "MeridianPlayRayquazaDescent", "DrawWholeMapView",
    "MeridianFlashbackTintOn", "MeridianFlashbackTintOff",
    "MeridianSurveyFormatLog", "MeridianSurveyStageMoonlight", "MeridianSurveyEndMoonlight",
    "MeridianSurveyMarkWildFateful",
    "SavePlayerParty", "LoadPlayerParty", "ReducePlayerPartyToSelectedMons", "CallFrontierUtilFunc",
}
RESULT_UNKNOWN = {
    "dynmultichoice", "multichoice",
    "multichoicegrid", "getmonname", "checkpartymove", "dotimebasedevents",
}
PASSIVE_SCRIPTS = {"Common_EventScript_PlayGymBadgeFanfare"}
GEOMETRY_HELPER = re.compile(r"Open|Close|Gate|Door|Shutter|Layout|Latch|Warp|TurnBack|AdvanceToNextRoom")
WALK_STEPS = {"walk_up": (0, -1), "walk_down": (0, 1), "walk_left": (-1, 0), "walk_right": (1, 0)}
LEAGUE = "MAP_MERIDIAN_LEAGUE_"
GAUGES = "VAR_MERIDIAN_POSTGAME_GAUGES"
TRIED = "VAR_MERIDIAN_POSTGAME_TRIED"
CAUGHT = "VAR_MERIDIAN_POSTGAME_CAUGHT"
CHAPTER = "VAR_MERIDIAN_POSTGAME_CHAPTER"
CHAMPION = "FLAG_IS_CHAMPION"
FARWATER = "MAP_MERIDIAN_ROUTE17_FARWATER_SHOALS"
HALL_OF_FAME = "MAP_MERIDIAN_LEAGUE_HALL_OF_FAME"
STATIONARY = {"MOVEMENT_TYPE_FACE_UP", "MOVEMENT_TYPE_FACE_DOWN",
              "MOVEMENT_TYPE_FACE_LEFT", "MOVEMENT_TYPE_FACE_RIGHT"}

# Exact exceptions from the 2026-12-02 hand triage. These sites stay indexed.
# The stairs have no live warp. The counter is meant for talking across.
ALLOWLIST = {
    ("MeridianGullsRestClinic", "reload collision", "(1, 6), restore base tile after setmetatile 1 6 0x289 TRUE"):
        "Permanent unused PC stairs. Both clinic exit mats are separate.",
    ("MeridianGullsRestClinic", "reload collision", "(10, 4), restore base tile after setmetatile 10 4 0x205 TRUE"):
        "Permanent Mart counter. The clerk is accessible across it and the exit mats stay open.",
    ("MeridianLeagueLobby", "reload collision", "(1, 7), restore base tile after setmetatile 1 7 0x289 TRUE"):
        "Permanent unused PC stairs, apart from both the entrance and League doors.",
    ("MeridianClayturn", "object movement", "setobjectxyperm LOCALID_MERIDIAN_CLAYTURN_DAYCARE_MAN 38 12"):
        "Optional egg-ready position change beside the Day Care. The native egg roll is outside the model.",
}


@dataclass(frozen=True, order=True)
class Source:
    file: str
    line: int

    def __str__(self):
        return f"{self.file}:{self.line}"


@dataclass(frozen=True)
class Instruction:
    op: str
    args: tuple
    source: Source


@dataclass(frozen=True)
class Gate:
    source: Source
    area: str
    kind: str
    effect: str


@dataclass(frozen=True)
class Event:
    area: str
    script: str
    xy: tuple | None = None
    trigger: tuple | None = None
    gate: Gate | None = None
    object_id: str | None = None
    player_xy: tuple | None = None
    arrival: Arrival | None = None
    outcome: int | None = None


@dataclass(frozen=True, order=True)
class Arrival:
    node: tuple
    origin: str = ""
    slot: int = -1


def parse_integer(word):
    try:
        return int(word, 0)
    except ValueError:
        return VALUES.get(word)


def load_validator(engine):
    spec = importlib.util.spec_from_file_location("content", ROOT / "scripts/validate-content.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ENGINE = engine
    return module


class Program:
    def __init__(self, poryscript, engine=ROOT / ".local/engine"):
        self.code = []
        self.labels = {}
        self.hooks = defaultdict(list)
        self.moves_player = set()
        self.instructions_by_source = defaultdict(list)
        self.constants = {}
        self.flag_aliases = {}
        for path in (engine / "include/constants/metatile_labels.h",
                     engine / "include/constants/battle.h",
                     engine / "include/constants/pokemon.h",
                     engine / "include/constants/vars.h",
                     ROOT / "game/include/constants/meridian_survey.h"):
            for name, literal in re.findall(r"^#define\s+(\w+)\s+(0x[0-9a-fA-F]+|\d+)\b", path.read_text(), re.M):
                self.constants[name] = int(literal, 0)
        for name, alias in re.findall(r"^#define\s+(FLAG_\w+)\s+(FLAG_TEMP_\w+)\b",
                                      (engine / "include/constants/flags.h").read_text(), re.M):
            self.flag_aliases[name] = alias
        folder = poryscript.parent
        with TemporaryDirectory(prefix="meridian-gates-") as tmp:
            output = Path(tmp) / "scripts.inc"
            for path in sorted(MAPS.glob("Meridian*/scripts.pory")):
                subprocess.run([
                    poryscript, "-cc", folder / "command_config.json",
                    "-fc", folder / "font_config.json", "-i", path, "-o", output,
                ], check=True, capture_output=True, text=True)
                self.load(output.read_text(), path)
        self.map_labels = set(self.labels)
        self.load((engine / "data/scripts/elite_four.inc").read_text(), engine / "data/scripts/elite_four.inc")
        reset = engine / "data/event_scripts.s"
        name = "EverGrandeCity_HallOfFame_EventScript_ResetEliteFour"
        body = re.search(rf"^{name}::\n(?:\t[^\n]*\n)+", reset.read_text(), re.M)
        if body:
            self.load(f"# {reset.read_text()[:body.start()].count(chr(10)) + 1}\n" + body[0], reset)
        self.load((engine / "data/scripts/movement.inc").read_text(), engine / "data/scripts/movement.inc")
        for area, command in self.instructions_by_source.items():
            for ins in command:
                if ins.op == "map_script":
                    key, label = ins.args
                    if key.endswith("_TABLE"):
                        pc = self.labels[label]
                        while self.code[pc].op == "map_script_2":
                            var, value, script = self.code[pc].args
                            self.hooks[area].append((key, script, (var, value)))
                            pc += 1
                    else:
                        self.hooks[area].append((key, label, None))
        for hooks in self.hooks.values():
            order = {"MAP_SCRIPT_ON_TRANSITION": 0, "MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE": 1,
                     "MAP_SCRIPT_ON_LOAD": 2, "MAP_SCRIPT_ON_RESUME": 3, "MAP_SCRIPT_ON_FRAME_TABLE": 4}
            hooks.sort(key=lambda hook: order.get(hook[0], 5))
        movements = {i.args[1] for i in self.code if i.op == "applymovement"}
        self.movements = {}
        self.movement_timing = {}
        for name in movements & self.labels.keys():
            pc = self.labels[name]
            steps = []
            timing = []
            while self.code[pc].op not in {"stop", "step_end", "return", "end"}:
                op = self.code[pc].op
                if op in WALK_STEPS:
                    steps.append(WALK_STEPS[op])
                    timing.append("walk")
                elif op.startswith("face_"):
                    timing.append("face")
                elif not op.startswith(("face_", "delay_")) and op != "set_invisible":
                    steps.append(None)
                    timing.append(op)
                else:
                    timing.append(op)
                if op.startswith(("walk_", "jump_", "slide_", "ride_", "run_")):
                    self.moves_player.add(name)
                pc += 1
            self.movements[name] = steps
            self.movement_timing[name] = timing

    def number(self, word):
        return self.constants[word] if word in self.constants else parse_integer(word)

    def load(self, compiled, path):
        label = re.compile(r"^(\w+)::?(?:\s+@.*)?$")
        lineno = 1
        file = str(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)
        native = path.suffix != ".pory"
        for native_line, raw in enumerate(compiled.splitlines(), 1):
            if raw.startswith("# "):
                lineno = int(raw.split()[1])
                native = False
            elif match := label.fullmatch(raw):
                self.labels[match[1]] = len(self.code)
            elif raw.startswith("\t"):
                text = raw.strip()
                if not text:
                    continue
                op, _, args = text.partition(" ")
                if op.startswith("."):
                    op = "stop"
                ins = Instruction(op, tuple(a.strip() for a in args.split(",")) if args else (),
                                  Source(file, native_line if native else lineno))
                self.code.append(ins)
                self.instructions_by_source[path.parent.name].append(ins)
        self.code.append(Instruction("stop", (), Source(file, lineno)))


def event_sources(area, field, marker):
    path = MAPS / area.name / "map.json"
    text = path.read_text()
    match = re.search(rf'"{field}"\s*:\s*(?=\[)', text)
    start = match.end()
    _, size = json.JSONDecoder().raw_decode(text[start:])
    return [Source(str(path.relative_to(ROOT)), text.count("\n", 0, start + entry.start()) + 1)
            for entry in re.finditer(rf'"{marker}"\s*:', text[start:start + size])]


def tiles_written(ins, number):
    if ins.op == "setmetatile":
        x, y, tile, solid = map(number, ins.args)
        if None not in (x, y, tile, solid):
            yield (x, y), tile & 0x3FF, bool(solid), None
    elif ins.op == "setmetatileinrange":
        x, y, end_x, end_y, word = map(number, ins.args)
        if None not in (x, y, end_x, end_y, word):
            for tx in range(x, end_x + 1):
                for ty in range(y, end_y + 1):
                    yield (tx, ty), word & 0x3FF, bool(word & 0xC00), word >> 12


class Audit:
    def __init__(self, program, engine):
        self.program = program
        self.v = load_validator(engine)
        self.layouts = {layout["id"]: layout for layout in
                   json.loads((engine / "data/layouts/layouts.json").read_text())["layouts"]}
        self.areas = {area.id: area for area in (
            self.v.Map(path, self.layouts) for path in sorted(MAPS.glob("Meridian*/map.json")))}
        self.original = self.areas.copy()
        self.selected_layouts = {}
        self.variants = {}
        self.gates = set()
        self.proofs = {}
        self.effect_gates = defaultdict(set)
        self.object_effect_gates = {}
        self.flag_gates = defaultdict(set)
        self.blockers = defaultdict(set)
        self.reload_gates = defaultdict(dict)
        self.loaded = set()
        self.layout_choices = set()
        self.pending_choices = {}
        self.tried_choices = set()
        for path in MAPS.glob("Meridian*/scripts.pory"):
            # Poryscript layout transitions in Meridian compare one persistent
            # variable. Defer its interactive writes until the current layout
            # has been explored, so a reachable pump cannot flip the map every pass.
            for key in re.findall(r"if\s*\(var\((VAR_\w+)\)[^{}]+\{\s*setmaplayoutindex\(",
                                  path.read_text()):
                self.layout_choices.add(key)
        self.tiles = {}
        self.coords = {}
        self.approved_steps = set()
        self.position = {}
        self.templates = {}
        self.hidden = {}
        self.inventory = defaultdict(int)
        self.extra_starts = set()
        self.completed_warps = set()
        self.arrivals = defaultdict(set)
        self.walk_ins = {}
        self.party = 0
        self.eggs = 0
        self.wild_attempts = set()
        self.resume = None
        self.state = {}
        self.unknown = defaultdict(set)
        self.native_entries = {}
        self.object_flags = {}
        self.objects = {}
        self.objects_by_flag = defaultdict(list)
        self.quarry_latch = self.read_quarry_latch(engine)
        self.hall_continue = self.read_hall_continue(engine)
        save_location = (engine / "src/save_location.c").read_text()
        self.champion_save_effect = bool(re.search(
            r"void SetChampionSaveWarp\(void\)\s*\{\s*"
            r"gSaveBlock2Ptr->specialSaveWarpFlags \|= CHAMPION_SAVEWARP;\s*\}", save_location))
        field_controls = (engine / "src/field_control_avatar.c").read_text()
        self.safari_door = self.read_safari_door(field_controls)
        self.rig_step = self.read_rig_step(field_controls)
        safari_source = (engine / "src/safari_zone.c").read_text()
        safari_body = safari_source.split("void EnterSafariMode(void)", 1)[1].split("void ExitSafariMode", 1)[0]
        safari_steps = re.findall(r"gSafariZoneStepCounter = (\d+);", safari_body)
        # The shorter native session is sufficient and keeps the proof independent of the mode setting.
        self.safari_steps = min(map(int, safari_steps), default=0) if "SetSafariZoneFlag();" in safari_body else 0
        battle_setup = (engine / "src/battle_setup.c").read_text().split("u16 GetTrainerDefeatFlag(", 1)[1]
        trainer_flags = battle_setup.split("default:", 1)[0]
        self.trainer_flags = dict(re.findall(r"case (TRAINER_\w+):\s*return (FLAG_\w+);", trainer_flags))
        self.survey_gauges = dict(re.findall(r"\[(MERIDIAN_SURVEY_\w+)\]\s*=\s*(MERIDIAN_SURVEY_GAUGE_\w+)",
                                            (ROOT / "game/src/meridian_survey.c").read_text()))
        self.index_native_entries(engine)
        self.round = 0
        self.reach = set()
        self.start = ("MAP_MERIDIAN_HOME", 5, 4)
        new_game = (engine / "src/new_game.c").read_text().split("void NewGameInitData(void)", 1)[1]
        initial_money = re.search(r"SetMoney\(&gSaveBlock1Ptr->money, (\d+)\);", new_game)
        self.money = int(initial_money[1]) if initial_money else None
        for name in re.findall(r"\bFlagSet\((FLAG_MERIDIAN_\w+|FLAG_SYS_B_DASH)\)", new_game):
            self.state[name] = 1
        self.index_gates()

    @staticmethod
    def read_quarry_latch(engine):
        text = (engine / "src/field_specials.c").read_text()
        # Match the complete predicate. A changed native guard needs a new summary.
        match = re.search(
            r"void MeridianTryOpenOldQuarryLatch\(void\)\s*\{\s*"
            r"const struct WarpData \*arrival = &gSaveBlock1Ptr->location;\s*"
            r"if \(arrival->mapGroup == MAP_GROUP\((MAP_\w+)\)\s*"
            r"&& arrival->mapNum == MAP_NUM\(\1\)\s*&& arrival->warpId == (\d+)\s*"
            r"&& gLastUsedWarp.mapGroup == MAP_GROUP\((MAP_\w+)\)\s*"
            r"&& gLastUsedWarp.mapNum == MAP_NUM\(\3\)\s*&& FlagGet\((FLAG_\w+)\)\)\s*"
            r"\{\s*FlagSet\((FLAG_\w+)\);\s*\}\s*\}", text)
        if match:
            target, slot, origin, badge, flag = match.groups()
            return target, int(slot), origin, badge, flag
        return None

    @staticmethod
    def read_hall_continue(engine):
        text = (engine / "src/post_battle_event_funcs.c").read_text()
        rule = re.search(
            r"if \(gSaveBlock1Ptr->location.mapGroup == MAP_GROUP\((MAP_\w+)\)\s*"
            r"&& gSaveBlock1Ptr->location.mapNum == MAP_NUM\(\1\)\)\s*"
            r"SetContinueGameWarpToHealLocation\((HEAL_LOCATION_\w+)\);", text)
        if not rule:
            return None
        text = (engine / "src/data/heal_locations.h").read_text()
        heal = re.search(
            rf"\[{rule[2]} - 1\] = \{{\s*\.mapGroup = MAP_GROUP\((MAP_\w+)\),\s*"
            r"\.mapNum = MAP_NUM\(\1\),\s*\.x = (\d+),\s*\.y = (\d+),\s*\}", text)
        return (rule[1], (heal[1], int(heal[2]), int(heal[3]))) if heal else None

    @staticmethod
    def read_safari_door(field_controls):
        rule = re.search(
            r"if \(GetSafariZoneFlag\(\)\s*"
            r"&& gSaveBlock1Ptr->location.mapGroup == MAP_GROUP\((MAP_\w+)\)\s*"
            r"&& gSaveBlock1Ptr->location.mapNum == MAP_NUM\(\1\)\s*&& warpEventId == (\d+)\)\s*"
            r"\{\s*ScriptContext_SetupScript\((\w+)\);\s*return TRUE;\s*\}", field_controls)
        return (rule[1], int(rule[2]), rule[3]) if rule else None

    @staticmethod
    def read_rig_step(field_controls):
        if "MeridianTryStartRigLead(position->x - MAP_OFFSET, position->y - MAP_OFFSET)" not in field_controls:
            return None
        text = (ROOT / "game/src/meridian_postgame.c").read_text()
        predicate = re.search(
            r"static bool32 IsFirstSandbarVisit\(s16 x, s16 y\)\s*\{\s*"
            r"return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP\((MAP_\w+)\)\s*"
            r"&& gSaveBlock1Ptr->location.mapNum == MAP_NUM\(\1\)\s*"
            r"&& x >= (\d+) && x <= (\d+) && y >= (\d+) && y <= (\d+)\s*"
            r"&& VarGet\((VAR_\w+)\) == (\d+)\s*&& FlagGet\((FLAG_\w+)\);\s*\}", text)
        callback = re.search(
            r"bool32 MeridianTryStartRigLead\(s16 x, s16 y\)\s*\{\s*"
            r"if \(!IsFirstSandbarVisit\(x, y\)\)\s*return FALSE;\s*"
            r"ScriptContext_SetupScript\((\w+)\);\s*return TRUE;\s*\}", text)
        if not predicate or not callback:
            return None
        area, x_min, x_max, y_min, y_max, var, threshold, flag = predicate.groups()
        return (area, range(int(x_min), int(x_max) + 1), range(int(y_min), int(y_max) + 1),
                var, int(threshold), flag, callback[1])

    def register(self, gate):
        self.gates.add(gate)
        return gate

    def index_gates(self):
        for area in self.areas.values():
            aid = area.id
            objects_sources = event_sources(area, "object_events", "local_id")
            assert len(area.objects) == len(objects_sources), area.name
            for obj, src in zip(area.objects, objects_sources):
                flag = obj["flag"]
                key = aid, obj["local_id"]
                self.objects[key] = obj
                self.object_flags[key] = flag
                if parse_integer(flag) == 0:
                    continue
                self.objects_by_flag[aid, self.symbol(flag)].append(key)
                gate = self.register(Gate(src, aid, "object visibility",
                                          f"{obj['local_id']} depends on {flag}"))
                self.flag_gates[self.symbol(flag)].add(gate)
                if self.state.get(flag):
                    self.prove(gate, "NewGameInitData")
            coords = area.data["coord_events"]
            coord_sources = event_sources(area, "coord_events", "type")
            assert len(coords) == len(coord_sources), area.name
            for item, src in zip(coords, coord_sources):
                xy = (item["x"], item["y"])
                key = (aid, *xy)
                if item["type"] != "trigger":
                    continue
                state = (item["var"], item["var_value"])
                label = f"{item['script']} at {xy} when {state[0]} = {state[1]}"
                gate = self.register(Gate(src, aid, "step / seam", label))
                self.coords[key] = Event(aid, item["script"], xy, state, gate)
            commands = self.program.instructions_by_source[area.name]
            openers = defaultdict(list)
            closers = defaultdict(list)
            for ins in commands:
                for xy, tile, solid, _ in tiles_written(ins, self.program.number):
                    if not area.in_bounds(*xy):
                        continue
                    behavior = area.behaviors[tile // 512][tile % 512]
                    closed = solid or (xy in area.warp_tiles and behavior not in self.v.WARP_BEHAVIORS)
                    (closers if closed else openers)[xy].append(ins)
            grouped = defaultdict(set)
            for xy in openers.keys() | closers.keys():
                base = area.blocks[xy[1] * area.width + xy[0]]
                closed = bool(base & 0xC00) or (
                    xy in area.warp_tiles and area.behavior(*xy) not in self.v.WARP_BEHAVIORS)
                if closed and not openers[xy] or not closed and not closers[xy]:
                    continue
                self.blockers[aid].add(xy)
                if openers[xy]:
                    for ins in openers[xy]:
                        grouped[ins].add(xy)
                elif not closed:
                    closure = closers[xy][0]
                    self.reload_gates[aid][xy] = self.register(
                        Gate(closure.source, aid, "reload collision",
                             f"{xy}, restore base tile after {' '.join((closure.op, *closure.args))}"))
            for ins, cells in grouped.items():
                kind = "warp tile" if any(xy in area.warp_tiles for xy in cells) else "collision"
                self.effect_gates[(aid, ins)].add(self.register(Gate(ins.source, aid, kind, str(sorted(cells)))))
            for ins in commands:
                if ins.op in POSITION and ins.args[0] not in PLAYER:
                    gate = self.register(Gate(ins.source, aid, "object movement", " ".join((ins.op, *ins.args))))
                    self.object_effect_gates[ins] = gate
                elif ins.op in WARP or ins.op == "setmaplayoutindex":
                    gate = self.register(Gate(ins.source, aid, "scripted warp / layout", " ".join((ins.op, *ins.args))))
                    self.effect_gates[(aid, ins)].add(gate)
                elif (ins.op in {"call", "goto", "special", "specialvar"} and ins.args
                      and ins.args[-1] not in self.program.map_labels and GEOMETRY_HELPER.search(ins.args[-1])):
                    self.effect_gates[(aid, ins)].add(self.register(
                        Gate(ins.source, aid, "native gate", " ".join((ins.op, *ins.args)))))

    def index_native_entries(self, engine):
        path = ROOT / "game/src/meridian_postgame.c"
        text = path.read_text().split("bool32 MeridianCanEnterPostgameMap", 1)[1].split("\nbool32 ", 1)[0]
        # The runtime applies a common Champion requirement and a switch on the
        # destination map. Unrecognized conditions remain opaque and fail closed.
        file = str(path.relative_to(ROOT))
        line = path.read_text()[:path.read_text().index(text)].count("\n") + 1
        for match in re.finditer(r"case MAP_NUM\((MAP_\w+)\):\s*return ([^;]+);", text):
            dest, expression = match.groups()
            gate = self.register(Gate(Source(file, line + text[:match.start()].count("\n")), dest,
                                      "native map entry", expression))
            self.native_entries[dest] = (gate, expression)
        fieldmap = engine / "src/fieldmap.c"
        text = fieldmap.read_text()
        target = "MAP_MERIDIAN_ROUTE16_FERRY_RUN"
        guard = re.search(rf"&& connection->mapNum == MAP_NUM\({target}\)\)\s*return ([^;]+);", text)
        if guard:
            line = text[:guard.start(1)].count("\n") + 1
            gate = self.register(Gate(Source(str(fieldmap), line), target, "native connection", guard[1]))
            self.native_entries[target] = (gate, guard[1])

    def entry_ready(self, dest, prove=True):
        rule = self.native_entries.get(dest)
        if rule is None:
            return True
        gate, expression = rule
        if self.state.get("FLAG_IS_CHAMPION") != 1:
            return False
        for term in re.split(r"\s*&&\s*", expression):
            if match := re.fullmatch(r"FlagGet\((FLAG_\w+)\)", term):
                if self.state.get(match[1]) != 1:
                    return False
            elif match := re.fullmatch(r"VarGet\((VAR_\w+)\)\s*>=\s*(\d+)", term):
                current = self.state.get(match[1])
                if current is None or current < int(match[2]):
                    return False
            else:
                return False
        if prove:
            self.prove(gate, f"reachable approach to {dest}; Champion and destination check satisfied")
        return True

    def prove(self, gate, via):
        self.proofs.setdefault(gate, f"round {self.round}, {via}")

    def exception(self, gate):
        # A missing approach to one of these maps should still fail the check.
        if gate.area not in self.arrivals:
            return None
        return ALLOWLIST.get((self.original[gate.area].name, gate.kind, gate.effect))

    def symbol(self, name):
        return self.program.flag_aliases.get(name, self.trainer_flags.get(name, name))

    def state_key(self, area, name):
        name = self.symbol(name)
        if name.startswith(("VAR_TEMP_", "FLAG_TEMP_")):
            return area, name
        return name

    def value(self, area, local, word):
        if word in local:
            return local[word]
        if word.startswith(("VAR_RESULT", "VAR_0x800")):
            return None
        if word.startswith(("FLAG_", "VAR_", "TRAINER_")):
            return self.state.get(self.state_key(area, word), 0)
        return self.program.number(word)

    def write(self, event, local, key, value, source):
        local[key] = value
        if key.startswith(("VAR_RESULT", "VAR_0x800")):
            return
        if key.startswith(("FLAG_", "VAR_", "TRAINER_")):
            self.state[self.state_key(event.area, key)] = value
        if value is not None:
            name = self.symbol(key)
            for gate in self.flag_gates.get(name, ()):
                if (not name.startswith("FLAG_TEMP_") or gate.area == event.area) and value:
                    self.prove(gate, f"{event.script}, {source} sets {key}")

    def trigger(self, event, local=None):
        if event.trigger is None:
            return True
        name, expected = event.trigger
        if name == "0":
            return True
        actual = self.value(event.area, local or {}, name)
        return None if actual is None else actual == self.program.number(expected)

    def branch(self, op, args, value, comparison):
        parts = op.split("_")
        if op == "case":
            return self.compare(comparison[0], "eq", value(args[0]))
        suffix = "_".join(parts[2:])
        if suffix in {"set", "unset", "defeated", "not_defeated"}:
            want = 0 if suffix in {"unset", "not_defeated"} else 1
            return self.compare(value(args[0]), "eq", want)
        if suffix in COMPARE:
            return self.compare(comparison[0], suffix, comparison[1])
        if not suffix and op in {"goto_if", "call_if"}:
            cond = parse_integer(args[0])
            if cond is not None and 0 <= cond < len(COMPARE_BY_NUMBER):
                return self.compare(comparison[0], COMPARE_BY_NUMBER[cond], comparison[1])
        return None

    @staticmethod
    def compare(left, op, right):
        return None if left is None or right is None else COMPARE[op](left, right)

    def survey_ready(self, episode, value):
        chapter = value(CHAPTER)
        if None in (chapter, episode, value(TRIED), value(CAUGHT)):
            return None
        if not value(CHAMPION) or chapter < 1 or (value(TRIED) | value(CAUGHT)) & episode:
            return False
        for name, mask_name in self.survey_gauges.items():
            if episode == self.program.number(name):
                return bool(value(GAUGES) & self.program.number(mask_name)) and (
                    name != "MERIDIAN_SURVEY_ENTEI" or value("FLAG_MERIDIAN_MOLTRES_RESOLVED") == 1)
        for species, dest in {
            "REGIROCK": "MAP_MERIDIAN_REGIROCK_CHAMBER", "REGICE": "MAP_MERIDIAN_REGICE_CHAMBER",
            "REGISTEEL": "MAP_MERIDIAN_REGISTEEL_CHAMBER", "DARKRAI": "MAP_MERIDIAN_NEWMOON_ISLET",
        }.items():
            if episode == self.program.number(f"MERIDIAN_SURVEY_{species}"):
                return (species != "DARKRAI" or chapter >= 3) and self.entry_ready(dest, prove=False)
        if episode == self.program.number("MERIDIAN_SURVEY_CRESSELIA"):
            return chapter >= 3 and value("FLAG_MERIDIAN_FULL_MOON_SURVEY_STARTED") == 1
        if episode in {self.program.number("MERIDIAN_SURVEY_LATIAS"), self.program.number("MERIDIAN_SURVEY_LATIOS")}:
            return chapter >= 4
        return False

    def object_visible(self, key):
        return not self.hidden.get(key, self.value(key[0], {}, self.object_flags[key]) == 1)

    def object_position(self, key):
        obj = self.objects[key]
        return self.position.get(key, self.templates.get(key, (obj["x"], obj["y"])))

    def trace(self, event, *, walk_in=False):
        pc = self.program.labels.get(event.script)
        if pc is None:
            return False
        interaction = event.area, event.script
        if interaction in self.completed_warps:
            return False
        local = {}
        call_stack = []
        comparison = None, None
        operands = ()
        displaced = False
        prompted = False
        switch_value = None
        xy = event.player_xy or event.xy
        area = event.area
        outcome = event.outcome
        wild = None
        multi = None
        tag_chosen = False
        safari = False
        payment = None
        movements = {}
        last_mover = None
        visibility = {}

        def value(token):
            if token == "VAR_LAST_TALKED":
                return event.object_id
            if (area, token) in self.objects:
                return token
            return self.value(area, local, token)

        def write(key, data, source):
            if key == CHAMPION and area == HALL_OF_FAME:
                # The rest of the world can use this flag after a valid GameClear return.
                local[key] = data
                return
            for obj_key in self.objects_by_flag.get((area, self.symbol(key)), ()):
                # A flag change controls spawning on the next entry. It does
                # not remove an object already live in this script.
                visibility.setdefault(obj_key, self.object_visible(obj_key))
            self.write(event, local, key, data, source)

        def live(key):
            return visibility.get(key, self.object_visible(key))

        def remove(key, source):
            # The native removal sets the template flag only for a live object.
            if live(key):
                write(self.object_flags[key], 1, source)
                visibility[key] = False
                self.hidden[key] = True
                self.position.pop(key, None)

        def finish():
            if walk_in:
                node = area, *xy
                if self.geometry(node)[1] or any(
                    self.object_visible(key) and self.object_position(key) == xy
                    for key in self.objects if key[0] == area
                ):
                    return None
                self.walk_ins[event.arrival] = node
            return not displaced

        for _ in range(1200):
            ins = self.program.code[pc]
            op, args, src = ins.op, ins.args, ins.source
            pc += 1
            if op == "return":
                if call_stack:
                    pc, caller = call_stack.pop()
                    self.prove_effect(event, caller)
                    continue
                return finish()
            if op in {"end", "endram", "killscript"}:
                return finish()
            if op == "stop":
                break

            jump = op in {"call", "goto"}
            conditional = op.startswith(("goto_if", "call_if")) or op == "case"
            if conditional:
                values = (switch_value, None) if op == "case" else comparison
                jump = self.branch(op, args, value, values)
                if jump is None:
                    self.unknown[area].add(str(src) + f" unresolved {op} {', '.join(args[:-1] or operands)}")
                    break
            if jump:
                name = args[-1]
                if name in PASSIVE_SCRIPTS and op.startswith("call"):
                    continue
                if name not in self.program.labels or len(call_stack) > 24:
                    self.unknown[area].add(str(src) + f" native or recursive call {name}")
                    break
                if op.startswith("call"):
                    call_stack.append((pc, ins))
                pc = self.program.labels[name]
            elif op in {"setflag", "clearflag", "settrainerflag", "cleartrainerflag"}:
                write(args[0], int(op.startswith("set")), src)
            elif op in {"setvar", "copyvar", "setorcopyvar", "addvar", "subvar"}:
                amount = value(args[1])
                if op in {"addvar", "subvar"}:
                    prev = value(args[0])
                    amount = (prev + (amount if op == "addvar" else -amount)
                              if prev is not None and amount is not None else None)
                if prompted and xy is not None and args[0] in self.layout_choices and amount is not None:
                    if value(args[0]) != amount:
                        self.pending_choices[area, xy, args[0], amount] = src
                    local[args[0]] = amount
                else:
                    write(args[0], amount, src)
            elif op == "getplayerxy":
                for i, name in enumerate(args):
                    write(name, xy[i] if xy else None, src)
            elif op == "compare":
                operands = args
                comparison = value(args[0]), value(args[1])
            elif op == "switch":
                switch_value = value(args[0])
            elif op in {"checktrainerflag", "checkflag"}:
                comparison = value(args[0]), 1
            elif op == "checkplayergender":
                write("VAR_RESULT", VALUES["MALE"], src)
            elif op == "multichoicedefault":
                # The starter selection uses MULTI_YESNO and can select its first option.
                write("VAR_RESULT", 0 if "MULTI_YESNO" in args else None, src)
            elif op == "msgbox" and "MSGBOX_YESNO" in args:
                prompted = True
                write("VAR_RESULT", VALUES["NO"] if args[0] == "gText_NicknameThisPokemon" else VALUES["YES"], src)
            elif op == "givemon":
                if self.party + self.eggs < VALUES["PARTY_SIZE"]:
                    self.party += 1
                    write("VAR_RESULT", VALUES["MON_GIVEN_TO_PARTY"], src)
                else:
                    write("VAR_RESULT", 1, src)  # MON_GIVEN_TO_PC
            elif op == "giveegg" and self.party + self.eggs < VALUES["PARTY_SIZE"]:
                self.eggs += 1
            elif op == "checkitemspace":
                write("VAR_RESULT", 1, src)
            elif op == "giveitem_msg":
                amount = value(args[2]) if len(args) > 2 else 1
                self.inventory[args[1]] = max(self.inventory[args[1]], amount or 1)
                write("VAR_RESULT", 1, src)
            elif op in {"giveitem", "finditem", "checkitem"}:
                amount = value(args[1]) if len(args) > 1 else 1
                if op == "checkitem":
                    write("VAR_RESULT", int(self.inventory[args[0]] >= amount) if amount is not None else None, src)
                else:
                    # The proof assumes an available bag slot; track presence, not repeatable quantities.
                    self.inventory[args[0]] = max(self.inventory[args[0]], amount or 1)
                    if op == "finditem" and event.object_id:
                        remove((area, event.object_id), src)
                    write("VAR_RESULT", 1, src)
            elif op == "checkmoney":
                amount = value(args[0])
                write("VAR_RESULT", None if None in (self.money, amount) else int(self.money >= amount), src)
            elif op == "removemoney":
                payment = value(args[0])
                if None in (self.money, payment) or self.money < payment:
                    break
                self.money -= payment
            elif op == "getpartysize":
                write("VAR_RESULT", self.party + self.eggs, src)
            elif op == "setwildbattle":
                wild = args[0]
            elif op == "setmultitrainerbattle":
                multi = args[0], args[2]
            elif op == "multi_do_fixed":
                if not multi or not tag_chosen or self.party < 3:
                    break
                outcome = self.program.number("B_OUTCOME_WON")
                for trainer in multi:
                    write(trainer, 1, src)
            elif op in {"trainerbattle_single", "trainerbattle_double", "trainerbattle_no_intro",
                        "trainerbattle_earlyrival", "trainerbattle_two_trainers"}:
                if not self.party or (op in {"trainerbattle_double", "trainerbattle_two_trainers"} and self.party < 2):
                    break
                first_win = value(args[0]) != 1
                if first_win:
                    write(args[0], 1, src)
                    if op == "trainerbattle_two_trainers":
                        write(args[2], 1, src)
                callback = self.win_callback(ins)
                if callback and first_win:
                    pc = self.program.labels[callback]
                    call_stack.clear()
            elif op == "specialvar" and args[-1] in {
                "MeridianSurveyEncounterReady", "MeridianSurveyEncounterSeen", "GetBattleOutcome",
                "MeridianSurveyCanChooseTagParty", "ScriptCheckFreePokemonStorageSpace",
                "MeridianPostgameResumeRigLead", "HasAllHoennMons",
            }:
                name = args[-1]
                encounter = value("VAR_0x8004")
                if name == "MeridianSurveyEncounterReady":
                    result = self.survey_ready(encounter, value)
                elif name == "MeridianSurveyEncounterSeen":
                    result = None if encounter is None else bool((value(TRIED) | value(CAUGHT)) & encounter)
                elif name == "GetBattleOutcome":
                    result = outcome
                elif name == "MeridianSurveyCanChooseTagParty":
                    result = self.party >= 3
                elif name == "ScriptCheckFreePokemonStorageSpace":
                    result = True  # This itinerary uses empty boxes.
                elif name == "HasAllHoennMons":
                    # The itinerary has only script gifts and a few stationary catches.
                    result = False
                else:
                    result = self.rig_lead_ready(area, xy)
                write(args[0], result, src)
            elif op == "specialvar" or op in RESULT_UNKNOWN:
                write(args[0] if op == "specialvar" else "VAR_RESULT", None, src)
                if op == "specialvar":
                    self.unknown[area].add(str(src) + f" native result {args[-1]}")
            elif op == "special":
                name = args[0]
                if name == "MeridianPostgameSetFarwaterGate":
                    ready = FARWATER in self.native_entries and self.entry_ready(FARWATER, prove=False)
                    write("VAR_TEMP_4", int(ready), src)
                    if ready:
                        self.prove_effect(event, ins)
                elif name == "MeridianTryOpenOldQuarryLatch":
                    arrival = event.arrival
                    if self.quarry_latch and arrival:
                        target, slot, origin, badge, flag = self.quarry_latch
                        if (area, arrival.slot, arrival.origin) == (target, slot, origin) and value(badge) == 1:
                            write(flag, 1, src)
                            self.prove_effect(event, ins)
                elif name == "SetChampionSaveWarp":
                    if self.champion_save_effect:
                        self.prove_effect(event, ins)
                elif name == "GameClear":
                    if self.hall_continue and self.hall_continue[0] == area and value(CHAMPION) == 1:
                        self.write(event, local, CHAMPION, 1, src)
                        self.extra_starts.add(Arrival(self.hall_continue[1], area))
                    return False
                elif name == "EnterSafariMode":
                    safari = self.safari_steps > 0
                elif name == "ExitSafariMode":
                    safari = False
                elif name == "ChooseHalfPartyForBattle":
                    tag_chosen = self.party >= 3
                    write("VAR_RESULT", int(tag_chosen), src)
                elif name == "MeridianSurveyRecordGauge":
                    mask = value("VAR_0x8004")
                    write(GAUGES, value(GAUGES) | mask if mask is not None else None, src)
                elif name == "MeridianSurveyBeginEncounter":
                    mask = value("VAR_0x8004")
                    if not self.survey_ready(mask, value):
                        break
                    write("VAR_TEMP_C", mask, src)
                    write(TRIED, value(TRIED) | mask, src)
                    if mask == self.program.number("MERIDIAN_SURVEY_MOLTRES"):
                        write("FLAG_MERIDIAN_MOLTRES_RESOLVED", 1, src)
                elif name == "MeridianSurveyFinishEncounter":
                    if outcome == self.program.number("B_OUTCOME_CAUGHT"):
                        write(CAUGHT, value(CAUGHT) | value("VAR_TEMP_C"), src)
                elif name == "MeridianSurveyRearmEncounters":
                    write(TRIED, value(TRIED) & value(CAUGHT), src)
                    if not value("FLAG_MERIDIAN_RAYQUAZA_CAUGHT"):
                        write("FLAG_MERIDIAN_RAYQUAZA_TRIED", 0, src)
                elif name in {"BattleSetup_StartLegendaryBattle", "StartRegiBattle"}:
                    if not wild or not self.party:
                        break
                    # Use a returning run on the first attempt. If the game
                    # rearms the encounter, an available ball permits a catch.
                    caught = wild in self.wild_attempts and self.inventory["ITEM_POKE_BALL"] > 0
                    outcome = self.program.number("B_OUTCOME_CAUGHT" if caught else "B_OUTCOME_RAN")
                    if caught:
                        self.inventory["ITEM_POKE_BALL"] -= 1
                    self.wild_attempts.add(wild)
                    for kind, script, trigger in self.program.hooks[self.areas[area].name]:
                        if kind == "MAP_SCRIPT_ON_RESUME":
                            hook = Event(area, script, player_xy=xy, trigger=trigger, outcome=outcome)
                            if self.trigger(hook):
                                self.trace(hook)
                elif name not in PASSIVE_SPECIALS:
                    self.unknown[area].add(str(src) + f" native call {name}")
                    break
            elif op == "applymovement":
                movements[args[0]] = args[1]
                last_mover = args[0]
                if args[0] in PLAYER:
                    displaced |= args[1] in self.program.moves_player or args[1] not in self.program.movements
            elif op in {"waitmovement", "waitmovementall"}:
                target = last_mover if op == "waitmovementall" or args[0] == "0" else args[0]
                # The lobby guards start together and use equal-length paths.
                # A wait also completes simultaneous paths with identical timing.
                timing = self.program.movement_timing.get(movements.get(target))
                waited = [mover for mover, movement in movements.items() if op == "waitmovementall"
                          or mover == target or (timing is not None
                                                  and self.program.movement_timing.get(movement) == timing)]
                for target in waited:
                    steps = self.program.movements.get(movements.pop(target))
                    if target in PLAYER and walk_in:
                        xy = self.moved_position(area, xy, steps)
                        if xy is None:
                            return None
                    elif target not in PLAYER and (key := (area, target)) in self.objects and live(key):
                        if target_xy := self.moved_position(area, self.object_position(key), steps):
                            self.position[key] = target_xy
            elif op in POSITION:
                key = area, event.object_id if args[0] == "VAR_LAST_TALKED" else args[0]
                if key not in self.objects:
                    self.unknown[area].add(str(src) + " unresolved object in calling map")
                    break
                if op in {"setobjectxy", "setobjectxyperm"}:
                    target = tuple(map(value, args[1:]))
                    if None in target:
                        self.unknown[area].add(str(src) + " unresolved object coordinates")
                        break
                    if op == "setobjectxyperm":
                        self.templates[key] = target
                    elif live(key):
                        self.position[key] = target
                elif op == "copyobjectxytoperm":
                    if not live(key):
                        break
                    self.templates[key] = self.object_position(key)
                elif op == "removeobject":
                    remove(key, src)
                else:
                    # TrySpawnObjectEvent ignores the template flag. Automatic
                    # spawning on entry is separately driven by the flag.
                    if not live(key):
                        self.position.pop(key, None)
                    visibility[key] = True
                    self.hidden[key] = False
                if gate := self.object_effect_gates.get(ins):
                    self.prove(gate, f"{event.script} in {area} resolves {key[1]}")
            elif op in {"setmetatile", "setmetatileinrange"}:
                writes = list(tiles_written(ins, value))
                if not writes:
                    break
                for (x, y), tile, solid, z in writes:
                    self.tiles[area, x, y] = tile, solid, z
                self.prove_effect(event, ins)
            elif op in WARP:
                dest = args[0]
                target = tuple(map(parse_integer, args[1:]))
                if dest in self.areas and len(target) == 2 and None not in target:
                    if (dest != self.v.SAFARI_PONDS or (safari and payment and payment > 0)) and self.entry_ready(dest):
                        self.extra_starts.add(Arrival((dest, *target), area))
                        self.prove_effect(event, ins)
                        if payment is not None:
                            self.completed_warps.add(interaction)
                return False
            elif op == "setmaplayoutindex":
                layout = args[0]
                if layout not in self.layouts:
                    self.unknown[area].add(str(src) + f" unknown layout {layout}")
                    break
                key = area, layout
                if key not in self.variants:
                    path = MAPS / self.original[area].name / "map.json"
                    self.variants[key] = self.v.Map(path, self.layouts, layout)
                self.selected_layouts[area] = layout
                self.prove_effect(event, ins)
        return None

    def win_callback(self, ins):
        index = {"trainerbattle_single": 3, "trainerbattle_double": 4}.get(ins.op)
        if index is not None and len(ins.args) > index:
            name = ins.args[index]
            if name in self.program.labels:
                return name
        return None

    def prove_effect(self, event, ins):
        for gate in self.effect_gates.get((event.area, ins), ()):
            point = event.player_xy or event.xy
            self.prove(gate, f"{event.script} from reachable {'map entry' if point is None else point}")

    def rig_lead_ready(self, area, xy):
        if not self.rig_step or xy is None:
            return False
        target, columns, rows, var, threshold, flag, _ = self.rig_step
        return (area == target and xy[0] in columns and xy[1] in rows
                and self.state.get(var) == threshold and self.state.get(flag) == 1)

    def moved_position(self, aid, xy, steps):
        if xy is None or steps is None or None in steps:
            return None
        x, y = xy
        # Scripted walking can cross a closed door; it is not a player input.
        for dx, dy in steps:
            x, y = x + dx, y + dy
            if not self.areas[aid].in_bounds(x, y):
                return None
        return x, y

    def geometry(self, node):
        aid, x, y = node
        area = self.areas[aid]
        if not area.in_bounds(x, y):
            return None
        if state := self.tiles.get(node):
            tile, solid, z = state
            return (area.behaviors[tile // 512][tile % 512], solid, area.elevation(x, y) if z is None else z)
        if (x, y) in self.blockers[aid]:
            return area.behavior(x, y), True, area.elevation(x, y)
        word = area.blocks[y * area.width + x]
        return area.behavior(x, y), bool(word & 0xC00), word >> 12

    def navigate(self):
        v = self.v
        blocked = {(aid, *self.object_position((aid, obj))) for aid, obj in self.objects
                   if self.object_visible((aid, obj))}
        reached = set()
        adjacent_steps = set()
        queue = deque()
        safari_distance = {}
        self.arrivals.clear()
        self.door_calls = set()

        def enqueue(node, distance):
            if node[0] in v.SAFARI_INSIDE:
                if distance is None or distance >= self.safari_steps or node in safari_distance:
                    return
                safari_distance[node] = distance
            queue.append(node)

        def arrive(arrival, distance=None):
            aid = arrival.node[0]
            if self.geometry(arrival.node) is None:
                return
            if aid in v.SAFARI_INSIDE and (distance is None or distance >= self.safari_steps):
                return
            self.arrivals[aid].add(arrival)
            if self.frame_walk_in(aid):
                # Keep the entry witness for scripted hooks. Only the position
                # after the frame script can seed ordinary walking.
                if arrival in self.walk_ins:
                    queue.append(self.walk_ins[arrival])
            else:
                enqueue(arrival.node, distance)

        arrive(Arrival(self.start))
        for arrival in sorted(self.extra_starts):
            arrive(arrival, 0 if arrival.node[0] == v.SAFARI_PONDS else None)
        if self.resume is not None:
            arrive(Arrival(self.resume))
        surf = self.state.get("FLAG_MERIDIAN_SURF_RECEIVED") == 1 and self.state.get("FLAG_BADGE08_GET") == 1
        while queue:
            node = queue.popleft()
            if node in reached or (current := self.geometry(node)) is None:
                continue
            aid, x, y = node
            area = self.areas[aid]
            reached.add(node)
            if aid not in self.loaded:
                continue
            distance = safari_distance[node] + 1 if node in safari_distance else None
            push = v.SURF_CURRENTS.get(current[0])
            for dx, dy in (push,) if push else v.DIRECTIONS.values():
                nx, ny = x + dx, y + dy
                dest = (aid, nx, ny)
                if not area.in_bounds(nx, ny):
                    for link in area.connections:
                        target = self.areas.get(link["map"])
                        if target is None or (landing := v.crossing(area, target, link, nx, ny)) is None:
                            continue
                        seam = target.id, *landing
                        tile = self.geometry(seam)
                        if (tile and not tile[1] and seam not in blocked
                                and v.compatible_elevations(current[2], tile[2]) and self.entry_ready(target.id)):
                            if self.step(seam, adjacent_steps):
                                arrive(Arrival(seam, aid), distance)
                    continue
                behavior, solid, elevation = self.geometry(dest)
                if dest in blocked:
                    continue
                warp = area.warp_tiles.get((nx, ny))
                if warp and behavior in v.WARP_BEHAVIORS:
                    door = behavior == v.ANIMATED_DOOR
                    closed = (nx, ny) in self.blockers[aid] and solid
                    valid = dy == -1 and not closed if door else not solid
                    expected = int(warp["elevation"])
                    level = current[2] if elevation in (0, 15) else elevation
                    valid &= expected in (0, level)
                    if (valid and warp["dest_map"] in self.areas and warp["dest_map"] != v.SAFARI_PONDS
                            and self.entry_ready(warp["dest_map"])):
                        if (self.safari_door and node in safari_distance and aid == self.safari_door[0]
                                and area.warps.index(warp) == self.safari_door[1]):
                            self.door_calls.add((aid, x, y, self.safari_door[2]))
                            continue
                        if self.step(dest, adjacent_steps):
                            arrive(Arrival(v.warp_landing(self.areas, warp), aid, int(warp["dest_warp_id"])), distance)
                    continue
                if solid:
                    continue
                if v.LEDGE_JUMPS.get(behavior) == (dx, dy):
                    jump = aid, nx + dx, ny + dy
                    land = self.geometry(jump)
                    if land and not land[1] and jump not in blocked and self.step(jump, adjacent_steps):
                        enqueue(jump, distance)
                    continue
                water = elevation == 1 and behavior in (v.SURF_ENCOUNTER_BEHAVIORS | v.SURF_CURRENTS.keys())
                if elevation == 1 and (not surf or not water):
                    continue
                if v.compatible_elevations(current[2], elevation) or (surf and {current[2], elevation} == {1, 3}):
                    if self.step(dest, adjacent_steps):
                        enqueue(dest, distance)
        return reached, adjacent_steps

    def step(self, dest, pending):
        if dest in self.coords:
            pending.add(dest)
            return dest in self.approved_steps
        return True

    def approach(self, area, event, xy):
        x, y = xy
        is_object = "local_id" in event
        facing = event.get("player_facing_dir", "BG_EVENT_PLAYER_FACING_ANY")
        directions = {(0, -1): "NORTH", (0, 1): "SOUTH", (1, 0): "EAST", (-1, 0): "WEST"}
        for (dx, dy), name in directions.items():
            if not is_object and facing not in ("BG_EVENT_PLAYER_FACING_ANY", "BG_EVENT_PLAYER_FACING_" + name):
                continue
            for distance in (1, 2) if is_object else (1,):
                point = x - dx * distance, y - dy * distance
                node = (area.id, *point)
                if node not in self.reach:
                    continue
                if not self.v.compatible_elevations(self.geometry(node)[2], int(event.get("elevation", 0))):
                    continue
                if distance == 2:
                    counter = self.geometry((area.id, x - dx, y - dy))
                    if not counter or counter[0] != self.v.COUNTER:
                        continue
                return point
        return None

    def frame_walk_in(self, area):
        return area.startswith(LEAGUE) and any(
            kind == "MAP_SCRIPT_ON_FRAME_TABLE" for kind, _, _ in self.program.hooks[self.areas[area].name])

    def prove_redundant_steps(self):
        for key, obj in self.objects.items():
            if (obj["movement_type"] not in STATIONARY or obj["movement_range_x"]
                    or obj["movement_range_y"] or not self.object_visible(key)):
                continue
            aid = key[0]
            x, y = self.object_position(key)
            event = self.coords.get((aid, x, y))
            if event is None or event.gate in self.proofs or self.trigger(event) is not False:
                continue
            tile = self.geometry((aid, x, y))
            if not tile or not self.v.compatible_elevations(tile[2], int(obj["elevation"])):
                continue
            for dx, dy in self.v.DIRECTIONS.values():
                neighbor = (aid, x + dx, y + dy)
                other = self.coords.get(neighbor)
                if (other and (other.script, other.trigger) == (event.script, event.trigger)
                        and other.gate in self.proofs and neighbor in self.approved_steps):
                    self.prove(event.gate, f"stationary {key[1]} occupies tile; same trigger disabled via {other.xy}")
                    break

    def run(self):
        for self.round in range(1, len(self.areas) * 2):
            before = self.snapshot()
            self.pending_choices.clear()
            self.reach, pending = self.navigate()
            for aid in sorted(self.arrivals):
                area = self.areas[aid]
                self.loaded.add(aid)
                self.map_hooks(area)
                if self.frame_walk_in(aid) and not any(a in self.walk_ins for a in self.arrivals[aid]):
                    continue
                for obj in area.objects:
                    key = aid, obj["local_id"]
                    if not self.object_visible(key):
                        continue
                    xy = self.object_position(key)
                    if player := self.approach(area, obj, xy):
                        self.trace(Event(aid, obj["script"], xy, object_id=obj["local_id"], player_xy=player))
                for item in area.data["bg_events"]:
                    xy = item["x"], item["y"]
                    if item.get("script") and (player := self.approach(area, item, xy)):
                        self.trace(Event(aid, item["script"], xy, player_xy=player))
            for aid, x, y, script in sorted(self.door_calls):
                self.trace(Event(aid, script, player_xy=(x, y)))
            if self.rig_step and self.state.get(self.rig_step[3]) == self.rig_step[4]:
                point = min((node for node in self.reach if self.rig_lead_ready(node[0], node[1:])), default=None)
                if point:
                    self.trace(Event(point[0], self.rig_step[-1], player_xy=point[1:]))
            for node in sorted(pending):
                evt = self.coords[node]
                active = self.trigger(evt)
                if active is None:
                    self.approved_steps.discard(node)
                    continue
                if not active or self.trace(evt) or self.trigger(evt) is False:
                    self.approved_steps.add(node)
                    self.prove(evt.gate, f"approach {evt.xy}, tested {evt.trigger[0]}")
                else:
                    self.approved_steps.discard(node)
            self.prove_redundant_steps()
            if before == self.snapshot():
                unused = self.pending_choices.keys() - self.tried_choices
                if not unused:
                    break
                choice = min(unused)
                area, standing, var, value = choice
                self.state[var] = value
                self.resume = (area, *standing)
                self.tried_choices.add(choice)
        else:
            raise RuntimeError("progression analysis did not converge")
        return set(self.arrivals)

    def map_hooks(self, area):
        hooks = self.program.hooks[area.name]
        aid = area.id
        base = {}
        previous = {}
        # Reset the reload-only tiles to the map file, then let the native load
        # scripts reapply their closures. Opaque load hooks withdraw the proof.
        original = self.original[aid]
        for x, y in self.reload_gates[aid]:
            key = aid, x, y
            previous[key] = self.tiles.get(key)
            word = original.blocks[y * original.width + x]
            base[key] = word & 0x3FF, bool(word & 0xC00), word >> 12
        self.tiles.update(base)
        self.selected_layouts.pop(aid, None)
        supported = True
        arrivals = sorted(self.arrivals[aid])
        needs_latch = any(ins.op == "special" and ins.args == ("MeridianTryOpenOldQuarryLatch",)
                          for ins in self.program.instructions_by_source[area.name])
        # Only the transition's quarry check distinguishes the incoming warp.
        if needs_latch and self.quarry_latch:
            _, slot, origin, _, _ = self.quarry_latch
            arrivals.sort(key=lambda a: ((a.origin, a.slot) != (origin, slot), a))
        arrival = arrivals[0]
        frames = []
        for kind, script, trigger in hooks:
            event = Event(aid, script, trigger=trigger, arrival=arrival, player_xy=arrival.node[1:])
            if kind == "MAP_SCRIPT_ON_FRAME_TABLE":
                frames.append(event)
                continue
            active = self.trigger(event)
            if active is None:
                supported = False
            elif active and self.trace(event) is None:
                supported = False
            if kind == "MAP_SCRIPT_ON_TRANSITION":
                for obj in area.objects:
                    key = aid, obj["local_id"]
                    self.hidden.pop(key, None)
                    if key in self.templates:
                        self.position.pop(key, None)
        layout = self.selected_layouts.get(aid)
        self.areas[aid] = self.variants[aid, layout] if layout else self.original[aid]
        for key, raw in base.items():
            if not supported and self.tiles[key] == raw:
                if previous[key] is None:
                    self.tiles.pop(key)
                else:
                    self.tiles[key] = previous[key]
            elif self.tiles[key] == raw:
                self.prove(self.reload_gates[aid][key[1:]], "reachable map load leaves the tile open before frame scripts")
        walk_in = self.frame_walk_in(aid)
        if not walk_in or (arrival not in self.walk_ins and self.state.get(CHAMPION) != 1):
            for event in frames:
                if self.trigger(event):
                    self.trace(event, walk_in=walk_in)

    def snapshot(self):
        return (self.state.copy(), self.tiles.copy(), self.position.copy(), self.hidden.copy(),
                self.inventory.copy(), self.approved_steps.copy(), self.extra_starts.copy(), self.loaded.copy(),
                self.selected_layouts.copy(), self.resume, self.templates.copy(), self.walk_ins.copy(),
                self.money, self.party, self.eggs, self.wild_attempts.copy(), self.completed_warps.copy())


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--engine", type=Path, default=ROOT / ".local/engine", help="prepared pinned engine")
    cli.add_argument("--poryscript", type=Path, default=PORYSCRIPT, help="poryscript binary with adjacent configs")
    cli.add_argument("--all", action="store_true", help="include proved gates")
    cli.add_argument("--strict", action="store_true", help="exit 1 if any gate remains unproved")
    args = cli.parse_args()
    audit = Audit(Program(args.poryscript.resolve(), args.engine.resolve()), args.engine.resolve())
    reached = audit.run()
    exceptions = {gate: reason for gate in audit.gates - audit.proofs.keys()
                  if (reason := audit.exception(gate))}
    for gate in sorted(audit.gates, key=lambda g: (g.source, g.kind, g.effect)):
        proof = audit.proofs.get(gate)
        if proof and not args.all:
            continue
        verdict = "PROVED" if proof else "ALLOWLISTED" if gate in exceptions else "UNPROVED"
        detail = proof or exceptions.get(gate) or ("no supported opener from a reachable approach" if gate.area in reached
                                                   else "no supported path to map")
        print(f"{gate.source}: {verdict} {gate.kind}: {' '.join(gate.effect.split())} [{detail}]")
    for area in sorted(audit.unknown):
        for issue in sorted(audit.unknown[area]):
            print(f"{issue} [outside the supported script model]")
    count = len(audit.gates) - len(audit.proofs) - len(exceptions)
    print(f"Maps {len(reached)}/{len(audit.areas)} reached in {audit.round} rounds. "
          f"Gates {len(audit.proofs)}/{len(audit.gates)} proved, {len(exceptions)} allowlisted, {count} unproved.")
    print("Static abstraction only: battle wins, room and coordinate reachability, and supported script effects. "
          "Review native handlers, map reloads and any unproved gate in mGBA.")
    return int(args.strict and count > 0)


if __name__ == "__main__":
    raise SystemExit(main())

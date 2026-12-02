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
    "SpawnCameraObject", "RemoveCameraObject", "SetChampionSaveWarp",
    "MeridianPlayRayquazaDescent", "MeridianResolveStarterChoice", "DrawWholeMapView",
}
RESULT_UNKNOWN = {
    "checkmoney", "getpartysize", "dynmultichoice", "multichoice",
    "multichoicegrid", "getmonname", "checkpartymove", "dotimebasedevents",
}
PASSIVE_SCRIPTS = {"Common_EventScript_PlayGymBadgeFanfare"}
GEOMETRY_HELPER = re.compile(r"Open|Close|Gate|Door|Shutter|Layout|Latch|Warp|TurnBack|AdvanceToNextRoom")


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
    def __init__(self, poryscript):
        self.code = []
        self.labels = {}
        self.hooks = defaultdict(list)
        self.moves_player = set()
        self.instructions_by_source = defaultdict(list)
        folder = poryscript.parent
        with TemporaryDirectory(prefix="meridian-gates-") as tmp:
            output = Path(tmp) / "scripts.inc"
            for path in sorted(MAPS.glob("Meridian*/scripts.pory")):
                subprocess.run([
                    poryscript, "-cc", folder / "command_config.json",
                    "-fc", folder / "font_config.json", "-i", path, "-o", output,
                ], check=True, capture_output=True, text=True)
                self.load(output.read_text(), path)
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
        movements = {i.args[1] for i in self.code if i.op == "applymovement" and i.args[0] in PLAYER}
        for name in movements & self.labels.keys():
            pc = self.labels[name]
            while self.code[pc].op not in {"stop", "step_end", "return", "end"}:
                if self.code[pc].op.startswith(("walk_", "jump_", "slide_", "ride_", "run_")):
                    self.moves_player.add(name)
                    break
                pc += 1

    def load(self, compiled, path):
        label = re.compile(r"^(\w+)::?$")
        lineno = 1
        file = str(path.relative_to(ROOT))
        for raw in compiled.splitlines():
            if raw.startswith("# "):
                lineno = int(raw.split()[1])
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
                                  Source(file, lineno))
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


def tiles_written(ins):
    if ins.op == "setmetatile":
        x, y, tile, solid = map(parse_integer, ins.args)
        if None not in (x, y, tile, solid):
            yield (x, y), tile & 0x3FF, bool(solid), None
    elif ins.op == "setmetatileinrange":
        x, y, end_x, end_y, word = map(parse_integer, ins.args)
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
        self.hidden = {}
        self.inventory = defaultdict(int)
        self.extra_starts = set()
        self.resume = None
        self.state = {}
        self.unknown = defaultdict(set)
        self.native_entries = {}
        self.object_flags = {}
        self.index_native_entries(engine)
        self.round = 0
        self.reach = set()
        self.start = ("MAP_MERIDIAN_HOME", 5, 4)
        new_game = (engine / "src/new_game.c").read_text().split("void NewGameInitData(void)", 1)[1]
        for name in re.findall(r"\bFlagSet\((FLAG_MERIDIAN_\w+|FLAG_SYS_B_DASH)\)", new_game):
            self.state[name] = 1
        self.index_gates()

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
                self.object_flags[aid, obj["local_id"]] = flag
                if parse_integer(flag) == 0:
                    continue
                gate = self.register(Gate(src, aid, "object visibility",
                                          f"{obj['local_id']} depends on {flag}"))
                self.flag_gates[flag].add(gate)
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
                for xy, tile, solid, _ in tiles_written(ins):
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
                    self.reload_gates[aid][xy] = self.register(
                        Gate(closers[xy][0].source, aid, "reload collision", f"{xy}, restore base tile"))
            for ins, cells in grouped.items():
                kind = "warp tile" if any(xy in area.warp_tiles for xy in cells) else "collision"
                self.effect_gates[(aid, ins)].add(self.register(Gate(ins.source, aid, kind, str(sorted(cells)))))
            for ins in commands:
                if ins.op in POSITION and ins.args[0] not in PLAYER:
                    gate = self.register(Gate(ins.source, aid, "object movement", " ".join((ins.op, *ins.args))))
                    self.effect_gates[(aid, ins)].add(gate)
                elif ins.op in WARP or ins.op == "setmaplayoutindex":
                    gate = self.register(Gate(ins.source, aid, "scripted warp / layout", " ".join((ins.op, *ins.args))))
                    self.effect_gates[(aid, ins)].add(gate)
                elif (ins.op in {"call", "goto", "special", "specialvar"} and ins.args
                      and ins.args[-1] not in self.program.labels and GEOMETRY_HELPER.search(ins.args[-1])):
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

    def entry_ready(self, dest):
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
        self.prove(gate, f"reachable approach to {dest}; Champion and destination check satisfied")
        return True

    def prove(self, gate, via):
        self.proofs.setdefault(gate, f"round {self.round}, {via}")

    def state_key(self, area, name):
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
        return parse_integer(word)

    def write(self, event, local, key, value, source):
        local[key] = value
        if key.startswith(("VAR_RESULT", "VAR_0x800")):
            return
        if key.startswith(("FLAG_", "VAR_", "TRAINER_")):
            self.state[self.state_key(event.area, key)] = value
        if value is not None:
            for gate in self.flag_gates.get(key, ()):
                if (not key.startswith("FLAG_TEMP_") or gate.area == event.area) and value:
                    self.prove(gate, f"{event.script}, {source} sets {key}")

    def trigger(self, event, local=None):
        if event.trigger is None:
            return True
        name, expected = event.trigger
        if name == "0":
            return True
        actual = self.value(event.area, local or {}, name)
        return None if actual is None else actual == parse_integer(expected)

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

    def trace(self, event):
        pc = self.program.labels.get(event.script)
        if pc is None:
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
        def value(token):
            return self.value(area, local, token)

        def write(key, data, source):
            self.write(event, local, key, data, source)

        for _ in range(1200):
            ins = self.program.code[pc]
            op, args, src = ins.op, ins.args, ins.source
            pc += 1
            if op == "return":
                if call_stack:
                    pc = call_stack.pop()
                    continue
                return not displaced
            if op in {"end", "endram", "killscript"}:
                return not displaced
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
                    call_stack.append(pc)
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
                write("VAR_RESULT", VALUES["YES"], src)
            elif op == "givemon":
                write("VAR_RESULT", VALUES["MON_GIVEN_TO_PARTY"], src)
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
                        flag = self.object_flags[area, event.object_id]
                        write(flag, 1, src)
                        self.hidden[area, event.object_id] = True
                    write("VAR_RESULT", 1, src)
            elif op in {"trainerbattle_single", "trainerbattle_double", "trainerbattle_no_intro",
                        "trainerbattle_earlyrival", "trainerbattle_two_trainers"}:
                first_win = value(args[0]) != 1
                if first_win:
                    write(args[0], 1, src)
                    if op == "trainerbattle_two_trainers":
                        write(args[2], 1, src)
                callback = self.win_callback(ins)
                if callback and first_win:
                    pc = self.program.labels[callback]
                    call_stack.clear()
            elif op == "specialvar" and args[-1] == "MeridianSurveyEncounterReady" and self.state.get("FLAG_IS_CHAMPION") != 1:
                # The native helper always returns false before the Hall of Fame.
                write(args[0], 0, src)
            elif op == "specialvar" or op in RESULT_UNKNOWN:
                write(args[0] if op == "specialvar" else "VAR_RESULT", None, src)
                if op == "specialvar":
                    self.unknown[area].add(str(src) + f" native result {args[-1]}")
            elif op == "special" and args[0] == "MeridianPostgameSetFarwaterGate":
                # Native helper only updates the caller's temporary trigger var.
                ready = self.state.get("FLAG_IS_CHAMPION") == 1 and (self.state.get("VAR_MERIDIAN_POSTGAME_CHAPTER") or 0) >= 4
                write("VAR_TEMP_4", int(ready), src)
                if ready:
                    self.prove_effect(event, ins)
            elif op == "special" and args[0] not in PASSIVE_SPECIALS:
                self.unknown[area].add(str(src) + f" native call {args[0]}")
                break
            elif op == "applymovement" and args[0] in PLAYER:
                displaced |= args[1] in self.program.moves_player
            elif op in POSITION:
                key = area, args[0]
                if op in {"setobjectxy", "setobjectxyperm"}:
                    target = tuple(map(value, args[1:]))
                    if None in target:
                        self.unknown[area].add(str(src) + " unresolved object coordinates")
                        break
                    self.position[key] = target
                elif op == "copyobjectxytoperm":
                    self.unknown[area].add(str(src) + " position copied from live object")
                    continue
                else:
                    self.hidden[key] = op == "removeobject"
                    if op == "removeobject" and key in self.object_flags:
                        write(self.object_flags[key], 1, src)
                self.prove_effect(event, ins)
            elif op in {"setmetatile", "setmetatileinrange"}:
                for (x, y), tile, solid, z in tiles_written(ins):
                    self.tiles[area, x, y] = tile, solid, z
                self.prove_effect(event, ins)
            elif op in WARP:
                dest = args[0]
                target = tuple(map(parse_integer, args[1:]))
                if dest in self.areas and len(target) == 2 and None not in target:
                    if self.entry_ready(dest):
                        self.extra_starts.add((dest, *target))
                        self.prove_effect(event, ins)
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
        blocked = set()
        for aid, area in self.areas.items():
            for obj in area.objects:
                key = aid, obj["local_id"]
                if self.hidden.get(key, self.value(aid, {}, obj["flag"]) == 1):
                    continue
                xy = self.position.get(key, (obj["x"], obj["y"]))
                blocked.add((aid, *xy))
        reached = set()
        adjacent_steps = set()
        queue = deque([self.start, *sorted(self.extra_starts)])
        if self.resume is not None:
            queue.append(self.resume)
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
                            self.step(seam, adjacent_steps, queue)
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
                        self.step(dest, adjacent_steps, None)
                        if dest not in self.coords or dest in self.approved_steps:
                            queue.append(v.warp_landing(self.areas, warp))
                    continue
                if solid:
                    continue
                if v.LEDGE_JUMPS.get(behavior) == (dx, dy):
                    jump = aid, nx + dx, ny + dy
                    land = self.geometry(jump)
                    if land and not land[1] and jump not in blocked:
                        self.step(jump, adjacent_steps, queue)
                    continue
                water = elevation == 1 and behavior in (v.SURF_ENCOUNTER_BEHAVIORS | v.SURF_CURRENTS.keys())
                if elevation == 1 and (not surf or not water):
                    continue
                if v.compatible_elevations(current[2], elevation) or (surf and {current[2], elevation} == {1, 3}):
                    self.step(dest, adjacent_steps, queue)
        return reached, adjacent_steps

    def step(self, dest, pending, queue):
        if dest in self.coords:
            pending.add(dest)
            if dest not in self.approved_steps:
                return
        if queue is not None:
            queue.append(dest)

    def approach(self, area, event, xy):
        x, y = xy
        for dx, dy in self.v.DIRECTIONS.values():
            for distance in (1, 2):
                point = x + dx * distance, y + dy * distance
                node = (area.id, *point)
                if node in self.reach and self.v.interaction_position_reachable(area, event, {node}, xy):
                    return point
        return None

    def run(self):
        for self.round in range(1, len(self.areas) * 2):
            before = self.snapshot()
            self.pending_choices.clear()
            self.reach, pending = self.navigate()
            for aid in sorted({node[0] for node in self.reach}):
                area = self.areas[aid]
                self.loaded.add(aid)
                self.map_hooks(area)
                for obj in area.objects:
                    key = aid, obj["local_id"]
                    if self.hidden.get(key, self.value(aid, {}, obj["flag"]) == 1):
                        continue
                    xy = self.position.get(key, (obj["x"], obj["y"]))
                    if player := self.approach(area, obj, xy):
                        self.trace(Event(aid, obj["script"], xy, object_id=obj["local_id"], player_xy=player))
                for item in area.data["bg_events"]:
                    xy = item["x"], item["y"]
                    if item.get("script") and (player := self.approach(area, item, xy)):
                        self.trace(Event(aid, item["script"], xy, player_xy=player))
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
        return {node[0] for node in self.reach}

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
        for kind, script, trigger in hooks:
            event = Event(aid, script, trigger=trigger)
            active = self.trigger(event)
            if active is None:
                supported = False
            elif active and self.trace(event) is None and kind != "MAP_SCRIPT_ON_FRAME_TABLE":
                supported = False
        layout = self.selected_layouts.get(aid)
        self.areas[aid] = self.variants[aid, layout] if layout else self.original[aid]
        for key, raw in base.items():
            if not supported and self.tiles[key] == raw:
                if previous[key] is None:
                    self.tiles.pop(key)
                else:
                    self.tiles[key] = previous[key]
            elif self.tiles[key] == raw:
                self.prove(self.reload_gates[aid][key[1:]], "reachable map reload with no closure")

    def snapshot(self):
        return (self.state.copy(), self.tiles.copy(), self.position.copy(), self.hidden.copy(),
                self.inventory.copy(), self.approved_steps.copy(), self.extra_starts.copy(), self.loaded.copy(), self.selected_layouts.copy(), self.resume)


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--engine", type=Path, default=ROOT / ".local/engine", help="prepared pinned engine")
    cli.add_argument("--poryscript", type=Path, default=PORYSCRIPT, help="poryscript binary with adjacent configs")
    cli.add_argument("--all", action="store_true", help="include proved gates")
    cli.add_argument("--strict", action="store_true", help="exit 1 if any gate remains unproved")
    args = cli.parse_args()
    audit = Audit(Program(args.poryscript.resolve()), args.engine.resolve())
    reached = audit.run()
    for gate in sorted(audit.gates, key=lambda g: (g.source, g.kind, g.effect)):
        proof = audit.proofs.get(gate)
        if proof and not args.all:
            continue
        verdict = "PROVED" if proof else "UNPROVED"
        detail = proof or ("no supported opener from a reachable approach" if gate.area in reached
                           else "no supported path to map")
        print(f"{gate.source}: {verdict} {gate.kind}: {' '.join(gate.effect.split())} [{detail}]")
    for area in sorted(audit.unknown):
        for issue in sorted(audit.unknown[area]):
            print(f"{issue} [outside the supported script model]")
    count = len(audit.gates) - len(audit.proofs)
    print(f"Maps {len(reached)}/{len(audit.areas)} reached in {audit.round} rounds. "
          f"Gates {len(audit.proofs)}/{len(audit.gates)} proved, {count} unproved.")
    print("Static abstraction only: battle wins, room and coordinate reachability, and supported script effects. "
          "Review native handlers, map reloads and any unproved gate in mGBA.")
    return int(args.strict and count > 0)


if __name__ == "__main__":
    raise SystemExit(main())

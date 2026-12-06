#!/usr/bin/env python3
"""Audit player-facing Meridian text against the prepared engine."""

import argparse
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, replace
from functools import lru_cache
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ENGINE = ROOT / ".local/engine"
DEFAULT_PORYSCRIPT = ROOT / ".local/tools/poryscript/poryscript-mac/poryscript"
LITERAL = r'"(?:[^"\\]|\\.)*"'
COMMENTS = re.compile(rf'{LITERAL}|//[^\n]*|/\*[\s\S]*?\*/')
LABEL = re.compile(r"^([A-Za-z_]\w*)::?[ \t]*(?:@[^\n]*)?$", re.M)
TOKEN = re.compile(r"\\.|\{[^{}]*\}|.", re.S)
SYMBOL = re.compile(r"\b[A-Za-z_]\w*\b")
WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
CHARMAP = re.compile(r"^('(?:[^'\\]|\\.)+'|[A-Z0-9_]+)\s*=\s*((?:[0-9A-F]{2}\b\s*)+)")
C_TEXT = re.compile(rf"\b(?:_|COMPOUND_STRING|ITEM_NAME)\(\s*((?:{LITERAL}\s*)+)\)")
C_DECL = re.compile(r"\b([A-Za-z_]\w*)\s*\[[^\]\n]*\]\s*=\s*$")
ASM_TEXT = re.compile(rf"^[ \t]*\.string\s+({LITERAL})", re.M)
SOURCE_MARKER = re.compile(r'^# (\d+) "[^"]+"', re.M)
MAP_TRAVEL = re.compile(
    r"^\s*(?:warp\w*|setdynamicwarp|setdivewarp|setescapewarp)[\s(]+(MAP_\w+)", re.M
)
FIELD_TEXT = re.compile(
    r"^\s*(msgbox|message(?:autoscroll)?|loadword|trainerbattle\w*|dynmultichoice|dynmultipush)\s+([^\n@]+)",
    re.M,
)
MULTICHOICE = re.compile(
    r"^\s*(multichoice(?:default|grid)?)\s+[^,\n]+,\s*[^,\n]+,\s*(MULTI_\w+)", re.M
)
FONT_TABLES = {
    0: "Small", 1: "Normal", 2: "Short", 3: "Short", 4: "Short", 5: "Short",
    7: "Narrow", 8: "SmallNarrow", 10: "Narrower", 11: "SmallNarrower",
    12: "ShortNarrow", 13: "ShortNarrower",
}
# The sweeps resolved these shared engine screens separately from the map graph.
SCREEN_SOURCES = (
    "src/birch_pc.c", "src/frontier_util.c", "src/hall_of_fame.c",
    "src/main_menu.c", "src/option_menu.c", "src/pokedex.c",
    "src/pokemon_summary_screen.c", "src/start_menu.c", "src/trainer_card.c",
)
SWEEP_TABLES = (
    "src/data/battle_frontier/apprentice.h",
    "src/data/battle_frontier/battle_frontier_trainers.h",
    "src/data/easy_chat/easy_chat_group_trainer.h",
    "src/data/easy_chat/easy_chat_group_events.h",
)
ROOT_EVENTS = (
    "EventScript_PC", "EventScript_PcTurnOn", "SafariZone_EventScript_RetirePrompt",
)
INTENTIONAL_FRAGMENTS = {
    "gText_EmptyString5", "gText_EmptyString6", "gText_LineBreak", "gText_NewLine2",
    "sExpandedPlaceholder_PokedexDescription", "sText_DexEmptyString",
}
VARIABLE = "\ufffc"
KEY_TERMS = ("POKéMON", "POKéDEX", "SURVEY LOG", "GAUNTLET")
UNKNOWN = re.compile(r"\b(?:TODO|FIXME|TBD|XXX|PLACEHOLDER|LOREM(?:\s+IPSUM)?)\b", re.I)
DEBUG = re.compile(
    r"\b(?:EMERALD DEBUG|DEBUG MENU|DEBUG MODE|TEST (?:MESSAGE|TEXT|SCRIPT|DIALOGUE)|"
    r"DUMMY (?:MESSAGE|TEXT|SCRIPT)|THIS IS (?:A )?TEST MESSAGE)\b", re.I
)
DRAFT = re.compile(r"\[\s*(?:draft|insert|write|wip|todo|placeholder)\b|\b(?:TK|WIP)\b", re.I)
MISSING_ESCAPE = re.compile(r"(?<=[.!?])([nlp])(?=[A-Z])")
WORD_SEED = Path(__file__).with_name("text_words.txt")


@dataclass(frozen=True)
class Entry:
    path: str
    line: int
    label: str
    body: str
    box: str = ""
    scope: str = ""
    end_line: int = 0

    @property
    def location(self):
        return f"{self.path}:{self.line}"


@dataclass(frozen=True)
class Block:
    path: str
    label: str
    line: int
    body: str


def unquote(block):
    return "".join(literal[1:-1] for literal in re.findall(LITERAL, block))


def mask_comments(source):
    # Keep offsets and line numbers, even inside multiline comments.
    return COMMENTS.sub(lambda m: m[0] if m[0].startswith('"') else re.sub(r"[^\n]", " ", m[0]), source)


@lru_cache(maxsize=None)
def pory_source_lines(path):
    return mask_comments((ROOT / path).read_text()).splitlines()


def blocks(path, source):
    matches = list(LABEL.finditer(source))
    ends = [match.start() for match in matches[1:]] + [len(source)] if matches else []
    line = 1
    previous = 0
    for match, end in zip(matches, ends):
        line += source.count("\n", previous, match.start())
        previous = match.start()
        yield Block(path, match[1], line, source[match.end():end])


def assembly_text(block):
    matches = list(ASM_TEXT.finditer(block.body))
    start = 0
    for index, match in enumerate(matches):
        if index < len(matches) - 1:
            gap = block.body[match.end():matches[index + 1].start()]
            if not (match[1].endswith('$"') and re.search(r"^\s*\.(?:else|endif|elseif)\b", gap, re.M)):
                continue
        beginning = matches[start].start()
        # Poryscript emits the original location immediately above the .string.
        marker = SOURCE_MARKER.search(block.body[:beginning]) if start == 0 else None
        line = int(marker[1]) if marker else block.line + block.body.count("\n", 0, beginning)
        if marker and block.path.endswith(".pory"):
            rows = pory_source_lines(block.path)
            # For an explicit text declaration the compiler marks the header.
            if 0 < line <= len(rows) and re.match(r"\s*text\b", rows[line - 1]):
                for offset, row in enumerate(rows[line - 1:], line):
                    if re.search(LITERAL, row):
                        line = offset
                        break
                    if row.strip() == "}":
                        break
        end_line = line + block.body.count("\n", beginning, match.end()) if not marker else line
        yield Entry(block.path, line, block.label, unquote(" ".join(m[1] for m in matches[start:index + 1])),
                    end_line=end_line)
        start = index + 1


def c_strings(path, source):
    source = mask_comments(source)
    line = 1
    previous = 0
    for match in C_TEXT.finditer(source):
        line += source.count("\n", previous, match.start(1))
        previous = match.start(1)
        decl = C_DECL.search(source[max(0, match.start() - 180):match.start()])
        yield Entry(path, line, decl[1] if decl else "", unquote(match[1]),
                    end_line=line + match[1].count("\n"))


def engine_entries_path(path):
    return f"engine/{path}"


def patch_changes(engine):
    """Compare the applied tree with its pinned base, across repeated patch hunks."""
    patch = (ROOT / "patches/meridian.patch").read_text()
    paths = set(re.findall(r"^diff --git a/\S+ b/((?:data|src)/\S+)$", patch, re.M))
    paths = sorted(path for path in paths if Path(path).suffix in {".inc", ".s", ".c", ".h", ".party", ".json"})
    diff = subprocess.run(
        ["git", "-C", str(engine), "diff", "--no-ext-diff", "--no-color", "--no-renames",
         "--unified=0", "HEAD", "--", *paths],
        check=True, capture_output=True, text=True,
    ).stdout
    changed = defaultdict(set)
    path = ""
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            path = line.removeprefix("+++ b/")
        elif line.startswith("@@ ") and (hunk := re.search(r"\+(\d+)(?:,(\d+))? @@", line)):
            start = int(hunk[1])
            changed[path].update(range(start, start + int(hunk[2] or 1)))
    # git diff ignores files created by git apply without --index.
    for path in paths:
        if (engine / path).is_file() and re.search(
            rf"^diff --git a/{re.escape(path)} b/{re.escape(path)}\nnew file mode ", patch, re.M
        ):
            changed[path].update(range(1, len((engine / path).read_bytes().splitlines()) + 1))
    return changed


def map_inventory(engine):
    """Use the sweep's conservative warp/connection graph for inherited rooms."""
    folder = engine / "data/maps"
    groups = json.loads((folder / "map_groups.json").read_text())
    maps = {}
    for group in groups["group_order"]:
        for name in groups[group]:
            path = folder / name / "map.json"
            if path.is_file():
                info = json.loads(path.read_text())
                maps[info["id"]] = (path.parent, info)
    queue = deque(key for key, (path, _) in maps.items() if path.name.startswith("Meridian"))
    visited = set(queue)
    # The leftover sweep identified the reused indoor Gauntlet rooms. Stock
    # fallback exits/escape warps also name Hoenn, but cannot open its world.
    playable = visited | {
        key for key, (path, _) in maps.items()
        if path.name.startswith("BattleFrontier_")
        and path.name.split("_", 1)[1] not in {"OutsideEast", "OutsideWest", "ReceptionGate"}
    }
    while queue:
        path, info = maps[queue.popleft()]
        edges = {warp["dest_map"] for warp in info.get("warp_events", [])}
        edges.update(edge["map"] for edge in info.get("connections") or ())
        for file in path.glob("scripts.*"):
            if file.suffix in {".inc", ".pory"}:
                edges.update(MAP_TRAVEL.findall(file.read_text()))
        if path.name == "BattleFrontier_BattlePikeCorridor":
            edges.update(MAP_TRAVEL.findall((engine / "data/scripts/battle_pike.inc").read_text()))
        for target in sorted(edges & playable - visited):
            visited.add(target)
            queue.append(target)
    return [maps[key] for key in sorted(visited)]


def pory_blocks(poryscript):
    paths = sorted(ROOT.glob("game/data/maps/*/scripts.pory"))
    config = poryscript.parent
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        command = [str(poryscript), "-cc", str(config / "command_config.json"),
                   "-fc", str(config / "font_config.json"), "-i", relative]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        if result.returncode:
            raise ValueError(f"Poryscript failed for {relative}: {result.stderr.strip()}")
        yield from blocks(relative, result.stdout)


def references(source):
    """Resolve text at the script commands that use the field printer."""
    for command, args in FIELD_TEXT.findall(source):
        args = [arg.strip() for arg in args.split(",")]
        if command == "loadword":
            if args[0] == "0" and len(args) > 1:
                yield args[1], "field"
        elif command.startswith("trainerbattle"):
            # Trainer battle macros contain a mixture of labels, numbers and script targets.
            for arg in args:
                yield arg, "field"
        elif command == "dynmultichoice" and len(args) >= 7 and args[5] == "DYN_MULTICHOICE_CB_NONE":
            for arg in args[6:]:
                yield arg, "choice"
        elif command == "dynmultipush":
            yield args[0], ""
        elif command == "dynmultichoice":
            continue
        else:
            style = {"MSGBOX_SIGN": "sign", "MSGBOX_YESNO": "prompt",
                     "MSGBOX_POKENAV": ""}.get(args[-1], "field")
            yield args[0], style


def reachable_scripts(engine, maps, project, changed):
    """Resolve stock scripts and text conservatively from playable map entry points."""
    native = {}
    extras = {}
    roots = set()
    local = set()
    event_src = (engine / "data/event_scripts.s").read_text()
    standard = event_src.partition("gStdScripts::")[2].partition("gStdScripts_End::")[0]
    roots.update(re.findall(r"\.4byte\s+(Std_\w+)", standard))
    roots.difference_update({"Std_RegisteredInMatchCall", "Std_MsgboxPokenav", "Std_ObtainDecoration"})
    roots.update(ROOT_EVENTS)

    for path, info in maps:
        if path.name.startswith("Meridian"):
            continue
        relative = (path / "scripts.inc").relative_to(engine).as_posix()
        file = engine / relative
        if file.is_file():
            add = {block.label: block for block in blocks(engine_entries_path(relative), file.read_text())}
            native.update(add)
            roots.update(label for label in add if label.endswith("_MapScripts"))
            for group in ("object_events", "coord_events", "bg_events"):
                roots.update(event.get("script", "") for event in info.get(group, []))

    includes = {path for path in re.findall(r'^\s*\.include "([^"]+\.inc)"', event_src, re.M)
                if path.startswith(("data/scripts/", "data/text/", "data/meridian/"))}
    includes.update(path for path in changed if path.endswith((".inc", ".s")))
    for path in sorted(includes):
        file = engine / path
        if file.is_file():
            extras.update((block.label, block) for block in blocks(engine_entries_path(path), file.read_text()))
    for block in project:
        local.update(SYMBOL.findall(block.body))
    roots.update(local)
    # Intro and Save text are entered through C instead of map events.
    for name in ("src/main_menu.c", "src/start_menu.c", "src/field_specials.c"):
        source = mask_comments((engine / name).read_text())
        roots.update(label for label in SYMBOL.findall(source) if label in extras
                     and extras[label].path.startswith(("engine/data/text/", "engine/data/meridian/")))
    roots.update(label for label, block in extras.items() if block.path == "engine/data/meridian/intro.inc")

    all_blocks = extras | native
    seen = roots & all_blocks.keys()
    queue = deque(sorted(seen))
    while queue:
        block = all_blocks[queue.popleft()]
        code = ASM_TEXT.sub("", block.body)
        for label in SYMBOL.findall(code):
            if label in all_blocks and label not in seen:
                seen.add(label)
                queue.append(label)
    return [all_blocks[label] for label in sorted(seen)], extras


def with_context(entry, box, scope):
    return replace(entry, box=box, scope=scope)


def assembly_entries(project, native, extras, changed):
    kinds = defaultdict(set)
    scripts = project + native
    for block in scripts:
        if not ASM_TEXT.search(block.body):
            for label, kind in references(block.body):
                if kind:
                    kinds[label].add(kind)
    native_set = set(native)
    remaining = set(extras.values()) - native_set
    for block in scripts + sorted(remaining, key=lambda part: (part.path, part.line)):
        for entry in assembly_text(block):
            path = entry.path.removeprefix("engine/")
            scope = "Meridian script" if path == entry.path else "reachable native script"
            if block in remaining:
                if not patch_intersects(entry, changed.get(path, set())):
                    continue
                scope = "patched script"
            boxes = kinds[entry.label]
            if entry.path == "engine/data/meridian/intro.inc":
                entry = replace(entry, path="game/data/meridian/intro.inc")
                boxes = {"field"}
            for box in sorted(boxes or {""}):
                yield with_context(entry, box, scope)


def menu_entries(engine, menus):
    path = "src/data/script_menu.h"
    source = mask_comments((engine / path).read_text())
    table = dict(re.findall(r"\[(MULTI_\w+)\]\s*=\s*MULTICHOICE\s*\(\s*(\w+)", source))
    # A list can be shared by the single-column and grid printers. Grid column
    # width depends on the call site, and is outside this single-column model.
    lists = {table[name] for command, name in menus if command != "multichoicegrid" and name in table}
    labels = defaultdict(set)
    entries = []
    for match in re.finditer(r"\bstruct MenuAction\s+(\w+)\[\]\s*=\s*\{(.*?)\};", source, re.S):
        if match[1] not in lists:
            continue
        offset = source.count("\n", 0, match.start(2))
        for entry in c_strings(engine_entries_path(path), match[2]):
            entries.append(Entry(entry.path, entry.line + offset, match[1], entry.body,
                                 "choice", "reachable menu"))
        for label in re.findall(r"\{\s*(\w+)\s*[,}]", match[2]):
            labels[label].add("choice")
    labels["gText_YesNo"].add("yes/no")
    return entries, labels


def patch_intersects(entry, lines):
    # Adjacent literals share one C declaration. Assembly supplies an explicit
    # block range in assembly_entries.
    return any(line in lines for line in range(entry.line, (entry.end_line or entry.line) + 1))


def table_entries(engine, changed, native, project):
    scripts = [block.body for block in native + project if not ASM_TEXT.search(block.body)]
    menus = {use for script in scripts for use in MULTICHOICE.findall(script)}
    menu, labels = menu_entries(engine, menus)
    yield from menu
    for file in SCREEN_SOURCES:
        path = engine / file
        if path.is_file():
            for name in SYMBOL.findall(mask_comments(path.read_text())):
                if name.startswith("gText_") and name not in labels:
                    labels[name].add("")
    tables = set(changed) | set(SCREEN_SOURCES) | set(SWEEP_TABLES) | {"src/strings.c"} | {
        path.relative_to(engine).as_posix() for path in (engine / "src/data/text").glob("*.h")
        if "ribbon" in path.name
    }
    mirror = {path.relative_to(ROOT / "game").as_posix() for path in (ROOT / "game/src").rglob("*")
              if path.is_file() and path.suffix in {".c", ".h"}}
    for file in sorted(tables | mirror):
        path = engine / file
        if not path.is_file():
            continue
        source = path.read_text(errors="replace")
        if file.endswith((".h", ".c")):
            for entry in c_strings(engine_entries_path(file), source):
                selected = file in mirror or file in SWEEP_TABLES or file in SCREEN_SOURCES
                selected |= patch_intersects(entry, changed.get(file, set()))
                boxes = labels.get(entry.label, set())
                if selected or boxes:
                    for box in sorted(boxes or {""}):
                        yield with_context(entry, box, "engine text")
        elif file.endswith(".party"):
            for line, row in enumerate(mask_comments(source).splitlines(), 1):
                if line in changed[file] and (match := re.match(r"^Name:\s*(.+\S|\S)\s*$", row)):
                    yield Entry(engine_entries_path(file), line, "Trainer name", match[1], scope="patched text")
        elif file == "data/region_map/region_map_sections.json":
            for line, row in enumerate(source.splitlines(), 1):
                if line in changed[file] and (match := re.search(rf'"name":\s*({LITERAL})', row)):
                    yield Entry(engine_entries_path(file), line, "Region map name", unquote(match[1]),
                                scope="patched text")


class FontModel:
    def __init__(self, engine, str_var_chars):
        self.str_var_chars = str_var_chars
        self.glyphs = {}
        self.codes = {}
        for row in (engine / "charmap.txt").read_text().splitlines():
            if match := CHARMAP.match(row):
                target = self.glyphs if match[1].startswith("'") else self.codes
                key = match[1][1:-1] if target is self.glyphs else match[1]
                target.setdefault(key, tuple(int(byte, 16) for byte in match[2].split()))
        self.glyphs[r"\'"] = self.glyphs["'"] = self.glyphs["’"]
        if '"' in self.glyphs:
            self.glyphs[r'\"'] = self.glyphs['"']
        widths = (engine / "src/fonts.c").read_text()
        self.widths = {}
        for font, name in FONT_TABLES.items():
            table = re.search(rf"gFont{name}LatinGlyphWidths\[\]\s*=\s*\{{([^}}]+)", widths)
            self.widths[font] = tuple(map(int, re.findall(r"\b\d+\b", re.sub(r"//[^\n]*", "", table[1]))))
        self.widest_letter = {font: self.glyph_bound(font) for font in self.widths}
        text = (engine / "src/text.c").read_text()
        icons = text.split("sKeypadIcons[] =", 1)[1].split("};", 1)[0]
        self.icons = [int(width) for width in re.findall(r"\{\s*(\d+)\s*,", icons)]
        menu = (engine / "src/menu.c").read_text()
        self.window = {}
        for box, template, inset, rows in (
            ("field", "sStandardTextBox_WindowTemplates", 0, 2),
            ("sign", "sStandardTextBox_WindowTemplates", 0, 2),
            ("prompt", "sStandardTextBox_WindowTemplates", 0, 2),
            ("yes/no", "sYesNo_WindowTemplates", 8, 2),
        ):
            tiles = re.search(r"\.width\s*=\s*(\d+)", menu.split(template, 1)[1])
            self.window[box] = (8 * int(tiles[1]) - inset, rows)
        constants = (engine / "include/constants/script_menu.h").read_text()
        tiles = int(re.search(r"#define MAX_MULTICHOICE_WIDTH\s+(\d+)", constants)[1])
        self.window["choice"] = (8 * tiles - 8, 1)

    def encode(self, token):
        if token in self.glyphs:
            return self.glyphs[token]
        if token.startswith("{") and token.endswith("}"):
            encoded = []
            for unit in token[1:-1].split():
                if unit in self.codes:
                    encoded.extend(self.codes[unit])
                else:
                    try:
                        byte = int(unit, 16 if unit.startswith(("0x", "0X")) else 10)
                    except ValueError:
                        return None
                    if not 0 <= byte <= 255:
                        return None
                    encoded.append(byte)
            if encoded:
                return tuple(encoded)
        return None

    def tokens(self, body):
        # Stock C tables sometimes spell an opcode and its parameters as
        # adjacent constants (e.g. {COLOR}{08}). The engine reads both bytes.
        pattern = r"\{([A-Z_]+)\}((?:\{(?:0x[0-9A-Fa-f]+|[0-9]+)\})+)"
        body = re.sub(pattern, lambda m: "{" + m[1] + " " + m[2][1:-1].replace("}{", " ") + "}", body)
        return TOKEN.findall(body.removesuffix("$"))

    def glyph_width(self, font, byte):
        if byte == self.codes["ZWS"][0]:
            return 0
        return self.widths[font][byte]

    def glyph_bound(self, font):
        # Use the widest ordinary Latin letter, not a multi-character glyph.
        return max(self.glyph_width(font, self.glyphs[letter][0])
                   for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")

    def inspect(self, entry):
        """Track pixel advance and printer row as the engine consumes the string."""
        for match in MISSING_ESCAPE.finditer(entry.body):
            yield "Broken controls", f"missing backslash before {match[1]!r} in {entry.body[match.start()-1:match.end()+7]!r}"
        capacity, rows = self.window.get(entry.box, (0, 0))
        field = entry.box in {"field", "sign", "prompt"}
        font = 1
        minimum = x = peak = row = 0
        line_number = 1
        line_text = []
        unknown_width = False
        x_static = peak_static = 0
        tokens = self.tokens(entry.body)
        for index, token in enumerate([*tokens, "$"]):
            if token == "\n":
                # A physical newline inside a C/Pory quoted literal is source
                # formatting. Poryscript's output carries the actual controls.
                continue
            if token in {r"\n", r"\l", r"\p", "$"}:
                if token == "$" and index < len(tokens):
                    yield "Broken controls", "Text follows an embedded terminator"
                    break
                shown = "".join(line_text)
                limit = capacity - (8 if field and token in {r"\l", r"\p"} else 0)
                if capacity and peak > limit:
                    detail = f"line {line_number}: {peak}/{limit} px"
                    if limit != capacity:
                        detail += " including prompt-arrow space"
                    detail += f" · {shown}"
                    # The fallback sample is intentionally pessimistic. Report
                    # it separately from a measured clipping/arrow failure.
                    group = "Variable width" if peak_static <= limit and unknown_width else "Overflow"
                    yield group, detail
                if field:
                    if token == r"\n" and row >= rows - 1:
                        yield "Broken controls", f"line {line_number}: \\n opens visible row {row + 2} (maximum {rows})"
                    elif token == r"\l" and row != rows - 1:
                        yield "Broken controls", f"line {line_number}: \\l scrolls before both rows are filled"
                if rows and not field and (token in {r"\p", r"\l"} or token == r"\n" and row >= rows - 1):
                    yield "Broken controls", f"line {line_number}: {token} exceeds {entry.box} label height"
                if field and token != "$" and not shown.strip():
                    yield "Broken controls", f"line {line_number}: empty row before {token}"
                if token == r"\n":
                    row += 1
                elif token == r"\p":
                    row = 0
                x = peak = x_static = peak_static = 0
                line_text = []
                unknown_width = False
                line_number += 1
                continue
            line_text.append(token)
            if token in {"{PLAYER}", "{RIVAL}"}:
                advance = 7 * max(self.widest_letter[font], minimum)
                x += advance
                x_static += advance
            elif re.fullmatch(r"\{STR_VAR_\d+\}", token) and token[1:-1] in self.codes:
                x += self.str_var_chars * max(self.widest_letter[font], minimum)
                unknown_width = True
            elif (encoded := self.encode(token)) is None:
                yield "Broken controls", f"unrecognized text code or glyph {token!r}"
                unknown_width = True
            elif encoded[0] == 0xFC:
                if len(encoded) < 2 or len(encoded) != 2 + CONTROL_ARGS.get(encoded[1], 0):
                    yield "Broken controls", f"wrong argument count for {token}"
                    continue
                control = encoded[1]
                if control == 0x06 and encoded[2] in self.widths:
                    font = encoded[2]
                elif control in {0x0D, 0x12}:
                    x = x_static = encoded[2]
                elif control == 0x11:
                    x += encoded[2]
                    x_static += encoded[2]
                elif control == 0x13:
                    x, x_static = max(x, encoded[2]), max(x_static, encoded[2])
                elif control == 0x14:
                    minimum = encoded[2]
                elif control == 0x0F:
                    x = x_static = row = 0
                elif control in {0x0C, 0x15} or control == 0x06:
                    unknown_width = True
            elif encoded[0] in {0xF7, 0xFD}:
                unknown_width = True
            else:
                if encoded[0] == 0xF8 and len(encoded) == 2 and encoded[1] < len(self.icons):
                    advance = self.icons[encoded[1]]
                elif encoded[0] == 0xF9 and len(encoded) == 2:
                    advance = self.glyph_width(font, 0x100 + encoded[1])
                else:
                    advance = sum(max(self.glyph_width(font, byte), minimum) for byte in encoded)
                x += advance
                x_static += advance
            peak = max(peak, x)
            peak_static = max(peak_static, x_static)
        if tokens and tokens[-1] in {r"\n", r"\l"} and entry.label not in INTENTIONAL_FRAGMENTS:
            yield "Broken controls", f"trailing {tokens[-1]} without text"


# Extra byte counts from the pinned engine's RenderText switch.
CONTROL_ARGS = dict.fromkeys((1, 2, 3, 5, 6, 8, 12, 13, 14, 17, 18, 19, 20, 25, 26, 27), 1)
CONTROL_ARGS.update({4: 3, 11: 2, 16: 2, 28: 3})
HARD = ("Overflow", "Broken controls", "Placeholders", "Dashes")
ADVISORIES = ("Unknown words", "Capitalization", "Spacing", "Doubled words",
              "Quotes", "Page punctuation", "Variable width")


def folded(text):
    return unicodedata.normalize("NFC", text.replace("’", "'").casefold())


def name_key(text):
    return "".join(c for c in unicodedata.normalize("NFD", folded(text)) if not unicodedata.combining(c))


def clean_text(body):
    text = re.sub(r"\{([^{}]+)\}", lambda m: VARIABLE if m[1] in {"PLAYER", "RIVAL"}
                  or m[1].startswith(("STR_VAR_", "DYNAMIC")) else "", body)
    return re.sub(r"\\[nlp]|\$", " ", text)


def allowed_words(engine, changed):
    english = Path("/usr/share/dict/words")
    dictionary = {folded(word) for word in english.read_text(errors="replace").splitlines()} if english.exists() else set()
    words = set()
    names = list(KEY_TERMS)
    for row in WORD_SEED.read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        kind, sep, value = row.partition(": ")
        if sep:
            names.append(value)
        words.update(folded(word) for word in WORD.findall(value if sep else kind))

    tables = [engine / name for name in ("src/data/items.h", "src/data/moves_info.h", "src/data/abilities.h")]
    tables.extend((engine / "src/data/pokemon/species_info").glob("gen_*_families.h"))
    for path in tables:
        if path.is_file():
            for display in re.findall(rf"\.(?:name|speciesName)\s*=\s*\w+\(\s*({LITERAL})", path.read_text()):
                words.update(folded(word) for word in WORD.findall(display))
    trainer_file = "src/data/trainers.party"
    for line, row in enumerate((engine / trainer_file).read_text().splitlines(), 1):
        if match := re.fullmatch(r"Name:[ \t]*(\S.*)", row):
            words.update(folded(word) for word in WORD.findall(match[1]))
            if line in changed.get(trainer_file, set()):
                names.append(match[1].strip())
    for path in (ROOT / "game/data/maps").glob("*/map.json"):
        stem = path.parent.name.removeprefix("Meridian")
        words.update(folded(word) for word in re.findall(r"[A-Z][a-z]+", stem))
    # Separate display vocabulary from the list of names that should be all caps.
    terms = {name_key(name): name.upper().replace("É", "é") for name in names}
    name_pattern = re.compile(r"(?<!\w)(?:" + "|".join(
        re.escape(name).replace("'", "['’]").replace("e", "[eé]").replace(r"\ ", r"\s+")
        for name in sorted(terms, key=lambda key: (-len(key), key))
    ) + r")(?![^\W\d_])", re.I)
    return words | dictionary, dictionary, terms, name_pattern, english.exists()


def known(word, vocabulary):
    if word in vocabulary:
        return True
    if "'" in word:
        base, suffix = word.rsplit("'", 1)
        if suffix in {"s", "d", "ll", "m", "re", "ve"} and base in vocabulary:
            return True
        if suffix == "t" and base.endswith("n") and base[:-1] in vocabulary:
            return True
    for suffix in ("s", "es", "ed", "ing", "er", "est", "ly"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            stem = word[:-len(suffix)]
            if stem in vocabulary or stem + "e" in vocabulary or (
                len(stem) > 2 and stem[-1] == stem[-2] and stem[:-1] in vocabulary
            ) or (stem.endswith("i") and stem[:-1] + "y" in vocabulary):
                return True
    return False


def editorial_checks(text, entry, seen):
    for word in re.findall(r"\b([^\W\d_]+)\s+\1\b", text, re.I):
        yield "Doubled words", f"“{word} {word}”"
    double_spaces = re.search(r"(?<=\S) {2,}(?=\S)", text)
    punctuation_space = re.search(r"(?<=\S) +[,.!?;:]", text)
    if double_spaces or punctuation_space:
        yield "Spacing", "double space" if double_spaces else "space before punctuation"
    body = entry.body.replace(r'\"', '"')
    double_quotes = re.sub(r"(?<=[0-9?])”", "", body)  # Inches in the Pokédex height field.
    if (body.count('"') % 2 or double_quotes.count("“") != double_quotes.count("”") or
            body.count("‘") > len(re.findall(r"’(?!\w)", body))):
        yield "Quotes", "unbalanced quotation marks"
    if seen and entry.box in {"field", "sign", "prompt"}:
        for number, page in enumerate(entry.body.split(r"\p"), 1):
            ended = clean_text(page).strip().rstrip("\"”’')]}").rstrip()
            if ended and ended[-1] not in ".!?…" and not (
                entry.box == "sign" and (number == 1 and re.search("[A-Z]", ended) and ended == ended.upper())
            ):
                yield "Page punctuation", f"page {number} · {ended[-72:].replace(VARIABLE, '[variable]')}"


def placeholders(entry, text):
    if not text.strip() and not re.search(r"\{[^{}]+\}", entry.body) and entry.label not in INTENTIONAL_FRAGMENTS:
        yield "empty string"
    for pattern in (UNKNOWN, DRAFT, DEBUG):
        for match in pattern.finditer(text):
            yield match[0]
    if re.search(r"\?{3,}", text) and not (
        re.search(r"(?:^|_)(?:QuestionMarks|Unseen|Unknown|Unk(?:Height|Weight)|FiveMarks|"
                  r"ThreeQuestionMarks|5MarksPokemon)", entry.label, re.I)
        or re.search(r"\b(?:EGG|UNKNOWN|UNSEEN)\b", text, re.I)
        or text.strip().startswith("???:")
    ):
        yield "??? outside an Egg/unknown label"


@dataclass(frozen=True)
class Finding:
    location: str
    label: str
    detail: str

    def __str__(self):
        return f"{self.location} · {self.detail}"


def collect_findings(entries, model, vocabulary, dictionary, terms, name_pattern):
    grouped = {category: defaultdict(list) for category in HARD + ADVISORIES}
    variants = defaultdict(Counter)
    for entry in entries:
        def add(category, key, detail="", *, occurrence=False):
            finding = Finding(entry.location, entry.label, detail)
            bucket = grouped[category][key]
            if occurrence or finding not in bucket:
                bucket.append(finding)

        body = entry.body
        text = clean_text(body)
        for category, detail in model.inspect(entry):
            add(category, detail.split(" · ", 1)[0], detail)
        for detail in placeholders(entry, text):
            add("Placeholders", detail, detail)
        # Vic's rule (2026-12-05): no em or en dashes in game text. The GBA font
        # has no glyph for them, so they print as garbage.
        for match in re.finditer("[\u2013\u2014]", entry.body):
            around = entry.body[max(0, match.start() - 20):match.end() + 20]
            add("Dashes", "em or en dash", f"{'em' if match[0] == chr(0x2014) else 'en'} dash · {around}")

        # format() may discard spaces from the input. Check original script
        # spelling/spacing where line markers identify a single source literal.
        if entry.path.endswith(".pory"):
            rows = pory_source_lines(entry.path)
            if 0 < entry.line <= len(rows):
                literals = re.findall(LITERAL, rows[entry.line - 1])
                if len(literals) == 1:
                    body = unquote(literals[0])
        prose = clean_text(body)
        for category, detail in editorial_checks(prose, entry, bool(text.strip())):
            add(category, detail if category != "Page punctuation" else "missing end punctuation", detail)

        for match in WORD.finditer(text):
            word = folded(match[0])
            if word in {"st", "nd", "rd", "th"} and match.start() and text[match.start() - 1].isdigit():
                continue
            if not known(word, vocabulary):
                add("Unknown words", word, match[0], occurrence=True)

        for match in name_pattern.finditer(text):
            spelling = " ".join(match[0].replace("’", "'").split())
            key = name_key(spelling)
            if key not in terms:
                continue
            expected = terms[key]
            if " " not in key and key in dictionary and expected not in KEY_TERMS:
                # A common English word also used as a person's name, such as
                # May or Kit, needs a speaker label or title to disambiguate it.
                left = text[:match.start()]
                right = text[match.end():]
                if spelling != expected and not (right.startswith(":") or re.search(
                    r"(?:\b(?:AUNT|PROF\.|CAPTAIN|CHAMPION|LEADER|RANGER|KEEPER)\s+)$", left, re.I
                )):
                    continue
            variants[expected][spelling] += 1
            if spelling != expected:
                add("Capitalization", expected, spelling, occurrence=True)
    return grouped, variants


def count(findings):
    return sum(map(len, findings.values()))


def render_report(path, entries, grouped, variants, native_maps, has_dictionary, args):
    def cell(value):
        return str(value).replace("|", "&#124;").replace("\n", " ")
    lines = ["# Meridian text audit", "",
             f"{len(entries):,} text records. {native_maps} inherited map folders in the static reachability inventory.",
             f"Generic string-variable sample: {args.str_var_chars} widest Latin letters per variable.",
             f"System English dictionary: {'available' if has_dictionary else 'missing, project glossary only'}.",
             "Paths starting with `engine/` are relative to `--engine`. Other paths are relative to the project.",
             "", "| Category | Findings | Groups |", "| --- | ---: | ---: |"]
    if args.stale_patch:
        lines[2:2] = ["> The engine integration snapshot differs from the project patch. Patched-text rows reflect the supplied engine.", ""]
    lines.extend(f"| {category} | {count(grouped[category]):,} | {len(grouped[category]):,} |"
                 for category in HARD + ADVISORIES)
    for category, issues in grouped.items():
        if not issues:
            continue
        lines.extend(("", f"## {category}", ""))
        if category in HARD:
            for key, findings in issues.items():
                lines.extend(f"- `{finding.location}` · {cell(finding.detail)}"
                             + (f" (`{finding.label}`)" if finding.label else "") for finding in findings)
            continue
        ordered = sorted(issues.items(), key=lambda pair: (-len(pair[1]), pair[0]))
        shown = ordered if args.all else ordered[:args.top]
        for key, findings in shown:
            suffix = ""
            if category == "Capitalization":
                suffix = " · " + ", ".join(f"“{word}” × {n}" for word, n in variants[key].most_common())
            lines.append(f"- **{cell(key)}** × {len(findings)}{suffix}")
            places = Counter(str(finding) for finding in findings)
            locations = places if args.all else list(places)[:args.top]
            for location in locations:
                lines.append(f"  - {cell(location)}" + (f" × {places[location]}" if places[location] > 1 else ""))
            if len(locations) < len(places):
                lines.append(f"  - {len(places) - len(locations)} more locations")
        if len(shown) < len(ordered):
            lines.append(f"- {len(ordered) - len(shown)} more groups. Use `--all` for the full list.")

    lines.extend(("", "## Text inventory", "", "| Source | Scope | Text consumer | Label | Opening text |",
                  "| --- | --- | --- | --- | --- |"))
    for entry in entries:
        opening = entry.body[:100] + ("…" if len(entry.body) > 100 else "")
        lines.append(f"| {cell(entry.location)} | {entry.scope} | {entry.box or 'unmeasured'} | {cell(entry.label)}"
                     f" | {cell(opening)} |")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def positive_int(value):
    result = int(value)
    if result < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, default=DEFAULT_ENGINE, help="prepared engine checkout")
    parser.add_argument("--poryscript", type=Path, default=DEFAULT_PORYSCRIPT,
                        help="Poryscript binary with its font and command configs beside it")
    parser.add_argument("--report", type=Path, required=True, help="Markdown output path")
    parser.add_argument("--all", action="store_true", help="show all advisory groups and locations")
    parser.add_argument("--top", type=positive_int, default=12, help="advisory groups/locations per section")
    parser.add_argument("--str-var-chars", type=positive_int, default=20,
                        help="generic STR_VAR_1 through STR_VAR_3 sample size (default: 20)")
    args = parser.parse_args(argv)

    engine = args.engine.resolve()
    try:
        if not (engine / ".git").exists():
            raise ValueError(f"--engine must be a prepared Git checkout: {engine}")
        integration = engine.parent / "applied-integration.patch"
        args.stale_patch = integration.is_file() and integration.read_bytes() != (ROOT / "patches/meridian.patch").read_bytes()
        model = FontModel(engine, args.str_var_chars)
        changed = patch_changes(engine)
        maps = map_inventory(engine)
        project = list(pory_blocks(args.poryscript.resolve()))
        native, extras = reachable_scripts(engine, maps, project, changed)
        entries = set(assembly_entries(project, native, extras, changed))
        entries.update(table_entries(engine, changed, native, project))
        entries = sorted(entries, key=lambda entry: (entry.path, entry.line, entry.label, entry.box, entry.body))
        vocabulary, dictionary, terms, name_pattern, has_dictionary = allowed_words(engine, changed)
        grouped, variants = collect_findings(entries, model, vocabulary, dictionary, terms, name_pattern)
        render_report(args.report, entries, grouped, variants,
                      sum(not path.name.startswith("Meridian") for path, _ in maps), has_dictionary, args)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(2, f"Text checker could not complete: {error}\n")

    hard = sum(count(grouped[category]) for category in HARD)
    advisories = sum(count(grouped[category]) for category in ADVISORIES)
    if args.stale_patch:
        print("Engine integration snapshot differs from the project patch. Patched-text rows reflect the supplied engine.")
    print(f"{len(entries):,} text records | {hard:,} hard errors | {advisories:,} advisories")
    print("Hard errors: " + ", ".join(f"{count(grouped[category]):,} {category.lower()}" for category in HARD))
    print("Advisories: " + ", ".join(f"{count(grouped[category]):,} {category.lower()}" for category in ADVISORIES))
    print(f"Report: {args.report}")
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())

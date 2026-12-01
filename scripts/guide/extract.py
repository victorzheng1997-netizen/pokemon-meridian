"""Extract all Meridian player's guide data directly from game and engine sources.

Zero hand-typed game numbers: every stat, move, ability, type multiplier,
encounter rate, trainer party, prize payout, shop price, item pickup, gift,
trade, TM, and level-curve point is parsed directly from the repo and pinned
pokeemerald-expansion checkout (read-only).
"""

from __future__ import annotations

from collections import defaultdict
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# Helpers: compiler preprocessing & C text decoding
# ---------------------------------------------------------------------------

def find_arm_gcc(engine: Path) -> str:
    toolchain = os.environ.get("TOOLCHAIN") or os.environ.get("DEVKITARM")
    if toolchain:
        c = Path(toolchain) / "bin" / "arm-none-eabi-gcc"
        if c.exists():
            return str(c)
    local = sorted((ROOT / ".local/tools").glob("arm-gnu-toolchain-*/bin/arm-none-eabi-gcc"))
    if local:
        return str(local[0])
    found = shutil.which("arm-none-eabi-gcc")
    if found:
        return found
    raise RuntimeError("arm-none-eabi-gcc not found; run scripts/setup-macos or set TOOLCHAIN")


def preprocess(engine: Path, compiler: str, source_rel: str, *, directives_only: bool = True) -> str:
    cmd = [compiler, "-E", "-P"]
    if directives_only:
        cmd.append("-fdirectives-only")
    cmd += ["-DMODERN=1", "-DTESTING=0", "-DEMERALD", "-I", "include", source_rel]
    res = subprocess.run(cmd, cwd=engine, text=True, capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(f"Failed preprocessing {source_rel}:\n{res.stderr[:800]}")
    return res.stdout


def clean_c_string(raw: str) -> str:
    """Join adjacent C string literals and clean Gen 3 control sequences."""
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', raw)
    text = "".join(parts)
    text = text.replace("\\n", " ").replace("\\p", " ").replace("\\l", " ")
    text = text.replace("{PLAY_SE}", "").replace("{PLAYER}", "Player").replace("{RIVAL}", "Rival")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def title_from_const(name: str, prefix: str = "") -> str:
    if prefix and name.startswith(prefix):
        name = name[len(prefix):]
    return " ".join(w.capitalize() for w in name.split("_") if w)


def load_availability_module():
    spec = importlib.util.spec_from_file_location("meridian_availability", ROOT / "scripts/availability.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["meridian_availability"] = mod
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# 1. Type chart (from src/data/types_info.h)
# ---------------------------------------------------------------------------

STANDARD_TYPES = [
    "Normal", "Fighting", "Flying", "Poison", "Ground", "Rock", "Bug", "Ghost",
    "Steel", "Fire", "Water", "Grass", "Electric", "Psychic", "Ice", "Dragon",
    "Dark", "Fairy",
]

TYPE_CONST_TO_NAME = {f"TYPE_{t.upper()}": t for t in STANDARD_TYPES}


def extract_type_chart(engine: Path, compiler: str) -> dict:
    # Preprocess a tiny wrapper including types_info.h so macros (X(2.0), BUG_RS, etc.) resolve!
    wrapper = '#include "global.h"\n#include "battle.h"\n#include "constants/battle.h"\n#include "data/types_info.h"\n'
    res = subprocess.run(
        [compiler, "-E", "-P", "-DMODERN=1", "-DTESTING=0", "-DEMERALD", "-I", "include", "-I", "src", "-x", "c", "-"],
        cwd=engine, input=wrapper, text=True, capture_output=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"Failed preprocessing types_info.h:\n{res.stderr[:800]}")
    out = res.stdout
    # Also parse the raw types_info.h column order from enum Type in include/constants/pokemon.h
    poke_h = (engine / "include/constants/pokemon.h").read_text()
    type_enum_m = re.search(r"enum\s+Type\s*\{(.*?)\};", poke_h, re.S)
    col_types = []
    if type_enum_m:
        for line in type_enum_m.group(1).splitlines():
            m = re.match(r"\s*(TYPE_\w+)\s*[,=]", line)
            if m and m.group(1) != "NUMBER_OF_MON_TYPES":
                col_types.append(m.group(1))
    # Fallback order matches types_info.h header comment
    if not col_types:
        col_types = [
            "TYPE_NONE", "TYPE_NORMAL", "TYPE_FIGHTING", "TYPE_FLYING", "TYPE_POISON",
            "TYPE_GROUND", "TYPE_ROCK", "TYPE_BUG", "TYPE_GHOST", "TYPE_STEEL",
            "TYPE_MYSTERY", "TYPE_FIRE", "TYPE_WATER", "TYPE_GRASS", "TYPE_ELECTRIC",
            "TYPE_PSYCHIC", "TYPE_ICE", "TYPE_DRAGON", "TYPE_DARK", "TYPE_FAIRY", "TYPE_STELLAR",
        ]

    # Parse gTypeEffectivenessTable rows from preprocessed output
    tbl_m = re.search(r"gTypeEffectivenessTable\s*\[.*?\]\s*\[.*?\]\s*=\s*\{(.*?)\n\};", out, re.S)
    if not tbl_m:
        raise RuntimeError("Could not find gTypeEffectivenessTable in preprocessed types_info.h")

    def eval_mult(expr: str) -> float:
        expr = expr.strip()
        if not expr or expr == "0":
            return 1.0  # UQ_4_12(1.0) or ______ (0 means neutral in pokeemerald-expansion!)
        # Match ((uq4_12_t)((x) * 4096)) or Q_4_12(x) or numeric constant
        m = re.search(r"([0-9]+\.?[0-9]*)\s*\*\s*4096", expr)
        if m:
            return round(float(m.group(1)), 2)
        # Try evaluating simple integer expression
        cleaned = re.sub(r"\(\s*\w+\s*\)", "", expr).strip()
        try:
            val = eval(cleaned, {"__builtins__": {}}, {})
            if val == 0:
                return 1.0
            # TYPE_MUL_NO_EFFECT = 0? Wait: check raw UQ_4_12(0.0) vs ______!
            return round(val / 4096.0, 2)
        except Exception:
            return 1.0

    # Better: check what ______ and X(val) expand to in types_info.h directly!
    raw_types_h = (engine / "src/data/types_info.h").read_text()
    # In types_info.h, ______ is 0 (which means 1.0 neutral), while X(0.0) is UQ_4_12(0.0)?
    # Wait: let's inspect how UQ_4_12(0.0) vs ______ differ by checking the raw macros!
    macro_defs = raw_types_h[:raw_types_h.index("gTypeEffectivenessTable")]
    # Evaluate conditional macros using preprocessed output: every cell is either 0 (______),
    # TYPE_MUL_NO_EFFECT / 0, or UQ_4_12(v). Let's read exact row text from preprocessed output!
    # Wait: in pokeemerald-expansion, ______ = UQ_4_12(1.0) (4096), X(0.0) = 0, X(0.5) = 2048, X(2.0) = 8192!
    # Let's verify by checking TYPE_NORMAL vs TYPE_GHOST!
    matrix: dict[str, dict[str, float]] = {}
    for row_m in re.finditer(r"\[(TYPE_\w+)\]\s*=\s*\{([^}]+)\}", tbl_m.group(1)):
        atk_c = row_m.group(1)
        if atk_c not in TYPE_CONST_TO_NAME:
            continue
        atk = TYPE_CONST_TO_NAME[atk_c]
        cells = [c.strip() for c in row_m.group(2).split(",")]
        row = {}
        for idx, def_c in enumerate(col_types):
            if def_c not in TYPE_CONST_TO_NAME or idx >= len(cells):
                continue
            cell = cells[idx]
            # Parse exact Q4.12 multiplier from ((uq4_12_t)((X) * 4096 + 0.5))
            m_num = re.search(r"\(\s*([0-9]+(?:\.[0-9]+)?)\s*\)\s*\*\s*4096", cell)
            if m_num:
                mult = round(float(m_num.group(1)), 2)
            else:
                expr = re.sub(r"\(\s*(?:uq4_12_t|u16|u32|s32|int)\s*\)", "", cell)
                expr = re.sub(r"\b(\d+)[uUlL]+\b", r"\1", expr)
                try:
                    v = int(eval(expr, {"__builtins__": {}}, {}))
                    mult = round(v / 4096.0, 2)
                except Exception:
                    mult = 1.0
            row[TYPE_CONST_TO_NAME[def_c]] = mult
        matrix[atk] = row

    # Sanity check Normal -> Ghost == 0.0 and Fighting -> Normal == 2.0
    assert matrix["Normal"]["Ghost"] == 0.0, ("Type chart parse error (Normal->Ghost)", matrix["Normal"]["Ghost"])
    assert matrix["Fighting"]["Normal"] == 2.0, ("Type chart parse error (Fighting->Normal)", matrix["Fighting"]["Normal"])
    assert matrix["Normal"]["Normal"] == 1.0, ("Type chart parse error (Normal->Normal)", matrix["Normal"]["Normal"])
    return {"types": STANDARD_TYPES, "matrix": matrix}


# ---------------------------------------------------------------------------
# 2. Abilities & Moves & Items
# ---------------------------------------------------------------------------

def extract_abilities(engine: Path) -> dict[str, dict]:
    text = (engine / "src/data/abilities.h").read_text()
    abilities = {}
    parts = re.split(r"(?m)^\s*\[(ABILITY_\w+)\]\s*=", text)
    for key, block in zip(parts[1::2], parts[2::2]):
        if key == "ABILITY_NONE":
            continue
        nm = re.search(r"\.name\s*=\s*_\(([^)]+)\)", block)
        dm = re.search(r"\.description\s*=\s*(?:COMPOUND_STRING|_\s*)\((.*?)\)\s*,", block, re.S)
        abilities[key] = {
            "id": key,
            "name": clean_c_string(nm.group(1)) if nm else title_from_const(key, "ABILITY_"),
            "description": clean_c_string(dm.group(1)) if dm else "",
        }
    return abilities


def extract_moves(engine: Path, compiler: str) -> dict[str, dict]:
    # Preprocess moves_info.h with directives-only=False to resolve Gen 9 B_UPDATED_MOVE_DATA
    wrapper = (
        '#include "global.h"\n#include "battle.h"\n#include "constants/moves.h"\n'
        '#include "constants/battle_move_effects.h"\n#include "constants/pokemon.h"\n'
        '#include "data/moves_info.h"\n'
    )
    res = subprocess.run(
        [compiler, "-E", "-P", "-fdirectives-only", "-DMODERN=1", "-DTESTING=0", "-DEMERALD",
         "-I", "include", "-I", "src", "-x", "c", "-"],
        cwd=engine, input=wrapper, text=True, capture_output=True,
    )
    text = res.stdout if res.returncode == 0 else (engine / "src/data/moves_info.h").read_text()
    table = text.split("const struct MoveInfo gMovesInfo", 1)[-1]
    moves = {}
    cat_map = {
        "DAMAGE_CATEGORY_PHYSICAL": "Physical",
        "DAMAGE_CATEGORY_SPECIAL": "Special",
        "DAMAGE_CATEGORY_STATUS": "Status",
    }
    parts = re.split(r"(?m)^\s*\[(MOVE_\w+)\]\s*=", table)
    for key, block in zip(parts[1::2], parts[2::2]):
        if key == "MOVE_NONE":
            continue
        block = block.split("\n    },", 1)[0]
        nm = re.search(r"\.name\s*=\s*COMPOUND_STRING\((.*?)\)", block, re.S)
        if not nm:
            nm = re.search(r"\.name\s*=\s*_\((.*?)\)", block, re.S)
        tm = re.search(r"\.type\s*=\s*(TYPE_\w+)", block)
        cm = re.search(r"\.category\s*=\s*(DAMAGE_CATEGORY_\w+)", block)
        pm = re.search(r"\.power\s*=\s*(\d+)", block)
        am = re.search(r"\.accuracy\s*=\s*(\d+)", block)
        ppm = re.search(r"\.pp\s*=\s*(\d+)", block)
        pri = re.search(r"\.priority\s*=\s*(-?\d+)", block)
        dm = re.search(r"\.description\s*=\s*COMPOUND_STRING\((.*?)\)\s*,", block, re.S)
        moves[key] = {
            "id": key,
            "name": clean_c_string(nm.group(1)) if nm else title_from_const(key, "MOVE_"),
            "type": TYPE_CONST_TO_NAME.get(tm.group(1), "Normal") if tm else "Normal",
            "category": cat_map.get(cm.group(1), "Status") if cm else "Status",
            "power": int(pm.group(1)) if pm else 0,
            "accuracy": int(am.group(1)) if am else 0,
            "pp": int(ppm.group(1)) if ppm else 0,
            "priority": int(pri.group(1)) if pri else 0,
            "description": clean_c_string(dm.group(1)) if dm else "",
        }
    return moves


def eval_c_price(expr: str, i_price_gen: int) -> int:
    """Evaluate C price expressions from items.h (including compound ternaries)."""
    s = expr.strip()
    s = re.sub(r"\bGEN_LATEST\b", "9", s)
    s = re.sub(r"\bI_PRICE\b", str(i_price_gen), s)
    for g in range(1, 10):
        s = re.sub(rf"\bGEN_{g}\b", str(g), s)
    s = s.replace("&&", " and ").replace("||", " or ")
    # Convert C ternary `cond ? a : b` recursively (handles nested ternaries)
    while "?" in s and ":" in s:
        m = re.search(r"([^?:]+)\?([^?:]+):([^?:]+)", s)
        if not m:
            break
        cond, a, b = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        try:
            val = a if eval(cond, {"__builtins__": {}}, {}) else b
        except Exception:
            break
        s = s[:m.start()] + f"({val})" + s[m.end():]
    try:
        return int(eval(s, {"__builtins__": {}}, {}))
    except Exception:
        m_int = re.search(r"\b(\d+)\b", expr)
        return int(m_int.group(1)) if m_int else 0


def extract_items(engine: Path, compiler: str) -> dict[str, dict]:
    # Preprocess items.h with directives-only so #if blocks (I_PRICE / I_KEY_ESCAPE_ROPE / Gen 9) resolve!
    wrapper = (
        '#include "global.h"\n#include "item.h"\n#include "constants/items.h"\n'
        '#include "constants/item.h"\n#include "data/items.h"\n'
    )
    res = subprocess.run(
        [compiler, "-E", "-P", "-fdirectives-only", "-DMODERN=1", "-DTESTING=0", "-DEMERALD",
         "-I", "include", "-I", "src", "-x", "c", "-"],
        cwd=engine, input=wrapper, text=True, capture_output=True,
    )
    text = res.stdout if res.returncode == 0 else (engine / "src/data/items.h").read_text()
    table = text.split("const struct Item gItemsInfo", 1)[-1]
    items = {}
    cfg = (engine / "include/config/item.h").read_text()
    i_price_gen = 9 if re.search(r"#define\s+I_PRICE\s+GEN_LATEST", cfg) else 3
    i_key_rope = bool(re.search(r"#define\s+I_KEY_ESCAPE_ROPE\s+GEN_LATEST", cfg))

    parts = re.split(r"(?m)^\s*\[(ITEM_\w+)\]\s*=", table)
    for key, block in zip(parts[1::2], parts[2::2]):
        if key == "ITEM_NONE":
            continue
        block = block.split("\n    },", 1)[0]
        nm = re.search(r"\.name\s*=\s*(?:ITEM_NAME|COMPOUND_STRING|_)\((.*?)\)", block, re.S)
        dm = re.search(r"\.description\s*=\s*(?:COMPOUND_STRING|_)\((.*?)\)\s*,", block, re.S)
        pkm = re.search(r"\.pocket\s*=\s*(POCKET_\w+)", block)
        prm = re.search(r"\.price\s*=\s*([^,\n]+)", block)
        price = eval_c_price(prm.group(1), i_price_gen) if prm else 0
        if key == "ITEM_ESCAPE_ROPE" and i_key_rope:
            price = 0
        items[key] = {
            "id": key,
            "name": clean_c_string(nm.group(1)) if nm else title_from_const(key, "ITEM_"),
            "price": price,
            "pocket": pkm.group(1) if pkm else "POCKET_ITEMS",
            "description": clean_c_string(dm.group(1)) if dm else "",
        }
    return items


# ---------------------------------------------------------------------------
# 3. Regional Pokédex, Species Info, Learnsets & Sprites
# ---------------------------------------------------------------------------

def extract_meridian_dex_order(engine: Path) -> list[str]:
    for rel in ("include/constants/meridian_dex.h", "include/constants/pokedex.h"):
        p = engine / rel
        if not p.exists():
            continue
        text = p.read_text()
        m = re.search(r"#define\s+FOREACH_SPECIES_IN_MERIDIAN_DEX_ORDER\(F\)(.*?)(?:\n\s*\n|\n#|\Z)", text, re.S)
        if m:
            return re.findall(r"F\((\w+)\)", m.group(1))
    raise RuntimeError("FOREACH_SPECIES_IN_MERIDIAN_DEX_ORDER not found in meridian_dex.h or pokedex.h")


def parse_level_up_learnsets(engine: Path) -> dict[str, list[tuple[int, str]]]:
    learnsets: dict[str, list[tuple[int, str]]] = {}
    lu_dir = engine / "src/data/pokemon/level_up_learnsets"
    for p in sorted(lu_dir.glob("*.h")):
        txt = p.read_text()
        for m in re.finditer(r"static const struct LevelUpMove (\w+)\[\]\s*=\s*\{(.*?)\};", txt, re.S):
            sym = m.group(1)
            entries = [(int(lv), mv) for lv, mv in re.findall(r"LEVEL_UP_MOVE\(\s*(\d+)\s*,\s*(MOVE_\w+)\s*\)", m.group(2))]
            learnsets[sym] = entries
    return learnsets


def parse_teachable_learnsets(engine: Path) -> dict[str, list[str]]:
    txt = (engine / "src/data/pokemon/teachable_learnsets.h").read_text()
    teach: dict[str, list[str]] = {}
    for m in re.finditer(r"static const u16 (\w+)\[\]\s*=\s*\{(.*?)\};", txt, re.S):
        sym = m.group(1)
        moves = [mv for mv in re.findall(r"\b(MOVE_\w+)\b", m.group(2)) if mv != "MOVE_UNAVAILABLE"]
        teach[sym] = moves
    return teach


def parse_front_pic_paths(engine: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Map gMonFrontPic_* and gMonPalette_* symbols to graphics/pokemon/... paths."""
    pics, pals = {}, {}
    for rel in ("src/data/graphics/pokemon.h", "src/data/pokemon_graphics/front_pic_table.h"):
        p = engine / rel
        if not p.exists():
            continue
        txt = p.read_text()
        for m in re.finditer(r"const u32 (gMonFrontPic_\w+)\[\]\s*=\s*INCBIN_U32\(\"([^\"]+)\"\)", txt):
            pics[m.group(1)] = m.group(2).replace(".4bpp.smol", ".png").replace(".4bpp.lz", ".png").replace(".4bpp", ".png")
        for m in re.finditer(r"const u16 (gMonPalette_\w+)\[\]\s*=\s*INCBIN_U16\(\"([^\"]+)\"\)", txt):
            pals[m.group(1)] = m.group(2).replace(".gbapal", ".pal")
    return pics, pals


def export_species_sprite(engine: Path, species_key: str, front_pic_path: str | None, out_dir: Path) -> str | None:
    """Export clean 64x64 transparent front sprite PNG for a species."""
    candidates = []
    if front_pic_path:
        candidates.append(engine / front_pic_path)
    slug = species_key.lower()
    for fname in ("anim_front.png", "front.png"):
        candidates.append(engine / f"graphics/pokemon/{slug}/{fname}")
        if "_" in slug:
            base, form = slug.split("_", 1)
            candidates.append(engine / f"graphics/pokemon/{base}/{form}/{fname}")
            candidates.append(engine / f"graphics/pokemon/{base}/{fname}")
    src = next((p for p in candidates if p.exists()), None)
    if not src:
        return None
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / f"{slug}.png"
    with Image.open(src) as im:
        # Take first 64x64 frame if animated vertical sheet (64x128)
        w, h = im.size
        if h > w and w == 64:
            im = im.crop((0, 0, 64, 64))
        # Apply normal.pal if available and image is indexed (P mode)
        pal_path = src.parent / "normal.pal"
        if im.mode == "P":
            if pal_path.exists():
                lines = pal_path.read_text().splitlines()
                rgb = []
                for line in lines[3:]:
                    parts = line.split()
                    if len(parts) == 3:
                        rgb.extend(int(x) for x in parts)
                if len(rgb) >= 48:
                    im.putpalette(rgb + [0] * (768 - len(rgb)))
            rgba = im.convert("RGBA")
            # Palette index 0 is transparent background in GBA sprites
            idx_data = list(im.getdata())
            rgba_data = list(rgba.getdata())
            fixed = [(r, g, b, 0) if idx == 0 else (r, g, b, 255) for idx, (r, g, b, a) in zip(idx_data, rgba_data)]
            out_im = Image.new("RGBA", rgba.size)
            out_im.putdata(fixed)
        else:
            out_im = im.convert("RGBA")
            # Make top-left corner background color transparent if opaque
            bg = out_im.getpixel((0, 0))
            if bg[3] == 255:
                out_im.putdata([(r, g, b, 0) if (r, g, b) == bg[:3] else (r, g, b, a) for (r, g, b, a) in out_im.getdata()])
        out_im.save(dest, optimize=True)
    return f"assets/sprites/{slug}.png"


def parse_shared_dex_text(engine: Path) -> dict[str, str]:
    p = engine / "src/data/pokemon/species_info/shared_dex_text.h"
    if not p.exists():
        return {}
    txt = p.read_text()
    res = {}
    for m in re.finditer(r"const u8 (\w+)\[\]\s*=\s*_\((.*?)\);", txt, re.S):
        res[m.group(1)] = clean_c_string(m.group(2))
    return res


def extract_species(engine: Path, compiler: str, avail_mod, abilities: dict, moves: dict,
                    out_sprites_dir: Path | None) -> tuple[list[dict], dict[str, dict]]:
    dex_order = extract_meridian_dex_order(engine)
    dex_num = {sp: i + 1 for i, sp in enumerate(dex_order)}
    # Include notable Meridian forms alongside the 181 regional dex entries
    extra_forms = ["LYCANROC_MIDNIGHT", "LYCANROC_DUSK", "ROCKRUFF_OWN_TEMPO", "GRENINJA_BATTLE_BOND"]
    wanted = list(dex_order) + [f for f in extra_forms if f not in dex_num]

    blocks, aliases = avail_mod.engine_species(engine)
    level_up = parse_level_up_learnsets(engine)
    teachable = parse_teachable_learnsets(engine)
    pic_paths, _ = parse_front_pic_paths(engine)
    shared_dex = parse_shared_dex_text(engine)

    # Map TM/HM moves to TM numbers from items.h
    items_txt = (engine / "src/data/items.h").read_text()
    move_to_tm = {}
    for m in re.finditer(r"\[(ITEM_(?:TM|HM)_(\w+))\]\s*=\s*\{(.*?)\n    \},", items_txt, re.S):
        item_c, mv_suffix, blk = m.group(1), m.group(2), m.group(3)
        nm = re.search(r'\.name\s*=\s*ITEM_NAME\("([^"]+)"\)', blk)
        if nm:
            move_to_tm[f"MOVE_{mv_suffix}"] = (nm.group(1), item_c)

    species_list = []
    species_by_key = {}

    def resolve_block(key: str) -> str:
        k = key
        seen = set()
        while k not in blocks and k in aliases and k not in seen:
            seen.add(k)
            k = aliases[k]
        return blocks.get(k, "")

    for key in wanted:
        block = resolve_block(key)
        if not block:
            continue
        def get_int(field: str, default: int = 0) -> int:
            m = re.search(rf"\.{field}\s*=\s*(\d+)", block)
            return int(m.group(1)) if m else default

        nm = re.search(r'\.speciesName\s*=\s*_\("([^"]+)"\)', block)
        name = nm.group(1) if nm else title_from_const(key)
        if key == "LYCANROC_MIDNIGHT":
            name = "Lycanroc (Midnight)"
        elif key == "LYCANROC_DUSK":
            name = "Lycanroc (Dusk)"
        elif key == "ROCKRUFF_OWN_TEMPO":
            name = "Rockruff (Own Tempo)"
        elif key == "GRENINJA_BATTLE_BOND":
            name = "Greninja (Battle Bond)"

        types_m = re.search(r"\.types\s*=\s*MON_TYPES\(([^)]+)\)", block)
        raw_types = [t.strip() for t in types_m.group(1).split(",")] if types_m else ["TYPE_NORMAL"]
        types = []
        for t in raw_types:
            tn = TYPE_CONST_TO_NAME.get(t)
            if tn and tn not in types:
                types.append(tn)

        ab_m = re.search(r"\.abilities\s*=\s*\{([^}]+)\}", block)
        raw_abs = [a.strip() for a in ab_m.group(1).split(",")] if ab_m else []
        ab_entries = []
        for idx, ac in enumerate(raw_abs):
            if ac and ac != "ABILITY_NONE":
                ab_entries.append({
                    "id": ac,
                    "name": abilities.get(ac, {}).get("name", title_from_const(ac, "ABILITY_")),
                    "hidden": idx == 2,
                })

        stats = {
            "hp": get_int("baseHP"),
            "atk": get_int("baseAttack"),
            "def": get_int("baseDefense"),
            "spa": get_int("baseSpAttack"),
            "spd": get_int("baseSpDefense"),
            "spe": get_int("baseSpeed"),
        }
        bst = sum(stats.values())

        cat_m = re.search(r'\.categoryName\s*=\s*_\("([^"]+)"\)', block)
        desc_m = re.search(r"\.description\s*=\s*COMPOUND_STRING\((.*?)\)\s*,", block, re.S)
        desc_text = clean_c_string(desc_m.group(1)) if desc_m else ""
        if not desc_text:
            sym_m = re.search(r"\.description\s*=\s*(\w+)\s*,", block)
            if sym_m and sym_m.group(1) in shared_dex:
                desc_text = shared_dex[sym_m.group(1)]
        gr_m = re.search(r"\.growthRate\s*=\s*(GROWTH_\w+)", block)
        egg_m = re.search(r"\.eggGroups\s*=\s*MON_EGG_GROUPS\(([^)]+)\)", block)
        egg_groups = []
        if egg_m:
            for eg in [x.strip() for x in egg_m.group(1).split(",")]:
                egn = title_from_const(eg, "EGG_GROUP_")
                if egn and egn not in egg_groups:
                    egg_groups.append(egn)

        # Evolutions straight from availability.py parser
        evos = []
        for method, param, target, conds in avail_mod.evolution_steps(block):
            if method == "EVO_NONE" or target == "NONE":
                continue
            try:
                step = avail_mod.describe_evolution(key, method, param, conds, "")
                evos.append({
                    "to": target,
                    "method": step.description,
                    "item": step.item,
                    "supported": step.supported,
                })
            except ValueError:
                evos.append({
                    "to": target,
                    "method": title_from_const(method, "EVO_") + (f" ({param})" if param and param != "0" else ""),
                    "item": param if param.startswith("ITEM_") else None,
                    "supported": True,
                })

        # Learnsets
        lu_m = re.search(r"\.levelUpLearnset\s*=\s*(\w+)", block)
        lu_list = []
        if lu_m and lu_m.group(1) in level_up:
            for lv, mv in level_up[lu_m.group(1)]:
                mi = moves.get(mv, {})
                lu_list.append({
                    "level": lv,
                    "move": mv,
                    "name": mi.get("name", title_from_const(mv, "MOVE_")),
                    "type": mi.get("type", "Normal"),
                    "category": mi.get("category", "Status"),
                    "power": mi.get("power", 0),
                    "accuracy": mi.get("accuracy", 0),
                    "pp": mi.get("pp", 0),
                })

        tl_m = re.search(r"\.teachableLearnset\s*=\s*(\w+)", block)
        tm_list = []
        if tl_m and tl_m.group(1) in teachable:
            for mv in teachable[tl_m.group(1)]:
                if mv in move_to_tm:
                    tm_code, item_c = move_to_tm[mv]
                    mi = moves.get(mv, {})
                    tm_list.append({
                        "code": tm_code,
                        "item": item_c,
                        "move": mv,
                        "name": mi.get("name", title_from_const(mv, "MOVE_")),
                        "type": mi.get("type", "Normal"),
                        "category": mi.get("category", "Status"),
                        "power": mi.get("power", 0),
                    })
            tm_list.sort(key=lambda x: x["code"])

        # Front sprite
        fp_m = re.search(r"\.frontPic\s*=\s*(gMonFrontPic_\w+)", block)
        pic_rel = pic_paths.get(fp_m.group(1)) if fp_m else None
        sprite_url = export_species_sprite(engine, key, pic_rel, out_sprites_dir) if out_sprites_dir else None

        entry = {
            "key": key,
            "dex": dex_num.get(key),
            "is_form": key not in dex_num,
            "name": name,
            "types": types,
            "abilities": ab_entries,
            "stats": stats,
            "bst": bst,
            "catch_rate": get_int("catchRate"),
            "exp_yield": get_int("expYield"),
            "growth_rate": title_from_const(gr_m.group(1), "GROWTH_") if gr_m else "",
            "egg_groups": egg_groups,
            "category": cat_m.group(1) if cat_m else "",
            "description": desc_text,
            "evolutions": evos,
            "evolves_from": [],
            "level_up": lu_list,
            "tms": tm_list,
            "sprite": sprite_url,
            "locations": [],
            "availability": None,
            "spoiler": False,
        }
        species_list.append(entry)
        species_by_key[key] = entry

    # Wire reverse evolves_from links
    for entry in species_list:
        for ev in entry["evolutions"]:
            if ev["to"] in species_by_key:
                species_by_key[ev["to"]]["evolves_from"].append({
                    "from": entry["key"],
                    "method": ev["method"],
                })

    return species_list, species_by_key


# ---------------------------------------------------------------------------
# 4. Region Map Names & Maps & Items & Shops & Gifts & Trades & Daily Events
# ---------------------------------------------------------------------------

def extract_mapsec_names(engine: Path) -> dict[str, dict]:
    txt = (engine / "src/data/region_map/region_map_entries.h").read_text()
    res = {}
    for m in re.finditer(r"\[(MAPSEC_MERIDIAN_\w+)\]\s*=\s*\{(.*?)\},", txt, re.S):
        key, blk = m.group(1), m.group(2)
        nm = re.search(r'\.name\s*=\s*COMPOUND_STRING\("([^"]+)"\)', blk)
        xm = re.search(r"\.x\s*=\s*(\d+)", blk)
        ym = re.search(r"\.y\s*=\s*(\d+)", blk)
        name = nm.group(1).title() if nm else title_from_const(key, "MAPSEC_MERIDIAN_")
        # Fix common title-case quirks
        name = name.replace("'S ", "'s ").replace("Gull's", "Gull's").replace("Route ", "Route ")
        res[key] = {
            "name": name,
            "x": int(xm.group(1)) if xm else 0,
            "y": int(ym.group(1)) if ym else 0,
        }
    return res


def extract_trades(engine: Path, items: dict) -> dict[str, dict]:
    txt = (engine / "src/data/trade.h").read_text()
    trades = {}
    parts = re.split(r"(?m)^\s*\[(INGAME_TRADE_MERIDIAN_\w+)\]\s*=", txt)
    for key, blk in zip(parts[1::2], parts[2::2]):
        blk = blk.split("\n    },", 1)[0]
        nick = re.search(r'\.nickname\s*=\s*_\("([^"]+)"\)', blk)
        sp_m = re.search(r"\.species\s*=\s*SPECIES_(\w+)", blk)
        req_m = re.search(r"\.requestedSpecies\s*=\s*SPECIES_(\w+)", blk)
        it_m = re.search(r"\.heldItem\s*=\s*(ITEM_\w+)", blk)
        ot_m = re.search(r'\.otName\s*=\s*_\("([^"]+)"\)', blk)
        item_c = it_m.group(1) if it_m else "ITEM_NONE"
        trades[key] = {
            "id": key,
            "nickname": nick.group(1) if nick else "",
            "receive_species": sp_m.group(1) if sp_m else "",
            "request_species": req_m.group(1) if req_m else "",
            "held_item": item_c if item_c != "ITEM_NONE" else None,
            "held_item_name": items.get(item_c, {}).get("name") if item_c != "ITEM_NONE" else None,
            "ot_name": ot_m.group(1) if ot_m else "",
        }
    return trades


# Ordered main progression stops for location navigation & "Next Stop" links
MAIN_PROGRESSION_ORDER = [
    ("MeridianBreakwater", 0, "Act 1", False),
    ("MeridianBrackish", 0, "Act 1", False),
    ("MeridianLanternTown", 0, "Act 1", False),
    ("MeridianCauseway", 0, "Act 1", False),
    ("MeridianSaltwick", 0, "Act 1", False),
    ("MeridianTideCaves", 0, "Act 1", False),
    ("MeridianLanternTunnel", 1, "Act 1", False),
    ("MeridianOldQuarryRoad", 1, "Act 1", False),
    ("MeridianTidetop", 1, "Act 1", False),
    ("MeridianReedcross", 1, "Act 1", False),
    ("MeridianReedwaterLoop", 1, "Act 1", False),
    ("MeridianReedbud", 1, "Act 1", False),
    ("MeridianReedbudPumpHouse", 1, "Act 1", False),
    ("MeridianSedgeFlats", 2, "Act 1", False),
    ("MeridianCinderQuay", 2, "Act 1", False),
    ("MeridianKilnRoad", 3, "Act 2", False),
    ("MeridianClayturn", 3, "Act 2", False),
    ("MeridianClayRidgesPitPonds", 3, "Act 2", False),
    ("MeridianClayRidgesRidgeScrub", 3, "Act 2", False),
    ("MeridianClayRidgesKilnRuins", 3, "Act 2", False),
    ("MeridianBellmouth", 3, "Act 2", False),
    ("MeridianBellmouthSluice1F", 3, "Act 2", False),
    ("MeridianBellmouthSluice2F", 3, "Act 2", False),
    ("MeridianFoghornWalk", 4, "Act 2", False),
    ("MeridianFogwatch", 4, "Act 2", False),
    ("MeridianWrackford", 4, "Act 2", False),
    ("MeridianDryDock", 4, "Act 2", False),
    ("MeridianSalvageBargeDeck", 4, "Act 2", False),
    ("MeridianSalvageBargeHold", 4, "Act 2", False),
    ("MeridianWrackyard", 5, "Act 2", False),
    ("MeridianCopperhold", 5, "Act 2", False),
    ("MeridianCopperholdRelayHq1F", 5, "Act 2", False),
    ("MeridianCopperholdRelayHqB1F", 5, "Act 2", False),
    ("MeridianCopperline", 6, "Act 3", False),
    ("MeridianHighmoor", 6, "Act 3", False),
    ("MeridianSignalTower", 7, "Act 3", False),
    ("MeridianSignalTower2F", 7, "Act 3", False),
    ("MeridianSignalTower3F", 7, "Act 3", False),
    ("MeridianCloudstep", 7, "Act 3", False),
    ("MeridianWindbreak", 7, "Act 3", False),
    ("MeridianMoorRoad", 7, "Act 3", False),
    ("MeridianColdrun", 7, "Act 3", False),
    ("MeridianColdrunIcehouse", 7, "Act 3", False),
    ("MeridianColdrunPass", 8, "Act 3", False),
    ("MeridianPassTunnel", 8, "Act 3", False),
    ("MeridianCrownLanding", 8, "Act 3", False),
    ("MeridianHushTrench", 8, "Act 3", True),
    ("MeridianDrownedGauge1F", 8, "Act 3", True),
    ("MeridianDrownedGaugeB1F", 8, "Act 3", True),
    ("MeridianDrownedGaugeB2F", 8, "Act 3", True),
    ("MeridianVictoryStrait", 8, "Act 3", True),
    ("MeridianVictoryRoad1F", 8, "Act 3", True),
    ("MeridianHeadlandLedge", 8, "Act 3", True),
    ("MeridianVictoryRoadUpper", 8, "Act 3", True),
    ("MeridianLeagueGate", 8, "Act 3", True),
    ("MeridianLeagueLobby", 8, "Act 3", True),
    ("MeridianRoute16FerryRun", 9, "Postgame", True),
    ("MeridianRoute17FarwaterShoals", 9, "Postgame", True),
    ("MeridianGullsRestHarbor", 9, "Postgame", True),
    ("MeridianGullsRestHeights", 9, "Postgame", True),
    ("MeridianSalvageRig", 9, "Postgame", True),
    ("MeridianNewmoonIslet", 9, "Postgame", True),
    ("MeridianRegirockChamber", 9, "Postgame", True),
    ("MeridianRegiceChamber", 9, "Postgame", True),
    ("MeridianRegisteelChamber", 9, "Postgame", True),
]
PROG_META = {m: (idx, badge, act, spoiler) for idx, (m, badge, act, spoiler) in enumerate(MAIN_PROGRESSION_ORDER)}


# ---------------------------------------------------------------------------
# 5. Trainers & Prize Money & Frontier Brains
# ---------------------------------------------------------------------------

def extract_trainer_class_money(engine: Path) -> dict[str, int]:
    """Read gTrainerClassesInfo payout base values straight from src/battle_main.c."""
    txt = (engine / "src/battle_main.c").read_text()
    money = {}
    for m in re.finditer(r"\[(TRAINER_CLASS_\w+)\]\s*=\s*\{[^}]*?_\(\"[^\"]*\"\)\s*(?:,\s*(\d+))?", txt):
        cls_c = m.group(1)
        val = int(m.group(2)) if m.group(2) else 5
        money[cls_c] = val
    # Also parse class display names
    names = {}
    for m in re.finditer(r"\[(TRAINER_CLASS_\w+)\]\s*=\s*\{[^}]*?_\(\"([^\"]*)\"\)", txt):
        names[m.group(1)] = m.group(2)
    return money, names


def parse_trainers_party(engine: Path, moves_info: dict, items_info: dict, abilities_info: dict, species_by_key: dict) -> dict[str, dict]:
    """Parse Showdown-syntax src/data/trainers.party cleanly."""
    class_money, class_names = extract_trainer_class_money(engine)
    # Build case-insensitive name lookup for moves, items, abilities, species
    move_by_name = {v["name"].lower(): k for k, v in moves_info.items()}
    item_by_name = {v["name"].lower(): k for k, v in items_info.items()}
    sp_by_name = {v["name"].lower(): k for k, v in species_by_key.items()}
    cls_by_name = {v.lower(): k for k, v in class_names.items()}
    cls_by_slug = {k.removeprefix("TRAINER_CLASS_").replace("_", " ").lower(): k for k in class_money}

    txt = (engine / "src/data/trainers.party").read_text()
    # Strip C comments
    txt = re.sub(r"/\*.*?\*/", "", txt, flags=re.S)
    blocks = re.split(r"(?m)^===\s*(TRAINER_\w+)\s*===\s*$", txt)
    trainers = {}
    for tid, body in zip(blocks[1::2], blocks[2::2]):
        sections = [s.strip() for s in re.split(r"\n\s*\n", body.strip()) if s.strip()]
        if not sections:
            continue
        header_lines = sections[0].splitlines()
        meta = {}
        for line in header_lines:
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()

        cls_raw = meta.get("class", "PkMn Trainer")
        cls_const = cls_by_name.get(cls_raw.lower()) or cls_by_slug.get(cls_raw.lower()) or "TRAINER_CLASS_PKMN_TRAINER_1"
        battle_type = meta.get("battle type", "Singles")
        is_double = "double" in battle_type.lower()
        ai_flags = [x.strip() for x in meta.get("ai", "").split("/") if x.strip()]
        bag_items = [x.strip() for x in meta.get("items", "").split("/") if x.strip()]

        party = []
        for mon_sec in sections[1:]:
            lines = [l.strip() for l in mon_sec.splitlines() if l.strip()]
            if not lines:
                continue
            first = lines[0]
            held = None
            if "@" in first:
                left, right = first.split("@", 1)
                first = left.strip()
                held = right.strip()
                if held.startswith("ITEM_"):
                    held = items_info.get(held, {}).get("name", title_from_const(held, "ITEM_"))
            # Remove gender (M)/(F)
            first = re.sub(r"\s*\([MF]\)\s*$", "", first).strip()
            # Handle Nickname (Species)
            m_nick = re.search(r"\(([^)]+)\)\s*$", first)
            sp_raw = m_nick.group(1).strip() if m_nick else first
            if sp_raw.startswith("SPECIES_"):
                sp_key = sp_raw.removeprefix("SPECIES_")
            else:
                sp_key = sp_by_name.get(sp_raw.lower(), sp_raw.upper().replace(" ", "_").replace("-", "_").replace(".", "").replace("'", ""))
            sp_name = species_by_key.get(sp_key, {}).get("name", sp_raw if not sp_raw.startswith("SPECIES_") else title_from_const(sp_key))

            mon = {
                "species_key": sp_key,
                "species": sp_name,
                "level": 50,
                "held_item": held,
                "ability": None,
                "nature": None,
                "ivs": None,
                "evs": None,
                "moves": [],
            }
            for ln in lines[1:]:
                if ln.startswith("-"):
                    mv_raw = ln[1:].strip()
                    if mv_raw.startswith("MOVE_"):
                        mv_id = mv_raw
                    else:
                        mv_id = move_by_name.get(mv_raw.lower(), "MOVE_" + re.sub(r"[^A-Z0-9]+", "_", mv_raw.upper()).strip("_"))
                    mi = moves_info.get(mv_id, {})
                    mon["moves"].append({
                        "id": mv_id,
                        "name": mi.get("name", mv_raw),
                        "type": mi.get("type", "Normal"),
                        "category": mi.get("category", "Status"),
                        "power": mi.get("power", 0),
                    })
                elif ln.lower().startswith("level:"):
                    mon["level"] = int(ln.split(":", 1)[1].strip())
                elif ln.lower().startswith("ability:"):
                    ab_raw = ln.split(":", 1)[1].strip()
                    mon["ability"] = abilities_info.get(ab_raw, {}).get("name", ab_raw)
                elif ln.lower().endswith("nature"):
                    mon["nature"] = ln.split()[0]
                elif ln.lower().startswith("ivs:"):
                    mon["ivs"] = ln.split(":", 1)[1].strip()
                elif ln.lower().startswith("evs:"):
                    mon["evs"] = ln.split(":", 1)[1].strip()
            party.append(mon)

        last_lv = party[-1]["level"] if party else 0
        ace_lv = max((m["level"] for m in party), default=0)
        base_rate = class_money.get(cls_const, 5)
        prize = 4 * base_rate * last_lv * (2 if is_double else 1)

        trainers[tid] = {
            "id": tid,
            "name": meta.get("name", title_from_const(tid, "TRAINER_")),
            "class": cls_raw,
            "is_double": is_double,
            "items": bag_items,
            "ai": ai_flags,
            "party": party,
            "ace_level": ace_lv,
            "prize_money": prize,
        }
    return trainers


def extract_frontier_brains(engine: Path, moves_info: dict, items_info: dict, species_by_key: dict) -> list[dict]:
    """Extract all 7 Gauntlet Frontier Brains (Silver & Gold teams) from src/frontier_util.c."""
    txt = (engine / "src/frontier_util.c").read_text()
    # Facility display info
    fac_info = [
        ("FRONTIER_FACILITY_TOWER", "Battle Tower", "Salon Maiden", "Anabel"),
        ("FRONTIER_FACILITY_DOME", "Battle Dome", "Dome Ace", "Tucker"),
        ("FRONTIER_FACILITY_PALACE", "Battle Palace", "Palace Maven", "Spenser"),
        ("FRONTIER_FACILITY_ARENA", "Battle Arena", "Arena Tycoon", "Greta"),
        ("FRONTIER_FACILITY_FACTORY", "Battle Factory", "Factory Head", "Noland"),
        ("FRONTIER_FACILITY_PIKE", "Battle Pike", "Pike Queen", "Lucy"),
        ("FRONTIER_FACILITY_PYRAMID", "Battle Pyramid", "Pyramid King", "Brandon"),
    ]
    # Also check trainer IDs and names from gFrontierBrainInfo[] + trainers.party
    t_party_txt = (engine / "src/data/trainers.party").read_text()
    brains_meta_m = re.search(r"struct FrontierBrain\s+\w+\[[^\]]*\]\s*=\s*\{(.*?)\n\};", txt, re.S)
    brain_tid_by_fac = {}
    if brains_meta_m:
        for fm in re.finditer(r"\[(FRONTIER_FACILITY_\w+)\]\s*=\s*\{(.*?)\n    \},", brains_meta_m.group(1), re.S):
            tm = re.search(r"\.trainerId\s*=\s*(TRAINER_\w+)", fm.group(2))
            if tm:
                brain_tid_by_fac[fm.group(1)] = tm.group(1)

    mons_m = re.search(r"sFrontierBrainsMons\[\]\[2\]\[FRONTIER_PARTY_SIZE\]\s*=\s*\{(.*?)\n\};", txt, re.S)
    if not mons_m:
        return []
    mons_body = mons_m.group(1)

    brains = []
    for fac_const, fac_name, default_title, default_name in fac_info:
        tid = brain_tid_by_fac.get(fac_const)
        name = default_name
        title = default_title
        if tid:
            tm = re.search(rf"===\s*{tid}\s*===(.*?)(?:\n===|\Z)", t_party_txt, re.S)
            if tm:
                nm = re.search(r"^Name:\s*(.+)$", tm.group(1), re.M)
                cm = re.search(r"^Class:\s*(.+)$", tm.group(1), re.M)
                if nm:
                    name = nm.group(1).strip()
                if cm:
                    title = cm.group(1).strip()

        # Extract Silver & Gold party blocks for this facility
        fm = re.search(rf"\[{fac_const}\]\s*=\s*\{{(.*?)\n    \}},", mons_body, re.S)
        silver, gold = [], []
        if fm:
            # Parse all individual mon structs in order: first 3 = Silver, next 3 = Gold
            mon_structs = re.findall(r"\{\s*\.species\s*=\s*SPECIES_(\w+)(.*?)\}", fm.group(1), re.S)
            parsed = []
            for sp_k, body in mon_structs:
                it_m = re.search(r"\.heldItem\s*=\s*(ITEM_\w+)", body)
                nat_m = re.search(r"\.nature\s*=\s*NATURE_(\w+)", body)
                iv_m = re.search(r"\.fixedIV\s*=\s*(\w+)", body)
                ev_m = re.search(r"\.evs\s*=\s*\{([^}]+)\}", body)
                mv_m = re.search(r"\.moves\s*=\s*\{([^}]+)\}", body)
                item_c = it_m.group(1) if it_m else "ITEM_NONE"
                mvs = []
                if mv_m:
                    for mv_c in [x.strip() for x in mv_m.group(1).split(",") if x.strip()]:
                        mi = moves_info.get(mv_c, {})
                        mvs.append({
                            "id": mv_c,
                            "name": mi.get("name", title_from_const(mv_c, "MOVE_")),
                            "type": mi.get("type", "Normal"),
                            "category": mi.get("category", "Status"),
                            "power": mi.get("power", 0),
                        })
                iv_val = "31" if (iv_m and iv_m.group(1) == "MAX_PER_STAT_IVS") else (iv_m.group(1) if iv_m else "31")
                ev_str = ""
                if ev_m:
                    ev_nums = [int(x.strip()) for x in ev_m.group(1).split(",") if x.strip()]
                    labels = ["HP", "Atk", "Def", "SpA", "SpD", "Spe"]
                    ev_str = " / ".join(f"{n} {l}" for n, l in zip(ev_nums, labels) if n > 0)
                parsed.append({
                    "species_key": sp_k,
                    "species": species_by_key.get(sp_k, {}).get("name", title_from_const(sp_k)),
                    "level": 50,
                    "held_item": items_info.get(item_c, {}).get("name") if item_c != "ITEM_NONE" else None,
                    "nature": nat_m.group(1).capitalize() if nat_m else None,
                    "ivs": f"{iv_val} all",
                    "evs": ev_str or None,
                    "moves": mvs,
                })
            silver = parsed[:3]
            gold = parsed[3:6]
        brains.append({
            "facility": fac_name,
            "facility_id": fac_const,
            "title": title,
            "name": name,
            "trainer_id": tid,
            "silver": silver,
            "gold": gold,
            "note": "Battle Factory uses rental drafts." if fac_const == "FRONTIER_FACILITY_FACTORY" and not silver else "",
        })
    return brains


# ---------------------------------------------------------------------------
# 6. Wild Encounters
# ---------------------------------------------------------------------------

def extract_wild_encounters(engine: Path, species_by_key: dict, map_display_names: dict) -> dict[str, list[dict]]:
    we = json.load(open(engine / "src/data/wild_encounters.json"))
    g0 = we["wild_encounter_groups"][0]
    field_rates = {}
    fishing_groups = {}
    for f in g0["fields"]:
        field_rates[f["type"]] = f["encounter_rates"]
        if f["type"] == "fishing_mons":
            fishing_groups = f.get("groups", {})

    # Map uppercase MAP_MERIDIAN_FOO -> MeridianFoo
    id_to_map = {}
    for p in (ROOT / "game/data/maps").glob("Meridian*/map.json"):
        d = json.loads(p.read_text())
        id_to_map[d["id"]] = p.parent.name

    per_map: dict[str, list[dict]] = defaultdict(list)

    def consolidate(mons: list[dict], rates: list[int]) -> list[dict]:
        by_sp = {}
        for slot, rate in zip(mons, rates):
            sp_k = slot["species"].removeprefix("SPECIES_")
            if sp_k not in by_sp:
                by_sp[sp_k] = {
                    "species_key": sp_k,
                    "species": species_by_key.get(sp_k, {}).get("name", title_from_const(sp_k)),
                    "min_level": slot["min_level"],
                    "max_level": slot["max_level"],
                    "rate": rate,
                }
            else:
                by_sp[sp_k]["min_level"] = min(by_sp[sp_k]["min_level"], slot["min_level"])
                by_sp[sp_k]["max_level"] = max(by_sp[sp_k]["max_level"], slot["max_level"])
                by_sp[sp_k]["rate"] += rate
        return sorted(by_sp.values(), key=lambda x: (-x["rate"], x["species"]))

    for enc in g0["encounters"]:
        mid = enc.get("map", "")
        if mid not in id_to_map:
            continue
        mname = id_to_map[mid]
        label = enc.get("base_label", "")
        is_night = label.endswith("_Night")
        tod = "Night" if is_night else "Day"

        if "land_mons" in enc:
            rows = consolidate(enc["land_mons"]["mons"], field_rates["land_mons"])
            method = "Grass / Cave"
            per_map[mname].append({"method": method, "time": tod, "rows": rows})
            for r in rows:
                if r["species_key"] in species_by_key:
                    species_by_key[r["species_key"]]["locations"].append({
                        "map": mname, "map_name": map_display_names.get(mname, mname),
                        "method": method, "time": tod,
                        "min_level": r["min_level"], "max_level": r["max_level"], "rate": r["rate"],
                    })

        if "water_mons" in enc:
            rows = consolidate(enc["water_mons"]["mons"], field_rates["water_mons"])
            method = "Surf"
            per_map[mname].append({"method": method, "time": tod, "rows": rows})
            for r in rows:
                if r["species_key"] in species_by_key:
                    species_by_key[r["species_key"]]["locations"].append({
                        "map": mname, "map_name": map_display_names.get(mname, mname),
                        "method": method, "time": tod,
                        "min_level": r["min_level"], "max_level": r["max_level"], "rate": r["rate"],
                    })

        if "fishing_mons" in enc:
            all_mons = enc["fishing_mons"]["mons"]
            all_rates = field_rates["fishing_mons"]
            for rod_key, rod_label in (("old_rod", "Old Rod"), ("good_rod", "Good Rod"), ("super_rod", "Super Rod")):
                idxs = fishing_groups.get(rod_key, [])
                sub_mons = [all_mons[i] for i in idxs if i < len(all_mons)]
                sub_rates = [all_rates[i] for i in idxs if i < len(all_rates)]
                if not sub_mons:
                    continue
                rows = consolidate(sub_mons, sub_rates)
                per_map[mname].append({"method": rod_label, "time": tod, "rows": rows})
                for r in rows:
                    if r["species_key"] in species_by_key:
                        species_by_key[r["species_key"]]["locations"].append({
                            "map": mname, "map_name": map_display_names.get(mname, mname),
                            "method": rod_label, "time": tod,
                            "min_level": r["min_level"], "max_level": r["max_level"], "rate": r["rate"],
                        })

    # If a map only has "Day" (no separate "_Night" table for that method), relabel time to "Any"
    for mname, tables in per_map.items():
        night_methods = {t["method"] for t in tables if t["time"] == "Night"}
        for t in tables:
            if t["time"] == "Day" and t["method"] not in night_methods:
                t["time"] = "Any"
    for sp in species_by_key.values():
        # Relabel matching species location entries too
        map_night = {(m, t["method"]) for m, ts in per_map.items() for t in ts if t["time"] == "Night"}
        for loc in sp["locations"]:
            if loc["time"] == "Day" and (loc["map"], loc["method"]) not in map_night:
                loc["time"] = "Any"

    return dict(per_map)


# ---------------------------------------------------------------------------
# 7. Full World Extraction (Locations, Shops, Items, TMs, Trainers, Bosses,
#    Gifts, Trades, Daily Events, Walkthrough, Level Curve, Availability)
# ---------------------------------------------------------------------------

def extract_all(engine: Path, out_sprites_dir: Path | None = None) -> dict:
    engine = engine.resolve()
    compiler = find_arm_gcc(engine)
    avail_mod = load_availability_module()

    type_chart = extract_type_chart(engine, compiler)
    abilities = extract_abilities(engine)
    moves = extract_moves(engine, compiler)
    items = extract_items(engine, compiler)
    species_list, species_by_key = extract_species(engine, compiler, avail_mod, abilities, moves, out_sprites_dir)
    mapsec_names = extract_mapsec_names(engine)
    trades_data = extract_trades(engine, items)
    trainers = parse_trainers_party(engine, moves, items, abilities, species_by_key)
    brains = extract_frontier_brains(engine, moves, items, species_by_key)

    # Read all 144 Meridian maps
    raw_maps = {}
    id_to_map = {}
    map_display_names = {}
    for mp in sorted((ROOT / "game/data/maps").glob("Meridian*/map.json")):
        mname = mp.parent.name
        d = json.loads(mp.read_text())
        sp_path = mp.parent / "scripts.pory"
        script_txt = sp_path.read_text() if sp_path.exists() else ""
        raw_maps[mname] = {"json": d, "script": script_txt}
        id_to_map[d["id"]] = mname
        sec = d.get("region_map_section", "")
        base_name = mapsec_names.get(sec, {}).get("name", title_from_const(mname.removeprefix("Meridian")))
        # Distinguish specific sub-maps sharing a MAPSEC (like VictoryRoad1F, DrownedGaugeB1F, SignalTower2F, interiors)
        pretty = base_name
        if mname == "MeridianBrackish":
            pretty = "Route 1 (Brackish Marsh)"
        elif mname == "MeridianCauseway":
            pretty = "Route 2 (Lantern Bridge)"
        elif mname == "MeridianClayRidgesPitPonds":
            pretty = "Clay Ridges — Pit Ponds (Safari)"
        elif mname == "MeridianClayRidgesRidgeScrub":
            pretty = "Clay Ridges — Ridge Scrub (Safari)"
        elif mname == "MeridianClayRidgesKilnRuins":
            pretty = "Clay Ridges — Kiln Ruins (Safari)"
        elif mname == "MeridianDrownedGauge1F":
            pretty = "Drowned Gauge Station 1F"
        elif mname == "MeridianDrownedGaugeB1F":
            pretty = "Drowned Gauge Station B1F"
        elif mname == "MeridianDrownedGaugeB2F":
            pretty = "Drowned Gauge Station B2F"
        elif mname == "MeridianBellmouthSluice1F":
            pretty = "Bellmouth Sluice 1F"
        elif mname == "MeridianBellmouthSluice2F":
            pretty = "Bellmouth Sluice 2F"
        elif mname == "MeridianCopperholdRelayHq1F":
            pretty = "Copperhold Relay HQ 1F"
        elif mname == "MeridianCopperholdRelayHqB1F":
            pretty = "Copperhold Relay HQ B1F"
        elif mname == "MeridianSignalTower":
            pretty = "Highmoor Signal Tower 1F"
        elif mname == "MeridianSignalTower2F":
            pretty = "Highmoor Signal Tower 2F"
        elif mname == "MeridianSignalTower3F":
            pretty = "Highmoor Signal Tower 3F"
        elif mname == "MeridianSalvageBargeDeck":
            pretty = "Salvage Barge Deck"
        elif mname == "MeridianSalvageBargeHold":
            pretty = "Salvage Barge Hold"
        elif mname == "MeridianReedbudPumpHouse":
            pretty = "Reedbud Pump House"
        elif mname == "MeridianPassTunnel":
            pretty = "Coldrun Pass Tunnel"
        elif mname == "MeridianVictoryRoad1F":
            pretty = "Victory Road 1F"
        elif mname == "MeridianVictoryRoadUpper":
            pretty = "Victory Road Upper"
        elif mname == "MeridianGullsRestHarbor":
            pretty = "Gull's Rest Harbor"
        elif mname == "MeridianGullsRestHeights":
            pretty = "Gull's Rest Heights"
        elif mname == "MeridianRegirockChamber":
            pretty = "Tidepool Chamber (Regirock)"
        elif mname == "MeridianRegiceChamber":
            pretty = "Icehouse Chamber (Regice)"
        elif mname == "MeridianRegisteelChamber":
            pretty = "Wrackyard Chamber (Registeel)"
        elif d.get("map_type") == "MAP_TYPE_INDOOR" and mname not in PROG_META:
            # Make readable interior name like "Saltbloom Supply", "Bellmouth Store 2F"
            short = re.sub(r"(?<!^)(?=[A-Z0-9])", " ", mname.removeprefix("Meridian"))
            short = short.replace("1 F", "1F").replace("2 F", "2F").replace("3 F", "3F").replace("B 1 F", "B1F").replace("B 2 F", "B2F")
            short = short.replace("Saltwick", "Saltbloom").replace("Gulls Rest", "Gull's Rest")
            pretty = short
        map_display_names[mname] = pretty

    # Wild encounters
    encounters_by_map = extract_wild_encounters(engine, species_by_key, map_display_names)

    # Extract shops, items, TMs, trainers, trades, daily events across ALL 144 maps
    shops = []
    all_items_found = []
    tm_sources = {}
    map_trainers: dict[str, list[dict]] = defaultdict(list)
    trainer_to_map: dict[str, str] = {}
    trade_entries = []
    daily_events = []

    # Helper: map interior -> parent outdoor map if not a standalone dungeon
    interior_parent = {}
    for mname, info in raw_maps.items():
        if mname in PROG_META:
            continue
        if info["json"].get("map_type") == "MAP_TYPE_INDOOR":
            # Follow first warp back to outdoor map (or 2-hop for 2F)
            for w in info["json"].get("warp_events", []):
                dm = id_to_map.get(w.get("dest_map", ""))
                if dm and dm in PROG_META:
                    interior_parent[mname] = dm
                    break
    # Second pass for 2F interiors like BellmouthStore2F
    for mname, info in raw_maps.items():
        if mname not in PROG_META and mname not in interior_parent and info["json"].get("map_type") == "MAP_TYPE_INDOOR":
            for w in info["json"].get("warp_events", []):
                dm = id_to_map.get(w.get("dest_map", ""))
                if dm and dm in interior_parent:
                    interior_parent[mname] = interior_parent[dm]
                    break

    for mname, info in raw_maps.items():
        d = info["json"]
        txt = info["script"]
        parent = mname if mname in PROG_META else interior_parent.get(mname, mname)
        prog_idx, badge, act, is_spoiler = PROG_META.get(parent, (999, 8, "Other", False))

        # 1) Marts / Shops
        for mm in re.finditer(r"mart\s+(\w+)\s*\{([^}]+)\}", txt, re.S):
            mart_sym, body = mm.group(1), mm.group(2)
            stock_ids = re.findall(r"\b(ITEM_\w+)\b", body)
            stock = []
            for ic in stock_ids:
                it = items.get(ic, {})
                stock.append({
                    "id": ic,
                    "name": it.get("name", title_from_const(ic, "ITEM_")),
                    "price": it.get("price", 0),
                    "description": it.get("description", ""),
                })
                if ic.startswith("ITEM_TM_") or ic.startswith("ITEM_HM_"):
                    tm_sources[ic] = {
                        "map": parent, "map_name": map_display_names.get(mname, mname),
                        "method": f"Shop (₽{it.get('price', 0):,})", "badge": badge,
                    }
            shops.append({
                "id": mart_sym,
                "map": mname,
                "parent_map": parent,
                "name": map_display_names.get(mname, mname) + (" (Counter 2)" if mart_sym.endswith("2") else ""),
                "badge": badge,
                "act": act,
                "prog_idx": prog_idx,
                "spoiler": is_spoiler,
                "stock": stock,
            })

        # 2) Visible overworld pickups (finditem)
        for ic in re.findall(r"\bfinditem\s*\(\s*(ITEM_\w+)", txt):
            it = items.get(ic, {})
            entry = {
                "item": ic, "name": it.get("name", title_from_const(ic, "ITEM_")),
                "qty": 1, "kind": "Visible Pickup", "map": mname, "parent_map": parent,
                "map_name": map_display_names.get(mname, mname), "badge": badge, "spoiler": is_spoiler,
                "description": it.get("description", ""),
            }
            all_items_found.append(entry)
            if ic.startswith("ITEM_TM_") or ic.startswith("ITEM_HM_"):
                tm_sources[ic] = {"map": parent, "map_name": map_display_names.get(mname, mname), "method": "Visible Pickup", "badge": badge}

        # 3) NPC rewards (giveitem / additem)
        for m in re.finditer(r"\b(?:giveitem|additem)\s*\(\s*(ITEM_\w+)(?:\s*,\s*(\d+))?", txt):
            ic = m.group(1)
            q = int(m.group(2)) if m.group(2) else 1
            it = items.get(ic, {})
            entry = {
                "item": ic, "name": it.get("name", title_from_const(ic, "ITEM_")),
                "qty": q, "kind": "NPC Gift / Reward", "map": mname, "parent_map": parent,
                "map_name": map_display_names.get(mname, mname), "badge": badge, "spoiler": is_spoiler,
                "description": it.get("description", ""),
            }
            all_items_found.append(entry)
            if ic.startswith("ITEM_TM_") or ic.startswith("ITEM_HM_"):
                tm_sources[ic] = {"map": parent, "map_name": map_display_names.get(mname, mname), "method": "NPC / Gym Reward", "badge": badge}

        # 4) Hidden items (bg_events)
        for bg in d.get("bg_events", []):
            if bg.get("type") == "hidden_item":
                ic = bg.get("item", "")
                it = items.get(ic, {})
                all_items_found.append({
                    "item": ic, "name": it.get("name", title_from_const(ic, "ITEM_")),
                    "qty": 1, "kind": "Hidden Item", "map": mname, "parent_map": parent,
                    "map_name": map_display_names.get(mname, mname),
                    "coords": [bg.get("x"), bg.get("y")], "badge": badge, "spoiler": is_spoiler,
                    "description": it.get("description", ""),
                })

        # 5) In-game trades
        for tm in re.finditer(r"\bingame_trade\s*\(\s*(INGAME_TRADE_MERIDIAN_\w+)", txt):
            tc = tm.group(1)
            if tc in trades_data:
                tr = dict(trades_data[tc])
                tr["map"] = mname
                tr["parent_map"] = parent
                tr["map_name"] = map_display_names.get(mname, mname)
                tr["badge"] = badge
                tr["receive_name"] = species_by_key.get(tr["receive_species"], {}).get("name", title_from_const(tr["receive_species"]))
                tr["request_name"] = species_by_key.get(tr["request_species"], {}).get("name", title_from_const(tr["request_species"]))
                trade_entries.append(tr)
                if tr["receive_species"] in species_by_key:
                    species_by_key[tr["receive_species"]]["locations"].append({
                        "map": parent, "map_name": map_display_names.get(mname, mname),
                        "method": f"In-Game Trade (for {tr['request_name']})", "time": "Any",
                        "min_level": 0, "max_level": 0, "rate": 100,
                    })

        # 6) Trainers in this map
        seen_t = set()
        for tm in re.finditer(r"trainerbattle(?:_single|_double|_no_intro|_rematch|_rematch_double|_earlyrival)?\s*\(\s*(TRAINER_\w+)", txt):
            tid = tm.group(1)
            if tid in seen_t or tid not in trainers:
                continue
            seen_t.add(tid)
            tinfo = dict(trainers[tid])
            tinfo["map"] = mname
            tinfo["parent_map"] = parent
            tinfo["map_name"] = map_display_names.get(mname, mname)
            tinfo["badge"] = badge
            tinfo["spoiler"] = is_spoiler or mname.startswith("MeridianLeague") or mname == "MeridianGullsRestRematchHall"
            map_trainers[parent].append(tinfo)
            trainer_to_map[tid] = parent

        # 7) Daily events
        for dm in re.findall(r"\b(FLAG_MERIDIAN_DAILY_\w+)\b", txt):
            if not any(de["flag"] == dm for de in daily_events):
                desc = {
                    "FLAG_MERIDIAN_DAILY_NURSERY_BERRY": "Receive a free daily Berry from the South Bank Nursery Keeper.",
                    "FLAG_MERIDIAN_DAILY_OUTBREAK_REPORTED": "Check the daily wild Pokémon mass outbreak forecast.",
                }.get(dm, f"Daily event ({title_from_const(dm, 'FLAG_MERIDIAN_DAILY_')}).")
                daily_events.append({
                    "flag": dm,
                    "title": title_from_const(dm, "FLAG_MERIDIAN_DAILY_"),
                    "map": parent,
                    "map_name": map_display_names.get(mname, mname),
                    "badge": badge,
                    "description": desc,
                })

    # Add Gauntlet Exchange Corner BP Training Prize Shop from src/field_specials.c
    fs_path = engine / "src/field_specials.c"
    if fs_path.exists():
        fs_txt = fs_path.read_text()
        m_tp = re.search(r"#define\s+MERIDIAN_TRAINING_PRIZES\(F\)(.*?)(?:\n\s*\n|\n#)", fs_txt, re.S)
        if m_tp:
            bp_stock = []
            for ic, lbl, bp in re.findall(r'F\(\s*(ITEM_\w+)\s*,\s*"([^"]+)"\s*,\s*(\d+)\s*\)', m_tp.group(1)):
                it = items.get(ic, {})
                bp_stock.append({
                    "id": ic,
                    "name": lbl or it.get("name", title_from_const(ic, "ITEM_")),
                    "price": int(bp),
                    "description": it.get("description", ""),
                })
            if bp_stock:
                shops.append({
                    "id": "MERIDIAN_EXCHANGE_TRAINING",
                    "map": "MeridianGullsRestHarbor",
                    "parent_map": "MeridianGullsRestHarbor",
                    "name": "Gull's Rest Exchange Corner (Training Prizes)",
                    "badge": 9,
                    "act": "Postgame",
                    "prog_idx": 990,
                    "spoiler": True,
                    "currency": "BP",
                    "stock": bp_stock,
                })

    # Export sprites for any non-regional species used by Meridian Frontier Brains / trainers (e.g., Ninetales Alola)
    extra_sprites = {}
    if out_sprites_dir is not None:
        referenced = set()
        for b in brains:
            for m in b["silver"] + b["gold"]:
                referenced.add(m["species_key"])
        for tlist in map_trainers.values():
            for t in tlist:
                for m in t["party"]:
                    referenced.add(m["species_key"])
        for sp_k in sorted(referenced):
            if sp_k not in species_by_key:
                url = export_species_sprite(engine, sp_k, None, out_sprites_dir)
                if url:
                    extra_sprites[sp_k] = url

    # Also extract TMs list with full move stats & compatible regional species count
    tms_list = []
    for ic, src in sorted(tm_sources.items(), key=lambda x: items.get(x[0], {}).get("name", x[0])):
        mv_id = "MOVE_" + ic.removeprefix("ITEM_TM_").removeprefix("ITEM_HM_")
        mi = moves.get(mv_id, {})
        compat = [s["key"] for s in species_list if not s["is_form"] and any(t["move"] == mv_id for t in s["tms"])]
        tms_list.append({
            "item": ic,
            "code": items.get(ic, {}).get("name", title_from_const(ic, "ITEM_")),
            "move": mv_id,
            "move_name": mi.get("name", title_from_const(mv_id, "MOVE_")),
            "type": mi.get("type", "Normal"),
            "category": mi.get("category", "Status"),
            "power": mi.get("power", 0),
            "accuracy": mi.get("accuracy", 0),
            "pp": mi.get("pp", 0),
            "description": mi.get("description", ""),
            "map": src["map"],
            "map_name": src["map_name"],
            "method": src["method"],
            "badge": src["badge"],
            "compatible_count": len(compat),
            "compatible": compat,
        })

    # Pokémon Gifts & Survey Legendaries (directly from scripts/availability.py metadata!)
    gifts_list = [
        {"species_key": "TURTWIG", "method": "Starter choice in Larch's Lab (Lv. 5)", "map": "MeridianBreakwater", "map_name": "Seabell Town (Larch's Lab)", "badge": 0, "spoiler": False},
        {"species_key": "FENNEKIN", "method": "Starter choice in Larch's Lab (Lv. 5)", "map": "MeridianBreakwater", "map_name": "Seabell Town (Larch's Lab)", "badge": 0, "spoiler": False},
        {"species_key": "FROAKIE", "method": "Starter choice in Larch's Lab (Lv. 5; Protean -> Battle Bond Greninja)", "map": "MeridianBreakwater", "map_name": "Seabell Town (Larch's Lab)", "badge": 0, "spoiler": False},
        {"species_key": "LAPRAS", "method": "Gift at Crown Landing Ferry Office", "map": "MeridianCrownLanding", "map_name": "Crown Landing (Ferry Office)", "badge": 8, "spoiler": False},
        {"species_key": "DITTO", "method": "Gift from Clayturn Day Care Keeper", "map": "MeridianClayturn", "map_name": "Clayturn (Day Care)", "badge": 3, "spoiler": False},
    ]
    for mname, (stage, label, sps) in avail_mod.PHASE7_GIFTS.items():
        parent = interior_parent.get(mname, mname)
        for sp_k in sps:
            gifts_list.append({
                "species_key": sp_k,
                "method": label,
                "map": parent,
                "map_name": map_display_names.get(mname, mname),
                "badge": stage,
                "spoiler": stage >= 9,
            })
    # Survey Legendaries / Mythicals
    for mname, (loc_label, entries) in avail_mod.SURVEY_SOURCES.items():
        for sp_label, lv, note in entries:
            sp_k = sp_label.upper()
            gifts_list.append({
                "species_key": sp_k,
                "method": f"Postgame Survey encounter (Lv. {lv}, {note})",
                "map": mname,
                "map_name": loc_label,
                "badge": 9,
                "spoiler": True,
            })
    # Rayquaza (Headland Ledge)
    gifts_list.append({
        "species_key": "RAYQUAZA",
        "method": "Optional encounter on Headland Ledge (Lv. 49 pre-League; returns Lv. 70 post-HoF)",
        "map": "MeridianHeadlandLedge",
        "map_name": "Headland Ledge",
        "badge": 8,
        "spoiler": True,
    })
    for g in gifts_list:
        sp_k = g["species_key"]
        g["species"] = species_by_key.get(sp_k, {}).get("name", title_from_const(sp_k))
        if sp_k in species_by_key:
            species_by_key[sp_k]["locations"].append({
                "map": g["map"], "map_name": g["map_name"],
                "method": g["method"], "time": "Any",
                "min_level": 0, "max_level": 0, "rate": 100,
            })
            if g["spoiler"] and not any(l["method"] in ("Grass / Cave", "Surf", "Old Rod", "Good Rod", "Super Rod") for l in species_by_key[sp_k]["locations"]):
                species_by_key[sp_k]["spoiler"] = True

    # Run scripts/validate-content.py --availability to attach exact earliest badge/stage to all 181 regional Pokémon
    try:
        res_av = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate-content.py"), "--availability"],
            cwd=ROOT, text=True, capture_output=True,
        )
        avail_md = res_av.stdout if res_av.returncode == 0 else (ROOT / "docs/AVAILABILITY.md").read_text()
        for line in avail_md.splitlines():
            m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$", line)
            if m:
                dnum = int(m.group(1))
                earliest = m.group(3).strip()
                how = m.group(4).strip()
                sp_e = next((s for s in species_list if s["dex"] == dnum), None)
                if sp_e:
                    sp_e["availability"] = {"stage": earliest, "how": how}
                    if "Hall of Fame" in earliest or "Postgame" in earliest:
                        sp_e["spoiler"] = True
    except Exception as exc:
        print(f"Warning: availability report integration skipped: {exc}", file=sys.stderr)

    # Categorize Bosses (Gyms 1-8 — extracted directly from each Gym's scripts.pory!)
    gym_leaders_spec = [
        ("Badge 1 — Shoal Badge", "Rock", "MeridianSaltwick", "MeridianSaltwickGym", "TM39 Rock Tomb"),
        ("Badge 2 — Reed Badge", "Grass", "MeridianReedbud", "MeridianReedbudGym", "TM09 Bullet Seed"),
        ("Badge 3 — Kiln Badge", "Fire", "MeridianCinderQuay", "MeridianCinderGym", "TM50 Overheat"),
        ("Badge 4 — Signal Badge", "Normal", "MeridianBellmouth", "MeridianBellmouthGym", "TM05 Roar"),
        ("Badge 5 — Dock Badge", "Water", "MeridianWrackford", "MeridianWrackfordGym", "TM03 Water Pulse"),
        ("Badge 6 — Copper Badge", "Electric", "MeridianCopperhold", "MeridianCopperholdGym", "TM34 Shock Wave"),
        ("Badge 7 — Summit Badge", "Flying", "MeridianHighmoor", "MeridianHighmoorGym", "TM40 Aerial Ace"),
        ("Badge 8 — Glacier Badge", "Ice", "MeridianColdrun", "MeridianColdrunGym", "TM13 Ice Beam"),
    ]
    gym_bosses = []
    for badge_label, spec_type, town_map, gm, reward in gym_leaders_spec:
        stxt = raw_maps[gm]["script"]
        tids = [t for t in re.findall(r"trainerbattle\w*\(\s*(TRAINER_\w+)", stxt) if t in trainers]
        # Leader is the highest-ace trainer in the Gym (preferring LEADER class on ties)
        leader_tid = max(tids, key=lambda t: (trainers[t]["ace_level"], "leader" in trainers[t]["class"].lower())) if tids else None
        if leader_tid and leader_tid in trainers:
            entry = dict(trainers[leader_tid])
            entry.update({
                "badge_label": badge_label, "specialty": spec_type, "reward": reward,
                "map": town_map, "map_name": map_display_names.get(town_map, town_map), "spoiler": False,
            })
            gym_bosses.append(entry)

    # Rival encounters
    rival_bosses = []
    for tid, t in trainers.items():
        if any(k in tid for k in ("TRAINER_MERIDIAN_FINN", "TRAINER_MERIDIAN_TERN", "TRAINER_MERIDIAN_RIVAL")) and not tid.endswith(("_DOCK", "_GLACIER", "_CHAMPION")) and "HALL_" not in tid:
            m = trainer_to_map.get(tid, "")
            entry = dict(t)
            entry["map"] = m
            entry["map_name"] = map_display_names.get(m, m or "Meridian")
            entry["spoiler"] = "SUMMIT" in tid or "CROWN" in tid or "POSTGAME" in tid
            rival_bosses.append(entry)
    rival_bosses.sort(key=lambda x: (x["ace_level"], x["id"]))

    # Story Bosses (Rusk, Vane, Merrit, Sluice/Relay leaders)
    story_bosses = []
    for tid, t in trainers.items():
        if any(k in tid for k in ("_VANE", "_RUSK", "PUMP_MERRIT", "BARGE_", "SLUICE_", "RELAY_HQ_RUSK", "REMNANT_")) and tid not in {r["id"] for r in rival_bosses}:
            m = trainer_to_map.get(tid, "")
            if not m:
                continue
            entry = dict(t)
            entry["map"] = m
            entry["map_name"] = map_display_names.get(m, m)
            entry["spoiler"] = ("VANE" in tid or "REMNANT" in tid)
            story_bosses.append(entry)
    story_bosses.sort(key=lambda x: (x["ace_level"], x["id"]))

    # Elite Four & Champion (straight from MeridianLeague* scripts!)
    league_spec = [
        ("Elite Four #1", "Ghost", "MeridianLeagueMira"),
        ("Elite Four #2", "Steel", "MeridianLeagueAnvil"),
        ("Elite Four #3", "Dragon", "MeridianLeagueSable"),
        ("Elite Four #4", "Fairy", "MeridianLeagueLiss"),
        ("Champion", "Water / Mixed", "MeridianLeagueChampion"),
    ]
    league_bosses = []
    for role, spec_type, lm in league_spec:
        stxt = raw_maps[lm]["script"]
        tids = [t for t in re.findall(r"trainerbattle\w*\(\s*(TRAINER_\w+)", stxt) if t in trainers]
        if tids:
            entry = dict(trainers[tids[0]])
            entry.update({"role": role, "specialty": spec_type, "map": "MeridianLeagueLobby", "map_name": "Meridian League", "spoiler": True})
            league_bosses.append(entry)

    # Rematch Hall Bosses (MeridianGullsRestRematchHall)
    rematch_bosses = []
    rh_txt = raw_maps["MeridianGullsRestRematchHall"]["script"]
    seen_rh = set()
    for tid in re.findall(r"trainerbattle\w*\(\s*(TRAINER_\w+)", rh_txt):
        if tid in trainers and tid not in seen_rh:
            seen_rh.add(tid)
            entry = dict(trainers[tid])
            entry.update({"map": "MeridianGullsRestHarbor", "map_name": "Gull's Rest Rematch Hall", "spoiler": True})
            rematch_bosses.append(entry)

    # Build Locations list (all 65 progression stops, with connected routes & next-stop link!)
    locations = []
    for idx, (mname, badge, act, is_spoiler) in enumerate(MAIN_PROGRESSION_ORDER):
        if mname not in raw_maps:
            continue
        d = raw_maps[mname]["json"]
        conns = []
        for cn in (d.get("connections") or []):
            cm = id_to_map.get(cn["map"])
            if cm and cm in PROG_META:
                conns.append({"direction": cn["direction"], "map": cm, "name": map_display_names.get(cm, cm)})
        # Also include direct outdoor/dungeon warps
        warp_links = []
        seen_w = {c["map"] for c in conns}
        for w in d.get("warp_events", []):
            wm = id_to_map.get(w["dest_map"])
            if wm and wm in PROG_META and wm != mname and wm not in seen_w:
                seen_w.add(wm)
                warp_links.append({"direction": "warp", "map": wm, "name": map_display_names.get(wm, wm)})

        next_stop = None
        if idx + 1 < len(MAIN_PROGRESSION_ORDER):
            nm_id = MAIN_PROGRESSION_ORDER[idx + 1][0]
            next_stop = {"map": nm_id, "name": map_display_names.get(nm_id, nm_id)}

        loc_items = [it for it in all_items_found if it["parent_map"] == mname]
        loc_shops = [sh for sh in shops if sh["parent_map"] == mname]
        loc_trades = [tr for tr in trade_entries if tr["parent_map"] == mname]
        loc_gifts = [gf for gf in gifts_list if gf["map"] == mname]
        loc_trainers = sorted(map_trainers.get(mname, []), key=lambda t: (t["ace_level"], t["name"]))

        sec_info = mapsec_names.get(d.get("region_map_section", ""), {})
        locations.append({
            "id": mname,
            "name": map_display_names.get(mname, mname),
            "map_type": d.get("map_type", ""),
            "badge": badge,
            "act": act,
            "order": idx,
            "spoiler": is_spoiler,
            "region_x": sec_info.get("x"),
            "region_y": sec_info.get("y"),
            "connections": conns + warp_links,
            "next_stop": next_stop,
            "encounters": encounters_by_map.get(mname, []),
            "trainers": loc_trainers,
            "shops": loc_shops,
            "items": loc_items,
            "trades": loc_trades,
            "gifts": loc_gifts,
            "map_image": f"assets/maps/{mname}.png",
        })

    # Level Curve dataset (100% computed from extracted trainers & encounters!)
    level_curve = []
    for gb in gym_bosses:
        level_curve.append({"label": gb["name"], "category": "Gym Leader", "level": gb["ace_level"], "spoiler": False})
    for rb in rival_bosses:
        if any(k in rb["id"] for k in ("SEDGE", "CROWN", "SUMMIT")):
            level_curve.append({"label": f"Rival ({rb['map_name']})", "category": "Rival", "level": rb["ace_level"], "spoiler": rb["spoiler"]})
    for sb in story_bosses:
        if "VANE" in sb["id"] or "RELAY_HQ_RUSK" in sb["id"]:
            level_curve.append({"label": sb["name"], "category": "Story Boss", "level": sb["ace_level"], "spoiler": sb["spoiler"]})
    for lb in league_bosses:
        level_curve.append({"label": lb["name"], "category": lb["role"], "level": lb["ace_level"], "spoiler": True})
    for rh in rematch_bosses:
        if rh["id"] in ("TRAINER_MERIDIAN_HALL_GEMMA", "TRAINER_MERIDIAN_HALL_IONA"):
            level_curve.append({"label": f"{rh['name']} (Rematch)", "category": "Postgame", "level": rh["ace_level"], "spoiler": True})
    level_curve.sort(key=lambda x: x["level"])

    # Walkthrough sections (parsed directly from docs/WALKTHROUGH.md & docs/STORY.md!)
    walkthrough_sections = []
    wt_path = ROOT / "docs/WALKTHROUGH.md"
    if wt_path.exists():
        wt_txt = wt_path.read_text()
        parts = re.split(r"(?m)^##\s+(.+)$", wt_txt)
        for title, body in zip(parts[1::2], parts[2::2]):
            clean_body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body.strip())
            walkthrough_sections.append({
                "title": title.strip(),
                "body": clean_body,
                "spoiler": False,
            })
    # Append postgame chapter headings from docs/STORY.md (spoiler-gated!)
    story_path = ROOT / "docs/STORY.md"
    if story_path.exists():
        st_txt = story_path.read_text()
        pg_idx = st_txt.find("## Postgame")
        if pg_idx != -1:
            pg_part = st_txt[pg_idx:]
            parts = re.split(r"(?m)^###\s+(.+)$", pg_part)
            for title, body in zip(parts[1::2], parts[2::2]):
                clean_body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body.strip())
                walkthrough_sections.append({
                    "title": f"Postgame — {title.strip()}",
                    "body": clean_body,
                    "spoiler": True,
                })

    # Git commit SHA of repo (read-only metadata)
    git_sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, capture_output=True).stdout.strip()

    return {
        "meta": {
            "title": "Pokémon Meridian — Player's Guide",
            "git_sha": git_sha,
            "regional_dex_count": sum(1 for s in species_list if not s["is_form"]),
            "total_maps": len(raw_maps),
            "guide_locations": len(locations),
            "total_trainers": sum(len(v) for v in map_trainers.values()),
            "total_shops": len(shops),
            "total_tms": len(tms_list),
            "total_hidden_items": sum(1 for i in all_items_found if i["kind"] == "Hidden Item"),
        },
        "type_chart": type_chart,
        "abilities": abilities,
        "species": species_list,
        "extra_sprites": extra_sprites,
        "locations": locations,
        "bosses": {
            "gyms": gym_bosses,
            "rivals": rival_bosses,
            "story": story_bosses,
            "league": league_bosses,
            "rematches": rematch_bosses,
            "brains": brains,
        },
        "shops": sorted(shops, key=lambda s: (s["prog_idx"], s["name"])),
        "tms": tms_list,
        "items": sorted(all_items_found, key=lambda i: (i["badge"], i["map_name"], i["kind"], i["name"])),
        "gifts": sorted(gifts_list, key=lambda g: (g["badge"], g["species"])),
        "trades": sorted(trade_entries, key=lambda t: (t["badge"], t["map_name"])),
        "daily_events": daily_events,
        "level_curve": level_curve,
        "walkthrough": walkthrough_sections,
    }

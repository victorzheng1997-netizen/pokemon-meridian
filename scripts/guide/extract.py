"""Extract all Meridian player's guide data from the compiled ROM + ELF and repo metadata.

All compiled numeric, battle, species, learnset, item, shop, trainer, and
Frontier Brain tables are read directly from `pokeemerald.gba` using symbol
addresses from `pokeemerald.elf` (`guide.rom.CompiledROM`). Source files are
used only for non-compiled inputs: walkthrough/story prose, map/script event
locations (`map.json`, `scripts.pory`), `availability.py`, sprite PNG paths,
region map coordinates, and wild encounter JSON cross-references.
"""

from __future__ import annotations

from collections import defaultdict
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

from PIL import Image

from guide.rom import CompiledROM
from guide.stuck_steps import STUCK_STEPS
from guide.places import build_places
from guide.art import export_item_icons, export_tm_icons, export_trainer_pics
from guide.differences import parse_cards


def difference_art_url(art: dict | None, engine: Path, out_sprites_dir: Path | None) -> str | None:
    """Resolve a New in Meridian art tag to a guide URL. A tag that names a missing file stops the build."""
    if art is None or out_sprites_dir is None:
        return None
    assets = out_sprites_dir.parent
    kind, name = art["kind"], art["name"]
    if kind == "map":
        url, path = "assets/meridian-town-map.png", ROOT / "docs/maps/meridian-town-map.png"
    elif kind == "trainer":
        export_trainer_pics(engine, {f"TRAINER_PIC_{name.upper()}"}, assets / "trainers")
        url = f"assets/trainers/{name}.png"
        path = assets / "trainers" / f"{name}.png"
    else:
        folder = "items" if kind == "item" else "sprites"
        url, path = f"assets/{folder}/{name}.png", assets / folder / f"{name}.png"
    if not path.exists():
        raise SystemExit(f"New in Meridian: missing art {kind} {name}")
    return url


ROOT = Path(__file__).resolve().parents[2]


def add_item_aliases(engine: Path, items: dict[str, dict]) -> None:
    """Old constant names (ITEM_ITEMFINDER = ITEM_DOWSING_MACHINE) resolve to the item the engine prints."""
    txt = (engine / "include/constants/items.h").read_text()
    for alias, target in re.findall(r"^\s*(ITEM_\w+)\s*=\s*(ITEM_\w+)\s*,", txt, re.M):
        if alias not in items and target in items:
            items[alias] = items[target]


# ---------------------------------------------------------------------------
# Helpers: string formatting & availability import
# ---------------------------------------------------------------------------

def title_from_const(name: str, prefix: str = "") -> str:
    if prefix and name.startswith(prefix):
        name = name[len(prefix):]
    return " ".join(w.capitalize() for w in name.split("_") if w)


def rival_name(name: str) -> str:
    """The ROM stores only Rowan's name; the boy player's rival is Marin."""
    return "Rowan / Marin" if name == "Rowan" else name


def pretty_gba_name(s: str) -> str:
    """Title-case all-caps GBA trainer/class names while preserving PkMn and mixed case."""
    if not s:
        return s
    test = s.replace("PkMn", "").replace("é", "")
    if not any(c.isalpha() for c in test) or any(c.islower() for c in test):
        return s
    words = []
    for w in s.split():
        if w == "PkMn":
            words.append("PkMn")
        elif "-" in w:
            words.append("-".join(p.capitalize() for p in w.split("-")))
        elif "'" in w:
            parts = w.split("'")
            words.append(parts[0].capitalize() + "'" + "'".join(p.lower() if len(p) <= 1 else p.capitalize() for p in parts[1:]))
        else:
            words.append(w.capitalize())
    return " ".join(words)


def nice_class(s: str) -> str:
    """Trainer class as a player reads it: "PkMn Trainer" -> "Pokémon Trainer", "Sr. And Jr." -> "Sr. and Jr."."""
    s = pretty_gba_name(s)
    s = re.sub(r"^PkMn ", "Pokémon ", s)
    return re.sub(r"(?<=\S) And (?=\S)", " and ", s)


FORM_LABELS = {"ALOLA": "Alolan", "GALAR": "Galarian", "HISUI": "Hisuian", "PALDEA": "Paldean",
               "GALAR_STANDARD": "Galarian", "EAST": "East Sea", "WEST": "West Sea", "POM_POM": "Pom-Pom",
               "PAU": "Pa'u", "SENSU": "Sensu", "YELLOW": "Yellow Flower", "ORANGE": "Orange Flower",
               "BLUE": "Blue Flower", "WHITE": "White Flower", "ETERNAL": "Eternal Flower"}


def form_name(sp_key: str, name: str) -> str:
    """Name a regional or style form so it isn't confused with the base Pokémon."""
    for suffix, label in FORM_LABELS.items():
        if sp_key.endswith("_" + suffix) and label not in name:
            return f"{name} ({label})"
    return name


def load_availability_module():
    spec = importlib.util.spec_from_file_location("meridian_availability", ROOT / "scripts/availability.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["meridian_availability"] = mod
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# 1. Type chart (directly from compiled gTypeEffectivenessTable in ROM)
# ---------------------------------------------------------------------------

STANDARD_TYPES = [
    "Normal", "Fighting", "Flying", "Poison", "Ground", "Rock", "Bug", "Ghost",
    "Steel", "Fire", "Water", "Grass", "Electric", "Psychic", "Ice", "Dragon",
    "Dark", "Fairy",
]

TYPE_CONST_TO_NAME = {f"TYPE_{t.upper()}": t for t in STANDARD_TYPES}

VARIABLE_POWER_EFFECTS = {
    "EFFECT_OHKO",
    "EFFECT_FIXED_HP_DAMAGE",
    "EFFECT_LOW_KICK",
    "EFFECT_REFLECT_DAMAGE",
    "EFFECT_LEVEL_DAMAGE",
    "EFFECT_BIDE",
    "EFFECT_PSYWAVE",
    "EFFECT_FIXED_PERCENT_DAMAGE",
    "EFFECT_FLAIL",
    "EFFECT_RETURN",
    "EFFECT_PRESENT",
    "EFFECT_FRUSTRATION",
    "EFFECT_MAGNITUDE",
    "EFFECT_BEAT_UP",
    "EFFECT_SPIT_UP",
    "EFFECT_ENDEAVOR",
    "EFFECT_GYRO_BALL",
    "EFFECT_NATURAL_GIFT",
    "EFFECT_FLING",
    "EFFECT_TRUMP_CARD",
    "EFFECT_HEAT_CRASH",
    "EFFECT_ELECTRO_BALL",
    "EFFECT_FINAL_GAMBIT",
    "EFFECT_MAX_MOVE",
}


def extract_type_chart(rom: CompiledROM) -> dict:
    raw_chart = rom.read_type_chart()
    type_enum = rom.enums.get("Type", {})
    matrix: dict[str, dict[str, float]] = {}
    for atk_id, row_raw in raw_chart.items():
        atk_c = type_enum.get(atk_id, "")
        if atk_c not in TYPE_CONST_TO_NAME:
            continue
        atk_name = TYPE_CONST_TO_NAME[atk_c]
        row = {}
        for def_id, mult in row_raw.items():
            def_c = type_enum.get(def_id, "")
            if def_c in TYPE_CONST_TO_NAME:
                row[TYPE_CONST_TO_NAME[def_c]] = mult
        matrix[atk_name] = row

    assert matrix["Normal"]["Ghost"] == 0.0, ("Type chart error (Normal->Ghost)", matrix["Normal"]["Ghost"])
    assert matrix["Fighting"]["Normal"] == 2.0, ("Type chart error (Fighting->Normal)", matrix["Fighting"]["Normal"])
    assert matrix["Normal"]["Normal"] == 1.0, ("Type chart error (Normal->Normal)", matrix["Normal"]["Normal"])
    return {"types": STANDARD_TYPES, "matrix": matrix}


# ---------------------------------------------------------------------------
# 2. Abilities, Moves & Items (directly from compiled ROM tables)
# ---------------------------------------------------------------------------

def extract_abilities(rom: CompiledROM) -> tuple[dict[str, dict], dict[int, dict]]:
    raw = rom.read_abilities()
    by_const: dict[str, dict] = {}
    by_idx: dict[int, dict] = {}
    for idx, entry in raw.items():
        obj = {
            "id": entry["id"],
            "name": entry["name"] or title_from_const(entry["id"], "ABILITY_"),
            "description": entry["description"],
        }
        by_const[entry["id"]] = obj
        by_idx[idx] = obj
    return by_const, by_idx


def extract_moves(rom: CompiledROM) -> tuple[dict[str, dict], dict[int, dict]]:
    raw = rom.read_moves()
    by_const: dict[str, dict] = {}
    by_idx: dict[int, dict] = {}
    for idx, entry in raw.items():
        cat = entry["category"]
        raw_pwr = entry["power"]
        eff = entry["effect"]
        is_var = (cat != "Status" and raw_pwr <= 1 and (eff in VARIABLE_POWER_EFFECTS or idx >= 848))
        # Display variable-power damaging moves as None (rendered "—") rather than 1
        disp_pwr = None if (cat == "Status" or is_var) else raw_pwr
        obj = {
            "id": entry["id"],
            "index": idx,
            "name": entry["name"] or title_from_const(entry["id"], "MOVE_"),
            "type": TYPE_CONST_TO_NAME.get(entry["type_const"], "Normal"),
            "category": cat,
            "effect": eff,
            "raw_power": raw_pwr,
            "power": disp_pwr,
            "variable_power": is_var,
            "accuracy": entry["accuracy"],
            "pp": entry["pp"],
            "priority": entry["priority"],
            "description": entry["description"],
        }
        by_const[entry["id"]] = obj
        by_idx[idx] = obj
    return by_const, by_idx


def extract_items(rom: CompiledROM) -> tuple[dict[str, dict], dict[int, dict]]:
    raw = rom.read_items()
    by_const: dict[str, dict] = {}
    by_idx: dict[int, dict] = {}
    for idx, entry in raw.items():
        obj = {
            "id": entry["id"],
            "index": idx,
            "name": entry["name"] or title_from_const(entry["id"], "ITEM_"),
            "price": entry["price"],
            "pocket": entry["pocket"],
            "description": entry["description"],
        }
        by_const[entry["id"]] = obj
        by_idx[idx] = obj
    return by_const, by_idx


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
    parts = slug.split("_")
    for fname in ("anim_front.png", "front.png"):
        candidates.append(engine / f"graphics/pokemon/{slug}/{fname}")
        # Try every split, longest base first: mr_mime_galar -> mr_mime/galar before mr/mime_galar.
        for i in range(len(parts) - 1, 0, -1):
            base, form = "_".join(parts[:i]), "_".join(parts[i:])
            candidates.append(engine / f"graphics/pokemon/{base}/{form}/{fname}")
        for i in range(len(parts) - 1, 0, -1):
            candidates.append(engine / f"graphics/pokemon/{'_'.join(parts[:i])}/{fname}")
    src = next((p for p in candidates if p.exists()), None)
    if not src:
        return None
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / f"{slug}.png"
    with Image.open(src) as im:
        w, h = im.size
        if h > w and w == 64:
            im = im.crop((0, 0, 64, 64))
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
            idx_data = list(im.getdata())
            rgba_data = list(rgba.getdata())
            fixed = [(r, g, b, 0) if idx == 0 else (r, g, b, 255) for idx, (r, g, b, a) in zip(idx_data, rgba_data)]
            out_im = Image.new("RGBA", rgba.size)
            out_im.putdata(fixed)
        else:
            out_im = im.convert("RGBA")
            bg = out_im.getpixel((0, 0))
            if bg[3] == 255:
                out_im.putdata([(r, g, b, 0) if (r, g, b) == bg[:3] else (r, g, b, a) for (r, g, b, a) in out_im.getdata()])
        out_im.save(dest, optimize=True)
    return f"assets/sprites/{slug}.png"


def extract_species(engine: Path, rom: CompiledROM, avail_mod, abilities_by_idx: dict[int, dict],
                    moves_by_idx: dict[int, dict], items: dict[str, dict],
                    out_sprites_dir: Path | None) -> tuple[list[dict], dict[str, dict]]:
    dex_order = extract_meridian_dex_order(engine)
    dex_num = {sp: i + 1 for i, sp in enumerate(dex_order)}
    extra_forms = ["LYCANROC_MIDNIGHT", "LYCANROC_DUSK", "ROCKRUFF_OWN_TEMPO", "GRENINJA_BATTLE_BOND",
                   *avail_mod.REGIONAL_FORMS, "FLOETTE_ETERNAL"]
    wanted = list(dex_order) + [f for f in extra_forms if f not in dex_num]

    # Source blocks only for evolution descriptions (availability.py) and frontPic PNG path lookup
    blocks, aliases = avail_mod.engine_species(engine)
    pic_paths, _ = parse_front_pic_paths(engine)

    sp_const_to_id = rom.enum_values.get("Species", {})
    item_idx_to_const = {v: k for k, v in rom.enum_values.get("Item", {}).items() if k in items}
    growth_enum = rom.enums.get("GrowthRate", {})
    egg_enum = rom.enums.get("EggGroup", {})

    # Map move index -> (TM/HM code, item_const) from compiled gItemsInfo (resolving aliases via enum_values)
    move_const_to_idx = rom.enum_values.get("Move", {})
    move_idx_to_tm: dict[int, tuple[str, str]] = {}
    for ic, it in items.items():
        if ic.startswith(("ITEM_TM_", "ITEM_HM_")):
            mv_c = "MOVE_" + ic.removeprefix("ITEM_TM_").removeprefix("ITEM_HM_")
            mv_idx = move_const_to_idx.get(mv_c)
            if mv_idx is not None:
                move_idx_to_tm[mv_idx] = (it["name"], ic)

    species_list = []
    species_by_key = {}
    regional_aliases = {aliases.get(key, key): key for key in dex_order}

    def resolve_block(key: str) -> str:
        k = key
        seen = set()
        while k not in blocks and k in aliases and k not in seen:
            seen.add(k)
            k = aliases[k]
        return blocks.get(k, "")

    for key in wanted:
        sp_id = sp_const_to_id.get(f"SPECIES_{key}")
        if sp_id is None:
            raise KeyError(f"SPECIES_{key} not found in compiled enum Species")
        comp = rom.read_species_entry(sp_id)
        block = resolve_block(key)

        name = comp["name"] or title_from_const(key)
        if key == "LYCANROC_MIDNIGHT":
            name = "Lycanroc (Midnight)"
        elif key == "LYCANROC_DUSK":
            name = "Lycanroc (Dusk)"
        elif key == "ROCKRUFF_OWN_TEMPO":
            name = "Rockruff (Own Tempo)"
        elif key == "GRENINJA_BATTLE_BOND":
            name = "Greninja (Battle Bond)"
        else:
            name = form_name(key, name)

        types = []
        for t in comp["types"]:
            tn = TYPE_CONST_TO_NAME.get(t)
            if tn and tn not in types:
                types.append(tn)

        ab_entries = []
        seen_ab_ids = set()
        for idx, ab_idx in enumerate(comp["abilities"]):
            if ab_idx and ab_idx in abilities_by_idx:
                ab = abilities_by_idx[ab_idx]
                if idx < 2 and ab["id"] in seen_ab_ids:
                    continue
                seen_ab_ids.add(ab["id"])
                ab_entries.append({
                    "id": ab["id"],
                    "name": ab["name"],
                    "hidden": idx == 2,
                })

        stats = comp["stats"]
        bst = sum(stats.values())

        gr_const = growth_enum.get(comp["growth_rate_id"], "")
        egg_groups = []
        for eg_id in comp["egg_group_ids"]:
            eg_const = egg_enum.get(eg_id, "")
            egn = title_from_const(eg_const, "EGG_GROUP_") if eg_const and eg_const != "EGG_GROUP_NONE" else ""
            if egn and egn not in egg_groups:
                egg_groups.append(egn)

        # Evolutions straight from availability.py parser (human-readable condition prose)
        evos = []
        if block:
            for method, param, target, conds in avail_mod.meridian_evolution_steps(block):
                if method == "EVO_NONE" or target == "NONE":
                    continue
                try:
                    step = avail_mod.describe_evolution(key, method, param, conds, "")
                    evos.append({
                        "to": regional_aliases.get(target, target),
                        "method": step.description,
                        "item": step.item,
                        "supported": step.supported,
                    })
                except ValueError:
                    evos.append({
                        "to": regional_aliases.get(target, target),
                        "method": title_from_const(method, "EVO_") + (f" ({param})" if param and param != "0" else ""),
                        "item": param if param.startswith("ITEM_") else None,
                        "supported": True,
                    })

        # Compiled level-up learnset from ROM pointer
        lu_list = []
        for lv, mv_idx in comp["level_up"]:
            mi = moves_by_idx.get(mv_idx, {})
            lu_list.append({
                "level": lv,
                "move": mi.get("id", f"MOVE_{mv_idx}"),
                "name": mi.get("name", f"Move {mv_idx}"),
                "type": mi.get("type", "Normal"),
                "category": mi.get("category", "Status"),
                "power": mi.get("power"),
                "accuracy": mi.get("accuracy", 0),
                "pp": mi.get("pp", 0),
            })

        # Compiled teachable learnset from ROM pointer
        tm_list = []
        seen_tm_mv = set()
        for mv_idx in comp["teachable"]:
            if mv_idx in move_idx_to_tm and mv_idx not in seen_tm_mv:
                seen_tm_mv.add(mv_idx)
                tm_code, item_c = move_idx_to_tm[mv_idx]
                mi = moves_by_idx.get(mv_idx, {})
                tm_list.append({
                    "code": tm_code,
                    "item": item_c,
                    "move": mi.get("id", f"MOVE_{mv_idx}"),
                    "name": mi.get("name", f"Move {mv_idx}"),
                    "type": mi.get("type", "Normal"),
                    "category": mi.get("category", "Status"),
                    "power": mi.get("power"),
                })
        tm_list.sort(key=lambda x: x["code"])

        # Front sprite PNG export
        fp_m = re.search(r"\.frontPic\s*=\s*(gMonFrontPic_\w+)", block) if block else None
        pic_rel = pic_paths.get(fp_m.group(1)) if fp_m else None
        sprite_url = export_species_sprite(engine, key, pic_rel, out_sprites_dir) if out_sprites_dir else None

        # Meridian starter-only Battle Bond notes on the Froakie line (patches/meridian.patch)
        ability_note = None
        if key == "FROAKIE":
            ability_note = (
                "Starter-only Battle Bond: Prof. Larch lets you choose your Lv. 5 starter Froakie's ability, "
                "Torrent or Protean. A Protean starter evolves from Frogadier into Battle Bond Greninja at Lv. 36 "
                "(Gen 7 Ash-Greninja transformation in battle). A Torrent starter, Larch's later Lv. 15 gift "
                "Froakie, and any bred Froakie evolve into standard Greninja (Torrent / Hidden Ability Protean)."
            )
        elif key == "FROGADIER":
            ability_note = (
                "Starter-only Battle Bond: If this Frogadier is your Lv. 5 starter Froakie and you chose "
                "Protean, it evolves into Battle Bond Greninja at Lv. 36 instead of standard Greninja."
            )
            if not any(e["to"] == "GRENINJA_BATTLE_BOND" for e in evos):
                evos.append({
                    "to": "GRENINJA_BATTLE_BOND",
                    "method": "Level 36 (Lv. 5 starter Froakie with Protean)",
                    "item": None,
                    "supported": True,
                })
        elif key == "GRENINJA":
            ability_note = (
                "Standard Greninja (Torrent / Hidden Ability Protean) evolves from any Frogadier except "
                "a Lv. 5 starter Froakie with Protean, which evolves into Battle Bond Greninja instead."
            )
        elif key == "FENNEKIN":
            # Piece 29 found a Magician Fennekin stuck unevolved behind a stolen Everstone.
            ability_note = (
                "Magician tip: a Magician Fennekin takes the wild Pokémon's held item when its attack hits. "
                "Wild Roggenrola often hold an Everstone, and a Pokémon holding one can't evolve. "
                "If Fennekin picks one up, take it off in the party menu so it can evolve at Lv. 16."
            )
        elif key == "ROGGENROLA":
            ability_note = (
                "Wild Roggenrola often hold an Everstone. A Pokémon holding one can't evolve, so watch "
                "for it if your Pokémon has Magician or you use Thief or Covet."
            )
        elif key == "GRENINJA_BATTLE_BOND":
            ability_note = (
                "Starter-only form: Obtained only by evolving your Lv. 5 starter Froakie with Protean "
                "(chosen in Seabell Town) at Lv. 36. Meridian uses Gen 7 Battle Bond (transforms into "
                "Ash-Greninja after knocking out an opponent in battle)."
            )

        entry = {
            "key": key,
            "dex": dex_num.get(key),
            "is_form": key not in dex_num,
            "name": name,
            "types": types,
            "abilities": ab_entries,
            "ability_note": ability_note,
            "stats": stats,
            "bst": bst,
            "catch_rate": comp["catch_rate"],
            # Items wild Pokémon of this species may hold (common 50%, rare 5%).
            "wild_held": [
                {"id": item_idx_to_const[i], "name": items[item_idx_to_const[i]]["name"], "chance": ch}
                for i, ch in ((comp["item_common_id"], "common"), (comp["item_rare_id"], "rare"))
                if i and i in item_idx_to_const
            ],
            "exp_yield": comp["exp_yield"],
            "growth_rate": title_from_const(gr_const, "GROWTH_") if gr_const else "",
            "egg_groups": egg_groups,
            "category": comp["category"],
            "description": comp["description"],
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

    # One row per evolution target: drop methods Meridian can't do (plain trade,
    # New Mauville) when a working one exists, and join any remaining alternatives.
    for entry in species_list:
        merged = {}
        for ev in entry["evolutions"]:
            merged.setdefault(ev["to"], []).append(ev)
        rows = []
        for to, evs in merged.items():
            usable = [e for e in evs if e["supported"]] or evs
            row = dict(usable[0])
            if len(usable) > 1:
                methods = [e["method"] for e in usable]
                row["method"] = methods[0] + "".join(f", or {m}" for m in methods[1:])
            rows.append(row)
        entry["evolutions"] = rows

    # Own Tempo Rockruff is a form of Rockruff: show Dusk Lycanroc in the family.
    if "ROCKRUFF" in species_by_key and "LYCANROC_DUSK" in species_by_key:
        if not any(e["to"] == "LYCANROC_DUSK" for e in species_by_key["ROCKRUFF"]["evolutions"]):
            species_by_key["ROCKRUFF"]["evolutions"].append({
                "to": "LYCANROC_DUSK", "method": "Lv. 25 in the evening (Own Tempo Rockruff only)",
                "item": None, "supported": True,
            })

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
    ("MeridianTidetop", 1, "Act 1", False),
    ("MeridianReedcross", 1, "Act 1", False),
    ("MeridianReedwaterLoop", 1, "Act 1", False),
    ("MeridianReedbud", 1, "Act 1", False),
    ("MeridianReedbudPumpHouse", 1, "Act 1", False),
    ("MeridianSedgeFlats", 2, "Act 1", False),
    ("MeridianCinderQuay", 2, "Act 1", False),
    ("MeridianOldQuarryRoad", 2, "Act 1", False),
    ("MeridianKilnRoad", 3, "Act 2", False),
    ("MeridianClayturn", 3, "Act 2", False),
    ("MeridianBellmouth", 3, "Act 2", False),
    ("MeridianBellmouthSluice1F", 3, "Act 2", False),
    ("MeridianBellmouthSluice2F", 3, "Act 2", False),
    ("MeridianClayRidgesPitPonds", 4, "Act 2", False),
    ("MeridianClayRidgesRidgeScrub", 4, "Act 2", False),
    ("MeridianClayRidgesKilnRuins", 4, "Act 2", False),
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
    ("MeridianWindbreak", 6, "Act 3", False),
    ("MeridianWindbreakMastYard", 6, "Act 3", False),
    ("MeridianWindbreakMastGallery", 6, "Act 3", False),
    ("MeridianWindbreakMastDeck", 6, "Act 3", False),
    ("MeridianHighmoor", 6, "Act 3", False),
    ("MeridianMoorRoad", 6, "Act 3", False),
    ("MeridianSignalTower", 7, "Act 3", False),
    ("MeridianSignalTower2F", 7, "Act 3", False),
    ("MeridianSignalTower3F", 7, "Act 3", False),
    ("MeridianSignalTower4F", 7, "Act 3", False),
    ("MeridianCloudstep", 7, "Act 3", False),
    ("MeridianSleetfold", 7, "Act 3", False),
    ("MeridianStormStation1F", 7, "Act 3", False),
    ("MeridianStormStation2F", 7, "Act 3", False),
    ("MeridianFrostlineTrail", 7, "Act 3", False),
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
    ("MeridianVictoryRoadDepths", 8, "Act 3", True),
    ("MeridianHeadlandLedge", 8, "Act 3", True),
    ("MeridianCloudbreakSummit", 8, "Act 3", True),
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
    ("MeridianQuarryDeep", 9, "Postgame", True),
    ("MeridianTrenchHollow", 9, "Postgame", True),
]
REMATCH_TIERS = (("_DOCK", "Rematch after the Dock Badge", 5),
                 ("_GLACIER", "Rematch after the Glacier Badge", 8),
                 ("_CHAMPION", "Rematch after becoming Champion", 9))
PROG_META = {m: (idx, badge, act, spoiler) for idx, (m, badge, act, spoiler) in enumerate(MAIN_PROGRESSION_ORDER)}


# ---------------------------------------------------------------------------
# 5. Trainers, Prize Money & Frontier Brains (directly from compiled ROM)
# ---------------------------------------------------------------------------

def format_ivs(ivs: tuple[int, int, int, int, int, int]) -> str | None:
    if all(v == 0 for v in ivs):
        return None
    if all(v == ivs[0] for v in ivs):
        return f"{ivs[0]} all"
    labels = ["HP", "Atk", "Def", "SpA", "SpD", "Spe"]
    return " / ".join(f"{v} {l}" for v, l in zip(ivs, labels))


def format_evs(evs: list[int] | None) -> str | None:
    if not evs or all(v == 0 for v in evs):
        return None
    labels = ["HP", "Atk", "Def", "SpA", "SpD", "Spe"]
    return " / ".join(f"{v} {l}" for v, l in zip(evs, labels) if v > 0)


_SPECIES_CACHE: dict[int, dict] = {}

# Trades whose script asks for more badges than the town they sit in.
TRADE_BADGE_GATES = {"MeridianBellmouthHouseC": 4}


def species_entry_cached(rom: CompiledROM, sp_id: int) -> dict:
    if sp_id not in _SPECIES_CACHE:
        _SPECIES_CACHE[sp_id] = rom.read_species_entry(sp_id)
    return _SPECIES_CACHE[sp_id]


def type_names(type_consts) -> list[str]:
    out = []
    for tc_ in type_consts:
        tn_ = TYPE_CONST_TO_NAME.get(tc_)
        if tn_ and tn_ not in out:
            out.append(tn_)
    return out


def extract_trainers_from_rom(
    rom: CompiledROM,
    moves_by_idx: dict[int, dict],
    items_by_idx: dict[int, dict],
    abilities_by_idx: dict[int, dict],
    species_by_key: dict[str, dict],
) -> dict[str, dict]:
    """Read all compiled trainers from gTrainers[DIFFICULTY_NORMAL] and gTrainerClasses."""
    tmap = rom.load_trainer_id_map()
    tclasses = rom.read_trainer_classes()
    natures = rom.read_natures()
    sp_enum = rom.enums.get("Species", {})
    sp_vals = rom.enum_values.get("Species", {})
    sp_id_to_guide_key = {sp_vals[f"SPECIES_{k}"]: k for k in species_by_key if f"SPECIES_{k}" in sp_vals}

    trainers: dict[str, dict] = {}
    for tid, tid_num in tmap.items():
        if tid in ("TRAINER_NONE", "TRAINERS_COUNT", "MAX_TRAINERS_COUNT") or tid_num <= 0:
            continue
        raw = rom.read_trainer(tid_num)
        if not raw or not raw["party"]:
            continue
        tc = tclasses.get(raw["class_id"], {"name": "PkMn Trainer", "money": 5})
        cls_name = nice_class(tc["name"])
        base_rate = tc["money"] if tc["money"] > 0 else 5

        party = []
        for pm in raw["party"]:
            sp_c = sp_enum.get(pm["species_id"], "")
            sp_key = sp_c.removeprefix("SPECIES_") if sp_c else f"SPECIES_{pm['species_id']}"
            sp_key = sp_id_to_guide_key.get(pm["species_id"], sp_key)
            sp_name = species_by_key.get(sp_key, {}).get("name")
            if not sp_name:
                # Non-regional species: read compiled speciesName straight from ROM
                sp_name = form_name(sp_key, rom.read_species_entry(pm["species_id"])["name"] or title_from_const(sp_key))

            held = items_by_idx[pm["held_item_id"]]["name"] if pm["held_item_id"] in items_by_idx else None
            ab_name = abilities_by_idx[pm["ability_id"]]["name"] if pm["ability_id"] in abilities_by_idx else None
            nat_name = natures.get(pm["nature_id"]) if pm["nature_id"] > 0 else None

            comp_sp = species_entry_cached(rom, pm["species_id"])
            move_ids = [m for m in pm["move_ids"] if m]
            default_moves = not move_ids
            if default_moves:
                # No moves set: the game gives the last four level-up moves learned at or below this level.
                for lv_, mv_ in comp_sp["level_up"]:
                    if lv_ == 0 or lv_ > pm["level"] or not mv_ or mv_ in move_ids:
                        continue
                    if len(move_ids) == 4:
                        move_ids.pop(0)
                    move_ids.append(mv_)
            mvs = []
            for mv_id in move_ids:
                mi = moves_by_idx.get(mv_id, {})
                mvs.append({
                    "id": mi.get("id", f"MOVE_{mv_id}"),
                    "name": mi.get("name", f"Move {mv_id}"),
                    "type": mi.get("type", "Normal"),
                    "category": mi.get("category", "Status"),
                    "power": mi.get("power"),
                })

            party.append({
                "species_key": sp_key,
                "species": sp_name,
                "level": pm["level"],
                "held_item": held,
                "ability": ab_name,
                "nature": nat_name,
                "ivs": format_ivs(pm["ivs"]),
                "evs": format_evs(pm["evs"]),
                "moves": mvs,
                "default_moves": default_moves,
                "types": type_names(comp_sp["types"]),
            })

        ace_lv = max((m["level"] for m in party), default=0)
        prize = 4 * base_rate * ace_lv * (2 if raw["is_double"] else 1)
        prize = prize * 6 // 5
        bag_items = [items_by_idx[i]["name"] for i in raw["item_ids"] if i in items_by_idx]

        trainers[tid] = {
            "id": tid,
            "pic": rom.enums.get("TrainerPicID", {}).get(raw.get("pic_id"), ""),
            "name": rival_name(pretty_gba_name(raw["name"]) or title_from_const(tid, "TRAINER_")),
            "class": cls_name,
            "is_double": raw["is_double"],
            "items": bag_items,
            "ai": [],
            "party": party,
            "ace_level": ace_lv,
            "prize_money": prize,
        }
    return trainers


def extract_frontier_brains_from_rom(
    rom: CompiledROM,
    moves_by_idx: dict[int, dict],
    items_by_idx: dict[int, dict],
    species_by_key: dict[str, dict],
) -> list[dict]:
    """Read all 7 Gauntlet Frontier Brains (Silver & Gold teams) directly from ROM."""
    fac_meta = [
        ("FRONTIER_FACILITY_TOWER", "Battle Tower"),
        ("FRONTIER_FACILITY_DOME", "Battle Dome"),
        ("FRONTIER_FACILITY_PALACE", "Battle Palace"),
        ("FRONTIER_FACILITY_ARENA", "Battle Arena"),
        ("FRONTIER_FACILITY_FACTORY", "Battle Factory"),
        ("FRONTIER_FACILITY_PIKE", "Battle Pike"),
        ("FRONTIER_FACILITY_PYRAMID", "Battle Pyramid"),
    ]
    tmap = rom.load_trainer_id_map()
    id_to_tid = {v: k for k, v in tmap.items() if k.startswith("TRAINER_")}
    tclasses = rom.read_trainer_classes()
    natures = rom.read_natures()
    sp_enum = rom.enums.get("Species", {})
    sp_vals = rom.enum_values.get("Species", {})
    sp_id_to_guide_key = {sp_vals[f"SPECIES_{k}"]: k for k in species_by_key if f"SPECIES_{k}" in sp_vals}

    fb_tids = rom.read_frontier_brain_info()
    fb_mons = rom.read_frontier_brains_mons()

    def build_team(raw_team: list[dict]) -> list[dict]:
        out = []
        for pm in raw_team:
            if pm["species_id"] == 0:
                continue
            sp_c = sp_enum.get(pm["species_id"], "")
            sp_key = sp_c.removeprefix("SPECIES_") if sp_c else f"SPECIES_{pm['species_id']}"
            sp_key = sp_id_to_guide_key.get(pm["species_id"], sp_key)
            sp_name = species_by_key.get(sp_key, {}).get("name")
            if not sp_name:
                sp_name = rom.read_species_entry(pm["species_id"])["name"] or title_from_const(sp_key)
                if sp_key == "NINETALES_ALOLA":
                    sp_name = "Ninetales (Alolan)"
            held = items_by_idx[pm["held_item_id"]]["name"] if pm["held_item_id"] in items_by_idx else None
            mvs = []
            for mv_id in pm["move_ids"]:
                mi = moves_by_idx.get(mv_id, {})
                mvs.append({
                    "id": mi.get("id", f"MOVE_{mv_id}"),
                    "name": mi.get("name", f"Move {mv_id}"),
                    "type": mi.get("type", "Normal"),
                    "category": mi.get("category", "Status"),
                    "power": mi.get("power"),
                })
            out.append({
                "species_key": sp_key,
                "species": sp_name,
                "level": 50,
                "held_item": held,
                "nature": natures.get(pm["nature_id"]),
                "ivs": f"{pm['fixed_iv']} all",
                "evs": format_evs(pm["evs"]),
                "moves": mvs,
                "types": type_names(species_entry_cached(rom, pm["species_id"])["types"]),
            })
        return out

    brains = []
    for idx, (fac_const, fac_name) in enumerate(fac_meta):
        tid_num = fb_tids[idx]
        tr = rom.read_trainer(tid_num)
        tc = tclasses.get(tr["class_id"], {"name": ""}) if tr else {"name": ""}
        silver_raw, gold_raw = fb_mons[idx]
        silver = build_team(silver_raw)
        gold = build_team(gold_raw)
        brains.append({
            "facility": fac_name,
            "facility_id": fac_const,
            "title": nice_class(tc["name"]),
            "name": rival_name(pretty_gba_name(tr["name"])) if tr else "",
            "trainer_id": id_to_tid.get(tid_num, f"TRAINER_{tid_num}"),
            "silver": silver,
            "gold": gold,
            "note": "",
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
                if mid == "MAP_MERIDIAN_CLAY_RIDGES_PIT_PONDS" and rod_key == "good_rod":
                    # Mirrors the native Pit Ponds Good Rod roll in wild_encounter.c.
                    sub_rates[-1] -= 5
                    sub_mons.append(all_mons[fishing_groups["super_rod"][-1]])
                    sub_rates.append(5)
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

def extract_all(
    engine: Path,
    rom_path: Path | None = None,
    elf_path: Path | None = None,
    out_sprites_dir: Path | None = None,
) -> tuple[dict, dict]:
    engine = engine.resolve()
    rom_file = (rom_path or (engine / "pokeemerald.gba")).resolve()
    elf_file = (elf_path or (engine / "pokeemerald.elf")).resolve()
    if not rom_file.exists():
        raise FileNotFoundError(f"Built ROM not found: {rom_file}")
    if not elf_file.exists():
        raise FileNotFoundError(f"Built ELF not found: {elf_file}")

    rom = CompiledROM(engine, rom_file, elf_file)
    avail_mod = load_availability_module()

    type_chart = extract_type_chart(rom)
    abilities, abilities_by_idx = extract_abilities(rom)
    moves, moves_by_idx = extract_moves(rom)
    items, items_by_idx = extract_items(rom)
    add_item_aliases(engine, items)
    species_list, species_by_key = extract_species(
        engine, rom, avail_mod, abilities_by_idx, moves_by_idx, items, out_sprites_dir
    )
    mapsec_names = extract_mapsec_names(engine)
    trades_data = extract_trades(engine, items)
    trainers = extract_trainers_from_rom(rom, moves_by_idx, items_by_idx, abilities_by_idx, species_by_key)
    # Trainer pictures and item icons, straight from the engine's graphics tables.
    item_icons: dict[str, str] = {}
    tm_icons: dict[str, str] = {}
    if out_sprites_dir is not None:
        assets = out_sprites_dir.parent
        pic_urls = export_trainer_pics(engine, {t["pic"] for t in trainers.values() if t["pic"]}, assets / "trainers")
        for t in trainers.values():
            t["sprite"] = pic_urls.get(t["pic"])
        item_icons = export_item_icons(engine, {c: v["name"] for c, v in items.items()}, assets / "items")
        tm_icons = export_tm_icons(engine, assets / "items")
    # VS Seeker rematch rows: base trainer -> _DOCK / _GLACIER / _CHAMPION tiers (src/vs_seeker.c).
    vs_txt = (engine / "src/vs_seeker.c").read_text()
    rematch_bases = set(re.findall(r"FOGHORN_REMATCH\(\s*(TRAINER_\w+)\s*\)", vs_txt))
    rematch_bases |= set(re.findall(r"\{\s*\{\s*(TRAINER_MERIDIAN_\w+?)\s*,\s*\1_DOCK\b", vs_txt))
    brains = extract_frontier_brains_from_rom(rom, moves_by_idx, items_by_idx, species_by_key)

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
        elif mname == "MeridianSignalTower4F":
            pretty = "Highmoor Signal Tower 4F"
        elif mname == "MeridianWindbreakMastYard":
            pretty = "Windbreak Mast Yard"
        elif mname == "MeridianWindbreakMastGallery":
            pretty = "Windbreak Mast Cable Gallery"
        elif mname == "MeridianWindbreakMastDeck":
            pretty = "Windbreak Mast Deck"
        elif mname == "MeridianStormStation1F":
            pretty = "Sleetfold Storm Station 1F"
        elif mname == "MeridianStormStation2F":
            pretty = "Sleetfold Storm Station 2F"
        elif mname == "MeridianSleetfoldHouse3":
            pretty = "Sleetfold Shepherd's House"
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
        elif mname == "MeridianVictoryRoadDepths":
            pretty = "Victory Road Depths"
        elif mname == "MeridianCloudbreakSummit":
            pretty = "Cloudbreak Summit"
        elif mname == "MeridianVictoryRoadUpper":
            pretty = "Victory Road Upper"
        elif mname == "MeridianLeagueLobby":
            pretty = "Meridian League Lobby"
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
        elif mname == "MeridianQuarryDeep":
            pretty = "Quarry Deep (Groudon)"
        elif mname == "MeridianTrenchHollow":
            pretty = "Trench Hollow (Kyogre)"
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
    services = []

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
    # Further passes for chained interiors (BellmouthStore2F, and the League rooms,
    # which run Lobby > Entry Hall > Mira > hall > Anvil > ... > Champion).
    changed = True
    while changed:
        changed = False
        for mname, info in raw_maps.items():
            if mname not in PROG_META and mname not in interior_parent and info["json"].get("map_type") == "MAP_TYPE_INDOOR":
                for w in info["json"].get("warp_events", []):
                    dm = id_to_map.get(w.get("dest_map", ""))
                    if dm and dm in interior_parent:
                        interior_parent[mname] = interior_parent[dm]
                        changed = True
                        break

    for mname, info in raw_maps.items():
        d = info["json"]
        txt = info["script"]
        parent = mname if mname in PROG_META else interior_parent.get(mname, mname)
        prog_idx, badge, act, is_spoiler = PROG_META.get(parent, (999, 8, "Other", False))

        # 1) Marts / Shops — discover mart symbols in map scripts, read compiled stock directly from ROM!
        for mm in re.finditer(r"mart(?:\s*\(\s*\w+\s*\))?\s+(\w+)\s*\{([^}]+)\}", txt, re.S):
            mart_sym = mm.group(1)
            raw_item_ids = rom.read_mart(mart_sym)
            stock = []
            for iid in raw_item_ids:
                it = items_by_idx.get(iid)
                if not it:
                    continue
                ic = it["id"]
                disp_name = it["name"]
                if ic.startswith(("ITEM_TM_", "ITEM_HM_")):
                    mv_id = "MOVE_" + ic.removeprefix("ITEM_TM_").removeprefix("ITEM_HM_")
                    mv_nm = moves.get(mv_id, {}).get("name")
                    if mv_nm:
                        disp_name = f"{it['name']} {mv_nm}"
                    tm_sources[ic] = {
                        "map": parent, "map_name": map_display_names.get(mname, mname),
                        "method": f"Shop (₽{it['price']:,})", "badge": badge,
                    }
                stock.append({
                    "id": ic,
                    "name": disp_name,
                    "price": it["price"],
                    "description": it["description"],
                })
            suffix = ""
            if mart_sym.endswith("TMStock"):
                suffix = " (TM Counter)"
            elif mart_sym.endswith("2"):
                suffix = " (Counter 2)"
            shop_name = "Coldrun Mart & Clinic" if mart_sym == "MeridianColdrunSupplyStock" else (map_display_names.get(mname, mname) + suffix)
            shops.append({
                "id": mart_sym,
                "map": mname,
                "parent_map": parent,
                "name": shop_name,
                "badge": badge,
                "act": act,
                "prog_idx": prog_idx,
                "spoiler": is_spoiler,
                "stock": stock,
            })

        # 1b) Services: move tutors, Day Care, Name Rater, Move Deleter (read from the map's own scripts)
        svc_where = {"map": mname, "parent_map": parent, "map_name": map_display_names.get(mname, mname),
                     "badge": badge, "spoiler": is_spoiler}
        tutor_moves = list(dict.fromkeys(re.findall(r"\bmove_tutor\s*\(\s*(MOVE_\w+)", txt)))
        if tutor_moves:
            names = [moves.get(m, {}).get("name", title_from_const(m, "MOVE_")) for m in tutor_moves]
            services.append({**svc_where, "kind": "Move Tutor", "moves": names,
                             "description": "Teaches " + ", ".join(names[:-1]) + (" or " if len(names) > 1 else "") + names[-1] + " to a Pokémon that can learn it."})
        obj_scripts = " ".join(o.get("script", "") for o in d.get("object_events", []))
        if "MoveDeleter" in obj_scripts:
            services.append({**svc_where, "kind": "Move Deleter",
                             "description": "Makes a Pokémon forget a move, including HMs."})
            services.append({**svc_where, "kind": "Move Relearner",
                             "description": "The Move Deleter's brother explains it: open a Pokémon's Summary and it can relearn any move it has outgrown. No NPC or fee needed."})
        if "DaycareWoman" in obj_scripts:
            services.append({**svc_where, "kind": "Day Care",
                             "description": "Leave up to two Pokémon to gain levels; a compatible pair can leave an Egg."})
        if "NameRater" in mname:
            services.append({**svc_where, "kind": "Name Rater",
                             "description": "Renames a Pokémon you caught yourself."})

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
        postgame_lab_rewards = {
            "ITEM_MERIDIAN_SURVEY_LOG", "ITEM_MEGA_RING",
            "ITEM_DELPHOXITE", "ITEM_GRENINJITE",
            "ITEM_TYRANITARITE", "ITEM_GARCHOMPITE", "ITEM_SALAMENCITE",
        }
        for m in re.finditer(r"\b(?:giveitem|additem)\s*\(\s*(ITEM_\w+)(?:\s*,\s*(\d+))?", txt):
            ic = m.group(1)
            q = int(m.group(2)) if m.group(2) else 1
            it = items.get(ic, {})
            item_badge = badge
            item_spoiler = is_spoiler
            if mname == "MeridianLab" and ic in postgame_lab_rewards:
                item_badge = 9
                item_spoiler = True
            entry = {
                "item": ic, "name": it.get("name", title_from_const(ic, "ITEM_")),
                "qty": q, "kind": "NPC Gift / Reward", "map": mname, "parent_map": parent,
                "map_name": map_display_names.get(mname, mname), "badge": item_badge, "spoiler": item_spoiler,
                "description": it.get("description", ""),
            }
            all_items_found.append(entry)
            if ic.startswith("ITEM_TM_") or ic.startswith("ITEM_HM_"):
                tm_sources[ic] = {"map": parent, "map_name": map_display_names.get(mname, mname), "method": "NPC / Gym Reward", "badge": item_badge}

        # 3b) Held items on gift Pokémon (e.g., Floettite held by Eternal Flower Floette)
        for m in re.finditer(r"\bgivemon\s*\([^)\n]*\bitem\s*=\s*(ITEM_\w+)", txt):
            ic = m.group(1)
            it = items.get(ic, {})
            all_items_found.append({
                "item": ic, "name": it.get("name", title_from_const(ic, "ITEM_")),
                "qty": 1, "kind": "Held by Gift Pokémon", "map": mname, "parent_map": parent,
                "map_name": map_display_names.get(mname, mname), "badge": badge, "spoiler": is_spoiler,
                "description": it.get("description", ""),
            })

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
                tr["badge"] = max(badge, TRADE_BADGE_GATES.get(mname, 0))
                tr["receive_name"] = species_by_key.get(tr["receive_species"], {}).get("name", title_from_const(tr["receive_species"]))
                tr["request_name"] = species_by_key.get(tr["request_species"], {}).get("name", title_from_const(tr["request_species"]))
                trade_entries.append(tr)
                if tr["receive_species"] in species_by_key:
                    species_by_key[tr["receive_species"]]["locations"].append({
                        "map": parent, "map_name": map_display_names.get(mname, mname),
                        "method": f"In-Game Trade (for {tr['request_name']})", "time": "Any",
                        "min_level": 0, "max_level": 0, "rate": 100,
                    })
        if "MeridianTradeChartard" in txt:
            ch_tr = {
                "id": "MERIDIAN_TRADE_CHARTARD",
                "nickname": "Chartard",
                "receive_species": "CHARMANDER",
                "receive_name": "Shiny Charmander",
                "request_species": "",
                "request_name": "Any Pokémon",
                "ot_name": "Cottage Trainer",
                "held_item": "ITEM_NONE",
                "held_item_name": "",
                "map": mname,
                "parent_map": parent,
                "map_name": map_display_names.get(mname, mname),
                "badge": badge,
            }
            trade_entries.append(ch_tr)
            if "CHARMANDER" in species_by_key:
                species_by_key["CHARMANDER"]["locations"].append({
                    "map": parent, "map_name": map_display_names.get(mname, mname),
                    "method": "In-Game Trade (shiny Chartard, for any Pokémon)", "time": "Any",
                    "min_level": 5, "max_level": 0, "rate": 100,
                })

        # 6) Trainers in this map (including both foes of setmultitrainerbattle)
        seen_t = set()
        found_tids = [tm.group(1) for tm in re.finditer(r"trainerbattle(?:_single|_double|_no_intro|_rematch|_rematch_double|_earlyrival)?\s*\(\s*(TRAINER_\w+)", txt)]
        partner_of = {}
        for mm in re.finditer(r"setmultitrainerbattle\s*\(\s*(TRAINER_\w+)\s*,\s*[^,]+\s*,\s*(TRAINER_\w+)", txt):
            found_tids.extend([mm.group(1), mm.group(2)])
            partner_of[mm.group(1)], partner_of[mm.group(2)] = mm.group(2), mm.group(1)
        # Where each trainer stands: the object whose script starts their battle (for map pins and sight lines).
        label_body = {sm.group(1): sm.group(2) for sm in re.finditer(
            r"(?ms)^script(?:\(\w+\))?\s+(\w+)\s*\{(.*?)(?=^(?:script|text|movement|mart|mapscripts)\b|\Z)", txt)}

        def battles(label, depth=0, seen=None):
            # Every trainer battle an object's script can start, following call/goto into helper scripts.
            seen = set() if seen is None else seen
            if label in seen:
                return []
            seen.add(label)
            body = label_body.get(label, "")
            out = [m.group(1) for m in re.finditer(r"(?:trainerbattle\w*|setmultitrainerbattle)\s*\(\s*(TRAINER_\w+)", body)]
            out += [m.group(1) for m in re.finditer(r"setmultitrainerbattle\s*\(\s*TRAINER_\w+\s*,\s*[^,]+\s*,\s*(TRAINER_\w+)", body)]
            if depth < 3:
                for cm in re.finditer(r"\b(?:call|goto)(?:_if\w*)?\s*\(\s*(?:[^()]*\(\s*[^()]*\)\s*,\s*)?(\w+)\s*\)", body):
                    out += battles(cm.group(1), depth + 1, seen)
            return out

        def first_battle(label):
            # Pin an object only when its script leads to one trainer (or one two-on-one pair), not a menu host.
            found = list(dict.fromkeys(battles(label)))
            if len(found) == 1 or (len(found) == 2 and re.search(
                    r"setmultitrainerbattle\s*\(\s*" + found[0] + r"\s*,\s*[^,]+\s*,\s*" + found[1], txt)):
                return found[0]
            return None

        label_tid = {lb: tid for lb in label_body if (tid := first_battle(lb))}
        tid_pos = {}
        for o in d.get("object_events", []) or []:
            ltid = label_tid.get(o.get("script", ""))
            if ltid and "x" in o and ltid not in tid_pos:
                try:
                    sight = int(str(o.get("trainer_sight_or_berry_tree_id", "0")), 0)
                except ValueError:
                    sight = 0
                tid_pos[ltid] = {"x": o["x"], "y": o["y"], "sight": sight,
                                 "move": o.get("movement_type", "").removeprefix("MOVEMENT_TYPE_"),
                                 "trainer": o.get("trainer_type", "") == "TRAINER_TYPE_NORMAL"}
        for tid in found_tids:
            if tid in seen_t or tid not in trainers:
                continue
            seen_t.add(tid)
            tinfo = dict(trainers[tid])
            if tid in tid_pos:
                tinfo["pos"] = tid_pos[tid]
            if tid in partner_of and partner_of[tid] in trainers:
                pt = trainers[partner_of[tid]]
                tinfo["partner"] = f"{pt['class']} {pt['name']}"
            if tid in rematch_bases:
                tinfo["rematches"] = [
                    {"label": label, "badge": tier_badge, "spoiler": tier_badge >= 9,
                     "party": trainers[tid + suffix]["party"], "ace_level": trainers[tid + suffix]["ace_level"]}
                    for suffix, label, tier_badge in REMATCH_TIERS if tid + suffix in trainers
                ]
            is_postgame = (badge >= 9 or act == "Postgame" or mname == "MeridianGullsRestRematchHall"
                           or "_REMNANT_" in tid or "_RIG_" in tid)
            tinfo["map"] = mname
            tinfo["parent_map"] = parent
            tinfo["map_name"] = map_display_names.get(mname, mname)
            tinfo["badge"] = 9 if is_postgame else badge
            tinfo["postgame"] = is_postgame
            tinfo["spoiler"] = (is_spoiler or is_postgame or mname.startswith("MeridianLeague"))
            map_trainers[parent].append(tinfo)
            trainer_to_map[tid] = parent

        # 7) Daily events (Meridian-specific and standard daily flags like the Lottery)
        for dm in re.findall(r"\b(FLAG_(?:MERIDIAN_)?DAILY_\w+)\b", txt):
            if not any(de["flag"] == dm for de in daily_events):
                title = {
                    "FLAG_MERIDIAN_DAILY_NURSERY_BERRY": "Nursery Berry",
                    "FLAG_MERIDIAN_DAILY_OUTBREAK_REPORTED": "Mass Outbreak Forecast",
                    "FLAG_DAILY_PICKED_LOTO_TICKET": "Daily Pokémon Lottery",
                }.get(dm, title_from_const(dm, "FLAG_MERIDIAN_DAILY_"))
                desc = {
                    "FLAG_MERIDIAN_DAILY_NURSERY_BERRY": "Receive a free daily Berry from the South Bank Nursery Keeper.",
                    "FLAG_MERIDIAN_DAILY_OUTBREAK_REPORTED": "Check the daily wild Pokémon mass outbreak forecast.",
                    "FLAG_DAILY_PICKED_LOTO_TICKET": "Draw a free daily Trainer ID Lottery ticket at the Crown Landing Market counter.",
                }.get(dm, f"Daily event ({title}).")
                daily_events.append({
                    "flag": dm,
                    "title": title,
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
                for m in t["party"] + [m for r in t.get("rematches", []) for m in r.get("party", [])]:
                    referenced.add(m["species_key"])
        for sp_k in sorted(referenced):
            if sp_k not in species_by_key:
                url = export_species_sprite(engine, sp_k, None, out_sprites_dir)
                if url:
                    extra_sprites[sp_k] = url

    # Trainer-only species (not in the regional dex) get a short page: types, stats, abilities, who uses them.
    extra_species = {}
    sp_vals_x = rom.enum_values.get("Species", {})
    used_by: dict[str, list] = {}
    for tlist in map_trainers.values():
        for t_ in tlist:
            # Rematch tiers can bring species the first battle doesn't (Wailmer -> Wailord).
            for m in t_["party"] + [m for r in t_.get("rematches", []) for m in r.get("party", [])]:
                if m["species_key"] in species_by_key:
                    continue
                lst = used_by.setdefault(m["species_key"], [])
                if not any(u["id"] == t_["id"] for u in lst):
                    lst.append({"id": t_["id"], "name": t_["name"], "class": t_["class"], "map": t_.get("parent_map") or t_.get("map", ""),
                                "map_name": t_.get("map_name", ""), "level": m["level"], "badge": t_.get("badge", 0),
                                "postgame": bool(t_.get("postgame")), "spoiler": bool(t_.get("spoiler"))})
    for sp_k, users in sorted(used_by.items()):
        sp_id = sp_vals_x.get(f"SPECIES_{sp_k}")
        if sp_id is None:
            continue
        comp = species_entry_cached(rom, sp_id)
        abil = []
        for slot_i, ab_idx in enumerate(comp["abilities"]):
            ab = abilities_by_idx.get(ab_idx) if ab_idx else None
            if ab and not any(x["id"] == ab["id"] for x in abil):
                abil.append({"id": ab["id"], "name": ab["name"], "hidden": slot_i == 2})
        st = comp["stats"]
        extra_species[sp_k] = {
            "key": sp_k, "name": form_name(sp_k, comp["name"] or title_from_const(sp_k)), "types": type_names(comp["types"]),
            "abilities": abil, "stats": st, "bst": sum(st.values()), "used_by": users, "get": [], "brains": [],
        }

    # Filter each species' displayed TM list to TMs/HMs actually placed in Meridian,
    # and build the full placed TMs & HMs table with compiled move stats & teachable compatibility.
    placed_tm_items = set(tm_sources.keys())
    for base, form in {**avail_mod.FORM_ONLY, "NINETALES": "NINETALES_ALOLA", "SANDSLASH": "SANDSLASH_ALOLA",
                       "DARMANITAN": "DARMANITAN_GALAR_STANDARD"}.items():
        if base in species_by_key and form in species_by_key:
            species_by_key[base]["tms"] = species_by_key[form]["tms"]
    for s in species_list:
        s["tms"] = [t for t in s["tms"] if t["item"] in placed_tm_items]

    tms_list = []
    for ic, src in sorted(tm_sources.items(), key=lambda x: (0 if x[0].startswith("ITEM_TM_") else 1, items.get(x[0], {}).get("name", x[0]))):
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
            "power": mi.get("power"),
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
        {"species_key": "TURTWIG", "method": "Starter choice in Larch's Lab (Lv. 5; choose Overgrow or Shell Armor)", "map": "MeridianBreakwater", "map_name": "Seabell Town (Larch's Lab)", "badge": 0, "spoiler": False},
        {"species_key": "FENNEKIN", "method": "Starter choice in Larch's Lab (Lv. 5; choose Blaze or Magician)", "map": "MeridianBreakwater", "map_name": "Seabell Town (Larch's Lab)", "badge": 0, "spoiler": False},
        {"species_key": "FROAKIE", "method": "Starter choice in Larch's Lab (Lv. 5; choose Torrent or Protean; Protean -> Battle Bond Greninja)", "map": "MeridianBreakwater", "map_name": "Seabell Town (Larch's Lab)", "badge": 0, "spoiler": False},
        {"species_key": "LAPRAS", "method": "Gift at Crown Landing Ferry Office", "map": "MeridianCrownLanding", "map_name": "Crown Landing (Ferry Office)", "badge": 8, "spoiler": False},
        {"species_key": "DITTO", "method": "Gift from the Day Care Keeper outside, after the Hall of Fame (when no Egg is waiting)", "map": "MeridianClayturn", "map_name": "Clayturn (Day Care)", "badge": 9, "spoiler": True},
    ]
    for mname, (stage, label, sps) in avail_mod.PHASE7_GIFTS.items():
        parent = interior_parent.get(mname, mname)
        for sp_k in sps:
            gifts_list.append({
                "species_key": sp_k,
                "method": avail_mod.PHASE7_GIFT_LABELS.get(sp_k, label),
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
    # The Old Pair and the Manaphy Egg (postgame)
    gifts_list += [
        {"species_key": "KYOGRE", "method": "Postgame encounter in Trench Hollow, the cave mouth in Hush Trench (Lv. 80; returns until caught; leaves Blue Orb after capture)",
         "map": "MeridianTrenchHollow", "map_name": "Trench Hollow (Kyogre)", "badge": 9, "spoiler": True},
        {"species_key": "GROUDON", "method": "Postgame encounter in Quarry Deep, the cavern on Old Quarry Road (Lv. 80; returns until caught; leaves Red Orb after capture)",
         "map": "MeridianQuarryDeep", "map_name": "Quarry Deep (Groudon)", "badge": 9, "spoiler": True},
        {"species_key": "MANAPHY", "method": "Manaphy Egg on the Farwater Shoals (keep a party slot open)",
         "map": "MeridianRoute17FarwaterShoals", "map_name": "Farwater Shoals", "badge": 9, "spoiler": True},
    ]
    # Rayquaza (Cloudbreak Summit, up the stairs from the Headland Ledge terrace)
    gifts_list.append({
        "species_key": "RAYQUAZA",
        "method": "Optional encounter on Cloudbreak Summit, up the stairs from the Headland Ledge terrace (Lv. 65 pre-League; returns Lv. 80 post-HoF)",
        "map": "MeridianCloudbreakSummit",
        "map_name": "Cloudbreak Summit",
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
            # A postgame copy of a gift (e.g. the Reedcross leftovers) doesn't hide a species the story already offers.
            pre_postgame_gift = any(not other["spoiler"] for other in gifts_list if other["species_key"] == sp_k)
            if g["spoiler"] and not pre_postgame_gift and not any(l["method"] in ("Grass / Cave", "Surf", "Old Rod", "Good Rod", "Super Rod") for l in species_by_key[sp_k]["locations"]):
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
                    # Drop Emerald-only routes (e.g. "level up in New Mauville (unavailable here)") when another way exists.
                    clauses = [c for c in how.split(" / ") if "(unavailable here)" not in c]
                    if clauses:
                        how = " / ".join(clauses)
                    sp_e["availability"] = {"stage": earliest, "how": how}
                    # Judge only the earliest route: "1 badge · Choose Torchic · Hall of Fame otherwise" is not a spoiler.
                    first_route = earliest.split("\u00b7")[0]
                    if "Hall of Fame" in first_route or "Postgame" in first_route:
                        sp_e["spoiler"] = True
    except Exception as exc:
        print(f"Warning: availability report integration skipped: {exc}", file=sys.stderr)

    # Dex entries Meridian only has as a regional form: the dex page shows that form's data.
    form_shown = {**avail_mod.FORM_ONLY, "NINETALES": "NINETALES_ALOLA", "SANDSLASH": "SANDSLASH_ALOLA",
                  "DARMANITAN": "DARMANITAN_GALAR_STANDARD"}
    for base, form in form_shown.items():
        b, f = species_by_key.get(base), species_by_key.get(form)
        if not b or not f or b["is_form"]:
            continue
        for field in ("name", "types", "abilities", "stats", "bst", "catch_rate", "wild_held", "exp_yield",
                      "growth_rate", "egg_groups", "category", "description", "evolutions", "evolves_from",
                      "level_up", "tms", "sprite", "locations"):
            b[field] = f[field]
        label = f["name"].split("(")[-1].rstrip(")")
        b["ability_note"] = " ".join(x for x in (f.get("ability_note"), f"Meridian has only the {label} form.") if x)

    # Categorize Bosses (Gyms 1-8 — extracted directly from each Gym's scripts.pory!)
    gym_prep_tips = {
        "MeridianSaltwickGym": (
            "Water, Grass, and Fighting answers carry this fight: Turtwig or Froakie, plus Route 2 Marill, "
            "Tympole, Wooper, or Shroomish, and Tidepool Cave Shellos or Makuhita. Grab the free Oran Berries "
            "in Tidepool Cave or Saltbloom's Brine House before challenging."
        ),
        "MeridianReedbudGym": (
            "Bring Flying, Bug, Poison, or Fire coverage: Fennekin, Route 1/2 Wingull or Taillow, "
            "Tidetop Trail Starly, Fletchling, or Venipede, or Tidepool Cave Zubat. TM39 Rock Tomb from Gemma "
            "also gives non-Flying teammates solid neutral pressure."
        ),
        "MeridianCinderGym": (
            "Lead Shellos (Tidepool Cave) or Tympole (Route 2 / Reedcross / Sedge Flats) holding an Oran Berry "
            "(Tidepool Cave). Teach Shellos TM39 Rock Tomb (from Gemma) so it can hit Carkol without triggering "
            "Steam Engine while keeping Water Pulse and Recover, or teach Makuhita TM28 Dig (Tidetop Trail) "
            "alongside Force Palm. Avoid sending Grass types into Growlithe or Flying types into Carkol's Rock move."
        ),
        "MeridianBellmouthGym": (
            "Fighting moves break this whole Normal lineup: Makuhita (Kiln Road Lv. 23 to 25 or Tidepool Cave, "
            "with Force Palm, Fake Out, Rock Tomb, and Knock Off) hits Dunsparce, Linoone, Stantler, and Loudred "
            "hard. Loudred holds an Oran Berry and its Soundproof blocks sound moves, so keep a second hitter "
            "ready, like Geodude with Rock Tomb holding Lantern Tunnel's Hard Stone (Geodude lives in Tidepool Cave "
            "and Lantern Tunnel)."
        ),
        "MeridianWrackfordGym": (
            "Electric and Grass attackers shine here: wild Electrike on Foghorn Walk (Lv. 25 to 28), "
            "Shroomish/Breloom or Lombre from Foghorn Walk, Lotad from Reedcross, Grotle/Torterra, and TM09 Bullet Seed "
            "from Isla. Grab the Magnet on Foghorn Walk to boost Electric STAB."
        ),
        "MeridianCopperholdGym": (
            "Ground types shut down most of Halda's Electric team: Sandile, Mudbray, or Drilbur from Wrackyard or "
            "Kiln Road, plus Torterra, Gastrodon, or Palpitoad. Watch Lanturn: it is part Water, its Bubble Beam hits "
            "Ground types hard, and Volt Absorb heals it from Electric moves, so hit it with Grass moves (Torterra, "
            "or TM09 Bullet Seed from Isla). Use TM28 Dig (Tidetop Trail) if a teammate needs Ground coverage."
        ),
        "MeridianHighmoorGym": (
            "Lead a wild Copperline Manectric (Lv. 35 to 38), or an Electrike from Foghorn Walk you have evolved, "
            "taught TM24 Thunderbolt (Copperhold Relay HQ B1F) and holding the Magnet from Foghorn Walk. "
            "Fast STAB Thunderbolt cleanly handles Pelipper and the rest of the Flying roster. Back it up with "
            "TM39 Rock Tomb on Torterra or Gastrodon, or TM34 Shock Wave (from Halda) on Delphox. Corviknight is "
            "part Steel, so Rock moves only do normal damage to it: use Electric or Fire there."
        ),
        "MeridianColdrunGym": (
            "Lead Hariyama (evolve a Makuhita from Tidepool Cave or Kiln Road) into "
            "Abomasnow, and save Magneton (Magnemite from Wrackyard / Copperline) for Walrein. Avoid hard-switching "
            "Magneton into Abomasnow or Hariyama into Walrein's Surf. Bring Hariyama back on a free switch and "
            "plan around Walrein's Sitrus Berry. Vanilluxe knows Mirror Coat, so hit it with physical moves like "
            "Hariyama's Fighting attacks."
        ),
    }
    gym_leaders_spec = [
        ("Badge 1: Shoal Badge", "Rock", "MeridianSaltwick", "MeridianSaltwickGym", "TM39 Rock Tomb"),
        ("Badge 2: Reed Badge", "Grass", "MeridianReedbud", "MeridianReedbudGym", "TM09 Bullet Seed"),
        ("Badge 3: Kiln Badge", "Fire", "MeridianCinderQuay", "MeridianCinderGym", "TM50 Overheat"),
        ("Badge 4: Signal Badge", "Normal", "MeridianBellmouth", "MeridianBellmouthGym", "TM05 Roar"),
        ("Badge 5: Dock Badge", "Water", "MeridianWrackford", "MeridianWrackfordGym", "TM03 Water Pulse and HM03 Surf"),
        ("Badge 6: Copper Badge", "Electric", "MeridianCopperhold", "MeridianCopperholdGym", "TM34 Shock Wave"),
        ("Badge 7: Summit Badge", "Flying", "MeridianHighmoor", "MeridianHighmoorGym", "TM40 Aerial Ace"),
        ("Badge 8: Glacier Badge", "Ice", "MeridianColdrun", "MeridianColdrunGym", "TM13 Ice Beam"),
    ]
    gym_bosses = []
    for badge_label, spec_type, town_map, gm, reward in gym_leaders_spec:
        # Every floor of the Gym counts (Wrackford's Leader is in the Arena, Cinder and Coldrun have a B1F).
        stxt = "\n".join(raw_maps[m]["script"] for m in raw_maps if m == gm or (m.startswith(gm) and m[len(gm):] in ("Arena", "B1F")))
        tids = [t for t in re.findall(r"trainerbattle\w*\(\s*(TRAINER_\w+)", stxt) if t in trainers]
        # Leader is the highest-ace trainer in the Gym (preferring LEADER class on ties)
        leader_tid = max(tids, key=lambda t: (trainers[t]["ace_level"], "leader" in trainers[t]["class"].lower())) if tids else None
        if leader_tid and leader_tid in trainers:
            prep_tip = gym_prep_tips.get(gm, "")
            if prep_tip:
                trainers[leader_tid]["prep_tip"] = prep_tip
            entry = dict(trainers[leader_tid])
            entry.update({
                "badge_label": badge_label, "specialty": spec_type, "reward": reward,
                "map": town_map, "map_name": map_display_names.get(town_map, town_map), "spoiler": False,
                "prep_tip": prep_tip,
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

    # Story Bosses (Rusk, Chief, Vane, Merrit, Sluice/Relay/Remnant leaders)
    story_bosses = []
    for tid, t in trainers.items():
        if any(k in tid for k in ("_VANE", "_RUSK", "_RIG_CHIEF", "PUMP_MERRIT", "BARGE_", "SLUICE_", "RELAY_HQ_RUSK", "REMNANT_", "_BRIGID_")) and tid not in {r["id"] for r in rival_bosses}:
            m = trainer_to_map.get(tid, "")
            if not m:
                continue
            entry = dict(t)
            is_postgame = ("REMNANT" in tid or "_RIG_" in tid)
            entry["map"] = m
            entry["map_name"] = map_display_names.get(m, m)
            entry["badge"] = 9 if is_postgame else PROG_META.get(m, (999, 8, "Other", False))[1]
            entry["postgame"] = is_postgame
            entry["spoiler"] = ("VANE" in tid or is_postgame)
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
            entry.update({"map": "MeridianGullsRestHarbor", "map_name": "Gull's Rest Rematch Hall", "badge": 9, "postgame": True, "spoiler": True})
            rematch_bosses.append(entry)

    # Pin item balls to their map tiles so the guide can mark them on the map picture.
    for mname, raw in raw_maps.items():
        for obj in raw["json"].get("object_events", []) or []:
            if obj.get("graphics_id") != "OBJ_EVENT_GFX_ITEM_BALL" or not obj.get("script"):
                continue
            blk = re.search(r"script\s+" + re.escape(obj["script"]) + r"\s*\{(.*?)\n\}", raw["script"], re.S)
            im = blk and re.search(r"\b(?:finditem|giveitem)\s*\(\s*(ITEM_\w+)", blk.group(1))
            if not im:
                continue
            entry = next((it for it in all_items_found if it["map"] == mname and it["item"] == im.group(1)
                          and "coords" not in it and it["kind"] in ("Visible Pickup", "NPC Gift / Reward")), None)
            if entry:
                entry["coords"] = [obj["x"], obj["y"]]
                entry["kind"] = "Visible Pickup"
    layout_sizes = {l["id"]: (l["width"], l["height"]) for l in json.loads((engine / "data/layouts/layouts.json").read_text())["layouts"] if "width" in l}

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

        prev_stop = None
        prev_idx = next((j for j in range(idx - 1, -1, -1) if MAIN_PROGRESSION_ORDER[j][0] in raw_maps), None)
        if prev_idx is not None:
            pm_id = MAIN_PROGRESSION_ORDER[prev_idx][0]
            prev_stop = {"map": pm_id, "name": map_display_names.get(pm_id, pm_id)}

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
            "prev_stop": prev_stop,
            "map_size": layout_sizes.get(d.get("layout")),
            "stuck": [{"title": h["title"], "goal": h.get("goal", ""), "words": h.get("words", []), "steps": h["steps"], "spoiler": bool(h.get("spoiler")), "image": f"assets/puzzles/{h['image']}.png" if h.get("image") else ""} for h in STUCK_STEPS.get(mname, [])],
            "places": build_places(mname, raw_maps, id_to_map, PROG_META, map_display_names, shops, trade_entries, all_items_found, gym_bosses),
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
        level_curve.append({"label": gb["name"], "category": "Gym Leader", "level": gb["ace_level"], "spoiler": False, "badge": len([x for x in level_curve if x["category"] == "Gym Leader"])})
    for rb in rival_bosses:
        if any(k in rb["id"] for k in ("TERN", "REMATCH", "CROWN", "SUMMIT")):
            level_curve.append({"label": f"Rival ({rb['map_name']})", "category": "Rival", "level": rb["ace_level"], "spoiler": rb["spoiler"], "map": rb.get("parent_map") or rb.get("map", "")})
    for sb in story_bosses:
        if "VANE" in sb["id"] or "RELAY_HQ_RUSK" in sb["id"] or "_BRIGID_" in sb["id"]:
            level_curve.append({"label": f"{sb['name']} ({sb['map_name']})" if "_BRIGID_" in sb["id"] else sb["name"], "category": "Story Boss", "level": sb["ace_level"], "spoiler": sb["spoiler"], "map": sb.get("parent_map") or sb.get("map", "")})
    for lb in league_bosses:
        level_curve.append({"label": lb["name"], "category": lb["role"], "level": lb["ace_level"], "spoiler": True})
    for rh in rematch_bosses:
        if rh["id"] in ("TRAINER_MERIDIAN_HALL_GEMMA", "TRAINER_MERIDIAN_HALL_IONA"):
            level_curve.append({"label": f"{rh['name']} (Rematch)", "category": "Postgame", "level": rh["ace_level"], "spoiler": True})
    level_curve.sort(key=lambda x: x["level"])

    def parse_steps(body: str) -> dict:
        """Split a chapter into its intro and numbered steps.

        A step is "1. **Goal.** optional text", followed by indented lines: plain text,
        "Get: a, b" (what you pick up) or "Battle: ID" (a boss, by trainer ID)."""
        lines = body.split("\n")
        first = next((i for i, ln in enumerate(lines) if re.match(r"^\d+\.\s", ln)), None)
        if first is None:
            return {}
        last = first
        steps = []
        for i in range(first, len(lines)):
            ln = lines[i]
            m = re.match(r"^\d+\.\s+(.*)$", ln)
            if m:
                gm = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", m.group(1))
                goal, rest = (gm.group(1), gm.group(2)) if gm else (m.group(1), "")
                optional = goal.lower().startswith("optional:")
                if optional:
                    goal = goal.split(":", 1)[1].strip()
                    goal = goal[:1].upper() + goal[1:]
                steps.append({"goal": goal, "text": [rest] if rest else [], "get": [], "battle": [], "optional": optional})
                last = i
            elif steps and re.match(r"^\s{2,}\S", ln):
                t = ln.strip()
                if t.startswith("Get:"):
                    steps[-1]["get"] += [g.strip() for g in t[4:].split(",") if g.strip()]
                elif t.startswith("Battle:"):
                    steps[-1]["battle"] += [b.strip() for b in t[7:].split(",") if b.strip()]
                else:
                    steps[-1]["text"].append(t)
                last = i
            elif ln.strip():
                break
        for st in steps:
            st["text"] = " ".join(st["text"])
        intro = "\n".join(lines[:first]).strip()
        outro = "\n".join(lines[last + 1:]).strip()
        return {"intro": intro, "steps": steps, "outro": outro}

    def parse_markdown_sections(md_path: Path) -> list[dict]:
        sections = []
        if not md_path.exists():
            return sections
        txt = md_path.read_text()
        parts = re.split(r"(?m)^##\s+(.+)$", txt)
        for title, body in zip(parts[1::2], parts[2::2]):
            stripped = body.lstrip()
            flags = set()
            while (m_fl := re.match(r"^<!--\s*(spoiler|tip)\s*-->\s*", stripped, flags=re.IGNORECASE)):
                flags.add(m_fl.group(1).lower())
                stripped = stripped[m_fl.end():]
            clean_body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", stripped.strip())
            sections.append({
                "title": title.strip(),
                "body": clean_body,
                "spoiler": "spoiler" in flags,
                "tip": "tip" in flags,
                **parse_steps(clean_body),
            })
        return sections

    # Walkthrough & Meridian-vs-Emerald sections (parsed from docs/*.md; sections
    # beginning with `<!-- spoiler -->` stay hidden until the spoiler toggle is on)
    walkthrough_sections = parse_markdown_sections(ROOT / "docs/WALKTHROUGH.md")
    emerald_differences_sections = parse_markdown_sections(ROOT / "docs/EMERALD_DIFFERENCES.md")

    # Every Pokémon the guide links to gets a page. Species outside the regional dex that come
    # from gifts, trades or the Frontier Brains join the trainer-only ones above.
    def _extra_entry(sp_k):
        sp_id = sp_vals_x.get(f"SPECIES_{sp_k}")
        if sp_id is None:
            return None
        comp = species_entry_cached(rom, sp_id)
        abil = []
        for slot_i, ab_idx in enumerate(comp["abilities"]):
            ab = abilities_by_idx.get(ab_idx) if ab_idx else None
            if ab and not any(x["id"] == ab["id"] for x in abil):
                abil.append({"id": ab["id"], "name": ab["name"], "hidden": slot_i == 2})
        st = comp["stats"]
        return {"key": sp_k, "name": form_name(sp_k, comp["name"] or title_from_const(sp_k)), "types": type_names(comp["types"]),
                "abilities": abil, "stats": st, "bst": sum(st.values()), "used_by": [], "get": [], "brains": []}

    def _need(sp_k):
        if not sp_k or sp_k in species_by_key:
            return None
        if sp_k not in extra_species:
            e = _extra_entry(sp_k)
            if e is None:
                return None
            extra_species[sp_k] = e
            if out_sprites_dir is not None and sp_k not in extra_sprites:
                url = export_species_sprite(engine, sp_k, None, out_sprites_dir)
                if url:
                    extra_sprites[sp_k] = url
        x = extra_species[sp_k]
        x.setdefault("get", [])
        x.setdefault("brains", [])
        return x

    for g_ in gifts_list:
        x = _need(g_["species_key"])
        if x is not None:
            x["get"].append({"map": g_.get("parent_map") or g_["map"], "map_name": g_["map_name"], "method": g_["method"],
                             "badge": g_["badge"], "spoiler": bool(g_.get("spoiler"))})
    for tr_ in trade_entries:
        x = _need(tr_.get("receive_species"))
        if x is not None:
            x["get"].append({"map": tr_.get("parent_map") or tr_["map"], "map_name": tr_["map_name"],
                             "method": f"In-game trade for {tr_.get('request_name') or 'any Pokémon'}",
                             "badge": tr_["badge"], "spoiler": bool(tr_.get("spoiler"))})
    for b_ in brains:
        for m in b_["silver"] + b_["gold"]:
            x = _need(m["species_key"])
            if x is not None:
                who = f"{b_['title']} {b_['name']} ({b_['facility']})"
                if who not in x["brains"]:
                    x["brains"].append(who)

    # Git commit SHA of repo (read-only metadata)
    git_sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, capture_output=True).stdout.strip()

    # Sprites for extra species are exported above, so resolve card art last.
    for section in emerald_differences_sections:
        section["blocks"] = parse_cards(section["body"])
        for card in (b for b in section["blocks"] if b["kind"] == "card"):
            card["art_url"] = difference_art_url(card.pop("art"), engine, out_sprites_dir)
    data = {
        "meta": {
            "title": "Pokémon Meridian — Player's Guide",
            "git_sha": git_sha,
            "rom_sha256": rom.rom_sha256,
            "rom_sha256_short": rom.rom_sha256[:12],
            "elf_sha256": rom.elf_sha256,
            "regional_dex_count": sum(1 for s in species_list if not s["is_form"]),
            "total_maps": len(raw_maps),
            "guide_locations": len(locations),
            "total_trainers": sum(len(v) for v in map_trainers.values()),
            "total_shops": len(shops),
            "total_tms": len(tms_list),
            "placed_tms": sum(1 for t in tms_list if t["item"].startswith("ITEM_TM_")),
            "placed_hms": sum(1 for t in tms_list if t["item"].startswith("ITEM_HM_")),
            "total_hidden_items": sum(1 for i in all_items_found if i["kind"] == "Hidden Item"),
        },
        "type_chart": type_chart,
        "abilities": abilities,
        "species": species_list,
        "extra_sprites": extra_sprites,
        "item_icons": item_icons,
        "tm_icons": tm_icons,
        "extra_species": extra_species,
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
        "services": sorted(services, key=lambda x: (x["badge"], x["map_name"], x["kind"])),
        "level_curve": level_curve,
        "walkthrough": walkthrough_sections,
        "emerald_differences": emerald_differences_sections,
    }
    audit = {
        "moves": moves,
        "items": items,
        "abilities": abilities,
    }
    return data, audit

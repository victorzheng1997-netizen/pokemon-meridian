"""Render the validated Meridian roster against the pinned engine's evolution data."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from itertools import product
import json
import os
from pathlib import Path
import re
import shutil
import subprocess


LEGACY_STARTERS = ("MUDKIP",)
HALL_OF_FAME_STAGE = 9
CROWN_FERRY_OFFICE = "MeridianCrownLandingFerryOffice"
CROWN_FERRY_CLERK = "MeridianCrownLandingFerryOffice_Clerk"
SURVEY_SOURCES = {
    "MeridianColdrunPass": ("Coldrun Pass", (("Articuno", 60, "outlet falls gauge"),)),
    "MeridianCopperline": ("Copperline", (("Zapdos", 60, "lookout gauge"),)),
    "MeridianKilnRoad": ("Kiln Road", (("Moltres", 60, "kiln gauge"), ("Entei", 60, "after the Moltres sighting"))),
    "MeridianFoghornWalk": ("Foghorn Walk", (("Raikou", 60, "fog signal gauge"),)),
    "MeridianSedgeFlats": ("Sedge Flats", (("Suicune", 60, "old tide gauge"),)),
    "MeridianRegirockChamber": ("Tidepool Cave", (("Regirock", 60, "Drowned Gauge Station crew clear"),)),
    "MeridianRegiceChamber": ("Coldrun Icehouse", (("Regice", 60, "Icehouse crew clear"),)),
    "MeridianRegisteelChamber": ("Wrackyard", (("Registeel", 60, "Wrackyard crew clear"),)),
    "MeridianGullsRestHeights": ("Gull's Rest Heights", (("Cresselia", 65, "full-moon survey"),)),
    "MeridianNewmoonIslet": ("Newmoon Islet", (("Darkrai", 65, "Lunar Feather after the Cresselia sighting"),)),
    "MeridianVictoryStrait": ("Victory Strait", (("Latias", 65, "restoration, west of the sand ring"),)),
    "MeridianRoute16FerryRun": ("Ferry Run", (("Latios", 65, "restoration, beside the middle sandbar"),)),
}
OLD_PAIR_SOURCES = {
    "MeridianTrenchHollow": ("Trench Hollow in Hush Trench", "Kyogre"),
    "MeridianQuarryDeep": ("Quarry Deep on Old Quarry Road", "Groudon"),
}
FORMS = {
    "LYCANROC_MIDNIGHT": ("LYCANROC", "Midnight"),
    "LYCANROC_DUSK": ("LYCANROC", "Dusk"),
}
OTHER_EVOLUTION_PARENTS = {"ROCKRUFF_OWN_TEMPO": "Own Tempo Rockruff"}
# Regional and flower forms placed in Meridian (FB58). Each counts toward its species' entry.
REGIONAL_FORMS = {
    **{f"{s}_ALOLA": (s, "Alolan") for s in ("GEODUDE", "GRAVELER", "GOLEM", "GRIMER", "MUK", "VULPIX",
                                              "NINETALES", "SANDSHREW", "SANDSLASH", "RAICHU")},
    **{f"{s}_HISUI": (s, "Hisuian") for s in ("GROWLITHE", "ARCANINE", "VOLTORB", "ELECTRODE", "SNEASEL")},
    **{f"{s}_GALAR": (s, "Galarian") for s in ("ZIGZAGOON", "LINOONE", "DARUMAKA")},
    "DARMANITAN_GALAR_STANDARD": ("DARMANITAN", "Galarian"),
    "WOOPER_PALDEA": ("WOOPER", "Paldean"),
    "SHELLOS_EAST": ("SHELLOS", "East Sea"),
    "GASTRODON_EAST": ("GASTRODON", "East Sea"),
    **{f"{s}_{c}": (s, f"{c.title()} Flower") for s in ("FLABEBE", "FLOETTE", "FLORGES")
       for c in ("YELLOW", "ORANGE", "BLUE", "WHITE")},
}
# Entries whose only Meridian source is a regional form take their evolutions from that form.
FORM_ONLY = {"VULPIX": "VULPIX_ALOLA", "SANDSHREW": "SANDSHREW_ALOLA",
             "DARUMAKA": "DARUMAKA_GALAR", "SNEASEL": "SNEASEL_HISUI"}


def dex_entry(species):
    """The regional Pokédex entry a wild or gift species counts toward."""
    return REGIONAL_FORMS.get(species, (species, ""))[0]


EVOLUTION_SHOPS = {
    "MeridianSaltwickMart": ("Saltbloom Mart", "MeridianSaltwickMart_Stock", "MeridianSaltwickMart_Clerk"),
    "MeridianReedbudMart": ("Reedbud Supply", "MeridianReedbudMart_Stock", "MeridianReedbudMart_Clerk"),
    "MeridianCinderMart": ("Quay Supply", "MeridianCinderMart_Stock", "MeridianCinderMart_Clerk"),
    "MeridianBellmouthStore2F": ("Bellmouth Store 2F", "BellmouthStore2F_Stock", "MeridianBellmouthStore2F_Idra"),
    "MeridianCrownLandingMarket2F": ("Late Market 2F", "MeridianCrownLandingMarket2F_Stock",
                                    "MeridianCrownLandingMarket2F_Clerk"),
    "MeridianSleetfoldClinic": ("Sleetfold Clinic", "MeridianSleetfoldClinic_Stock", "MeridianSleetfoldClinic_Clerk"),
}
EVOLUTION_PICKUPS = {
    "MeridianColdrun": ("visible pickup by the Coldrun Village clinic", "MeridianColdrun_IceStone",
                        "ITEM_ICE_STONE"),
}
GIFT_CHOICES = {
    "MeridianReedcrossMenderHouse": ("FLAG_MERIDIAN_GIFT_HOENN_STARTER", "Reedcross float maker"),
    "MeridianBellmouthMuseum": ("FLAG_MERIDIAN_GIFT_FOSSIL", "Bellmouth Museum"),
}
PHASE7_GIFTS = {
    "MeridianReedcrossMenderHouse": (1, "Reedcross Mender's house (one-time Lv. 10 starter choice)",
                                      ("TREECKO", "TORCHIC", "MUDKIP")),
    "MeridianClayturnDriversRest": (3, "Clayturn drivers' rest (one-time Lv. 15 gift)", ("EEVEE",)),
    "MeridianBellmouthMuseum": (4, "Bellmouth Museum (one-time Lv. 20 fossil choice)", ("LILEEP", "ANORITH")),
    "MeridianCopperholdBikeShop": (5, "Copperhold Bike Shop mechanic (one-time Egg)", ("LARVITAR",)),
    "MeridianSleetfoldHouse3": (7, "Sleetfold shepherd's house keeper (one-time Egg)", ("RIOLU",)),
    "MeridianGullsRestHeights": (HALL_OF_FAME_STAGE, "Iona's debrief (one-time Lv. 5 gift)",
                                 ("BELDUM", "ROCKRUFF_OWN_TEMPO", "FLOETTE_ETERNAL")),
}
PHASE7_GIFT_LABELS = {
    "BELDUM": "Iona's debrief (one-time Lv. 5 gift)",
    "ROCKRUFF_OWN_TEMPO": "Gull's Rest Heights hiker (one-time Lv. 24 gift)",
    "FLOETTE_ETERNAL": "Gull's Rest Heights florist (one-time Lv. 50 gift, holding Floettite)",
}
TRADE_SITES = {
    "MeridianLanternEastHouse": (0, "Wren in Lantern Town", "MACHOP"),
    "MeridianReedcrossEastHouse": (1, "Maren in Reedcross", "SHELLOS"),
    "MeridianCinderCrewHouse": (2, "Milo in Cinder Quay after his Burn Heals", "CHINCHOU"),
    "MeridianBellmouthHouseC": (4, "Merrit in Bellmouth", "KIRLIA"),
    "MeridianFogwatchCottage": (4, "Odile in Fogwatch", "DUSKULL"),
    "MeridianCopperholdHouse": (5, "Tess in Copperhold", "HORSEA"),
    "MeridianWindbreakBunkhouse": (6, "Bram in Windbreak", "MACHOKE"),
    "MeridianCrownLandingHouseA": (8, "Ansel in Crown Landing", "GRAVELER"),
}
TRADE_CALL = re.compile(r"\bingame_trade\(\s*INGAME_TRADE_MERIDIAN_(\w+)\s*,")
EVOLUTION = re.compile(
    r"\{\s*(EVO_\w+),\s*(\w+),\s*SPECIES_(\w+)"
    r"(?:,\s*CONDITIONS\((.*?)\))?\s*\}",
    re.S,
)
SPECIES_NAME = re.compile(r'\.speciesName\s*=\s*_\("([^"\n]+)"\)')


@dataclass(frozen=True)
class Evolution:
    parent: str
    description: str
    form: str
    supported: bool = True
    item: str | None = None

    def earliest(self, parent_stage, items):
        if not self.supported or (self.item and self.item not in items):
            return None
        return max(parent_stage, items[self.item][0]) if self.item else parent_stage


def engine_species(engine):
    toolchain = os.environ.get("TOOLCHAIN") or os.environ.get("DEVKITARM")
    if toolchain:
        compiler = Path(toolchain) / "bin" / "arm-none-eabi-gcc"
    else:
        local = sorted((engine.parent / "tools").glob("arm-gnu-toolchain-*/bin/arm-none-eabi-gcc"))
        compiler = local[0] if local else shutil.which("arm-none-eabi-gcc")
    if not compiler:
        raise ValueError("ARM GCC is required for the availability report")

    # Resolve conditional data using the same Emerald configuration as the build.
    # Keep symbolic names so the report can identify species and evolution methods.
    result = subprocess.run(
        [compiler, "-E", "-P", "-fdirectives-only", "-DMODERN=1", "-DTESTING=0",
         "-DEMERALD", "-I", "include", "src/pokemon.c"],
        cwd=engine, text=True, capture_output=True,
    )
    if result.returncode:
        raise ValueError(f"Could not read the engine's species data\n{result.stderr.strip()}")
    table = result.stdout.split("const struct SpeciesInfo gSpeciesInfo[] =", 1)[1].split("\n};", 1)[0]
    # Directive-only preprocessing keeps names for the species and move reports.
    # Expand the numeric yield aliases selected by the engine configuration.
    exp_yields = dict(re.findall(r"(?m)^[ \t]*#define[ \t]+(\w+_EXP_YIELD)[ \t]+(\d+)[ \t]*$", result.stdout))
    table = re.sub(r"(\.expYield\s*=\s*)(\w+_EXP_YIELD)\b",
                   lambda match: match[1] + exp_yields.get(match[2], match[2]), table)
    vivillon = re.search(r"(?m)^#define VIVILLON_MISC_INFO\([^\n]*?\.expYield\s*=\s*([^,]+)", result.stdout)
    if vivillon:
        table = re.sub(r"VIVILLON_MISC_INFO\([^\n]*?\),", f".expYield = {vivillon[1]},", table)
    parts = re.split(r"(?m)^\s*\[SPECIES_(\w+)\]\s*=", table)
    blocks = {key: block.split("\n    },", 1)[0] for key, block in zip(parts[1::2], parts[2::2])}
    aliases = dict(re.findall(r"\bSPECIES_(\w+)\s*=\s*SPECIES_(\w+)\s*,", result.stdout))
    # Expand the flower form initializers while leaving the evolution and text
    # macros symbolic. Other species already expose these fields directly.
    flower_macros = re.findall(
        r"(?m)^#define (?:FLABEBE_MISC_INFO|FLOETTE_(?:MISC|NORMAL)_INFO|FLORGES_MISC_INFO)\([^\n]+",
        result.stdout,
    )
    for form in (f"{s}_{c}" for s in ("FLABEBE", "FLOETTE", "FLORGES")
                 for c in ("RED", "YELLOW", "ORANGE", "BLUE", "WHITE")):
        if form not in blocks:
            continue
        expanded = subprocess.run(
            [compiler, "-E", "-P", "-x", "c", "-"], cwd=engine, text=True,
            input="\n".join([*flower_macros, blocks[form]]), capture_output=True, check=True,
        ).stdout
        # The preprocessor emits the initializer on one line. Leave the end
        # of the evolution field visible to evolution_steps.
        blocks[form] = re.sub(r"(EVOLUTION\(.*?\),)(?=\s*\.\w+\s*=)", r"\1\n", expanded)
    return blocks, aliases


def evolution_steps(block):
    field = re.search(r"\.evolutions\s*=\s*EVOLUTION\((.*?)\),\s*$", block, re.M | re.S)
    if not field:
        if ".evolutions" in block:
            raise ValueError("Unrecognized evolution initializer in the engine species data")
        return []
    rules = field[1]
    if EVOLUTION.sub("", rules).strip(" ,\t\r\n"):
        raise ValueError(f"Unrecognized evolution rule {rules}")
    return EVOLUTION.findall(rules)


def meridian_evolution_steps(block):
    # Meridian map sections resolve to Hoenn in the engine's region lookup.
    for method, parameter, target, conditions in evolution_steps(block):
        region = re.fullmatch(r"\s*\{(IF_REGION|IF_NOT_REGION),\s*(REGION_\w+)\}\s*", conditions)
        if region and region[1] == "IF_REGION" and region[2] == "REGION_ALOLA" and target == "RAICHU_ALOLA":
            # Meridian counts Gull's Rest as Alola for evolutions (pokemon.c).
            yield method, parameter, target, "GULLS_REST"
            continue
        if region:
            if (region[2] == "REGION_HOENN") != (region[1] == "IF_REGION"):
                continue
            conditions = ""
        yield method, parameter, target, conditions


def describe_evolution(parent, method, parameter, conditions, form):
    def rule(description, *, supported=True, item=None):
        return Evolution(parent, description, form, supported, item)

    if method == "EVO_LEVEL":
        condition = re.sub(r"\s+", "", conditions)
        if parameter == "0":
            if condition == "{IF_IN_MAPSEC,MAPSEC_NEW_MAUVILLE}":
                return rule("level up in New Mauville", supported=False)
            friendship = "{IF_MIN_FRIENDSHIP,FRIENDSHIP_EVO_THRESHOLD}"
            daylight = "{IF_NOT_TIME,TIME_NIGHT}"
            if condition == friendship:
                return rule("level up with high friendship")
            if condition in (f"{friendship},{daylight}", f"{daylight},{friendship}"):
                return rule("level up with high friendship outside of night")
            if condition == f"{friendship},{{IF_TIME,TIME_NIGHT}}":
                return rule("level up with high friendship at night")
            if condition == f"{friendship},{{IF_KNOWS_MOVE_TYPE,TYPE_FAIRY}}":
                return rule("level up with high friendship while knowing a Fairy-type move")
            known_move = re.fullmatch(r"\{IF_KNOWS_MOVE,MOVE_(\w+)\}", condition)
            if known_move:
                move = known_move[1].replace("_", " ").title()
                return rule(f"relearn {move} from the Summary screen, then level up")
            if condition == "{IF_NOT_TIME,TIME_NIGHT},{IF_HOLD_ITEM,ITEM_RAZOR_CLAW}":
                return rule("level up outside of night holding a Razor Claw", item="ITEM_RAZOR_CLAW")
            if condition == "{IF_TIME,TIME_NIGHT},{IF_HOLD_ITEM,ITEM_RAZOR_FANG}":
                return rule("level up at night holding a Razor Fang", item="ITEM_RAZOR_FANG")
            if condition == "{IF_DEFEAT_X_WITH_ITEMS,SPECIES_BISHARP,ITEM_LEADERS_CREST,3}":
                return rule("use this Bisharp to defeat 3 Bisharp still holding a Leader's Crest, then level up",
                            item="ITEM_LEADERS_CREST")
        suffix = {
            "": "",
            "{IF_NOT_TIME,TIME_NIGHT}": " outside of night",
            "{IF_TIME,TIME_NIGHT}": " at night",
            "{IF_TIME,TIME_EVENING}": " in the evening",
        }
        if condition in suffix and parameter.isdecimal() and int(parameter) > 0:
            return rule(f"Lv. {parameter}{suffix[condition]}")
        if condition == "{IF_GENDER,MON_FEMALE}" and parameter.isdecimal():
            return rule(f"Lv. {parameter} (female)")
        if parent == "WURMPLE" and parameter.isdecimal() and condition in {
            "{IF_PID_UPPER_MODULO_10_GT,4}", "{IF_PID_UPPER_MODULO_10_LT,5}",
        }:
            return rule(f"Lv. {parameter} (personality split, fixed on capture)")
    if (method, parameter, re.sub(r"\s+", "", conditions)) == (
        "EVO_SPLIT_FROM_EVO", "SPECIES_NINJASK", "{IF_BAG_ITEM_COUNT,ITEM_POKE_BALL,1}",
    ):
        return rule("evolve into Ninjask with a free party slot and a spare Poké Ball", item="ITEM_POKE_BALL")
    if method == "EVO_TRADE":
        if not conditions:
            return rule("trade", supported=False)
        held_item = re.fullmatch(r"\{IF_HOLD_ITEM,(ITEM_\w+)\}", re.sub(r"\s+", "", conditions))
        if held_item:
            name = held_item[1].removeprefix("ITEM_").replace("_", " ").title()
            return rule(f"trade while holding a {name}", supported=False, item=held_item[1])
    if method == "EVO_ITEM" and parameter.startswith("ITEM_"):
        name = parameter.removeprefix("ITEM_").replace("_", " ").title()
        article = "an" if name[0] in "AEIOU" else "a"
        if not conditions:
            return rule(f"use {article} {name}", item=parameter)
        if conditions == "GULLS_REST":
            return rule(f"use {article} {name} at Gull's Rest", item=parameter)
        if re.sub(r"\s+", "", conditions) == "{IF_NOT_TIME,TIME_NIGHT}":
            return rule(f"use {article} {name} outside of night", item=parameter)
        if re.sub(r"\s+", "", conditions) == "{IF_GENDER,MON_MALE}":
            return rule(f"use {article} {name} on a male {parent.title()}", item=parameter)
        if re.sub(r"\s+", "", conditions) == "{IF_GENDER,MON_FEMALE}":
            return rule(f"use {article} {name} on a female {parent.title()}", item=parameter)
        if re.sub(r"\s+", "", conditions) == "{IF_TIME,TIME_NIGHT}":
            return rule(f"use {article} {name} at night", item=parameter)
    raise ValueError(f"Availability needs a rule for {method}, {parameter}, {conditions}")


def trade_sources(engine, wild, blocks, aliases, names):
    data = (engine / "src/data/trade.h").read_text()
    entries = dict(re.findall(r"(?m)^    \[INGAME_TRADE_MERIDIAN_(\w+)\]\s*=\s*\{(.*?)^    \},", data, re.S))
    if entries.keys() != {trade for _, _, trade in TRADE_SITES.values()}:
        raise ValueError("Could not match the engine's Meridian trade entries to their locations")
    for site_stage, site, trade in TRADE_SITES.values():
        entry = entries[trade]
        requested = re.search(r"\.requestedSpecies\s*=\s*SPECIES_(\w+)", entry)[1]
        offered = re.search(r"\.species\s*=\s*SPECIES_(\w+)", entry)[1]
        item = re.search(r"\.heldItem\s*=\s*(ITEM_\w+)", entry)[1]
        if requested not in wild:
            raise ValueError(f"Could not verify a direct wild source for {site}'s requested Pokémon")
        stage = max(site_stage, min(badges for badges, _ in wild[requested]))
        detail = f"Trade {names[requested]} to {site}"
        species = offered
        for method, _, target, conditions in evolution_steps(blocks[aliases.get(offered, offered)]):
            if method == "EVO_TRADE" and not conditions:
                species = target
                detail += f" ({names[offered]} evolves on arrival)"
                break
        if species == "SHELLOS_EAST":
            species = "SHELLOS"
            detail += " for East Sea Shellos"
        if item != "ITEM_NONE":
            held = item.removeprefix("ITEM_").replace("_", " ").title()
            detail += f" (holding {held})"
        yield species, stage, detail, item, f"held by {names[species]} received from {site}"


def script_sources(game, source_stages, item_requirements, starters, order):
    items = {}
    pokemon = defaultdict(list)
    choices = []
    survey = []
    for path in sorted((game / "data/maps").glob("Meridian*/scripts.pory")):
        script = path.read_text()
        events = json.loads(path.with_name("map.json").read_text())
        if path.parent.name in EVOLUTION_SHOPS:
            shop, stock, clerk = EVOLUTION_SHOPS[path.parent.name]
            stage = source_stages[path.parent.name]
            mart = re.search(rf"(?m)^mart {stock} \{{\n([\s\S]*?)^\}}", script)
            npc = re.search(rf"(?m)^script {clerk} \{{\n([\s\S]*?)^\}}", script)
            if mart is None or npc is None or not re.search(rf"(?m)^    pokemart\({stock}\)$", npc[1]):
                raise ValueError(f"Could not verify the stock and clerk for {shop}")
            for item in set(re.findall(r"(?m)^    (ITEM_\w+)$", mart[1])) & item_requirements:
                if item not in items or stage < items[item][0]:
                    items[item] = stage, shop
            script = script[:mart.start()] + script[mart.end():]
        if path.parent.name in EVOLUTION_PICKUPS:
            site, label, item = EVOLUTION_PICKUPS[path.parent.name]
            if (f"script {label} {{\n    finditem({item})\n}}" not in script
                    or not any(obj["script"] == label and obj["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL"
                               and obj["flag"] != "0" for obj in events["object_events"])):
                raise ValueError(f"Could not verify the visible pickup at {site}")
            items[item] = source_stages[path.parent.name], site
            script = script.replace(f"finditem({item})", "")

        expected_gifts = 0
        if path.parent.name == "MeridianBreakwaterCottage":
            label = "MeridianBreakwaterCottage_ChartardTrade"
            native = (game / "src/meridian_trade.c").read_text()
            if (not any(obj["script"] == label for obj in events["object_events"])
                    or "specialvar(VAR_RESULT, MeridianTradeChartard)" not in script
                    or "SPECIES_CHARMANDER" not in native):
                raise ValueError("Could not verify the Seabell Charmander trade")
            pokemon["CHARMANDER"].append(
                (0, "Seabell Town, one-time trade for a spare non-Egg Pokémon (shiny Chartard)"))
        if path.parent.name == "MeridianLab":
            if "ITEM_POKE_BALL" in item_requirements:
                starter_balls = "giveitem(ITEM_POKE_BALL, 10)"
                finish = re.search(r"(?m)^script\(local\) MeridianLab_FinishChoice \{\n([\s\S]*?)^\}", script)
                if finish is None or starter_balls not in finish[1]:
                    raise ValueError("Could not verify Larch's starter Poké Balls")
                items["ITEM_POKE_BALL"] = 0, "Larch's starter kit"
            gift = re.search(r"(?m)^script\(local\) MeridianLab_GiveStarters \{\n([\s\S]*?)^\}", script)
            gate = ("if (flag(FLAG_BADGE04_GET) && (!flag(FLAG_MERIDIAN_GIFT_STARTER_A) "
                    "|| !flag(FLAG_MERIDIAN_GIFT_STARTER_B))) {\n        call(MeridianLab_GiveStarters)")
            if (gift is None or gate not in script
                    or set(re.findall(r"\bSPECIES_(\w+)\b", gift[1])) != set(starters)
                    or len(re.findall(r"givemon\(VAR_0x8006,\s*15(?:,[^\n)]*)?\)", gift[1])) != 2):
                raise ValueError("Could not verify Larch's two starter gifts after Badge 4")
            for starter in starters:
                pokemon[starter].append((4, "Larch's lab, one-time Lv. 15 gift if unpicked, after the Signal Badge"))
            expected_gifts = len(starters) + 3  # Two starter gifts and the shared Egg script.
        if path.parent.name in PHASE7_GIFTS:
            stage, source, species = PHASE7_GIFTS[path.parent.name]
            if not all(re.search(rf"\bSPECIES_{name}\b", script) for name in species):
                raise ValueError(f"Could not verify the Phase 7 gift in {path.parent.name}")
            if path.parent.name in GIFT_CHOICES:
                flag, giver = GIFT_CHOICES[path.parent.name]
                if not (f"flag({flag})" in script and "flag(FLAG_IS_CHAMPION)" in script
                        and all(f"setflag(FLAG_MERIDIAN_GIFT_{name})" in script for name in species)):
                    raise ValueError(f"Could not verify postgame gifts in {path.parent.name}")
                choices.append({name: (stage, source) for name in species})
                for name in species:
                    pokemon[name].append((HALL_OF_FAME_STAGE, f"{giver} (remaining gift after the Hall of Fame)"))
            else:
                for name in species:
                    if name in order:
                        pokemon[name].append((stage, PHASE7_GIFT_LABELS.get(name, source)))
            # The Reedcross gift has separate givemon commands for its two ability slots.
            # The Heights hold three separate one-time gifts (Iona's Beldum, the hiker, the florist).
            expected_gifts = {"MeridianReedcrossMenderHouse": 2, "MeridianGullsRestHeights": 3}.get(path.parent.name, 1)
        if path.parent.name == "MeridianClayturn":
            label = "MeridianClayturn_DayCareKeeper"
            npc = re.search(rf"(?m)^script {label} \{{\n([\s\S]*?)^\}}", script)
            if (npc is None or not any(obj["script"] == label for obj in events["object_events"])
                    or "goto(Route117_EventScript_DaycareMan)" not in npc[1]
                    or "flag(FLAG_IS_CHAMPION)" not in npc[1]
                    or "givemon(SPECIES_DITTO, 25)" not in npc[1]):
                raise ValueError("Could not verify the Clayturn postgame Ditto and Day Care")
            expected_gifts = 1
        if path.parent.name == CROWN_FERRY_OFFICE:
            npc = re.search(rf"(?m)^script {CROWN_FERRY_CLERK} \{{\n([\s\S]*?)^\}}", script)
            gift = re.search(r"\bgivemon\(SPECIES_LAPRAS,\s*(\d+)\)", npc[1]) if npc else None
            gate = "if (flag(FLAG_MERIDIAN_TRENCH_CLEARANCE) && !flag(FLAG_MERIDIAN_CROWN_LAPRAS_RECEIVED))"
            if gift is None or gate not in npc[1][:gift.start()]:
                raise ValueError("Could not verify the Crown Landing Lapras gift after trench clearance")
            pokemon["LAPRAS"].append((8, f"Crown Landing Ferry Office (one-time Lv. {gift[1]} gift after Iona gives trench clearance)"))
            expected_gifts = 1

        # Require explicit source coverage for new gifts, shops, and other sources.
        tokens = set(re.findall(r"\bITEM_\w+\b", script))
        if path.parent.name == "MeridianRoute17FarwaterShoals":
            keeper = "MeridianRoute17FarwaterShoals_EggKeeper"
            gift = re.search(rf"(?m)^script {keeper} \{{\n([\s\S]*?)^\}}", script)
            if (gift is None or "specialvar(VAR_RESULT, MeridianSurveyGiveManaphyEgg)" not in gift[1]
                    or not any(obj["script"] == keeper for obj in events["object_events"])):
                raise ValueError("Could not verify the Farwater Manaphy Egg gift")
            survey.append(("Manaphy", "1 on hatch", "Farwater Shoals south sandbar",
                           "restoration, one-time Egg gift with room in the party"))
        tokens.update(event.get("item") for event in events["bg_events"] if event.get("type") == "hidden_item")
        gifts = re.findall(r"\b(?:(?:givemon|giveegg)\s*\(|call\(MeridianGift_GiveEgg\))", script)
        wild_or_trade = re.findall(r"\b(?:setwildbattle|dowildbattle|in_game_trade|trade)\s*\(", script, re.I)
        trade_site = TRADE_SITES.get(path.parent.name)
        if TRADE_CALL.findall(script) != ([trade_site[2]] if trade_site else []):
            raise ValueError(f"Could not verify the Meridian trade in {path.parent.name}")
        if len(re.findall(r"\bingame_trade\s*\(", script)) != (1 if trade_site else 0):
            raise ValueError(f"Model the new trade in {path.parent.name}")
        expected_static_battles = 0
        if path.parent.name in SURVEY_SOURCES:
            site, species = SURVEY_SOURCES[path.parent.name]
            for name, level, clue in species:
                label = f"{path.parent.name}_{name}"
                encounter = re.search(rf"(?m)^script {label} \{{\n([\s\S]*?)^\}}", script)
                battle = f"setwildbattle(SPECIES_{name.upper()}, {level})"
                if (encounter is None or battle not in encounter[1]
                        or not ("call(MeridianSurvey_StationaryBattle)" in encounter[1]
                                or ("special(StartRegiBattle)" in encounter[1]
                                    and "call(MeridianSurvey_FinishStationaryBattle)" in encounter[1]))
                        or not any(obj["script"] == label for obj in events["object_events"])):
                    raise ValueError(f"Could not verify the Survey encounter for {name}")
                survey.append((name, level, site, clue))
            expected_static_battles = len(species)
        if path.parent.name in OLD_PAIR_SOURCES:
            site, name = OLD_PAIR_SOURCES[path.parent.name]
            label = f"{path.parent.name}_{name}"
            level = 70
            clue = "after Iona's Gull's Rest debrief"
            encounter = re.search(rf"(?m)^script {label} \{{\n([\s\S]*?)^\}}", script)
            if (encounter is None or f"setwildbattle(SPECIES_{name.upper()}, {level})" not in encounter[1]
                    or "special(BattleSetup_StartLegendaryBattle)" not in encounter[1]
                    or not any(event["script"] == label for event in events["coord_events"])):
                raise ValueError(f"Could not verify the Old Pair encounter for {name}")
            survey.append((name, level, site, clue))
            pokemon[name.upper()].append((HALL_OF_FAME_STAGE, f"{site} (Lv. {level}, {clue})"))
            expected_static_battles = 1
        if path.parent.name == "MeridianCloudbreakSummit":
            encounters = re.search(
                r"if \(flag\(FLAG_IS_CHAMPION\)\) \{\s*setwildbattle\(SPECIES_RAYQUAZA, (\d+)\)"
                r"\s*\} else \{\s*setwildbattle\(SPECIES_RAYQUAZA, (\d+)\)", script,
            )
            if encounters is None or "flag(FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN)" not in script:
                raise ValueError("Could not verify the Rayquaza encounter after the arrival scene")
            pokemon["RAYQUAZA"].append((8,
                f"Cloudbreak Summit (Lv. {encounters[2]} after shutdown and arrival, "
                f"Lv. {encounters[1]} after the Hall of Fame)"
            ))
            expected_static_battles = 2
        native_daycare = {"Route117_EventScript_DaycareMan", "Route117_PokemonDayCare_EventScript_DaycareWoman",
                          "MeridianClayturn_DayCareKeeper"}
        event_scripts = {event["script"] for event in events["object_events"] if event.get("script")}
        new_daycare_source = any("daycare" in name.lower() for name in event_scripts - native_daycare)
        source_special = re.search(
            r"\bspecial(?:var)?\([^\n]*(?:\b(?!SetDaycareCompatibilityString\b)\w*Daycare|InGameTrade)",
            script, re.I)
        # The starter gift and Saltbloom shop cover the common consumable.
        if ((item_requirements - {"ITEM_POKE_BALL"}) & tokens or len(gifts) != expected_gifts
                or len(wild_or_trade) != expected_static_battles or new_daycare_source or source_special):
            raise ValueError(f"Model the new availability source in {path.parent.name}")
    return items, pokemon, choices, survey


def wild_sources(engine, tables):
    file = engine / "src/data/region_map/region_map_sections.json"
    names = {entry["id"]: entry["name"].title()
             for entry in json.loads(file.read_text())["map_sections"] if "name" in entry}
    sources = defaultdict(list)
    for section, badges, slots, weights, method in sorted(tables, key=lambda entry: (entry[1], names[entry[0]])):
        levels = defaultdict(set)
        rates = Counter()
        for slot, weight in zip(slots, weights):
            species = slot["species"].removeprefix("SPECIES_")
            levels[species].update(range(slot["min_level"], slot["max_level"] + 1))
            rates[species] += weight
        for species, rate in rates.items():
            entry, form = REGIONAL_FORMS.get(species, (species, ""))
            choices = levels[species]
            low, high = min(choices), max(choices)
            if len(choices) != high - low + 1:
                level_text = ", ".join(map(str, sorted(choices)))
            else:
                level_text = str(low) if low == high else f"{low}–{high}"
            prefix = f"{method}, " if method else ""
            form_text = f"{form} form, " if form else ""
            sources[entry].append((badges, f"{names[section]} ({form_text}{prefix}Lv. {level_text}, {rate}%)"))
    return sources


def evolve_sources(reachable, incoming, items):
    while True:
        previous = reachable.copy()
        for species, options in incoming.items():
            for rule in options:
                if rule.parent not in reachable:
                    continue
                stage = rule.earliest(reachable[rule.parent], items)
                if stage is not None and (species not in reachable or stage < reachable[species]):
                    reachable[species] = stage
        if reachable == previous:
            return reachable


def badge_label(stage):
    return "Hall of Fame" if stage == HALL_OF_FAME_STAGE else f"{stage} badge{'s' if stage != 1 else ''}"


def render(engine, game, order, starters, tables, source_stages):
    blocks, aliases = engine_species(engine)
    item_config = (engine / "include/config/item.h").read_text()
    held_item_mode = re.search(r"(?m)^#define\s+I_USE_EVO_HELD_ITEMS_FROM_BAG\s+(TRUE|FALSE)\b", item_config)
    if held_item_mode is None:
        raise ValueError("Could not verify the engine's held evolution item setting")
    held_evo_items = set(re.findall(r"\[(ITEM_\w+)\]\s*=\s*\{[^}]*\.fieldUseFunc\s*=\s*EVO_HELD_ITEM_FIELD_FUNC",
                                    (engine / "src/data/items.h").read_text()))
    species_ids = {aliases.get(species, species): species for species in order}
    for entry, form in FORM_ONLY.items():
        if entry in order:
            del species_ids[aliases.get(entry, entry)]
            species_ids[form] = entry
    forms = {species: (base, name) for species, (base, name) in {**FORMS, **REGIONAL_FORMS}.items() if base in order}
    form_parents = {form: base for form, (base, _) in REGIONAL_FORMS.items()
                    if base in order and form not in species_ids and form in blocks}
    names = {}
    incoming = defaultdict(list)
    for source, species in {**species_ids, **{form: form for form in OTHER_EVOLUTION_PARENTS}, **form_parents}.items():
        block = blocks[source]
        if source not in form_parents:
            names[species] = OTHER_EVOLUTION_PARENTS.get(species) or SPECIES_NAME.search(block)[1]
        else:
            # A placed regional form keeps its own identity, so form-only evolutions need that exact form.
            names[source] = f"{REGIONAL_FORMS[source][1]} {SPECIES_NAME.search(block)[1]}"
        parent = source if source in form_parents else species
        for method, parameter, target, conditions in meridian_evolution_steps(block):
            if method == "EVO_NONE":
                continue
            if method == "EVO_ITEM" and parameter == "ITEM_RAZOR_FANG" and held_item_mode[1] == "FALSE":
                continue
            if target in forms:
                entry, form = forms[target]
            elif target in species_ids:
                entry = species_ids[target]
                form = "Midday" if target == "LYCANROC_MIDDAY" else ""
            else:
                raise ValueError(f"{source} evolves into {target}, which is missing from the regional order")
            evolution = describe_evolution(parent, method, parameter, conditions, form)
            if method == "EVO_ITEM" and parameter in held_evo_items and held_item_mode[1] == "FALSE":
                evolution = replace(evolution, supported=False)
            incoming[entry].append(evolution)
            if target in form_parents:
                incoming[target].append(evolution)  # track the exact form for its own evolutions

    wild = wild_sources(engine, tables)
    item_requirements = {rule.item for options in incoming.values() for rule in options if rule.item}
    items, scripted, choices, survey = script_sources(game, source_stages, item_requirements, starters, order)
    for species, stage, detail, item, item_source in trade_sources(engine, wild, blocks, aliases, names):
        scripted[species].append((stage, detail))
        if item in item_requirements and (item not in items or stage < items[item][0]):
            items[item] = stage, item_source
    if scripted.keys() - set(order):
        raise ValueError("A scripted Pokémon is missing from the regional order")
    held_sources = defaultdict(list)
    for species, locations in wild.items():
        block = blocks[aliases.get(species, species)]
        held = dict(re.findall(r"\.(itemCommon|itemRare)\s*=\s*(ITEM_\w+)", block))
        stage = min(badges for badges, _ in locations)
        for item in set(held.values()) & item_requirements:
            chance = 50 if item == held.get("itemCommon") else 5
            if held.get("itemCommon") == held.get("itemRare"):
                chance = 100
            held_sources[item].append((stage, f"{chance}% on wild {names[species]}"))
    for item, sources in held_sources.items():
        earliest = min(stage for stage, _ in sources)
        if item not in items or earliest < items[item][0]:
            items[item] = earliest, " or ".join(sorted(label for stage, label in sources if stage == earliest))

    base = {species: min(badges for badges, _ in locations) for species, locations in wild.items()}
    for _, badges, slots, _, _ in tables:
        for slot in slots:
            form = slot["species"].removeprefix("SPECIES_")
            if form in form_parents:
                base[form] = min(base.get(form, badges), badges)
    early_gifts = {name: source for group in choices for name, source in group.items()}
    for species, locations in scripted.items():
        base[species] = min(stage for stage, _ in wild.get(species, []) + locations)
    by_choice = {}
    for starter, *gifts in product(starters, *choices):
        starting = {**base, starter: 0}
        for name in gifts:
            starting[name] = min(starting[name], early_gifts[name][0])
        by_choice[(starter, *gifts)] = evolve_sources(starting, incoming, items)
    legacy = evolve_sources(dict.fromkeys(LEGACY_STARTERS, 0), incoming, items)
    reach_all = {species: min(stages[species] for stages in by_choice.values() if species in stages)
                 for species in set().union(*by_choice.values())}
    # Exact form keys drive the search; the report counts regional entries only.
    by_choice = {choice: {k: v for k, v in stages.items() if k not in form_parents} for choice, stages in by_choice.items()}
    reachable = {k: v for k, v in reach_all.items() if k not in form_parents}
    unrestricted = len(set.intersection(*(set(stages) for stages in by_choice.values())))
    if unrestricted != len(order):
        missing = set(order) - set.intersection(*(set(stages) for stages in by_choice.values()))
        raise ValueError(f"Regional Pokédex entries without a source on every fresh save: {', '.join(sorted(missing))}")
    fresh_totals = sorted({len(stages) for stages in by_choice.values()})
    per_save = str(fresh_totals[0]) if len(fresh_totals) == 1 else f"{fresh_totals[0]}–{fresh_totals[-1]}"
    lines = [
        "# Meridian regional availability", "",
        "Generated by `python3 scripts/validate-content.py --availability` from the prepared engine and Meridian source.", "",
        "- The report covers a fresh local save through the League route and Ferry Run after the Hall of Fame.",
        "- A zero-badge source may still require clearing the rival battle at the Route 1 gate. Level requirements describe when an evolution can occur and can require substantial training.",
        "- Renn gives HM03 Surf with the Dock Badge. Hush Trench requires Iona's clearance, and Victory Strait opens after the Drowned Gauge transmitter shuts down.",
        f"- {len(wild)} regional species have direct wild sources. {unrestricted} entries can be obtained with any starter and fossil choices. Larch gives the unpicked Meridian starters after the Signal Badge. The Reedcross float maker and Bellmouth Museum give the remaining Hoenn starters and fossil after the Hall of Fame.",
        f"- One fresh save can obtain {per_save} of the {len(order)} entries under the listed conditions.",
        f"- Across all starter and fossil choices, {len(reachable)} entries have a fresh-save source. Badge counts below use the earliest stage across those choices.",
        f"- {sum(stage == 1 for stage in reachable.values())} regional entries first become obtainable after the Shoal Badge, which opens Tidetop Trail and Reedbud Town.",
        f"- {sum(stage == 2 for stage in reachable.values())} regional entries first become obtainable after the Reed Badge, which opens Sedge Flats.",
        f"- {sum(stage == 3 for stage in reachable.values())} regional entries first become obtainable after the Kiln Badge, which opens Kiln Road and Bellmouth.",
        f"- {sum(stage == 4 for stage in reachable.values())} regional entries first become obtainable from the Signal Badge onward, including Foghorn Walk after Pell's lead.",
        f"- {sum(stage == 5 for stage in reachable.values())} regional entries first become obtainable after the Dock Badge opens Wrackyard.",
        f"- {sum(stage == 6 for stage in reachable.values())} regional entries first become obtainable after the Copper Badge opens Copperline.",
        f"- {sum(stage == 7 for stage in reachable.values())} regional entries first become obtainable after the Summit Badge and Pell's survey open Cloudstep Path.",
        f"- {sum(stage == 8 for stage in reachable.values())} regional entries first become obtainable in the Glacier Badge stretch, from Coldrun Pass through Victory Strait.",
        f"- {sum(stage == HALL_OF_FAME_STAGE for stage in reachable.values())} regional entries first become obtainable after the Hall of Fame.",
        "- Wild percentages describe species selection after an encounter starts. Fishing odds are per rod. Locations list a time of day wherever a table varies.",
        "- Friendship and time requirements use the pinned engine's rules. Time-dependent evolutions require a working in-game clock.",
        "- Earliest stages apply to each entry individually. To collect all the Eeveelutions, breed Peta's Eevee or one of its evolutions at the Clayturn Day Care. The outside keeper gives one Ditto after the Hall of Fame. Ditto is outside the regional list. Link trades are unavailable.",
        "- Regional forms count toward their species' entries and are listed with their form. Shellos west of Bellmouth are West Sea, and from Foghorn Walk on they are East Sea. Alolan Raichu comes from a Thunder Stone used at Gull's Rest. A Gull's Rest hiker gives an Own Tempo Rockruff after the Hall of Fame, the only route to Dusk Lycanroc.",
        "- King's Rock, Razor Claw, Deep Sea Tooth and Deep Sea Scale are in stock. Their evolution targets are outside the regional list.",
        *(["- The prepared engine disables Bag use for trade-held evolution items. The Reaper Cloth and Dragon Scale are obtainable, with Dusknoir and Kingdra still unavailable."]
          if held_item_mode[1] == "FALSE" else []),
        "", "| No. | Pokémon | Earliest availability | Source or requirement |",
        "| --- | --- | --- | --- |",
    ]
    for number, species in enumerate(order, 1):
        options = incoming[species]
        details = [location for _, location in wild[species]] if species in wild else []
        if species in starters:
            details.append("Larch's lab, choose this starter at Lv. 5")
        if species in early_gifts:
            details.append(early_gifts[species][1])
        details.extend(location for _, location in scripted.get(species, []))
        for rule in options:
            action = f"{names[rule.parent]} → {rule.form + ' form, ' if rule.form else ''}{rule.description}"
            if rule.item and rule.item in items:
                action += f" ({items[rule.item][1]})"
            if rule.parent == "ROCKRUFF_OWN_TEMPO":
                action += " (Own Tempo Rockruff: Gull's Rest Heights hiker, one-time Lv. 24 gift after the Hall of Fame)"
            elif rule.earliest(0, items) is None or (rule.parent not in reach_all and rule.parent not in legacy):
                action += " (unavailable here)"
            details.append(action)
        if species in reachable:
            stage = reachable[species]
            availability = badge_label(stage)
            early_choices = [choice for choice, stages in by_choice.items() if stages.get(species) == stage]
            if len(early_choices) < len(by_choice):
                for group in zip(*early_choices):
                    options = tuple(dict.fromkeys(group))
                    if len(options) == 1:
                        availability += f" · Choose {names[options[0]]}"
                later = max(stages[species] for stages in by_choice.values() if species in stages)
                if later != stage:
                    availability += f" · {badge_label(later)} otherwise"
        elif species in legacy:
            availability = "Legacy save only"
            if species in LEGACY_STARTERS:
                details.append("Starter in older Meridian builds")
        else:
            availability = "Unavailable in a fresh save"
        if species == "GRENINJA":
            details.append("Only the original Breakwater starter gains Battle Bond")
        elif species == "ROCKRUFF":
            details.append("Trainer sighting from your rival or Gemma")
        elif species == "AZURILL":
            details.append("Breed Marill or Azumarill at the Clayturn Day Care")
        elif species == "TORKOAL":
            details.append("Trainer sighting from Tilda")
        lines.append(f"| {number:03d} | {names[species]} | {availability} | {' / '.join(details) or 'No current source'} |")
    dex = (game / "include/constants/meridian_dex.h").read_text()
    if survey:
        lines.extend(("", "## Postgame Survey encounters and gifts", "",
                      "Larch opens the Survey after the Hall of Fame.", "",
                      "| Pokémon | Level | Site | Unlock |", "| --- | --- | --- | --- |"))
        lines.extend(f"| {name} | {level} | {site} | {clue} |" for name, level, site, clue in survey)

    reservations = sorted((int(number), species) for species, number in
                          re.findall(r"(?m)^#define MERIDIAN_DEX_RESERVED_(\w+) (\d+)$", dex))
    if reservations:
        numbers = {number for number, _ in reservations}
        reserved_species = {species for _, species in reservations}
        if (len(numbers) != len(reservations) or len(reserved_species) != len(reservations)
                or min(numbers) <= len(order) or reserved_species & set(order)):
            raise ValueError("Regional Pokédex reservations must have unique numbers and species outside the live order")
        lines.extend(("", "## Reserved Pokédex entries", "",
                      "| Planned no. | Pokémon | Source |", "| --- | --- | --- |"))
        survey_sources = {name: f"{site}, Lv. {level}, {clue}" for name, level, site, clue in survey}
        for number, species in reservations:
            name = SPECIES_NAME.search(blocks[species])[1]
            lines.append(f"| {number} | {name} | {survey_sources[name]} |")
    return "\n".join(lines)

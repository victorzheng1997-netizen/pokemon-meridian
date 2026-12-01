"""Render the validated Meridian roster against the pinned engine's evolution data."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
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
FORMS = {
    "LYCANROC_MIDNIGHT": ("LYCANROC", "Midnight"),
    "LYCANROC_DUSK": ("LYCANROC", "Dusk"),
}
OTHER_EVOLUTION_PARENTS = {"ROCKRUFF_OWN_TEMPO": "Own Tempo Rockruff"}
EVOLUTION_SHOPS = {
    "MeridianReedbudMart": ("Reedbud Supply", "MeridianReedbudMart_Stock", "MeridianReedbudMart_Clerk"),
    "MeridianCinderMart": ("Quay Supply", "MeridianCinderMart_Stock", "MeridianCinderMart_Clerk"),
    "MeridianCrownLandingMarket": ("Late Market's second counter", "MeridianCrownLandingMarket_Stock2",
                                  "MeridianCrownLandingMarket_Clerk2"),
}
PHASE7_GIFTS = {
    "MeridianReedcrossMenderHouse": (1, "Reedcross Mender's house (one-time Lv. 10 starter choice)",
                                      ("TREECKO", "TORCHIC", "MUDKIP")),
    "MeridianClayturnDriversRest": (3, "Clayturn drivers' rest (one-time Lv. 15 gift)", ("EEVEE",)),
    "MeridianOldQuarryRoad": (3, "Old Quarry Road (one-time Egg after the Super Repel)", ("LARVITAR",)),
    "MeridianBellmouthMuseum": (4, "Bellmouth Museum (one-time Lv. 20 fossil choice)", ("LILEEP", "ANORITH")),
    "MeridianWindbreakHearthHouse": (6, "Windbreak Hearth House (one-time Egg)", ("RIOLU",)),
    "MeridianGullsRestHeights": (HALL_OF_FAME_STAGE, "Iona's debrief (one-time Lv. 5 gift)", ("BELDUM",)),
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
    parts = re.split(r"(?m)^\s*\[SPECIES_(\w+)\]\s*=", table)
    blocks = {key: block.split("\n    },", 1)[0] for key, block in zip(parts[1::2], parts[2::2])}
    aliases = dict(re.findall(r"\bSPECIES_(\w+)\s*=\s*SPECIES_(\w+)\s*,", result.stdout))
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
            known_move = re.fullmatch(r"\{IF_KNOWS_MOVE,MOVE_(\w+)\}", condition)
            if known_move:
                move = known_move[1].replace("_", " ").title()
                return rule(f"relearn {move} from the Summary screen, then level up")
            if condition == "{IF_TIME,TIME_NIGHT},{IF_HOLD_ITEM,ITEM_RAZOR_FANG}":
                return rule("level up at night holding a Razor Fang", item="ITEM_RAZOR_FANG")
        suffix = {
            "": "",
            "{IF_NOT_TIME,TIME_NIGHT}": " outside of night",
            "{IF_TIME,TIME_NIGHT}": " at night",
            "{IF_TIME,TIME_EVENING}": " in the evening",
        }
        if condition in suffix and parameter.isdecimal() and int(parameter) > 0:
            return rule(f"Lv. {parameter}{suffix[condition]}")
    if method == "EVO_TRADE":
        if not conditions:
            return rule("trade", supported=False)
        held_item = re.fullmatch(r"\{IF_HOLD_ITEM,(ITEM_\w+)\}", re.sub(r"\s+", "", conditions))
        if held_item:
            name = held_item[1].removeprefix("ITEM_").replace("_", " ").title()
            return rule(f"trade while holding a {name}", supported=False, item=held_item[1])
    if method == "EVO_ITEM" and parameter.startswith("ITEM_"):
        name = parameter.removeprefix("ITEM_").replace("_", " ").title()
        if not conditions:
            return rule(f"use a {name}", item=parameter)
        if re.sub(r"\s+", "", conditions) == "{IF_GENDER,MON_MALE}":
            return rule(f"use a {name} on a male {parent.title()}", item=parameter)
        if parameter == "ITEM_RAZOR_FANG" and re.sub(r"\s+", "", conditions) == "{IF_TIME,TIME_NIGHT}":
            return rule(f"use a {name} at night", item=parameter)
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


def script_sources(game, shop_stages, item_requirements, starters, order):
    items = {}
    pokemon = defaultdict(list)
    survey = []
    for path in sorted((game / "data/maps").glob("Meridian*/scripts.pory")):
        script = path.read_text()
        if path.parent.name in EVOLUTION_SHOPS:
            shop, stock, clerk = EVOLUTION_SHOPS[path.parent.name]
            stage = shop_stages[path.parent.name]
            mart = re.search(rf"(?m)^mart {stock} \{{\n([\s\S]*?)^\}}", script)
            npc = re.search(rf"(?m)^script {clerk} \{{\n([\s\S]*?)^\}}", script)
            if mart is None or npc is None or not re.search(rf"(?m)^    pokemart\({stock}\)$", npc[1]):
                raise ValueError(f"Could not verify the stock and clerk for {shop}")
            for item in set(re.findall(r"(?m)^    (ITEM_\w+)$", mart[1])) & item_requirements:
                if item not in items or stage < items[item][0]:
                    items[item] = stage, shop
            script = script[:mart.start()] + script[mart.end():]

        expected_gifts = 0
        if path.parent.name == "MeridianLab":
            gift = re.search(r"(?m)^script\(local\) MeridianLab_GiveStarters \{\n([\s\S]*?)^\}", script)
            gate = ("if (flag(FLAG_BADGE04_GET) && (!flag(FLAG_MERIDIAN_GIFT_STARTER_A) "
                    "|| !flag(FLAG_MERIDIAN_GIFT_STARTER_B))) {\n        call(MeridianLab_GiveStarters)")
            if (gift is None or gate not in script
                    or set(re.findall(r"\bSPECIES_(\w+)\b", gift[1])) != set(starters)
                    or gift[1].count("givemon(VAR_0x8006, 15)") != 2):
                raise ValueError("Could not verify Larch's two starter gifts after Badge 4")
            for starter in starters:
                pokemon[starter].append((4, "Larch's lab, one-time Lv. 15 gift if unpicked, after the Signal Badge"))
            expected_gifts = len(starters) + 3  # Two starter gifts and the shared Egg script.
        if path.parent.name in PHASE7_GIFTS:
            stage, source, species = PHASE7_GIFTS[path.parent.name]
            if not all(re.search(rf"\bSPECIES_{name}\b", script) for name in species):
                raise ValueError(f"Could not verify the Phase 7 gift in {path.parent.name}")
            for name in species:
                if name in order:
                    pokemon[name].append((stage, source))
            expected_gifts = 1
        if path.parent.name == CROWN_FERRY_OFFICE:
            npc = re.search(rf"(?m)^script {CROWN_FERRY_CLERK} \{{\n([\s\S]*?)^\}}", script)
            gift = re.search(r"\bgivemon\(SPECIES_LAPRAS,\s*(\d+)\)", npc[1]) if npc else None
            gate = "if (flag(FLAG_MERIDIAN_SURF_RECEIVED) && !flag(FLAG_MERIDIAN_CROWN_LAPRAS_RECEIVED))"
            if gift is None or gate not in npc[1][:gift.start()]:
                raise ValueError("Could not verify the Crown Landing Lapras gift after HM03")
            pokemon["LAPRAS"].append((8, f"Crown Landing Ferry Office (one-time Lv. {gift[1]} gift after Iona gives HM03)"))
            expected_gifts = 1

        # Require explicit source coverage for new gifts, shops, and other sources.
        tokens = set(re.findall(r"\bITEM_\w+\b", script))
        events = json.loads(path.with_name("map.json").read_text())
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
        if path.parent.name == "MeridianHeadlandLedge":
            encounters = re.search(
                r"if \(flag\(FLAG_IS_CHAMPION\)\) \{\s*setwildbattle\(SPECIES_RAYQUAZA, (\d+)\)"
                r"\s*\} else \{\s*setwildbattle\(SPECIES_RAYQUAZA, (\d+)\)", script,
            )
            if encounters is None or "flag(FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN)" not in script:
                raise ValueError("Could not verify the Rayquaza encounter after the arrival scene")
            pokemon["RAYQUAZA"].append((8,
                f"Headland Ledge (Lv. {encounters[2]} after shutdown and arrival, "
                f"Lv. {encounters[1]} after the Hall of Fame)"
            ))
            expected_static_battles = 2
        native_daycare = {"Route117_EventScript_DaycareMan", "Route117_PokemonDayCare_EventScript_DaycareWoman"}
        event_scripts = {event["script"] for event in events["object_events"] if event.get("script")}
        new_daycare_source = any("daycare" in name.lower() for name in event_scripts - native_daycare)
        source_special = re.search(
            r"\bspecial(?:var)?\([^\n]*(?:\b(?!SetDaycareCompatibilityString\b)\w*Daycare|InGameTrade)",
            script, re.I)
        if (item_requirements & tokens or len(gifts) != expected_gifts
                or len(wild_or_trade) != expected_static_battles or new_daycare_source or source_special):
            raise ValueError(f"Model the new availability source in {path.parent.name}")
    return items, pokemon, survey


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
            choices = levels[species]
            low, high = min(choices), max(choices)
            if len(choices) != high - low + 1:
                level_text = ", ".join(map(str, sorted(choices)))
            else:
                level_text = str(low) if low == high else f"{low}–{high}"
            prefix = f"{method}, " if method else ""
            sources[species].append((badges, f"{names[section]} ({prefix}Lv. {level_text}, {rate}%)"))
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


def render(engine, game, order, starters, tables, shop_stages):
    blocks, aliases = engine_species(engine)
    item_config = (engine / "include/config/item.h").read_text()
    held_item_mode = re.search(r"(?m)^#define\s+I_USE_EVO_HELD_ITEMS_FROM_BAG\s+(TRUE|FALSE)\b", item_config)
    if held_item_mode is None:
        raise ValueError("Could not verify the engine's held evolution item setting")
    held_evo_items = set(re.findall(r"\[(ITEM_\w+)\]\s*=\s*\{[^}]*\.fieldUseFunc\s*=\s*EVO_HELD_ITEM_FIELD_FUNC",
                                    (engine / "src/data/items.h").read_text()))
    species_ids = {aliases.get(species, species): species for species in order}
    forms = {species: (base, name) for species, (base, name) in FORMS.items() if base in order}
    names = {}
    incoming = defaultdict(list)
    for source, species in {**species_ids, **{form: form for form in OTHER_EVOLUTION_PARENTS}}.items():
        block = blocks[source]
        names[species] = OTHER_EVOLUTION_PARENTS.get(species) or SPECIES_NAME.search(block)[1]
        for method, parameter, target, conditions in evolution_steps(block):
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
            evolution = describe_evolution(species, method, parameter, conditions, form)
            if method == "EVO_ITEM" and parameter in held_evo_items and held_item_mode[1] == "FALSE":
                evolution = replace(evolution, supported=False)
            incoming[entry].append(evolution)

    wild = wild_sources(engine, tables)
    item_requirements = {rule.item for options in incoming.values() for rule in options if rule.item}
    items, scripted, survey = script_sources(game, shop_stages, item_requirements, starters, order)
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
    for species, locations in scripted.items():
        base[species] = min(badges for badges, _ in wild.get(species, []) + locations)
    by_starter = {starter: evolve_sources({**base, starter: 0}, incoming, items) for starter in starters}
    legacy = evolve_sources(dict.fromkeys(LEGACY_STARTERS, 0), incoming, items)
    reachable = {species: min(stages[species] for stages in by_starter.values() if species in stages)
                 for species in set().union(*by_starter.values())}
    unrestricted = len(set.intersection(*(set(stages) for stages in by_starter.values())))
    fresh_totals = sorted({len(stages) for stages in by_starter.values()})
    per_save = str(fresh_totals[0]) if len(fresh_totals) == 1 else f"{fresh_totals[0]}–{fresh_totals[-1]}"
    lines = [
        "# Meridian regional availability", "",
        "Generated by `python3 scripts/validate-content.py --availability` from the prepared engine and Meridian source.", "",
        "- The report covers a fresh local save through the League route and Ferry Run after the Hall of Fame.",
        "- A zero-badge source may still require clearing the rival battle at the Route 1 gate. Level requirements describe when an evolution can occur and can require substantial training.",
        "- Surf encounters require HM03 from Iona at Crown Landing after the Glacier Badge. Victory Strait also requires shutting down the Drowned Gauge transmitter.",
        f"- {len(wild)} regional species have direct wild sources. {unrestricted} entries can be obtained independently of starter choice. Larch gives the two unpicked starters after the Signal Badge.",
        f"- One fresh save can obtain {per_save} of the {len(order)} entries under the listed conditions.",
        f"- Across all starter choices, {len(reachable)} entries have a fresh-save source. Badge counts below use the earliest stage across those choices.",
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
        "- Trainer sightings can add seen records. Clayturn's Day Care opens after the Kiln Badge. The counts use wild, starter, gift, NPC trade and evolution sources. Link trades are unavailable.",
        "- Wild Wooper and Zigzagoon are their original forms. Wild Shellos are West Sea. Maren trades East Sea Shellos, which evolves into East Sea Gastrodon at Lv. 30. Own Tempo Rockruff and Dusk Lycanroc have no fresh-save source.",
        "- [Non-regional gifts](phase7/GIFTS.md) include Treecko or Torchic at Reedcross, Eevee at Clayturn, the Larvitar Egg on Old Quarry Road, Lileep or Anorith at Bellmouth Museum, the Riolu Egg at Windbreak, and Iona's postgame Beldum.",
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
        details.extend(location for _, location in scripted.get(species, []))
        for rule in options:
            action = f"{names[rule.parent]} → {rule.form + ' form, ' if rule.form else ''}{rule.description}"
            if rule.item and rule.item in items:
                action += f" ({items[rule.item][1]})"
            if rule.earliest(0, items) is None or (rule.parent not in reachable and rule.parent not in legacy):
                action += " (unavailable here)"
            details.append(action)
        if species in reachable:
            stage = reachable[species]
            availability = badge_label(stage)
            early_starters = [names[starter] for starter, stages in by_starter.items() if stages.get(species) == stage]
            if len(early_starters) < len(starters):
                availability += f" · Choose {' or '.join(early_starters)}"
                all_stages = [stages[species] for stages in by_starter.values() if species in stages]
                if len(all_stages) == len(starters) and len(set(all_stages)) == 2:
                    availability += f" · {badge_label(max(all_stages))} otherwise"
        elif species in legacy:
            availability = "Legacy save only"
            if species in LEGACY_STARTERS:
                details.append("Starter in older Meridian builds")
        else:
            availability = "Unavailable in a fresh save"
        if species == "GRENINJA":
            details.append("Larch's starter gains Battle Bond")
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

"""Important places in each town, city and route, for the guide's place list and map pins.

Places come from each location's doors (warp events). Pokémon Centers, Marts and Gyms are always listed.
Other buildings are listed when they hold something a player wants: a gift, a trade, a tutor, a
service or a story stop. Plain houses are left out. CURATED gives the name and a short note for
story and service buildings that the data alone can't describe."""

from __future__ import annotations

import re

# interior map -> (name, note, kind). kind: home, story, service, gift, trade, tutor, entrance
CURATED = {
    "MeridianHome": ("Your house", "Where your journey starts.", "home"),
    "MeridianLab": ("Prof. Larch's Lab", "Choose your first Pokémon here.", "story"),
    "MeridianBreakwaterRivalHouse": ("Rival's house", "Your rival's family home.", "home"),
    "MeridianBreakwaterCottage": ("East cottage", "One-time trade: any Pokémon for a shiny Charmander named Chartard.", "trade"),
    "MeridianReedcrossMenderHouse": ("Mender's House", "The float maker gives you Treecko, Torchic or Mudkip.", "gift"),
    "MeridianCinderShed": ("Kiln Shed", "Read Rusk's shipping list to open the Gym. TM62 Will-O-Wisp inside.", "story"),
    "MeridianClayturnDriversRest": ("Drivers' Rest", "Peta gives you an Eevee.", "gift"),
    "MeridianClayturnDayCare": ("Pokémon Day Care", "Leave two Pokémon to raise, or find an Egg.", "service"),
    "MeridianClayRidgesGate": ("Clay Ridges gate", "Entrance to the Clay Ridges Safari Zone. Opens with the Signal Badge.", "entrance"),
    "MeridianBellmouthOffice": ("Shipping Office", "Show Pell your Cinder Quay receipt.", "story"),
    "MeridianBellmouthMuseum": ("Maritime Museum", "Ina gives you the Exp. Share. Umi revives a fossil after Badge 4.", "gift"),
    "MeridianBellmouthNameRater": ("Name Rater", "Change your Pokémon's nicknames.", "service"),
    "MeridianCopperholdBikeShop": ("Bike Shop", "Get the Mach Bike. The mechanic also has a Larvitar Egg.", "gift"),
    "MeridianCopperholdSchool": ("Trainer School", "Gives you TM55 Volt Switch and an Air Balloon.", "gift"),
    "MeridianCopperholdTutorHouse": ("Tutor House", "Teaches Thunder Punch, Light Screen or Dig.", "tutor"),
    "MeridianWindbreakWatchHouse": ("Watch House", "The lookout saw a light on the ridge and points you north to the mast.", "story"),
    "MeridianSleetfoldHouse3": ("Shepherd's house", "The keeper gives you a Riolu Egg. Bring an open party slot.", "gift"),
    "MeridianCrownLandingChartHouse": ("Chart House", "Iona clears you for Hush Trench.", "story"),
    "MeridianCrownLandingFerryOffice": ("Ferry Office", "Gift Lapras after Iona's clearance.", "gift"),
    "MeridianCrownLandingTutorHouse": ("Move Deleter's house", "Makes a Pokémon forget a move, HMs included. Moves can be relearned any time from the Summary screen.", "service"),
    "MeridianBellmouthStore1F": ("Bellmouth Department Store", "Two floors of items. The stock is listed under Shops below.", "mart"),
    "MeridianCrownLandingMarket": ("Late Market", "Three floors: everyday goods and Loto-ID on 1F, battle goods and vitamins on 2F, TMs and Mints on 3F. The stock is listed under Shops below.", "mart"),
    "MeridianCrownLandingBattleHall": ("Battle Hall", "A preview of the postgame Gauntlet.", "service"),
}

# Doors that lead to postgame areas stay hidden until spoilers are on.
SPOILER_DESTS = {"MeridianRegirockChamber": "Sealed chamber", "MeridianRegisteelChamber": "Sealed chamber",
                 "MeridianRegiceChamber": "Sealed chamber", "MeridianQuarryDeep": "Quarry Deep",
                 "MeridianTrenchHollow": "Trench Hollow"}

# Gate buildings are listed only on the town you enter them from, not again from inside the area.
PARENT_OF = {"MeridianClayRidgesGate": ("MeridianClayturn",)}

KIND_ORDER = {"center": 0, "mart": 1, "gym": 2, "story": 3, "gift": 4, "trade": 5, "tutor": 6,
              "service": 7, "entrance": 8, "home": 9}


def _is_center(name: str) -> bool:
    return bool(re.search(r"(Clinic|Center)$", name))


def _is_mart(name: str) -> bool:
    return bool(re.search(r"(Mart|Shop|Store1F|Market|Supply)$", name)) and "BikeShop" not in name


# Small consumables are not worth a pin: a house that only hands out a Potion is left out.
MINOR_GIFT = re.compile(r"(Potion|Heal|Berry|Ball|Escape Rope|Repel|Ether|Elixir|Revive|Antidote|Awakening|Full Restore)$")


def _place_name(name: str, kind: str) -> str:
    """Builder names like "Bellmouth House B" mean nothing to a player; name the house by what it offers."""
    name = re.sub(r" 1F$", "", name)
    if re.search(r"\bHouse( [A-Z0-9])?$|\b[A-Z][a-z]+ House$", name) and not re.search(r"(Tutor|Hearth|Survey|Brine|Field|Crew|Mender|Pump|Watch|Chart|Ferry)", name):
        return {"trade": "Trade house", "tutor": "Tutor's house"}.get(kind, "Gift house")
    return name


def _title(const: str) -> str:
    return const.split("_", 1)[1].replace("_", " ").title()


def _item_name(const: str, name: str) -> str:
    """TMs and HMs read better with their move: "TM04 Calm Mind"."""
    m = re.match(r"ITEM_(?:TM|HM)_(\w+)$", const or "")
    return f"{name} {m.group(1).replace('_', ' ').title()}" if m and not name.endswith(m.group(1).replace('_', ' ').title()) else name


def _services(script: str) -> list[str]:
    """Plain-language services a building's scripts offer, beyond gifts and trades from the guide data."""
    bits = []
    for sp in sorted(set(re.findall(r"\bgivemon\(\s*(SPECIES_\w+)", script))):
        bits.append(f"Gift Pokémon: {_title(sp)}.")
    if re.search(r"\bgiveegg\(", script):
        bits.append("Gives an Egg. Bring an open party slot.")
    if re.search(r"ChooseMonForMoveTutor|MoveTutor\b|special\(\w*Tutor", script):
        bits.append("Move tutor.")
    return bits


def _block(script: str, name: str) -> str:
    """A script's body plus the local scripts it calls or jumps to."""
    m = re.search(r"script(?:\(local\))?\s+" + re.escape(name) + r"\s*\{(.*?)\n\}", script, re.S)
    if not m:
        return ""
    body = m.group(1)
    for sub in re.findall(r"\b(?:call|goto)\(\s*(\w+)\s*\)", body):
        if sub != name:
            sm = re.search(r"script(?:\(local\))?\s+" + re.escape(sub) + r"\s*\{(.*?)\n\}", script, re.S)
            if sm:
                body += sm.group(1)
    return body


KEY_GIFTS = ("ITEM_OLD_ROD", "ITEM_GOOD_ROD", "ITEM_SUPER_ROD", "ITEM_MACH_BIKE", "ITEM_ACRO_BIKE", "ITEM_EXP_SHARE",
             "ITEM_ITEMFINDER", "ITEM_DOWSING_MACHINE", "ITEM_WAILMER_PAIL", "ITEM_HM_SURF", "ITEM_VS_SEEKER")


def _outdoor_npcs(mname, raw_maps, trades, items):
    """People standing on the location's own map who trade, give Pokémon, Eggs, key items or TMs."""
    d = raw_maps[mname]["json"]
    if d.get("map_type") in ("MAP_TYPE_INDOOR",):
        return []
    script = raw_maps[mname]["script"]
    names = {i.get("item"): _item_name(i.get("item"), i["name"]) for i in items if i.get("item")}
    out = []
    for obj in d.get("object_events", []) or []:
        if obj.get("graphics_id") == "OBJ_EVENT_GFX_ITEM_BALL" or obj.get("trainer_type", "TRAINER_TYPE_NONE") != "TRAINER_TYPE_NONE":
            continue
        body = _block(script, obj.get("script", ""))
        if not body:
            continue
        coords = [obj["x"], obj["y"]]
        if re.search(r"\bingame_trade\(", body):
            t = next((t for t in trades if t.get("map") == mname), None)
            note = f"Trade: {t.get('request_name') or 'a Pokémon'} for {t.get('receive_name')}." if t else "Offers a trade."
            out.append({"name": "Trader", "kind": "trade", "note": note, "coords": coords})
            continue
        bits = _services(body)
        gifts = [g for g in re.findall(r"\bgiveitem\(\s*(ITEM_\w+)", body) if g in KEY_GIFTS or g.startswith(("ITEM_TM", "ITEM_HM"))]
        for g in dict.fromkeys(gifts):
            nm = names.get(g, _title(g))
            bits.append(f"Gives you {nm}." if nm.startswith(("TM", "HM")) else f"Gives you the {nm}.")
        if bits:
            first = bits[0]
            kind = "gift"
            if gifts:
                name = names.get(gifts[0], _title(gifts[0]))
            elif first.startswith("Gift Pokémon"):
                name = first.removeprefix("Gift Pokémon: ").rstrip(".") + " gift"
            else:
                name = "Egg giver" if "Egg" in first else "Tutor"
            pin = {"name": name, "kind": kind, "note": " ".join(bits), "coords": coords}
            if re.search(r"\bflag\(\s*FLAG_(IS_CHAMPION|SYS_GAME_CLEAR)\s*\)", body):
                pin["note"] += " After the Hall of Fame."
                pin["spoiler"] = True
            out.append(pin)
    return out


def build_places(mname, raw_maps, id_to_map, prog_meta, display, shops, trades, items, gyms):
    """Return the numbered place list for one guide location."""
    d = raw_maps[mname]["json"]
    out, seen = [], set()
    for w in d.get("warp_events", []) or []:
        dest = id_to_map.get(w.get("dest_map", ""))
        if not dest or dest == mname or dest in seen:
            continue
        seen.add(dest)
        dj = raw_maps[dest]["json"]
        script = raw_maps[dest]["script"]
        coords = [w["x"], w["y"]]
        spoiler = dest in SPOILER_DESTS
        if dest in prog_meta:
            # Another guide stop: list caves and story buildings you enter from here, not the way back out.
            if d.get("map_type") in ("MAP_TYPE_INDOOR", "MAP_TYPE_UNDERGROUND") or dj.get("map_type") not in ("MAP_TYPE_INDOOR", "MAP_TYPE_UNDERGROUND"):
                continue
            out.append({"name": _place_name(display.get(dest, dest), "entrance"), "kind": "entrance", "note": "Entrance. See its own page.",
                        "coords": coords, "link": dest, "spoiler": spoiler or prog_meta[dest][3]})
            continue
        if dest in SPOILER_DESTS:
            out.append({"name": SPOILER_DESTS[dest], "kind": "entrance", "note": "A postgame area.", "coords": coords, "spoiler": True})
            continue
        has_mart = bool(re.search(r"\bpokemart\s*\(", script))
        dest_items = [_item_name(i.get("item"), i["name"]) for i in items
                      if i.get("map") == dest and i.get("kind") == "NPC Gift / Reward" and not MINOR_GIFT.search(i["name"])]
        dest_trades = [t for t in trades if t.get("map") == dest]
        if _is_center(dest):
            note = "Heal your team and use the PC."
            if has_mart:
                note += " The Mart counter is inside, too."
            if dest_items:
                note += " Free " + ", ".join(dest_items) + " inside."
            out.append({"name": "Pokémon Center" + (" and Mart" if has_mart else ""), "kind": "center", "note": note, "coords": coords})
            continue
        if "Gym" in dest and dj.get("map_type") == "MAP_TYPE_INDOOR":
            g = next((g for g in gyms if g.get("map") == mname), None)
            note = f"Leader {g['name']}, {g['specialty']} type. Win the {g['badge_label'].split(': ')[-1]}. Prize: {g['reward']}." if g else "Pokémon Gym."
            out.append({"name": "Pokémon Gym", "kind": "gym", "note": note, "coords": coords})
            continue
        if dest in CURATED and CURATED[dest][2] == "mart":
            name, note, kind = CURATED[dest]
            out.append({"name": name, "kind": kind, "note": note, "coords": coords})
            continue
        if _is_mart(dest) or (has_mart and dest not in CURATED):
            shop = next((s for s in shops if s.get("map") == dest), None)
            out.append({"name": shop["name"] if shop else display.get(dest, "Poké Mart"), "kind": "mart", "note": "Buy items. The stock is listed under Shops below.", "coords": coords})
            continue
        if dest in CURATED:
            name, note, kind = CURATED[dest]
            if kind == "entrance" and dj.get("map_type") == "MAP_TYPE_INDOOR" and mname not in PARENT_OF.get(dest, (mname,)):
                continue
            out.append({"name": name, "kind": kind, "note": note, "coords": coords, "spoiler": spoiler})
            continue
        bits = _services(script)
        if dest_items:
            bits.append("Gift: " + ", ".join(dest_items) + ".")
        for t in dest_trades:
            want = t.get("request_name") or "a Pokémon"
            bits.append(f"Trade: {want} for {t.get('receive_name')}.")
        if bits:
            kind = "trade" if dest_trades and not dest_items else "gift"
            out.append({"name": _place_name(display.get(dest, dest), kind), "kind": kind, "note": " ".join(bits), "coords": coords})
    out.extend(_outdoor_npcs(mname, raw_maps, trades, items))
    out.sort(key=lambda p: (KIND_ORDER.get(p["kind"], 9), p["coords"][1], p["coords"][0]))
    for n, p in enumerate(out, 1):
        p["n"] = n
        p.setdefault("spoiler", False)
    return out

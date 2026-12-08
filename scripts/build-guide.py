#!/usr/bin/env python3
"""Generate the offline Bulbapedia-style Pokémon Meridian Player's Guide.

Reads all compiled game tables (species stats, types, abilities, learnsets,
moves, items, type chart, trainers, Frontier Brains, and shop stocks) directly
from the built `pokeemerald.gba` + `pokeemerald.elf`, and pairs them with repo
map layouts, event scripts, availability data, and walkthrough prose.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _ensure_arm_toolchain_on_path() -> None:
    if shutil.which("arm-none-eabi-gcc"):
        return
    tools_dir = ROOT / ".local/tools"
    if tools_dir.is_dir():
        for bin_dir in sorted(tools_dir.glob("arm-gnu-toolchain*/bin")):
            if (bin_dir / "arm-none-eabi-gcc").is_file():
                os.environ["PATH"] = f"{bin_dir}:{os.environ.get('PATH', '')}"
                return

from guide.extract import VARIABLE_POWER_EFFECTS, extract_all
from guide.maps import render_guide_maps
from guide.site import write_site


def verify_integrity(
    data: dict,
    audit: dict,
    out_dir: Path,
    *,
    check_maps: bool,
    check_sprites: bool,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    checks: list[str] = []

    reg_count = data["meta"]["regional_dex_count"]
    dex_header = (ROOT / "game/include/constants/meridian_dex.h").read_text()
    expected = re.search(r"(?m)^#define MERIDIAN_DEX_EXPECTED_COUNT (\d+)$", dex_header)
    if expected is None:
        errors.append("Regional Pokédex header is missing the expected count")
    elif reg_count != int(expected[1]):
        errors.append(f"Expected {expected[1]} regional Pokédex entries, got {reg_count}")
    if len(data["bosses"]["gyms"]) != 8:
        errors.append(f"Expected 8 Gym Leaders, got {len(data['bosses']['gyms'])}")
    if len(data["bosses"]["league"]) != 5:
        errors.append(f"Expected 5 League seats, got {len(data['bosses']['league'])}")
    if len(data["bosses"]["brains"]) != 7:
        errors.append(f"Expected 7 Frontier Brains, got {len(data['bosses']['brains'])}")
    if data["meta"]["placed_tms"] != 55:
        errors.append(f"Expected 55 placed TMs, got {data['meta']['placed_tms']}")
    checks.append(f"Counts: {reg_count} regional dex, 8 Gyms, 5 League, 7 Brains, {data['meta']['placed_tms']} TMs + {data['meta']['placed_hms']} HMs")

    # 1. No species has any 0 base stat
    loc_ids = {l["id"] for l in data["locations"]}
    zero_stat_species = []
    for s in data["species"]:
        bad_stats = [k for k, v in s["stats"].items() if v <= 0]
        if bad_stats:
            zero_stat_species.append((s["key"], bad_stats))
        if check_sprites and (not s["sprite"] or not (out_dir / s["sprite"]).exists()):
            errors.append(f"Missing sprite for {s['key']}: {s['sprite']}")
        for loc in s["locations"]:
            if loc["map"] not in loc_ids:
                errors.append(f"Species {s['key']} links to unknown location {loc['map']}")
    if zero_stat_species:
        errors.append(f"Species with 0 base stat: {zero_stat_species[:5]}")
    else:
        checks.append(f"Base stats: 0/{len(data['species'])} species have any zero base stat")

    # 2. No damaging move has power <= 1 unless genuinely variable
    compiled_moves = audit["moves"]
    bad_moves = []
    variable_count = 0
    for mv in compiled_moves.values():
        if mv["category"] != "Status":
            if mv["variable_power"]:
                variable_count += 1
                if mv["effect"] not in VARIABLE_POWER_EFFECTS and mv["index"] < 848:
                    bad_moves.append((mv["id"], mv["raw_power"], mv["effect"]))
            elif mv["raw_power"] <= 1 or not mv["power"]:
                bad_moves.append((mv["id"], mv["raw_power"], mv["effect"]))
    if bad_moves:
        errors.append(f"Non-variable damaging moves with power <= 1: {bad_moves[:10]}")
    else:
        checks.append(f"Moves: 0 invalid zero/1-power damaging moves across {len(compiled_moves)} compiled moves ({variable_count} variable-power moves rendered as '—')")

    # Ensure no rendered move entry anywhere in guide data leaks power == 1
    leaked_one = []
    for s in data["species"]:
        for m in s["level_up"] + s["tms"]:
            if m["category"] != "Status" and m["power"] == 1:
                leaked_one.append((s["key"], m["name"]))
    for t in data["tms"]:
        if t["category"] != "Status" and t["power"] == 1:
            leaked_one.append((t["code"], t["move_name"]))
    if leaked_one:
        errors.append(f"Damaging moves leaked raw power=1 into display: {leaked_one[:10]}")

    # 3. Spot-check >= 10 known Gen 9 compiled values directly against ROM tables
    move_spot_checks = [
        ("MOVE_FLAMETHROWER", "Fire", "Special", 90, 100, 15),
        ("MOVE_ICE_BEAM", "Ice", "Special", 90, 100, 10),
        ("MOVE_HYDRO_PUMP", "Water", "Special", 110, 80, 5),
        ("MOVE_WING_ATTACK", "Flying", "Physical", 60, 100, 35),
        ("MOVE_GIGA_DRAIN", "Grass", "Special", 75, 100, 10),
        ("MOVE_PLAY_ROUGH", "Fairy", "Physical", 90, 90, 10),
    ]
    for mv_id, exp_type, exp_cat, exp_pwr, exp_acc, exp_pp in move_spot_checks:
        mv = compiled_moves.get(mv_id)
        if not mv or (mv["type"], mv["category"], mv["power"], mv["accuracy"], mv["pp"]) != (exp_type, exp_cat, exp_pwr, exp_acc, exp_pp):
            errors.append(f"Spot-check failed for {mv_id}: got {mv}")
    checks.append("Move spot-checks (6/6): Flamethrower 90/100/15, Ice Beam 90/100/10, Hydro Pump 110/80/5, Wing Attack 60/100/35, Giga Drain 75/100/10, Play Rough 90/90/10")

    sp_by_key = {s["key"]: s for s in data["species"]}
    species_spot_checks = [
        ("PELIPPER", ["Water", "Flying"], (60, 50, 100, 95, 70, 65), None),
        ("AZUMARILL", ["Water", "Fairy"], (100, 50, 80, 60, 80, 50), None),
        ("ARCANINE", ["Fire"], (90, 110, 80, 100, 80, 95), None),
        ("STARAPTOR", ["Normal", "Flying"], (85, 120, 70, 50, 60, 100), None),
        ("MUDKIP", ["Water"], (50, 70, 50, 50, 50, 40), "Swift Swim"),
    ]
    for sp_k, exp_types, exp_stats, exp_ha in species_spot_checks:
        sp = sp_by_key.get(sp_k)
        if not sp:
            errors.append(f"Spot-check missing species {sp_k}")
            continue
        got_stats = tuple(sp["stats"][k] for k in ("hp", "atk", "def", "spa", "spd", "spe"))
        if sp["types"] != exp_types or got_stats != exp_stats:
            errors.append(f"Spot-check failed for {sp_k}: types={sp['types']} stats={got_stats}")
        if exp_ha:
            has = [a["name"] for a in sp["abilities"] if a["hidden"]]
            if exp_ha not in has:
                errors.append(f"Spot-check failed for {sp_k} Hidden Ability: expected {exp_ha}, got {has}")
    checks.append("Species spot-checks (5/5): Pelipper 60/50/100/95/70/65, Azumarill 100/50/80/60/80/50 Water/Fairy, Arcanine 90/110/80/100/80/95, Staraptor 85/120/70/50/60/100, Mudkip HA Swift Swim")

    # Item prices & TM counters
    compiled_items = audit["items"]
    price_checks = [
        ("ITEM_HYPER_POTION", 1500),
        ("ITEM_REVIVE", 2000),
        ("ITEM_TM_FIRE_BLAST", 5500),
        ("ITEM_TM_DAZZLING_GLEAM", 3000),
    ]
    for ic, exp_p in price_checks:
        got_p = compiled_items.get(ic, {}).get("price")
        if got_p != exp_p:
            errors.append(f"Spot-check price failed for {ic}: expected {exp_p}, got {got_p}")
    shops_by_id = {sh["id"]: sh for sh in data["shops"]}
    if len(shops_by_id.get("BellmouthStore2F_TMStock", {}).get("stock", [])) != 8:
        errors.append("BellmouthStore2F_TMStock should have 8 TMs")
    if len(shops_by_id.get("MeridianCrownLandingMarket3F_TMStock", {}).get("stock", [])) != 9:
        errors.append("MeridianCrownLandingMarket3F_TMStock should have 9 TMs")
    if "MeridianColdrunSupplyStock" not in shops_by_id:
        errors.append("MeridianColdrunSupplyStock (Coldrun Mart & Clinic) missing from shops")
    if not any(b["id"] == "TRAINER_MERIDIAN_RIG_CHIEF" for b in data["bosses"]["story"]):
        errors.append("TRAINER_MERIDIAN_RIG_CHIEF missing from bosses['story']")
    if not any(d["flag"] == "FLAG_DAILY_PICKED_LOTO_TICKET" for d in data["daily_events"]):
        errors.append("FLAG_DAILY_PICKED_LOTO_TICKET missing from daily_events")
    checks.append("Economy & TM counters: Hyper Potion ₽1,500, Revive ₽2,000, Fire Blast ₽5,500, Bellmouth TM Counter (8), Crown TM Counter (9), Coldrun Mart & Clinic, Rig Chief, Daily Lottery")

    if check_maps:
        for loc in data["locations"]:
            if not (out_dir / loc["map_image"]).exists():
                errors.append(f"Missing rendered map PNG for {loc['id']}")

    # Type chart Gen 9 invariants
    tc = data["type_chart"]["matrix"]
    if tc["Normal"]["Ghost"] != 0.0 or tc["Fairy"]["Dragon"] != 2.0 or tc["Steel"]["Fairy"] != 2.0:
        errors.append("Type chart failed Gen 9 sanity invariants")
    else:
        checks.append("Type chart: Gen 9 invariants verified (Normal->Ghost 0x, Fairy->Dragon 2x, Steel->Fairy 2x)")

    for tm in data["tms"]:
        if not tm["move_name"]:
            errors.append(f"TM {tm['item']} missing move name")
        if tm["compatible_count"] <= 0:
            errors.append(f"TM {tm['code']} ({tm['move_name']}) has 0 compatible regional Pokémon")

    for sh in data["shops"]:
        if not sh["stock"]:
            errors.append(f"Shop {sh['name']} has empty stock")

    # 4. Verify no wrapped-line hyphen-space artifacts ("snow-and- wind", "Electric- type", etc.)
    bad_wraps = []
    def _scan_wraps(text: str, where: str) -> None:
        if not text:
            return
        for bad in ("snow-and- wind", "Electric- type", "Fire- type", "Water- type", "pond- dwelling", "stream- beds", "battle- ready"):
            if bad in text:
                bad_wraps.append((where, bad))
    for s in data["species"]:
        _scan_wraps(s.get("description", ""), f"species:{s['key']}")
    for it in data["items"]:
        _scan_wraps(it.get("description", ""), f"item:{it['item']}")
    for tm in data["tms"]:
        _scan_wraps(tm.get("description", ""), f"tm:{tm['code']}")
    for sh in data["shops"]:
        for st in sh["stock"]:
            _scan_wraps(st.get("description", ""), f"shop:{sh['id']}:{st.get('id') or st.get('name')}")
    if bad_wraps:
        errors.append(f"Wrapped-line hyphen artifacts remain: {bad_wraps[:10]}")
    else:
        checks.append("Text wrapping: 0 hyphen-newline artifacts across species, items, TMs, and shops")

    # 5. Verify starter-only Battle Bond notes on the Froakie line
    missing_bb = [
        k for k in ("FROAKIE", "FROGADIER", "GRENINJA", "GRENINJA_BATTLE_BOND")
        if not (sp_by_key.get(k) or {}).get("ability_note") or "Battle Bond" not in (sp_by_key[k]["ability_note"])
    ]
    frogadier_evos = {e["to"] for e in (sp_by_key.get("FROGADIER") or {}).get("evolutions", [])}
    if missing_bb or "GRENINJA_BATTLE_BOND" not in frogadier_evos:
        errors.append(f"Froakie-line Battle Bond notes/links incomplete: missing={missing_bb}, frogadier_evos={sorted(frogadier_evos)}")
    else:
        checks.append("Froakie line: starter-only Battle Bond notes present on all 4 entries + Frogadier->Battle Bond link")

    # 6. Verify Gym Leader preparation & type-coverage tips (obtainable-only)
    gym_by_name = {g["name"].lower(): g for g in data["bosses"]["gyms"]}
    missing_tips = [g["name"] for g in data["bosses"]["gyms"] if not g.get("prep_tip")]
    bad_species_tips = [
        g["name"] for g in data["bosses"]["gyms"]
        if any(bad in g.get("prep_tip", "").lower() for bad in ("shinx", "luxio", "luxray", "pass tunnel", "signal tower"))
    ]
    required_terms = {
        "tilda": ("Shellos", "Tympole", "Rock Tomb", "Dig"),
        "orrin": ("Geodude", "Makuhita", "Hard Stone"),
        "corwin": ("Manectric", "Thunderbolt", "Magnet"),
        "petra": ("Hariyama", "Magneton", "Sitrus Berry"),
    }
    missing_terms = []
    for lname, terms in required_terms.items():
        tip = (gym_by_name.get(lname) or {}).get("prep_tip", "")
        for term in terms:
            if term not in tip:
                missing_terms.append((lname, term))
    if missing_tips or bad_species_tips or missing_terms:
        errors.append(
            f"Gym prep tips check failed: missing={missing_tips}, unobtainable={bad_species_tips}, missing_terms={missing_terms}"
        )
    else:
        checks.append("Gym prep tips: all 8 Leaders have obtainable-only coverage tips (Tilda/Orrin/Corwin/Petra Queue D verified)")

    # Link and party sweep (Vic, 2026-12-06): every Pokémon the guide links to has a page and a
    # sprite, every trainer Pokémon shows its types and some moves, and no page shows a dash.
    sp_keys = {s["key"] for s in data["species"]}
    extra = data.get("extra_species", {})
    extra_sprites = data.get("extra_sprites", {})
    linked: dict[str, str] = {}

    def _walk(x, where):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("species_key", "receive_species") and isinstance(v, str) and v:
                    linked.setdefault(v, where)
                _walk(v, where)
        elif isinstance(x, list):
            for v in x:
                _walk(v, where)

    for top in ("locations", "bosses", "gifts", "trades"):
        _walk(data.get(top), top)
    no_page = sorted(k for k in linked if k not in sp_keys and k not in extra)
    if no_page:
        errors.append(f"Pokémon linked with no guide page: {', '.join(no_page[:8])}")
    if check_sprites:
        no_sprite = sorted(k for k in linked if k not in sp_keys and k not in extra_sprites)
        if no_sprite:
            errors.append(f"Pokémon linked with no sprite: {', '.join(no_sprite[:8])}")
    party_mons = [m for l in data["locations"] for tr in l.get("trainers", []) for m in tr["party"]]
    party_mons += [m for k in ("gyms", "rivals", "story", "league", "rematches") for tr in data["bosses"][k] for m in tr["party"]]
    bare = [m["species"] for m in party_mons if not m.get("types") or not m.get("moves")]
    if bare:
        errors.append(f"Trainer Pokémon with no types or no moves: {', '.join(bare[:8])}")
    js_blob = (out_dir / "data/guide_data.js").read_text(encoding="utf-8")
    dash_hits = len(re.findall("[\u2013\u2014]", js_blob))
    if dash_hits:
        errors.append(f"{dash_hits} em or en dashes in the guide data")
    checks.append(f"Links and parties: {len(linked)} linked Pokémon all have pages and sprites; "
                  f"{len(party_mons)} trainer Pokémon all show types and moves; 0 dashes")

    return errors, checks


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / ".local/guide",
                        help="Output directory for the generated static site (default: .local/guide)")
    parser.add_argument("--engine", type=Path, default=ROOT / ".local/engine",
                        help="Path to prepared pokeemerald-expansion checkout (read-only)")
    parser.add_argument("--rom", type=Path, default=None,
                        help="Path to built pokeemerald.gba (default: <engine>/pokeemerald.gba)")
    parser.add_argument("--elf", type=Path, default=None,
                        help="Path to built pokeemerald.elf (default: <engine>/pokeemerald.elf)")
    parser.add_argument("--skip-maps", action="store_true", help="Skip rendering map PNGs")
    parser.add_argument("--skip-sprites", action="store_true", help="Skip exporting Pokémon sprite PNGs")
    args = parser.parse_args()
    _ensure_arm_toolchain_on_path()

    out_dir = args.out.resolve()
    engine = args.engine.resolve()
    rom_path = (args.rom or (engine / "pokeemerald.gba")).resolve()
    elf_path = (args.elf or (engine / "pokeemerald.elf")).resolve()
    sprites_dir = None if args.skip_sprites else out_dir / "assets/sprites"

    print(f"Extracting compiled game data from {rom_path} + {elf_path} ...")
    data, audit = extract_all(engine, rom_path, elf_path, sprites_dir)

    rendered_maps = 0
    if not args.skip_maps:
        print(f"Rendering {len(data['locations'])} Meridian maps ...")
        rendered_maps = render_guide_maps(
            engine,
            [l["id"] for l in data["locations"]],
            out_dir / "assets/maps",
            out_dir / "assets",
        )
        from guide.puzzles import render_all as render_puzzles
        print("Drawing Gym puzzle routes ...")
        render_puzzles(engine, out_dir / "assets/puzzles")

    print(f"Writing offline static site to {out_dir} ...")
    write_site(data, out_dir)

    errors, checks = verify_integrity(
        data, audit, out_dir,
        check_maps=not args.skip_maps,
        check_sprites=not args.skip_sprites,
    )
    if errors:
        print("INTEGRITY CHECK FAILED:", file=sys.stderr)
        for e in errors[:20]:
            print("  -", e, file=sys.stderr)
        return 1

    m = data["meta"]
    print(
        f"PASS: Built Meridian Player's Guide at {out_dir}/index.html\n"
        f"  ROM SHA-256:      {m['rom_sha256']}\n"
        f"  ELF SHA-256:      {m['elf_sha256']}\n"
        f"  Regional Pokédex: {m['regional_dex_count']} (+{len(data['species']) - m['regional_dex_count']} forms)\n"
        f"  Locations:        {m['guide_locations']} ({rendered_maps} rendered PNGs)\n"
        f"  Trainers:         {m['total_trainers']} (8 Gyms, 5 League, {len(data['bosses']['rematches'])} Rematch Hall, 7 Brains)\n"
        f"  Shops / TMs:      {m['total_shops']} marts, {m['placed_tms']} TMs + {m['placed_hms']} HMs, {len(data['trades'])} trades, {m['total_hidden_items']} hidden items\n"
        f"  Integrity checks:"
    )
    for c in checks:
        print(f"    [OK] {c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

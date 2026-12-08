#!/usr/bin/env python3
"""Estimate Gym arrival levels for the current game, pilot, and expansion plan."""

from __future__ import annotations

import argparse
from bisect import bisect_right
from dataclasses import dataclass
from functools import cache
import json
from pathlib import Path
import random
import re
from statistics import median_low

from availability import engine_species


ENGINE = Path(__file__).resolve().parents[1] / ".local/engine"
SAMPLES = 2_000
REQUIRED_TRAINERS = {"Wrackyard Venn", "Mack", "Relay HQ Guard", "Relay HQ Rusk", "Copperline Lis", "Tess"}


@dataclass(frozen=True)
class Stretch:
    leader: str
    # An encounter habitat, when present, is followed by that section's trainers.
    route: tuple[tuple[str | None, tuple[str, ...]], ...]
    before_route: tuple[str, ...] = ()
    after_route: tuple[str, ...] = ()


STRETCHES = (
    Stretch("Orrin", (("Kiln Road", ("Mara",)),)),
    Stretch("Renn", (("Foghorn Walk", ("Olin", "Leda")),)),
    Stretch("Halda", (("Wrackyard", ("Wrackyard Venn", "Dax", "Mack",
                                  # Copperhold relay HQ, then the Gym juniors.
                                  "Relay HQ Worker 1", "Relay HQ Worker 2", "Relay HQ Worker 3",
                                  "Relay HQ Guard", "Relay HQ Rusk", "Luce", "Junior Halda Coil",
                                  "Junior Halda Mica", "Junior Halda Ohm")),)),
    Stretch("Corwin", (("Copperline", ("Bram", "Copperline Thane", "Copperline Rho", "Copperline Wren",
                                    "Copperline Lis", "Copperline Avery", "Copperline Rowan",
                                    "Copperline Perrin",
                                    # Highmoor Gym juniors.
                                    "Nila", "Junior Corwin Finch", "Junior Corwin Shear",
                                    "Junior Corwin Kite", "Junior Corwin Eider")),)),
    Stretch("Petra", (("Cloudstep Path", ("Tess", "Runa")), ("Coldrun Icehouse", ("Skye",)))),
)


PILOT = (
    Stretch("Orrin", (("Kiln Road", ("Kiln Ivo", "Kiln Beck", "Kiln Nell", "Kiln Sal", "Kiln Edda")),),
            after_route=("Mara", "Gym Rue", "Gym Nico")),
    Stretch("Renn", (("Foghorn Walk", ("Olin", "Foghorn Alba", "Foghorn Bess")),),
            before_route=("Sluice Moss", "Sluice Jory", "Sluice Tamsin", "Sluice Wick", "Sluice Arden"),
            after_route=("Leda",)),
)
PILOT_REQUIRED = {"Kiln Ivo", "Sluice Jory", "Sluice Arden"}
DRAFTS = ENGINE.parents[1] / "docs/pilot"


def identifier(name):
    return re.sub(r"[^A-Z0-9]+", "_", name.upper()).strip("_")


def trainer_teams(*draft_parties):
    sources = (ENGINE / "src/data/trainers.party", *draft_parties)
    party = "\n".join(path.read_text() for path in sources)
    fields = re.split(r"(?m)^=== TRAINER_MERIDIAN_(\w+) ===\s*\n", party)
    teams = {}
    for trainer, block in zip(fields[1::2], fields[2::2]):
        mons = re.findall(r"(?m)^([^\n]+)\nLevel: (\d+)$", block)
        teams[trainer] = []
        for head, level in mons:
            species = head.partition(" @ ")[0].strip()
            nickname = re.fullmatch(r".+ \(([^()]+)\)", species)
            teams[trainer].append((identifier(nickname[1] if nickname else species), int(level)))
    return teams


def expansion_stretches(teams):
    plan = json.loads((DRAFTS / "expansion-curve.json").read_text())
    required = set()
    stretches = []
    for gym in plan:
        leader = gym["leader"]
        sections = []
        for section in gym["sections"]:
            names = list(section.get("trainers", ()))
            required.update(section.get("required", ()))
            for index, party in enumerate(section.get("draft", ())):
                name = f"{leader} {section['name']} {index + 1}"
                teams[identifier(name)] = party
                names.append(name)
                if index < section.get("required_drafts", 0):
                    required.add(name)
            sections.append((section.get("habitat"), tuple(names)))
        stretches.append(Stretch(leader, tuple(sections)))
    return stretches, required


def wild_tables():
    data = json.loads((ENGINE / "src/data/wild_encounters.json").read_text())
    group = next(group for group in data["wild_encounter_groups"] if group["for_maps"])
    rates = next(field["encounter_rates"] for field in group["fields"]
                 if field["type"] == "land_mons")
    tables = {}
    for entry in group["encounters"]:
        name = entry.get("map", "")
        # Model the default habitat for each map.
        if (not name.startswith("MAP_MERIDIAN_") or "land_mons" not in entry
                or entry["base_label"].endswith("_Night")):
            continue
        outcomes = []
        weights = []
        slots = entry["land_mons"]["mons"]
        if len(slots) != len(rates):
            raise ValueError(f"Wrong number of land encounter slots for {name}")
        for slot, rate in zip(slots, rates):
            levels = range(slot["min_level"], slot["max_level"] + 1)
            for level in levels:
                outcomes.append((slot["species"].removeprefix("SPECIES_"), level))
                weights.append(rate / len(levels))
        tables[name.removeprefix("MAP_MERIDIAN_")] = outcomes, weights
    return tables


def load_experience():
    """Use the configured species yields and the exact integer scale table."""
    configs = {
        "general": {"GEN_LATEST": "GEN_9"},
        "battle": {"B_SCALED_EXP": "GEN_LATEST", "B_SPLIT_EXP": "GEN_LATEST",
                   "B_TRAINER_EXP_MULTIPLIER": "GEN_LATEST"},
        "pokemon": {"P_UPDATED_EXP_YIELDS": "GEN_LATEST"},
        "caps": {"B_EXP_CAP_TYPE": "EXP_CAP_NONE"},
        "item": {"I_EXP_SHARE_FLAG": "FLAG_MERIDIAN_EXP_SHARE", "I_EXP_SHARE_ITEM": "GEN_6"},
    }
    for file, settings in configs.items():
        text = (ENGINE / f"include/config/{file}.h").read_text()
        for name, expected in settings.items():
            if not re.search(rf"(?m)^#define\s+{name}\s+{expected}\b", text):
                raise ValueError(f"Update the model for the current {name} setting")

    blocks, aliases = engine_species(ENGINE)
    yield_pattern = re.compile(r"\.expYield\s*=\s*([^,]+)")
    current_yield = re.compile(r"\(P_UPDATED_EXP_YIELDS >= GEN_[1-9]\) \? (\d+) : \d+")

    @cache
    def base_yield(species):
        field = yield_pattern.search(blocks[aliases.get(species, species)])[1].strip()
        if field.isdecimal():
            return int(field)
        match = current_yield.fullmatch(field)
        if match is None:
            raise ValueError(f"Unhandled EXP yield for {species}: {field}")
        return int(match[1])

    battle_source = (ENGINE / "src/battle_script_commands.c").read_text()
    initializer = battle_source.split("sExperienceScalingFactors[] =", 1)[1].split("};", 1)[0]
    factors = tuple(map(int, re.findall(r"\d+", initializer)))

    def award(foe, recipient_level, *, shared=False):
        species, foe_level = foe
        base = base_yield(species) * foe_level // 5
        if shared:
            base = max(1, base // 2)
        return base * factors[2 * foe_level + 10] // factors[foe_level + recipient_level + 10] + 1

    return award


# All three current starters use Medium Slow growth and keep it after evolving.
def medium_slow(level):
    return 6 * level**3 // 5 - 15 * level**2 + 100 * level - 140


LEVEL_FLOORS = [0, 1, *(medium_slow(level) for level in range(2, 101))]


def level_at(experience):
    return bisect_right(LEVEL_FLOORS, experience) - 1


def project(stretches, start, members, wild_count, optionals, teams, wild, award, *, gym_switch=False, exp_share=False, required=REQUIRED_TRAINERS):
    rng = random.Random(20261119)
    arrivals = [[] for _ in stretches]
    habitats_per_stretch = [sum(habitat is not None for habitat, _ in stretch.route) for stretch in stretches]
    for _ in range(SAMPLES):
        experience = [LEVEL_FLOORS[start]] * members
        turn = 0

        def gain(foes, switch_first=False):
            nonlocal turn
            for index, foe in enumerate(foes):
                participants = {turn % members}
                if switch_first and index == 0:
                    participants.add((turn + 1) % members)
                for recipient in range(members):
                    shared = recipient not in participants
                    if exp_share or not shared:
                        level = level_at(experience[recipient])
                        if level < 100:
                            experience[recipient] += award(foe, level, shared=shared)
                turn += 1

        def fight(trainers):
            for trainer in trainers:
                if optionals or trainer in required:
                    gain(teams[identifier(trainer)])

        for index, stretch in enumerate(stretches):
            fight(stretch.before_route)
            count, remainder = divmod(wild_count, habitats_per_stretch[index])
            for habitat, trainers in stretch.route:
                if habitat is not None:
                    outcomes, weights = wild[identifier(habitat)]
                    gain(rng.choices(outcomes, weights, k=count + (remainder > 0)))
                    remainder -= 1
                fight(trainers)
            fight(stretch.after_route)
            arrivals[index].append(sorted(map(level_at, experience)))
            gain(teams[identifier(stretch.leader)], switch_first=gym_switch)
    return arrivals


def print_budgets(teams, wild, award):
    print("One active Pokémon at a fixed reference level")
    print("Leader | Ace | Recipient | Required EXP | Optional EXP | Weighted wild EXP per win")
    for stretch, reference in zip(STRETCHES, (20, 23, 27, 32, 37)):
        leader_team = teams[identifier(stretch.leader)]
        required = []
        optional = []
        habitats = []
        for habitat, names in stretch.route:
            for name in names:
                total = sum(award(foe, reference) for foe in teams[identifier(name)])
                trainers = required if name in REQUIRED_TRAINERS else optional
                trainers.append(f"{name} {total}")
            outcomes, weights = wild[identifier(habitat)]
            mean = sum(award(foe, reference) * weight
                       for foe, weight in zip(outcomes, weights)) / sum(weights)
            levels = [level for _, level in outcomes]
            habitats.append(f"{habitat} {mean:.1f} (Lv. {min(levels)}–{max(levels)})")
        gym = sum(award(foe, reference) for foe in leader_team)
        print(f"{stretch.leader} | {max(level for _, level in leader_team)} | {reference} | "
              f"{', '.join(required) or 'None'} | {', '.join(optional)} (Gym {gym}) | {', '.join(habitats)}")


def print_projections(teams, wild, award, *, exp_share):
    scenarios = (
        ("2 Pokémon, required fights only", 20, 22, 2, 0, False, False),
        ("2 Pokémon, every optional", 20, 22, 2, 0, True, False),
        ("2 Pokémon, 8 wild wins", 20, 22, 2, 8, True, False),
        ("2 Pokémon, 8 wild wins, switch in Gyms", 20, 22, 2, 8, True, True),
        ("2 Pokémon, 16 wild wins", 20, 22, 2, 16, True, False),
        ("3 Pokémon, 8 wild wins", 20, 22, 3, 8, True, False),
        ("Solo lead, 8 wild wins", 20, 22, 1, 8, True, False),
        ("2 Pokémon, 8 wild wins, higher starting levels", 22, 24, 2, 8, True, False),
    )
    print("Arrival levels (median per rank with middle 80% range if different)")
    print("Scenario | After Tilda | Orrin | After Orrin | Renn | Halda | Corwin | Petra")
    for label, before_four, after_four, members, wild_count, optionals, gym_switch in scenarios:
        pre_four = project(STRETCHES[:1], before_four, members, wild_count, optionals, teams, wild, award, exp_share=exp_share)
        late_game = project(STRETCHES[1:], after_four, members, wild_count, optionals, teams, wild, award,
                            gym_switch=gym_switch, exp_share=exp_share)
        entries = []
        for rolls in pre_four + late_game:
            levels = []
            for rank in zip(*rolls):
                ordered = sorted(rank)
                low, high = ordered[SAMPLES // 10], ordered[SAMPLES * 9 // 10 - 1]
                middle = median_low(ordered)
                levels.append(str(middle) if low == high else f"{middle} [{low}–{high}]")
            entries.append("/".join(levels))
        print(f"{label} | {before_four} | {entries[0]} | {after_four} | " + " | ".join(entries[1:]))


def print_pilot_projections(teams, wild, award, *, exp_share):
    print("Pilot roster | Starting level | Orrin | Renn")
    for count, wild_wins, optionals in ((2, 0, False), (2, 0, True), (2, 8, True), (3, 8, True)):
        rolls = project(PILOT, 20, count, wild_wins, optionals, teams, wild, award,
                        exp_share=exp_share, required=PILOT_REQUIRED)
        arrivals = ["/".join(str(median_low(rank)) for rank in zip(*gym)) for gym in rolls]
        fights = "all trainers" if optionals else "required trainers"
        print(f"{count} Pokémon, {wild_wins} wild wins per stretch, {fights} | 20 | " + " | ".join(arrivals))


def print_expansion_projections(teams, wild, award, *, exp_share):
    stretches, required = expansion_stretches(teams)
    scenarios = (
        ("Required fights, no wild wins", 0, False),
        ("All main-route trainers, no wild wins", 0, True),
        ("All main-route trainers, 8 wild wins per stretch", 8, True),
    )
    for label, wild_wins, optionals in scenarios:
        rolls = project(stretches, 5, 2, wild_wins, optionals, teams, wild, award,
                        exp_share=exp_share, required=required)
        print(f"\n{label}")
        print("Gym | Ace | Median pair | Ace above higher level | Review")
        for index, (stretch, gym_rolls) in enumerate(zip(stretches, rolls), start=1):
            ace = max(level for _, level in teams[identifier(stretch.leader)])
            low, high = (median_low(rank) for rank in zip(*gym_rolls))
            leader = "Gemma" if stretch.leader == "Mica" else stretch.leader
            gap = ace - high
            print(f"{index}. {leader} | {ace} | {low}/{high} | {gap:+} | {'>3' if gap > 3 else ''}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exp-share", choices=("off", "on"), default="off")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--pilot", action="store_true", help="model registered teams through the Dock Badge")
    scope.add_argument("--expansion", action="store_true", help="model expansion densities for all eight Gyms")
    args = parser.parse_args()
    drafts = [DRAFTS / "expansion-juniors.party"] if args.expansion else []
    teams = trainer_teams(*drafts)
    wild = wild_tables()
    award = load_experience()
    exp_share = args.exp_share == "on"
    print(f"Party-wide Exp. Share {args.exp_share.upper()}")
    if args.expansion:
        print_expansion_projections(teams, wild, award, exp_share=exp_share)
    elif args.pilot:
        print_pilot_projections(teams, wild, award, exp_share=exp_share)
    else:
        print_budgets(teams, wild, award)
        print()
        print_projections(teams, wild, award, exp_share=exp_share)


if __name__ == "__main__":
    main()

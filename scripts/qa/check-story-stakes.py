#!/usr/bin/env python3
"""Check the installed story stakes data."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
RIVAL_TRAINERS = {
    "FINN_REMATCH", "MARIN_SEDGE", "FINN_DRYDOCK", "MARIN_DRYDOCK",
    "FINN_CROWN", "MARIN_CROWN", "FINN_SUMMIT", "MARIN_SUMMIT",
    "ROWAN_DOCK", "MARIN_DOCK", "ROWAN_GLACIER", "MARIN_GLACIER",
    "ROWAN_CHAMPION", "MARIN_CHAMPION", "HALL_RIVAL", "HALL_MARIN",
}
FARWATER_PARTNERS = {"ROWAN", "MARIN"}


def check_pip(engine):
    problems = []
    count = 0
    for filename, prefix, targets in (
        ("trainers.party", "TRAINER", RIVAL_TRAINERS),
        ("battle_partners.party", "PARTNER", FARWATER_PARTNERS),
    ):
        party = (engine / "src/data" / filename).read_text()
        sections = re.split(r"(?m)^=== (\w+) ===$", party)
        for identifier, block in zip(sections[1::2], sections[2::2]):
            start = f"{prefix}_MERIDIAN_"
            if not identifier.startswith(start) or identifier.removeprefix(start) not in targets:
                continue
            for line in block.splitlines():
                head = line.partition(" @ ")[0]
                if not re.fullmatch(r"(?:Wingull|Pelipper)|.+ \((?:Wingull|Pelipper)\)", head):
                    continue
                count += 1
                if head not in ("PIP (Wingull)", "PIP (Pelipper)"):
                    problems.append(f"{filename}: {identifier}: expected PIP nickname, found {line}")
    expected = len(RIVAL_TRAINERS) + len(FARWATER_PARTNERS)
    if count != expected:
        problems.append(f"Expected {expected} Wingull-line rival slots, found {count}")
    if not problems:
        print(f"PASS PIP: {count} slots")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, default=ROOT / ".local/engine")
    parser.add_argument("--section", choices=("pip", "all"), default="all")
    args = parser.parse_args()
    problems = check_pip(args.engine)
    for problem in problems:
        print(problem)
    return bool(problems)


if __name__ == "__main__":
    raise SystemExit(main())

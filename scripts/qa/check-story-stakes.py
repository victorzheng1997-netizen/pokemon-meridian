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
RAMP_MAPS = tuple("Meridian" + name for name in (
    "Wrackford", "Wrackyard", "Copperhold", "Copperline", "Windbreak", "Highmoor",
    "Cloudstep", "FrostlineTrail", "ColdrunPass", "Sleetfold", "Coldrun",
    "CrownLanding", "HushTrench",
))
SKY_CALL = "call(Meridian_StormSky)"
SEVERE_WEATHER = re.compile(r"WEATHER_(?:RAIN\w*|DOWNPOUR|\w*THUNDER\w*)")
SET_WEATHER = re.compile(r"\bsetweather\(\s*(\w+)\s*\)")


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


def pory_blocks(source, declaration):
    for block in re.finditer(declaration + r"\s*\{", source):
        depth = 1
        body = source[block.end():]
        for brace in re.finditer(r"[{}]", body):
            depth += 1 if brace[0] == "{" else -1
            if not depth:
                yield block.end(), body[:brace.start()]
                break


def weather_commands(body):
    """Track lexical branches so a reset in a sibling branch cannot satisfy a storm."""
    pattern = re.compile(
        r"[{}]|(?m:^\s*(lockall|lock|releaseall|release|return|end|goto\([^\n]+\)"
        r"|resetweather|doweather|call\(Meridian_StormSky\)|setweather\(\s*\w+\s*\))(?=\s|$))"
    )
    scopes = []
    for token in pattern.finditer(body):
        if token[0] == "{":
            scopes.append(token.start())
        elif token[0] == "}":
            scopes.pop()
        else:
            yield token.start(1), tuple(scopes), token[1]


def check_weather(engine):
    problems = []
    seen = set()
    for path in sorted((engine / "data/maps").glob("Meridian*/scripts.pory")):
        name = path.parent.name
        seen.add(name)
        source = re.sub(r'"(?:\\.|[^"\\])*"|//[^\n]*', "", path.read_text())
        ramp = name in RAMP_MAPS
        if ramp:
            for hook in ("MAP_SCRIPT_ON_TRANSITION", "MAP_SCRIPT_ON_RESUME"):
                if not any(SKY_CALL in body for _, body in pory_blocks(source, rf"\b{hook}")):
                    problems.append(f"{name}: {hook} must call Meridian_StormSky")

        locked_weather = set()
        for offset, body in pory_blocks(source, r"(?m)^script(?:\(\w+\))?\s+\w+"):
            locks = set()
            commands = list(weather_commands(body))
            for index, (position, scope, command) in enumerate(commands):
                if command in ("lockall", "lock"):
                    locks.add(scope)
                elif command in ("releaseall", "release"):
                    locks.discard(scope)
                if not (weather := SET_WEATHER.fullmatch(command)):
                    continue
                locked = any(scope[:len(parent)] == parent for parent in locks)
                if locked:
                    locked_weather.add(offset + position)
                if not SEVERE_WEATHER.fullmatch(weather[1]):
                    continue
                restored = False
                pending_reset = False
                for _, target, later in commands[index + 1:]:
                    if target[:len(scope)] != scope and scope[:len(target)] != target:
                        continue
                    if later in ("releaseall", "release", "return", "end") or later.startswith("goto("):
                        break
                    if len(target) > len(scope):
                        continue
                    if later == SKY_CALL or (pending_reset and later == "doweather"):
                        restored = True
                        break
                    if later == "resetweather" or SET_WEATHER.fullmatch(later):
                        pending_reset = not SEVERE_WEATHER.search(later)
                if not locked or not restored:
                    problems.append(f"{name}: {weather[1]} must be locked and restored before exit")
        if ramp:
            for weather in SET_WEATHER.finditer(source):
                if weather.start() not in locked_weather:
                    problems.append(f"{name}: {weather[1]} must be set by Meridian_StormSky or a locked scene")
    for name in sorted(set(RAMP_MAPS) - seen):
        problems.append(f"{name}: missing scripts.pory")
    if not problems:
        print(f"PASS storm sky: {len(RAMP_MAPS)} ramp maps")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, default=ROOT / ".local/engine")
    parser.add_argument("--section", choices=("pip", "weather", "all"), default="all")
    args = parser.parse_args()
    problems = []
    for name, check in (("pip", check_pip), ("weather", check_weather)):
        if args.section in (name, "all"):
            problems.extend(check(args.engine))
    for problem in problems:
        print(problem)
    return bool(problems)


if __name__ == "__main__":
    raise SystemExit(main())

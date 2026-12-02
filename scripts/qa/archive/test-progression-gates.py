#!/usr/bin/env python3
"""Check that malformed progression paths stay blocked in temporary map copies."""

from concurrent.futures import ProcessPoolExecutor
import importlib.util
from pathlib import Path
from shutil import copytree
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
EVIDENCE = ROOT / ".local/qa/sol-p7-gates-b"
CASES = {
    "circular-starter": (
        "MeridianLab/scripts.pory",
        "copyvar(VAR_MERIDIAN_STARTER_CHOICE, VAR_0x8008)",
        """if (!flag(FLAG_MERIDIAN_RIVAL_RESOLVED)) {
        return
    }
    copyvar(VAR_MERIDIAN_STARTER_CHOICE, VAR_0x8008)""",
        "MeridianBreakwater", "step / seam", "MeridianBreakwater_TernTrigger",
        "MAP_MERIDIAN_BRACKISH",
    ),
    "valve-behind-own-badge": (
        "MeridianCinderGym/scripts.pory",
        "if (flag(FLAG_MERIDIAN_CINDER_LOWER_VENT)) {",
        "if (flag(FLAG_MERIDIAN_CINDER_LOWER_VENT) || !flag(FLAG_BADGE03_GET)) {",
        "MeridianCinderGym", "collision", "(9, 11)",
        "MAP_MERIDIAN_BELLMOUTH",
    ),
    "quarry-wrong-slot": (
        "MeridianOldQuarryRoad/map.json",
        '"dest_map": "MAP_MERIDIAN_LANTERN_TUNNEL",\n      "dest_warp_id": "2"',
        '"dest_map": "MAP_MERIDIAN_LANTERN_TUNNEL",\n      "dest_warp_id": "1"',
        "MeridianLanternTunnel", "warp tile", "(19, 2)",
        None,
    ),
    "league-door-closes-before-walk-in": (
        "MeridianLeagueMira/scripts.pory",
        "call(PokemonLeague_EliteFour_EventScript_WalkInCloseDoor)",
        "call(PokemonLeague_EliteFour_EventScript_CloseDoor)",
        "MeridianLeagueMira", "native gate", "SetAdvanceToNextRoomMetatiles",
        "MAP_MERIDIAN_LEAGUE_HALL_OF_FAME",
    ),
}


def run_case(case):
    spec = importlib.util.spec_from_file_location("gates", HERE / "check-progression-gates.py")
    gates = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = gates
    spec.loader.exec_module(gates)
    relative, old, new, source_map, kind, effect, forbidden = CASES[case]
    with TemporaryDirectory(dir=EVIDENCE, prefix=f"{case}-") as tmp:
        gates.MAPS = Path(tmp) / "maps"
        copytree(ROOT / "game/data/maps", gates.MAPS)
        path = gates.MAPS / relative
        original = path.read_text()
        assert old in original, (case, relative, old)
        path.write_text(original.replace(old, new, 1))
        engine = ROOT / ".local/engine"
        audit = gates.Audit(gates.Program(gates.PORYSCRIPT, engine), engine)
        reached = audit.run()
        unproved = sorted(gate.effect for gate in audit.gates - audit.proofs.keys()
                          if gate.kind == kind and effect in gate.effect
                          and Path(gate.source.file).parent.name == source_map and not audit.exception(gate))
        assert unproved and forbidden not in reached, (case, unproved, forbidden in reached)
        if case == "quarry-wrong-slot":
            arrivals = audit.arrivals["MAP_MERIDIAN_LANTERN_TUNNEL"]
            assert any(a.origin == "MAP_MERIDIAN_OLD_QUARRY_ROAD" and a.slot == 1 for a in arrivals), arrivals
            assert not audit.state.get("FLAG_MERIDIAN_QUARRY_LATCH_OPEN")
        if case == "league-door-closes-before-walk-in":
            assert "MAP_MERIDIAN_LEAGUE_MIRA" in reached
            assert not audit.state.get("FLAG_IS_CHAMPION")
        return f"PASS {case}: {', '.join(unproved)}" + (f"; blocked {forbidden}" if forbidden else "")


if __name__ == "__main__":
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        for result in pool.map(run_case, CASES):
            print(result, flush=True)

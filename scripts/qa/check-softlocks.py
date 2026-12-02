#!/usr/bin/env python3
"""Inventory Meridian softlock test sites and audit directed exits."""

from argparse import ArgumentParser
from collections import Counter
import importlib.util
import json
from pathlib import Path
import re
import sys


def load_sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


gates = load_sibling("check-progression-gates")
ROOT = gates.ROOT
DROP_BEHAVIORS = {
    0x0F: "hole",
    0x20: "ice",
    0x26: "thin ice",
    0x27: "cracked ice",
    **dict.fromkeys(range(0x38, 0x40), "ledge"),
    **dict.fromkeys(range(0x40, 0x44), "forced walk"),
    **dict.fromkeys(range(0x44, 0x48), "slide"),
    **dict.fromkeys(range(0x50, 0x54), "current"),
    **dict.fromkeys(range(0x54, 0x58), "spin tile"),
    0x66: "floor hole",
    0xD2: "cracked floor",
}
BATTLE_OPS = {"trainerbattle", "dotrainerbattle", "setwildbattle", "dowildbattle",
              "settagbattle", "dotagbattle", "special Start_WildBattle"}
SCENE_SPECIALS = {"MeridianPlayRayquazaDescent", "MeridianResolveStarterChoice",
                  "StartGroudonKyogreBattle", "ChooseStarter"}
TRAVEL_OPS = gates.WARP | {"setwarp", "setdynamicwarp", "setescape", "setrespawn", "setmaplayoutindex"}


def inventory(audit, engine):
    """Index test targets using compiled instructions and registered metatile behaviors."""
    program = audit.program
    reports = {}
    for area in audit.original.values():
        events = area.data
        drop_tiles = {}
        drops_by_layout = {}
        area_layout = events["layout"]
        declared_layouts = {op.args[0] for op in program.instructions_by_source[area.name]
                            if op.op == "setmaplayoutindex"}
        for layout in sorted({area_layout} | declared_layouts):
            variant = audit.v.Map(gates.MAPS / area.name / "map.json", audit.layouts, layout)
            drop_tiles = {}
            for y in range(variant.height):
                for x in range(variant.width):
                    behavior = variant.behavior(x, y)
                    if kind := DROP_BEHAVIORS.get(behavior):
                        drop_tiles.setdefault(kind, []).append([x, y, behavior])
            drops_by_layout[layout] = drop_tiles
        effects = []
        for op in program.instructions_by_source[area.name]:
            kind = None
            if op.op == "applymovement":
                kind = "scripted movement"
            elif op.op in BATTLE_OPS or op.op.startswith("trainerbattle_"):
                kind = "battle script"
            elif op.op in TRAVEL_OPS:
                kind = "scripted travel / respawn"
            elif op.op == "special" and op.args[0] in SCENE_SPECIALS:
                kind = "scripted scene"
            if kind:
                effects.append({"kind": kind, "line": op.source.line,
                                "command": op.op, "args": op.args})
        reports[area.name] = {
            "region": events["region_map_section"],
            "warps": [w for w in area.warps if not audit.v.reserved_warp(w)],
            "connections": area.connections,
            "objects": [{k: obj[k] for k in ("local_id", "x", "y", "flag", "trainer_type", "script")}
                        for obj in area.objects],
            "coord_events": events["coord_events"],
            "hooks": program.hooks[area.name],
            "script_sites": effects,
            "drop_tiles": drops_by_layout,
        }
    heal_locations = json.loads((engine / "src/data/heal_locations.json").read_text())["heal_locations"]
    return {
        "maps": reports,
        "heal_locations": [heal for heal in heal_locations if heal["id"].startswith("HEAL_LOCATION_MERIDIAN_")],
        "native_gauntlet_entries": list(audit.v.GULLS_REST_NATIVE_ROOMS),
        "native_scope": [
            "Surf field move, story-map seams and guarded warps",
            "Gauntlet facility parties, save/reload, forfeit, challenge exits and followers",
            "Safari entry fee, no-save session, exhausted steps or balls, voluntary leave and whiteout",
            "Whiteout, Continue, pending warps, Escape Rope, Fly and Hall of Fame recovery",
        ],
    }


def inventory_totals(report):
    maps = report["maps"].values()
    total = Counter(maps=len(maps), heal_points=len(report["heal_locations"]),
                    regions=len({m["region"] for m in maps}))
    for area in maps:
        for key in ("warps", "connections", "objects", "coord_events", "hooks"):
            total[key] += len(area[key])
        total.update(site["kind"] for site in area["script_sites"])
        total["maps_with_forced_tiles"] += any(area["drop_tiles"].values())
        total["trainer_objects"] += sum(obj["trainer_type"] != "TRAINER_TYPE_NONE" for obj in area["objects"])
    return dict(total)


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--engine", type=Path, default=ROOT / ".local/engine")
    cli.add_argument("--poryscript", type=Path, default=gates.PORYSCRIPT)
    cli.add_argument("--inventory", required=True, type=Path, help="write the machine-readable sweep inventory")
    args = cli.parse_args()
    engine = args.engine.resolve()
    audit = gates.Audit(gates.Program(args.poryscript.resolve(), engine), engine)
    report = inventory(audit, engine)
    args.inventory.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(inventory_totals(report), indent=2))


if __name__ == "__main__":
    main()

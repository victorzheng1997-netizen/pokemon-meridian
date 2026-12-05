"""Continue the same untouched flash image on two ROMs, then Save and Continue twice on B."""
import argparse
import json
from pathlib import Path
from shutil import copyfile

from common import (DEFAULT_RUNNER, Format, SAVE, add_build_arguments, digest, load_pair,
                    output_dir, require)
from save_lock import extract


def check_layouts(old, new):
    # SaveBlock3 has separate flash chunks. RC1 -> FB20 grows the DexNav
    # array and adds the length flag bank at the end of that block.
    a, b = old["structures"], new["structures"]
    require({k: v for k, v in a.items() if k != "SaveBlock3"}
            == {k: v for k, v in b.items() if k != "SaveBlock3"}, "Saved structures differ")
    first, second = a["SaveBlock3"], b["SaveBlock3"]
    require(first["size"] <= second["size"] and all(
        field in second["fields"] and offset == second["fields"][field][0]
        and width <= second["fields"][field][1]
        for field, (offset, width) in first["fields"].items()
    ) and all(offset >= first["size"] for field, (offset, _) in second["fields"].items()
              if field not in first["fields"]), "SaveBlock3's saved prefix changed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for side in ("a-", "b-"):
        add_build_arguments(parser, prefix=side)
    parser.add_argument("--a-lock", type=Path,
                        help="Use A's recorded save lock when its engine sources are unavailable")
    parser.add_argument("--runner", type=Path, default=DEFAULT_RUNNER)
    parser.add_argument("--fixture", action="append", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    output = output_dir(args.out)
    old = load_pair(args.a_rom, args.a_elf, args.a_engine)
    new = load_pair(args.b_rom, args.b_elf, args.b_engine)
    new_contract, new_layout = extract(new)
    if args.a_lock:
        old_contract = json.loads(args.a_lock.read_text())
        old_layout = new_layout | old_contract["structures"]
    else:
        old_contract, old_layout = extract(old)
    check_layouts(old_contract, new_contract)
    old_fmt, new_fmt = Format(old_contract, old_layout), Format(new_contract, new_layout)
    open_case = SAVE["open_case"]

    for index, fixture in enumerate(args.fixture, 1):
        label = f"{index:02}-{fixture.stem}"
        fingerprint = digest(fixture)
        control = output / f"{label}-control.sav"
        candidate = output / f"{label}-candidate.sav"
        for path in (control, candidate):
            copyfile(fixture, path)
            require(digest(path) == fingerprint, f"{fixture} changed while copying")
        mode, baseline = open_case(old, old_fmt, args.a_rom, args.runner, control)
        arrived, saved = open_case(new, new_fmt, args.b_rom, args.runner, candidate, expected=baseline,
                                   resave=True, frame=output / f"{label}.png")
        require(mode == arrived, f"Continue mode changed from {mode} to {arrived}")
        for _ in range(2):
            repeated, _ = open_case(new, new_fmt, args.b_rom, args.runner, candidate, expected=saved)
            require(repeated == "native", "Repeat Continue was still pending after Save")
        require(digest(fixture) == fingerprint, f"{fixture} changed during the run")
        location, point = saved["position"]
        print(f"PASS {label} {fingerprint}: {mode} at {new_fmt.maps[location][0]} {point}; "
              "party, bag, PC, vars, flags and play time checked, Save and two repeat Continues passed",
              flush=True)


if __name__ == "__main__":
    main()

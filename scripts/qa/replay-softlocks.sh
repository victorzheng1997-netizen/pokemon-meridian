#!/bin/bash
# Reuse the archived controller scripts and disposable saves with a frozen build.
set -euo pipefail

root="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$root"
if [[ $# -lt 2 || $# -gt 3 || ( $# -eq 3 && "$3" != --prepare-only ) ]]; then
    printf 'Usage: %s RC_CHECKOUT RUN_NAME [--prepare-only]\n' "$0" >&2
    exit 2
fi
rc="$(cd "$1" && pwd)"
name="$2"
[[ "$name" =~ ^[a-zA-Z0-9][a-zA-Z0-9._-]*$ ]]
engine="$(cd "$rc/.local/engine" && pwd)"
archive="$root/.local/qa/sol-p7-softlock"
out="$root/.local/qa/sol-p7-softlock-$name"
py="$root/.local/venv/bin/python"
for input in "$engine/pokeemerald.gba" "$engine/pokeemerald.elf" "$rc/scripts/validate-content.py" "$archive/closeout/surveys.sh"; do
    if [[ ! -f "$input" ]]; then
        printf 'Missing replay input %s\n' "$input" >&2
        exit 2
    fi
done

mkdir "$out"
mkdir "$out/logs"
cp "$archive/"*.py "$out/"
for batch in victory-road field-tools coast coast-delta ending gym-puzzles safari gauntlet closeout; do
    rsync -a --include='*/' --include='*.py' --include='*.sh' --include='*.json' \
        --include='*.sav' --include='mgba-fixed-noon' --include='runner' --exclude='*' "$archive/$batch/" "$out/$batch/"
done
# The comparison fixtures for older Continue originate on their archived builds.
cp -R "$archive/victory-road/stage-a/." "$out/victory-road/stage-a/"
ln -s "$rc" "$out/delta"
ln -s "$rc" "$out/baseline"
for dir in victory-road field-tools/rom coast-delta safari gym-puzzles \
    gauntlet/g1 gauntlet/g2 gauntlet/g3 closeout/gauntlet/g1 closeout/gauntlet/g2 \
    closeout/gauntlet/g3 closeout/survey1 closeout/survey2 closeout/survey3; do
    mkdir -p "$out/$dir"
    ln -s "$engine/pokeemerald.gba" "$engine/pokeemerald.elf" "$out/$dir/"
done
# Remove single-case filters from the copied drivers and bind source lookups to the frozen build.
"$py" - "$out" <<'PY'
from pathlib import Path
import sys

root = Path(sys.argv[1])
substitutions = {
    "trigger_sweep.py": [("[case for case in ray_cases(a.build) if case[0] == (10,55)]", "ray_cases(a.build)")],
    "scripted_scenes.py": [('[row for row in coord_exchanges(a.build) if row[0].endswith("53-40")]', "coord_exchanges(a.build)")],
    "relay.py": [("in locations[2:]", "in locations")],
    "safari/check.py": [('str(out.parents[1]/\'sol-victory-road/check.py\')', 'str(out.parent/\'victory-road/check.py\')'),
                        ('= str(out)', '= os.environ["VICTORY_ROAD_BUILD"]')],
}
for relative in ("gauntlet/g1/native.py", "gauntlet/g2/native.py", "gauntlet/g3/native.py",
                 "closeout/gauntlet/g1/native.py", "closeout/gauntlet/g2/native.py", "closeout/gauntlet/g3/native.py",
                 "closeout/survey2/check.py"):
    substitutions[relative] = [
        ("Path('.local/engine')", 'Path(os.environ["SOFTLOCK_ENGINE"])'),
        ("Path('.local/engine/data/maps')", 'Path(os.environ["SOFTLOCK_ENGINE"]) / "data/maps"'),
        ("Path('.local/engine/include/constants/script_menu.h')",
         '(Path(os.environ["SOFTLOCK_ENGINE"]) / "include/constants/script_menu.h")'),
        ('out.parents[2]/"delta/.local/engine"', 'Path(os.environ["SOFTLOCK_ENGINE"])'),
    ]
for relative, edits in substitutions.items():
    path = root / relative
    source = path.read_text()
    if relative.startswith(("gauntlet/", "closeout/")) and "import os\n" not in source:
        source = source.replace("import sys\n", "import os\nimport sys\n", 1)
    for before, after in edits:
        source = source.replace(before, after)
    path.write_text(source)
PY
export SOFTLOCK_ENGINE="$engine"
export VICTORY_ROAD_BUILD="$engine"
shasum -a 256 "$engine/pokeemerald.gba" "$engine/pokeemerald.elf" | tee "$out/logs/rom.sha256"
printf 'Replay workspace %s\n' "$out"
[[ "${3:-}" == --prepare-only ]] && exit 0

status=0
run() {
    local label="$1"
    shift
    if "$@" > "$out/logs/$label.log" 2>&1; then
        printf 'PASS %s\n' "$label"
    else
        printf 'REVIEW %s\n' "$label"
        status=1
    fi
}

run regressions "$py" scripts/qa/test-softlocks.py
run inventory "$py" scripts/qa/check-softlocks.py --engine "$engine" --inventory "$out/inventory.json" --escape "$out/escape.json"
run validation "$py" "$rc/scripts/validate-content.py"
run gates "$py" scripts/qa/check-progression-gates.py --engine "$engine" --all
for batch in runtime region_returns scenes blocker_losses relay coldrun_probe coldrun_gates ferry gauge league_door tag scripted_scenes; do
    run "$batch" "$py" "$out/$batch.py" "$rc"
done
run coord-events "$py" "$out/scripted_scenes.py" "$rc" --coords
for batch in tern hale ray; do
    run "trigger-$batch" "$py" "$out/trigger_sweep.py" "$rc" "$batch"
done
run gym-model "$py" "$out/gym-puzzles/model.py"
run gym-native "$py" "$out/gym-puzzles/smoke.py" reedbud cinder
run field-tools "$py" "$out/field-tools/check_escape.py"
run victory-road "$py" "$out/victory-road/check.py" connections continues guard full_walk rayquaza
run hall-of-fame "$py" "$out/ending/audit.py" "$engine" rc
for batch in crown_gate island_gate newmoon_gate rig_gate whiteout; do
    run "coast-$batch" "$py" "$out/coast-delta/check.py" "$batch"
done
for opt in 0 1; do
    run "safari-$opt" env FOLLOWER_OFF="$opt" "$py" "$out/safari/check.py" gates connections exits continues
    run "safari-balls-$opt" env FOLLOWER_OFF="$opt" "$py" "$out/safari/battles.py" land_battle final_catch
done
for facility in Tower Arena Factory; do
    run "gauntlet-resume-$facility" "$py" "$out/gauntlet/g1/native.py" resume_review "$facility"
done
run gauntlet-dome "$py" "$out/gauntlet/g2/native.py" dome
for batch in pike pyramid pyramid_interrupted; do
    run "gauntlet-$batch" "$py" "$out/gauntlet/g3/native.py" "$batch"
done
for option in on off; do
    for facility in Tower Dome Palace Arena Factory Pike Pyramid; do
        for outcome in loss retire; do
            run "gauntlet-$facility-$outcome-$option" "$py" "$out/closeout/gauntlet/matrix.py" "$facility" "$outcome" "$option"
        done
    done
    run "surveys-$option" bash "$out/closeout/surveys.sh" "$option"
done
run hq-switches "$py" "$out/closeout/hq.py" "$rc"
exit "$status"

#!/usr/bin/env bash
# Build the disposable tint and staged tile prototype.
set -euo pipefail
plan_dir="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$plan_dir/../../../.." && pwd)"
engine="$root/.local/engine"
poryscript="${PORYSCRIPT:-$root/.local/tools/poryscript/poryscript-mac/poryscript}"
config_dir="$(dirname "$poryscript")"
output="$root/.local/qa/sol-story-stakes/proto-rom"

"$root/scripts/build-rom" --prepare
mkdir -p "$output"
scratch="$(mktemp -d "$output/scripts.XXXXXX")"
maps=(MeridianBreakwater MeridianCopperhold MeridianStormStation1F)
restore() {
    for map in "${maps[@]}"; do
        if [[ -f "$scratch/$map.inc" ]]; then
            mv "$scratch/$map.inc" "$engine/data/maps/$map/scripts.inc"
            touch "$engine/data/maps/$map/scripts.inc"
        fi
    done
    rm -f "$scratch/proto.inc"
    rmdir "$scratch"
}
trap restore EXIT
for map in "${maps[@]}"; do
    cp "$engine/data/maps/$map/scripts.inc" "$scratch/$map.inc"
done
"$poryscript" -cc "$config_dir/command_config.json" -fc "$config_dir/font_config.json" \
    -i "$plan_dir/proto.pory" -o "$scratch/proto.inc"
python3 - "$engine" "$scratch" <<'PY'
from pathlib import Path
import re
import sys

engine, scratch = map(Path, sys.argv[1:])
overlay = (scratch / "proto.inc").read_text()
for map_name in ("MeridianBreakwater", "MeridianCopperhold", "MeridianStormStation1F"):
    source = (scratch / f"{map_name}.inc").read_text()
    qa_label = "MeridianStoryFxProto_" + map_name.removeprefix("Meridian") + "_MapScripts"
    replacements = {qa_label: map_name + "_MapScripts"}
    if map_name == "MeridianBreakwater":
        replacements["MeridianStoryFxProto_Dockhand"] = "MeridianBreakwater_Dockhand"
    for original in replacements.values():
        source = re.sub(rf"\b{original}\b", original + "_Original", source)
    # All prototype scripts are assembled with the game map scripts, so each
    # map may point at its own affected hook in the shared overlay.
    (engine / "data/maps" / map_name / "scripts.inc").write_text(source)
    for qa, original in replacements.items():
        overlay = re.sub(rf"\b{qa}\b", original, overlay)
with (engine / "data/maps/MeridianBreakwater/scripts.inc").open("a") as target:
    target.write("\n" + overlay)
PY
"$root/scripts/build-rom"
cp "$engine/pokeemerald.gba" "$engine/pokeemerald.elf" "$output/"

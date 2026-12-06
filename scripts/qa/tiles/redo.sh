#!/bin/sh
# Rebuild the 2026-12-06 tile sweep from the pre-sweep layouts (803db376): hand edits, auto-tiler,
# seam solver, tips, sync. For a new sweep, change the base commit. Logs go to .local/qa/tiles/.
set -e
T=scripts/qa/tiles; O=.local/qa/tiles; P=.local/venv/bin/python3
mkdir -p $O
sh $T/reset-tilesets.sh
git checkout 803db376 -- game/data/layouts
sh $T/hand-edits.sh
$P $T/autotile.py --apply > $O/a2.txt 2> $O/a2.err
sh $T/hand-post.sh
$P $T/seamfix.py --apply > $O/seamfix.txt 2>&1
$P $T/tipper.py --apply > $O/tip-apply.txt 2>&1
$P $T/snowtip.py --apply > $O/snow-apply.txt 2>&1
$P $T/tipmerge.py --apply > $O/merge-apply.txt 2>&1
python3 scripts/sync-content.py "$PWD" "$PWD/.local/engine"
tail -1 $O/a2.err; tail -1 $O/tip-apply.txt | grep -o "} [0-9]*"

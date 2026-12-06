#!/bin/sh
# Hand fixes applied after the auto-tiler, so it can't re-piece them.
set -e
T=scripts/qa/tiles; O=.local/qa/tiles; P=.local/venv/bin/python3
# Tidetop tide pools: clean rectangles. Top and sides on water cells, bottom shore on the sand row below.
$P $T/edit.py MeridianTidetop 31,25,146,1 32,25,12C 33,25,12C 34,25,12C 35,25,12C 36,25,145 \
  31,26,125 32,26,170 35,26,170 36,26,123 31,27,125 32,27,170 35,27,170 36,27,123,1 \
  31,28,13E 32,28,11C 33,28,11C 34,28,11C 35,28,11C 36,28,13D \
  39,26,146 40,26,12C 41,26,145 39,27,125 40,27,170 41,27,123 39,28,13E 40,28,11C 41,28,13D
# Reedbud river: a stray one-tile pool in the bank becomes sand; a bump in the inlet's top edge.
$P $T/edit.py MeridianReedbud 13,18,124,3 5,18,12C
# Tidetop riverbank: the lower tree sat half on the sand path. Stack it under the upper tree, reopen the path.
$P $T/edit.py MeridianTidetop 15,21,1DC 16,21,1DD 15,22,1D4,0,1 16,22,1D5 15,23,1E4,0,1 16,23,1E5 \
  17,21,120 17,22,120,3,0 17,23,120,3,0 17,24,120

#!/bin/sh
# Hand composition edits for the tile sweep, applied before the auto-tiler.
P=.local/venv/bin/python3; X=scripts/qa/tiles/edit.py
$P $X MeridianCauseway 39,5,11B,1 40,5,11C,3 41,5,11C,3 42,5,11C,3 43,5,11C,3 44,5,11D,1 39,6,123,1 43,6,124,3 44,6,125,1 43,7,124,3 44,7,125,1 43,8,124,3 44,8,125,1 44,9,125,1 39,13,124,3 40,13,124,3 38,13,123,1 38,14,12B,1 39,14,12C,1 40,14,12C,1
$P $X MeridianCinderQuay 2,13,001 3,13,001 2,14,001 3,14,001 10,11,001 11,11,001

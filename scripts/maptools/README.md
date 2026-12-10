# Map tools

Claude's layout and map-check tools. They were moved here from `.local/qa/claude-gate/` on 2026-12-05, so they survive the `.local/` trim and stay available for later expansions. Run them from the repo root with the venv Python (`.local/venv/bin/python3`, which has Pillow). They read the shared engine at `.local/engine`, so build once first (`scripts/build-rom`).

## Composition

| Tool | What it does |
| --- | --- |
| `mapkit.py` | Composition kit: `load_words`, `render_words`, `save`, and material-to-metatile autotiling. Word format: metatile `w & 0x3FF`, collision `(w >> 10) & 3`, elevation `w >> 12`. |
| `cavekit.py` | Cave edge autotiler (General + Cave), checked against Tidepool Cave. |
| `terrace.py` | Fallarbor-style terrace stamps (General + Fallarbor), following Route 114. |
| `bridgez.py` | Layer and height fixes for bridge and pier decks (General `1AA`–`1BC`). |
| `stitch.py` | Stitches a layout with its neighbors at their registered offsets, to check seams. |
| `variants.py` | Renders a crop for each candidate tile choice, for side-by-side comparison. |
| `grid.py`, `sheet.py`, `catalog.py`, `pick.py` | Grid overlays, contact sheets, and tileset catalogs for picking metatiles. |
| `dump.py`, `adj.py`, `coll.py` | Dump map words, list native tile neighbors, and show how vanilla maps use a metatile's collision. |

## Checks

| Tool | What it does |
| --- | --- |
| `scripts/qa/scan-head-clipping.py` | Heads under objects: walkable cells under a blocked object tile that uses the normal layer. Only PC doors (`0x059`) are expected. Uses `scripts/qa/scan-blocked-steps.py`. |
| `scripts/qa/scan-blocked-steps.py` | Whole-game blocked-step scan (the library the head-clip check loads). |
| `scripts/qa/scan-invisible-walls.py` | Invisible walls: cells marked solid whose metatile vanilla maps treat as walkable, plus a reachability report. It writes to `.local/qa/scans/`. |
| `reachz.py` | Height-aware flood fill. Height 0 connects to anything, and two different nonzero heights don't connect. |
| `walklib.py` | Real D-pad walks in headless mGBA on a disposable save. Its default fixture is `.local/keep/fixtures/highmoor-survey.sav`. |

The rest of the project's checks are in `scripts/qa/`: `scan-tile-pairs.py`, `scan-assemblies.py`, `render-maps.py`, `capture-maps.py`, the save lock, smoke, softlock and text checks.

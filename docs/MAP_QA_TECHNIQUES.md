# Map QA techniques

This guide explains how the November 2026 full-map audit found and fixed misplaced tiles. Reuse the method for any map pass. The results are in [MAP_AUDIT.md](../MAP_AUDIT_ARCHIVE.md#full-tile-audit).

## 1. See the whole map, then see it in the game

1. **Render every layout at native size.** Run `./scripts/build-rom --prepare`, then `.local/venv/bin/python scripts/qa/render-maps.py <out>`. Each map becomes one PNG.
2. **Add a coordinate grid.** Upscale renders 2× with a labelled grid every tile, and stronger lines every 5 tiles. Without coordinates you can't tell a tile at (11, 9) from one at (12, 9), and the dump tables below are hard to read.
3. **Dump the raw words.** Every layout cell is `metatile | collision << 10 | elevation << 12`. Print a region as `ID` + collision + elevation, for example `12c01` = tile `0x12C`, collision 0, elevation 1. Most defects show up immediately as a wrong ID or bit pattern next to correct neighbours.
4. **Capture the same places in mGBA.** `scripts/qa/capture-maps.py` loads a save fixture, warps to a coordinate, checks the position in memory and saves a 240 × 160 frame. Capture the baseline ROM before changing anything, then capture the candidate with the same fixtures and coordinates. Diff the PNGs and look only at frames that changed.
5. **Capture extra spots by wrapping `capture-maps.py`.** Import it, add entries to `SCENES` and call `capture()`. Seams, coastlines and positions near map edges are where static renders lie most.

The static render flattens layers and can't show the map border, camera framing, animation or sprite priority. The emulator frames can't show the whole layout. Use both.

Run `.local/venv/bin/python scripts/qa/smoke.py` after building a new ROM. It checks the opening route, a wild battle, native Save and Continue, a pending warp slot, the content validator and the save lock. The report lists the release-ROM command and evidence paths. [Per-build smoke test](phase7/SMOKE_TEST.md)

## 2. Learn the native assembly before judging a tile

Don't guess what a metatile is for. For each family you touch:

1. **Build a labelled catalog.** Render a tileset range, 16 per row, with the hex ID over each tile. Use it to find candidate pieces.
2. **Find official usage.** Scan the pinned engine's Emerald maps (`.local/engine/data/maps/*/map.json` with their layouts) for the IDs, then print the tiles around each use. This shows the real assembly. For example, the cave entrance `0x09F/0x0A7` sits in the rock face as `074 07C 09F 07C` over `079 074 0A7 079`.
3. **Read the attributes.** `metatile_attributes.bin` gives behavior and layer type. This proved that canopy caps and forest tips are walkable normal-layer tiles, so they're safe to add. It also showed that sand-edge shore tiles such as `0x125` and `0x145` carry ocean behavior.
4. **Compose candidates before editing.** Render small test grids of alternative assemblies side by side and pick the one that reads cleanly. This caught two candidates that looked worse in practice, `0x11B/0x11D` pond corners and an all-rock-top cave.

Native facts confirmed this way:

| Assembly | Native pieces | Common mistake |
| --- | --- | --- |
| Lone or edge tree | `0x1CE 0x1CF` cap (tall grass `0x1C6 0x1C7`) over `0x1D4 0x1D5` / `0x1DC 0x1DD` | A 2×2 body with no cap reads as a flat-topped tree |
| `0x0C6/0x0C7` forest | Tips `0x00E/0x00F` (tall grass `0x025`) on the grass row above the top edge | A flat hedge wall. Avoid `0x040`: under Slateport it carries a fence fragment |
| Rock mound | Top `068 069 06A`, middle `070 071 072`, grass base `078 079 07A`, sand base `090 091 092` | Sand-base corners on grass, or stretched slabs made of repeated `0x071` rows |
| Shoreline | Lip `0x12C`, spit corners `145/146` over `12B/12D`, banks `0x123` (water left) and `0x125` (water right), sand edges `118–12A` | Forest on the waterline, one-tile sand slivers with no grass edge, sand stubs into the sea |
| Lavaridge floor | `0x209` left shade on `0x208` sand. No right-edge piece exists | Not a defect. Check the native use before "fixing" it |

## 3. Scan automatically, then judge by eye

`python3 scripts/qa/scan-assemblies.py` lists candidates for:
- missing tree caps;
- missing forest tips;
- sand-base rock corners on grass;
- mid-row mound pieces;
- hedge fragments;
- forest over open water;
- blocked grass at a map edge.

It took the outdoor maps from 368 candidates to 12. The remaining 12 are explained in the audit. A scanner finds the systematic defects quickly, but each remaining hit still needs a look. Single hedge columns used as forest filler, and hedge rows that continue across a seam, are intentional.

Then run `.local/venv/bin/python3 scripts/qa/scan-tile-pairs.py --out <report>`. It learns from native Emerald which tiles sit beside each other, and catches what the fixed rules miss:
- Assembly breaks: half desks and counters, props on the wrong floor, and tiles never used natively. These caught the old Kiln Shed.
- Tree rules, for the General tileset's round trees and pines: crowns cut flat by a road, cliff, rock or roof; trunks out of phase over their bases; stacked mid rows; swapped or doubled halves; bottomless trees; and floating pine tops.

On five maps before Neon's job C, the tree rules gave 180 tree pairings, and job C brought them down to 37. The findings are grouped by pairing, so a repeated seam is reviewed once. Use `--override LAYOUT_NAME=draft.bin` to scan a draft before installing it.

Also run `python3 scripts/validate-content.py --all-advisories`. It checks warps, seams, reachability, events and dead-end spurs. New spurs often appear after replacing scenery with walkable ground. Close them with matching terrain or widen them into real space.

## 4. Check the frame edges and map borders

Each map has one 2×2 border that fills everything off-map. With the forest hedge as the border, every coastal edge showed trees growing in the sea. mGBA captures at beaches near map edges exposed this, while static renders never do. The fix is a narrow engine rule in `patches/meridian.patch` (`IsOpenWaterEdge` in `src/fieldmap.c`). On outdoor General-tileset maps, an off-map cell beside open water at the edge renders as calm water `0x170`, and all other cells keep the border. Off-map cells remain impassable. For a new coastal map, keep the forest border and let water at the edge continue on its own. Check a position near each corner in mGBA.

Connected maps render with the **current** map's tilesets. When neighbors use different secondary tilesets, any secondary tile (`0x200`+) within camera range of a seam shows as unrelated graphics from the other side. Keep seam strips General-only, about five rows or seven columns deep, and capture both sides in mGBA. Kiln Road (Lavaridge) and its Slateport neighbors use General sand road at the seams for this reason.

Also check both sides of every seam. The coastline must stay on the same row, or step with native corner pieces, and walkable cells must meet walkable cells. A blocked grass tile at a seam acts as an invisible wall. Use forest so the blocked cell looks blocked.

## 5. Keep the gameplay contract

- Never place scenery on an event, warp or `setmetatile` cell. Collect them from `map.json` and the `scripts.pory` files first, and assert on them in the edit script.
- Diff collision before and after for every map. List cells that became blocked or walkable, and explain each one. Water and shore tiles keep collision 0 at elevation 1 so they stay surfable later.
- Run real D-pad walks after the edits. A small walker on `.local/qa/mgba-capture` holds a direction for 17 frames per tile and reads the map ID and position from `gSaveBlock1Ptr` and `gObjectEvents`. Cover seams in both directions, doors, and each newly walkable or newly blocked cell. If a walk fails, look at its frame. The first failure in this audit was the fixture's A press reading a sign, not a map defect.

## 6. Work safely with other agents

Check `git status` and file timestamps before and during a pass. Another agent may be writing the same files. If so, tell the user, message that agent with a list of the files you changed, and agree on an owner for each file. Older compose scripts such as `.local/qa/phase4-open/compose.py` regenerate whole layouts and will overwrite in-place fixes. Edit layouts in place. Integration-patch changes go into `patches/meridian.patch`, and `scripts/build-rom` applies the difference. Don't hand-edit `.local/engine` files that the patch owns.

## 7. Judgment calls that held up

- Prefer complete native assemblies over decoration. Replacing rock blobs in towns with planted groves, and stretched slabs with 3-row mounds, made the biggest visual difference.
- Check that every NPC actually draws. `OBJ_EVENT_GFX_WORKER_M` runs its script but never appears in this build. Read `gObjectEvents` (`offScreen` beside the player) and prefer native Emerald people graphics.
- Revert when the evidence says so. Filling Tidepool Cave's dark void with Emerald's rock-top made floor and wall indistinguishable, because this cave's walls were drawn for a dark outside. The void stays. A missing corner piece was the real defect.
- Keep the baseline ROM, ELF, layout copies, frames and comparison sheets under `.local/qa/<pass>/` so the next pass can compare against them.
- Prune a pass once its evidence is recorded in [MAP_AUDIT.md](../MAP_AUDIT.md) or the [development log](DEV_LOG.md). Keep save files, logs, PNG frames, manifests, comparison sheets, and one ROM per tested build. Keep the ELF only beside a ROM the docs still reference, or one the next pass uses as its baseline. Delete raw `.ppm` frames once a matching PNG exists, along with copied engine checkouts and `mktemp` build sandboxes. Never delete `.local/qa/mgba-capture`, which the capture and walk tools use. Identical ROM snapshots under `.local/qa` share one file through hard links. To replace one, write a new file and rename it over the old path, because writing in place changes every linked copy.
- Ask the agent that made a pass before deleting its ELFs. Its recapture scripts may expect an ELF beside each candidate ROM, and an untracked variant can't be recaptured exactly without its matching symbols.

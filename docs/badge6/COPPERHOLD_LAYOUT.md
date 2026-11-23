# Copperhold City layout handoff

This follows the approved [Badge 6 zoning](ZONING.md) (option A, Slateport exteriors). Claude composed the east works and the south row. The map keeps its ID (group 75, map 36) and its layout `LAYOUT_MERIDIAN_COPPERHOLD`. The layout grows only to the east and south.

- **Composition script:** `.local/qa/claude-badge6/copperhold.py` (run with pairing offset `1`)
- **Renders:** [grid](../../.local/qa/claude-badge6/ch1/grid.png), [plain](../../.local/qa/claude-badge6/ch1/plain.png), [east works and the Commons](../../.local/qa/claude-badge6/ch1/crop-east.png), [the seam with Copperline](../../.local/qa/claude-badge6/ch1/seam-copperline.png)
- **Before evidence:** Neon's baseline in `.local/qa/neon-badge6-baseline/` on ROM `097f656f…e0cf`

## Binaries

| File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- |
| `.local/qa/claude-badge6/ch1/map.bin` | **54 × 44** (was 38 × 31) | General + Slateport, unchanged | `ad6aadf6…5001` |
| `game/data/layouts/MeridianCopperhold/border.bin` | 2 × 2 | | unchanged |

- **Size:** 54 × 44 rather than the packet's "about 60 × 45". The four homes and shops, the HQ yard and the garden fit without a wide band of empty forest. Padded size: (54 + 15) × (44 + 14) = 4,002.
- **Sol:** set `"width": 54, "height": 44` for `LAYOUT_MERIDIAN_COPPERHOLD` in `patches/meridian.patch`, then install the `map.bin` above.

## What stays the same

- **Seams:** the `left` 13 seam with Wrackyard and the `up` 24 seam with Copperline keep their offsets, and their edge cells are identical: (0, 21–23) and (29–31, 0).
- **Known seam view (not blocking):** at 54 wide, Copperhold's north woods (38–53, 0) now sit under Copperline's south edge. Copperline's river gorge (x 14–27, row 25) therefore runs into tree tops instead of Copperline's hedge border, as it did before. Neither has a bank: the river runs off both of Copperline's edges into forest. Neon found this in the pre-wiring check. It's no worse than the accepted state, so Claude records it for the final polish pass, where the river could get a real course (for example into the relay HQ's turbine intake).
- **Events:** all 15 existing warp, object and bg cells hold the same words as today. That includes the clinic (11, 18), both tram stations (20, 17) and (20, 7), the Gym (15, 7), the three relays, Finn and the tramkeeper.
- **Walkability:** no cell that is walkable today becomes blocked. The hedge and trunks behind the station fence (x 28–31, rows 16–17) keep their old words, because re-edging them opened a dead-end strip.
- **Gym terrace:** still reachable only by tram. The 142-cell terrace is the map's only unreachable walkable component on foot, as before.
- **North and west woods:** the woods north of row 12 and west of x 8 are left as they are. The changed old cells, 220 in all and listed in `ch1/changed.txt`, are:
  - forest re-tiled where it now meets the new space (x 34–37, and rows 23–30);
  - the cobble on the street's east end (x 30–33, rows 20–22), re-sliced so the street runs on;
  - the clinic square's south edge (x 10–12, rows 22–23), where the lane leaves it.

## New layout

**East works.** The lower street (rows 20–22) runs on east from x 31 to x 39 and opens into the HQ forecourt (x 40–50, rows 20–24).
- **Relay HQ:** Slateport's shipyard hall, 8 × 7, at x 42–49, rows 13–19, on a grass verge below the north woods. **Door at (44, 19).** The player steps up from (44, 20).
- **Forecourt fence:** a General white rail fence runs along row 25 (x 40–51) and up x 51 (rows 19–25). Trees fill the space behind it.
- **Yard stock:**
  - Slateport drums at (49, 20), (50, 20) and (50, 21);
  - a crate stack at (46, 23–24) and a single crate at (47, 24).
- **Gate sign** at (41, 19), read from (41, 20).

**South row and Copperhold Commons.** A three-wide cobble lane (x 10–12, rows 23–33) leaves the clinic square and drops to the Commons, a cobbled square at x 8–41, rows 34–37. The four doors face the square:

| Building | Native assembly | Footprint | Door | Interior (Neon rev2 draft) |
| --- | --- | --- | --- | --- |
| Bike shop | Slateport two-unit terrace (Name Rater row). The right unit's windows read as the showroom. | x 13–22, rows 30–33 | **(14, 33)** | `rev2/bike_shop_optB` |
| Trainer school | Slateport green club (Fan Club) | x 24–28, rows 30–33 | **(26, 33)** | `rev2/trainer_school` |
| Move tutor | Slateport cottage | x 30–33, rows 30–33 | **(31, 33)** | `rev2/move_tutor` |
| House | Slateport cottage | x 35–38, rows 30–33 | **(36, 33)** | `house` (rev1) |

- **Garden:** two bands of native flower beds sit below the square (x 18–23 and x 26–31, rows 39–40), with a walk between them. There's a **Commons sign at (16, 38)**, read from (16, 37).
- **Rock outcrop:** a native 4 × 3 rock mound at x 45–48, rows 34–36, in a clearing east of the square. It breaks up the southeast woods and gives the Commons an end point.
- **Trees:** every tree is a native 2 × 2 on even columns. Where a run of trees would have been odd, the forest edge moves by one cell, so no hedge filler is left anywhere in the new space.
- **Reachability:** from the Wrackyard seam, every new door and its front cell are reachable. The only walkable cells not reachable on foot are the Gym terrace, unchanged.

## Events for Sol

| New event | Cell | Notes |
| --- | --- | --- |
| HQ door warp | (44, 19) | → HQ 1F |
| Bike shop door warp | (14, 33) | → bike shop |
| School door warp | (26, 33) | → school |
| Tutor door warp | (31, 33) | → tutor house |
| House door warp | (36, 33) | → house |
| HQ gate sign | (41, 19) | Suggested text: "SLUICE RELAY STATION / Authorized crews only." |
| Commons sign | (16, 38) | Suggested text: "COPPERHOLD COMMONS / Cycles · School · Tutor." |

- **Append-only warp slots:** add the five new warps after the existing four (0–3), keeping today's slot order.
- **Relay three's text** says "the east end of the street." The street now runs on to the HQ, so it needs new wording, and so does the tramkeeper's line pointing to the HQ (gate option A).
- **Residents:** the packet's 16 or so residents still need cells. Claude places them in a follow-up pass, once the interiors are installed, with the 15-object camera check.

## Not yet tested

This is a layout draft only. It hasn't been built, walked or scored. After Sol installs the dimensions and warps, Claude walks every door and both seams in mGBA, rides the tram both ways, and scores the map in `MAP_AUDIT.md`.

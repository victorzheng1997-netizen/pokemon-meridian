# Fogwatch Village layout handoff

This follows the approved [Badge 5 zoning](ZONING.md). Claude composed the village. Group 75 map 77 uses layout 863, reserved in `977a4fa`. The shop and cottage interiors (layouts 864 and 865) follow in a separate handoff.

- **Composition script:** `.local/qa/claude-gate/fogwatch.py`
- **Renders:** [grid](../../.local/qa/claude-gate/fogwatch/grid.png), [plain](../../.local/qa/claude-gate/fogwatch/plain.png), [events](../../.local/qa/claude-gate/fogwatch/events.png), and the [stitch between Foghorn Walk and Wrackford at offset 0](../../.local/qa/claude-gate/fogwatch/stitch.png)

## Binaries

| File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- |
| `.local/qa/claude-gate/fogwatch/map.bin` | **36 × 28** | General + Slateport | `5b3dff69…3a38` |
| `.local/qa/claude-gate/fogwatch/border.bin` | 2 × 2 | | `1cedb5b1…d513`, round trees `1D4 1D5 / 1DC 1DD` |

- **Padded size:** (36 + 15) × (28 + 14) = 2,142.
- **Tilesets:** the same as both neighbors, so the seams render natively.
- **Height:** 28 rows rather than 26. From the beach (row 22), the camera reaches row 27, so the sea runs to the map's bottom edge and no border shows below the water.

## Connections

All four offsets are 0. Replace the old Foghorn `right` −3 / Wrackford `left` 3 pair.

| Map | Direction | Offset | Shared walkable cells |
| --- | --- | --- | --- |
| Foghorn Walk | `right` | 0 | Foghorn (71, 9–10) ↔ Fogwatch (0, 9–10), a sand lane |
| Fogwatch Village | `left` | 0 | |
| Fogwatch Village | `right` | 0 | Fogwatch (35, 12–13) ↔ Wrackford (0, 12–13), 202 paving |
| Wrackford Port | `left` | 0 | |

- **Neighbors:** no cell changes on Foghorn Walk or Wrackford.
- **West edge:** Fogwatch's west edge is forest except rows 9–10, matching Foghorn's tree belt (rows 0–8) and its x 70–71 trees (rows 11–25).
- **East edge:** Fogwatch's x 34–35 are `0C7` hedge except rows 12–13, continuing Wrackford's x 0–1 hedge.
- **Edge cells:** the only walkable edge cells are those four pairs. The north and south edges have none.

## Layout

- **Lane:** the sand lane from Foghorn becomes market paving (Slateport `208`–`21A`) at x 8. It runs along rows 9–10 to the east square (x 26–31, rows 9–13), then leaves at rows 12–13 on Wrackford's `202` paving.
- **North row:**
  - the **Mart**, General's native Mart, at x 9–12, with its door at **(10, 8)**;
  - the keepers' **row house**, Slateport's two-unit terrace, at x 15–24. The left unit's door at **(16, 8)** is the keeper's cottage. The right unit has windows only, so no unused door shows.
  - Forest fills the corner east of the terrace.
- **Market court (landmark):** a fenced court below the lane, entered under Slateport's market-gate awning at x 12–16, rows 11–13.
  - The awning and the paving under it are walkable. The posts and the fence (`148`/`149`/`14A`, row 13) are solid.
  - Two blue stalls at x 8–12 and 17–21 on rows 14–16, with an aisle under the gateway.
  - The traders' crates are on row 17 and in the east square at (27–28, 11) and (30–31, 9).
  - Flower beds sit either side of the gateway.
- **Rock shoulder:** General long mounds between the market and the sea, at x 6–13 and 15–21 on rows 18–20, plus x 27–31 on rows 16–18. There's a gap at x 14 and open grass at x 6–7 and x 22–26, all leading down to the beach.
- **Beach and sea:** a sand beach on rows 21–22 (x 6–31), using General `119` over `12C`, the same shore vocabulary as Foghorn Walk. The sea fills rows 23–27, with two rocks.
- **Elevation:** walkable land is z3, water is z1, and everything else is blocked. The doors are `0x3041` and `0x32DC`, walkable z3.

**Reachability:** a flood fill from (0, 9) reaches all **326** walkable cells, including both doors and both east-edge cells.

## Event cells

| What | Cell | Notes |
| --- | --- | --- |
| Warp slot 0, shop door | (10, 8) | To shop slot 0. Arrival and approach at (10, 9). |
| Warp slot 1, cottage door | (16, 8) | To cottage slot 0. Arrival and approach at (16, 9). |
| Sign, main road (`MeridianFogwatch_Directions`) | (24, 11) | Solid. Read from (24, 10) on the lane. |
| Sign, market (`MeridianFogwatch_MarketSign`) | (11, 12) | Solid, beside the gateway. Read from (11, 11). |
| Crate tender (`CRATE_TENDER`) | (17, 17) | Facing right, toward the crates at (18–19, 17), lashing them down. Talk from (16, 17). This is Sol's correction: (21, 17) would have cut off (20, 16–17). The fill then reaches all 323 remaining cells. |
| Port directions (`PORT_DIRECTIONS`) | (31, 11) | Facing down, beside the exit lane (rows 12–13 stay clear). Talk from (31, 12). |
| Beach (optional) | (18, 21) | **Request:** please add one ambient resident here, such as a keeper watching the fog bank, facing down. The beach is a side path, so it needs something to find. Neon could draft the line under the new drafting role if you prefer. |

**Fishing:** the cove is reachable from the beach (rows 21–22) facing south. If rods should work there, it needs a water table. Otherwise it gives the native "not even a nibble". Your call.

**Not yet tested:** nothing has run in mGBA, because the map isn't registered. After wiring, Claude will walk:
- both seams in both directions and both doors;
- the market, the beach and the camera edges at both seams and the beach corners;
- sprite layering under the awning and next to the mounds;

and then score the village.

## Shop and cottage interiors

Neon drafted both interiors from native Emerald layouts under the drafting role. Claude reviewed them and made one change: the shop's back-wall stockroom door, `0x611`/`0x619` at (8, 0–1), became plain wall `0x613`/`0x61B`, because a door that never opens suggests an interaction the room doesn't have. Binaries are in `.local/qa/claude-gate/fogwatch-int/`. Neon's draft notes are in `.local/qa/neon-fogwatch-int/REPORT.md`.

| Map | Size | Tilesets | `map.bin` | `border.bin` |
| --- | --- | --- | --- | --- |
| Fogwatch Shop (map 78, layout 864) | **11 × 8** | Building + Shop | `d9710acd…036d` | `efef8d5a…9d70` |
| Keeper's Cottage (map 79, layout 865) | **10 × 9** | Building + GenericBuilding | `f2373a10…58c8` | `9ff63640…a24d` |

- **Shop:** this is `LAYOUT_MART` with the native counter, a varied back wall, one freestanding shelf, two palms and a stool.
  - **Door mat:** (3, 7) and (4, 7), native z0, warp slots 0 and 1, both returning to village warp 0. Arrive at slot 0. The approach is (3–4, 6).
  - **Clerk:** at (1, 3), facing down behind the counter. Talk from (1, 5) across the counter, or from (3, 3).
- **Cottage:** `LAYOUT_HOUSE4`'s timber and tatami family. No Bellmouth or Clayturn house uses it.
  - **Furniture:** a bookshelf, porthole windows either side of a hanging chart, a cabinet, a low table with cushions, and jars.
  - **Door mat:** (3, 8) and (4, 8), native z0, warp slots 0 and 1, both returning to village warp 1. Arrive at slot 0. The approach is (3–4, 7).
  - **Keeper:** at (4, 3), facing down. Talk from (4, 4).
- **Reachability:** every walkable cell is reachable from the mats, apart from the shop's native closed clerk bay at (0–1, 2–3). That matches `LAYOUT_MART`.

**Region map:** (12, 9) for Fogwatch is fine with Claude.

# Wrackyard layout handoff

This follows the approved [Badge 6 zoning](ZONING.md). Claude composed the new southern climb. The map keeps its ID (group 75, map 35) and its layout `LAYOUT_MERIDIAN_WRACKYARD`. Only the layout's height and block data change.

- **Composition script:** `.local/qa/claude-badge6/wrackyard.py`
- **Renders:** [grid](../../.local/qa/claude-badge6/wy1/grid.png), [plain](../../.local/qa/claude-badge6/wy1/plain.png), [new section](../../.local/qa/claude-badge6/wy1/crop-new.png), [the seam with Wrackford](../../.local/qa/claude-badge6/wy1/seam-wrackford.png)
- **Before evidence:** Neon's baseline, `.local/qa/neon-badge6-baseline/`, on ROM `097f656f…e0cf`

## Binaries

| File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- |
| `.local/qa/claude-badge6/wy1/map.bin` | **40 × 64** (was 40 × 24) | General + Facility, unchanged | `b9b79d50…e2d1` |
| `game/data/layouts/MeridianWrackyard/border.bin` | 2 × 2 | | unchanged, `dfab29d8…1356` |

- **Rows 0–23** are byte-for-byte the committed layout (`26061585…cf55`). Rows 24–63 are new.
- **Padded size:** (40 + 15) × (64 + 14) = 4,290.
- **Sol:** change `"height": 24` to `64` for `LAYOUT_MERIDIAN_WRACKYARD` in `patches/meridian.patch`, then install the `map.bin` above.

## Connections

No offset changes.

| Map | Direction | Offset | Shared walkable cells |
| --- | --- | --- | --- |
| Wrackyard | `down` | −29 | Wrackyard **(5–7, 63)** ↔ Wrackford (34–36, 0). The seam lane moves from row 23 to row 63, in the same columns. |
| Wrackford Port | `up` | 29 | unchanged |
| Wrackyard | `right` | −13 | Wrackyard (39, 8–10) ↔ Copperhold, unchanged |

- **Wrackford side:** no cell changes. Its x 33 and x 37 hedge (`0C7`) meets Wrackyard's x 4 hedge at rows 62–63 and its tree pair at x 8–9.
- **Old seam lane:** Wrackyard (5–7, 22–23) stays walkable road and now continues south. **Old saves** standing there or anywhere in rows 0–23 keep their exact position. A save on Wrackford's north edge walks into row 63 instead of row 23. Sol checks the native and pending Continue cases with Neon's fixtures (`.local/qa/neon-badge6-fixtures/`, in progress).

## Layout

The road stays 3 tiles wide throughout. The new section goes, in walking order from Wrackford:

1. **Entrance lane:** x 5–7, rows 55–63. It has grass verges and a **sign at (8, 60)**.
2. **Lower haul road:** rows 55–57, east to x 37.
3. **East leg:** x 30–32, rows 34–57.
4. **Upper road:** rows 34–36, west to x 5.
5. **West leg:** x 5–7, rows 24–36, joining the old lane at (5–7, 23).

- **Landmark, the breakers' yard (x 10–27, rows 39–52):** Facility work floor `229` inside a Route 117 white rail fence. It holds stacks of stripped hull plates (girders `21F`/`227`/`22F`, the same as the old yard at rows 13–16) and Aqua Hideout cargo crates (`3D8`–`3DD`). The gate is at **(17–19, 52)**, with a short drive to the haul road and a **sign at (21, 53)**. The yard is an optional visit with one way in and out. It's visible from the haul road as soon as the player leaves the entrance lane.
  - **Change from the zoning packet:** Emerald has no outdoor gantry crane, and Stern's shipyard girders are an interior wall assembly. So the landmark is the yard and its scrap stacks, continuing the old yard's hull-plate motif.
- **Ledge terrace (x 34–37, rows 38–54):** the optional loop. You enter it from the haul road's east end (33–37, 53–54), walk north through a tall-grass bed (rows 41–46), and drop **west** onto the east leg from any cell of the Route 116 ledge column at x 33 (`0FE` cap at row 38, `085` at rows 39–52). The top is closed by trees.
- **Grass:** three tall-grass beds, all reached from the road: rows 58–61 (x 14–21), rows 28–33 (x 10–27, stepped) and the terrace bed.
- **Trees:** every mass is a native 2 × 2 pair on even columns. The new section has no hedge-filler strips. The only `0C7` cells are at x 4, rows 62–63, matching Wrackford's hedge-lined lane.
- **Reachability:** all 1,195 walkable cells are reachable from the Wrackford seam, counting the west-jump ledges. Nothing is stranded, and the old lane and the Copperhold edge are both reached.

## Events for Sol

All existing events keep their coordinates: Dax (19, 8), Mack (36, 11), the Soft Sand (5, 10), and the signs at (10, 18) and (16, 8).

| New event | Cell | Notes |
| --- | --- | --- |
| Entrance sign | (8, 60) | Read from (7, 60). Suggested text: "WRACKYARD / North to COPPERHOLD CITY." |
| Yard sign | (21, 53) | Read from (21, 54) or (20, 53). Suggested text: "BREAKERS' YARD / Hull plates sorted for scrap. Keep clear of the stacks." |
| Trainer 1, **main road** | (9, 26), facing **left**, sight ≥ 5 | Covers the west leg's whole crossing (row 26 is walkable only at x 4–9), so it can't be bypassed. This is the stretch's second main-path fight after Mack. The first proposal, (29, 45) facing right, could be skipped by dropping off the terrace ledge (x 33, rows 39–44) onto the east leg north of its lane. Sol caught this during wiring. |
| Trainer 2, yard | (12, 49), facing **right** | Sight line runs along the clear yard aisle, row 49 (x 13–23). It can be avoided by staying out of the yard. |
| Trainer 3, terrace | (36, 50), facing **up** | Watches column 36 of the terrace. It can be avoided by skipping the terrace, or by walking up x 34–35. |
| Trainer 4, grass verge | (10, 29), facing **right** | Sight line runs across the upper grass bed (row 29). It can be avoided from the upper road. |
| Visible item | (37, 39) | The terrace's top corner, the reward for the loop. From there, the ledge column at x 33 drops the player back onto the east leg. |
| Hidden item | (26, 51) | The scrap pit's southeast corner, behind the stacks. |

**Sol** sets the teams from the curve drafts, the item choices and flags, and whether the wild table needs anything new for the extra grass. Sight-line lengths assume the default trainer range. Claude rechecks them against the real objects in the mGBA walk.

## Not yet tested

This is a layout draft only. It hasn't been built, walked or scored, and Claude hasn't scored it in `MAP_AUDIT.md`. After Sol installs it and builds, Claude walks both seams and the terrace loop in mGBA and scores the map.

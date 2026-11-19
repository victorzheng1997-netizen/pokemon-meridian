# Bellmouth City layout handoff (Claude → Sol)

Victor approved the zoning on 2026-11-19. Claude composed the layout from native Slateport and General assemblies. This file owns the coordinates. Sol owns registration, `map.json`, scripts, and the patch.

- **Layout file:** `.local/qa/claude-gate/bell/map.bin`, SHA-256 `6c9b092dc84c4ceb812b3ac46d6cb53c44a7992a44833b05da66e78f6717e1f1` (revision 2: east bypass and south seam closed). Copy it to `game/data/layouts/MeridianBellmouth/map.bin` in the same commit as the new dimensions. The composition script is `.local/qa/claude-gate/bellmouth.py`.
- **Size:** 60 × 44 (was 37 × 26). Tilesets are unchanged: `gTileset_General` + `gTileset_Slateport`. The border is unchanged.
- **Preview:** [whole map](../../../.local/qa/claude-gate/bellmouth-v3.png)

## Connections

| Direction | Neighbor | Cells on Bellmouth's edge | Offsets |
| --- | --- | --- | --- |
| South | Kiln Road for now. Clayturn Town replaces it when that map is handed off. | Kiln Avenue (29–30, 43). (28, 40–43) and (31, 40–43) are forest. | Temporary: Bellmouth `down` offset **6**, Kiln Road `up` offset **−6**. Kiln Road's road cells 23–24 meet the avenue. |
| East | Foghorn Walk | Harbor Street (59, 21–22) | Bellmouth `right` offset **10**, Foghorn `left` offset **−10**, so Foghorn's current road rows 11–12 meet rows 21–22. Foghorn is rebuilt next, and its offset will be confirmed then. |

## Warps (keep the existing slot order, then append)

| Slot | Door | Old cell | New cell | Notes |
| --- | --- | --- | --- | --- |
| 0 | Clinic | (6, 18) | **(24, 36)** | General Center door |
| 1 | Shipping office (Pell) | (22, 15) | **(34, 19)** | 4-wide house. The door tile `0x2DC` has collision 1 with door behavior, as on Slateport's Name Rater house |
| 2 | Orrin's Gym | (29, 14) | **(51, 29)** | Reached from Garden Row and the Gym lane, not straight from Harbor Street |
| 3 | Department store 1F | new | (42, 18) | |
| 4 | Maritime museum | new | (35, 7) and (36, 7) | Two-cell entrance on the harbor platform, both to the same interior warp, as in Slateport |
| 5 | Sluice field office 1F | new | (40, 30) | Shipyard building, across Harbor Street from the shipping office |
| 6 | Ferry office | new | (7, 20) | Slateport harbor hall |
| 7 | Name Rater | new | (7, 36) | |
| 8 | House A (sail mender) | new | (13, 36) | |
| 9 | House B (tally clerk) | new | (35, 36) | |
| 10 | House C | new | (41, 36) | Optional extra household. Victor asked for more NPCs. |
| 11 | House D | new | (47, 36) | Optional extra household |

Claude will compose the new interiors next and send their sizes. Until then, you can register the exterior with slots 0–2 and leave the new doors unwarped.

## Gate, fallback, and scripted cells

- **Foghorn gate** (Signal Badge + Pell's lead): this replaces `setmetatile(34, 19/20, 0x234)`. Use `setmetatile(58, 21, 0x33E, TRUE)` and `setmetatile(58, 22, 0x33F, TRUE)`, a crate-stack roadblock across Harbor Street. The open layout has street tiles there (`0x209`/`0x219`).
- **Continue fallback:** (10, 21) → **(29, 40)**, on Kiln Avenue by the south entrance.

## Signs (tile already placed; add the bg_event)

| Sign | Old | New |
| --- | --- | --- |
| Welcome / arrival | (8, 21) | (31, 39) |
| Shipping office | (18, 15) | (32, 20) |
| Harbor lookout (fog-bell beacon) | (19, 10) | (49, 6). The lighthouse body; read it from the garden at (49, 7) |
| Foghorn / east road | (28, 21) | (56, 23) |
| Gym | (25, 17) | (50, 30) |
| Ferry office (hours closure) | new | (11, 20) |
| Department store directory | new | (39, 19) |
| Maritime museum | new | (33, 9), beside the museum stairs (moved from (31, 7) so the platform ring connects) |
| Sluice field office | new | (37, 30) |
| Name Rater | new | (10, 36) |
| Clinic lane | new | (22, 36) |

## Residents (18 outdoor roles from RESIDENTS.md)

| Role | Cell | Facing |
| --- | --- | --- |
| Jo, south arrival | (28, 39) | right |
| Cora, fish stall vendor | (14, 17), the stall's counter-row vendor cell | down |
| Teal, rope stall vendor | (19, 17), vendor cell | down |
| Nessa, fruit stall | (22, 19), beside the fruit baskets | left |
| Dock watch (existing object; Good Rod) | (14, 8) → **(26, 12)**, by the fishing pier | up |
| Hal, loader | (51, 17), cargo yard | any |
| Mira, deckhand | (12, 12), at the ferry pier mouth | up |
| Hett, fog-bell keeper | (51, 8), on the breakwater | left |
| Ivoa, kid | (23, 16), market edge | down |
| Bea, kid | (18, 38), South Lane | wander (1) |
| Sima, retired pilot | (34, 27), plaza east garden | left |
| Opal, shell listener | (5, 12), west quay | up |
| Gus, Wingull counter | (44, 12), breakwater base | up |
| Leni, errand runner | (44, 20), by the store | left |
| Ibis, window painter | (38, 9), museum platform garden | up |
| Dev, freight sorter | (31, 16), Kiln Avenue | left |
| Ruth, east-road walker | (55, 22), Harbor Street by the gate | right |
| Ewan, bicycle admirer | (26, 37), by the clinic | up |
| Pell, scene object after the vault | (41, 31), Garden Row outside the field office door | up |

All cells above are walkable at elevation 3. No more than 16 objects are on screen at once from any position, and the 18 roles are spread across four districts.

## Revision 2 (Sol's validator finding)

Harbor Street had a grass row at (57–59, 23), so players could walk around the crate gate. Everything from row 23 down at x 57–59 is now forest, paired from the top, so (58, 20) and (58, 23) are solid and Harbor Street (x 57–59, rows 21–22) is the only way east. (28, 40–43) is forest too, which frames the south seam. Jo moved up one row.

## Sluice field office (two new maps)

Composed from Stern's Shipyard and Mossdeep Space Center assemblies. Both floors use `gTileset_General` + `gTileset_Facility`. Files are in `.local/qa/claude-gate/office/`, and the composition script is `.local/qa/claude-gate/fieldoffice.py`.

| Map | Size | File | Warps |
| --- | --- | --- | --- |
| Field office 1F | 18 × 13 | `fieldoffice_1f.bin` | Exit mat (7, 12) and (8, 12) → Bellmouth slot 5 (40, 30). Stairs up (14, 1) → 2F (14, 1) |
| Field office 2F | 18 × 14 | `fieldoffice_2f.bin` | Stairs down (14, 1) → 1F (14, 1) |

**1F.** The crew office with desks is on the west. A crate wall runs from the back wall at x 9 and across rows 6–8, with a single gap at (12, 6–8). Every route from the door to the stairs passes that gap. This was checked by a flood fill: blocking the gap disconnects the stairs.
- **Jory** (required): (12, 5), facing down, sight 3, covers the gap.
- **Moss** (optional): (6, 6), facing left.
- **Staff door:** the wall control panel at (6, 1), read from (6, 2).
- **Publicity notice:** the poster at (3, 1), read from (3, 2). A second poster is at (8, 1).

**2F.** The vault is the railed cage at (2–9, 3–10), against the back wall under a window.
- **Internal gate:** (6, 10). It's open (walkable `0x229`) in the base layout. Close it with `setmetatile(6, 10, 0x269, TRUE)` if the scene needs the vault locked before Arden.
- **Arden** (required): (4, 11), facing right, sight 3. That covers (5–7, 11), the approach to the gate.
- **Carbon copy / ledger:** the table at (6–7, 4–5), read from (6, 6) facing up.
- **Phone:** the desk at (3–4, 4–5), read from (3, 6).
- **Sorting manifest:** the desk at (3–4, 7–8), read from (3, 9).
- **Window:** (5, 1), read from (5, 2), outside the cage.
- **Sample tank:** the machine bay at (11–16, 5–10). Inspect it from (14, 4) facing down, with the bg at (14, 5).
- **Tamsin** (optional): (16, 11), facing left.
- **Wick** (optional): (1, 5), facing down. That gives the west aisle a purpose.
- **Vane and Rusk:** start inside the vault, for example Vane at (5, 6) and Rusk at (7, 7). Exit path: (6, 10) gate → (6, 11) → east along row 11 to (10, 11) → north up x 10 to (10, 2) → east along row 2 to (14, 2) → stairs (14, 1). Every cell on it is walkable.

## Remaining Bellmouth interiors (nine new maps)

Composed by `.local/qa/claude-gate/interiors.py` from native Emerald furniture, in new arrangements, with every word copied from a native map with the same tilesets. Files are in `.local/qa/claude-gate/int/`. A flood fill from every entrance reaches every walkable cell except the clerk's spot behind the 1F counter (native, as in Lilycove's store) and the closed boarding area behind the ferry rail.

| Map | Size | Tilesets | File (SHA-256 prefix) | Warps |
| --- | --- | --- | --- | --- |
| Department store 1F | 16 × 9 | Building + Shop | `store_1f.bin` (7d95661a19256379) | Exit (7, 8) and (8, 8) → Bellmouth slot 3 (42, 18). Stairs up (13, 1) → 2F (13, 1) |
| Department store 2F | 16 × 9 | Building + Shop | `store_2f.bin` (ec15b23913c57818) | Stairs down (13, 1) → 1F (13, 1) |
| Maritime museum | 20 × 9 | Building + OceanicMuseum | `museum.bin` (75ba1e0335fb6daf) | Exit (9, 8) and (10, 8) → Bellmouth slot 4 (35, 7) / (36, 7) |
| Ferry office | 16 × 10 | General + Facility | `ferry.bin` (11c382764269b119) | Exit (7, 9) and (8, 9) → slot 6 (7, 20). Dock doorway (7, 1) has no warp until the postgame ferry |
| Name Rater | 11 × 8 | Building + GenericBuilding | `namerater.bin` (d936f67d6cdaebd0) | Exit (4, 7) and (5, 7) → slot 7 (7, 36) |
| House A (sail mender) | 11 × 8 | Building + GenericBuilding | `house_a.bin` (7d00fab7faf45180) | Exit (4, 7) and (5, 7) → slot 8 (13, 36) |
| House B (tally clerk) | 11 × 8 | Building + GenericBuilding | `house_b.bin` (e0c8c49a0e12b912) | Exit (4, 7) and (5, 7) → slot 9 (35, 36) |
| House C | 11 × 8 | Building + GenericBuilding | `house_c.bin` (ce8bf97587332cb9) | Exit (4, 7) and (5, 7) → slot 10 (41, 36) |
| House D | 11 × 8 | Building + GenericBuilding | `house_d.bin` (d7688a052e2ccb98) | Exit (4, 7) and (5, 7) → slot 11 (47, 36) |

| Map | People | Interactions |
| --- | --- | --- |
| Store 1F | Mae (4, 2) behind the counter, facing down; the player talks across the counter from (4, 4). Solly (10, 5) | Floor directory on the wall at (9, 1), read from (9, 2) |
| Store 2F | Idra (7, 6) inside the U-counter, facing up; the player talks from (7, 4). Linnet (14, 8) | Floor directory (9, 1), read from (9, 2) |
| Museum | Ina (15, 4), facing down, by her research table (14–17, 5–7). Umi (6, 3) | Plaques 1–4: the wall cases at (3, 1), (7, 1), (12, 1), (16, 1), each read from the row-2 cell below; add the x+1 twin for each case. Plaque 5, the gauge-network model case: (9, 5) and (10, 5), read from (9, 4) / (10, 4). Plaque 6, the storm bell table: (3, 5) and (4, 5), read from (3, 4) / (4, 4) |
| Ferry office | Fen (2, 6) by the ticket desk, Doss (13, 6) by the mechanic's desk | Service-suspension placard on the boarding rail at (8, 4), read from (8, 5). The boarding gate is closed rail (collision 1). The postgame script opens it |
| Name Rater | Lark (6, 4), facing left, at the desk (4–5, 4–5) | — |
| House A | Sula (5, 4), facing left, at the mending table (3–4, 4–5); Tavi (8, 3) | Sail interaction on the table, (4, 5), read from (4, 6) |
| House B | Len (8, 4), facing left, at the ledger table (6–7, 4–5); Fia (2, 5) | Tally book on the table, (7, 5), read from (7, 6) |
| House C | (5, 4) and (8, 6) | — |
| House D | (6, 4) and (2, 3) | — |

## Not yet verified

These cells come from the layout data. Claude will walk the registered map in mGBA: both seams, every door, the gate both closed and open, the fallback, and the camera at the harbor and breakwater edges.

# Bellmouth City layout handoff (Claude → Sol)

Victor approved the zoning on 2026-11-19. Claude composed the layout from native Slateport and General assemblies. This file owns the coordinates. Sol owns registration, `map.json`, scripts, and the patch.

- **Layout file:** `.local/qa/claude-gate/bell/map.bin`, SHA-256 `84a9a872a36539443db7289530619728ed0d14c003541b7af402530d3dd31b66`. Copy it to `game/data/layouts/MeridianBellmouth/map.bin` in the same commit as the new dimensions. The composition script is `.local/qa/claude-gate/bellmouth.py`.
- **Size:** 60 × 44 (was 37 × 26). Tilesets are unchanged: `gTileset_General` + `gTileset_Slateport`. The border is unchanged.
- **Preview:** [whole map](../../../.local/qa/claude-gate/bellmouth-v3.png)

## Connections

| Direction | Neighbor | Cells on Bellmouth's edge | Offsets |
| --- | --- | --- | --- |
| South | Kiln Road for now. Clayturn Town replaces it when that map is handed off. | Kiln Avenue (29–30, 43) | Temporary: Bellmouth `down` offset **6**, Kiln Road `up` offset **−6**. Kiln Road's 3-wide road (23–25) meets (29–31); (31, 43) is walkable grass. |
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
| Maritime museum | new | (31, 7), Slateport's own sign tile on the platform |
| Sluice field office | new | (37, 30) |
| Name Rater | new | (10, 36) |
| Clinic lane | new | (22, 36) |

## Residents (18 outdoor roles from RESIDENTS.md)

| Role | Cell | Facing |
| --- | --- | --- |
| Jo, south arrival | (28, 40) | right |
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

## Not yet verified

These cells come from the layout data. Claude will walk the registered map in mGBA: both seams, every door, the gate both closed and open, the fallback, and the camera at the harbor and breakwater edges.

# Fogwatch expansion: anchors for wiring

Claude's handoff to Sol for [Task 3 of the plan](FOGWATCH_EXPANSION_PLAN.md). Coordinates are map cells. "Facing" is the NPC's starting direction.

## Fogwatch Village (`MeridianFogwatch`)

- **Layout:** 52×33 (was 36×28), General + Slateport, unchanged `border.bin`. The new `map.bin` is at `.local/qa/claude-fogwatch/map.bin` (composer `.local/qa/claude-fogwatch/compose.py`). Copy it to `game/data/layouts/MeridianFogwatch/map.bin` in the same commit as the patch dimension change, so `main` always builds.
- **Lock:** every old walkable cell keeps its collision and elevation. My check reports 0 violations, and `save_lock.py check` should agree.
- **Connections:** unchanged. Left is Foghorn Walk at offset 0, right is Wrackford at offset 0. The road meets Foghorn Walk at rows 9–10, as before, and Wrackford at rows 12–13, now from x 51. Row 14 at x 51 is grass, matching Wrackford's walkable (0,14).
- **Old events:** they stay where they are. Objects 1–4 (the crate tender, the port-directions woman, the beach resident and the TM Shadow Ball at (6,21)), the signs at (24,11) and (11,12), and the hidden Pearl at (11,16).
- **Market court:** the three boulders and the lone tree at (12–13,18–19) are gone. The court is open grass down to the shore, and the stalls, canopy and flower beds stay.

### Warps (append slots 2–5, in this order)

| Slot | Door cell | Destination |
| --- | --- | --- |
| 0 | (10,8) | shop (unchanged) |
| 1 | (16,8) | cottage (unchanged) |
| 2 | (44,10) | Keepers' house, warp 0 |
| 3 | (3,8) | West home, warp 0 |
| 4 | (29,8) | East home, warp 0 |
| 5 | (43,21) | Net loft, warp 0 |

### Signs and hidden items

- Sign tile at (43,11), facing the keepers' door: "SIGNAL KEEPERS' HOUSE".
- Hidden item 1 at the back-lane dead end (47,4).
- Hidden item 2 at the beach's west end (6,29).
- Both are optional corners with a way back.

### New townsfolk (6)

| # | Who | Cell | Movement |
| --- | --- | --- | --- |
| 5 | Signal keeper by the beacon, who explains why the sound signal matters | (33,7) | stationary, facing right toward the beacon |
| 6 | Fisher at the pier tip | (35,25) | stationary, facing down |
| 7 | Net mender in the loft yard | (44,24) | stationary, facing right |
| 8 | Child on the beach | (24,29) | wander, x range 2, y range 0 |
| 9 | Gardener by the east home | (27,6) | wander 1 (stays out of the doorway at (29,8)) |
| 10 | Villager at the Foghorn Walk gate | (5,11) | stationary, facing up |

Keep every wander box out of the doorways, the pier cap at (35,21) and the seam columns 0 and 51.

## Interiors

Each is a native Emerald room copied unchanged into a new layout folder. Use the folder name as the layout name, with `_Layout`.

| Map | Layout folder | Size | Tilesets | Exit mats (warp 0, 1) | NPC cells |
| --- | --- | --- | --- | --- | --- |
| `MeridianFogwatchKeepers` | `MeridianFogwatchKeepers` (Slateport Fan Club room) | 14×11 | Building + PokemonFanClub | (6,10), (7,10) → Fogwatch slot 2 | head keeper and gift (11,4); keeper on watch (6,2) |
| `MeridianFogwatchHomeWest` | `MeridianFogwatchHomeWest` (Petalburg House 1) | 10×9 | Building + GenericBuilding | (3,8), (4,8) → slot 3 | (7,4), (4,4) |
| `MeridianFogwatchHomeEast` | `MeridianFogwatchHomeEast` (Mossdeep House 1) | 11×8 | Building + GenericBuilding | (3,7), (4,7) → slot 4 | (3,3), (7,4) |
| `MeridianFogwatchNetLoft` | `MeridianFogwatchNetLoft` (Pacifidlog House 1) | 10×9 | Building + GenericBuilding | (4,8), (5,8) → slot 5 | (3,5), (6,4) |

- The NPC cells are the native object cells for each room.
- Map settings follow `MeridianFogwatchCottage`: indoor, `MAPSEC_MERIDIAN_FOGWATCH`, same music.

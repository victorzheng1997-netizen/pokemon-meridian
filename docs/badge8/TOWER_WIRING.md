# Signal Tower, three floors: layout and wiring

Claude composed and wired the tower on 2026-11-24 while Sol was out of budget, for Sol's audit. The IDs are in [ZONING.md](ZONING.md#id-reservations). Neon's research is in `.local/qa/neon-badge8-tower-research/` and its team drafts are in `.local/qa/neon-badge8-teams/`. The layouts are built by `.local/qa/claude-badge8/tower.py`.

## Tileset

All three floors use **Building + Facility**, Neon's recommendation. Facility supplies the Space Center's steel floor, storm windows, wall racks, stairs, desks and blueprint tables, plus the Route 112 Cable Car Station's pit catwalk. Building keeps the native PC (`0x004` off and `0x005` lit) as the receiver console. 1F moved from Lab to Facility. No tileset needs registering.

## Floors

| Floor | Map | Size | Landmark | Stairs |
| --- | --- | --- | --- | --- |
| 1F | `MAP_MERIDIAN_SIGNAL_TOWER` (unchanged ID) | 16 × 12 (unchanged) | The storm desk: two storm-chart tables, a storm-watch desk with the receiver log, and an east relay desk | Up at (13, 1), warp 2 |
| 2F | `MAP_MERIDIAN_SIGNAL_TOWER_2F` (93) | 20 × 12 | A dark shaft with a relay status board on its rail. A one-wide catwalk at x 10 runs along the white partition. | Down at (16, 1), warp 0; up at (3, 1), warp 1 |
| 3F | `MAP_MERIDIAN_SIGNAL_TOWER_3F` (94) | 16 × 10 | A wall of windows above the receiver bank. The console is at (11, 5), Pell is beside it, and his survey table is below. | Down at (3, 1), warp 0 |

- **Route:**
  - 1F: from the door, go around the storm charts to the stairs at the north-east.
  - 2F: arrive at the north-east, walk west and take the catwalk south along the shaft. Then cross the south hall west, pass the end of the balcony rail, and reach the stairs at the north-west.
  - 3F: arrive at the north-west and cross to the receiver.
- **Stairs:** the stairs on each floor sit at the opposite end from the floor's arrival point, so no stair is stacked above another.
- **Wall row:** row 0's top-wall tiles are passable in the native maps. Here they're blocked, so the validator finds no stray components.
- **Save safety:** 1F keeps its size, its door cells (7, 11) and (8, 11), Highmoor's warp 2, and the Continue cell (7, 9), which stays walkable floor.
  - `SetContinueGameDestination` keeps a saved cell that is still walkable, and moves a blocked one to the map's Continue cell. Neon confirmed both on `tw2`: an old save at (11, 8) resumed in place, and one at (11, 9), now under the east desk, resumed at (7, 9).
  - Pell, the reset and the survey moved to 3F with the same flags (`FLAG_MERIDIAN_HIGHMOOR_SIGNAL`, `FLAG_MERIDIAN_HIGHMOOR_SURVEY`).
  - The receiver log stays on 1F. It still switches to the watch record after the survey.

## Events

| Floor | Event | Notes |
| --- | --- | --- |
| 1F | HALE (960, Expert, required) at (12, 2), facing right | Talk, or step on the trigger at (13, 2), which the `VAR_TEMP_1` = 0 condition gates. Without the Summit Badge he turns the player back one step. With it, he battles once (`trainerbattle_no_intro`). `ON_LOAD` sets `VAR_TEMP_1` after his defeat. Neon drafted him as a Pokémon Ranger, but Emerald's native Ranger sprite is the Camper, which is Finn's, so he became an Expert. |
| 1F | VERA (961, optional) at (14, 7), facing down, sight 3 | East bay, off the route |
| 1F | Receiver log at (1, 9) | Read from (1, 10) |
| 1F | Hidden Ultra Ball at (15, 11), `0x27B` | South-east corner |
| 2F | LARK (962, required) at (10, 10), facing up, sight 3 | His sight covers the catwalk exit at (10, 7)–(10, 9). The validator checks that every path to the 3F stairs passes it. |
| 2F | OTTO (963, optional) at (1, 7), facing down, sight 2 | Guards the south-west equipment bay |
| 2F | Magnet item ball at (1, 10), `0x27A` | The bay pickup |
| 2F | Relay status board at (14, 4) | Read from (14, 3). The text changes after the reset. |
| 3F | Pell at (12, 6), facing left | Same branches and text as before. The pre-badge line can't be reached now. |
| 3F | Reset console at (11, 5) | Read from (11, 6). `ON_LOAD` relights it with `setmetatile(11, 5, 0x005)`. |
| 3F | BRANT (964) at (6, 8), facing left, sight 3; ASTRID (965) at (15, 7), facing left, sight 2 | Both optional and both off the route to the console |
| 3F | Storm watch rota at (2, 6) | Read from (2, 5) |

## Engine patch (appended hunks)

- `layouts.json`: 1F's secondary becomes `gTileset_Facility`. Layouts 879 and 880 are added.
- `map_groups.json`: maps 93 and 94 are added.
- `event_scripts.s`: includes for both new floors.
- `overworld.c`: Continue cells 2F (16, 2) and 3F (3, 2).
- `flags.h`: `0x27A` and `0x27B`.
- `opponents.h`: trainers 960–965. `TRAINERS_COUNT_EMERALD` becomes 966 and rises again when the Cloudstep and Gym trainers land.
- `trainers.party`: Neon's six tower teams, unchanged except HALE's class. Legality: `0 problem(s)`.

## Validator (`scripts/validate-content.py`, Sol's file, edited under the 2026-11-24 arrangement)

- HALE's trigger is a gate tied to the Summit Badge (`GATE_TRIGGERS`).
- All tower floors count as sixth-badge maps. The Copperline and Highmoor check now expects the upper floors to stay closed until the Summit Badge.
- New checks:
  - HALE holds the stairs before the badge, and his trigger covers every path to 2F.
  - LARK's sight covers every path to 3F.
  - Pell, the reset, the rota, the Magnet and the board are reachable after the badge.
- Result: pass, 95 maps, with the same advisories as Badge 7's `wire7`.

## Sol's audit

- **Items:** the Magnet and the Ultra Ball are placeholders.
- **AI:** HALE and LARK use Check Bad Move.
- **Two balance flags from Neon:** LARK's Pelipper has Keen Eye instead of Drizzle, and SONJA's Staraptor has no Close Combat (she's a Cloudstep trainer, not installed yet).

### Sol's ID and wiring audit (2026-11-24, read-only, at `0a471f8`)

The IDs, flags, patch hunks and validator logic all pass. Sol found two old-save gaps, and Claude fixed both in `4487ad0` (ROM `cs5`, `a1eb2225…36bf9`):
- **An old save on HALE's trigger cell (13, 2).** That cell was floor in the one-room tower, so Continue keeps the player there. A coord event only fires on a completed step, so stepping north reached the stairs without HALE. Now 1F's `MAP_SCRIPT_ON_FRAME_TABLE` runs `MeridianSignalTower_ResumeOnTrigger` once on load (`VAR_TEMP_2`). If HALE is unbeaten and the player stands at (13, 2), it runs HALE's trigger. The validator checks that the hook exists and names the trigger's cell.
- **A pending Continue warp by coordinates skipped the blocked-cell check.** `SetContinueGameDestination` now sends a `WARP_ID_NONE` Continue warp into a Meridian map through the same check as a saved position. A warp by slot number and a non-Meridian warp behave as before. **Sol:** please confirm this when you're back, because save behavior is yours.


# Coldrun Gym (Petra's Frozen Intake): anchors for wiring

Claude's handoff to Sol.
- **Design:** [GYM_REDESIGN.md](GYM_REDESIGN.md#coldrun-gym-petras-frozen-intake). Vic approved it on 2026-12-05.
- **When to wire:** after FB24, in its own fix build (FB25).

## Rules

- **Option A** as for the other Gyms.
  - `MeridianColdrunGym` keeps its map ID and town-door warp slots 0 and 1.
  - It is already covered by the Gym walkability exception and the Continue safety rule.
  - **Fixture:** save in the old Gym at (10,8), on the old footbridge. That cell is now a rock, and the save must resume at the new door.
- **New map:** the intake cellar is a new map appended at the end of its group, `MeridianColdrunGymB1F` (name it as you like). Existing map IDs don't move.
- **IDs.** Petra, Skye, Elsie, Neve, Ross, Vail and Hedda keep their trainer IDs and parties. These stay as they are:
  - `FLAG_BADGE08_GET` and the Badge reward (Glacier Badge and TM Ice Beam, with `FLAG_MERIDIAN_COLDRUN_ICE_BEAM`);
  - the Icehouse story gate on `FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG`.
- **Flags.** `FLAG_MERIDIAN_COLDRUN_GYM_CROSSING` is reused as "winter intake opened" (see the story gate below). The ice state uses the native temp vars and `VAR_ICE_STEP_COUNT`, as in Sootopolis, so the puzzle needs no new persistent storage. Check that nothing else in Meridian uses `VAR_ICE_STEP_COUNT`.
- **New juniors: +2,** at Lv. 41–42, the band of Elsie and Hedda. The Gym has 7 juniors in total. A clean run fights 4 (the two landings), and the 3 in the cellar fight only a player who falls through the ice or climbs down the ladder.

## Layout

- **Main floor:** 17×26, Building + SootopolisGym (unchanged tilesets). This is the native Sootopolis Gym 1F frame with Claude's ice fields and landings.
  - **File:** `.local/qa/claude-coldrungym/map.bin` (sha256 `d38a13b3…`). The composer and checks are in the same folder: `compose.py`, `icesolve.py`, `dyn.py` and `anchors.json`.
  - Copy it into `game/data/layouts/MeridianColdrunGym/` in the same commit as the patch dimension change (21×18 → 17×26).
  - `border.bin` is unchanged.
- **Cellar:** 17×26, Building + SootopolisGym. It is the native Sootopolis Gym B1F, `.local/qa/claude-coldrungym/cellar.bin` (sha256 `117e9500…`, byte for byte the vanilla B1F). Give it the vanilla B1F border.
- **Statues:** (6,23)/(6,24) and (10,23)/(10,24). The bg events go on (6,24) and (10,24), with the existing statue text, or the Gym name and leader if there is none.
- **Dais:** Petra's dais is at x 6–10, rows 2–3, under the emblem.

## Mechanic: Sootopolis cracked ice

Run it exactly as in vanilla Sootopolis Gym 1F: the per-step callback `STEP_CB_SOOTOPOLIS_ICE`, the `special SetSootopolisGymCrackedIceMetatiles` on load, the stair checks, and the `warphole` fall. Only the map IDs and the stair thresholds change.

- **Region:** every ice tile lies inside the native puzzle region (x 3–13) on the tracked rows 6–8, 12–13 and 17–19. Rows 9 and 14 are floor landings with no ice.
- **Stairs:** the cells (8,16)/(8,15), (8,11)/(8,10) and (8,5)/(8,4) are already the native `20F` slide tiles in `map.bin`. Unlock them the vanilla way.

| Stage | Ice field | Rocks | Ice tiles | Unlock at `VAR_ICE_STEP_COUNT` | Solutions |
| --- | --- | --- | --- | --- | --- |
| 1 | x 7–9, rows 17–19, entered from the stairs at (8,19) | (9,17), (7,19) | 7 | 8 | 1 |
| 2 | x 5–11, rows 12–13, landing row 14 | (9,13) | 13 | 22 | 6 |
| 3 | x 3–13, rows 6–8, landing row 9 | (6,8), (7,8), (8,8), (10,7), (10,8), (12,8), (13,8) | 26 | 49 | 2 |

- **Thresholds.** They follow the vanilla count. The variable starts at 1, gains 1 per cracked tile, and gains 1 when each set of stairs unlocks. That gives 1 + 7 = 8, then 9 + 13 = 22, then 23 + 26 = 49. Vanilla uses 8, 28 and 67.
- **Landings.** A landing is plain floor. From it the player may step back onto any uncracked ice tile in the bottom row. Claude's solver allows for this.
- **Stage 2 hint:** clear the west loop first and save the east side for last.
- **Stage 3 hint:** tap the one-tile notches at (5,8) and (9,8) first, then go in at (11,8) for the long sweep.
- **Falling.** Stepping on cracked ice drops the player into the cellar at the same x and y. Every 1F ice cell lands on walkable cellar floor.
- **Claude's checks.**
  - An exact solver (`icesolve.py`), cross-checked against brute force, gives the solution counts above. It gives 4 for vanilla Sootopolis's top field and 2 for its middle field.
  - `dyn.py` simulates the landing juniors walking up to the player. Every solution stays valid and fights both juniors on each landing. If a wandering player draws a stage-3 junior forward early, the field is still solvable.

## Story gate: the winter intake

This replaces the footbridge.
- **Before the log** (`FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG` not set): on load, set the entrance stairs (8,21) to the native `20F` ice-stairs tile, so the player slides back down.
- **Opening it.** The WINTER INTAKE sign sits on the wall right of the stairs: bg at (9,21), read from (9,22) facing up. Keep its three states: "check with MINA", open, or already open. Opening sets `FLAG_MERIDIAN_COLDRUN_GYM_CROSSING`, plays `SE_ICE_STAIRS`, and redraws (8,21) with the stairs metatile from `map.bin`. Suggested line: "The pressure settles. The ice on the stairs melts away."
- **Summer sign.** The SUMMER INTAKE sign goes on the wall left of the stairs: bg at (7,21), read from (7,22). Its text is unchanged.
- **After the Badge** the stairs stay open.

## People

| Who | Map | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- | --- |
| Petra | 1F | (8,2) | down | – | on the dais, script unchanged |
| Skye | 1F | (11,3) | down | – | talk-only battle, as now |
| Guide | 1F | (7,24) | down | – | new rule line (below); keep the Badge line |
| Elsie | 1F | (5,14) | right | 1 | stage 2 landing, west end |
| Neve | 1F | (11,14) | left | 1 | stage 2 landing, east end |
| Ross | 1F | (3,9) | right | 2 | stage 3 landing, west end |
| Vail | 1F | (13,9) | left | 2 | stage 3 landing, east end |
| Hedda | cellar | (7,19) | right | 1 | watches (8,19), the way out of the stage-1 hollow |
| new junior 1 | cellar | (9,14) | left | 1 | watches (8,14), the way out of the stage-2 hollow. Lv. 41–42 |
| new junior 2 | cellar | (9,9) | left | 1 | watches (8,9), the way out of the stage-3 hollow. Lv. 41–42 |

- **Forced fights.** Every solution fights Elsie, Neve, Ross and Vail: 4 in all.
  - The landing juniors stand on the landing ends. Those cells are never needed, so they never block a solution.
  - Stage 3's juniors may walk up one cell, and `dyn.py` covers that.
- **Cellar.** The cellar juniors stand on cells under 1F floor or rock, so nobody lands on them. Each watches the only way out of their hollow. Beaten juniors stay beaten, so a second fall costs nothing.
- **Guide.** Suggested rule line, which Claude will edit: "The ice cracks when you step on it, and gives way if you step on it again. Crack every tile and the stairs open up.\pFall through and you'll have to climb back up from the cellar.\pFire, Rock and Steel moves work on PETRA's whole team. Fighting moves can't touch her FROSLASS!" These tips are checked against her current team: Abomasnow, Piloswine, Vanillish, Froslass and Walrein.
- **Lines.** Give the two new juniors short Gen 3-style lines on a theme of ice, valves or a cold cellar. Claude edits them.

## Warps

| Map | Cell | Slot | Goes to |
| --- | --- | --- | --- |
| 1F | (8,25), (9,25) | 0, 1 | town mat. Their destination in Coldrun is unchanged. |
| 1F | (11,22) | 2 | ladder down to cellar warp 0 |
| cellar | (11,22) | 0 | ladder up to 1F warp 2 |

**Removed:** the footbridge OnLoad and the metatile writes at (10–11, 8–9).

## Checks

These are the same as for FB24:
- validator, availability, `save_lock.py check`, smoke, text;
- **softlocks:**
  - every stage cleared and then failed;
  - a fall from each stage, the cellar route back up, and re-entry;
  - the ladder both ways;
  - saving while standing on ice, and on a landing after a battle (the cracked tiles and the stairs must restore after a battle);
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - one solution per stage;
  - a deliberate fall;
  - the winter-intake gate before and after the log;
  - the Badge.

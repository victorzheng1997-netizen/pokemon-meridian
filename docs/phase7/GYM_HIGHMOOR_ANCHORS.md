# Highmoor Gym (Corwin's Weather Vanes): anchors for wiring

Claude's handoff to Sol.
- **Design:** [GYM_REDESIGN.md](GYM_REDESIGN.md#highmoor-gym-corwins-weather-vanes). Vic approved it on 2026-12-05, and also approved the swap that gives Highmoor the rotating gates and gives Reedbud a different mechanic later.
- **When to wire:** after FB23, in its own fix build (FB24).

## Rules

- **Option A** as for the other Gyms.
  - `MeridianHighmoorGym` keeps its map ID and town-door warp slots 0 and 1.
  - It is already covered by the Gym walkability exception and the Continue safety rule.
  - **Fixture:** save in the old Gym at (2,9) (old floor, now a planter). It must resume at the new door.
- **IDs.** Corwin, Nila, Finch, Shear, Kite, Eider and Sidra keep their trainer IDs and parties. These stay as they are:
  - `FLAG_BADGE07_GET`;
  - the mast story gate (`MeridianHighmoor_CheckMast` and `MeridianHighmoor_MastLead`, on the guide and on Corwin);
  - the Badge reward.

  `FLAG_MERIDIAN_HIGHMOOR_WEST_DECK` and `_EAST_DECK` are retired, but stay allocated. The gate orientations live in temp vars, as in Fortree, so the puzzle needs no new persistent storage.
- **New juniors: none (+0).** The Gym keeps its 5 juniors (Finch, Shear, Kite, Eider, Sidra), and every run fights 4 of them. The revised maze forces those 4 fights without a new trainer, which keeps the EXP lower. Don't add the summit junior from the first draft.

## Layout

- **Size and tiles:** 24×30, Building + FortreeGym (unchanged tilesets). `border.bin` is unchanged.
- **Files:** the `map.bin` is `.local/qa/claude-highmoorgym/map.bin` (sha256 `fbfbabc0…`, revision 2, the vane maze). It replaces the first `44979a2b…` file in your working tree. The composer and checker are in `.local/qa/claude-highmoorgym/run_m8/` (`compose.py`, `layout.py`, `pick.json`, `juniors.py`), and the same pick is copied to `final.json`. Copy `map.bin` into `game/data/layouts/MeridianHighmoorGym/` in the same commit as the patch dimension change. The size is still 24×30.
- **Elevation:** walkable cells are elevation 3, and the mat is elevation 0.
- **Statues:** (8,27)/(8,28) and (15,27)/(15,28). The bg events go on the bases at (8,28) and (15,28), with the existing statue text, or the Gym name and leader if there is none.
- **Dais:** Corwin's dais is at x 9–13, rows 2–3, under the railing emblem.

## Mechanic: rotating gates ("weather vanes")

Add `PUZZLE_MERIDIAN_HIGHMOOR_GYM` to `rotating_gate.c`, next to Reedbud, with this config. A gate pivots on the top-left corner of cell (x, y), as in the engine. Orientation 0–3 = `GATE_ORIENTATION_0/90/180/270`.

| # | x | y | Shape | Orientation | Role |
| --- | --- | --- | --- | --- | --- |
| 0 | 12 | 22 | T1 | 90 | teaching vane in the entrance passage |
| 1 | 18 | 8 | T3 | 180 | summit approach |
| 2 | 18 | 11 | T1 | 270 | east climb |
| 3 | 9 | 9 | L2 | 270 | northwest decoy band |
| 4 | 13 | 16 | T1 | 0 | centre crossing to the east side |

- **Gate count.** Keep `MAX_GATES` under 12: this puzzle has 5.
- **Revision.** This replaces the 7-vane table from the first draft, in which vanes #4 and #6 could never turn.
- **Claude's state check.** The checker is a Python port of `rotating_gate.c` (`gates.py`), validated on Fortree, where it solves the Gym in 96 steps. Run it with `run_m8/climb.py` and `run_m8/juniors.py`.
  - **No traps:** every one of 7,408 reachable configurations can walk back to the door. This holds with the juniors and NPCs as obstacles.
  - **Route:** the shortest route is 110 steps with at least 7 vane pushes. With no vanes it would be 38.
  - **Every vane matters:** all 5 can swing, and removing any one shortens the route.

## People

| Who | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- |
| Corwin | (11,2) | down | – | on the dais, script unchanged |
| Nila | (14,4) | down | – | talk-only battle, as now |
| Guide | (13,27) | left | – | new rule line: "These are weather vanes. Push an arm and the whole vane swings, as long as nothing's in the way. Turn the wrong one and you may have to go around." Keep the mast lead and the post-Badge lines. |
| Finch | (10,23) | right | 3 | covers the entrance passage: every run fights him |
| Shear | (21,20) | left | 2 | east dead end beside the climb; sees (19,20) and (20,20) |
| Kite | (15,16) | up | 2 | centre crossing; sees (15,14) and (15,15) |
| Eider | (5,10) | left | 3 | west decoy dead end: optional |
| Sidra | (19,6) | left | 2 | summit court: a sight trainer (`TRAINER_TYPE_NORMAL`) on the entry row, so the only way in, (17,7) to (17,6), crosses her sight. Every run fights Sidra. Moved from (19,5) in FB89: from there, a route along row 6 slipped past her (Sol, piece 35 re-check). |

- **Forced fights.** `juniors.py` gives exactly 4 for every route: Finch, Shear, Kite and Sidra. Eider is optional. No junior stands on a cell any route needs.

## Warps and removed events

- **Town mat:** (11,29) and (12,29) = warp slots 0 and 1. Their destination in Highmoor is unchanged.
- **Removed:** the old `WestControl` and `EastControl` bgs, their OnLoad, and the lever metatile writes.

## Checks

These are the same as for FB23:
- validator, availability, `save_lock.py check`, smoke, text;
- softlocks: directed, including pushing every vane the "wrong" way from the entrance side and recovering;
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - the teaching vane both ways;
  - the full west route and the full east route to Corwin;
  - a return trip to the door;
  - re-entering the Gym resets the vanes;
  - the mast gate before and after.

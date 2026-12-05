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
- **New juniors: +1,** at Lv. 38, the band of Finch, Shear, Kite and Eider. The Gym has 6 juniors in total, and one run fights 4. This is fewer than the +3 in the design: the gate puzzle forces 4 fights with 6 juniors, which keeps the EXP lower.

## Layout

- **Size and tiles:** 24×30, Building + FortreeGym (unchanged tilesets). `border.bin` is unchanged.
- **Files:** the `map.bin` is `.local/qa/claude-highmoorgym/map.bin` (sha256 `44979a2b…`). The composer is `.local/qa/claude-highmoorgym/compose.py`, with `layout.py` and `final.json`. Copy `map.bin` into `game/data/layouts/MeridianHighmoorGym/` in the same commit as the patch dimension change.
- **Elevation:** walkable cells are elevation 3, and the mat is elevation 0.
- **Statues:** (8,27)/(8,28) and (15,27)/(15,28). The bg events go on the bases at (8,28) and (15,28), with the existing statue text, or the Gym name and leader if there is none.
- **Dais:** Corwin's dais is at x 9–13, rows 2–3, under the railing emblem.

## Mechanic: rotating gates ("weather vanes")

Add `PUZZLE_MERIDIAN_HIGHMOOR_GYM` to `rotating_gate.c`, next to Reedbud, with this config. A gate pivots on the top-left corner of cell (x, y), as in the engine. Orientation 0–3 = `GATE_ORIENTATION_0/90/180/270`.

| # | x | y | Shape | Orientation | Role |
| --- | --- | --- | --- | --- | --- |
| 0 | 12 | 21 | T1 | 90 | teaching vane in the entrance passage |
| 1 | 6 | 12 | L2 | 270 | west gallery exit |
| 2 | 18 | 8 | T1 | 0 | summit approach (both routes push it twice) |
| 3 | 2 | 12 | L2 | 0 | west gallery exit |
| 4 | 6 | 9 | T2 | 270 | west summit band |
| 5 | 22 | 14 | T1 | 180 | east gallery loop |
| 6 | 11 | 12 | L3 | 270 | centre band |

- **Gate count.** Keep `MAX_GATES` under 12: this puzzle has 7.
- **Claude's state check.** The checker is a Python port of `rotating_gate.c`: `.local/qa/claude-highmoorgym/gates.py` and `climb.py`. It was validated on Fortree, where it solves the Gym in 96 steps.
  - **No traps:** every one of 9,504 reachable configurations can walk back to the door. This holds with the juniors and NPCs as obstacles.
  - **West route:** 96 steps, at least 5 vane pushes.
  - **East route:** 100 steps, at least 6 vane pushes.
  - **No idle vanes:** removing any vane shortens the solution.

## People

| Who | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- |
| Corwin | (11,2) | down | – | on the dais, script unchanged |
| Nila | (14,4) | down | – | talk-only battle, as now |
| Guide | (13,27) | left | – | new rule line: "These are weather vanes. Push an arm and the whole vane swings, as long as nothing's in the way. Turn the wrong one and you may have to go around." Keep the mast lead and the post-Badge lines. |
| Finch | (10,23) | right | 3 | covers both entrance-passage cells: every run fights him |
| Shear | (5,16) | down | 1 | west gallery entry |
| Kite | (3,14) | left | 2 | west gallery exit |
| Eider | (18,16) | down | 1 | east gallery entry |
| Sidra | (20,15) | up | 1 | east gallery: becomes a sight trainer (`TRAINER_TYPE_NORMAL`) |
| new junior | (19,5) | left | 2 | summit court below the east entry: every run fights them. Lv. 38. |

- **Forced fights.** Every route fights Finch, one gallery pair (Shear and Kite, or Eider and Sidra), and the summit junior: 4 in all. The niches at (5,16), (18,16) and (20,15) are dead-end cells, so the juniors standing there never block a route.
- **Lines.** Give the new junior short Gen 3-style lines on a wind or weather theme. Claude edits them.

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

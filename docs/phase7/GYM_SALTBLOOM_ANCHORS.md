# Saltbloom Gym (Gemma's Salt Cuts): anchors for wiring

Claude's handoff to Sol.
- **Design:** [GYM_REDESIGN.md](GYM_REDESIGN.md#saltbloom-gym-gemmas-salt-cuts). Vic approved it on 2026-12-05.
- **When to wire:** after FB25, in its own fix build (FB26).
- **Map:** `MeridianSaltwickGym`. The leader's script is still named `_Mica`, but she is GEMMA in the game. The junior whose script is `_Flint` is COLE.

## Rules

- **Option A** as for the other Gyms.
  - `MeridianSaltwickGym` keeps its map ID and town-door warp slots 0 and 1.
  - It is already covered by the Gym walkability exception and the Continue safety rule.
  - **Fixture:** save in the old Gym at (12,6). It was floor and is now rock, so the save must resume at the new door.
- **IDs.** Gemma, Cole, Ellis and Nava keep their trainer IDs and parties. These stay as they are:
  - `FLAG_BADGE01_GET`, the Shoal Badge, Rock Tomb and `FLAG_MERIDIAN_ROCK_TOMB_RECEIVED`;
  - Gemma's ledger lines;
  - the guide's Potion and `FLAG_MERIDIAN_SALTBLOOM_GUIDE_POTION`.
- **New juniors: none (+0).** The Gym keeps 3 juniors, and every run fights 2: Ellis or Nava, then Cole. This is the first Gym, so the EXP stays at or below what it is now.

## Layout

- **Size and tiles:** 15×22 (changed from 20×17), Building + RustboroGym (unchanged tilesets). `border.bin` is unchanged.
- **File:** `.local/qa/claude-saltwickgym/map.bin` (sha256 `f9015387…`). The composer is `compose.py` in the same folder, and the blocks and people are in `anchors.json`. Copy `map.bin` into `game/data/layouts/MeridianSaltwickGym/` in the same commit as the patch dimension change.
- **Construction:** native Rustboro rock blocks (rim, body and front), all of them rectangles, with vanilla floor shading.
- **Statues:** (4,19)/(4,20) and (10,19)/(10,20). Put the `CourtSign` bg on both bases, (4,20) and (10,20). The old plaque tile at (4,14) is gone.
- **Dais:** x 5–9, rows 2–3, under the emblem at (7,0)/(7,1).

## Route

- **Shape.** From the hall (rows 18–21), two cuts climb to the cross corridor at row 8, and the last cut (x 7–8, rows 5–7) leads up to the court at row 4 and the dais.
  - **West cut:** up x 4–5 (rows 13–17), across row 12, then up x 1–2 (rows 9–11).
  - **East cut:** up x 12–13 (rows 14–17), across row 13, then up x 9–10 (rows 10–12).
- **Length:** 28 steps from the mat to the dais front by either cut.
- **Claude's checks.**
  - There are no sealed pockets.
  - Avoiding both Ellis's and Nava's sight cells blocks every route, and so does avoiding Cole's.
  - All three juniors have sight 1. Each one sees the only cell that leads past them, so none of them ever walks up or blocks a route, whatever order the player takes. With sight 2, one backtracking order let Ellis and Nava together cut the maze in two, and that's why their sight is 1.

## People

| Who | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- |
| Gemma | (7,2) | down | – | on the dais, script unchanged |
| Cole | (8,5) | left | 1 | in the last cut; sees (7,5). Every run fights him. |
| Ellis | (5,12) | left | 1 | west crossing; sees (4,12) |
| Nava | (13,13) | left | 1 | east crossing; sees (12,13) |
| Guide | (6,20) | right | – | beside the mat. Keep the Potion. New rule line below. |

- **Guide line** (Claude will edit it): "ELLIS has the left cut and NAVA has the right. Whichever way you go, COLE waits at the top.\pRock types are weak to Water, Grass and Fighting moves.\pTry Shellos's Water Gun or Makuhita's Arm Thrust. Both live in TIDEPOOL CAVE."
- **Post-Badge line:** unchanged.

## Warps

**Town mat:** (7,21) and (8,21) = warp slots 0 and 1, moved from (7,16) and (8,16). Their destination in Saltbloom is unchanged.

## Checks

These are the same as for FB25:
- validator, availability, `save_lock.py check`, smoke, text;
- softlocks, directed;
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - both cuts to Gemma;
  - a return trip to the door;
  - the Potion, the Badge and Rock Tomb;
  - starter parity at Gemma.

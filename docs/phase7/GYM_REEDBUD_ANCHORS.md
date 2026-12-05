# Reedbud Gym (Isla's Terraced Marsh): anchors for wiring

Claude's handoff to Sol.
- **Design:** [GYM_REDESIGN.md](GYM_REDESIGN.md#reedbud-gym-islas-terraced-marsh). Vic approved it on 2026-12-05.
- **When to wire:** after FB26, in its own fix build (FB27).
- **Map:** `MeridianReedbudGym`.

## Rules

- **Option A** as for the other Gyms.
  - `MeridianReedbudGym` keeps its map ID and town-door warp slots 0 and 1.
  - It is already covered by the Gym walkability exception and the Continue safety rule.
  - **Continue:** change the `sResumePositions` entry for `MAP_MERIDIAN_REEDBUD_GYM` from {8, 14} to {9, 25}, the new mat, as Saltbloom and Coldrun do.
  - **Fixture:** a save in the old Gym at (9,11), on the old floor. That cell is now the centre planter, so the save must resume at the new door.
- **IDs.** Isla, Taiga, Sorrel and Mallow keep their trainer IDs and parties. These stay as they are:
  - `FLAG_BADGE02_GET`, the Reed Badge, TM Bullet Seed and `FLAG_MERIDIAN_BULLET_SEED_RECEIVED`;
  - Isla's lines.
- **New junior: +1, BASIL.** The Gym then has 4 juniors, and every run fights 3: Basil, Sorrel or Mallow, then Taiga.
  - Basil is a Camper or School Kid at Lv. 15, the band of the other juniors. Give him one or two Grass types from the Reedbud area pool.
  - Vic owns the party, so flag it in the handoff for him to check.
- **Rotating gates removed.** The new layout has no gates.
  - Drop `RotatingGate_InitPuzzle`, the `ON_WARP_INTO_MAP_TABLE` gate graphics and `MeridianReedbudGym_InitRotatingGateGraphics` from the map scripts. Keep `setflag(FLAG_TEMP_HIDE_FOLLOWER)`.
  - Remove `PUZZLE_MERIDIAN_REEDBUD_GYM`, `sRotatingGate_ReedbudPuzzleConfig` and the Reedbud branches in `rotating_gate.c`. Highmoor keeps its gates, so `MAX_GATES` becomes the Highmoor count.
- **Two new item balls** with new flags, one in each side pocket (below).

## Layout

- **Size and tiles:** 20×26 (changed from 18×16), Building + FortreeGym (unchanged tilesets). `border.bin` is unchanged.
- **File:** `.local/qa/claude-reedbudgym/map.bin` (sha256 `ec13efc4…`). The composer and checks are `compose.py` in the same folder, and the rows, people, statues and items are in `anchors.json`.
  - Copy `map.bin` into `game/data/layouts/MeridianReedbudGym/` in the same commit as the patch dimension change (18×16 → 20×26).
- **Construction:** native Fortree planters, the Fortree floor shading, railing, side walls and dais, and Fortree's one-way ledges (`20C`/`20D`, `MB_JUMP_SOUTH`). The ledges work natively, with no script.
- **Statues:** (6,22)/(6,23) and (13,22)/(13,23). Put the sign bgs on both bases, (6,23) and (13,23), facing north, read from row 24 as in vanilla Fortree. Use the Emerald format, with the CERTIFIED TRAINER page after the Badge, as at Saltbloom.
- **Dais:** x 7–11, rows 2–3, with Isla on it.

## Route

- **Shape.** Three garden terraces climb north from the hall, divided by planter rows. Each has one true ramp and a junior beside it.
  - **Hall (rows 22–24):** the gap at (14,21) leads up to terrace 1.
  - **Terrace 1 (rows 16–20):** the true ramp is the gap at (9,15). Basil stands beside it. The wrong ramps at (5,15) and (14,15) lead into the side pockets.
  - **Terrace 2 (rows 9–14):** the centre court (x 7–12) has two ramps up, (7,8) guarded by Sorrel and (12,8) guarded by Mallow. The side pockets (x 1–5 and x 14–18) are dead ends with no way up. The player leaves by the wrong ramp they came in by, or hops down a ledge on row 15 to terrace 1.
  - **Terrace 3 (rows 6–7):** the ledges on row 8 drop into the pockets. Taiga guards the gap at (9,5) up to the court and Isla.
- **Length:** 36 steps from the mat to the dais front.
- **Claude's checks** (ledge-aware: a ledge cell is entered only moving south, and the player lands one cell further south).
  - Every one of the 290 reachable cells can get back to the door, so there are no traps, and there is no unreachable floor.
  - Avoiding Basil's sight cell blocks every route, and so do avoiding Taiga's and avoiding both Sorrel's and Mallow's. Avoiding only one of those two leaves a route of 36 or 38 steps.
  - All four juniors have sight 1. Each sees only the cell in front of their ramp, so none of them ever walks.

## People and items

| Who | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- |
| Isla | (9,2) | down | – | on the dais, script unchanged |
| Taiga | (10,6) | left | 1 | sees (9,6), below the court gap |
| Sorrel | (8,9) | left | 1 | sees (7,9), below the west ramp |
| Mallow | (11,9) | right | 1 | sees (12,9), below the east ramp |
| Basil (new) | (10,16) | left | 1 | sees (9,16), below the true ramp. Lv. 15 |
| Guide | (15,24) | left | – | in the hall. New rule line below. |
| Item ball | (4,14) | – | – | west pocket: Paralyze Heal (suggested) |
| Item ball | (15,14) | – | – | east pocket: Super Potion (suggested) |

- **Items.** Each pocket's ball sits against the planter row. It is not a ledge landing, a ledge approach or the pocket gap. The pockets give the wrong ramps a reward and a way back.
- **Guide line** (Claude will edit it): "The marsh climbs in three terraces. Take a side ramp and you'll hop back down a ledge!\pSORREL and MALLOW guard the middle terrace. Get past either one.\pTry the grass on TIDETOP TRAIL. Starly's Wing Attack hits every one of ISLA's Pokémon hard. I'd carry a Paralyze Heal, too."
- **Post-Badge line:** unchanged.
- **Basil's lines** (Claude will edit them):
  - Intro: "BASIL: I planted this whole bottom row myself! Want to see what came up?"
  - Defeat: "Pulled up by the roots!"
  - After: "Ledges only go one way. Hop down and you've got the long walk back up!"

## Warps

**Town mat:** (9,25) and (10,25) = warp slots 0 and 1, moved from (8,15) and (9,15). Their destination in Reedbud is unchanged.

## Checks

These are the same as for FB26:
- validator, availability, `save_lock.py check`, smoke, text;
- softlocks, directed: each ledge down from terrace 3, each pocket and its ledges out, with the ball taken and not taken;
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - both middle ramps to Isla;
  - a wrong ramp, a pocket ball and the ledge back down;
  - a return trip to the door;
  - the Badge and Bullet Seed;
  - starter parity at Isla.

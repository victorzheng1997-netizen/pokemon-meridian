# Cinder Gym (Tilda's Ash Pits): anchors for wiring

Claude's handoff to Sol.
- **Design:** [GYM_REDESIGN.md](GYM_REDESIGN.md#cinder-gym-tildas-ash-pits). Vic approved it on 2026-12-05.
- **When to wire:** after FB27, in its own fix build (FB28).
- **Maps:** `MeridianCinderGym` (1F) and a new basement map, `MeridianCinderGymB1F`.

## Rules

- **Option A** as for the other Gyms.
  - `MeridianCinderGym` keeps its map ID and town-door warp slots 0 and 1.
  - It is already covered by the Gym walkability exception and the Continue safety rule.
  - **Continue:** change the `sResumePositions` entry for `MAP_MERIDIAN_CINDER_GYM` from {9, 16} to {9, 22}, the new mat.
  - **Basement:** a Continue there resolves to the Gym entrance, as for `MAP_MERIDIAN_COLDRUN_GYM_B1F`.
  - **Fixture:** a save in the old Gym at (8,10). That cell is now the lane wall, so the save must resume at the new door.
- **New map:** `MeridianCinderGymB1F` is appended at the end of its group. Existing map IDs don't move.
- **IDs.** Tilda, Kit, Pyra and Clay keep their trainer IDs and parties. These stay as they are:
  - `FLAG_BADGE03_GET`, the Kiln Badge, TM Overheat and `FLAG_MERIDIAN_CINDER_OVERHEAT_RECEIVED`;
  - the story gate that opens the Gym (Rusk's manifest in the Kiln Shed).
- **Valve puzzle removed.** Drop the `ON_LOAD` shutter metatile writes, both valve bg events and their scripts. `FLAG_MERIDIAN_CINDER_LOWER_VENT` and `FLAG_MERIDIAN_CINDER_UPPER_VENT` become unused. Leave them reserved and don't renumber anything.
- **New juniors: +2,** at Lv. 24–25, the band of Kit, Pyra and Clay. The Gym then has 5 juniors, and every run fights 3: N1 or N2, then Kit or Pyra, then Clay.
  - Suggested names are ASHA (west) and DUNE (east). Neither is used yet. Classes are your pick, for example Kindler, Hiker or Picnicker.
  - Vic owns the parties, so flag them in the handoff.
- **Two new item balls** with new flags, one in each side room off the court (below).

## Layout

- **Both floors:** 20×23, Building + LavaridgeGym (the current tilesets). `border.bin` for 1F is unchanged. Give B1F the vanilla Lavaridge B1F border.
- **Files:** `.local/qa/claude-cindergym/map1f.bin` → `game/data/layouts/MeridianCinderGym/map.bin` (sha256 `67770216…`), and `mapb1f.bin` → the new B1F layout (sha256 `bb413742…`).
  - The composer and checks are `compose.py` in the same folder. The rows, people and items are in `anchors.json`, and the annotated picture is `design.png`.
  - Copy both layouts in the same commit as the patch dimension change (1F 20×19 → 20×23).
- **Construction:** every tile is native Lavaridge Gym:
  - 1F: brick bands and columns, Flannery's dais under the emblem at (9,0)/(9,1), ledges `225`/`226`, and statues `215`/`21F`;
  - B1F: pink flue bands and columns.
  - Floor shading follows the vanilla rules. Holes and vents use the vanilla shaded variants (1F `212`/`213`/`21D`/`227`, B1F `238`–`23C`).
- **Statues:** (6,20)/(6,21) and (13,20)/(13,21). Put the sign bgs on both bases, (6,21) and (13,21), facing north, read from row 22. Use the Emerald format, with the CERTIFIED TRAINER page after the Badge.
- **Dais:** x 7–11, rows 2–3, with Tilda at (9,2).

## Mechanic: Lavaridge holes and vents

Use the Lavaridge Gym fall and launch effects. The metatile behaviors (`MB_LAVARIDGE_GYM_1F_WARP` on 1F holes, `MB_LAVARIDGE_GYM_B1F_WARP` on B1F vents) are already in `map.bin`. Each hole and vent pair needs a pair of warp events at the same x,y on both floors, pointing at each other.

| Pair | Cell | 1F (hole) | B1F (vent) |
| --- | --- | --- | --- |
| A west | (7,18) | hall | basement centre |
| A east | (12,18) | hall | basement centre |
| B west | (2,13) | west side room (M1) | basement west |
| B east | (17,13) | east side room (M3) | basement east |
| C west | (7,9) | M1 corridor end | flue hall |
| C east | (12,9) | M3 corridor end | flue hall |
| D | (7,4) | Tilda's court | Clay's alcove |
| x west | (2,4) | west item room | flue hall, west nook |
| x east | (17,4) | east item room | flue hall, east nook |

- **Warp slots.** Keep 1F slots 0 and 1 for the mat. Number the 9 pairs after them in the order above, and use the same order on B1F.
- **Landing.** Each pair deposits the player at the registered coordinates on the other floor. Stepping off and back on activates the return trip.
- **Intentional deviation in FB28.** Cinder's vent exits play the ash-puff jump in place. The ordinary eastward step would send the two C exits into solid cells (8,9) and (13,9). The change is scoped to the Cinder Gym 1F arrival effect.

## Route

1. **Hall (1F rows 17–22):** drop through either A hole. The centre lane (x 9–10) runs up to the court's ledge at (9,7)/(10,7). The player can see Tilda but can't climb the ledge. It is the one-way exit after the Badge.
2. **Basement centre (B1F x 6–13, rows 13–22):** the only ways out are under the column ends, at (5,22) to the west and (14,22) to the east. N1 is buried at (4,21) and N2 at (15,21). Each sees their crossing cell. Ride vent B up.
3. **Side room (1F M1 x 1–7 or M3 x 12–18, rows 9–14):** Kit at (6,13) sees (7,13), and Pyra at (13,13) sees (12,13). Each is the only cell into the corridor to hole C.
4. **Flue hall (B1F rows 9–10):** Clay is buried at (9,10). He sees (9,9), the only cell into the gap at (9,7)/(9,8) and Clay's alcove. Vent D launches the player into Tilda's court.
5. **Optional:** the flue hall's west and east nooks have x vents up into small rooms beside the court, each with an item ball. The player leaves by dropping back down the same hole.

- **Length:** 47 steps from the mat to the dais front, or 49 by the east.
- **Claude's checks** (hole- and vent-aware solver, ledges one-way):
  - Avoiding Clay's sight blocks every route. So does avoiding both N1 and N2, and avoiding both Kit and Pyra.
  - The 561 reachable states can all get back to the door, and no floor is unreachable.
  - No buried junior sees a landing cell.
  - Every junior has sight 1, so none of them walks.

## People and items

| Who | Map | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- | --- |
| Tilda | 1F | (9,2) | down | – | on the dais, script unchanged |
| Kit | 1F | (6,13) | right | 1 | sees (7,13) |
| Pyra | 1F | (13,13) | left | 1 | sees (12,13) |
| Clay | B1F | (9,10) | – | 1 | buried (`MOVEMENT_TYPE_BURIED`, `TRAINER_TYPE_BURIED`) |
| N1 ASHA (new) | B1F | (4,21) | – | 1 | buried. Lv. 24–25 |
| N2 DUNE (new) | B1F | (15,21) | – | 1 | buried. Lv. 24–25 |
| Guide | 1F | (11,21) | left | – | beside the mat. New rule line below. |
| Item ball | 1F | (1,2) | – | – | west item room: Burn Heal (suggested) |
| Item ball | 1F | (18,2) | – | – | east item room: Super Potion (suggested) |

- **Guide line** (Claude will edit it): "Step in a sand pit and you'll drop to the flues below. The vents down there blow you back up!\pSome of TILDA's crew hide in the sand. Watch your step.\pA Buizel from SEDGE FLATS can cool things down with Water Gun. Mudbray's Bulldoze shakes the floor, too."
- **Post-Badge guide line:** "The ledge by TILDA is the quick way out. We like a little air in here."
- **Kit's after-battle line** (it named the old shutters): "The sand pits always drop you right below where you stepped."
- **Tilda's win line:** change "Leave those vents open on your way out, will you?" to "Hop down the ledge on your way out, will you?". The rest is unchanged.
- **New juniors:** give them short Gen 3-style lines about sand, heat or kiln work. Claude edits them.

## Warps

| Map | Cell | Slot | Goes to |
| --- | --- | --- | --- |
| 1F | (9,22), (10,22) | 0, 1 | town mat. Their destination in Cinder Quay is unchanged. |
| 1F / B1F | the 9 pairs above | 2–10 on 1F, 0–8 on B1F | each other, at the same x,y |

## Checks

These are the same as for FB27:
- validator, availability, `save_lock.py check`, smoke, text;
- softlocks, directed: every hole and vent both ways, a Save and Continue on B1F, and both item rooms;
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - both branches to Tilda, with each buried junior popping out;
  - the court ledge down to the hall;
  - the item rooms;
  - the Badge and Overheat;
  - starter parity at Tilda.

The Reedbud guide's line fix from `7c87a132` ships in this build too.

# Bellmouth Gym (Orrin's Fog Wharf): anchors for wiring

Claude's handoff to Sol.
- **Design:** [GYM_REDESIGN.md](GYM_REDESIGN.md#bellmouth-gym-orrins-fog-wharf). Vic approved it on 2026-12-05.
- **When to wire:** after FB28, in its own fix build (FB29).
- **Map:** `MeridianBellmouthGym`.

## Rules

- **Option A** as for the other Gyms.
  - `MeridianBellmouthGym` keeps its map ID and town-door warp slots 0 and 1.
  - It is already covered by the Gym walkability exception and the Continue safety rule.
  - **Continue:** change the `sResumePositions` entry for `MAP_MERIDIAN_BELLMOUTH_GYM` from {7, 13} to {6, 27}, the new mat.
  - **Fixture:** a save in the old Gym at (7,13), the old resume cell. It is now rock, so the save must resume at the new door.
- **Tileset change:** PetalburgGym becomes **DewfordGym**, with Building as the primary.
- **IDs.** Orrin, Mara, Rue and Nico keep their trainer IDs and parties. These stay as they are:
  - `FLAG_BADGE04_GET`, the Signal Badge, its TM and the TM-received flag;
  - Orrin's lines;
  - the Bellmouth east gate (the Signal Badge plus the Sluice vault record).
- **Bell puzzle removed.** Drop the `ON_LOAD` rail metatile writes, both bell bg events and their scripts. `FLAG_MERIDIAN_SHORT_BELL` and `FLAG_MERIDIAN_SIGNAL_GATE` become unused; nothing outside this map reads them. Leave them reserved and don't renumber anything.
- **New juniors: +2, both optional,** at Lv. 24–26, the band of Mara, Rue and Nico. The Gym then has 5 juniors, and every run fights 3: Mara, Rue and Nico.
  - The new ones are FIA and BRAMLEY (renamed from Wren and Hollis, which other trainers already use). Classes are your pick: Sailor, Tuber or Fisherman suit a harbour.
  - Vic owns the parties, so flag them in the handoff.
- **Three new item balls** with new flags (below).

## Layout

- **Size and tiles:** 18×28 (changed from 16×16), Building + DewfordGym. Give it the vanilla Dewford Gym border.
- **File:** `.local/qa/claude-bellmouthgym/map.bin` (sha256 `448872cc…`; the first version was `e34a4a4a…`, with only the rock-fill elevation changed. Re-tiled after Neon's FB29 check as `5f98b2de…` by `compose2.py` and `dewkit2.py`, with collision and elevation unchanged). The composer is `compose.py` in the same folder, the native tiler is `dewkit.py`, and the rows, people and items are in `anchors.json`. The annotated picture is `design.png`.
  - Copy `map.bin` into `game/data/layouts/MeridianBellmouthGym/`, along with the Dewford border, in the same commit as the patch dimension and tileset change.
- **Construction:**
  - Every rock and floor tile is the tile vanilla Dewford Gym uses for the same neighbourhood of rock and floor. A few corridor turns use the closest vanilla neighbourhood.
  - Orrin's platform, its plants and emblem, and the entrance with its two statues are vanilla Dewford pieces at their vanilla cells. The maze is original: 1-wide corridors and walls at least 2 thick, as in Dewford.
- **Statues:** (4,23)/(4,24) and (7,23)/(7,24). As in vanilla, the tops are walkable and the bases are blocked. Put the sign bgs on both bases, (4,24) and (7,24), read from (4,25)/(7,25) facing north. Use the Emerald format, with the CERTIFIED TRAINER page after the Badge.
- **Platform:** x 2–5, rows 3–4, with Orrin at (4,3) as Brawly stands.

## Mechanic: Dewford darkness

Run it as in vanilla Dewford Gym, using `setflashlevel`, the count of juniors beaten, and the flash animation after each win.
- **On load:** count the five juniors' defeat flags and set the flash level from the count, as `DewfordTown_Gym_EventScript_SetFlashLevel` does. Darkest is at 0 beaten. Each win steps the light up, with the vanilla animation (`AnimateFlash…Trainers`).
- **After the Badge:** the room is fully lit (`setflashlevel 0`), as in vanilla.
- **Map header:** vanilla Dewford has `requires_flash` false and sets the level by script. Do the same here. Flash the field move isn't needed.

## Route

1. **Entrance (rows 22–27):** from the mat, go up to the hall on row 22, then up x 8 (rows 19–21) to the junction at (8,18). Mara sits at the end of the east stub (11,18), facing left with sight 3, so she sees (8–10,18).
2. **West climb:** go west along row 18 and up x 2. Rue sits at the end of the stub (5,15), facing left with sight 3, so she sees (2–4,15).
3. **Upper crossing:** from (2,12) go east, up x 5 to row 9, then east along row 9. Nico sits at the bottom of the stub (8,12), facing up with sight 3, so he sees (8,9–11).
4. **Quay walk:** at (11,9), go up x 11 to row 5, then west to Orrin's room.

- **Optional east branch:** from (11,9), go east and down x 14.
  - Fia sits at (11,12), facing right with sight 3, and sees (12–14,12).
  - Bramley sits at (11,15), facing right with sight 2, and sees (12–13,15).
  - The branch ends at the item at (14,18).
- **Other items:** (2,9) at the north-west end, and (12,25) in the entrance nook, the vanilla stub east of the hall.
- **Length:** 48 steps from the mat to the platform front.
- **Claude's checks:**
  - Avoiding Mara's sight blocks every route, and so do avoiding Rue's and avoiding Nico's. Avoiding both Fia and Bramley still leaves the 48-step route.
  - There is no unreachable floor.
  - Every junior faces down a stub or side corridor. The cell where each one stops walking up is off the main route and never seals a branch.

## People and items

| Who | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- |
| Orrin | (4,3) | down | – | on the platform, script unchanged |
| Mara | (11,18) | left | 3 | forced |
| Rue | (5,15) | left | 3 | forced |
| Nico | (8,12) | up | 3 | forced |
| Fia (new) | (11,12) | right | 3 | optional. Lv. 24–26 |
| Bramley (new) | (11,15) | right | 2 | optional. Lv. 24–26 |
| Guide | (5,24) | down | – | in the entrance, as in vanilla Dewford. New rule line below. |
| Item ball | (2,9) | – | – | north-west end |
| Item ball | (14,18) | – | – | south-east end |
| Item ball | (12,25) | – | – | entrance nook |

- **Items:** your pick at Gym 4 value. I suggest an Escape Rope, a Super Potion and an Awakening.
- **Guide line** (Claude will edit it): "It's foggy in here, isn't it? Every trainer you beat clears the air a little.\pORRIN's at the top of the wharf. Stick to the walls and you'll find him.\pA Makuhita from TIDEPOOL CAVE can learn Force Palm. Rock moves ground his birds, too."
- **Post-Badge guide line:** "Fog's all gone! The next time a boat comes in, you'll know the way by heart."
- **Old bell lines:** the juniors' after-battle lines that mention the bells or the rail need new ones. Draft them and I'll edit them.
- **New juniors:** short Gen 3-style lines about fog, foghorns or harbour work.

## Warps

**Town mat:** (5,27) and (6,27) = warp slots 0 and 1, moved from (7,15) and (8,15). Their destination in Bellmouth is unchanged.

## Also in FB29 (Neon's blind check, P3)

- **Highmoor Gym statues** at (8,28)/(15,28) call the town's `MeridianHighmoor_GymSign`. Give them a Gym statue script with the CERTIFIED TRAINER page after `FLAG_BADGE07_GET`.
- **Wrackford Gym Arena statues** at (5,14)/(12,14) have no sign events. Add them, reading as the other Gyms' statues do, with CERTIFIED TRAINER after `FLAG_BADGE05_GET`.

## Checks

These are the same as for FB28:
- validator, availability, `save_lock.py check`, smoke, text;
- softlocks, directed: walk-ups from each junior, every dead end, and all three item states;
- the flash level on load at 0 to 5 beaten and after the Badge, including through a Save and Continue;
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - the route to Orrin in the dark;
  - the optional branch;
  - the Badge and TM;
  - starter parity at Orrin.

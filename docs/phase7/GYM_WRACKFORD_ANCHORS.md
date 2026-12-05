# Wrackford Gym (Renn's Hull): anchors for wiring

Claude's handoff to Sol. The design is in [GYM_REDESIGN.md](GYM_REDESIGN.md#wrackford-gym-renns-hull) (Vic approved 2026-12-05, layout v2).

## Rules (Vic, 12-05)

- **Option A:** rebuild in place. `MeridianWrackfordGym` keeps its map ID and its town-door warp slots 0 and 1.
- **Save lock:** the eight Gym maps get a walkability exception, so their walkable cells may change. Everything else stays append-only.
- **Safety rule (generic, for all eight Gym maps and their appended floors):** on Continue inside one of them, if the player's cell is now solid, move the player to that Gym's town-door arrival cell. Prove it with a fixture saved in the old Wrackford Gym at (4,4) (old Orla) and one at (8,9) (old bridge).
- **IDs:** leader and junior trainer IDs, `FLAG_BADGE05_GET`, Water Pulse and the dock-logs story flags stay as they are. New trainer IDs, flags and maps are appended only.
- **New juniors:** **+5**, at the existing junior band (Lv. 28, as Iva and Orla; Renn is 30). The Gym has 7 juniors in total, and one run fights 3.

## Hull: `MeridianWrackfordGym` (layout changes)

- **Layout:** 52×60, General + InsideShip. Its `map.bin` is `.local/qa/claude-wrackgym/map.bin` (sha256 `ad264846…`), and its `border.bin` (void) is `.local/qa/claude-wrackgym/border.bin` (`6f3f1900…`). The composer is `.local/qa/claude-wrackgym/compose.py`. Copy both files into `game/data/layouts/MeridianWrackfordGym/` in the same commit as the patch dimension and tileset change.
- **Doors** (Petalburg style). Every door cell is solid, with a bg event and a warp event:
  - The warp event is only an arrival point. Leaving a room through its mat lands you on that door, facing down.
  - The bg event's script:
    - **while the room's junior is undefeated:** "The hatch is shut tight.";
    - **otherwise:** a YES/NO prompt, "Go through to the PUMP ROOM?";
    - **on YES:** `warpdoor` to the destination room's matching mat.
- **Gangway gate.** The two gangway doors use the dock-logs gate instead of a junior. They stay shut until `FLAG_MERIDIAN_DOCK_BRIDGE`. The winch now lives at the capstan, with the same script logic (it needs `FLAG_MERIDIAN_DOCK_LOGS`). Drop the old `setmetatile` bridge OnLoad.

| Room | Box (x, y) | Junior stand (facing down) | Doors → destination | Mats ← came from (each mat warps back to that door) |
| --- | --- | --- | --- | --- |
| Gangway | 18–33, 48–59 | guide (27,50); winch capstan bg (23,51); Gym plaques bg (20,50), (31,50) | (22,49) → Cargo Hold; (29,49) → Crew Cabins | (25,59), (26,59) = **warps 0 and 1**, town door (unchanged) |
| Cargo Hold | 8–19, 32–41 | **Iva** (13,37): Swift Swim | (11,33) → Pump Room; (16,33) → Galley L | (13,41), (14,41) ← Gangway (22,49) |
| Crew Cabins | 32–43, 32–41 | **Orla** (37,37): bulk, Thick Fat | (35,33) → Galley R; (40,33) → Engine Room | (37,41), (38,41) ← Gangway (29,49) |
| Pump Room | 0–11, 16–25 | new (5,20): Water Absorb / Storm Drain | (3,17) → Chain L; (8,17) → Ballast L | (5,25), (6,25) ← Cargo (11,33) |
| Galley | 20–31, 16–25 | new (25,21): Aqua Ring, recovery | (23,17) → Chain C; (28,17) → Ballast C | L (21,25), (22,25) ← Cargo (16,33); R (29,25), (30,25) ← Cabins (35,33) |
| Engine Room | 40–51, 16–25 | new (45,21): Scald burns | (43,17) → Chain R; (48,17) → Ballast R | (45,25), (46,25) ← Cabins (40,33) |
| Chain Locker | 8–19, 0–9 | new (13,4): Whirlpool / Clamp traps | (13,1) → Arena L | L (9,9), (10,9) ← Pump (3,17); C (13,9), (14,9) ← Galley (23,17); R (17,9), (18,9) ← Engine (43,17) |
| Ballast Tank | 32–43, 0–9 | new (38,3): heavy hitters | (38,1) → Arena R | L (33,9), (34,9) ← Pump (8,17); C (37,9), (38,9) ← Galley (28,17); R (41,9), (42,9) ← Engine (48,17) |

- **Juniors.** Sight 3 facing down is fine, since the locked doors already force each fight. Room names for prompts and the guide: CARGO HOLD, CREW CABINS, PUMP ROOM, GALLEY, ENGINE ROOM, CHAIN LOCKER, BALLAST TANK, RENN'S HOLD.
- **Guide.** In the gangway, the guide explains the rule: each hatch opens once you beat the crew in that compartment, and you choose your way down.

## Arena: `MeridianWrackfordGymArena` (new map, appended)

- **Layout folder:** `game/data/layouts/MeridianWrackfordGymArena/` (committed by Claude). 18×17, Building + SootopolisGym, the current Wrackford border. It's the current Gym room with its town mat removed.
- **Mats:** L (6,16), (7,16) ← Chain Locker (13,1); R (10,16), (11,16) ← Ballast Tank (38,1).
- **Objects:** Renn at (8,2), unchanged script (Badge, Water Pulse). Leda at (12,12), unchanged.
- **Settings:** copy the Gym's map settings (music, indoor, mapsec). The old winch bg at (5,11) is gone; the tile stays as decor. The bridge is drawn permanently.

## Checks

Sol builds in a private copy, then `RELEASE=1`. Output goes to `.local/qa/fb22/`.

- **Content and saves:** validator, availability, `save_lock.py check` (appended entries plus the Gym walkability exception only), smoke, softlocks (directed: every room can leave by its mat, and a run with the dock logs unset can't pass the gangway), text, and carry-over of Vic's FB21 save plus the two old-Gym fixtures above.
- **Native walk:**
  - the town door → gangway, with the winch before and after the logs;
  - one full route: Cargo → Galley → Ballast → arena → Renn;
  - one return trip mat by mat to the town door;
  - every door prompt, locked and unlocked;
  - each arena mat both ways.
- **Report:** list the five new juniors' parties for Claude's review (Vic owns the numbers).

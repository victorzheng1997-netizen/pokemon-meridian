# Gym redesign (run note 13)

Status: the program and Wrackford's design were approved by Vic on 2026-12-05.

## Why

Vic (12-04, run note 13): the Gym puzzles feel very basic, and the juniors seem placed with no rhyme or reason. In Emerald, by contrast:
- the puzzle is the route;
- the rule is taught at the door and gets harder over 2–4 stages;
- juniors guard the forks, so your route decides who you fight;
- mistakes cost a little but never trap you.

Junior counts grow from 3 to 12 across Emerald's Gyms. Ours sit at 2–5 in wide, short rooms, and five of the eight can be crossed in under 20 steps.

## Program (Vic, 12-05)

| Gym | Type | Native mechanic | New juniors |
| --- | --- | --- | --- |
| Saltbloom | Rock | Rustboro-style wall maze, no gimmick, as Gemma's Salt Cuts | +0 (3 total; a run fights 2) |
| Reedbud | Grass | Fortree one-way ledges, as Isla's Terraced Marsh (Vic chose it over Mossdeep warp pads and hidden-in-the-reeds, 12-05). Done in FB27 | +1 (4 total; a run fights 3) |
| Cinder | Fire | Lavaridge sand holes and vents, with juniors buried in the sand, as Tilda's Ash Pits (approved 12-05) | +2 (5 total; a run fights 3) |
| Bellmouth | Normal | Dewford darkness: the light grows with each junior you beat, as Orrin's Fog Wharf (approved 12-05) | +2 optional (5 total; a run fights 3) |
| Wrackford | Water | Petalburg room doors, as the compartments of a beached ship (look: ship hull, Vic 12-05) | +5 (7 total; a run fights 3) |
| Copperhold | Electric | Mauville barrier switches, as Halda's Relay Hall | +2 (7 total; a run fights 4, against 0 forced before) |
| Highmoor | Flying | Fortree rotating gates, as Corwin's Weather Vanes (swapped from Reedbud, Vic 12-05: Mossdeep's arrows move statues, not the player) | +0 (5 total; a run fights 4) |
| Coldrun | Ice | Sootopolis cracked ice, over three stages, with an intake cellar for falls | +2 (7 total; a clean run fights 4) |

- **Scale.** Juniors climb from about 3 to 9 across the eight Gyms. Walks grow from about 25 steps to over 60. Each Gym has a guide's hint at the door and 2–3 stages.
- **Saves (option A, Vic 12-05).** Rebuild each Gym in place, keeping its map ID and its door warp slots. The save lock gets an exception that lets these eight Gym maps change walkability. Safety rule: on Continue inside a Gym map, if the player stands on a cell that is now solid, they're moved to the Gym entrance. Extra floors are new maps, appended.
- **Order (Vic 12-05).** Wrackford, Copperhold, Highmoor and Coldrun come first, in Vic's play order, each in a fix build before he reaches it. Then Saltbloom, Reedbud, Cinder and Bellmouth before release.
- **Kept as they are.** Leader and junior trainer IDs, the story gates (for example, Wrackford's dock logs and winch), Badge flags and TM rewards. New juniors get appended trainer IDs at the Gym's existing level band (Vic owns the numbers).
- **Junior count (Vic, 12-05).** Each Gym records how many juniors are new, how many the Gym has in total, and how many one run through it fights. One run's fights are what change the EXP curve.
- **After the Gyms: EXP pass (Vic, 12-05).** Once all eight Gyms are done, cut trainers on the routes and towns around each Gym to offset the new junior EXP, so levels don't run away. The plan comes first: count each Gym's added fights per run, then remove or merge about that many optional trainers nearby. Rerun the level-curve check, and keep starter parity at each target battle. Vic owns the numbers and approves the cut list.
  - **Cut list (Vic approved Claude's recommendations, 12-05).** These 8 battles become ordinary townspeople who keep their after-battle lines. Their trainer IDs and flags stay reserved, and their rematches go with them.
    - Cinder: Reedwater Loop's Sana and Pike.
    - Wrackford: Foghorn Walk's Kell and Eno.
    - Copperhold: Wrackyard's Ned, Bryn and Gus.
    - Coldrun: Frostline Trail's Kjell.
  - **No cut** at Saltbloom, Reedbud (Basil adds 0.2 levels), Highmoor (no new juniors) or Bellmouth (Orrin is already hard: Frogadier at 28 lost after all five juniors).
  - **Leftover** for a player who fights every trainer: about +0.2 levels at Reedbud, +0.2 at Cinder, +0.55 at Bellmouth, +0.65 at Wrackford, +0.3 at Copperhold and +0.15 at Coldrun.
  - **Numbers:** `.local/qa/claude-exppass/` (`gyms.py`, `forced.py`, `stretch.txt`). Ships in FB30 (or FB31).
- **Work split.** Claude designs and composes each Gym and shows Vic the design first. Sol wires the mechanic, the trainers and the scripts.

## Wrackford Gym: Renn's Hull

Renn trains inside a liner beached in the breaker yard. You pick your way down through its compartments by the doors you choose, deck by deck, to the flooded hold.

```
                 [ FLOODED HOLD: Renn, with Leda ]
                     ^                    ^
          [ CHAIN LOCKER ]          [ BALLAST TANK ]        deck 3: fight 1 of 2
            ^    ^    ^                ^    ^    ^
   [ PUMP ROOM ]   [ GALLEY ]    [ ENGINE ROOM ]            deck 2: fight 1 of 3
      ^     ^        ^     ^        ^     ^
      [ CARGO HOLD ]          [ CREW CABINS ]               deck 1: fight 1 of 2
              ^                       ^
                    [ GANGWAY ]   winch + dock logs (story gate, unchanged)
```

- **Flow.** Each compartment has one junior standing in front of two hatches in the far wall. A plaque beside each hatch names the room behind it and hints at that crew's Water tactic. You fight 3 of the 7 juniors, then Renn.
- **Routes.**
  - Cargo Hold → Pump Room or Galley.
  - Crew Cabins → Galley or Engine Room.
  - Every deck-2 room → Chain Locker or Ballast Tank.
  - Both deck-3 rooms → the Flooded Hold.
- **Rooms and tactics.** Sol builds the parties at the existing junior band, Lv. 28 (as Iva and Orla).

  | Room | Junior | Tactic |
  | --- | --- | --- |
  | Cargo Hold | Iva (existing) | Swift Swim |
  | Crew Cabins | Orla (existing) | bulk, Thick Fat |
  | Pump Room | new | absorb: Water Absorb, Storm Drain |
  | Galley | new | sustain: Aqua Ring, recovery |
  | Engine Room | new | steam: Scald burns |
  | Chain Locker | new | traps: Whirlpool, Clamp |
  | Ballast Tank | new | heavy hitters |

- **Look.** Each room is built from native ship pieces and has its own character:
  - **Cargo Hold:** crates on a steel grate deck.
  - **Crew Cabins:** bunks.
  - **Pump Room and Engine Room:** machinery.
  - **Galley:** tables.
  - **Chain Locker:** grates.
  - **Ballast Tank:** a flooded floor.
  - **Flooded Hold:** a raised walkway through floodwater to Renn's platform.
  - **Gangway:** two Gym plaques and the guide.
- **Map.**
  - **Layout:** one layout under the existing ID. Separate rooms sit on a void, joined by hatch warps (as in Petalburg's Gym and the Abandoned Ship), on General + InsideShip tilesets.
  - **Kept:** entrance warp slots 0 and 1 at the gangway foot.
  - **Gangway:** the winch lowers a plank bridge over a flooded gap, as the current bridge does.
- **Scale.** 7 juniors and about 60 steps on any route, which suits Gym 5.
- **Juniors.** 5 new, 7 in total (Iva and Orla move into the hull), plus Leda in the arena. One run fights 3 juniors, against 2 juniors before, so that's +1 junior battle per run.
- **Leader platform (Vic, 12-05).** The ship tileset has no leader dais, so Renn's arena is its own appended map, `MeridianWrackfordGymArena`. It reuses the current Wrackford arena in Sootopolis Gym tiles: the platform, the waterfalls, the bridge and the statues. The hull's deck-3 hatches open into it. The hull keeps the Gym's map ID and the town door. Anchors: [GYM_WRACKFORD_ANCHORS.md](GYM_WRACKFORD_ANCHORS.md).

## Copperhold Gym: Halda's Relay Hall

Vic approved the design on 2026-12-05. Halda tests her relays in a tall hall of poles and beams. Each floor switch flips the whole Gym, as in Mauville: the red beams go off and the green come on, or the other way round.

```
              [ HALDA's platform ]   Luce at the foot (talk-only)
  [WEST ALCOVE]   relay block   [EAST ALCOVE]   stage 3: in by green, out by red, a switch and a junior in each
                    LANDING
   [ WEST LANE ]  relay block  [ EAST LANE ]    stage 2: in by red, out by green, a switch and 2 juniors in each
       INTAKE HALL: guide, 2 switches, Coil      stage 1: teaches the rule
                      door
```

- **Flow.**
  - **Stage 1:** a switch turns the red beams off, which opens both lanes.
  - **Stage 2:** the lane's own switch turns the green beams off, which lets you out to the landing.
  - **Stage 3:** an alcove's switch turns the red beams off again, which opens the court in front of Halda.
  - **Choices:** you pick a lane and an alcove, and any lane pairs with any alcove.
  - **No traps:** the intake hall has two switches. The breadth-first search over every state found no trapped state.
- **Juniors.**
  - **Placement:** Coil is in the hall. Mica and Ohm are in the west lane, two new juniors are in the east lane, and Ada and Leni are in the alcoves.
  - **Count:** 7 in total, 2 of them new at Lv. 31–32. A run fights 4.
- **Map.**
  - **Size:** 22×38, Building + MauvilleGym. The town door is kept, and the route is about 51 steps.
  - **Construction:** the two centre blocks are native wall blocks over void.
  - **Anchors:** [GYM_COPPERHOLD_ANCHORS.md](GYM_COPPERHOLD_ANCHORS.md).

## Highmoor Gym: Corwin's Weather Vanes

Vic approved the design on 2026-12-05. Mossdeep's arrow tiles can't push the player (they slide statues), so Vic chose to swap: Highmoor takes Fortree's rotating gates, which are Emerald's own Flying Gym mechanic and already sit on Highmoor's Fortree tiles.

- **Revision (12-05, Sol's check).** The first layout had two vanes that could never turn, and removing them collapsed the puzzle. Claude rebuilt it as a vane maze: every vane must be able to swing, and a vane counts only if removing it shortens the route.
- **Flow.**
  - A teaching vane stands in the entrance passage, and Finch guards it.
  - Above it is a braided planter maze, with four vanes on the decision points. The open-looking west half is a decoy that holds dead ends and the optional junior.
  - The real route climbs the centre, crosses to the east side through the centre vane, and pushes the two east vanes in turn to reach the summit court.
  - Corwin is on his dais, with Nila at the foot.
- **Checked.** A Python port of `rotating_gate.c` (validated on Fortree) shows the following:
  - no trapped configuration across all 7,408 reachable states;
  - the shortest route is 110 steps with at least 7 vane pushes, against 38 steps with no vanes;
  - all 5 vanes swing, and removing any one shortens the route;
  - every route fights exactly 4 juniors.
- **Juniors.**
  - **Placement:** Finch in the entrance passage, Shear and Kite on the centre and east climb, and Sidra in the summit court: every run fights all four. Eider guards a west dead end and is optional.
  - **Count:** 5 in total, and **+0 new**. The maze forces 4 fights with the existing juniors, so no new trainer is needed and the EXP stays lower.
- **Map.**
  - **Size and tiles:** 24×30, Building + FortreeGym, with the same door.
  - **Story gate:** the mast gate is unchanged.
  - **Anchors:** [GYM_HIGHMOOR_ANCHORS.md](GYM_HIGHMOOR_ANCHORS.md).

## Coldrun Gym: Petra's Frozen Intake

Vic approved the design on 2026-12-05. It uses Sootopolis's cracked ice: a tile cracks when you step on it and gives way if you step on it again, and a stage's stairs open only once every tile is cracked.

- **Flow.**
  - The winter intake replaces the footbridge. The entrance stairs stay iced over until the player has the pressure log from Mina at the Icehouse.
  - Three ice stages climb toward Petra's dais: 7 tiles, then 13, then 26. Stage 1 teaches the rule and has one solution.
  - Stages 2 and 3 have a floor landing below them, with a junior at each end. From a landing the player can step back onto any uncracked tile in the bottom row.
  - Step on cracked ice and you fall into the intake cellar, which is the native Sootopolis B1F. Its juniors watch the way out, and a ladder leads back to the entrance.
- **Checked.** Claude's exact ice solver was cross-checked against brute force; it gives 4 solutions for vanilla Sootopolis's top field.
  - **Solutions:** stage 2 has 6 (the trick is to clear the west loop first) and stage 3 has 2 (tap the one-tile notches first, then make the long sweep).
  - **Juniors:** a simulation of the landing juniors walking up to the player shows that every solution stays valid and fights all four.
- **Changes from the proposal.** The main floor uses the native 17×26 Sootopolis frame instead of about 21×34. The stages are 7, 13 and 26 tiles instead of about 6, 16 and 30.
- **Juniors.**
  - **Landings:** Elsie and Neve on the stage 2 landing, Ross and Vail on the stage 3 landing. A clean run fights these 4.
  - **Cellar:** Hedda and two new juniors at Lv. 41–42. They fight only a player who falls or climbs down. Beaten juniors stay beaten.
  - **Count:** 7 in total, +2 new.
- **Map.**
  - **Size and tiles:** 17×26, Building + SootopolisGym, with the same town door. The cellar is a new appended map.
  - **Anchors:** [GYM_COLDRUN_ANCHORS.md](GYM_COLDRUN_ANCHORS.md).

## Saltbloom Gym: Gemma's Salt Cuts

Vic approved the design on 2026-12-05. It's a Rustboro-style wall maze of native rock blocks with no gimmick, so the maze itself is the puzzle.

- **Flow.**
  - From the hall, a west cut (Ellis) and an east cut (Nava) each make an S-bend through the rock to a shared cross corridor.
  - The last cut, where Cole stands, leads up to Gemma's dais.
  - Each junior stands at their cut's only turn and sees the cell the player must step on, so the route you pick decides who you fight.
- **Checked.** 28 steps by either cut (under 20 before). There are no sealed pockets, and no junior ever moves or blocks a route.
- **Juniors.** +0 new, 3 in total, and a run fights 2. This is the first Gym, so the EXP stays at or below what it is now.
- **Changes from the proposal.** The leader is Gemma and the last junior is Cole (I'd called them Mica and Flint after their script names). I dropped the dead ends: at Gym 1 size, each cut is one S-bend.
- **Map.**
  - **Size and tiles:** 15×22 (was 20×17), Building + RustboroGym, with the same door.
  - **Anchors:** [GYM_SALTBLOOM_ANCHORS.md](GYM_SALTBLOOM_ANCHORS.md).

## Reedbud Gym: Isla's Terraced Marsh

Vic approved the design on 2026-12-05. It uses Fortree's native one-way ledges (`20C`/`20D`, `MB_JUMP_SOUTH`), as in Fortree Gym's east lane.

- **Flow.**
  - **Terrace 1:** three ramps up. The true ramp in the middle is guarded by a new junior. The outer ramps lead into side pockets on terrace 2 that have no way up. The player leaves by the same ramp or hops down a ledge. Each pocket gets an item ball, Sol's choice at Gym 2 value.
  - **Terrace 2:** the centre forks to the west ramp (Sorrel) or the east ramp (Mallow).
  - **Terrace 3:** Taiga guards the last gap before Isla's dais. The ledges on terrace 3 drop into the side pockets, a quick way out after the Badge.
- **Checked.**
  - The route is 36 steps.
  - Avoiding the new junior or Taiga blocks every route, and so does avoiding both Sorrel and Mallow.
  - Every reachable cell can get back to the door, and no floor is sealed.
- **Juniors.** +1 new at Lv. 15, 4 in total, and a run fights 3. Every junior has sight 1 at their ramp, so none of them moves.
- **Map.** 20×26 (was 18×16), Building + FortreeGym, with the same door. The draft composer is `.local/qa/claude-reedbudgym/compose.py`, with `map.bin` and `anchors.json`.
- **Anchors.** [GYM_REEDBUD_ANCHORS.md](GYM_REEDBUD_ANCHORS.md) went to Sol for FB27. The new junior is BASIL. The statues moved up a row so their signs read from below, and the pockets hold a Paralyze Heal and a Super Potion (suggested). The town's "slick boards" line is about the town boardwalk, not the Gym, so it stays.
- **Built.** FB27 (ROM `10107493`, wiring `c4eccda0`), installed 12-05. Basil is a Camper with a Lv. 15 Seedot. Review and scores in `MAP_AUDIT.md` (V 8, the rest 9).

## Cinder Gym: Tilda's Ash Pits

Vic approved the design on 2026-12-05. It uses Lavaridge's native mechanic. Holes in the 1F sand drop the player to a new basement at the same x,y, and B1F vents blow the player back up. Juniors are buried in the sand, as in Lavaridge.

- **Flow.**
  - **Hall:** drop through either hole. The centre lane shows Tilda, but it ends at her court's one-way ledge, which is the exit after the Badge.
  - **Basement centre:** cross under a column end, past a buried new junior (N1 west or N2 east). A vent leads up into a 1F side room.
  - **Side room:** Kit (west) or Pyra (east) guards the corridor to the next hole.
  - **Flue hall:** Clay is buried at the gap into his alcove. Its vent launches the player into Tilda's court.
  - **Optional:** two nook vents lead up to small item rooms beside the court.
- **Checked.**
  - The route is 47 steps.
  - Clay can't be avoided, and neither can both N1 and N2, or both Kit and Pyra.
  - All 561 reachable states can get back to the door, and no floor is unreachable.
- **Juniors.** +2 new at Lv. 24–25, 5 in total, and a run fights 3. All have sight 1.
- **Maps.** 1F is 20×23 (was 20×19), plus a new 20×23 B1F, both Building + LavaridgeGym. The two-valve puzzle is removed. The composer is `.local/qa/claude-cindergym/compose.py`, and the picture is `design.png`.
- **Anchors.** [GYM_CINDER_ANCHORS.md](GYM_CINDER_ANCHORS.md) went to Sol for FB28.
- **Built.** FB28 (ROM `113f00be`, wiring `00fcb3e0`), installed 12-05. The new juniors are Picnicker ASHA and Hiker DUNE. The vent's east hop is scoped out for this Gym. Scores: 1F 9 across, B1F V 8.

## Bellmouth Gym: Orrin's Fog Wharf

Vic approved the design on 2026-12-05. It uses Dewford's native darkness. The Gym starts in fog, and each junior beaten widens the light (`setflashlevel`), until the Badge lights it fully. The tileset changes from PetalburgGym to DewfordGym, which no other Meridian Gym uses.

- **Flow.** It is a corridor maze in Dewford's grammar.
  - Mara watches the first junction, Rue the west climb, and Nico the upper crossing. Then the quay walk leads to Orrin's platform.
  - Each junior sits at the end of a short stub and looks down it, as Dewford's trainers do, so a walk-up never blocks the way.
- **Optional:** Fia and Bramley (new) on an east branch, for more light. Three item balls sit at the dead ends.
- **Checked.**
  - The route is 48 steps.
  - Mara, Rue and Nico can't be avoided, and there is no unreachable floor.
- **Juniors.** +2 new and optional at Lv. 24–26, 5 in total, and a run fights 3.
- **Map.** 18×28 (was 16×16), Building + DewfordGym. The bell puzzle is removed.
  - Every tile is the vanilla Dewford tile for the same neighbourhood (`.local/qa/claude-bellmouthgym/dewkit.py`), with the closest match at a few turns.
  - The platform and the entrance are vanilla pieces at their vanilla cells.
- **Built.** FB29 (ROM `dfc6ad9a`, wiring `2286559c`), installed 12-05, scored 9 across. The optional juniors are Picnicker FIA and Fisherman BRAMLEY.
- **Anchors.** [GYM_BELLMOUTH_ANCHORS.md](GYM_BELLMOUTH_ANCHORS.md) went to Sol for FB29, with Neon's two statue-script fixes (Highmoor and the Wrackford Arena).

# Copperhold Gym (Halda's Relay Hall): anchors for wiring

Claude's handoff to Sol. The design is in [GYM_REDESIGN.md](GYM_REDESIGN.md#copperhold-gym-haldas-relay-hall) (Vic approved 2026-12-05). Wire it after Wrackford (FB22) passes review, in its own fix build.

## Rules

- **Option A** as for Wrackford. `MeridianCopperholdGym` keeps its map ID and town-door warp slots 0 and 1, and it falls under the same Gym walkability exception and Continue safety rule. Add a fixture saved in the old Gym at (8,9) (the old middle aisle). It must land at the new town door.
- **IDs.** Halda, Luce, Coil, Mica, Ohm, Ada and Leni keep their trainer IDs and parties. `FLAG_BADGE06_GET` and Shock Wave stay. `FLAG_MERIDIAN_HALDA_TEST_BAY` is retired, but stays allocated (no reuse). The barrier state gets an appended flag, and the last-pressed switch gets an appended var.
- **New juniors.** **+2**, appended IDs at the lane band, Lv. 31–32 (Mica and Ohm's levels). The Gym has 7 juniors in total, and one run fights 4 (it used to be 0 forced).

## Layout

- **Size and tiles:** 22×38, Building + MauvilleGym (unchanged tilesets). The `map.bin` is `.local/qa/claude-copperholdgym/map.bin` (sha256 `b3e522b7…`). `border.bin` is unchanged. The composer is `.local/qa/claude-copperholdgym/compose.py`, and its output `map.anchors.json` lists every cell below.
- **Copying the files:** copy `map.bin` into `game/data/layouts/MeridianCopperholdGym/` in the same commit as the patch dimension change.
- **Elevation:** walkable cells are elevation 3. The town mat is elevation 0.
- **Floor:** the floor is `0x20A`. Nothing uses the old `0x21A` floor or vertical beams.

## Mechanic: Mauville barrier switches

- **Initial state.** The map is drawn in **state A**: red beams on, green beams off.
- **What a switch does.**
  - Stepping on a raised switch flips the whole Gym (red ↔ green), presses that switch and raises all the others.
  - Stepping on the switch that is already pressed does nothing, as in Mauville.
  - Store the state flag and the last-switch var so the map redraws on load.
- **Engine.** `MauvilleGymPressSwitch` and its helpers hard-code Mauville's coordinates and bounds. Write a Meridian version that scans this whole map and toggles **only the horizontal beam metatiles**:
  - red: 222/223/22A/22B ↔ 232/233/23A/23B;
  - green: 220/221/228/229 ↔ 230/231/238/239.

  The lower beam row (22A/22B, 228/229) is impassable when on. Don't port the `FloorTile` / `PoleTop` / `PoleBottom` cases: this map has no vertical beams.
- **After the Badge.** After `FLAG_BADGE06_GET`, every beam is off (as Mauville's DeactivatePuzzle does).

### Switches

Use coord triggers at elevation 3 on the raised-switch tile `0x205`.

| Switch | Cell |
| --- | --- |
| Hall 1 | (10,30) |
| Hall 2 | (13,30) |
| West lane | (3,23) |
| East lane | (18,23) |
| West alcove | (2,11) |
| East alcove | (19,11) |

### Beams

The blocking cells are the lower beam row.

| Gate | Colour | Blocking cells | Opens in |
| --- | --- | --- | --- |
| Hall → west lane | red | (4,28), (5,28) | B |
| Hall → east lane | red | (16,28), (17,28) | B |
| West lane → landing | green | (4,19), (5,19) | A |
| East lane → landing | green | (16,19), (17,19) | A |
| Landing → west alcove | green | (3,14), (4,14) | A |
| Landing → east alcove | green | (17,14), (18,14) | A |
| West alcove → court | red | (3,9), (4,9) | B |
| East alcove → court | red | (17,9), (18,9) | B |

### Claude's state check

The composer ran a breadth-first search over every position, state and last switch:
- **No traps:** 0 reachable configurations can't reach the door, and 0 can't reach Halda.
- **Shortest route:** 51 steps.
- **Fights:** every route fights at least 4 juniors: the hall, both juniors in one lane, and one alcove. Any lane pairs with any alcove.

## People

| Who | Cell | Facing | Sight | Notes |
| --- | --- | --- | --- | --- |
| Halda | (10,3) | down | – | on the platform, unchanged script |
| Luce | (13,6) | down | – | talk-only, as now |
| Guide | (12,33) | left | – | new line: "Step on a switch and every red beam trades places with every green one. A switch you just pressed won't flip it back, so find another." Post-Badge line unchanged. |
| Coil | (15,30) | left | 5 | hall: his sight crosses both hall switches |
| Mica | (7,23) | left | 4 | west lane: his sight crosses the lane switch |
| Ohm | (2,21) | right | 5 | west lane exit row |
| new junior 1 | (14,23) | right | 4 | east lane switch, Lv. 31–32 |
| new junior 2 | (19,21) | left | 5 | east lane exit row, Lv. 31–32 |
| Ada | (5,11) | left | 3 | west alcove |
| Leni | (16,11) | right | 3 | east alcove |

- **Trainer type.** Ada and Leni become sight trainers (`TRAINER_TYPE_NORMAL`). Their IDs and parties don't change.
- **Lines.** Give the two new juniors short Gen 3-style lines on a relay or tram theme. Claude edits them.

## Warps and signs

- **Town mat:** (10,37) and (11,37) = warp slots 0 and 1. Their destination in Copperhold is unchanged.
- **Statues:** bg events at (8,36) and (13,36), the same as the Gym's existing statue text.
- **Removed:** the old `TestSwitch` bg and its OnLoad.

## Checks

These are the same as for Wrackford:
- validator, availability, `save_lock.py check`, smoke, text;
- softlocks: directed, including a run that presses Hall 1 → west lane → east lane → Hall 1;
- carry-over of Vic's save, plus the old-Gym fixture;
- **Native walk:**
  - the guide;
  - Hall 1 and both lanes, each in both states;
  - one alcove into the court and Halda;
  - a return trip to the door from the court;
  - the post-Badge state with all beams off.

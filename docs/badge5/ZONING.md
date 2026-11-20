# Badge 5 zoning: Fogwatch Village, the salvage barge and Wrackford Gym juniors

**Status:** Victor approved this batch on 2026-11-20, with option A for the houses, the required barge battle, and the split into two batches. This is the first of two Slice 3 batches. The longer Wrackyard, the Copperhold City hub and the relay headquarters follow as the Badge 6 batch. Claude drafted the maps, and Sol checked the gameplay constraints read-only against `c332dc0`.

Across all three pieces, no existing walkable cell becomes blocked and no existing map ID, warp slot, seam cell or flag moves. Sol expects no saved position to need migrating.

## Fogwatch Village (through-town, Foghorn Walk → Wrackford Port)

Signal keepers and merchants share a sheltered market behind a rock shoulder. The town opens with a working scene: traders lashing down their crates after a fog warning.

| Item | Plan |
| --- | --- |
| Map | New town, about 36 × 26, General + Slateport, the same tilesets as both neighbors. The exact size comes with the layout handoff. |
| Seams | The pair Foghorn `right` −3 / Wrackford `left` 3 is replaced by two new pairs, all at offset 0. Fogwatch's west lane meets Foghorn's path at rows 9–10, and its east lane meets Wrackford's quay road at rows 12–13. The lane drops three rows through the town. |
| Neighbors | **No cell changes on Foghorn Walk or Wrackford.** Their four edge cells and the approaches to them stay walkable. Foghorn's east rock shoulder continues into Fogwatch, and the market court sits in behind it. |
| Gate | None. Bellmouth's Signal Badge and Pell's-lead check stays the only gate on the approach. |
| Landmark | A market canopy and a compact store front facing the lane |
| Shop | One counter interior selling Great Ball, Net Ball, Dusk Ball, Super Potion, Awakening, Full Heal and Super Repel at native prices. Dusk Ball gives the shop a night option that no other counter offers. Cinder keeps its evolution items, and Wrackford Clinic stays the healing and respawn point. |
| People | A keeper who explains why the sound signal matters and points the player to the clinic and berth three. Foghorn's east-facing directions are updated to name Fogwatch. |
| Rewards | None beyond the shop. Foghorn's Magnet stays the route's reward. |

**Houses (approved: A).** A town whose houses have doors that never open reads as fake, so Victor chose between:
- **A (recommended):** the shop plus one keeper's cottage interior, a small map that shares the town's handoff and walk. The other households face away from the lane, with no door on screen. That's 5 maps in the batch.
- **B:** the shop only, with every household facing away from the lane. That's 4 maps, matching the original brief exactly.

## Salvage barge (the Badge 5 story dungeon)

This is an Abandoned Ship-style hulk moored at Dry Dock's berth three, holding the first hush device. It becomes the path to the existing Dry Dock report, `FLAG_MERIDIAN_DOCK_LOGS`, which still opens the Gym's west winch.

| Item | Plan |
| --- | --- |
| Maps | Two new interiors, a **deck** and a **hold**, General + InsideShip like Emerald's Abandoned Ship. The deck has a direct return to the dock and a separate stair down to the hold. |
| Boarding | A marked gangplank on newly opened cells off the existing pier, beside the moored hull drawn at about (16–21, 20–22). It becomes Dry Dock's first warp. The sign at (15, 20), the cells (14, 20–21), Finn at (12, 16) and today's walk to the berth all stay. |
| Story | Finn points the player aboard. The cable clue at (15, 20) now points to the barge and no longer sets the flag. The warehouse stays locked and gives a clue about moving gear. Reading the device in the hold sets one new evidence flag. Finn, waiting in Dry Dock, compares it with their gauge sheets, and only that conversation sets the report flag. |
| Trainers | Four Sluice crew. A required **pair at Lv. 22–23** guards the device, and their defeat flags keep the route open after the battle. Three bypassable singles are at about Lv. 21, 22 and 24. Each floor has a clear retreat to Dry Dock and the clinic. |
| Access | Open day and night. No wild encounters aboard in this batch. Dry Dock keeps its planned night Shuppet and Corphish (rod) for later Dex work. |
| Old saves | If the report is already set, the barge is a quiet optional visit: the crew have withdrawn and the device shows as inspected. Saves in Dry Dock or the Gym resume at their exact tile, including next to the old device. Nothing forces a warp or files the report automatically. |

**Approved:** this adds one **required** battle to the Badge 5 story (the guard pair). Renn's team stays Lv. 25/25/27 for the first retest.

## Wrackford Gym juniors

- Leda stays at Lv. 23. Add **two optional juniors**: one with a Lv. 23 single and one with a Lv. 23–24 pair. That's three juniors in total.
- Their sight lines sit in lanes the player can avoid, off the route from the entrance to the west winch to Renn.
- Claude places them in the existing Gym layout. No walkable cell changes.

## IDs (Sol reserves them now)

| What | Count | Candidates |
| --- | -: | --- |
| Maps and layouts | 5: town, shop, cottage, deck and hold | Group 75 indices 77–81 and layouts 863–867 |
| Trainers | 6 | 931–936, defeat flags 0x49B–0x4A0 |
| Flags | 1 | the device evidence flag, first candidate 0x270 |

The report flag (0x3C), the badge flags and the bridge flag are reused unchanged.

## Checks

- **Fogwatch:**
  - both new seams in both directions;
  - old native and pending Continues on the four original edge cells, plus Save and a repeat Continue;
  - the walk back to Bellmouth, and from the shop to Wrackford Clinic and Dry Dock.
- **Barge:**
  - both report states;
  - native and pending Continue beside the old clue;
  - Save and Continue between reading the device and talking to Finn;
  - whiteout and retry;
  - leaving from both floors.
- **Pacing:**
  - earned runs for all three starters, with Exp. Share off and on;
  - starter parity logged at turn one of the required pair and of Renn;
  - the shortest route, plus every optional fight.
- **Standard checks:** the validator's new report sequence and Badge 4 reachability, Gen 9 legality, the assembly scan, and Claude's mGBA walk and scores for every changed map.
- **Order:** Fogwatch and its shop first, then the barge with Dry Dock's gangplank, then the Gym juniors, on shared fixtures.

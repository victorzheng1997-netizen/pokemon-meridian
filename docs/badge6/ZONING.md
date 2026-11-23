# Badge 6 zoning: the longer Wrackyard, the Copperhold City hub and the relay headquarters

**Status:** Victor approved this batch on 2026-11-22, with option A for the exteriors, option A for the HQ gate (required) and the Mach Bike only. This is the second Slice 3 batch, following the [Badge 5 batch](../badge5/ZONING.md). Claude drafted it from Neon's read-only research against `c054e6b` (`.local/qa/neon-badge6-research/REPORT.md`; Claude spot-checked the tilesets and the New Mauville `setmetatile` calls). Sol hasn't reviewed the gameplay rows yet. Rows marked **Sol** are proposals that Sol confirms or replaces before IDs are reserved.

**Save safety across all pieces.** Both resized maps grow only to the south or east. So no existing coordinate, connection offset, seam cell, map ID, warp slot or flag moves, and no existing walkable cell becomes blocked. A few blocked edge cells become walkable openings into the new space. They're listed in each section. No saved position should need migrating. Sol confirms this against Neon's baseline inventory (`.local/qa/neon-badge6-baseline/`).

## Wrackyard (route, Wrackford Port → Copperhold City)

Today the road climbs past a retired lift and a stripped hull, then turns east to Copperhold. The new section adds the climb out of Wrackford: a ship-breakers' yard in a rail cutting.

| Item | Plan |
| --- | --- |
| Map | 40 × 24 → **about 40 × 64**, General + Facility (unchanged). The 40 new rows are added at the **bottom**. Rows 0–23 keep their coordinates and content, and the lift, the hull, Dax, Mack, the Soft Sand and both signs stay where they are. |
| Seams | Wrackyard `down` −29 / Wrackford `up` 29 stays the same. The offset is horizontal, so the seam's columns don't change, and the new bottom row reuses today's seam columns. The `right` −13 seam with Copperhold doesn't move. |
| Cells that change | Wrackyard's old seam lane at (5–7, 22–23) becomes ordinary road continuing south. They stay walkable, and only their edge dressing changes. Wrackford doesn't change. |
| Landmark | A fenced breakers' yard with stacked hull plates and cargo crates, seen from the haul road just past the Wrackford gate. (The planned gantry crane was dropped because Emerald has no outdoor crane assembly. See the [layout handoff](WRACKYARD_LAYOUT.md).) |
| Layout | The main road climbs in two switchbacks with grass pockets between them. An optional spoil-heap terrace on the west side (Route 116 one-way ledges and Route 110 rock walls) holds an item and one trainer, and you drop back onto the main road by a ledge. Fences are General white rails. The crates are the Aqua Hideout cargo stacks, which Wrackyard's tilesets can load. |
| Trainers | 6 in total: Dax and Mack stay, and **4 are new**. One new trainer stands on the main road. The other three are in lanes you can walk around or up on the terrace. Mack stays the required fight near the Copperhold end. **Sol:** teams from the [curve drafts](../pilot/expansion-curve.json) (Sandile/Drilbur 25, Mudbray/Magnemite 26, Dedenne 26, Carkol/Magnemite 27). |
| Items | One visible item on the terrace and one hidden item in the scrap pit. **Sol** picks the items and flags. |
| Wild | The whole map shares the current Wrackyard land table. **Sol** decides whether the new grass needs any change. |
| North star | Claude redraws Wrackyard's longer footprint on the [peninsula map](../maps/meridian-region-plan.svg). The coastline doesn't change. |

## Copperhold City (hub)

Copperhold grows from a tram stop into the Badge 6 hub that the [expansion plan](../EXPANSION_PLAN.md#hub-cities) describes, with a bike shop, move tutor, trainer school, the Sluice relay headquarters and houses.

| Item | Plan |
| --- | --- |
| Map | 38 × 31 → **54 × 44** (planned as about 60 × 45; see the [layout handoff](COPPERHOLD_LAYOUT.md)), General + Slateport (unchanged). That's 16 new columns to the **east** and 13 new rows to the **south**. Every existing cell, event and warp keeps its coordinates. |
| Seams | Copperhold `left` 13 / Wrackyard `right` −13 and Copperhold `up` 24 / Copperline `down` −24 stay the same. No new connections. |
| Cells that change | Blocked cells east of the lower street (x = 34–37, rows 19–23) and below the clinic square (rows 25–30, around x = 8–15) open into the new districts. See Neon's before-collision map, `.local/qa/neon-badge6-baseline/collision/MeridianCopperhold.txt`. No walkable cell is blocked. The east relay at (29, 20) stays, so its "east end of the street" wording needs **Sol** to update it. |
| Districts | **Lower street (existing):** the clinic, the three relays and the lower tram depot. **East works (new):** the relay HQ in its own fenced yard, facing the street. **South row (new):** the bike shop, the trainer school, the move tutor's house and one more house, around a small square with a fountain or tram-bench landmark. **Gym terrace (existing):** unchanged, still reached only by tram. |
| Doors | 9 in total. The 4 existing ones stay: the clinic, both tram stations and the Gym. Five are new: the bike shop, the school, the tutor house, a house, and the relay HQ. That meets the 8–12 target. |
| Residents | About 16 outdoors, spread between the districts so the camera never shows more than 15 objects at once. Ambient lines can be Neon drafts written to an exact brief. Story lines follow the [dialogue rule](../EXPANSION_PLAN.md#dialogue-voice). |
| Bike shop | **Sol:** gives the player one bike. Victor approved the **Mach Bike only**, because Meridian has no Acro Bike rails or jump tiles. It's a one-time gift with no badge gate beyond reaching Copperhold. The interior comes from `LAYOUT_MAUVILLE_CITY_BIKE_SHOP` (12 × 9, General + BikeShop). |
| Trainer school | A teacher and two students. The blackboards cover Electric matchups, including the Ground immunity, as fair warning before Halda. **Sol:** one optional gift and whether either student battles. Interior from `LAYOUT_RUSTBORO_CITY_POKEMON_SCHOOL` (12 × 11, Building + PokemonSchool). |
| Move tutor | **Sol:** the tutor moves and their cost, using the engine's tutor flow and legal Gen 9 learnsets. Interior from `LAYOUT_HOUSE2` (11 × 8, Building + GenericBuilding). |
| House | One household interior from `LAYOUT_HOUSE1` (10 × 9). |

**Building exteriors (approved: A).** Neon found that Emerald's bike shop, Trainer's School, Devon and Fallarbor exteriors belong to the Mauville, Rustboro and Fallarbor tilesets. Copperhold's General + Slateport can't load them.
- **A (recommended):** keep General + Slateport. The new buildings use the Slateport-family exteriors Copperhold can already load: the townhomes and green and purple houses for the shops and houses, and the shipyard hall for the relay HQ. Signs and storefront props tell the buildings apart. Copperhold's existing art and its 8+ scores aren't touched.
- **B:** switch Copperhold's secondary tileset to Mauville or Rustboro to get the native bike shop and school fronts. Every existing Copperhold tile would have to be redrawn and re-reviewed, including the tram stations and the terrace.

## Copperhold relay headquarters (the Badge 6 story dungeon)

This is Sluice's substation, which feeds the city's relays. It holds the power log that Finn later matches against the berth records. Its puzzle is indoors and separate from the three street relays.

| Item | Plan |
| --- | --- |
| Maps | Two new interiors. **1F, turbine hall:** General + Facility, modeled on New Mauville's entrance and Stern's Shipyard machinery, with a 3 × 2 blast door leading to the stairs. **B1F, switch floor:** General + BikeShop, using New Mauville's coloured floor buttons, 1 × 4 barriers and the 4 × 2 generator. Every state change is a plain `setmetatile` swap, as in New Mauville, so no new engine code is needed. No Cut, Rock Smash or other HM blocker. |
| Puzzle | On B1F, each button lowers one barrier colour and raises the other. The route to the generator room needs both colours in the right order. The final switch restarts the feed and redraws the generator in its running state. The 1F blast door opens from a switch you can see from the stairwell, so the way back is clear. |
| Story | Rusk is guarding the generator room under orders. You battle him, then he lets you read the power log, which has the same missing hour as the berth records. Reading it restores the feed, and only then can the three street relays latch. The tramkeeper's first line points to the HQ. Finn's existing "power log skips the same hour" line then follows from something the player has actually seen. |
| Trainers | 5 in total: Rusk and one guard are **required**, and three Sluice workers can be bypassed. **Sol:** teams from the curve drafts (Magnemite/Electrike 26 up to Magneton 30/Numel 29), and whether Rusk uses the last draft. |
| Return | Each floor has a clear walk back to the street and the clinic. |

**Story gate (approved: A).**
- **A (recommended):** the HQ is required. The street relays won't latch until the HQ feed flag is set. On older saves with any relay flag, a running tram or the Copper Badge, the HQ becomes a quiet optional visit: the crew has left, the log shows it's been read, and nothing forces a warp. This matches the curve, which counts two required HQ fights before Halda, and follows the barge pattern.
- **B:** the HQ is an optional side dungeon with Rusk and a reward. The relays work as they do today. Halda's arrival level would drop by the two required fights, so **Sol** would rerun the curve.

## Copperhold Gym juniors

- Luce stays. Add **3 optional juniors**: Coil, Mica and Ohm, which makes 4. That meets the 4–5 target for Gyms 6–8. **Sol:** their teams from `docs/pilot/expansion-juniors.party`.
- Claude places them in lanes the player can avoid, inside the existing Gym layout. No walkable cell changes, and Halda's test bay flow is unchanged.

## IDs (Sol reserves once approved)

| What | Count |
| --- | -: |
| Maps and layouts | 6: the bike shop, school, tutor house, house, HQ 1F and HQ B1F |
| Trainers | 12: four on Wrackyard, five in the HQ and three Gym juniors |
| Flags | **Sol**'s count: the HQ feed or log flag, the bike gift, the school gift, Wrackyard's two items, and any puzzle state the scripts can't derive from the button metatiles |

The relay flags, `FLAG_MERIDIAN_HALDA_TEST_BAY`, `FLAG_BADGE06_GET` and the Soft Sand flag are reused unchanged.

## Checks

- **Wrackyard:**
  - the Wrackford seam in both directions, including a native Continue and a pending Continue on Wrackford's north edge cells;
  - an old save standing in Wrackyard's old rows 20–23;
  - the terrace loop and its return.
- **Copperhold:**
  - both seams in both directions;
  - old saves on the lower street, at both tram stations and on the Gym terrace;
  - all nine doors and their returns;
  - the bike gift with a full Key Items pocket, then Save and a repeat Continue;
  - riding the bike back over Wrackyard and Copperline.
- **HQ:**
  - both gate states, A or B;
  - old saves with 0, 1 and 3 relays set, and with the Copper Badge;
  - Save and Continue between the button presses and between Rusk and the log;
  - whiteout and retry;
  - leaving from both floors.
- **Pacing:**
  - earned runs for all three starters, with Exp. Share off and on;
  - starter parity logged at turn one of Mack, Rusk and Halda;
  - the shortest route, plus every optional fight.
- **Standard checks:** the validator, Gen 9 legality, the assembly scan, and Claude's mGBA walk with scores for every changed map. Neon's baseline frames in `.local/qa/neon-badge6-baseline/` give the "before" views.
- **Order:** Wrackyard first, then Copperhold's new districts and the four small interiors, then the HQ, then the Gym juniors. All of them run on shared fixtures.

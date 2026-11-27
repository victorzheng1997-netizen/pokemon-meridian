# Pokémon Meridian map audit archive: Phases 1–4

Moved verbatim from `MAP_AUDIT.md` on 2026-11-26. Current scores are in [MAP_AUDIT.md](MAP_AUDIT.md#current-scores).


Scope is the 22 maps in the playable Meridian map group, from Seabell Town through the Kiln Badge. The inherited engine maps are reference data and are outside Meridian's world progression. The baseline was built from the active source, including the in-progress Reedbud and Cinder work, at ROM SHA-256 `17aab4b5d871cca05400d67f3f4998332f8a43d79fcb469b375ed782059060f3`.

## Priorities

1. Preserve all doors, checkpoints, story gates, object identifiers and their return paths. Use controller inputs to check the gate and each connected seam. Terra's independent static review confirmed a one-sided pedestrian edge on the Route 1 beach at (35,19–20).
2. Repair incomplete trees at Reedbud's east sign, the straight repeated canopy columns on the newer routes and the abrupt road widths at crossings. Keep Reedbud's single-tile gate physically readable before the badge.
3. Shape tidal-channel banks and both bridge landings. Finish Cinder's loading quay and Reedbud's sluice basin with visible, coherent edges and working deck access.
4. Correct the overlapping table in Reedbud Clinic. Group Kiln Shed storage with the workbench. Give the newer gym floors readable practice areas and finish the walls around the moving shutters.
5. Review every existing map and significant branch, including established early areas and all service interiors. Preserve established reward pacing and verify native interactions, dynamic tiles, and matched before/after positions.

## Reference layouts

The full Emerald layouts were rendered locally from the pinned engine for Route 104, Route 109, Slateport, Shoal Cave high and low tide, Rustboro Gym, Fortree Gym, Lavaridge Gym, and Birch's lab. Route 104 separates trunk travel from shoreline detours using complete banks and vegetation. Slateport runs continuous retaining edges and leaves circulation between the pier and work buildings. Fortree and Lavaridge use complete fixtures and floor changes to frame distinct practice areas. Shoal Cave defines separate layouts for its documented states. Meridian's pool is part of a single layout.

- [Emerald Route 104 source](https://github.com/pret/pokeemerald/blob/master/data/maps/Route104/map.json)
- [Slateport source](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity/map.json)
- [Shoal Cave low-tide room source](https://github.com/pret/pokeemerald/blob/master/data/maps/ShoalCave_LowTideEntranceRoom/map.json)

The final pass also used Emerald's Petalburg and Mauville Gym exteriors as references. Their dedicated General tiles are already present in Meridian, including the labeled Gym entrance. All three Meridian Gyms now use that complete façade at their existing doors. The original town layouts and map events establish each approach.

- [Emerald Petalburg City source](https://github.com/pret/pokeemerald/blob/master/data/maps/PetalburgCity/map.json)
- [Emerald Mauville City source](https://github.com/pret/pokeemerald/blob/master/data/maps/MauvilleCity/map.json)
- [Native metatile definitions](https://github.com/pret/pokeemerald/blob/master/include/constants/metatile_labels.h)

## Map inventory and results

All dimensions are metatiles at 16 × 16 pixels. Each link opens a complete static layout. [Stitched world overview](.local/qa/world-audit/after/layouts/world-overview.png) shows both outdoor sections at their registered offsets, the cave connection, and the interior layouts.

| Map | Size | Finding and result |
| --- | ---: | --- |
| [Seabell Town](.local/qa/world-audit/after/layouts/MeridianBreakwater.png) | 32 × 27 | Removed building fragments that looked like rails at the Route 1 edge. Rebuilt the pier tip with a continuous cap and finished the grove behind the gate. The pier remains a scenic stop with the dockhand and a return to town. |
| [Player's Home](.local/qa/world-audit/after/layouts/MeridianHome.png) | 12 × 10 | Reviewed the bed, table, kitchen, door mat, and Mara's standing space. The compact room works as furnished. A fresh start and the door in both directions passed. |
| [Larch's Lab](.local/qa/world-audit/after/layouts/MeridianLab.png) | 15 × 11 | Reviewed the starter stations, research log, desks, and aisle. A fresh Froakie selection and both door directions passed. |
| [Route 1](.local/qa/world-audit/after/layouts/MeridianBrackish.png) | 36 × 28 | Removed a clipped tree beside the pond, completed shoreline and route seams, and closed the misleading eastern beach edge. The Shell Cove Potion, Lantern Center approach, and two-way outdoor crossings passed. |
| [Lantern Center](.local/qa/world-audit/after/layouts/MeridianCenter.png) | 14 × 11 | Removed an isolated furniture fragment. The keeper's nook, central healing counter, and PC remain readable. Healing, dialogue and the door passed. |
| [Route 2](.local/qa/world-audit/after/layouts/MeridianCauseway.png) | 48 × 30 | Rebuilt the offshore boulders and continuous bridge edges. Closed empty tracks behind the northern bluffs. Both bridge crossings, both gauges, and a deliberately incomplete report passed. |
| [Saltbloom Town](.local/qa/world-audit/after/layouts/MeridianSaltwick.png) | 34 × 26 | Completed trees around the town and closed the unmarked rear corridor. Replaced the house-shaped Gym with the native Gym assembly and retained the working salt beds and reservoir. Shop, clinic, Gym and cave doors passed. |
| [Saltbloom Mart](.local/qa/world-audit/after/layouts/MeridianSaltwickMart.png) | 13 × 10 | Reviewed the shelf assemblies, counter and circulation. The compact stockroom and door are legible. Both door directions passed. |
| [Saltbloom Clinic](.local/qa/world-audit/after/layouts/MeridianSaltwickClinic.png) | 14 × 11 | Cleared orphan foliage and furniture pieces around the waiting area. The desk, PC and room entrance read distinctly. An older save continued to the clinic and healed. |
| [Saltbloom Gym](.local/qa/world-audit/after/layouts/MeridianSaltwickGym.png) | 20 × 17 | Reviewed the existing Rock court, trainer stations and side lanes at full size and in mGBA. The Gym door passed in both directions. Follow-up testing on the delivered ROM verified Cole and Gemma, pre- and post-badge dialogue, the Shoal Badge, Rock Tomb, and the ledger directions. |
| [Tidepool Cave](.local/qa/world-audit/after/layouts/MeridianTideCaves.png) | 31 × 22 | Kept the dark rock boundary and animated interior pool. Reproduced and traced the old blue border defect. The western berry shelf, closed badge gate, cave entrance, and ladder in both directions passed. |
| [Tidetop Trail](.local/qa/world-audit/after/layouts/MeridianTidetop.png) | 42 × 24 | Shaped both banks, repaired trees and the bridge edge, and closed the concealed strip behind the cliff. The western glade now has a Repel, with a short return to the trail. |
| [Reedbud Town](.local/qa/world-audit/after/layouts/MeridianReedbud.png) | 38 × 24 | Removed the broken tree beside the east sign, framed the gate with complete trees, and finished the sluice basin and pier. Used the dedicated Gym façade and aligned the entrance. The wheel, plank, drum, badge gate and crossings passed. |
| [Reedbud Clinic](.local/qa/world-audit/after/layouts/MeridianReedbudClinic.png) | 14 × 11 | Reassembled the overlapping table and cleared detached furniture and plant pieces. Checked circulation to the counter, table and exit. |
| [Reedbud Supply](.local/qa/world-audit/after/layouts/MeridianReedbudMart.png) | 13 × 10 | Repaired the missing lower-right shelf half. Both door directions passed. |
| [Reedbud Gym](.local/qa/world-audit/after/layouts/MeridianReedbudGym.png) | 18 × 16 | Replaced fragmented rail-and-post arrangements with complete raised beds and closed a purposeless perimeter pocket. Verified the side approach, Isla, Bullet Seed, and the Reed Badge unlocking the east road. |
| [Sedge Flats](.local/qa/world-audit/after/layouts/MeridianSedgeFlats.png) | 46 × 24 | Replaced the stray gauge rails with a complete stone turnout. Shaped the tidal banks and bridge cap and finished Finn's lookout. Used complete trees at both route thresholds. The rematch cleared the same bridge and both crossings passed. |
| [Cinder Quay](.local/qa/world-audit/after/layouts/MeridianCinderQuay.png) | 42 × 34 | Straightened the shore and loading dock cap, extended the water past the camera edge, rebuilt the Kiln Shed front, and installed the dedicated Gym façade. Cargo, dockhand dialogue, road closure, clinic, shop, shed and Gym approaches were exercised. |
| [Cinder Clinic](.local/qa/world-audit/after/layouts/MeridianCinderClinic.png) | 14 × 11 | Removed detached foliage from the floor and preserved the waiting and recovery areas. Healing and both door directions passed. |
| [Quay Supply](.local/qa/world-audit/after/layouts/MeridianCinderMart.png) | 13 × 10 | Repaired the same broken shelf found in Reedbud. The shop opened and sold three Super Potions in the runtime check. |
| [Kiln Shed](.local/qa/world-audit/after/layouts/MeridianCinderShed.png) | 18 × 13 | Rebuilt the side wall and grouped desks, records, and equipment into work areas. Cleared stray desk fragments. The manifest conversation, Rusk's position change, and the return to town passed. |
| [Cinder Gym](.local/qa/world-audit/after/layouts/MeridianCinderGym.png) | 20 × 19 | Resolved abrupt wall ends with complete shutter heads and differentiated the valve bays. Verified locked and open states, persistence, both doors, Tilda, and the Overheat reward. |

## Findings from the assembly review

The first visual pass missed several defects the player caught in full-map views. It treated some mismatched assemblies as scenery and put too much weight on how complete the area looked at a glance. Three follow-up Terra reviewers inspected the opening, inland and quay maps by object and tile family. Their coordinates led to the bridge and rock repairs, reordered plant and shelf pieces, and the corrections to façades, dock caps and decorative rails. The validator now checks known Gym thresholds, shelf halves, foliage bases, tree fragments and pier branches over water.

The supplied blue cave screenshot traces to a separate historical ROM. A disposable copy of the baseline ROM changed only the cave's four border cells from `0x023` to `0x287`. This reproduced the tiled blue pattern at map 75:10, position (14,19). The selection used a repeating Cave metatile outside the playable floor. The current ROM uses `0x023` there and retains the continuously animated pool inside the cave. The [historical capture](.local/qa/visual/border-reproduction/cave-entry.png), [final entrance](.local/qa/world-audit/after/frames/cave-entry.png) and [final animated pool](.local/qa/world-audit/after/frames/cave-pool-animation.png) show the distinction. The validator rejects the known bad border value.

## Exploration and reward checks

- Seabell's pier leads to the dockhand. Shell Cove gives a single Potion and returns to the route past the Lantern Center turn.
- The two Route 2 gauge turnouts support Nora's survey. The second reading and the successful report were exercised after deliberately reporting only the first reading.
- Tidepool Cave's dry west shelf still rewards berries. The badge opens the ledger route and its ladder to Tidetop.
- Tidetop's western grass glade now rewards one Repel. The native item is `ITEM_REPEL` (114). Its item event passed pickup, full-Bag failure, retry after freeing a slot, and save/Continue on disposable fixtures.
- Reedbud's sluice branch leads to the old drum. Sedge's turnout leads to the old tide gauge, and Finn's boardwalk lookout doubles as the crossing gate. Cinder's pier leads to the Charcoal drum and has an unobstructed return. The revised dockhand responds after the Charcoal has been taken.
- The 8 remaining spur advisories are short circulation strips around the Seabell lab, Kiln Shed storage, and the Saltbloom grove and drying beds. They have no progression events. The coordinates are in the validation log. They leave room for additional visual refinement around the edges of these locations.

## Evidence-based ratings

T is tile placement, V is environment, W is world fit, N is navigation, R is reward design, C is collision, F is functionality, and G is Gen 3 authenticity. A 9 means the category held up in the reviewed mGBA and full-layout evidence. An 8 reflects remaining visual repetition, a localized dry corner, or thinner test coverage. A 7 indicates a visible composition limitation that is still material. A dash indicates a service space with no separate exploration reward. These are review judgments for the tested build, with Terra's lower late-world visual assessment informing V and G.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Seabell Town | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |
| Player's Home | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Larch's Lab | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Route 1 | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Lantern Center | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Route 2 | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Saltbloom Town | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Saltbloom Mart | 9 | 8 | 9 | 9 | — | 9 | 8 | 9 |
| Saltbloom Clinic | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Saltbloom Gym | 8 | 8 | 9 | 9 | 8 | 8 | 8 | 8 |
| Tidepool Cave | 9 | 8 | 9 | 8 | 9 | 9 | 9 | 8 |
| Tidetop Trail | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Reedbud Town | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Reedwater Loop | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Reedbud Clinic | 9 | 8 | 9 | 9 | — | 9 | 8 | 9 |
| Reedbud Supply | 9 | 8 | 9 | 9 | — | 9 | 8 | 9 |
| Reedbud Gym | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Sedge Flats | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |
| Cinder Quay | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Cinder Clinic | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Quay Supply | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Kiln Shed | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Cinder Gym | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

The across-the-board 9/10 target remains open. The large rectangular water courses and single streets are still more uniform than the reference layouts. Tidepool's outer rock silhouette still gives some camera positions a broad dark margin. Additional first-time pacing evidence is needed between the Shoal and Kiln Badges. The final checks used a fresh opening plus guided milestone saves. They cover every map link and the named battles and branches, with other trainer rematches, alternate starter routes, and exhaustive time-of-day checks outside this pass's runtime coverage.

## Final verification and artifacts

Final ROM SHA-256 is `066013c97af7a34f63a2f05b3d8864d5ed0561f69c2dec830cc3a34313fa02a8`. The [built ROM](.local/qa/world-audit/after/pokeemerald.gba) was copied to the existing Desktop Pokémon Meridian folder. mGBA launched that exact copy and continued from a disposable copy of the player's save. The original Desktop save checksum stayed the same. A normal save made at the old quay's dock tip continued at the same coordinate in the final ROM, kept its badge and reward flags, and walked back to shore.

- [Final full-world overview](.local/qa/world-audit/after/layouts/world-overview.png) and [baseline overview](.local/qa/world-audit/before/layouts/world-overview.png).
- [Matched comparisons](.local/qa/world-audit/map-comparisons.png) for Reedbud's trees and Gym, the Sedge gauge, the Cinder dock tip, and the historical Tidepool Cave defect.
- [Baseline frame manifest](.local/qa/world-audit/before/frames/manifest.json) and [final frame manifest](.local/qa/world-audit/after/frames/manifest.json). Each covers 85 matched scene positions across all 22 maps and 103 native 240 × 160 screenshots, including 18 follow-up animation frames.
- [Validator output](.local/qa/world-audit/after/validation.log). All hard checks passed, with no assembly, seam, disconnected-region, or inaccessible-interaction findings in the sampled states. Eight short spur advisories remain. The generated Pokédex availability report matched the existing report.
- [mGBA link checks](.local/qa/world-audit/after/links.log). Six outdoor seams and 15 door or ladder links passed in both directions with controller inputs. These runs used disposable saves near the approaches.
- [Fresh opening and detours](.local/qa/world-audit/after/exploration.log), [Reedbud progression](.local/qa/world-audit/after/reedbud.log), and [Cinder progression](.local/qa/world-audit/after/cinder.log). The first Finn battle, Reedbud sluice, old drum, Cinder cargo and manifest, and both shutters ran through the game scripts.
- [Reed Badge battle](.local/qa/world-audit/after/isla.log), [Finn rematch and Kiln Badge battle](.local/qa/world-audit/after/battles.log), [full-Bag retries](.local/qa/world-audit/after/rewards.log), and [save migration at the dock](.local/qa/world-audit/after/dock-upgrade.log). Full-Bag tests used synthetic full pockets on disposable saves and ordinary controller input for the reward interactions.
- [Engine regression](.local/qa/world-audit/after/engine-test.log) for extended trainer flags passed. The audit changed map data and field dialogue, preserving the engine's Gen 9 configuration.
- [Delivered-ROM Continue check](.local/qa/world-audit/after/delivered-rom.log).

## Independent review and first Gym follow-up

Terra checked all 22 full layouts, the matched mGBA captures, the map bytes in the final ROM, and the Desktop copy's checksum. The reviewer found no release-blocking map defect in the examined evidence. The Sedge Flats gauge pad still meets the surrounding grass abruptly, and Reedbud's sluice basin remains visually uniform. The navigation, collision, and functionality ratings describe the routes and states sampled in QA. First-time pacing from the Shoal Badge through the Kiln Badge remains open.

The review identified a gap in the recorded first Gym tests. A follow-up on the exact delivered ROM used controller inputs and a disposable pre-badge clinic save. An initial attempt reached Gemma and returned to the clinic after a loss. The successful run used Shellos trained through normal encounters, defeated Cole and Gemma, and used two Potions against Gemma. It verified one copy of TM39 Rock Tomb, both trainer flags, and the Shoal Badge after an in-game save and Continue. After reading the cave ledger, the player returned to Gemma and confirmed the dialogue changed to direct them to Nora. Repeat conversations granted no duplicate TM.

[First Gym test log](.local/qa/world-audit/after/first-gym-review.log) · [Rock Tomb reward](.local/qa/world-audit/play/first-gym-review-award-10.png) · [Gemma's directions after the ledger](.local/qa/world-audit/play/first-gym-review-gemma-after-ledger-3.png)

## Town destinations and shoreline follow-up

The playable world now contains 25 maps. The 22-map inventory and ratings above describe the previous build. Emerald's Petalburg, Dewford, Fallarbor and Slateport informed the new mix of houses, local work areas and optional conversations. Petalburg puts homes along the water, Dewford uses small community venues, Fallarbor gives a house a distinct service, and Slateport organizes buildings around the working waterfront. [Petalburg](https://github.com/pret/pokeemerald/blob/master/data/maps/PetalburgCity/map.json) · [Dewford](https://github.com/pret/pokeemerald/blob/master/data/maps/DewfordTown/map.json) · [Fallarbor](https://github.com/pret/pokeemerald/blob/master/data/maps/FallarborTown/map.json) · [Slateport](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity/map.json)

| Changed map | Layout and purpose | Verification |
| --- | --- | --- |
| [Saltbloom Town](.local/qa/town-life/layouts/MeridianSaltwick.png) | The salt stall and Brine House share a side lane off the main street. | Entered the house and returned to the lane. |
| [Brine House](.local/qa/town-life/layouts/MeridianSaltwickBrineHouse.png) | Etta shares two Oran Berries. The tally describes the saltworks. | Read the tally, claimed the berries, saved, continued, and confirmed the gift was one-time. |
| [Reedbud Town](.local/qa/town-life/layouts/MeridianReedbud.png) | The Field House gets its own street approach. Shoals vary the sluice banks, and the opened boardwalk continues past the drum to the South Bank Nursery. The keeper gives two Pecha Berries. This follow-up replaces the nursery's repeated foreground foliage with staggered complete trees and rock banks and repairs two stray shoreline corners. | Walked the closed and open approaches, read the drum and nursery sign, claimed the berries once, and walked the return. Reloaded a native save from the previous nursery at the same position. |
| [Field House](.local/qa/town-life/layouts/MeridianReedbudFieldHouse.png) | The field station adds a bird notice, training advice and two Super Potions. | Checked the notice, door, gift, full-Bag retry, and one-time claim after Continue. |
| [Sedge Flats](.local/qa/town-life/layouts/MeridianSedgeFlats.png) | A signed sand turn leads to a compact gauge plinth. | Interacted with the gauge and returned to the main trail. Both outdoor connections passed. |
| [Cinder Quay](.local/qa/town-life/layouts/MeridianCinderQuay.png) | The loading quay has a crew yard, a resident and a side lane to Crew House. | Walked the yard and used the house door both ways. |
| [Crew House](.local/qa/town-life/layouts/MeridianCinderCrewHouse.png) | The bunk room and work roster give the quay a place for its crew. Milo explains the Gym's sun and offers two Burn Heals. | Read the roster, claimed the medicine, saved, continued, and confirmed the gift was one-time. |

[All 25 layouts and stitched world overview](.local/qa/town-life/layouts/world-overview.png) · [Nursery before and after](.local/qa/town-life/reedbud-nursery-comparison.png) · [West nursery walk](.local/qa/town-life/nursery-walk-west.png) · [East nursery walk](.local/qa/town-life/nursery-walk-east.png) · [Gauge approach](.local/qa/town-life/frames/sedge-old-gauge.png)

The new interiors give each town another reason to turn off the main street. The audited outdoor maps still have a dominant single thoroughfare. Reedbud's basin has more varied banks and a destination on the far side, with a straight central channel retained for the sluice. These changes address specific visual and navigation defects. The across-the-board 9/10 target remains open.

The Desktop release is `dc2dce940db6531b77ded13406f9e94e97a33a3d4c2f6782d90f9cbfd3ce774d`. All 25 source layouts are present in the ROM. Eighteen full renders match the prior release byte for byte. The four revised exteriors and three new interiors were inspected at full size. The mGBA manifest covers 92 positions across 25 maps, with 110 frames including follow-up animation captures. All hard validator checks passed. Seven short spur advisories remain. The Pokédex availability report matches the prior version, and the engine's extended-trainer-flag regression passed.

- [Final mGBA manifest](.local/qa/town-life/frames/manifest.json) and [map validator](.local/qa/town-life/validation.log).
- [Controller-input link and older-save checks](.local/qa/town-life/regression.log). Six outdoor seams, fifteen existing doors or ladders, and the three new doors were exercised in both directions, with the new doors covered in the [town interaction checks](.local/qa/town-life/interactions.log).
- [All four gift retries](.local/qa/town-life/gift-retries.log). Disposable full pockets preserved the unclaimed gifts. Each retry added exactly two items. Save and Continue preserved all four claims and blocked duplicates.
- [Progression regressions](.local/qa/town-life/progression-regression.log). On the Desktop build, guided milestone saves verified the Reedbud and Cinder gates, Isla, Finn, Tilda, the Gym TMs, and the full-pocket retries for Repel and Overheat.
- [Nursery save migration](.local/qa/town-life/nursery-save.log) and [Desktop ROM Continue](.local/qa/town-life/delivered-rom.log). The Desktop save hash stayed the same.

Terra's controller-only run on the preceding town build (`baf6a322b3b8387816671e61f534acd94c9b908e215c43a7a193a0e26cbe14a6`) covered the new towns and earned the Reed and Kiln Badges from a native Shoal Badge save in one session. The route fought 17 wild battles to train Starly and 16 to train Buizel. It used three Super Potions and two Potions against Tilda and won with 4 HP. Continue confirmed all three badge flags and both later Gym TMs. This establishes that the tested route works with preparation. First-time pacing remains sensitive to the starting party, preparation route, and battle choices. [Continuous playtest](.local/qa/town-pacing/candidate04.log) · [Save and Continue](.local/qa/town-pacing/continue04.log)

On the Desktop build, two continuous replays used the Reedbud Mart, won the Reed Badge, collected the new gifts, and cleared Finn and both valves. Both lost to Tilda and returned to Cinder Clinic. One used 29 wild battles before Isla and 28 before Tilda. The second used earlier healing against Torkoal and expended its Super Potions. The guided Tilda test from a more prepared native save won and verified Overheat, Continue, and the Gym return. These scripted routes used fixed move and item choices. Optional trainers and other party compositions still need a pacing comparison. [First continuous replay](.local/qa/town-pacing/release03.log) · [Second continuous replay](.local/qa/town-pacing/release05.log) · [Guided Tilda check](.local/qa/town-life/progression-regression.log)

## Phase 3 closeout

The closeout ROM is SHA-256 `b733610f79174f669c9edde572b03ca81461b31934ee38a6819f50e45ecace17`. The [matched mGBA comparison](.local/qa/phase3-closeout/map-comparison.png) uses the prior Desktop build (`dc2dce94…`) and the closeout ROM. The [whole-map overview](.local/qa/phase3-closeout/layouts/world-overview.png) includes all 25 native-resolution layouts and the registered outdoor seams.

| Priority | Defect | Fix and evidence |
| --- | --- | --- |
| 1 | The intro left `ast` at the right edge of the text box. Starter confirmation defaulted to Yes. | Clear the entire tile-backed window. Show the starter description before the selection menu, with No preselected. Both intro appearances and all three starters passed mGBA checks. [Previous name prompt](.local/qa/phase3-closeout/baseline-froakie-name.png) · [Revised prompt](.local/qa/phase3-closeout/closeout-froakie-name.png) · [Starter confirmation](.local/qa/phase3-closeout/closeout-froakie-choice-Froakie-accept.png) |
| 2 | The guide's suggested catches could arrive several levels behind the Gym, while the repeated pilot's healing choices created long loops. | Tidetop's Starly and Fletchling arrive at Lv. 13–14. Sedge's Buizel and Mudbray arrive at Lv. 16–17. Isla's Shroomish uses its legal Poison Heal ability and retains Stun Spore. Tilda's Torkoal is Lv. 19 and carries no held item. The Gym guides point to the existing optional matches, and Milo's hint describes special moves and Bulldoze. |
| 3 | Sedge Flats repeated straight turf edges, and the old gauge pad met grass abruptly. Cinder Quay's eastern rail made the future exit hard to read. | Grouped the trees around a walkable shallow backwater, joined the gauge turnout to the path, and gave Linn a dry approach. At the quay, a paved turn beside the Gym reaches the closed north cut. Tested the shallow detour, approach to Linn, fence collision, and the return to town. [Sedge Flats](.local/qa/phase3-closeout/closeout-frames/sedge-backwater.png) · [Cinder north cut](.local/qa/phase3-closeout/closeout-frames/cinder-north-cut.png) |
| 4 | An older save could resume on scenery added at Sedge Flats or Cinder Quay. | Continued native saves made in the prior build at Sedge (2,20) and Cinder (37,6). The closeout ROM placed them on dry paths in the same maps. Party, badges and story state matched, and movement worked. [Legacy Continue checks](.local/qa/phase3-closeout/verified-continues.log) |

### Controller evidence

- Fresh opening runs took Turtwig, Fennekin and Froakie through the survey, then saved and continued at Saltbloom Clinic. Each run inspected all three starters, declined without a gift, explicitly accepted one, met Finn, visited Shell Cove, and read both gauges. [Turtwig](.local/qa/phase3-closeout/opening-turtwig-closeout.log) · [Fennekin](.local/qa/phase3-closeout/opening-fennekin-closeout.log) · [Froakie](.local/qa/phase3-closeout/opening-froakie-closeout.log)
- Milestone runs earned Gemma's Shoal Badge and Rock Tomb, Isla's Reed Badge and Bullet Seed, and Tilda's Kiln Badge and Overheat. Repeated Tilda dialogue yielded one Overheat total. A native Continue retained all three badges and the later TMs. The controller walked from Cinder Gym back to Tidepool Cave through the same map links. [Gemma](.local/qa/phase3-closeout/gemma-final.log) · [Isla](.local/qa/phase3-closeout/isla-final.log) · [Tilda](.local/qa/phase3-closeout/tilda-check.log) · [Continue and return](.local/qa/phase3-closeout/tidepool-return.log)
- One guided Shoal-to-Kiln route used Taiga, Hollis, Finn, Linn and Kit, caught Starly and Buizel, and defeated one wild Pokémon for experience. Staravia entered Isla's fight at Lv. 14 and the run used one Super Potion and one Paralyze Heal. The emulator resumed from the same run's native pre-Kit save after the input script got stuck at the party-selection prompt. Buizel entered Tilda's fight at Lv. 17. The run used eight Super Potions and a Burn Heal. A separate prepared win used Lv. 19 Buizel and three Super Potions. These runs show the tradeoff between wild training and supplies with the tested parties. [Shoal through the Cinder Gym entrance](.local/qa/phase3-closeout/closeout16.log) · [Continue through Kit and Tilda](.local/qa/phase3-closeout/short-prep-kiln.log)
- The [mGBA manifest](.local/qa/phase3-closeout/closeout-frames/manifest.json) contains 94 position-checked scenes, with additional animated frames for water and scripted states. The [validator](.local/qa/phase3-closeout/validation-closeout.log) passed all hard checks and left seven previously recorded short-spur advisories. The [Desktop test](.local/qa/phase3-closeout/desktop-check.log) verified the released ROM against the tested hash and continued from a copy of the existing Desktop save.

Human first-time pacing through the entire act, alternate boss preparation routes, inherited title and portrait art, and the across-the-board 9/10 visual target remain open. The completion claim covers the playable first act and the tested corrections above.

## Phase 4 handoff

The handoff build is SHA-256 `934de46819181335b7265476359f2b53fb3bea228cb95861cdce666c76994a91`. The baseline is the Phase 3 closeout ROM above. The [matched mGBA comparison](.local/qa/phase4-start/handoff-comparison.png), [25 full layouts and seams](.local/qa/phase4-start/final-layouts/world-overview.png), and [capture manifest](.local/qa/phase4-start/final-frames/manifest.json) record 96 position-checked views and 115 frames. The ROM contains all 25 source layouts. Three layouts differ from closeout.

| Priority | Finding | Change and verification |
| --- | --- | --- |
| 1 | The Reedbud sluice had a loose upper-bank tile visible in the water and long straight stretches on both sides of the deck. | Joined the upper recess at (24–31, 17–18), varied the bank on both sides of the deck, and tied the nursery sign to its planting beds. Walked in from Tidetop and checked the closed channel, wheel, plank, drum, nursery gift, native Continue, and return. The east seam passed both ways after the Reed Badge. [Open sluice](.local/qa/phase4-start/final-frames/reedbud-open-sluice.png) · [Nursery](.local/qa/phase4-start/final-frames/reedbud-nursery.png) |
| 2 | Cinder Quay's mirror-image drum clusters gave the loading apron little structure. | Marked the west freight bay and placed a return-freight sign at the east edge. The central cart lane leads from the shed to the pier. Walked the Sedge seam in both directions, read the sign, collected the pier's Charcoal, returned from the pier, checked the closed north cut, and visited Cinder Clinic. An older native save at (26, 19) resumed on the main street at (21, 12) with its party and progression. [Freight view](.local/qa/phase4-start/final-frames/cinder-freight.png) · [Sign dialogue](.local/qa/phase4-start/freight-sign.png) |
| 3 | Route 2's straight banks ran through the entire lower channel. | Built opposing sand shoulders at (17–18, 16–18) and (27–29, 15–18) using native shore corners. Walked both seams and bridges, read both gauges, verified the incomplete and complete survey with Nora, and checked the east shoulder's water collision. [East bank](.local/qa/phase4-start/final-frames/causeway-south-bank.png) · [Water animation](.local/qa/phase4-start/final-frames/causeway-south-bank-animation.png) |
| 4 | Tidepool's boundary looks dark in some views. | Five matched cave positions and their alternate frames are pixel-identical to closeout. The two pool frames differ from each other, with continuous animated water inside the rock rim. Checked the Saltbloom entrance and the Tidetop ladder in both directions. The historical blue border and its reproduction remain documented above. [Entry](.local/qa/phase4-start/final-frames/cave-entry.png) · [Pool](.local/qa/phase4-start/final-frames/cave-pool.png) |

Route 104 and Slateport guided the separation of through paths, shoreline turns, and working space. Shoal Cave informed the distinction between a solid cave border and animated water inside the layout. [Route 104 map](https://github.com/pret/pokeemerald/blob/master/data/maps/Route104/map.json) · [Slateport map](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity/map.json) · [Shoal Cave map](https://github.com/pret/pokeemerald/blob/master/data/maps/ShoalCave_LowTideEntranceRoom/map.json)

The validator passed all hard checks and reported the seven previously recorded short spurs. The generated availability report matches the prior version. See [controller results](.local/qa/phase4-start/controller-final.log), [layout and animation checks](.local/qa/phase4-start/visual-final.log), and [validator output](.local/qa/phase4-start/validation-final.log).

The Desktop ROM matches the handoff build. mGBA continued a disposable copy of the existing Desktop save at Saltbloom (16, 16). The original save matched its pre-test checksum. [Desktop verification](.local/qa/phase4-start/desktop-check.log)

At this handoff, the visual gate remained open. The broad cave entrance margin, repeated tree belts on Route 2 and around Saltbloom, and the straight main streets in Reedbud and Cinder Quay limited the composition. The controller tests covered the changed surfaces and named branches. First-time pacing and alternate Gym preparation routes remain open.

## Kiln Road and Bellmouth opening

The existing-map pass used build `a311cbb0c377941642e0eaede733eacaca76eecf4c28740dd3a76065479cdce3` before adding the route. The [matched mGBA comparison](.local/qa/phase4-gate/gate-comparison.png) records the five revised maps. The [gate controller log](.local/qa/phase4-gate/controller-final.log) records the changed walking routes, both cave links, and the older-save cases.

| Priority | Finding | Repair and evidence |
| --- | --- | --- |
| 1 | Tidepool's camera showed several rows of solid border immediately below the entrance. The first foreground revision repeated its ledge. | Extended the solid native rock foreground south of the fixed exit with one continuous threshold and staggered rock formations. Reviewed the final entry at (14, 19) and the pool animation. A native save made on the old entrance tile continued in place, with the return to Saltbloom intact. [Cave entry](.local/qa/phase4-gate/frames/cave-entry.png) |
| 2 | Route 2 and Saltbloom showed long uniform tree belts. | Varied the Route 2 foreground with a complete rock outcrop and tree groups, closed three new narrow pockets, and extended Saltbloom's blocked east scenery with staggered trees and rocks. Both survey gauges, the drying-bed paths, clinic, and the cave approach passed. [Route 2](.local/qa/phase4-gate/frames/causeway-south-grove.png) · [Saltbloom](.local/qa/phase4-gate/frames/saltbloom-south-bank.png) |
| 3 | Reedbud and Cinder Quay lacked distinct junctions for their working areas. | Joined the Reedbud promenade to the field-house and sluice approaches. Continued Cinder's paved freight lane across the street from the shed to the pier. The boardwalk states, nursery and pier detours, healing stops, and return paths passed. The older Cinder save at (16, 9) recovered to (21, 12) with its party and progression. |
| 4 | The new road draft had several misleading terrain pockets, and the first Bellmouth fog hid the pavement and signs. | Closed the pockets with complete native scenery. The tested Bellmouth blend leaves the harbor, signs, and arrivals visible. Kiln Road uses clear weather, and the final controller walks followed the paved lane and sand road. [Release screenshots](.local/qa/phase4-open/bellmouth-screenshots.png) |

Granite Cave and Shoal Cave supplied examples of blocking cave foreground below an exit. Route 104 and Slateport informed how to give a coast a through route, work area, and walkable waterfront. [Granite Cave](https://github.com/pret/pokeemerald/blob/master/data/maps/GraniteCave_1F/map.json) · [Route 104](https://github.com/pret/pokeemerald/blob/master/data/maps/Route104/map.json) · [Slateport](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity/map.json)

The release ROM is `988f7c59959fd22489978c08c4a2d294a73ce7f4c9ed60981a01fc368e82b654`. It includes the foliage changes present at build time. The [29 full layouts and registered seams](.local/qa/phase4-open/layouts/world-overview.png) were rendered from that verified source snapshot. The [mGBA manifest](.local/qa/phase4-open/final-frames/manifest.json) records 108 validated positions and 128 frames including animations. The map validator passed, with six short-spur advisories. The compiled route uses the pinned battle and encounter mechanics. [Visual verification](.local/qa/phase4-open/visual-final.log) · [Map validator](.local/qa/phase4-open/validation.log)

- Cinder's gate blocks all three tiles before the Kiln Badge and stays closed through Continue. A disposable native save from the preceding ROM opened the new road with the badge and a filled TM pocket with Overheat pending. [Controller results](.local/qa/phase4-open/controller-final.log)
- Both outdoor connections passed in both directions. The controller visited the clinic, read Pell's carbon-copy scene and tested the repeat dialogue after a native Save and Continue. The harbor pier had a working return, and the Foghorn stairs were closed. [Controller results](.local/qa/phase4-open/controller-final.log)
- A native wild battle on Kiln Road returned to Bellmouth Clinic after a loss. The disposable test used a low-HP lead to exercise the checkpoint. [Battle and whiteout](.local/qa/phase4-open/whiteout.log)
- The release was retested from Saltbloom through Tidepool Cave, Reedbud and the Route 2 survey. The exact Desktop ROM continued a disposable copy of the existing save. [Earlier-map regression](.local/qa/phase4-open/earlier-maps.log) · [Desktop verification](.local/qa/phase4-open/desktop-check.log)

The named pre-expansion visual issues cleared the north-cut gate. The across-the-board 9/10 target and first-time human pacing are still open. Bellmouth's Gym and fourth badge, the more detailed kiln stacks and ash beds, and the onward route to Wrackford remain planned. [Phase 4 checklist](docs/ROADMAP.md#phase-4-checklist)

## Bellmouth Gym and the Signal Badge

The Badge 4 ROM is SHA-256 `c468f07c61ba57bc6df8ff9916727ed26e7bc94eab6e8a4d69179840b236a24c`. The [full layouts and seams](.local/qa/badge4/layouts/world-overview.png) and [mGBA capture manifest](.local/qa/badge4/final-frames/manifest.json) identify the verified build. The Gym uses native Building and Petalburg Gym tiles in an original signal hall with two practice stations and a central court. Slateport informed the separate harbor and civic approaches. [Petalburg Gym reference](https://github.com/pret/pokeemerald/blob/master/data/maps/PetalburgCity_Gym/map.json) · [Slateport reference](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity/map.json)

| Priority | Finding | Repair and evidence |
| --- | --- | --- |
| 1 | The first signal rail used a floor tile as an end piece and suggested a side opening. | Used the native rail panel across the blocked row. The short bell at (3, 11) followed by the long bell at (12, 10) opens exactly two tiles at (7–8, 8). Checked both states from (7, 9). [Draft rail](.local/qa/badge4/rail-draft-closed-matched.png) · [Closed rail](.local/qa/badge4/rail-closed-matched.png) · [Open rail](.local/qa/badge4/rail-open-matched.png) |
| 2 | The early town arrangement crowded the shipping office approach. | Gave the Gym door at Bellmouth (29, 14) its own paved forecourt and sign, with a cliff along the east side. The office, clinic and quay have their own approaches. Walked from the clinic to the Gym, then through the door in both directions. [Bellmouth layout](.local/qa/badge4/layouts/MeridianBellmouth.png) · [Gym approach](.local/qa/badge4/final-frames/bellmouth-gym-front.png) |
| 3 | The first trainer trial stalled on Loudred's escalating Echoed Voice. | Kept Echoed Voice on Mara's rehearsal team. Orrin uses Lv. 21–23 Staravia, Linoone and Loudred with legal moves and abilities checked against the pinned Gen 9 data. [Battle data check](.local/qa/badge4/legality.log) |

The mGBA controller tests covered the wrong bell order, Continue between bells, the open rail after leaving and reentering, Mara's optional battle, and a loss to Orrin. The loss returned the player to Bellmouth Clinic and kept the practice call complete. Both wins yielded the Signal Badge and exactly one copy of Roar through repeated dialogue and native Save and Continue. With a full TM pocket, the badge arrived on victory and Roar stayed pending until the test freed a slot. The Foghorn steps remained closed. [Gym rail, loss and Mara](.local/qa/badge4/rail-and-loss-release.log) · [Both reward paths](.local/qa/badge4/rewards-release.log)

The wins used a Carkol caught as Rolycoly on Kiln Road and evolved by battling on Tidetop Trail. Lv. 24 Hariyama and Lv. 22 Makuhita were generated by the native engine for the disposable test party. Earlier runs with fewer prepared party members lost. Unguided pacing for a player arriving from Cinder still needs a playthrough.

The validator passed all 30 maps, including both signal-rail states, and reported six existing short spurs. All 30 map and border binaries match the compiled ROM. [Layout validator](.local/qa/badge4/validation.log) · [Visual verification](.local/qa/badge4/visual-final.log) · [mGBA screenshots](.local/qa/badge4/signal-badge-screenshots.png)

The exact Desktop ROM continued a disposable copy of the existing save at Saltbloom (16, 16). The original save retained its pre-test checksum. [Desktop verification](.local/qa/badge4/desktop-check.log)

## Full tile audit

The audit covered all 30 Meridian maps with three kinds of evidence: native renders with coordinate grids, raw layout words, and matched mGBA captures. Every questionable tile was compared with the same assembly in official Emerald maps from the pinned engine. Baseline ROM `8514d9e914bff7c730de818d47014b3706fd0bc9bce942f797f0adda76efb81e`. Final ROM `c7fb4c21a30b588768b362c2614ffea05e9d057d253ba3e8d7d9993d3d3e50c0`, which also contains the Badge 4 work above. The method is written up for later passes in [Map QA techniques](docs/MAP_QA_TECHNIQUES.md).

| Priority | Defect | Fix and evidence |
| --- | --- | --- |
| 1 | Every outdoor map used the forest hedge as its border, so coasts showed trees growing in the sea. This affected Seabell's west beach, the Sedge–Cinder coast, Cinder's east shore and Bellmouth's sides. | Added `IsOpenWaterEdge` to `src/fieldmap.c` through the integration patch. Off-map cells beside open water on outdoor General-tileset maps render as calm water `0x170`, and all other cells keep the border. Off-map cells stay impassable. Bellmouth now uses the shared `0x4C7` border. |
| 1 | Coastline breaks. At the Route 1/Route 2 seam, a hedge column ran into the water with a sand stub. Route 2's channel banks ended in sand pillars in the sea. Cinder's east tree belt sat on the waterline. | Continued the shoreline lip and stepped the coast with native `0x145`/`0x123`/`0x12B` pieces. Ended both channel banks with `0x12D`/`0x12B` corners, and ran Cinder's lip under the belt. |
| 1 | Reedbud's south edge was a strip of blocked grass that ran off the map like a path, framed by stretched rock pillars. | Rebuilt the frame with stacked complete trees, closed the edge with forest, and kept the nursery garden, keeper and sign unchanged. |
| 2 | All 2×2 trees lacked the native canopy cap, and `0x0C7` forest edges lacked their rounded tips. Both read as flat-topped. | Added 240 caps (`0x1CE/0x1CF`, tall grass `0x1C6/0x1C7`) and 112 tips (`0x00E`, tall grass `0x025`). These are walkable normal-layer tiles, so collision and encounters are unchanged. |
| 2 | Rock mounds used sand-base corners on grass. Two cave cliffs used stray side pieces in their faces. | Switched 71 corners to the grass-base row. Rebuilt the Saltbloom and Tidetop cave faces from Emerald's entrance assembly, keeping both doors in place. |
| 2 | Rock blobs stood in town centers: between Seabell's home and lab, behind Saltbloom Mart, and inside Saltbloom's tree belt. | Replaced them with planted groves and forest. Saltbloom's cave cliff remains the only rock landmark in town. |
| 2 | Kiln Road had six rectangular slabs built from repeated mound-center rows. | Rebuilt them as 3-row native mounds with meadow and trees. Closed the three new spurs this created. |
| 3 | Smaller defects: water slivers at the Route 1 pond corners, one-tile channel banks on Route 2, hedge slivers in Seabell and Reedbud, blocked grass acting as an invisible wall at the Seabell–Route 1 seam, a stray shelf piece in Quay Supply, and a missing wall corner in Tidepool Cave. | Applied matching native pieces. Seam edges use forest wherever collision blocks. |
| 3 | The Bellmouth Gym's floor ran past both sides of the hall, and Bellmouth Clinic and Office showed grey stone outside the room. | Set all three borders to black `0x001`, like every other interior. Verified at the hall edges and in the clinic in mGBA. |

Reviewed and kept: Tidepool Cave's dark outer void. Filling it with Emerald's rock-top made floor and solid rock indistinguishable, because the cave's walls were drawn against a dark outside. Also kept the Cinder Gym aisle shading, which matches Lavaridge's native left-shade-only floor.

### Verification

- **Assembly scan.** `scripts/qa/scan-assemblies.py` reduced the outdoor candidates from 368 to 12. The remaining 12 are intentional forest filler, hedge rows that continue across a seam, and three Bellmouth items listed below. [Final scan](.local/qa/full-audit/final/scan.log)
- **Validator.** `scripts/validate-content.py` passed all 30 maps. Short-spur advisories went from seven to six, all previously recorded. [Validation](.local/qa/full-audit/final/validation.log)
- **Collision diff.** Every walkability change was diffed and explained. Newly blocked cells are limited to four bank tiles under the new Reedbud trees. Water and shore tiles keep collision 0 at elevation 1 for future Surf.
- **Controller walks.** 14 real D-pad walks passed on the final ROM: both directions of the Seabell–Route 1 and Route 1–Route 2 seams, Reedbud–Sedge Flats, Cinder Quay–Kiln Road both ways, both cave doors, the new grove, pond-corner, bank and meadow tiles, and Reedbud's south-bank collision. [Walk log](.local/qa/full-audit/final/walk.log)
- **mGBA captures.** All 111 matched scenes were captured on the final ROM. 59 differ from the baseline, and every changed view was reviewed. Twelve extra coast, seam and edge positions are included. [Matched scenes](.local/qa/full-audit/comparisons/matched-scenes.png) · [Coast and edge positions](.local/qa/full-audit/comparisons/edges.png) · [Final layouts](.local/qa/full-audit/final/layouts/world-overview.png)
- **Desktop ROM.** The final ROM replaced the Desktop copy. A disposable copy of the Desktop save continued at Saltbloom (16, 16) in the overworld, and the original save checksum is unchanged (`4d685ccc…`). The previous Desktop ROM is kept as `.local/qa/full-audit/final/desktop-previous-c468f07c.gba`.

### Remaining

- **Bellmouth's Foghorn closure.** The fence at (29–31, 18) sits under the east cliff mound and doesn't show the steps it closes. Two sand-base corners at (32–33, 17) and a missing forest tip at (35, 16) are left for the next Bellmouth pass.
- **Route repetition.** Routes 2 and 3 still repeat the same mound shape. Sedge Flats and Cinder Quay keep long straight banks and streets. These are composition limits rather than tile errors.
- **Engine edge rule.** The water rule changed only what appears beyond the map edge. Its behavior during Surf can't be tested until Surf is obtainable.

## Wrackford and the Dock Badge

The Badge 5 ROM is SHA-256 `d89b424b21c40d0b5d39fb1b3a29adcf5d78c00e614869f5deb2a61426a50f06`. The prior Desktop release `c7fb4c21…` supplies the earlier-map baseline. The independent review used `bac99d02…` for the first Badge 5 maps. See the [matched mGBA screenshots](.local/qa/badge5/review-comparison.png), [map coordinates and ROM hashes](.local/qa/badge5/release-frames/manifest.json), and [35 full layouts and outdoor seams](.local/qa/badge5/layouts/world-overview.png).

| Priority | Finding | Revision |
| --- | --- | --- |
| 1 | The initial automatic reward reset to the title after a win. The frame trace reached an invalid field sprite animation jump during the immediate presentation. | Let the native battle return finish and use the recorded trainer defeat for the reward conversation. Renn's defeat text tells the player to speak to him. Tested a win, a save before claiming, Continue, and one badge and TM with room or a full pocket. [Reward paths](.local/qa/badge5/rewards-release.log) · [Pending badge](.local/qa/badge5/pending-badge.log) |
| 2 | The hull's light-blue rectangle sat abruptly in deep water, and the ends of the quay left a sand fleck and water notch. | Gave berth three a stone service pier and used the native shallow-to-deep animation family around the hull. Joined the sand banks to the quay ends at Wrackford (2–3, 18–19) and Dry Dock (25, 18–19). Retained the pier's story interaction and return. [Berth near (14, 20)](.local/qa/badge5/release-frames/dry-dock-ship.png) |
| 3 | Isolated gangway tiles floated in the closed pool. Clinic cushions cut across a table and grey stone repeated beyond the room. | The winch now raises the whole two-tile-wide span. Added native animated spillways and restored the clinic table corner and separate cushions. Both interiors use the black border. [Closed gangway](.local/qa/badge5/release-frames/wrackford-gym-closed.png) · [Open gangway](.local/qa/badge5/release-frames/wrackford-gym-open.png) · [Clinic edge](.local/qa/badge5/release-frames/wrackford-clinic-edge.png) |
| 4 | Large repeated mounds and continuous hedges flattened the route, and Dry Dock's east mounds overlapped. | Rebuilt compact rock assemblies, planted groves in Wrackford, finished the forest tips on Foghorn Walk, and closed the fragments and short spurs. The signal lookout has a Magnet and an on-foot return. [Signal lookout](.local/qa/badge5/release-frames/foghorn-signal.png) · [Tile scan](.local/qa/badge5/assemblies-final.log) |

Slateport informed the continuous quay and the practice of giving the Gym and working yard different approaches. Route 108 supplied the native shallow-water transition family, and Sootopolis Gym supplied the native spillway and rim pieces. [Slateport](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity/map.json) · [Route 108](https://github.com/pret/pokeemerald/blob/master/data/maps/Route108/map.json) · [Sootopolis Gym](https://github.com/pret/pokeemerald/blob/master/data/maps/SootopolisCity_Gym_1F/map.json)

- Controller runs covered Bellmouth's missing-badge and missing-lead gates, all three outdoor connections both ways, the two clinics, Magnet, both berth dialogue branches, and the locked and raised gangway. Save and Continue kept the report and resumed on the gangway. Olin and Leda's optional battles and Renn's loss and whiteout passed. [Controller results](.local/qa/badge5/route-release.log)
- Catch tests used native Foghorn Walk encounters and capture RNG. The controlled Gym wins used a route-caught Electrike evolved to Lv. 26 Manectric with the lookout Magnet, a route-caught Shroomish evolved to Lv. 24 Breloom, and the retained party including Lv. 23 Staravia. Legal game-generated records and seeded supplies were used on disposable fixtures. A weaker prepared team lost. Unguided arrival and training time remain open. [Battle checks](.local/qa/badge5/rewards-release.log) · [Gen 9 team data](.local/qa/badge5/legality.log)
- The validator passed 35 maps and left the six previously recorded short spurs. The compiled ROM matches all 35 source layouts and borders. [Validator](.local/qa/badge5/validation-final.log) · [ROM comparison](.local/qa/badge5/rom-verification.log)
- Reviewed 137 exact-position mGBA scenes and 163 frames. The repeated captures show motion in the Dry Dock water and each Gym spillway view. [Visual checks](.local/qa/badge5/visual-release.log)
- The exact Desktop ROM continued from a disposable copy of the existing save at Saltbloom (16, 16). The original save retained its checksum. [Desktop verification](.local/qa/badge5/desktop-release.log)

## Kiln Road brickworks

The candidate ROM is SHA-256 `901933a66e40b1617d65482978b1d5e03dd26fbd8563caf4556c42a37844f727`, built on top of the Badge 5 release `d89b424b…`. It also contains Sol's in-progress Copperhold files present at build time, so it is evidence for Kiln Road only and did not replace the Desktop ROM. Jagged Pass and Route 112 supplied the native assemblies: ash grass on volcanic ground, the rock-with-opening mound, ash-dusted trees, plateau edges on grass, and stairs in a cliff face. [Jagged Pass](https://github.com/pret/pokeemerald/blob/master/data/maps/JaggedPass/map.json) · [Route 112](https://github.com/pret/pokeemerald/blob/master/data/maps/Route112/map.json)

| Priority | Finding | Repair and evidence |
| --- | --- | --- |
| 1 | The brickworks was a single market stall on a paved square. It had no kiln, chimney or ash, and nothing marked the first bend. | Moved Kiln Road to `gTileset_Lavaridge`. A raised ash yard at (3–13, 6–17) faces the first bend. The bank kiln `268–26A / 278 256 27A / 25E` sits in the yard face, with Lavaridge steps at (11–12, 17) and the BRICKWORKS sign at (13, 18). Emerald has no chimney tile, so the kiln dome is the landmark. [Comparison](.local/qa/kiln-scenery/kiln-comparison.png) |
| 2 | The ash beds were missing. | Irregular `0x207` ash-grass clumps sit beside the work area. `MAP_SCRIPT_ON_RESUME` sets `STEP_CB_ASH`, so ash clears to `0x206` underfoot as on Route 113. The beds keep the route's land encounters. |
| 3 | The brickmaker never appeared on screen. `OBJ_EVENT_GFX_WORKER_M` stays flagged offScreen beside the player, and Sol's earlier captures show the same empty spot. | Switched him to Emerald's `OBJ_EVENT_GFX_HIKER`, which renders, and moved him to (8, 13) in the yard. Wrackford and Wrackyard still use the worker graphic. [NPC check](.local/qa/kiln-scenery/walk/npc-debug-npctest.png) |
| 4 | The first mGBA pass showed Cinder Quay's paved lane as Lavaridge scraps from Kiln Road. Connected maps render with the current map's tilesets. | Turned the lane north of the freight gate, Cinder (36–38, 0–6), and Bellmouth's forest cut (9–11, 22–25) into General sand road. Town paving now ends at the gate and at the edge of Bellmouth. |
| 5 | Replacing the stall left a five-tile spur at (3–7, 6), a half tree at (2, 1–2) and a stray trunk at (3–4, 19). | A forest grove with a native tree line replaced the north-west mound. The west strip is now forest, and the fragments are gone. |

- Real D-pad walks passed on the candidate. They covered Cinder → Kiln Road → Bellmouth and back, both signs, the kiln mouth, the blocked face from (4, 18), (8, 18) and (10, 18), both directions of the stairs, the brickmaker, the yard edges, and ash clearing before and after a native Save and Continue. [Controller log](.local/qa/kiln-scenery/controller.log) · [Walk frames](.local/qa/kiln-scenery/kiln-walk.png)
- 16 matched mGBA scenes were captured on the baseline and candidate ROMs, including both map edges and Cinder's closed and open gate. [Frames](.local/qa/kiln-scenery/frames-candidate/manifest.json)
- Before Copperhold appeared, `validate-content.py` passed 35 maps with no Kiln Road advisory, and `scan-assemblies.py` lists none for Kiln Road. The latest validator run fails only on Sol's in-progress Copperhold and Wrackyard maps. [Validator](.local/qa/kiln-scenery/validation.log) · [Assemblies](.local/qa/kiln-scenery/assemblies.log)
- Not tested: a wild battle on ash grass, and the yard during in-game daytime. All captures used the fixture's evening tint.

## Copperhold and the Copper Badge

The Badge 6 ROM is SHA-256 `2b1f00d2c21f093e84df51c808429d714ce3132d29ece840bb2600fd07c1e3a0`. The previous Desktop ROM `d89b424b…` is the Wrackford comparison baseline. [Emulator screenshots](.local/qa/badge6/badge6-screenshots.png) · [Boundary and state comparisons](.local/qa/badge6/boundary-and-state-review.png) · [Coordinates and ROM hash](.local/qa/badge6/release-frames/manifest.json) · [World layouts and seam offsets](.local/qa/badge6/layouts/world-overview.png)

| Priority | Finding | Revision and verification |
| --- | --- | --- |
| 1 | Wrackford's first open-cut draft let players walk around the closed fence from the yard. | Tied either end of the three-tile fence to the tree line and kept the open road in the base layout. Checked the locked approach with a four-badge save and the route with an existing Dock Badge save. A native save at (33, 8) on the old build recovered at (5, 15) with its party and badge. [Controller log](.local/qa/badge6/controller-release.log) · [Legacy position](.local/qa/badge6/legacy-and-catches.log) · [Collision changes](.local/qa/badge6/wrackford-collision-diff.txt) |
| 2 | Facility and Slateport scenery use different secondary tilesets. Secondary paving near their join can draw the wrong graphics when viewed from the other map. | Used a continuous General sand road within the camera's reach of both new connections. Matched walkable lanes with the registered offsets and walked across in both directions. Replaced the Wrackford worker with a visible native sprite and used the same sprite family for Dax. [Wrackyard east approach](.local/qa/badge6/release-frames/wrackyard-east-seam.png) · [Copperhold west approach](.local/qa/badge6/release-frames/copperhold-west-seam.png) |
| 3 | The lower station needed a readable closed state and an obvious route back from the terrace. | The shutter and three red or green relay indicators restore from the save flags. The third repair opens the lower door. Both doors pair with walkable landings, and Copperline ends at a signed fence. The ride uses the native door transition between stations. [Station closed](.local/qa/badge6/release-frames/copperhold-tram-closed.png) · [Station open](.local/qa/badge6/release-frames/copperhold-tram-open.png) |
| 4 | The draft Gym used tiles from the wrong exit-mat family and a repeating wall outside the room. | Used native Mauville Gym walls and paired exit mats. The west and east beams stay active while the switch disables the two middle lanes. The center tiles resume correctly after Save and Continue. [Mat and edge](.local/qa/badge6/release-frames/copperhold-gym-entry.png) · [Beam animation](.local/qa/badge6/visual-release.log) |
| 5 | Unfinished tree halves, straight forest fills, and a short spur made the road and work-yard edges hard to read. | Used complete tree assemblies and canopy tips. The lift turnout has a plaque, Soft Sand, and a short way back to the road. The tile scanner reports no candidates on the Badge 6 maps or revised Wrackford cut. [Whole Wrackyard with coordinates](.local/qa/badge6/layouts/MeridianWrackyard-grid.png) · [Assembly scan](.local/qa/badge6/assemblies.log) |

The Emerald references were Stern's Shipyard for the retired hull and ironwork, Route 112's station for tram boarding and return, and Mauville Gym for paired beam, post, and wall assemblies. The original Meridian layouts use those native graphic families with different routes and event placements. [Stern's Shipyard](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity_SternsShipyard_1F/map.json) · [Route 112 station](https://github.com/pret/pokeemerald/blob/master/data/maps/Route112_CableCarStation/map.json) · [Mauville Gym](https://github.com/pret/pokeemerald/blob/master/data/maps/MauvilleCity_Gym/map.json)

- Controller checks covered the two connections in both directions, a Clinic heal, the Soft Sand detour, relay order and repeat text, partial and complete repairs across Continue, both tram directions, the Gym's switch and native Continue on the open beam, and the return to Wrackford. The pickup stays available when the item pocket is full and vanishes after one claim. [Progression checks](.local/qa/badge6/controller-release.log) · [Pickup checks](.local/qa/badge6/pickup-space.log)
- The route yielded native Sandile and Drilbur captures. A weaker team lost to Halda in the test build. The release win used a Lv. 30 Hariyama and a Wrackyard-caught Drilbur raised to Lv. 32 Excadrill on a disposable save with seeded Rare Candy. The native battle, stats, leveling, and capture rules ran in mGBA. Unguided arrival levels and training time remain open. [Capture and legacy checks](.local/qa/badge6/legacy-and-catches.log) · [Battle checks](.local/qa/badge6/controller-release.log)
- Luce and Dax's optional battles passed. A Halda loss returned to Copperhold Clinic with the tram and test bay open. Winning, then saving before the reward conversation, kept the claim available after Continue. A full TM pocket allowed the Copper Badge and deferred Shock Wave. A second Continue retained one TM and six earned badges. [Battle and reward checks](.local/qa/badge6/controller-release.log)
- The validator passed 39 maps and left the six previously recorded short spurs. All source layouts and borders match the compiled ROM. mGBA captured 153 position-checked scenes and 182 frames. The Gym's beam changed across alternate frames before and after the switch. [Validator](.local/qa/badge6/validation.log) · [ROM comparison](.local/qa/badge6/rom-verification.log) · [Visual checks](.local/qa/badge6/visual-release.log)
- The exact Desktop ROM continued from a disposable copy of the existing save at Saltbloom (16, 16), matching the previous build's position, party, and badge flags. The original save retained its checksum. [Desktop verification](.local/qa/badge6/desktop-release.log)

## Copperhold and Highmoor, Badge 7

The release ROM is SHA-256 `277b83c3c0672d478bab731220e7546ca3a9148143357bd9932c06125adaf8ff`. The matched Copperhold baseline is the prior Desktop ROM `2b1f00d2…`. [Matched Copperhold views](.local/qa/badge7/copperhold-before-after.png) · [Badge 7 mGBA screenshots](.local/qa/badge7/badge7-screenshots.png) · [Positions, frames, and release hash](.local/qa/badge7/release-frames/manifest.json)

| Priority | Finding | Correction |
| --- | --- | --- |
| 1 | Copperhold's duplicate facades, disconnected paved pads, straight cliff and short track made boarding and the return hard to read. The first revised apron also occluded the player. | Used a purple-roofed lower depot and green-roofed upper halt. Extended the track to the upper platform, joined the paved approaches, and used flat entrance tiles. Both signs tell the player to walk through the red door. The west overlook and east relay give the side branches destinations. [Lower platform](.local/qa/badge7/release-frames/lower-platform.png) · [Upper platform](.local/qa/badge7/release-frames/upper-platform.png) · [Whole Copperhold with grid](.local/qa/badge7/layouts/MeridianCopperhold-grid.png) |
| 2 | The new bridge rendered the player's reflection and hid the body. The deck and the approaches occupied different elevations. | Used the Route 120 transitions and paired landings. Copperline's bridge fixes the deck at elevation 4. D-pad tests crossed both directions and continued in the middle with the player visible. [Damaged bridge](.local/qa/badge7/release-frames/copperline-bridge-broken.png) · [Repaired bridge](.local/qa/badge7/release-frames/copperline-bridge-repaired.png) |
| 3 | The first Copperline cut left a possible path around the closed gate. Several draft trees and cliff pieces overlapped with the new paving. | Closed both flanks with solid woodland, rebuilt the cliff joins from complete sections, and replaced empty spurs with scenery. Kept the seam strips on the General tileset for both the Slateport and Fortree cameras. [Collision diff](.local/qa/badge7/copperhold-collision-diff.txt) · [Tile scan](.local/qa/badge7/assemblies.log) |
| 4 | The draft Gym used an invalid exit mat and the draft route trainer name reused Kit's identifier from Bellmouth. | Used the paired native mats and gave Bram a new trainer ID. Bellmouth's Kit keeps trainer 870. Nila and Corwin have distinct flags. [ROM and layout checks](.local/qa/badge7/rom-verification.log) |

The native references were Route 112's station for boarding and arrival, Lavaridge for foot-of-slope approaches, Route 120 for the deck and elevations, and Fortree Gym for the green posts and partitions. The Signal Tower uses the Weather Institute's console families. [Route 112 station](https://github.com/pret/pokeemerald/blob/master/data/maps/Route112_CableCarStation/map.json) · [Lavaridge](https://github.com/pret/pokeemerald/blob/master/data/maps/LavaridgeTown/map.json) · [Route 120](https://github.com/pret/pokeemerald/blob/master/data/maps/Route120/map.json) · [Fortree Gym](https://github.com/pret/pokeemerald/blob/master/data/maps/FortreeCity_Gym/map.json)

- The six revised or new layouts have native renders, coordinate grids and raw word dumps. The Copperhold collision diff records 207 changed words across the cut, wooded grade, station street and outer paths. All 44 compiled layouts and borders match source. The validator reports the six earlier short spurs, and the assembly scanner reports its 12 earlier candidates. [Layout overview](.local/qa/badge7/layouts/world-overview.png) · [Validation](.local/qa/badge7/validation.log)
- Inspected 32 position-checked mGBA scenes and 33 frames, including seven matched Copperhold views. Verified rain motion, the open and closed Gym gates, and the receiver's two states. [Frame checks](.local/qa/badge7/visual-release.log)
- Controller checks covered all three relays, both tram directions, the Copper Badge gate, both new seams in both directions, the overlook, Finn's brace sequence, the repaired deck and its Continue, Highmoor Clinic, the tower lock, staged Gym levers and the return to Copperhold. A native Badge 6 save at a newly blocked Copperhold tile recovered at (4, 22) with the party and relays intact. Hard Stone stayed available with a full pocket and was claimed once. [Traversal and recovery](.local/qa/badge7/controller-final.log) · [Relay checks](.local/qa/badge7/station-controls.log)
- The route yielded native Manectric and Boldore captures. The Corwin loss returned the party to Highmoor Clinic and kept both gates open. The win left a pending badge before the next conversation. The Summit Badge, TM retry, tower reset, and Pell's handoff survived their respective Continue checks. Nila and Bram's optional battles passed. The controlled battle used legal game-generated Pokémon and seeded supplies. Unguided training and resource use remain open. [Capture run](.local/qa/badge7/battle-release.log) · [Release battle and story checks](.local/qa/badge7/battle-final.log)
- The exact Desktop ROM loaded a disposable copy of the existing Saltbloom save at (16, 16) with the same party, position, and badge flags as the prior Desktop build. The original save retained its checksum. [Desktop release check](.local/qa/badge7/desktop-release.log)

## Cloudstep Path and Coldrun, Badge 8

The Desktop ROM and the capture build are SHA-256 `06704ce876b7bbce06c4e6c9d55099595f2ce16470df9e8466424500927c109c`. Highmoor's comparison uses the prior release at `277b83c3…`. The separate Copperhold Claude review stays on the roadmap. [mGBA screenshots](.local/qa/badge8/badge8-screenshots.png) · [Matched Highmoor views](.local/qa/badge8/highmoor-before-after.png) · [Positions and ROM hash](.local/qa/badge8/final-frames/manifest.json)

| Priority | Finding | Correction |
| --- | --- | --- |
| 1 | Highmoor's east turnout ended at forest. The first connected cut needed a readable barrier across both lanes, with a path that matched on both cameras. | Replaced the turnout with a shared General gravel lane. The two-cell gate appears until the Summit Badge and Pell's survey. The sign directs the player to Corwin or Pell as appropriate. [Highmoor collision changes](.local/qa/badge8/highmoor-collision-diff.txt) |
| 2 | The first reservoir used the wrong corner at the east outlet. The lower bank had broken pale water tiles and overhanging foliage at the town approach. | Used the native widening corner and complete stone retaining courses. Aligned the connected gravel on both sides, cleared the arrival lane's canopy, and repaired the southwest forest edge. [Outlet in mGBA](.local/qa/badge8/final-frames/coldrun-spillway.png) · [Coldrun coordinate grid](.local/qa/badge8/layouts/MeridianColdrun-grid.png) |
| 3 | An early Icehouse landing had a stranded blue corner below the exit. The slide needed a visible stop and clear return. | Used the native cave exit mat and continuous ice ledge. Boulder lane (12,12) stops at (12,8). The slide from (14,12) stops on rough floor at (14,5) and returns south along the same track. [Icehouse landing](.local/qa/badge8/final-frames/icehouse-landing.png) · [Icehouse tile words](.local/qa/badge8/layouts/MeridianColdrunIcehouse-tiles.txt) |
| 4 | The Gym needed a visible change between the closed channel and usable bridge, plus a readable hint for the valve order. | The intake signs distinguish summer flow and winter flow. Mina's log enables the winter valve, which opens the entire two-by-two crossing. The base layout carries the open bridge, so Continue on the deck restores the player there. [Closed](.local/qa/badge8/final-frames/coldrun-gym-closed.png) · [Open](.local/qa/badge8/final-frames/coldrun-gym-open.png) |

Native references included Sootopolis's pale retaining courses and water corners, the Shoal Cave Ice Room's ice behavior and boulders, and Sootopolis Gym's native wall, exit mat, and gauge assemblies. Cloudstep runs the engine's snow effect. Icehouse sliding runs the existing `MB_ICE` code, while the Gym's bridge uses ordinary passable floor after the intake. [Sootopolis layout](https://github.com/pret/pokeemerald/tree/master/data/layouts/SootopolisCity) · [Shoal Cave Ice Room layout](https://github.com/pret/pokeemerald/tree/master/data/layouts/ShoalCave_LowTideIceRoom) · [Sootopolis Gym layout](https://github.com/pret/pokeemerald/tree/master/data/layouts/SootopolisCity_Gym_1F)

- Rendered the full region and reviewed the six changed or new layouts with coordinate grids and raw words. Inspected 26 position-checked mGBA scenes and 29 frames, including the two Highmoor gate states, both sides of both outdoor connections, snow motion, the Icehouse edge, and the Gym. All 49 native layouts and borders match the ROM. Static validation reports the same six short spurs and 12 assembly candidates as the prior release. [Visual checks](.local/qa/badge8/visual-release.log) · [Full map render](.local/qa/badge8/layouts/world-overview.png) · [Validation](.local/qa/badge8/validation-final.log)
- D-pad runs covered the closed gate before the badge and before the survey, Pell's handoff, the wind shelter, both seams in both directions, Coldrun Clinic, the reservoir bank, the signed closure, Mina's log, real ice slides, and the return path. Closed and open Gym paths, Continue on the deck, and return walks passed. A prior Highmoor save at (39,16) recovered at (5,14) with its party and Summit Badge. [Controller checks](.local/qa/badge8/final-qa.log)
- Confirmed native captures of Spheal and Snover, one Never-Melt Ice with full-Bag retry, and both optional battles with distinct permanent trainer flags. Petra's Snow Warning set the engine's Generation 9 snow state. Loss returned the player to Coldrun Clinic with the crossing open. Victory left the Glacier Badge pending across Continue. Ice Beam was awarded once with both immediate and full-TM-pocket retry paths. Battle wins used a prepared party with native stats, legal moves, and seeded supplies. Unguided arrival levels, training time, and resource balance remain open. [Pickups and catches](.local/qa/badge8/pickups-and-catches-final.log) · [Battle and reward log](.local/qa/badge8/final-qa.log)
- Continued a disposable copy of the existing Desktop save on the Badge 7 baseline, Badge 8 candidate, and exact installed ROM. The three loaded the same coordinates, party, and badge flags. The original Desktop save retained its checksum. [Desktop verification](.local/qa/badge8/desktop-release.log)

## Settlement names

The Desktop ROM at SHA-256 `472605d96b2770b3c0940fd2f5fbf3686708e2ddf06b673b4ae35dc65686f00f` uses Bellmouth City, Wrackford Port, Copperhold City, Highmoor Town, and Coldrun Village. The [region plan](docs/REGION_PLAN.md#settlements) and [peninsula map](docs/maps/meridian-region-plan.svg) give all sixteen settlements their full names.

- Walked into each renamed settlement from a connected route in mGBA and read both pages of each welcome sign. Checked the two longer destinations together on the Cloudstep Path sign. [Arrival and sign captures](.local/qa/settlement-names/arrival-and-signs.png) · [Positions and ROM hash](.local/qa/settlement-names/manifest.json)
- Reset the Signal Tower receiver and read Pell's survey handoff through the line naming Coldrun Village. Confirmed the survey flag and the follow-up conversation. [Pell dialogue](.local/qa/settlement-names/pell-dialogue.png)
- The validator passed all 49 maps. Their compiled layouts and borders match the previous Desktop ROM. Continue on the exact installed ROM retained location, party, and flags from a disposable save copy. The original save retained its checksum. [Desktop verification](.local/qa/settlement-names/release.log)

## Pokédex and existing habitats

The Desktop ROM is `d55a8e3a378c8d3bff52da1a49bfbd674fcf784ac5fefaeab9c59aac12e1e244`. All 49 compiled Meridian layouts and borders match the preceding release. The project validator passed the same 49 maps with the revised encounter data and shop sources. The 250-species plan keeps future habitat placements out of the 110-entry ROM. [Current availability](docs/AVAILABILITY.md) · [Roster plan](docs/POKEDEX_ROSTER_PLAN.md)

- Walked the native encounter tiles in each edited habitat in mGBA. Captured Rockruff, Pineco, Torkoal, and Gligar with Master Balls supplied to disposable QA parties, then verified each catch after Save and Continue. Retained existing encounter species in all four habitats. [Catch log](.local/qa/dex-pass/captures.log)
- Used both native shops to buy all six added items. Controlled level-up fixtures verified Crobat, daytime Roselia, Budew's night restriction, both ordinary Lycanroc forms, Forretress, and Gliscor's two required conditions. Direct bag use of the Razor Fang was refused. Evolved the captured Budew line through Roserade with a purchased Shiny Stone. [Evolution and shop log](.local/qa/dex-pass/evolutions.log)
- Measured all sixteen original notes with the compiled GBA font and inspected the four affected wild species' owned pages. Opened Gliscor 108 and Forretress 110 and verified older Froakie 007 and Mudkip 050 pages. The first critical-capture eligibility now starts at six national caught records under the existing scaling. [Pokédex pages](.local/qa/dex-pass/dex-pages.png) · [Page checks](.local/qa/dex-pass/pages.log)
- Continued a disposable copy of the existing Desktop save on the prior and exact new ROMs. Location, party, and flags matched, and the actual save retained its checksum. [Desktop verification](.local/qa/dex-pass/release.log)

## Rayquaza campaign setup

The Desktop ROM is `015f246910966ea2609f40d0af62b09a9f5bb8979a9c339597129824ee44099e`. The Signal Tower foreshadowing is playable after the Summit Badge. The Victory Road arrival and battle are planned campaign content. [Story and encounter plan](docs/STORY.md#rayquaza-encounter)

- In mGBA, read the receiver log before the survey, reset the receiver, read both Pell conversations, and inspected the watch record after the handoff. Saved and continued at the log, reread it, and walked out to Cloudstep Path. A save from the earlier survey build could read the new record immediately. [Dialogue captures](.local/qa/rayquaza/rayquaza-foreshadowing.png) · [Controller log](.local/qa/rayquaza/watch.log)
- Validated the 49 playable maps and regenerated the same 110-entry availability report. Rayquaza occupies 236 in the 250-species plan. Continue on the exact Desktop ROM matched the prior build's position, party, and flags on a disposable copy. The original save retained its checksum. [Desktop verification](.local/qa/rayquaza/release.log)

## First-act dialogue and the Seabell gate

The first candidate ROM was SHA-256 `4f4c2afd82c7c112d25776a7c170bec6a52a3a55943c33c22297128856bd77eb`, built from the shared checkout after Sol's Rayquaza release `015f2469…`. The Desktop release is `8a5e88c27924f3f2a31e9673f534b4e22f39522e1a6914a866258905cfc44c10`, which adds the all-chapter name convention below. A disposable copy of the Desktop save continued at SALTBLOOM TOWN (16, 16) with its party. The original save checksum `4d685ccc…` is unchanged, and the previous ROM is kept at `.local/qa/release/desktop-previous-015f2469.gba`. [Release log](.local/qa/release/desktop-release.log)

| Priority | Finding | Revision |
| --- | --- | --- |
| 1 | Three lines printed a literal `p` where a page break belonged: Etta's tally, Wren's intro, and the field-house bird list. | Restored the `\p` breaks. A search across all maps finds no other case. [Pages](.local/qa/dialogue-pass/sheet-2.png) |
| 2 | Dialogue wrote Pokémon, moves and items in Gen 3 caps, while battles, menus and item messages show the engine's names ("Rockruff", "Burn Heals", "Bag"). | Dialogue now uses the engine's spelling for Pokémon, moves, items, Bag, Pokémon and Pokédex, taken from the pinned species, move and item tables. People, places, badges and GYM stay in caps, matching trainer names, signs and map pop-ups. A follow-up pass applied the same convention to every map from Bellmouth City to Coldrun Village and to the Pokédex field notes. The shared build `8a5e88c27924f3f2a31e9673f534b4e22f39522e1a6914a866258905cfc44c10` is byte-identical to the checked private build. Measured Pokédex lines stay within the widest line already verified on screen (188 px). [Later-chapter reads](.local/qa/format-pass/sheet.png) [Casing check](.local/qa/dialogue-pass/sheet-casing.png) |
| 3 | Directions went stale. Aunt June praised the SHOAL BADGE forever, Larch stopped at the ledger, and Nora stopped at badge 1. | Larch now has branches for the drum, the Reed Badge, the manifest and the Kiln Badge. June's line fits any badge count, and Nora has a later-game line. All use existing flags. [Larch after badge 3](.local/qa/dialogue-pass/sheet-merged.png) |
| 4 | The Reedbud gate called Finn "him", but the story docs use they/them. A few lines were awkward or vague, including the Seabell dockhand, Finn's openers, Gemma's "REEDBUD TOWN ledger", and Linn's kiln line. | Rewrote them as short lines in each speaker's voice. Finn talks about schedules and rivalry, Rusk's crew loyalty shows, and the Overheat, Rock Tomb and Bullet Seed tips now state the actual effects. |
| 5 | Seabell's east exit was a one-tile sand strip between flat single-row hedges, with a hedge column down the Route 1 seam. Finn blocked it by standing in the strip. | Removed the hedges and ran a native two-row road into Route 1's road. Shifted Route 1's edge tree to close the seam column. Finn now stands at (31, 13), and four trigger tiles at (31, 12/14/15/16) run the same scene as talking to him, as Littleroot's need-a-Pokémon triggers do. `VAR_TEMP_1` turns them off once the rival flag is set. `validate-content.py` treats the triggers as walls until then. [Gate frames](.local/qa/dialogue-pass/gate-sheet.png) |

- 22 conversations were read page by page on disposable saves from four stages: before the starter, Shoal Badge, Reed Badge and Kiln Badge. They include branching repeats, the Rusk manifest scene and Finn's Sedge Flats intro. [Sheets](.local/qa/dialogue-pass/sheet-0.png)
- Controller walks: every trigger row and Finn block the exit before the starter. Walking into a trigger after the starter runs Finn's battle, he leaves, and the exit stays open after a return trip to Route 1. [Gate script](.local/qa/dialogue-pass/gate.py)
- `validate-content.py` passed 49 maps. The only Seabell advisory is the previously recorded (22, 3) spur. `scan-assemblies.py` finds nothing new at the gate.
- Not tested: Larch's very first pre-starter speech and the starter-choice text, because the fixtures carry later flags. Finn's lines in Seabell were read through the gate tests.

## Badge 6–8 review and Copperhold terrace

Claude reviewed Sol's Badge 6–8 work against the map QA guide and the Gen 9 standards. The Desktop release is `4e3dce3ae7b3f2495f2602776ed0c4d0cdf4cbda7f04b16623d1c4f6f3e47581`. A disposable copy of the Desktop save continued at SALTBLOOM TOWN (16, 16), and the original save checksum is unchanged. The previous ROMs are kept in `.local/qa/release/`.

### Scores (out of 10)

| Area | Score | Evidence |
| --- | --- | --- |
| Verification and process | 9 | Matched mGBA frames, legacy-save recovery, full-Bag TM retries, both directions of every seam, ROM and layout hash checks |
| Gates, puzzles and rewards | 8.5 | Relays and tram, beam switch, deck levers and valve order all restore across Continue. Badges stay pending until claimed. |
| Mechanics and legality | 8.5 | Every Badge 6–8 trainer passed except Petra's Piloswine (High Horsepower, not learnable in Gen 9). Wild levels respect evolution levels. |
| Dialogue | 7.5 | Short, useful directions. Name casing was inconsistent, since unified. |
| Map composition | 6 | Repeated and stretched rock mounds, flat forest fills, a rectangular river on Copperline, a green "snow line" on Cloudstep, and a large empty meadow in Highmoor Town |
| **Overall** | **7.5** | Mechanically solid and well tested. The landscapes need the same care as the systems. |

Per map: Wrackyard 6, Copperhold 5.5 before and about 7.5 after this pass, Copperline 6, Highmoor Town 5.5, Signal Tower 6.5, Cloudstep Path 5, Coldrun Village 7, Coldrun Icehouse 7, Copperhold Gym 7, Highmoor Gym 6, Coldrun Gym 7.5.

### Fixes in this pass

| Priority | Finding | Revision |
| --- | --- | --- |
| 1 | Copperhold's hillside was four separate rock mounds joined by single-row hedge strips and a fence fragment. It did not read as one slope, and the tram ran through a gap. | Rebuilt rows 10–14 as one continuous two-row terrace (`0x07C` over `0x079`, `0x07B/0x078` and `0x07D/0x07A` ends), the Route 121 assembly. The tram runs down the face into the depot. The upper lawn has tree groups and an open overlook below the TRAM OVERLOOK sign. The scanner reports no Copperhold candidates. [Matched views](.local/qa/copperhold-review/compare-0.png) · [Terrace views](.local/qa/copperhold-review/compare-1.png) |
| 2 | The relay yard's fence had a one-tile gap at (30, 18) that pointed into forest. | One continuous fence from x27 to x33. One cell became blocked, and 41 lawn cells became walkable. [Yard](.local/qa/copperhold-review/compare-2.png) |
| 3 | Petra's Piloswine (Lv. 41) knew High Horsepower, which Swinub's line cannot learn in the pinned Gen 9 data. | Replaced it with Earthquake, which is in Piloswine's TM list (100 power vs. 95). |
| 4 | Found by the new all-trainer check: Tilda's Torkoal was Lv. 19 with Flame Wheel, which Torkoal learns at Lv. 20. | Torkoal is now Lv. 20, so her ace leads the team by one level. |

- D-pad checks covered both lawns, the face from above and below, both tram directions, and the closed fence gap. [Walk script](.local/qa/copperhold-review/walk.py)
- New tool: `scripts/qa/check-trainer-legality.py` checks every Meridian trainer's moves, abilities and evolution levels against the pinned engine data. It now reports 0 problems.
- The validator passed 49 maps.
- Replayed both fights in mGBA on a rebuilt ROM with SHA-256 `ac82bc10a03f1ac9aaa8f94b124aefd220feaea5f3726107dd8396957f69220e`. Tilda sent out Lv. 20 Torkoal, which used Flame Wheel in a separate whiteout. The Lv. 21 Buizel win used one Super Potion and finished at 30 HP. Another attempt with a Lv. 19 Buizel lead won with Shellos at 8 HP. The Kiln Badge and one Overheat persisted after Continue in both wins. [Lv. 21 Buizel win](.local/qa/legality-replay-level-curve/tilda.log) · [Torkoal at Lv. 20](.local/qa/legality-replay-level-curve/tilda-torkoal.png) · [Flame Wheel attempt](.local/qa/legality-replay-level-curve/tilda-lv19-whiteout.log) · [Lv. 19 Buizel lead win](.local/qa/legality-replay-level-curve/move-captures/check.log)
- Petra's Lv. 41 Piloswine used Earthquake in the winning replay. Snow activated, and the win stayed pending across Continue until the player spoke to Petra. The Glacier Badge and one Ice Beam persisted after a second Continue. This used the previously prepared party, led by Lv. 43 Pokémon trained with seeded Rare Candy, and three seeded Hyper Potions. [Petra replay](.local/qa/legality-replay-level-curve/petra.log) · [Piloswine used Earthquake](.local/qa/legality-replay-level-curve/move-text/piloswine-used-earthquake.png)
- The [Badge 4–8 level-curve audit](docs/BADGE_LEVEL_CURVE_ARCHIVE.md#historical-badge-48-baseline) models route and Gym experience with the pinned engine's Gen 9 rules. Clearing both optional battles and winning eight wild encounters per stretch puts a rotating pair roughly 12–13 levels below Petra's ace. A continuous, unseeded playthrough remains open.

## Wrackyard and Coldrun balance pass

The tuned ROM has SHA-256 `4dbe5e6234f0d4addae012e0b7c4c80cba35bf9ef02c47c1990e5a8ef468e962` and includes the reviewed Cloudstep layout from `9ec60cc`. The balance changes are trainer and encounter data only. [EXP comparison](docs/BADGE_LEVEL_CURVE_ARCHIVE.md#targeted-route-tuning)

- mGBA verified the new teams and defeat flags for Dax, Runa, and Skye. The Wrackyard trial caught Lv. 28 Mudbray. The Cloudstep trial encountered Lv. 38 Vanillish. The continuous late-route pilot caught Lv. 39 Sealeo in the Icehouse. [Trainer log](.local/qa/level-tuning/final/trainers.log) · [Wrackyard capture](.local/qa/level-tuning/final/wracky-catch.log) · [Cloudstep encounter](.local/qa/level-tuning/final/vanillish.log)
- The guided pilot walked from the Signal Tower through Cloudstep and Coldrun, opened the winter crossing, and entered Petra's battle with Lv. 35 Manectric, Lv. 33 Boldore, and Lv. 39 Sealeo. The starting disposable Summit Badge save kept two prior native Copperline catches and its existing QA item stock. The pilot caught Sealeo with the normal Bag and taught Manectric Overheat using Tilda's reusable TM. No Rare Candy or wild knockouts were used during the stretch. The two late optional trainers were tested separately. [Route and arrival](.local/qa/level-tuning/final/pilot.log)
- From the arrival save, Overheat cleared Abomasnow and the pilot switched to Sealeo against Piloswine. Manectric got Walrein to 25 HP before whiteout with the existing Hyper Potions exhausted. Lv. 44 is Walrein's legal evolution floor. An isolated no-Sitrus variant also lost both completed attempts with the same arrival party, so the current balance commit keeps Petra's existing team. These guided replays cover the late stretch. A continuous Badge 4–8 pacing run with a naturally developed team remains open. [Closest attempt](.local/qa/level-tuning/final/pilot-balanced-heal.log) · [No-Sitrus attempt 1](.local/qa/level-tuning/petra-no-berry/trial-17.log) · [No-Sitrus attempt 2](.local/qa/level-tuning/petra-no-berry/trial-31.log)
- Content validation passed all 49 maps and the full trainer legality check reported zero problems. [Content validator](.local/qa/level-tuning/final/validation.log) · [Trainer legality](.local/qa/level-tuning/final/trainer-legality.log)

## Required battles in Wrackyard and Cloudstep

Mack covers Wrackyard's east road from (36, 11), with northward sight across (36, 8–10). He uses Lv. 25 Magnemite and Lv. 27 Mudbray. Tess covers the west climb from (14, 15), with sight on (14, 14), and uses Lv. 34 Swellow and Lv. 36 Piloswine. These placements use the engine's native directional trainer sight. The validator checks each visible tile and proves there is no walkable bypass before those fights. [Native sight reference](https://github.com/pret/pokeemerald/blob/master/data/maps/Route119/map.json) · [EXP model](docs/BADGE_LEVEL_CURVE_ARCHIVE.md#required-route-battles)

Claude rated both gameplay additions **8/10** on the first candidate. The review found clean sight coverage and legible approaches. The final candidate lowered each newcomer by one level, varied Magnemite's and Swellow's moves, and revised Mack's post-battle line. Wrackyard's whole-map composition score remains 6, separate from this battle placement. Cloudstep retains its existing map review. [Matched approaches before](.local/qa/route-trainer-trial/approach-before/manifest.json) · [Matched approaches after](.local/qa/route-trainer-trial/approach-after/manifest.json)

- The final ROM SHA-256 is `bafb02e0d23bb0610fc33b4d0587a0da004d3216b553526048bdaf4291326e17`, built with the Highmoor interiors from `807b161`. Native mGBA inputs triggered Mack on all three lanes and Tess at the foot of the stairs. Both wins survived Continue, and both connections were traversed in both directions. Dax, Runa, and Skye were skipped in these passages. [Mack](.local/qa/route-trainer-trial/mack.log) · [Tess](.local/qa/route-trainer-trial/tess.log)
- Whiteouts returned to Wrackford and Highmoor clinics and left the respective fights pending. Old Copper and Glacier Badge saves walked directly over the trainer tiles without acquiring either new defeat flag. The appended trainer IDs 886–887 use existing reserved save flags 0x8FB–0x8FC. [Recovery and older saves](.local/qa/route-trainer-trial/recovery.log)
- All 49 maps passed content validation and trainer legality reported zero problems. The wins used prepared milestone parties, so pacing for a party raised continuously from Badge 4 still needs its own run. [Content validation](.local/qa/route-trainer-trial/validation.log) · [Trainer legality](.local/qa/route-trainer-trial/trainer-legality.log)

## Cloudstep Path rebuild (8/10 pass)

Claude replaced the old layout (score 5): stretched rock slabs on green grass under the snow weather, and flat forest fills. The new route climbs over a snow line. ROM SHA-256 `376566722fdab248ec31138944c12d0fac1ed45a80449ae29a8495e8253d5130`, built from `HEAD` patch plus this layout. [Grid render](.local/qa/claude-cloudstep/MeridianCloudstep-grid.png) · [With Highmoor and Coldrun at their offsets](.local/qa/claude-cloudstep/stitched-with-neighbors.png) · [mGBA sheet](.local/qa/claude-cloudstep/final-sheet.png) · [Old layout](.local/qa/claude-cloudstep/baseline/MeridianCloudstep.png)

| Area | Composition |
| --- | --- |
| Alpine woods (x 0–13) | Highmoor road at rows 11–12. Windbreak trees frame the sheltered grass at (5–10, 7–9). The wind shelter nook sits behind a rail at (2–5, 15), with grass at (2–6, 16–17) and its sign at (8, 14). |
| The climb | Native Sootopolis assembly: path, stairs in the cliff base (16–17, 13), a walkable brown rock shoulder (rows 10–12), then stairs through the grey ridge (18–19, 9) onto the snowfield. |
| Snowfield (rows 5–8) | Ridge ring with two rock outcrops. The textured snowy crag above (rows 0–3) reads as higher, blocked ground. Runa stands at (23, 6) beside the outcrop. |
| Descent | Ridge stairs (30–31, 9), the east shoulder, base stairs (31–32, 13), then the meadow with grass at (26–33, 16–17). The path turns north to Coldrun at rows 8–9. The sign is at (35, 16). |

- The secondary tileset is now Sootopolis, the same as Coldrun's, in `6c0d798`. Emerald has no snow tiles. Its white crater ground and ridges are the closest native match, and Coldrun already uses them. Seam strips toward Highmoor (x 0–7) use only General tiles.
- Tree masses use the native `1D4–1E7` pieces with caps, aligned so that there are no stray hedge cells. The validator's tree check now accepts those native edge pieces.
- Events moved: Runa (23, 10) → (23, 6), and the east sign (35, 7) → (35, 16). The Continue fallback (4, 11) stays walkable.
- **Checks.** `validate-content.py` passed all 49 maps. The assembly scan finds no Cloudstep candidates. 20 position-checked mGBA scenes are recorded, including the snowfield's top row. Walkable snow starts at row 5, so the off-map border never shows. [Frames](.local/qa/claude-cloudstep/final-frames/manifest.json)
- **D-pad walk.** It crossed both seams in both directions and climbed both stair sets each way. Blocks checked: the cliff base at (15, 13), the ridge at (22, 9), Runa from (23, 7), and the shelter rail at (5, 15). It found the first sign placement on the path and moved it. [Walk script](.local/qa/claude-cloudstep/walk.py) · [Walk frames](.local/qa/claude-cloudstep/walk)
- **Scores.** T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 8. The map clears the 8/10 gate.
- **Not tested.** Runa's battle and a wild battle; Sol is replaying them with the balance pass. The tree style also changes at both seams, because Highmoor and Coldrun still use hedge fill. Those maps are next in the queue.

## Highmoor Town rebuild (8/10 pass)

Claude replaced the old layout (score 5.5): two stretched rock slabs, a straight paved strip, and a large empty meadow. ROM SHA-256 `f4586836b51fc2a73e2859b6d1d080da180875bc69869dce06ad14cba22a7211` is `30665a9` plus this layout. [Grid render](.local/qa/claude-highmoor/MeridianHighmoor-grid.png) · [With Copperline and Cloudstep](.local/qa/claude-highmoor/stitched-with-neighbors.png) · [mGBA sheet](.local/qa/claude-highmoor/final-sheet.png) · [Old layout](.local/qa/claude-highmoor/baseline/MeridianHighmoor.png)

| Area | Composition |
| --- | --- |
| Arrival street | The Copperline road at rows 13–15 becomes a two-row gravel street. The Clinic faces it from a forecourt, door (10, 11). The welcome sign is at (7, 12) and the clinic sign at (13, 12). |
| Central uphill turn | A native ledge (`068 07C 06A` over `078 091 07A`) with `0AF/0CF` stairs at (19–20, 11–12), as at Mt. Pyre. The stairs lead straight to the Gym door at (20, 8) on its terrace. The gym sign is at (18, 10). |
| East end | The Signal Tower, door (27, 10), and the beacon form one landmark over a forecourt. The tower sign is at (25, 11). The gate lane continues to (40, 14–15), with the Cloudstep sign at (36, 13). |
| South moor | A tarn at (13–18, 17–20) gives Finn and Wingull at (11–12, 17) a resting place. Tree pairs, a three-row native rock mound and flower beds break up the moor. The wood edge rises at both ends, with a bay in the middle. |

- **Moved cells, for Sol:**
  - Clinic warp (11, 11) → (10, 11).
  - Gym warp (20, 11) → (20, 8).
  - Tower warp (31, 10) → (27, 10).
  - Signs: (8, 13) → (7, 12), (15, 13) → (13, 12), (20, 13) → (18, 10), (28, 12) → (25, 11), and (37, 13) → (36, 13).
  - Unchanged: warp order, the gate cells, Finn, Wingull, and the (5, 14) Continue fallback.
- **Tileset rules.** Slateport tiles stay at x ≤ 34, so Cloudstep's camera shows only General tiles. Trees pair on odd columns. The single hedge column at x 0 matches Copperline's hedge edge.
- **Checks.** `validate-content.py` passed all 49 maps. The assembly scan finds no Highmoor candidates. 16 mGBA scenes were captured, including the view from Cloudstep and the tarn animation. [Frames](.local/qa/claude-highmoor/final-frames/manifest.json)
- **D-pad walk.**
  - The Clinic, Gym and Signal Tower doors work in and out.
  - The ledge end and terrace edge block.
  - Both seams cross in both directions.
  - Wingull blocks at the tarn.
  - On the `no-summit` save, the gate holds closed at (40, 14) and (40, 15).
  - [Walk script](.local/qa/claude-highmoor/walk.py) · [Walk frames](.local/qa/claude-highmoor/walk)
- **Scores.** T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 9. The map clears the 8/10 gate.
- **Not tested.** Interior dialogue and the Corwin battle (unchanged), and the gate's closed tile viewed from Cloudstep. A save with the gate closed can't reach Cloudstep.

## Highmoor Gym and Signal Tower (8/10 pass)

ROM SHA-256 `41e04df6dbe696f76c89a78eddc3c62a8c00b7fbe8e132b1c9e561d7060af679` is `431cd0b` plus these two layouts and the console tile. [Gym grid](.local/qa/claude-highmoor-interiors/MeridianHighmoorGym-grid.png) · [Tower grid](.local/qa/claude-highmoor-interiors/MeridianSignalTower-grid.png) · [mGBA walk sheet](.local/qa/claude-highmoor-interiors/walk-sheet.png) · [Old layouts](.local/qa/claude-highmoor-interiors/baseline)

| Map | Before (score) | Revision |
| --- | --- | --- |
| Highmoor Gym | 6: a flat floor with two thin rails. Statues served as the entrance pair and the levers at once. | Native Fortree Gym bushes (`209` cap, `21A` body, `211` base, with `203/205/207` floor shading) shape each deck. The east hedge sends arrivals west to the lower lever. The middle island leaves a corridor at x 8, and the route runs along its south side to the upper lever. The levers are native consoles (`004`) at (4, 14) and (16, 8). A statue pair now flanks the entrance at x 7 and 12. The gate posts, gates, Corwin, Nila, the Guide, the exit mats and the (9, 16) fallback are unchanged. |
| Signal Tower | 6.5: three loose desk pairs in an empty room. The reset cell was a desk end that turned into a green chair (`0x241`). | A Weather Institute receiver rack spans the back wall. The operator desk sits beside the reset console at (8, 5), off (`004`) until the reset and lit (`005`) afterward. The log desk is at (3–4, 4–6), with the log at (4, 6). Pell's survey table is on the east side. The door, Pell, the reset and the log keep their cells. |

- **Script change.** `MeridianSignalTower/scripts.pory` sets (8, 5) to `0x005` instead of `0x241` in both places. The old value drew a green chair over the receiver.
- **Validator catch.** The first Gym draft sealed off the east lever behind the middle island and the (7, 10) gate post. The validator failed it, and the island moved one tile east. Validation now passes all 49 maps, and the assembly scan has nothing on either map.
- **D-pad walk.** It ran on `no-summit` with both deck flags cleared on a disposable copy.
  - Both gates loaded closed (`0x20D`, blocked). Each console opened its own gate, and the east gate stayed shut until its console was used.
  - The route reached Corwin.
  - Tower: before the badge the console stays `004`. After the badge the reset lights it (`004` → `005`), and a survey save loads it lit.
  - The log desk and Pell block from their approach cells.
  - [Walk script](.local/qa/claude-highmoor-interiors/walk.py)
- **Scores.** Highmoor Gym: T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 9. Signal Tower: T 9, V 8, W 9, N 9, R —, C 9, F 9, G 9. Both clear the gate.
- **Not tested.** The Nila and Corwin battles (unchanged).

## Copperline rebuild (8/10 pass)

Claude replaced the old layout (score 6): a rectangular river closed at both ends, rock blobs and flat hedge fills. ROM SHA-256 `ac802f15e1162dd6dae7d55aec0b6f8a7463c30a01671fa3620fbef246a3349d` is `f5ac4f8` plus this layout. [Grid render](.local/qa/claude-copperline/MeridianCopperline-grid.png) · [With Copperhold and Highmoor](.local/qa/claude-copperline/stitched-with-neighbors.png) · [mGBA sheet](.local/qa/claude-copperline/final-sheet.png) · [Old layout](.local/qa/claude-copperline/baseline/MeridianCopperline.png)

| Area | Composition |
| --- | --- |
| Gorge | Native Route 120 cliffs (`075`/`073`, two wide) and water edges (`0B8`/`0BA`) run off both map edges. Below the bridge, the gorge opens into a pool through the native step pieces (`0C3 0B1 0C0` and `0C2 0B1 0C4`). A rock island (`098–0AA`, without the cave) breaks up the open water. The bridge, its landings and the gap cells at (20–21, 12–13) keep their exact words. |
| West bank | The Copperhold road at x 5–7 turns east to the landing. A ledge with stairs at (6–7, 10–11) climbs to the western bluff, where trees screen the Hard Stone at (3, 7). A riverside meadow with grass, a grass bed and a rock mound sit beside the road. The directions sign is at (4, 19). |
| East bank | From the landing, stairs at (31–32, 10–11) climb a ledge to the high side. Bram stands there at (34, 7), above the road to Highmoor at rows 8–10. The east sign is at (38, 7). Below the ledge, the lower bank holds a grass bed and Boldore's rocks. |

- **Moved cells, for Sol:**
  - Hard Stone (4, 10) → (3, 7).
  - Bram (33, 12) → (34, 7).
  - Signs: (5, 20) → (4, 19) and (34, 8) → (38, 7).
  - Unchanged: Finn, Wingull, the winch (15, 11), the bridge cells, both seams, and the (6, 24) Continue fallback.
- **Ledge bases.** Ledge bottoms use the grass base `079` over grass and `091` over the road, after the assembly scan flagged sand bases on grass. Trees close the high side at the Highmoor seam, where the validator found walkable grass against Highmoor's hedge.
- **Checks.** `validate-content.py` passed all 49 maps. The assembly scan finds no Copperline candidates. 15 mGBA scenes were captured. [Frames](.local/qa/claude-copperline/final-frames/manifest.json)
- **D-pad walk.** It ran on a disposable copy of `highmoor-survey` with flags `0x46`–`0x48` cleared.
  - The bridge loads broken.
  - The south seam crosses to Copperhold and back, and the ledge face blocks.
  - The stairs reach the bluff, and the Hard Stone pickup sets its flag.
  - Finn blocks the deck and his talk sets the brace. The winch then repairs the gap (`0x0A1` → `0x297`) and sets the rescue flag.
  - The walk crossed the bridge, climbed to the high side, crossed into Highmoor and came back. Bram blocks from the road.
  - [Walk script](.local/qa/claude-copperline/walk.py)
- **Scores.** T 9, V 8, W 9, N 9, R 9, C 9, F 9, G 9. The map clears the 8/10 gate.
- **Not tested.** Bram's battle (unchanged), wild battles, and the Hard Stone with a full Bag (unchanged script).

## Wrackyard revision (8/10 pass)

The old layout scored 6. Five stretched rock blobs and flat hedge fills surrounded the hull. ROM SHA-256 `5270e99a8f9b881713aa7f01a89a049fe5afcf808a982dbf82476f7e7ce8801c` is `7204cbf` plus this layout. [Grid render](.local/qa/claude-wrackyard/MeridianWrackyard-grid.png) · [With Wrackford and Copperhold](.local/qa/claude-wrackyard/stitched-with-neighbors.png) · [mGBA sheet](.local/qa/claude-wrackyard/final-sheet.png) · [Old layout](.local/qa/claude-wrackyard/baseline/MeridianWrackyard.png)

- **Kept word for word:** the hull on Lift No. 2, the lift girders, the plaque at (16, 8) and the Soft Sand pad at (5, 10). The pad now extends one column west, and tree masses replace the rock band behind it.
- **Scrap lot.** A paved lot south of the road, on Stern's Shipyard floor (`229`), holds stacks of salvaged steel (`21F`/`227`/`22F`) at several heights. Grass beds on both sides keep the Ground-type habitat.
- **Around the lot.** North of the road, a single native rock outcrop and a grass bed replace two blobs, with Dax at (19, 8). The west lawn has a grass bed and tree pairs. The directions sign moved from (9, 19) to (10, 18).
- **Mack's lane.** It is unchanged: (36, 8–10) is the only way east, with trees north of the lane and a short verge at (34–37, 11) beside Mack.
- **Tileset rules.** No Facility tile lies within the Copperhold camera (x ≥ 32) or the Wrackford camera (rows ≥ 17, x ≤ 12).
- **Validator catch.** It flagged walkable verge at (39, 11) against Copperhold's blocked edge, so the verge now stops at x 37. Validation passes all 49 maps, including Sol's no-bypass rule for Mack. The assembly scan finds no Wrackyard candidates.
- **D-pad walk.** It ran on a disposable copy of `badge5/renn-won`.
  - The south seam crosses to Wrackford and back.
  - The hull base blocks, the Soft Sand pickup works, and Dax blocks from the road.
  - Stepping right into (36, 9) let Mack spot the player, walk up, and start his battle.
  - On the Summit Badge save, with Mack gone home, the east seam crosses to Copperhold and back.
  - [Walk script](.local/qa/claude-wrackyard/walk.py)
- **Scores.** T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 8. The map clears the 8/10 gate. G stays at 8 because the hull uses the Shipyard's indoor vessel assembly outdoors.
- **Not tested.** Mack's and Dax's battles to completion (Sol's logs cover Mack), and wild battles.

## Coldrun Village revision (8/10 pass)

The old layout scored 7. Flat hedge forest ran straight against the white court, two rock blobs sat on the west lawn, and nothing framed the court as high ground. ROM SHA-256 `2dc12dcec4c6ae195bdfd06c9db4025c109b9c4baf6efa334a6809cddacbaf41` is `e9eb33e` plus this layout. [Grid render](.local/qa/claude-coldrun/MeridianColdrun-grid.png) · [With Cloudstep](.local/qa/claude-coldrun/stitched-with-cloudstep.png) · [mGBA sheet](.local/qa/claude-coldrun/final-sheet.png) · [Old layout](.local/qa/claude-coldrun/baseline/MeridianColdrun.png)

- **Snowy rim.** The court sits under a band of textured snowy crag (rows 0–3), the Sootopolis rim treatment used on Cloudstep. A ridge rim runs along row 4, down x 12 above the clinic trees, and down x 37 on the east. Native tree masses stand beyond the east rim, so the off-map forest reads as a treeline.
- **Green side.** The west lawn, the arrival lane and the south wood use native tree masses that match Cloudstep's across the seam. Tree groups and flower beds replace the two rock blobs.
- **Unchanged:** all buildings, the three doors, the reservoir and its fence, the closed pass fence at (34–36, 14) with its approach (35, 15) and sign, Finn, the Tender, all signs, the seam and the (5, 18) Continue fallback. Old row-4 court cells are now rim, and a save made there recovers at the fallback.
- **Validator catch.** The first draft left a two-cell spur at (4–5, 22), now closed with trees. Validation passes all 49 maps, and the assembly scan finds no Coldrun candidates.
- **D-pad walk.** It ran on a disposable copy of `highmoor-survey`.
  - The seam crosses to Cloudstep and back.
  - The Clinic, Icehouse and Gym doors work in and out.
  - The north rim (14, 4), the west rim (12, 5) and the east rim (37, 15) block.
  - The pass fence holds from (35, 15).
  - [Walk script](.local/qa/claude-coldrun/walk.py)
- **Scores.** T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 8. The map clears the 8/10 gate. G stays at 8 because the clinic path still meets the white court directly at (12–13, 13–17), which has no native transition piece.
- **Not tested.** The Tender and Finn dialogue (unchanged).

## Coldrun Icehouse and Coldrun Gym (8/10 pass)

ROM SHA-256 `dd15676fdc1726c3dd03533ffca9e5e2b5218948d065ad0c963d5a65774dc309` is `07df534` plus these two layouts. [Icehouse grid](.local/qa/claude-coldrun-interiors/MeridianColdrunIcehouse-grid.png) · [Gym grid](.local/qa/claude-coldrun-interiors/MeridianColdrunGym-grid.png) · [mGBA sheet](.local/qa/claude-coldrun-interiors/final-sheet.png) · [Old layouts](.local/qa/claude-coldrun-interiors/baseline)

| Map | Before (score) | Revision |
| --- | --- | --- |
| Coldrun Icehouse | 7: the safety chart was a wooden signpost on grass, and the lower floor was a bare field. | The chart at (6, 15) now hangs on the native metal board (`003`). Rows of cut ice blocks (`277/287/27F`, the Shoal Cave ice ledge, with floor shadow) line the lower floor at (15–18, 16) and (3–5, 17), away from the exit, Mina and both slide approaches. The slides, boulder, shelf, exit and landing are unchanged. |
| Coldrun Gym | 7.5: the entrance had no statues, and wall jogs at (3, 10–11) and (17, 10–11) ended abruptly. | A native Sootopolis Gym statue pair (`217/21F/257` with `24F/25F` shadows) now flanks the walkway at x 8 and 12. The ledges run straight to the side walls. The bridge, both controls, Petra, Skye, the Guide, the mats and the (10, 16) fallback are unchanged. |

- **Validator catches.**
  - A first statue placement at x 14 sealed a 12-tile corner behind the east fountain.
  - Opening (3, 11) made a dead-end strip.
  - Both are fixed. Validation passes all 49 maps, and the assembly scan has nothing on either map.
- **A dais that was removed.** I tried the native Sootopolis leader dais under Petra and took it out. Its pieces use the covered layer, which would draw over the leader.
- **D-pad walk.** The Icehouse ran on a disposable copy of `no-summit` with Never-Melt Ice restored, the Gym on `glacier-badge`.
  - Mina and the chart board block.
  - The real ice slide from (14, 12) stops at (14, 5) below the shelf and slides back to (14, 12). The boulder lane from (12, 12) stops at (12, 8).
  - The exit arrow warp returns to Coldrun.
  - In the Gym, the entrance statue blocks, and the route reaches Petra.
  - The walker flees any wild Icehouse battle that triggers.
  - [Walk script](.local/qa/claude-coldrun-interiors/walk.py)
- **Petra's sprite (fixed after this review).** Petra's object never drew. This build compiles every graphic after `OBJ_EVENT_GFX_RED_NORMAL` only under `#if IS_FRLG`, and `COOLTRAINER_F` falls in that range. A scan found three more invisible characters, Luce, Nila and Leda. See [Invisible FRLG-only characters](#invisible-frlg-only-characters).
- **Scores.**
  - Icehouse: T 9, V 8, W 9, N 9, R 9, C 9, F 9, G 9.
  - Gym: T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 9, with F raised to 9 once Petra draws.
  - Both clear the 8/10 gate.
- **Not tested.** The Gym intake states, which are unchanged and covered by the validator, and the Petra and Skye battles.

## Invisible FRLG-only characters

Four Gym characters never drew in mGBA. The engine flagged each one off-screen even beside the player, but they still blocked movement and could be talked to. The cause is in the pinned expansion: `object_event_graphics.h` compiles every graphic after `OBJ_EVENT_GFX_RED_NORMAL` only under `#if IS_FRLG`, so those IDs have no image in an Emerald build. The Kiln Road worker problem recorded earlier has the same cause. ROM SHA-256 `db60f75392f3791f8c77c58001a438c67810a517543042399c46b1b8e1af81c9`. [mGBA check](.local/qa/claude-sprite-fix/sheet.png) · [Check script](.local/qa/claude-sprite-fix/check.py)

| Character | Cell | Before | After |
| --- | --- | --- | --- |
| Petra, Coldrun Gym | (10, 4) | `COOLTRAINER_F` | `WOMAN_5`, Emerald's female Cooltrainer (Brooke, Cristin) |
| Luce, Copperhold Gym | (13, 10) | `COOLTRAINER_F` | `WOMAN_5` |
| Nila, Highmoor Gym | (4, 8) | `COOLTRAINER_F` | `WOMAN_5` |
| Leda, Wrackford Gym | (12, 12) | `SWIMMER_F_LAND` | `BEAUTY`. Emerald's Swimmer sprite is a swimmer in the water, and Leda stands on the Gym floor. |

- In mGBA on `glacier-badge`, all four now load with the off-screen flag clear and draw on screen.
- `validate-content.py` now rejects any Meridian object that uses an FRLG-only graphic. It derives the range from `event_objects.h`.
- Only the overworld sprites changed. Battle classes, scripts, positions and flags are untouched. The battles were not replayed.

## Copperhold City and Copperhold Gym (8/10 pass)

ROM SHA-256 `ae3877fcfa91615601bca83de352904edd031f9662826e017e4f71eee56cfdab` is `f45cb7f` plus these two layouts. [Town grid](.local/qa/claude-copperhold/MeridianCopperhold-grid.png) · [Gym grid](.local/qa/claude-copperhold/MeridianCopperholdGym-grid.png) · [mGBA sheet](.local/qa/claude-copperhold/final-sheet.png) · [Old layouts](.local/qa/claude-copperhold/baseline)

| Map | Before (score) | Revision |
| --- | --- | --- |
| Copperhold City | about 7.5: flat hedge forest wrapped the town, and the upper lawn's trees sat off the grid. | Native tree masses replace the hedge fill. The upper lawn has even-aligned tree pairs at x 12, 16 and 24 beside the tram track, and the south lawn and relay yard have tidied edges. A one-column hedgerow stays on purpose at x 28 beside the Copperline road, because it closes the scripted north fence. The terrace, tram, relays, all doors, both seams and the (4, 22) fallback are unchanged. |
| Copperhold Gym | 7: open upper and lower floors with nothing between the beam row and the walls. | Free-standing Mauville Gym pylons now frame the approach to Halda at x 4 and 13, rows 5–6. A second pair stands on the lower floor at x 5 and 12, rows 10–11, clear of the switch, Luce and the Guide. The beam bay, switch, mats and (8, 14) fallback are unchanged. |

- **Validator catches.** Each was found by the validator and fixed:
  - Opening the lawn edge at x 6 let players walk around the west end of the terrace and skip the tram.
  - A roadside shoulder at x 28 walked around the north fence.
  - A grass row above the relay yard made a four-tile spur.
  - Validation now passes all 49 maps. The scan's one Copperhold advisory is that hedgerow, which is intentional.
- **D-pad walk.** It ran on disposable copies of `highmoor-survey`.
  - The west seam crosses to Wrackyard and back. The Clinic door works.
  - The west terrace end holds at (6, 15).
  - The lower tram door carries the player to the upper halt at (20, 8). The Gym door works.
  - The north road reaches Copperline and back.
  - In the Gym, Halda and Luce both draw. The upper pylon blocks, and the floor switch is reachable.
  - [Walk script](.local/qa/claude-copperhold/walk.py)
- **Scores.** Copperhold City: T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 9. Copperhold Gym: T 9, V 8, W 9, N 9, R 8, C 9, F 9, G 9. Both clear the 8/10 gate.
- **Not tested.** The relay resets and the beam toggle (unchanged, covered by the validator), and the Halda and Luce battles.

## Gameplay cells to preserve in the 8/10 pass

Sol listed these cells for the blocking [8/10 pass](docs/ROADMAP.md#badges-58-and-the-league-approach). Before a layout change touches any of them, send Sol the old and new coordinates, so it can update the scripts, the validator, and the Continue fallbacks. Coordinates are (x, y).

| Map | Cells and states to keep working |
| --- | --- |
| Copperline | Bridge at (20–21, 12–13) at elevation 4, with paired landings. Finn, the winch, and Hard Stone stay reachable before the rescue. |
| Highmoor Town | Cloudstep gate lanes at (40, 14–15). The Clinic, Gym, and Tower entrances. |
| Highmoor Gym | West deck (5–6, 11) and east deck (13–14, 6). The levers open them in order. |
| Signal Tower | Receiver at (8, 5). Clear approaches to the reset, the log, and Pell. |
| Wrackyard | Both route seams stay walkable. Soft Sand and Dax stay reachable before Mack. Mack at (36, 11) sees the full eastern road at (36, 8–10). |
| Cloudstep Path | Both route seams stay walkable. Runa and the shelter stay reachable. Tess at (14, 15) covers the approach to the west stairs at (14, 14). |
| Coldrun Village | Cloudstep seam at (0, 18–19). Clinic (9, 15), Icehouse (18, 8), Gym (29, 11). The signed pass stays closed across (34–36, 14), with the approach at (35, 15) walkable. |
| Coldrun Icehouse | Exit (10, 18) and landing (10, 17). Mina's log at (7, 14). The slide from (12, 12) to (12, 8) stops at the boulder at (12, 7). The slide from (14, 12) to (14, 5) reaches Never-Melt Ice at (14, 4). Both slides have a return path. |
| Copperhold City | Scripted north fence at (29–31, 7). Relays at (9, 19), (23, 17), and (29, 20). Tram doors at (20, 17) and (20, 7), with landings at (20, 18) and (20, 8). Clinic (11, 18) and Gym (15, 7). |
| Copperhold Gym | Beam bay (8–9, 7–8), switch and indicator at (8, 11), Halda (8, 4), exit mats (8–9, 16). The switch stays accessible while the beam blocks Halda. |
| Coldrun Gym | Winter bridge (10–11, 8–9), summer control (5, 13), winter control (15, 13), Petra (10, 4), exit mats (10–11, 17). The bridge stays walkable in the base layout, so a save made with it open can Continue on it. |
| Tidepool Cave | Saltbloom exit (14, 20), Tidetop ladder (28, 2), ledger (27, 2), cache (7, 5). Before Badge 1 the warden blocks passage at (24, 4). Afterward the warden stands at (25, 6). |

Continue fallback cells must stay walkable: Coldrun Village (5, 18), Coldrun Icehouse (10, 17), Copperhold City (4, 22), Copperhold Gym (8, 14), Coldrun Gym (10, 16), and Tidepool Cave (14, 19). They're registered in `patches/meridian.patch`.


## Wrackford Port and Dry Dock (8/10 pass)

Claude reviewed both maps on 2026-11-19 against Slateport's harbor in the pinned engine. Neither had a score before. Both now pass. Victor rejected the first draft because its piers used Gym-roof tiles, its bollards and boats were scattered, and both warehouses were broken. The second draft fixed all of that.

**Wrackford Port.** The 9-row harbor was open water behind a straight quay. It now has two stone finger piers in the quay's own wall family (`234`/`23C` walls, `2FE`/`25D`/`2FF` tips, `188`/`190`/`189`/`198` water shadows), as at Dry Dock's berth three. There is a fishing pier at (9–12, 18–22) below the clinic and a cargo pier at (27–30, 18–24) below the loading yard. One sailboat is moored off each pier, with a mooring post on each deck at (11, 21) and (29, 23). A crate stack waits at the head of the fishing pier. Crates in the loading yard replace a stray rug piece inside the paved border. The warehouse roof had a forest tile in place of its top-right corner at (32, 6), now restored. The piers give the salvager's Super Rod (Sol, `8b8dc1a`) a place to fish.

**Dry Dock.** The warehouse base at (10–11, 10) was covered by orange rugs, and pots sat on the rugs. The "hoist" was a pot, a machinery fragment and half a market tent. The yard is now one paved rectangle (8–19, 11–14) with two crate stacks and two barrels. The rowboat on trestles is Slateport's native `220–222` over `228–22A`, on grass at (20–22, 12–13). Both quay signs use the paved native sign `0x003` instead of the grass-backed `0x01B`. A rug fragment on berth three, a shadow hook under the berth tip, and a paving stub at (23–25, 14) were removed.

No event, warp, seam, sign coordinate or fallback moved. The validator passed with no advisories for either map. mGBA ROM SHA-256 `79dbf64345547b771ee1a59bd504b1fb42770b7334357033c46cb013c1032f03`, built from `db7a61c` with these layouts. A D-pad walk on a disposable Summit Badge save covered both Foghorn and Dry Dock seams in both directions, both piers to their tips (with tip walls and posts blocking), the clinic and Gym doors both ways, the north road to Wrackyard, both yards, berth three, and both Continue fallbacks. [Walk log](.local/qa/claude-gate/walk/wrackford.log) · [Frames](.local/qa/claude-gate/wrackford-frames.png) · [Stitched layouts](.local/qa/claude-gate/wrackford-drydock-v2.png)

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Wrackford Port | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |
| Dry Dock | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |

**Pier fishing fix.** Sol found that a Super Rod cast facing south from each pier deck was rejected, because the tip curb (`0x25D`, behavior `0x00`) sat between the deck and the water. Each tip's two middle curb cells, at (10–11, 22) and (28–29, 24), are now walkable elevation-3 deck. A player standing on the curb faces open ocean water (`0x189`, behavior `0x15`). The pier keeps its look. On ROM `664a0e8273b7741b0d0f330f05aa9dd06888f6d4a9167bf9118e10deda25589a` (HEAD `ab649a3` plus this change), Sol's Super Rod harness started a wild battle facing south from (10, 22) and (28, 24), and still did at the Wrackford quay (2, 17) and the Bellmouth quay. [Log](.local/qa/claude-gate/fish/fish.log) · [Frames](.local/qa/claude-gate/pier-fishing.png)

**Remaining.** Sol added locked-door notices to both warehouses in `91995e3`. Both warehouses show a door with no warp, at Wrackford (30, 9) and Dry Dock (12, 10). Sol should add a locked-door message, or an interior when the Badge 5–6 stretch is built. Wrackford's north lawn is still plain. It's scheduled for the Badge 5–6 expansion slice.

### Other unscored maps reviewed in this pass

| Map | T | V | W | N | R | C | F | G | Note |
| --- | -: | -: | -: | -: | -: | -: | -: | -: | --- |
| Bellmouth, Wrackford, Copperhold, Highmoor and Coldrun clinics | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 | Same native Center interior as Cinder Clinic |
| Brine House, Crew House | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 | Complete native house furniture |
| Wrackford Gym | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 8 | Gangway and basin read clearly. Juniors come with the Badge 5–6 slice. |
| Reedbud Field House | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 | Rebuilt in this pass. See below. |
| Kiln Road, Bellmouth City, Shipping Records, Bellmouth Gym, Foghorn Walk | — | — | — | — | — | — | — | — | Rebuilt in the pilot stretch, so they're scored after that rebuild |

### Reedbud Field House rebuild

The back wall's lower row was a strip of bookshelf-top tiles (`0x210`), so white boxes ran along the wall. Both shelves lacked their tops and cut off the cabinet below. The room now uses the native assemblies from Birch's lab. Two complete shelves stand against the wall, each with its cabinet and floor shadow. A PC desk and Wren's book desk sit against the wall, with the notice board between them at (5, 1). A trail-supply shelf replaces the second tea table, to match Wren's handout. Wren (7, 3), the notice and its reading cell (5, 2), and the door mats are unchanged.

mGBA ROM SHA-256 `a9184b2b90acb2075b2d3e9168fbc1185509b9a25f972810a479f5705197b052` (`db7a61c` plus this pass's layouts). A D-pad walk reached Wren from (7, 4), read the notice from (5, 2), confirmed the shelves block, and used the door in both directions. [Walk log](.local/qa/claude-gate/walk/fieldhouse.log) · [Frames](.local/qa/claude-gate/fieldhouse-frames.png) · [Notice](.local/qa/claude-gate/walk/f3-notice-read.png)

## Tidepool Cave second tide pool (8/10 pass)

Environment was the one category below 8 (7). The cave was named for tide pools but had one small pool and a wide, uniform south chamber. Shoal Cave in the pinned engine builds its pools from the same rim, bank and lip pieces. A second pool now fills the south chamber's west lobe at (5–10, 15–18). It's copied word-for-word from the existing pool's family (`21B`/`2B4`/`21C` rim, `27C`/`27A` and `2A5`/`2A3` banks, `293` shadow water, `209`/`26E` lip), and its banks sit against the cave wall. The two pools now step down the cave as one tidal series. Every water cell in both pools is now surfable water (collision 0, elevation 1). Before this pass, only five of the old pool's cells were. The dark outer void stays, as recorded in the full tile audit.

The south chamber's west lobe was a side pocket with no event, so travel between the chambers now uses the east passage at (18–23, 14). The exit, the fallback at (14, 19), the ladder, ledger, cache, warden cells, and both trainers and their sight lines are unchanged. The validator passed with no new advisories. mGBA ROM SHA-256 `9b0e57a0430ab2bf562a822409c485014fa25f02d5a92f59e162802042896e60` (HEAD `bc4c7e2` plus this layout). The D-pad walk covered the exit to Saltbloom, the fallback cell, the east passage to the north chamber, the existing rim blocking at (17, 10), and both sides of the new pool's rim and lip. The new pool animates in step with the original. [Walk log](.local/qa/claude-gate/walk/tidecave.log) · [Frames](.local/qa/claude-gate/tidecave-frames.png)

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Tidepool Cave | 9 | 8 | 9 | 8 | 9 | 9 | 9 | 8 |

## Bellmouth City hub (pilot, first review)

Victor approved the 60 × 44 zoning on 2026-11-19. Claude composed the layout from native Slateport and General assemblies. Sol wired it in `060e320`.
- **Harbor:** stone quay, ferry and fishing piers with fishable tips, a breakwater with the fog-bell beacon, and the maritime museum on Slateport's own harbor platform. The platform carries the museum roof's only top edge, so the museum stands on it.
- **Streets:** Harbor Street and Kiln Avenue, with a central plaza holding the bell pavilion and two gardens.
- **Buildings:** a market with two stalls that have vendor cells, the ferry office, Pell's shipping office, a department store, the Sluice field office facing the shipping office across Harbor Street, and Orrin's Gym on its own lane. A residential row holds the clinic, the Name Rater and four houses, and there's a park.

Two fixes since the handoff:
- **Gate bypass:** a grass row at (57–59, 23) let players walk around the crate gate. Sol's validator caught it. It's now forest.
- **Platform pocket:** the museum sign at (31, 7) cut off five cells of the platform ring. The sign moved to (33, 9), beside the stairs.

The validator's only note is the temporary Kiln Road seam at (31, 43), which Clayturn Town replaces.

mGBA ROM SHA-256 `4311306064efdf54a5937a9dcbf44a1354d610e6a9a60755ded09b90c3ceb4ec` (`060e320` plus the sign fix). The review covered 15 native frames across every district and both harbor edges, under fog. A D-pad walk reached the platform's west corner, both pier tips, and the beacon lookout read from (49, 7), and went east through the open gate into Foghorn Walk. Sol's walks covered the three existing doors, both seams, all four badge/lead gate states, the closed bypass, the fallback, and the Good Rod. [Frames](.local/qa/claude-gate/bellmouth-frames.png) · [Walk log](.local/qa/claude-gate/walk/bellmouth.log)

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Bellmouth City | 9 | 9 | 9 | 9 | 8 | 9 | 7 | 9 |

Function stays at 7 until the eight new doors have interiors and warps: department store, museum, field office, ferry office, Name Rater and Houses A–D. Each resident's dialogue branches haven't been played through yet.

## Pilot stretch review: Kiln Road to Wrackford (2026-11-20)

Claude reviewed the pilot stretch from Cinder Quay through Kiln Road, Clayturn Town, Bellmouth City and its interiors, and Foghorn Walk to the Wrackford seam. The review used native renders with 2× coordinate grids, the assembly scanner, the 65-map validator, and four mGBA passes on candidate ROM SHA-256 `91787ac10d48f10502bea6c5d6c7652f66d3cbd4caf9b87e66d0a7ba38d0136f`. That ROM is HEAD `aff553f` plus the fixes below.
- **Terra walks:** three Terra walkers (gpt-6.1-terra, high effort) ran D-pad walks. Their evidence is in `.local/qa/terra-pilot-{A,B,C}/`.
- **Claude's frames:** Claude captured the coastal corners and seam frames in `.local/qa/claude-gate/pilot/corners.png`.
- **Sol's checks:** Sol checked balance and older saves on ROM `7d13ef69…` (`docs/pilot/README.md`).

**Fixes in this pass:**
- **Ivo's sight line:** Kiln Road's only natural choke is the two-tile rock cut, so Ivo moved to its north mouth at (15, 3). He is now unavoidable from both directions (`56b29df`). Alba on Foghorn Walk is now optional, because the clifftop field is open from rows 5 to 21.
- **Foghorn Walk west sign:** the sign tile had been cut into a tree trunk at (3, 12). The tree is restored, and the sign now stands on the grass at (6, 12) (`4a52bab`).
- **Forest tips:** missing forest tips added at Kiln Road (22, 27) (`4a52bab`) and Bellmouth (28, 39) (`e0027ec`). The assembly scan is now clean on every pilot map.

**Exercised in mGBA:**
- **Seams:** all six pilot seams in both directions: Cinder Quay–Kiln Road, Kiln Road–Clayturn, Clayturn–Bellmouth, Bellmouth–Foghorn Walk, and Foghorn Walk–Wrackford.
- **Routes:** Kiln Road walked end to end in both directions. Foghorn Walk walked end to end in both directions, plus both beach branches out and back.
- **Trainers:** every trainer's sight line triggered. Ivo was tested from x 16 and 17, approaching from both north and south, and a collision search found no bypass. Sol won all nine optional battles and confirmed that their flags survive Save and Continue.
- **Doors:** all 13 Bellmouth doors and all 4 Clayturn doors, in and out. The store and field-office stairs both ways. The field office path to the vault and back, before and after its scene.
- **Interactions:** the Magnet pickup and its persistence, the Horn, every route and town sign, the cart scale, the lookout and its return path, and both pier tips.
- **Saves:** Save and Continue on every pilot map. Older saves loaded on the lengthened routes: obstructed positions fall back to (10, 52) and (4, 13).

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Kiln Road | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |
| Clayturn Town | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Clayturn interiors (Osa, Yard, East, Drivers' Rest) | 9 | 8 | 9 | 9 | — | 9 | 9 | 8 |
| Bellmouth City | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |
| Bellmouth Store 1F/2F, Ferry, Name Rater, Houses A–D | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Bellmouth Museum | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |
| Sluice field office 1F/2F | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |
| Foghorn Walk | 9 | 8 | 9 | 8 | 9 | 9 | 9 | 8 |
| Bellmouth Gym | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |

**Verdict:** every pilot map, including Bellmouth Gym, reaches at least 8 in every category.

**Bellmouth Gym:** scored on Sol's ROM `9fcfa6dd2d20c062526736ada880dfb5c40640c7542f1dca52139df2c7ec6fd4` (`6979cc8`).
- **Juniors:** Rue (4, 5) and Nico (11, 6) join Mara, for three juniors.
- **Sight lines:** in mGBA, walking up column 7 from (7, 9), Rue spots the player at (7, 5). Walking up column 8, Nico spots the player at (8, 6). Both intro lines read cleanly.
- **Bypasses:** Sol reached Orrin along each wall without triggering either junior. That's intended: like most Gen 3 Gym juniors, they're skippable.
- **Wall ends:** the darker end piece at (0, 2) is Petalburg Gym's native `0x212`, placed the same way in Emerald.
- **V and R at 8:** the compact 16 × 16 hall leaves the upper floor mostly open beyond the mat.
- **Frames:** `.local/qa/claude-gate/pilot/gym-frames.png`.

**Why scores sit at 8:**
- **Kiln Road T and V:** the north half's round-tree border meets the older hedge fill abruptly at rows 27–28. The quarry reads as three rock mounds on open grass, with wide empty grass from (11–23, 12–17).
- **Foghorn Walk V and N:** the field from row 5 to row 21 is one wide open space with repeated mounds and grass patches. The road is readable, but the field has no natural channel.
- **Clayturn interiors G:** three of the four cottages reuse Bellmouth house layouts.
- **Bellmouth and Museum F:** the museum's two door cells share one warp pair. Entering from (36, 8) returns the player to (35, 8). Fixed by Sol in `5eee882`. Claude re-walked both cells in mGBA on ROM `e9d0bbbb865b0045a39bc3059b0df845c9cc6fb25a1592e57104b96034660789`. (35, 8) returns to (35, 8) and (36, 8) returns to (36, 8), so both F scores rose from 8 to 9.

**Not exercised:**
- every alternate path around the optional trainers;
- multi-page text from every resident;
- the field-office Sluice battles in the walker run;
- tile-by-tile frames of upper-floor furniture, which were checked in native renders only;
- an uninterrupted Cinder Quay–Wrackford walk in one session. The stretch was walked in seam-linked segments.

## Lantern Town and Route 1 (Badges 1–3 stretch, first slice, 2026-11-20)

Claude composed both layouts ([handoff](docs/lantern/LAYOUT.md)). Sol wired them in `3f5ed61` and `324910c`. Claude closed Lantern's east edge at row 10 in `c692b33`. The review used ROM SHA-256 `e8c0193d23b4fc5b0089c6a71f80d068455284c81ee41e034791ea51a335588d`.

**Claude's mGBA walk** (fixtures had migration flag `0x1E1` set; log in `.local/qa/claude-gate/walk/r1.log`, frames in `.local/qa/claude-gate/lantern/walk-sheet.png`):
- **Main road:** walked with D-pad input from Route 1 (1, 13) along the road through the bend at x 32–33, into Lantern Town at (0, 8), along its street, and into Route 2 at (0, 8).
- **Seams:** Lantern's beach to Route 1 (55, 18), and Route 1's west edge into Seabell (31, 13).
- **Ledge:** hopping from (40, 10) lands south of the ledge, and walking north from (40, 12) is blocked.
- **Center:** entering at (14, 6) goes into the Center interior, and leaving returns to (14, 7).
- **Frames:** the north nook, spur, cove, south field, junction, lamp, jetty and green. Fisher Bram's sight line triggered from the cove fixture.

**Sol's checks** (`.local/qa/route1-wiring-sol/`, `.local/qa/lantern-wiring-sol/`):
- every seam in both directions;
- all doors and exit mats;
- both new trainers, with their flags preserved;
- the Old Rod gift, its full-Bag retry and the legacy Seabell claim, plus real fishing;
- legacy saves migrating to (24, 12), the whiteout exit into Lantern, and the validator on all 69 maps.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Route 1 | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Lantern Town | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Lantern houses (west, east, survey) | 9 | 8 | 9 | 9 | — | 9 | 9 | 8 |

**Why some scores sit at 8:**
- **Route 1 V:** the east half's road runs straight for 24 tiles between a uniform tree wall and the ledge.
- **Lantern Town V:** the signal lamp reuses Seabell's beacon assembly, and the strip north of the houses is plain grass.
- **Lantern Town R:** the rewards are the Old Rod and the lamp interaction.
- **Lantern houses G:** they share the GenericBuilding furniture set used by the other houses.

**Not exercised by Claude:** the full opening through the first Gym on this build. Sol didn't play it either.

## Route 2 / LANTERN BRIDGE expansion (2026-11-20)

Claude composed the 66 × 30 layout ([handoff](docs/lantern/LAYOUT.md#route-2--lantern-bridge-66--30)). Sol wired it in `2f1e0ad`, and the layout binary matches the handoff. One placement correction: the sandbar Fisher Walt moved from my handed-off cell (42, 5), which is water in-game, to (42, 6). That was Claude's error.

**Claude's mGBA walk** on ROM SHA-256 `6f15ae7c338a490357a1c85f51cc8fe5390cb516ab588f84bf54305eb97e1bb2`. Fixtures had flags `0x1E1` and `0x1E2` set. Log in `.local/qa/claude-gate/walk/r2.log`, frames in `.local/qa/claude-gate/lantern/r2-walk-sheet.png`.
- **Through walk:** D-pad input, re-planned on the real collision each step. It went from Lantern Town (29, 8) across the seam into Route 2 (0, 8), through the west section, over both bridges and the sandbar, and out at (65, 16) into Saltbloom (1, 16).
- **Return seams:** Saltbloom → Route 2 (65, 16), and Route 2 → Lantern (31, 8).
- **Frames:** the marsh, inlet head, berry plot (both trees drawn), sandbar Fisher, west bridge, east gauge and east road. Rill's sight line at the inlet head triggered a real battle.

Sol also verified:
- all five battles and their flags;
- both shifted gauges and signs, and Nora's report;
- an Old Rod encounter at the inlet;
- the Oran and Cheri harvest and replant;
- older saves at both seams and both gauges shifting once, plus normal and pending Continue;
- the 69-map validator.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Route 2 / LANTERN BRIDGE | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |

**Why V is 8:** the old route's interior hedge columns east of the bridges still read as filler walls.

**Not exercised:** the fresh opening through Gemma on the longer route. Sol's baseline run (`88b4e8e`) used the old Route 2.

## Saltbloom Gym juniors and dais (2026-11-20)

**Layout:** Claude restored Rustboro Gym's native five-tile dais under Gemma in `d294c01`, replacing a stretched nine-tile version. In `5b07cc3` the unreachable floor behind the left cap became solid.

**Juniors:** Sol added Ellis and Nava in `3a39647`. Ellis moved from my handoff cell (5, 4) to (5, 5): the restored dais cap closed row 3, so the east bypass had to run along row 4. Sol caught this in mGBA.

**Claude's mGBA walk** on ROM SHA-256 `34e6cd7e93de83bbc92d71f7594d279e9085a1a97a2183617c94189dd399ed58` (log `.local/qa/claude-gate/walk/sgym.log`, frames `.local/qa/claude-gate/lantern/sgym-sheet.png`):
- Stepping from (9, 6) to (9, 5) triggers Ellis, who walks over to the player.
- Stepping from (13, 9) to (13, 8) triggers Nava.
- From the east corridor, up to row 4, west along row 4 and up to (7, 3) in front of Gemma: no trigger.

**Sol's pacing:** with both juniors, Shellos arrives at Lv. 10. Gemma still took one loss and a cave catch to beat.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Saltbloom Gym | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |

**Tile-pair audit:** an OpenCode audit of tile pairs across all 69 maps (`.local/qa/oc-native-pairs/`) was too noisy to use. Several Gym tilesets have only one native reference map, so most flags were ordinary floor and wall fills.

Claude's narrower filter looked for secondary tiles that never touch a copy of themselves in Emerald but do in Meridian (script: the inline check recorded in this session; renders in `.local/qa/claude-gate/audit/`). Its hits were checked by eye:
- **The dais:** the only defect confirmed so far, and fixed above.
- **Reedbud Gym's floor and railings, and the Lab's `0x210` wall band:** these render as intended.
- **Copperhold, Cinder, Highmoor and Bellmouth Gym hits:** queued for the final polish pass.

## Reedbud and Cinder Gym juniors (2026-11-20)

Claude placed the juniors, and Sol wired them in `4c78e6f`. Neither layout changed. Each Gym now has three juniors:
- **Reedbud:** Taiga, plus Sorrel at (6, 5) and Mallow at (11, 14).
- **Cinder:** Kit, plus Pyra at (12, 8) and Clay at (12, 5).

**Claude's mGBA walk** on ROM SHA-256 `72fb94f3554f9788c5d9f42770835611d51ef6b96ef4c4d4ba636039841a6615` (log `.local/qa/claude-gate/walk/rcgym.log`, frames `.local/qa/claude-gate/lantern/rcgym-sheet.png`). Each junior approached and opened its intro:
- Mallow, on stepping onto (9, 14);
- Sorrel, from (11, 6) to (11, 5);
- Pyra, from (8, 9) to (8, 8);
- Clay, on stepping onto (9, 5).

**Sol's checks:**
- every junior can be bypassed (Reedbud x 8 and x 16, Cinder x 7 and x 8);
- Pyra stays idle while both shutters are shut;
- flags and repeat dialogue survive Continue;
- older saves standing on the new NPC cells can move away;
- the 69-map validator passes.

Pyra is avoidable through x 7 in the middle hall, so all three juniors in each Gym are optional, as in most Gen 3 Gyms.

**Scores:** unchanged from the [evidence-based ratings](#evidence-based-ratings), because the layouts are unchanged:
- Reedbud Gym: T9 V8 W9 N9 R9 C9 F9 G8.
- Cinder Gym: T8 V8 W9 N9 R9 C9 F9 G8.

The new junior placements meet the Badge 2 and Badge 3 targets.

## Shipping Records and the 8/10 gate (2026-11-20)

Pell's shipping office (`MeridianBellmouthOffice`) was the last map without a score. The [Badge 6–8 pass](#other-unscored-maps-reviewed-in-this-pass) deferred it to the pilot review, and the pilot table left it out. The Tidepool Cave row in the [evidence-based ratings](#evidence-based-ratings) also still showed the old Environment 7. It now matches the [second tide pool review](#tidepool-cave-second-tide-pool-810-pass).

**Before:** the room used native Lab shelves and desks, but its right half and lower floor were empty, and nothing in it said "shipping". The validator found no other issues.

**Fix (layout only):**
- **Records desk:** the Lab's free-standing book desk (`20C`/`20D`/`24B` over `222`/`222`/`223`) now stands at (6–8, 2–3), between the two shelf pairs.
- **Archive stack:** the Field House's crate-topped shelves (`224`/`225`/`236`/`237`, `22C`/`22D`, `234`/`235`) now fill (9–12, 6–8). Every cell keeps its source's collision and elevation.
- **Plants:** one plant moved from (5, 3) to (5, 2). That closes the floor pocket the validator flagged once the desk went in. The other moved from (10, 7) to (12, 4).

Pell (8, 4), the records sign (6, 5), both door mats and Bellmouth's door are unchanged. No events, warps or seams moved.

**Claude's mGBA walk** on ROM SHA-256 `f100bb4ff199dc6646d41c74ca1ce214e4ffacb1e1b6cd7e1a846a0a566649dc` (`078a7a8` plus this layout). The fixture was a Badge 8 save with Pell's record already read. Log in `.local/qa/claude-gate/walk/office.log`, frames in `.local/qa/claude-gate/office-review/walk-sheet.png`, and the before/after render in `.local/qa/claude-gate/office-review/before-after.png`.
- **Door:** entered from Bellmouth (34, 20) and arrived at (7, 10). Left from the (7, 10) mat back to (34, 20).
- **Interactions:** read the records sign from (6, 6) and spoke to Pell from (8, 5). Both showed their post-record lines.
- **Collision:** the crate stack blocks from (8, 7). The crate top row at (9, 6) is walkable behind the boxes, as in the Field House. Both plants block, and the (5, 3) nook is open.
- **Validator:** passes all 69 maps with no office advisory.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Shipping Records | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |

**Why some scores sit at 8:**
- **V:** the side desk and chairs repeat the main desk assembly.
- **R:** the room's payoff is Pell's lead and the record sign. It has no pickup.

**Not exercised:** Pell's first-visit lines and the scene before the record flag is set. The layout didn't touch them, and the pilot walk covered them.

**Gate:** every one of the 69 maps now has a score of at least 8 in every category, so the [8/10 world gate](docs/ROADMAP.md#badges-58-and-the-league-approach) is closed.

## Reedcross Village wiring

The final wiring ROM SHA-256 is `0188383dfbb687fceb9c368223176559a267de7078ff0e4855d20712da94e55d`. The pre-Reedcross comparison uses the Shipping Records build above. Group 75 appends the village and the west, mender's, and east houses at IDs 69–72, in exterior door order. The four installed map binaries match [Claude's handoff](docs/reedcross/LAYOUT.md#binaries). Tidetop and Reedbud's layout binaries match the baseline. The houses share the village map section, and the village uses Dewford's field music.

- Walked Tidetop → Reedcross → Reedbud on row 12 and back on row 13 with mGBA D-pad input before the Reed Badge. Both seams use offset 0, and the walkable edge rows match at 7–17. The existing Reedbud road caps at (0, 11) and (0, 14) are visible in both builds.
- Opened the doors at (5, 7), (20, 7), and (27, 7) and returned through each house's two exit mats. Read all seven approved dialogue lines and the three village signs. The two road signs face north from row 11 toward their sign tiles on row 10.
- Saved on each neighbor's edge using the older ROM. Continued those saves at Tidetop (41, 12) and Reedbud (0, 12) on the new ROM and crossed directly into the village. Continued a native village save at (16, 12) and recovered a disposable save with an invalid position to the same anchor.
- Exercised the Net Ball gift with a synthetic full 16-slot Ball pocket. A failed claim left the flag clear. After a native Save and Continue, clearing a slot allowed one claim. Repeat interactions before and after another Continue left exactly one Net Ball in the Bag.
- Fished Surskit from (9, 8) and (23, 8) with the Old Rod facing south and from the work deck at (19, 17) facing east. The bridge rail at (9, 11) blocked casting north from (9, 12). Both reed patches produced wild encounters. The two plain-grass corner cells at (5, 15) and (28, 15) use their authored field behavior.
- Walked behind the west roof and found one hidden Paralyze Heal at (7, 4) from (6, 4) facing east. Verified the normal pickup, a retry after freeing a slot in a synthetic full Items pocket, repeat after Save and Continue, and the walk back to (16, 12). The item is already sold in Saltbloom and Reedbud.
- The full validator passed 73 maps and the assembly scan produced no Reedcross candidates. The hidden item resolves the former dead-end advisory at (7, 4).

The final ROM, native layout renders, logs, and frame sheets are in `.local/qa/reedcross-wiring-sol/final/`. See `travel-and-houses.png`, `gift-and-encounters.png`, and `dialogue-and-cache.png`. Good Rod and Super Rod play and Claude's map ratings remain pending.

## Reedcross Village (2026-11-20)

Claude composed the village ([handoff](docs/reedcross/LAYOUT.md)). Sol wired it in `b4828b9`, including the edited dialogue, the Net Ball gift and a hidden Paralyze Heal behind the west roof at (7, 4).

**Claude's mGBA walk** on ROM SHA-256 `0188383dfbb687fceb9c368223176559a267de7078ff0e4855d20712da94e55d` (log `.local/qa/claude-gate/walk/rx.log`, frames `.local/qa/claude-gate/reedcross/walk-sheet.png`):
- **Through walk:** D-pad input, re-planned on the real collision each step. It went from Tidetop (40, 12) into Reedcross at (0, 12), across both boardwalks and the peninsula street, and out at (33, 12) into Reedbud (1, 12).
- **Return seams:** Reedbud → Reedcross (33, 12) and Reedcross → Tidetop (41, 12).
- **Roof spur:** walking east from (5, 4) reaches (6, 4) behind the west house's roof.
- **Frames:** the work deck with the net mender, the shelf lane, the west pond, the east reeds and the east bridge.

**Sol's checks:**
- every door and both exit mats per house;
- crossing in from older saves at both neighbor edges;
- the Continue anchor and fallback;
- the Net Ball and the roof cache, each with full-Bag retry, repeat and persistence;
- both reed patches and all three Old Rod banks;
- the 73-map validator, with no Reedcross advisory.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Reedcross Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Reedcross houses (west, mender, east) | 9 | 8 | 9 | 9 | — | 9 | 9 | 8 |

**Why the houses' V and G are 8:** they share the GenericBuilding furniture set used by the other towns' houses.

**Not exercised:** the Good Rod and Super Rod casts, whose tables Sol validated statically, and a Surf visit.

## Tidetop Trail expansion (2026-11-20)

Claude composed the 62 × 32 trail ([handoff](docs/tidetop/LAYOUT.md)) and Sol wired it in `7e69b8f`. The new content:
- three trainers: Lass Posy (40, 9), Hiker Oates (46, 15) and Fisherman Percy (17, 26);
- a Super Potion on the lookout shelf (44, 2), a Great Ball between the tidepools (37, 27) and a hidden Pearl behind the beach rock (26, 29);
- Ren at (55, 16), the east sign at (57, 11), and a one-time migration (flag `0x068`) that shifts older saves at old x 33–41 by +20.

**After wiring, Claude revised the bluff.** The 14 blocked cells changed don't move any event or walkable cell, and collision is identical:
- A native terrace step (`0x06B`/`0x06C`/`0x06D`, with flat top above) on row 1 at x 36–41, so the bluff keeps climbing past the map edge (Route 116's treatment). Before, its flat top met the hedge border on a hard line.
- Its bottom row at (36–41, 6) switched from `0x091` to the grass-base `0x079`, which clears the `scan-assemblies.py` rock-base flag. Both are native under `0x07C`.

Final layout SHA-256 `40657f28…3822`, final ROM SHA-256 `5fd7719fee4f280e2bea0ae12f36d7d788c9231978b0c95b0f7685973f37a26d`.

**Claude's mGBA walk on the final ROM** (`.local/qa/claude-gate/walk-tt.py`; [log](.local/qa/claude-gate/tt3/walk.log), [key frames](.local/qa/claude-gate/tt3/frames-key.png), [all frames](.local/qa/claude-gate/tt3/frames/)): D-pad input, re-planned on the real layout every step, with the new trainers' defeat flags set so their sight lines don't stop the walk.
- **Seams:** it entered from Reedcross (2, 12) to Tidetop (61, 12), and at the end left from (60, 12) to Reedcross (0, 12).
- **Bluffs:** it followed the road to (33, 12), passed through the gap at (52, 3) onto the shelf, and stopped beside the Super Potion at (45, 2). It jumped the ledge from (45, 6) to (45, 8), and the ledge then blocked north.
- **East flats:** it took the east opening (29, 22) to the tidepools (37, 26), the beach (28, 25), the meadow (50, 24) and the far-east opening (55, 22).
- **West flats:** it crossed the bridge to the west opening (13, 21), then went to the reeds (13, 25), the Fisherman's bank (17, 25) and the west flats (5, 26).

**Sol's checks on the original wired ROM** (`4ca10483…`): all three sight battles and their repeat dialogue after Continue, full-Bag retry and persistence for all three rewards, older saves at x 32, 33 and 41 with a one-time resave, both crossings, encounters in the new grass, and Old Rod and Surf at the river and both pools. [Evidence](.local/qa/tidetop-wiring-sol/candidate/)

**Static checks:**
- **Validator:** passes all 73 maps with no Tidetop advisory. The hidden Pearl resolves the (26, 29) spur.
- **Assembly scan:** no Tidetop candidates.
- **Flood fill:** reaches all 1,085 walkable cells, with ledges treated as south-only.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Tidetop Trail (62 × 32) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |

**Why V is 8:**
- **Road:** the 34-tile straight from the bridge to Reedcross is long, although it now has a landmark and trainers.
- **Hedge band:** the old south band (rows 22–23) is still a flat run between the openings.
- **Tidepools:** the pools are rectangles, matching the Reedcross ponds.

These go on the final-polish list.

**Not exercised:**
- the Good Rod and Super Rod;
- a continuous Badge 1–2 pacing run;
- the fights against the new trainers on the final ROM. Sol fought them on `4ca10483…`, and the final build changes only blocked bluff tiles.

## Good Rod and Super Rod playtest (2026-11-20)

Sol tested both rods in mGBA 0.10.5 with disposable Continue fixtures and the native registered-item and reel inputs. The baseline was Claude's reviewed Tidetop ROM `5fd7719fee4f280e2bea0ae12f36d7d788c9231978b0c95b0f7685973f37a26d`. The tested fishing build SHA-256 is `692a9f95c5de3a0ae70e0a9b736ae945935a36dd39f5649b945fd04776a813ec`. Its slot and level changes are in [the integration patch](patches/meridian.patch), and the regenerated [availability report](docs/AVAILABILITY.md) includes Sedge and the existing Tidetop tables.

| Map | Cast from |
| --- | --- |
| Route 1 | Coast (41, 19) south |
| Route 2 | Bank (10, 12) south |
| Seabell Town | Pier (17, 21) south, day and night |
| Lantern Town | Jetty (9, 24) south |
| Saltbloom Town | West pool (8, 17) south |
| Tidetop Trail | River (17, 24) east, west pool (32, 24) south, east pool (39, 25) south |
| Reedcross Village | West pond (9, 8) south, east pond (23, 8) south, work deck (19, 17) east |
| Reedbud Town | East pool (29, 16) south |
| Sedge Flats | Backwater (39, 20) south, bridge bank (25, 14) west |
| Cinder Quay | Dock tip (22, 25) south |
| Bellmouth City | Harbor pier (11, 4) north, day and night |
| Wrackford Port | Fishing pier (10, 22) south |
| Coldrun Village | Reservoir (30, 17) south |

- All 40 spot, time and rod combinations hooked a naturally rolled encounter. The follow-up replay seeded the selector draw in the emulator only. On Route 1 it replayed all 100 rolls per rod. At the other banks it checked the first and last roll of every slot. All 485 replays selected the ROM table and slot expected from the source data, with the correct battle species and in-range level.
- Good Rod slots 2–4 are weighted 60/20/20. Super Rod slots 5–9 are weighted 40/40/15/4/1. Tidetop's two Quagsire slots total 80%. Bellmouth's night table uses Araquanid in place of the day table's first-slot Floatzel. Separate replays exercised actual min and max levels on Route 1, Sedge and Coldrun and the fixed Lv. 36 Seismitoad in Reedbud.
- On Route 1 a Good Rod cast returned “Not even a nibble…” and a deliberately missed Super Rod reel returned “It got away…”. Run from a naturally hooked Super Rod Palpitoad Lv. 26 returned to the same bank. A Net Ball caught a naturally hooked Good Rod Wooper Lv. 13. Native Save and Continue retained the location, rod, captured Pokémon, level and personality.
- Before the fix both rods could cast at Sedge's two deep-water banks, but each cast returned no bite because the map had only a land table. Sedge now has its own freshwater table. The two Old Rod slots were also exercised at the bridge bank. Facing east at (39, 20) still rejects both rods at the shallow edge. Facing south from that same cell reaches deep water. The shallow strip looks continuous with the pool in the camera frame. The bank frames show a working cast elsewhere on each sampled shore.
- Applied a conservative Meridian level floor to 21 existing Super Rod slots, using the pin's official level-up evolution thresholds. Existing species and slot weights are preserved. For a range entirely below its threshold, the slot now uses the threshold as a fixed level. This is a content choice. The engine still selects slots and levels with its stock RNG. Combat and capture use the Gen 9 baseline. The pin uses the Gen 3 reel minigame with its later-generation base bite odds of 50% for Good Rod and 75% for Super Rod. [Pinned engine release](https://github.com/rh-hideout/pokeemerald-expansion/releases/tag/expansion%2F1.17.2) · [Fishing configuration](https://github.com/rh-hideout/pokeemerald-expansion/blob/79dd436920845ebc145577649de624f65298c209/include/config/fishing.h)
- The full content validator passed all 73 maps. Fixtures supplied the rods and covered fishing from land. This pass did not replay rod gifts, Survey or Gym pacing, or fishing while Surfing.

[Slot matrix](.local/qa/rod-tables-sol/matrix.log) · [Level endpoints](.local/qa/rod-tables-sol/endpoints.log) · [Save and Continue](.local/qa/rod-tables-sol/flows.log) · [Banks](.local/qa/rod-tables-sol/banks.png) · [Sedge before the fix](.local/qa/rod-tables-sol/sedge-before.log) · [Validator](.local/qa/rod-tables-sol/validation.log)

## Reedbud Pump House wiring (2026-11-20)

Sol wired Claude's approved [layout](docs/pumphouse/LAYOUT.md) and [gameplay draft](docs/pumphouse/GAMEPLAY.md), including the revised dialogue from the handoff. The mGBA ROM SHA-256 is `0316b6ee42e3256dbf29e1af724d697cc061111fcf03b8a82bd4571523ab42ca`. Both installed layouts are byte-identical to the handoff binaries in source and in the compiled ROM. Reedbud's prior warp slots 0–3, local IDs 1–4, and east and west seam cells match the baseline.

| Event | Registered position and state |
| --- | --- |
| Reedbud door | (30, 24), warp slot 4. Enter from (30, 25). |
| Lookout and nursery keeper | Lookout (24, 23), local ID 5, facing south. Nursery keeper (26, 24). |
| Pump House | Group 75, map 73. General + Facility with the Bellmouth Sluice 1F border. |
| Interior mats | (4, 13) and (5, 13). Both return to Reedbud (30, 25), facing south. |
| Noll | (7, 11), west sight 3. Trainer 918, defeat `0x91B`. |
| Etta | (7, 3), south sight 4. Trainer 919, defeat `0x91C`. |
| Nibs | (15, 11), west sight 3. Trainer 920, defeat `0x91D`. |
| Merrit and work order | Merrit (20, 5). Order (18, 4), read from (18, 5) facing north. |
| Ether | (20, 10), one-time pickup flag `0x472`. |

The existing wheel flag is `0x2A`. The work order sets crew departure `0x479` after all three wins. Reading the drum sets the existing completion flag `0x2B` and removes the Gym watcher. A pre-wiring save with `0x2B` already set initializes `0x479` and retires the Ether before the room populates. A player who clears the new quest can still collect the Ether after reading the drum.

- On a Shoal Badge fixture, walked to Bess, lowered the plank, read the guarded drum and lookout, and crossed both ways through the door using each mat. Walked the bottom lane to the desk before the fights and confirmed that Merrit still guarded the order.
- Won all three sight battles on a prepared pre-drum fixture with a Lv. 15 Staravia and a Lv. 7–11 supporting party. Tested Noll's talk-initiated battle on a separate fixture. The less prepared Shoal Badge party won Noll and lost to Etta, including a retry. The clinic recovery and native Continue kept the wheel and Noll's win and left Etta available.
- Read the revised Bess, lookout, drum, Etta, Nibs and Merrit lines in native text boxes and inspected their page breaks. Read the filed note, recovered the drum receipt, started and won Isla's battle on a copy of the completed quest save, and read Bess after earning the Reed Badge.
- Used native Save and Continue after Noll, after the stand-down, after reading the drum, after claiming the Ether, and after the Reed Badge. With a synthetic full Items pocket the Ether ball remained and its flag stayed clear. After freeing space, the next interaction gave one Ether. The collected flag and count persisted through Continue.
- Saved on the pre-wiring ROM with the drum already read, then continued on the candidate. The lookout and crew were gone, the desk showed the filed note, both exits worked, and the party, Bag and previous story flags persisted. Disposable old-save fixtures at each of (28–29, 20–22) moved to (30, 25) through both the saved-position and pending-warp Continue paths. Re-saving there allowed normal Continue and movement.
- Rechecked both rods at Reedbud's east pool from (29, 16) facing south. The content validator passed 74 maps, and the Gen 9 trainer legality check found zero problems. The whole-map renders show the railed intake, which the validator records as intentionally isolated. The assembly scanner's Reedbud candidate at (31, 17) matches the pre-wiring tiles. No Pump House trainer or item cell moved from the handoff.

The wiring playtest used disposable checkpoint saves. The follow-up started six fresh runs and completed the Reed Badge with all starters and both Exp. Share settings. It also fixed the Exp. Share flag collision and verified the new preparation hints in mGBA. [Pacing matrix and ROM evidence](docs/REED_PACING.md)

[Playtest frames](.local/qa/pumphouse-wiring-sol/playtest-frames.png) · [Dialogue pages](.local/qa/pumphouse-wiring-sol/revised-dialogue-pages.png) · [Fresh quest](.local/qa/pumphouse-wiring-sol/prepared.log) · [Whiteout and retry](.local/qa/pumphouse-wiring-sol/recovery.log) · [Legacy and migration](.local/qa/pumphouse-wiring-sol/legacy.log) · [Isla](.local/qa/pumphouse-wiring-sol/isla.log) · [Validator](.local/qa/pumphouse-wiring-sol/validation.log) · [Legality](.local/qa/pumphouse-wiring-sol/legality.log)

## Reedbud Pump House and revised Reedbud (2026-11-20)

Claude composed both layouts ([handoff](docs/pumphouse/LAYOUT.md)) and Sol wired them in `f89549b` ([gameplay](docs/pumphouse/GAMEPLAY.md)). Both binaries match the handoff byte for byte:
- Reedbud `965e9ad1…b357`;
- Pump House `293380ed…22e7`, group 75 map 73.

**Claude's mGBA walk** on ROM SHA-256 `0316b6ee42e3256dbf29e1af724d697cc061111fcf03b8a82bd4571523ab42ca` (`.local/qa/claude-gate/walk-pump.py`; [log](.local/qa/claude-gate/pw/walk.log), [key frames](.local/qa/claude-gate/pw/frames-key.png), [all frames](.local/qa/claude-gate/pw/frames/)). D-pad input, re-planned on the real layout every step.
- **Crew present** (drum unread, the three defeat bits set so the walk wasn't stopped):
  - From Reedbud (16, 12) to the forecourt (30, 25), then through the door into the Pump House at (4, 13).
  - Up the basin lane to (6, 8), across the pipe at (9, 9), under the scaffolds at (13, 10), to the desk at (18, 5) and the Ether nook at (20, 9).
  - Back along the bottom lane to (5, 12), then out at Reedbud (30, 25).
  - Every crew sprite, Merrit, the lookout and the Ether sat on its handoff cell.
- **Older drum-read save:** entering gives the quiet room, with no crew and no Ether, and the crossing and office both reached.

**Sol's checks** ([section above](#reedbud-pump-house-wiring-2026-11-20)): sight battles, the talk-initiated fight, the guarded desk via the bottom-lane bypass, the stand-down, the drum and Isla, the full-Bag Ether retry, Save and Continue at each checkpoint, and the legacy quiet room. Old saves on all six spit cells move to (30, 25).

**Static checks:**
- **Validator:** passes all 74 maps. Its only Pump House note is the intentionally isolated, railed intake water.
- **Assembly scan:** flags nothing new. Reedbud's hedge fragment at (31, 17) predates this work and goes on the polish list.
- **Flood fill:** reaches all 172 walkable interior cells and all 470 in Reedbud.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Reedbud Town (with the pump house) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Reedbud Pump House | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |

**Why the 8s:**
- **Reedbud V and G** keep their earlier scores. The pump house is a native warehouse narrowed by its repeated columns, but a building standing in open water is a less common Gen 3 picture than one on a pier.
- **Pump House V and G:** the west half is mostly open grating. The room has no side walls, which matches its Shipyard source but leaves black edges in the camera. The teal office floor ends on a straight line, as in the Bellmouth office.
- **Pump House R:** a single Ether is a modest reward for a three-fight room.

**Not exercised by Claude:** the fights themselves (Sol fought them on this ROM) and the continuous Badge 1–2 pacing run, which is now Sol's open task. The less-prepared Shoal Badge party losing to Etta is the main open pacing concern.

## Lantern Tunnel, Lantern Town and Saltbloom Town (2026-11-20)

Claude composed the tunnel and both mouths ([handoff](docs/lanterntunnel/LAYOUT.md)) and Sol wired them in `9366939` ([wiring](docs/lanterntunnel/WIRING.md)). The tunnel is group 75 map 74, an optional return route that opens with the Shoal Badge. All three installed binaries match the handoff byte for byte:
- Lantern `54bc0747…7484`;
- Saltbloom `f34f2026…e6d8`;
- tunnel `46f2983b…37e3`.

**Claude's mGBA walk** on ROM SHA-256 `041e5e5171dcaae4b6cd4211da2ee0f7340267933ef8b81e9d5773a4a5f3b1cf` (`.local/qa/claude-gate/walk-lt.py`; [log](.local/qa/claude-gate/lt/walk.log), [key frames](.local/qa/claude-gate/lt/frames-key.png), [all frames](.local/qa/claude-gate/lt/frames/)). D-pad input, re-planned on the real layouts every step.
- **Fixture:** Orlo's defeat bit was set, and so was a Repel. The first attempt couldn't escape a wild battle with the walker's run sequence.
- **Westbound in:** from Lantern (26, 9) to the door at (29, 6), arriving in the tunnel at (4, 12).
- **Tunnel:**
  - the west passage (6, 8) and the shelf beside the Super Potion (5, 5);
  - the haul road (12, 9), the dig alcove with the worker (17, 4), and the road at (22, 9);
  - the east shelf beside the Hard Stone (31, 3);
  - the rubble cut from above (36, 6) and below (36, 9), with the Rock Smash rock in place;
  - the east exit (35, 12), arriving in Saltbloom at (11, 6).
- **Return:** Saltbloom's path past the Mart (8, 8), back in through (11, 6) to (35, 12), along the road to (4, 12), and out to Lantern (29, 6).

**Sol's checks** ([wiring](docs/lanterntunnel/WIRING.md)): both Shoal Badge guards before and after Gemma, both exits, both travel directions, Orlo under the parity rule for all six starter and Exp. Share pairs, the westward bypass, both items with full-Bag retry, Continue, 60 migration runs plus 4 controls, and the stock Rock Smash on a supplied-move fixture.

**Static checks:**
- **Validator:** passes all 75 maps.
- **Assembly scan:** flags nothing new. Saltbloom's hedge fragment at (28, 22) predates this work.
- **Walls:** they come from `tools/cavekit.py`, which I validated against Tidepool Cave's own walls.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Lantern Town (with the tunnel mouth) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Saltbloom Town (with the tunnel mouth) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Lantern Tunnel | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

**Why the 8s:**
- **Lantern G:** a two-cell hedge stub at x 31, rows 6–7 keeps the Route 2 seam blocked under the hill's corner. No native tree base sits under `0x079`/`0x07A` there.
- **Saltbloom V and G:** the mouth sits tight between the Brine House and the Gym.
- **Tunnel V and G:** the rock between the shelves and the road forms small boxed outcrops, where faces meet passage side walls. They read as cut quarry blocks but are plainer than Tidepool Cave's hand-built terraces. The floor is uniform apart from rough patches and boulders.

All of these are on the final-polish list.

**Not exercised by Claude:** Orlo's fight (Sol ran it six times under the parity rule) and natural Rock Smash acquisition, which isn't in the story yet.

## Reedwater Loop gameplay wiring (2026-11-20)

Sol checked both mouth crossings and Reed Badge gates, the optional route bypass, the four trainer fights, all three rewards, and fishing at both pier tips. Older saves beside the mouths and Lantern Tunnel’s newly open east shelf cut continued twice. The layering revision passed controller walks on both weir bridge rows, both pier entrances, the Tidetop bridge, and the upper Reedbud sluice deck. A save made before the fix on the affected bridge row continued with the player drawn above the rail. [Wiring and evidence](docs/sideroutes/REEDWATER_WIRING.md)

## Reedwater Loop, Tidetop Trail and Reedbud Town (2026-11-20)

Claude composed the Loop and both mouths ([layout](docs/sideroutes/REEDWATER_LAYOUT.md)), and Sol wired them in `f328fbb` ([wiring](docs/sideroutes/REEDWATER_WIRING.md)). Victor found the player's head clipped on the bridge's north deck row. Two layout revisions fixed it: revision 2 raised the rows below the rail and cap pieces, and revision 3 raised the walkable caps themselves. Sol installed revision 3 in `bd4f213`. The rule is in `.local/qa/claude-gate/tools/bridgez.py`:
- walkable `0x1AA`–`0x1AC` caps, and walkable cells directly below a cap or rail, move to z4;
- the z3 cells beside them become z0;
- fishing tips stay z3.

**Claude's mGBA walk on `2f3b7c42…7eff`** (`.local/qa/claude-gate/walk-rw.py`; [log](.local/qa/claude-gate/walk/rw2.log)):
- **Route:** D-pad input from Tidetop's flats (40, 29) through the mouth to the Loop (4, 0). It continued through the open west gate and along the trail, out and back on the west pier to (14, 16), and over both bridge rows. At (38, 10) the full sprite was drawn. It took the east landing, the east and south shores, the weir view at (39, 18), the west shore back to the trail, and the east pier to (61, 15). It left by the east lane to Reedbud (12, 31) and came back in. [Decks](.local/qa/claude-gate/walk/rw2-decks.png) · [Seams and gates](.local/qa/claude-gate/walk/rw2-seams.png) · [Scenes](.local/qa/claude-gate/walk/rw2-scenes.png)
- **Badge gate:** with the badge flag cleared, both wardens held at (5, 4) and (72, 4), and the player walked back up to Tidetop.
- **Lantern Tunnel:** the cut was walkable from (36, 9) up to the east shelf.
- **Camera:** edge captures under Reedcross (55, 5) and Tidetop (21, 6), and in both south corners.
- **Defect:** this walk found the cap occlusion that revision 3 fixes. [Frames](.local/qa/claude-gate/walk/rw2-caps.png)

**Claude's recheck on revision 3, `522fd884…a315`** (`.local/qa/claude-gate/walk-rw3.py`; [log](.local/qa/claude-gate/walk/rw3.log)). D-pad steps from stub to cap to deck and back drew the full sprite on every cell at (14, 13), (61, 13) and Reedbud's (20, 15). [Frames](.local/qa/claude-gate/walk/rw3-caps.png)

**Sol's checks** ([wiring](docs/sideroutes/REEDWATER_WIRING.md)):
- all four trainers and both badge gates;
- all three pickups, with full-Bag retry and Continue;
- the Old Rod at both tips, plus spot checks of the Good and Super Rods;
- older saves at both mouths, the tunnel cut and all three caps, through a repeat Continue;
- the validator on 76 maps, the assembly scan and the Gen 9 legality check.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Reedwater Loop | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Tidetop Trail (with the Loop mouth and the bridge fix) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Reedbud Town (with the Loop mouth and the crossing fix) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

**Why the 8s on the Loop:**
- **T:** the pond lobes are rectangles joined at native inner corners, and the two reed beds are uniform fills.
- **V:** the grass between the west pond and the Weir Pool, at x 21–27 on rows 15–19, is plain.
- **G:** the weir is a line of 2 × 2 sea rocks rather than a built structure, and the platforms reuse Cinder's pier assembly.

These are on the final-polish list. The mouths keep both towns' previous scores.

**The same deck defect on older maps lowers four tile scores to 7.** Reedcross Village, Route 2, Sedge Flats and Cinder Quay's pier use the same `0x1AA`–`0x1BC` pieces at z3.
- **Evidence:** Reedcross's north deck row clipped the head on ROM `37dd2db8…52d7`. [Frame](.local/qa/claude-gate/walk/rw1-bridges.png) The other three have identical words, and Cinder's pier also has a walkable cap.
- **Scores:** each map's T drops to 7 until the fix lands. Reedcross Village, last scored 9 in every category above, now has T 7 and is otherwise unchanged.
- **Fix:** the bridgez rule. Scratch binaries are in `.local/qa/claude-gate/bridgez/`:

  | Map | Cells | SHA-256 prefix |
  | --- | -: | --- |
  | Reedcross Village | 36 | `31b975b4` |
  | Route 2 | 20 | `5e160aa0` |
  | Sedge Flats | 10 | `37c8a168` |
  | Cinder Quay | 16 | `220b5044` |

  Reachability is unchanged on all four. On Sedge Flats, the camper at (21, 12) stands on a changed cell and needs a new event elevation.
- **Order:** under the review gate, this fix comes before Old Quarry Road.

**Not exercised by Claude:** the four trainer fights, fishing, the pickups and the Continue matrix (Sol ran them on these ROMs), and a pacing run, which an optional route doesn't need.

## Older deck repairs and Reedbud's south landing (2026-11-20)

Sol installed Claude's elevation fixes for Reedcross, Route 2, Sedge Flats, Cinder Quay, and Reedbud. The installed layouts and compiled ROM match the five handoff hashes. Only elevation bits changed in the layouts. Finn's event now matches the raised bridge and the lookout at elevation 4. ROM SHA-256 `bdfbfa7a25787f2c92017f91bb85f05a6c62b9a0d0694766ef6bd29c269e1a1c`. [ROM](.local/qa/older-decks-sol/pokeemerald.gba)

- D-pad checks crossed both rows and landings of all four spans in Reedcross and Route 2. They also crossed Sedge's single-row bridge, walked Cinder's pier to the tip and back, and crossed Reedbud's south landing through (19, 23) and (22, 23) in both directions. The captured frames show the full player sprite. [Bridge walks](.local/qa/older-decks-sol/route_decks.log) · [Pier and landing walks](.local/qa/older-decks-sol/piers.log) · [Frames](.local/qa/older-decks-sol/deck-checks.png)
- A native save from the previous ROM at Sedge (20, 12) resumed at the same coordinates with party, Bag, money, and story flags intact. Finn blocked the crossing and accepted the rematch. After the win, Finn moved to (21, 11), the deck opened, and the new state and repeat conversation survived Save and Continue. This was an interaction regression using the archived rematch party. [Finn and Continue](.local/qa/older-decks-sol/finn.log)
- The Cinder tip at (22, 25) kept elevation 3 and hooked a Lv. 13 Shellos with the Old Rod. The validator passed all 76 maps, the Gen 9 legality check found zero issues, and the assembly scan matched the prior ROM's results. [Fishing](.local/qa/older-decks-sol/fisher.log) · [Validator](.local/qa/older-decks-sol/validation.log) · [Legality](.local/qa/older-decks-sol/legality.log)

## Older deck layering fix (2026-11-20)

Victor asked for the deck fix on the four older maps before the break. Sol installed the bridgez binaries in `48bcd8c`. Sol's checks are in the evidence section above.

The final rule adds one case: a walkable cell directly below a blocked side piece (`0x1B2`/`0x1B4`) also clips the head. On ROM `522fd884…a315`, Reedbud's crossing clipped at (19, 23) and (22, 23) but not at (20, 23). [Frames](.local/qa/claude-gate/walk/rw3-sides.png) So Reedbud got a fourth revision. The Loop and Tidetop are unchanged under the final rule. Sedge Flats' one-row deck is z4 along its whole length, and Finn's event elevation is 4.

**Claude's recheck on `bdfbfa7a…1a1c`** (`.local/qa/claude-gate/walk-od1.py` and `walk-od1c.py`; [log](.local/qa/claude-gate/walk/od1.log), [frames](.local/qa/claude-gate/walk/od1-decks.png)). D-pad crossings drew the full sprite on every raised row, every row below it, and every landing:
- **Reedcross Village:** both bridges, rows 12 and 13.
- **Route 2:** both bridges.
- **Sedge Flats:** the deck row next to Finn, out to the east landing.
- **Cinder Quay:** the pier cap (20, 20) through (20, 21), (20, 22) and the tip at (20, 25). A dock NPC stands at (21, 23).
- **Reedbud Town:** (19, 23) and (22, 23).

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Reedcross Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Route 2 | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Sedge Flats | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |
| Cinder Quay | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Reedbud Town | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

All four tile scores are back to their earlier values. No map is below 8, so Old Quarry Road is unblocked.


## Old Quarry Road gameplay verification (2026-11-20)

Sol installed Claude's three layouts and the quarry border, preserving Lantern Tunnel's two original warp slots and Cinder's original Kiln Road connection. The Cinder gate opens with the Kiln Badge. The haul tunnel opens for return trips after the first arrival into Lantern Tunnel from the quarry. [Layout](docs/sideroutes/OLD_QUARRY_LAYOUT.md) · [Wiring and evidence](docs/sideroutes/OLD_QUARRY_WIRING.md)

On ROM `898d989e…17a3`, real D-pad checks covered both directions of the new seam and door, the closed and opened latch, and both original Lantern Tunnel doors. All five optional fights, three one-time rewards with full-pocket retries, and a wild encounter passed. Ten native and pending old saves passed both Continues. The validator passed 77 maps and the trainer legality check found zero problems. The assembly scan flags two forest tips below the foreman pocket for the visual review.

## Old Quarry Road, Cinder Quay and Lantern Tunnel (2026-11-20)

Claude composed the road, the Cinder mouth and the tunnel's north-wall exit ([layout](docs/sideroutes/OLD_QUARRY_LAYOUT.md)). Sol wired them in `d58c8fc` ([wiring](docs/sideroutes/OLD_QUARRY_WIRING.md)).

**Claude's mGBA walk on Sol's candidate `898d989e…17a3`** (`.local/qa/claude-gate/walk-oq.py`; [log](.local/qa/claude-gate/walk/oq-ABCD.log); frames: [seam to steps](.local/qa/claude-gate/walk/oq-sheet1.png), [road, recess and cliff](.local/qa/claude-gate/walk/oq-sheet2.png), [door, gate, latch and Kiln Road](.local/qa/claude-gate/walk/oq-sheet3.png)):
- **Route, with the Kiln Badge and all five trainers beaten:**
  - D-pad input from Cinder (15, 2) through the mouth to the quarry at (44, 26);
  - up the corridor past the gate, with the foreman at (46, 22);
  - up the steps to the road, to the east woods (47, 15) and the face foot (47, 10), and into the stone yard at (36, 10);
  - into the winch recess at (20, 11), under the headframe at (20, 9) and to the back corner at (22, 7);
  - along the cliff path at (20, 16) and out to its west end at (8, 16);
  - past the west trunks to the spur tip (8, 10), then to the door at (11, 10);
  - through the door to Lantern Tunnel (19, 3) with the slab open, and back to (11, 10);
  - along the road, down the corridor and back into Cinder at (16, 0).
- **Gate:** with the badge flag cleared, the foreman held at (45, 22).
- **Latch:** with `0x26F` clear, the slab cell read `0x237` and stayed blocked from (19, 3), and the closed-latch text played. With the latch set, it read `0x214`, and the door took the player to the quarry at (11, 10).
- **Kiln Road crossing:** the north edge at Cinder x 37 still loads Kiln Road.
- **Layering:** the full sprite was drawn on both step rows, below both faces, at the door, under the headframe drum and beside the trunks at both ends.
- **Camera:** at both corridor ends, the cliff path's west end and the east woods, no border or Sedge Flats tree-line clash shows, and the seam has no tileset artifacts.

**Forest tips at (46–47, 23).** The assembly scan was right. The forest under the foreman's pocket ended on a flat cut. Claude replaced the two cells with the native rounded tips `0x00E`/`0x00F`, still blocked. [Before and after](.local/qa/claude-gate/oq2/tips-compare.png)
- **Layout:** `map.bin` SHA-256 `3604645a…6594` in `.local/qa/claude-gate/oq2/`, installed in `game/data/layouts/MeridianOldQuarryRoad/`. No walkable cell, event or seam changed. Neon's fixtures and Sol's checks still apply.
- **Rebuilt ROM:** `d58c8fc` plus this layout gives `f06ad5dad099ef05adc93099e5d307c975418519021908b1c4b2fc0a9ff519ff`. [ROM](.local/qa/claude-gate/oq2/pokeemerald.gba)
- **Checks on that ROM:**
  - The same four-pass walk passed with identical positions ([log](.local/qa/claude-gate/walk/oq2-ABCD.log), [gate frames](.local/qa/claude-gate/walk/oq2-gate.png), [all frames](.local/qa/claude-gate/walk/oq2-scenes.png)).
  - The validator passed 77 maps.
  - The assembly scan dropped from 11 candidates to 9. The remaining nine are older hedge fragments, and the two on Cinder Quay are unchanged from its earlier review.
  - Neon reran its 10 old saves on this ROM, including the four pending warps. All 10 passed both Continues with no telemetry or frame difference from `898d989e…17a3`. All three rewards were claimed once each and kept through Save and Continue. [Report](.local/qa/neon-oq-final/REPORT.md)

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Old Quarry Road | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Cinder Quay (with the quarry mouth) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Lantern Tunnel (with the haul-tunnel exit) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

**Why the 8s on the road:**
- **T:** General's grey steps cut through the brown Fallarbor face. The cove is a rectangle whose east rim meets forest with no shore.
- **V:** below the cliff, the forest east of the cove is a flat fill (x 20–55, rows 19–26) with no trees or edges to break it.
- **G:** the winch headframe is put together from timber props rather than a native structure.

These are on the final-polish list. The road reads well: the steps, the door and the recess are each visible from the approach, and both side spurs return to the road.

**Not exercised by Claude:** the five trainer fights, the three rewards, wild encounters and the Continue matrix (Sol and Neon ran them on `898d989e…17a3`), and a pacing run, which an optional route doesn't need.

## Fogwatch Village gameplay verification (2026-11-20)

Sol wired the village, shop and keeper's cottage. Foghorn Walk and Wrackford Port keep their layouts and saved positions, with Fogwatch inserted between the old approaches at offset zero. [Layout](docs/badge5/FOGWATCH_LAYOUT.md) · [Wiring and evidence](docs/badge5/FOGWATCH_WIRING.md)

On ROM `8ac7020c…246f`, controller input checked both lanes at both seams, the shop and cottage doors, all seven shop purchases, the village interactions and the route to Wrackford Clinic and Dry Dock. Bellmouth still required both the Signal Badge and Pell's lead. All eight native and pending legacy saves resumed on the exact original apron cells through both Continues. The validator passed 80 maps and the assembly scan had no new candidates.

## Fogwatch Village, its shop and cottage, and both seam neighbors (2026-11-21)

Claude composed the village and installed Neon's interior drafts ([layout](docs/badge5/FOGWATCH_LAYOUT.md)). Sol wired them in `8c1cfff` (above).

**Claude's mGBA walk on Sol's candidate `8ac7020c…246f`** (`.local/qa/claude-gate/walk-fw.py`; [log](.local/qa/claude-gate/walk/fw-log.txt); frames: [seam, shop and cottage](.local/qa/claude-gate/walk/fw-sheet1.png), [market, spurs and beach](.local/qa/claude-gate/walk/fw-sheet2.png), [east square, seams and awning](.local/qa/claude-gate/walk/fw-sheet3.png)):
- **West to east:** D-pad input from Foghorn Walk (68, 9) across the seam to Fogwatch (0, 9), along the sand lane and the paved lane, and into the shop from (10, 9) and the cottage from (16, 9). Both doors returned the player to their front cells. The keeper's conversation played from (4, 4).
- **Market:** down through the market gate at x 14 into the court, into both stall spurs at (11, 16) and (20, 16), and to the crate tender from (16, 17).
- **Beach:** around the east mound to (22, 21), the beach resident from (19, 21), and both beach corners at (6, 22) and (31, 22).
- **East seam:** up column 26 to the east square, then out at (35, 13) into Wrackford at (0, 13).
- **East to west:** from Wrackford (3, 12) into Fogwatch at (35, 12), the port directions from (31, 12), then the lane back to Foghorn Walk at (71, 10).
- **Camera:** the west pocket at (2, 12) and (7, 12), both beach corners and the east exit show no border. At the beach's east corner, the frame's last column shows Wrackford's harbor water past the hedge, which fits the coast. The Foghorn fog stops at the seam, as each map sets its own weather.

**Two open questions from Sol, both accepted as native:**
- **Market-gate awning.** Under the canopy at (14, 11) only the hair tuft shows, and at (14, 12) the canopy hides the whole sprite. The player reappears at (14, 13), on the gate's paving. That is how Slateport's market gate behaves, and the aisle runs straight, so the player never loses their place.
- **Stall spurs.** The walkable `0x285` cell in each stall front matches native Slateport, where the same cell is walkable (`0x3285`) in all eight stalls. The full sprite draws there in mGBA.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Fogwatch Village | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Fogwatch shop | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Keeper's cottage | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Foghorn Walk (east seam) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Wrackford Port (west seam) | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 8 |

**Why the 8s on the village:**
- **V:** the west pocket (x 2–7, rows 11–13) and the grass strip down to the beach are plain grass.
- **R:** the beach is a viewpoint with a resident but no find.

Foghorn Walk's N rises from 8 to 9 because its east end now opens into a town in view, instead of meeting the port at an offset. Wrackford's scores are unchanged: its layout didn't change, and its west seam lines up.

**Not exercised by Claude:** the shop purchases and the old-save Continues (Sol ran them on the same ROM).

## Salvage barge gameplay verification (2026-11-21)

Sol wired the Dry Dock gangway, both barge floors, the device and report sequence, and Wrackford Gym's two optional juniors. The original Dry Dock report still controls the Gym winch. [Layout](docs/badge5/BARGE_LAYOUT.md) · [Wiring and evidence](docs/badge5/BARGE_WIRING.md)

On ROM `097f656f…e0cf`, controller checks covered all four warp departures, a failed and successful trip past Breck, both device read cells, Save and Continue before filing the report, and the Gym route with both juniors bypassed. All five optional fights triggered and persisted through Save. All eight native and pending old saves passed both Continues. The validator passed 82 maps and the legality audit found zero problems.

All six starter × Exp. Share combinations recorded starter parity at Breck and Renn. Each beat Breck on its first attempt and kept the Dock Badge and Water Pulse TM after Save and Continue. Both Frogadier parties lost four times to Renn before returning at Lv. 26 with Manectric and Foghorn's Magnet. [Pacing table and evidence](docs/badge5/BARGE_WIRING.md#badge-5-pacing)

## Salvage barge, Dry Dock gangway and Wrackford Gym juniors (2026-11-21)

Claude composed the Dry Dock gangway and the hold. Neon drafted the deck, and Claude reviewed and accepted it ([layout](docs/badge5/BARGE_LAYOUT.md)). Sol wired them in `ec30f64` (above).

**Claude's mGBA walk on Sol's ROM `097f656f…e0cf`** (`.local/qa/claude-gate/walk-barge.py`; [log](.local/qa/claude-gate/walk/bg-bgc-log.txt); frames: [boarding, deck and hold](.local/qa/claude-gate/walk/bg-sheet1.png), [gate, device, return, report-set visit and Gym](.local/qa/claude-gate/walk/bg-sheet2.png)):
- **Report clear, all crew unbeaten:**
  - D-pad input from Finn (12, 17) down the pier extension to (12, 24), along the arm to (18, 24) and onto the ladder (18, 23). Pressing up boarded the deck at the mat (0, 11).
  - On the deck, the main lane along row 11 and up x 16 to the stair at (16, 2) drew no battle from Tove or Hob. Pressing right took the player to the hold at (18, 2).
  - In the hold, down the east lane and west along row 9 to (6, 9) drew no battle from Gann or Breck.
  - The gate read `0x2E8`/`0x2F2` (closed) and held at (5, 9).
  - The player stood at (6, 5) beside Gann without being spotted.
- **Breck beaten, report clear:**
  - The gate read `0x2E7`/`0x20D` (open). The player walked through (4, 9) into the bay and read the canister from (0, 3), which set `0x270`.
  - The retreat ran back along row 9, up the east lane and up the stair to the deck at (16, 2), then to the mat and down to Dry Dock's ladder (18, 23). From there it went along the arm and back to Finn.
- **Report set:** the crew had withdrawn and the gate was open. The canister played its repeat line.
- **Gym, Iva and Orla unbeaten:**
  - The walk from the mat to the winch approach (5, 12), then up the gangway to (8, 4) beside Orla, drew no battle.
  - Stepping into (10, 13) made Iva spot the player and walk over to start her intro.
- **Layering and camera:**
  - The ladder draws the native up-arrow under the player.
  - The new rows 27–29 keep open sea in frame below the arm, so no hedge border shows.
  - Both barge floors show the native black border beyond their edges, like Emerald's ship interiors.
  - Breck and Gann draw in full beside the crate wall.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Dry Dock (gangway) | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |
| Salvage barge deck | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Salvage barge hold | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Wrackford Gym (juniors) | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

**Why the 8s:**
- **Dry Dock:** T and G are unchanged from its earlier review. R and N rise because berth three now leads somewhere, by Emerald's own ship ladder.
- **Deck:** V and R. The deck is one corridor with shut cabins and no find. Its job is to stage the two optional fights.
- **Hold:**
  - **T:** the aft crate wall stacks native crate parts lid-on-base to keep the bay closed. S.S. Tidal never stacks them that way.
  - **V:** the east lane is open grate.
- **Gym:** the T, V and G scores carry over. R rises to 9 now that the Gym has its three juniors.

**Neon's QA pass on the same ROM** ([report](.local/qa/neon-barge-qa/REPORT.md); sheets: [Dry Dock](.local/qa/neon-barge-qa/sheet-drydock.png), [deck](.local/qa/neon-barge-qa/sheet-deck.png), [hold](.local/qa/neon-barge-qa/sheet-hold.png), [Gym](.local/qa/neon-barge-qa/sheet-gym.png)) found no failures, and Claude checked the hold sheet.
- **Walk:** Neon's rerun of Claude's four-pass walk matched it.
- **Camera edges and layering:**
  - At the corners of every barge floor, at both hull holes, in the bay, on the east lane and at Dry Dock's arm end, only the native ship border or Dry Dock's own shore shows.
  - On the crate lid at (8, 5), the sprite draws behind the lid, as in the native S.S. Tidal hold.
  - Breck's gate layers cleanly in both states.
- **Static checks:** the assembly scan found 0 candidates on all four maps, and the repo total stays at 9 older hedge fragments. The validator passed 82 maps with no new advisories.

**Not exercised by Claude:** the battles themselves, whiteout, and the Continue matrix, which Sol ran on the same ROM.

## Lengthened Wrackyard (2026-11-23)

Claude composed the new rows 24–63 ([layout](docs/badge6/WRACKYARD_LAYOUT.md)). Sol wired it in `b51ced5` ([wiring](docs/badge6/WRACKYARD_WIRING.md)). Sol's validator flagged an incomplete tree pair at x 38–39, rows 23–24: the old row 23 ends in tree tops in those two columns, and the new row 24 put tops under them. Claude fixed it by putting trunks at row 24 and re-phasing that column pair (`.local/qa/claude-badge6/wy2/map.bin`). Only x 38–39, rows 24–63, change. Then Claude rebuilt once.

**Claude's mGBA walk on ROM `aaa1d41a…655b`** (ELF `3e8865d0…c74b`; `.local/qa/claude-badge6/walk-wy.py`; [frames](.local/qa/claude-badge6/wy-walk-sheet.png)):
- **Setup:** Neon's earned fixture `wrackford-north-edge.sav` (Badges 1–5), with the four new trainers' defeat flags set. Sol had already exercised the fights and sight lines.
- **North seam:** D-pad from Wrackford (35, 2) north across the seam arrived at Wrackyard (6, 63).
- **Route:** the walk ran up the entrance lane, east along the haul road to the yard view (18, 56), and through the gate to (18, 45) among the stacks. Then back out and east to the terrace entrance (34, 56), up the terrace past the grass bed to (35, 39), and a jump west off the ledge column onto the east leg at (32, 40). From there it went up to the upper road, west along it, up the west leg past Venn's cell, and into the old lane at (6, 23).
- **South seam:** from (6, 61), going south crossed into Wrackford (35, 0).
- **Frames:**
  - The yard fence, gate and sign read at a glance from the haul road.
  - The hull-plate stacks continue the old yard's motif.
  - The terrace ledge is the thin native Route 116 west ledge.
  - No hedge filler or broken tree shows anywhere in frame. That includes the fixed junction at x 38–39 and the old/new join at rows 23–24.
- **Static checks:**
  - The validator passed 82 maps.
  - The assembly scan reports one Wrackyard forest tip at (4, 62). That's the two-cell `0C7` hedge stub matching Wrackford's hedge-lined lane across the seam, the same arrangement the old map had at (4, 21–23). It's intentional.
  - Sol's run found zero legality problems.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Wrackyard (lengthened) | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 8 |

**Why the 8s:**
- **T:** the hedge stub at the seam, and the terrace's ledge reads as a thin line rather than a raised shelf.
- **V:** the yard interior repeats one floor and three prop types across a 16 × 12 area.
- **G:** Emerald routes of this length usually mix in one more terrain type, such as water or sand.

N and R reach 9:
- the main road stays three wide and readable at every bend;
- the yard and the terrace each have a payoff (Bryn and the hidden Iron, Ned and the Rocky Helmet) and a clear return.

**Not exercised by Claude:** the battles, the Continue matrix and the item pickups, which Sol ran on ROM `bc5f09dc…959b`. The only change after that ROM is the x 38–39 tree phase, which doesn't touch any walkable cell.

## Copperhold at 54 × 44 and its four interiors (2026-11-23)

Claude composed the layouts and did the wiring; Victor approved Claude covering Sol's mechanical wiring while Sol is short on budget. See [the wiring notes](docs/badge6/COPPERHOLD_WIRING.md). Neon walked ROM `c8330475…16de74` with D-pad input (`.local/qa/neon-badge6-copperhold-walk/`, 144 frames).

- **Old saves:** all five Copperhold fixtures Continue, Save and Continue again at the same map and cell.
- **Doors:** all four new doors enter cleanly. Both exit-mat cells return to the right door.
- **Seams and cycling:**
  - Wrackyard ↔ Copperhold and Copperhold ↔ Copperline were crossed both ways, on foot and by Mach Bike.
  - The bike is refused indoors.
- **Mach Bike gift:**
  - The gift sets `0x274`, and the bike stays after Save and Continue.
  - With a full Key Items pocket (30 of 30) the clerk gives the fallback line and no flag. After a slot is freed, the gift goes through.
- **Gym route:** the tram up, the Gym door, and the tram back down still work.
- **Text:**
  - All 14 residents (with and without the badge), the HQ doorman, 8 interior NPCs and 9 signs were read, with no glyph errors.
  - Five interior and doorman boxes scrolled to a third line. Claude split them at sentence breaks in ROM `20065921…278e`, and Poryscript now shows no scrolls in the new scripts. That ROM changes only text, and its boxes haven't been re-read in mGBA.
  - FINN's existing line still scrolls once (Sol's text).
- **Static checks:**
  - The validator passes. It has two notes for the bike shop: its native floor has the encounter behaviour, and the staff lane is closed off on purpose.
  - The assembly scan's only Copperhold finding is the existing hedge column at the Copperline cut, (28, 7).
- **Frames:** the Slateport fronts read as a terrace, a club and cottages around one square. The interiors keep their native assemblies.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Copperhold (54 × 44) | 8 | 9 | 8 | 9 | 8 | 9 | 8 | 9 |
| Copperhold Bike Shop | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Copperhold Trainer School | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |
| Copperhold Move Tutor House | 9 | 8 | 9 | 9 | 8 | 9 | 8 | 9 |
| Copperhold House | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |

**Why the 8s:**
- **Copperhold:**
  - **T:** the hedge column at the Copperline cut, which predates this change.
  - **W:** Copperline's river runs into the north woods with no bank. Neon's pre-wiring check found it, and it's a polish-pass item.
  - **R and F:** the HQ door has a temporary doorman, the tutor has no moves yet, and the school gift isn't wired.
- **Interiors:**
  - **School and tutor house, R and F:** the gift and the tutor moves wait on Sol's picks.
  - **Tutor house and house, V:** small native rooms with one focal piece each.
  - **House, R:** no reward, which suits an ambient home.

**Not exercised yet:** the relay HQ (task 7), the Gym juniors (task 6), and a re-read of the five split text boxes in mGBA.

## Copperhold relay HQ (1F, B1F) and the Gym juniors (2026-11-23)

Claude did the wiring ([notes](docs/badge6/COPPERHOLD_WIRING.md)) and Neon walked ROM `76769004…49df` with D-pad input (`.local/qa/neon-badge6-hq-walk/`, 110 frames). Eight of the nine checkpoints passed.

- **Gate:**
  - With no relays set, all three relays refuse and the tram stays shut.
  - After RUSK and the log, all three latch and the tram runs.
  - The tramkeeper's and FINN's lines follow the feed.
- **1F:**
  - Drew can be passed at x 16.
  - The blast-door console opens the shortcut, and the door stays open after Save and Continue.
  - The door frame draws over the player at (9, 7) as it does natively.
- **B1F:**
  - The green button swaps the barriers, and the swap survives Save and Continue.
  - VERN fires from both (17, 4) and (17, 5). After a whiteout he's still unbeaten and fires again.
  - Touching the log first starts RUSK's battle. Reading it afterwards turns the generator on and sets the feed flag, which persists.
  - The crew has left on re-entry.
- **Gym juniors:** all three spot, battle and give their post-battle lines. The main route up columns 8–9 triggers none of them.
- **Text:** 40 dialogues, with no third-line scrolls and no glyph errors.
- **Failed and fixed in ROM `9c67ef7e…95a1`:**
  - On legacy saves, the log started a battle with the hidden RUSK. The log now checks the feed flag first.
  - Kent (11, 11) faced down and caught the player on the way back through G1. He now faces east, watching row 11.
  - Neither fix has been re-walked in mGBA.
- **Static checks:**
  - The validator passes. It still flags room R as unreachable, because its story model has no green-button state; that's Sol's to model.
  - Legality: 0 problems.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Copperhold Relay HQ 1F | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Copperhold Relay HQ B1F | 9 | 8 | 9 | 9 | 8 | 9 | 8 | 9 |
| Copperhold Gym (juniors added) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |

**Why the 8s:**
- **V, both floors:** the native New Mauville generator barely changes between off and on. The red switch and the log text carry the moment.
- **R, both floors:** the payoff is the story and the tram, with no item.
- **B1F, F:** the two fixes above haven't been re-walked yet.

### Badge 6 re-walks and score updates (2026-11-23)

- **HQ fixes:** on ROM `9c67ef7e…95a1` (`.local/qa/neon-badge6-hq-rewalk/`), the legacy log shows only its sign and starts no battle. The new-game log still requires RUSK, and Kent can be avoided on the way back. 3/3 PASS.
- **Tutor and Air Balloon:** on ROM `4b46965b…4233` (`.local/qa/neon-badge6-tutor-walk/`, 117 frames), 3/3 PASS.
  - **Tutor:** all three moves taught to the starter lines; NEVER MIND and B both exit; refusal, already-known and replace/cancel all work. The menu repeats, and the moves are kept after Save and Continue.
  - **Air Balloon:** given once, and the full-Bag case holds the gift until there's room.
  - **Text:** the new lines have no scrolls or glyph errors.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Copperhold Relay HQ B1F | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Copperhold Trainer School | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Copperhold Move Tutor House | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |

These replace the earlier rows for those three maps. Copperhold itself keeps R 8 and F 8: its placeholders are resolved, but the river seam and the earned pacing runs are still open.

## Badge 7: Copperline, Windbreak Village, the Clayturn Day Care and the Highmoor Gym juniors (2026-11-23)

Claude composed the layouts and did the wiring for Sol's audit ([Copperline](docs/badge7/COPPERLINE_LAYOUT.md), [Windbreak and the Day Care](docs/badge7/WINDBREAK_WIRING.md), [Clayturn](docs/badge7/CLAYTURN_DAYCARE_LAYOUT.md)). Neon drafted the four rooms and walked ROM `9686827e…1e87` with D-pad input (`.local/qa/neon-badge7-walk/`, 224 frames, 6 sheets). Four of five checkpoints passed.

- **Copperline (fail, now fixed):** Lis, with sight 3, walked into the one-tile pass to start her battle and stayed at (71, 17), blocking it until the map reloaded (`cl_15b_lis_blocks_pass.png`). ROM `7efcc852…43e6` cuts her sight to 1. Every traveller has to step on (72, 17) to leave the pass, so she still covers it and never moves. Neon's recheck on that ROM passed 3/3 (`.local/qa/neon-badge7-walk/lis-recheck/`). Eastbound, Lis triggers only at (72, 17) and stays at (73, 17). The pass is clear both ways after her battle. Westbound with her unbeaten, she triggers at (72, 17) and doesn't move.
- **Everything else on Copperline passed:**
  - the bridge, the high trail, the stairs, the lookout and its sign;
  - the PP Up (`0x278`) and the hidden Revive (`0x279`);
  - Rho's optional battle;
  - avoiding Thane, Wren, Avery, Rowan and Perrin;
  - both signs and the east seam.
- **Windbreak Village:**
  - Both seams were crossed both ways.
  - All 8 residents, both signs, all 3 houses and all 6 house NPCs were checked.
  - The canopy can be walked under. Its valance hides most of a sprite standing under it, as Slateport's does.
- **Old saves:** native saves standing on the old Copperline exit (41, 9) and on Highmoor's west edge (0, 14) Continue on walkable cells, walk on both ways, and pass a repeat Continue.
- **Clayturn and the Day Care:**
  - The moved fork sign and the Day Care sign read correctly.
  - Depositing two Pokémon shows both in the paddock.
  - After 487 steps the man moves to (38, 12) and gives the Egg.
  - Withdrawing a Pokémon costs ₽100 and leaves one in the paddock.
  - Save, Continue and a second Continue all work, and both Clayturn seams were crossed both ways.
- **Highmoor Gym:** both levers and Corwin's front can be reached with no junior fought. Each junior's sight line triggers its battle.
- **Text:** 26 dialogues were read with no third-line scrolls and no clipping.
- **Static checks:**
  - The validator passes on all 93 maps.
  - Legality finds 0 problems.
  - The assembly scan has no findings on any changed map.
  - The stitched Copperline → Windbreak → Highmoor render reads as one road (`.local/qa/claude-badge7/wire5/stitch-windbreak.png`).

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Copperline (84 × 26) | 8 | 8 | 8 | 9 | 9 | 9 | 9 | 9 |
| Windbreak Village | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Windbreak Watch House | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |
| Windbreak Hearth House | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Windbreak Bunkhouse | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |
| Clayturn Town (46 × 24) | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Clayturn Day Care | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Highmoor Gym | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |

**Why the 8s:**
- **Copperline:**
  - **T and V:** the saddle's two rock masses are square blocks with a repeated middle row, and the new ledge band is long and straight.
  - **W:** the river ran off the north edge into the woods with no bank. ROM `6b1de671…9d56` adds Route 119's native waterfall (lip `0BB`/`0B3`, body `0B9`, foam `02C`/`034`/`03C`) at (18–23, 0–4) between the gorge walls, so the river now starts from a fall. W stays at 8 until an mGBA frame shows the animation.
- **Windbreak:**
  - **T:** the stone rim's open south ends stop without an end cap. Emerald has no end piece for this rim.
  - **V:** the lawns either side of the lane are open. The lookout faces a rock face rather than a visible view.
  - **R:** an ambient through-town with no item, which is fine for this stop.
- **Interiors (R):** ambient homes with no rewards, as at Copperhold House.
- **Hearth House (V):** a small room built around one table.
- **Clayturn (V):** keeps its earlier 8, and the new plot doesn't change that.
- **Highmoor Gym (V):** keeps its earlier 8.

**Not exercised yet:** the Badge 7 earned pacing runs (running) and an mGBA frame of the new waterfall.

## Badge 8: the three-floor Signal Tower (2026-11-24)

Claude composed the floors and did the wiring for Sol's audit ([wiring](docs/badge8/TOWER_WIRING.md), [zoning](docs/badge8/ZONING.md)). Neon researched the native assemblies, drafted the crew teams, and walked ROM `a284fd34…2104` with D-pad input (`.local/qa/neon-badge8-tower-walk/`, 106 frames, 4 sheets). Six of the nine checkpoints passed outright. Two found defects, both fixed in ROM `2b9212c7…850c`, and one was a mistake in my brief.

- **Gate and story:**
  - Before the Summit Badge, HALE's trigger turns the player back to (13, 3), and 2F can't be reached.
  - After Corwin, HALE and LARK both battle as required: HALE at (13, 2), LARK when the player reaches (10, 7) on the catwalk.
  - The reset lights the console (`0x004` → `0x005`). Pell gives the survey. The 2F board and the 1F log both switch state. Highmoor's east gate opens into Cloudstep.
- **Optional:**
  - VERA, OTTO, BRANT and ASTRID can each be skipped on the main route, and each one's sight line starts its battle.
  - The Magnet (`0x27A`) and the hidden Ultra Ball (`0x27B`) persist through Continue.
- **Old saves:** a native Badge 7 save inside the old room at (11, 8) resumes in place. One at (11, 9), now under the east desk, resumes at (7, 9). Both keep the party, and both show the lit console and Pell's Cloudstep line.
- **Defects fixed in `2b9212c7…850c`:**
  - The storm-watch rota put three lines in one text box, so the third line never appeared. It's now split with `\p`.
  - With a full Bag, the Magnet ball did nothing and showed no message. It now uses the native `finditem`. Copperline's PP Up had the same silent `giveitem` pattern from Badge 7 and gets the same fix.
- **My mistake in the brief:** Continue keeps a saved cell that is still walkable. Only a blocked cell moves to the map's Continue cell. The wiring doc now says so.
- **Parity:** at HALE and LARK, the starter was the top level or tied for it: Grotle 29/29 and Braixen 33/33. Neon's Turtwig party whited out to VERA, an optional fight. The Fennekin party beat all four optional trainers.
- **Static checks:** the validator passes on all 95 maps with no new advisories. Legality finds 0 problems.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Signal Tower 1F | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Signal Tower 2F | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |
| Signal Tower 3F | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |

**Why the 8s:**
- **1F (V):** the storm desk and the paired chart tables sit close to the Space Center's own arrangement.
- **3F (V):** the floor south of the receiver bank is open steel with only the survey table and the rota bench.
- **R on 1F and 2F:** the Ultra Ball and the Magnet are placeholders until Sol's item pass.
**Recheck on `2b9212c7…850c` (Neon, `.local/qa/neon-badge8-tower-recheck/`, 21 frames):** all four checkpoints pass, so F on 2F and 3F rises to 9.
- The rota shows four full boxes, with nothing clipped.
- With a full Items pocket, the Magnet and Copperline's PP Up both show the native "Too bad! The BAG is full..." message, and the flag and the ball stay. With one slot free, each is obtained and stays gone after Continue.
- The 2F board and the 1F log read the same as on `tw2`.

## Badge 8: the longer Cloudstep Path (2026-11-24)

Claude composed the extension and wired it for Sol's audit ([wiring](docs/badge8/CLOUDSTEP_WIRING.md)). Neon walked ROM `2fa6fa06…88a9` with D-pad input (`.local/qa/neon-badge8-cloudstep-walk/`, 61 frames, 4 sheets). Every gameplay checkpoint passed. One visual defect was fixed in ROM `a1eb2225…36bf9`, and Neon rechecked it there (`.local/qa/neon-badge8-continue-recheck/`).

- **Route:**
  - The trail runs straight east from Tess along rows 14–15, through the old exit, which is now ordinary trail.
  - It climbs the white stone stairs at (62–63, 12) and crosses the snowfield's switchback.
  - It goes down the stairs at (78–79, 12) and out the lane to Coldrun.
- **Seam:** Cloudstep (83, 14) → Coldrun (0, 18), and Coldrun (0, 19) → Cloudstep (83, 15). The path and the tree pairs line up on both sides, and the camera edges are clean. Coldrun's layout didn't change. Only its offset moved, from +10 to +4.
- **Required:**
  - Siv's battle starts from either stair.
  - The starter was the top level or tied for it at Tess and Siv: Braixen 35/35.
  - Neon's Turtwig party beat Tess at 29/29 but lost to Siv without healing. That run was diagnostic.
- **Optional:**
  - Torin, Yara, Maeve, Leif and Sonja can each be skipped on the main route. Each one's sight line starts the battle, and all five were beaten at parity.
  - The meadow loop and the old north side trail both return to the main trail. The meadow grass gives Cloudstep's encounters.
- **Items:**
  - The cairn ball shows the native full-Bag message, then is collected with a free slot.
  - The hidden Hyper Potion is collected.
  - Both stay collected after Continue.
- **Old saves:** saves from `tw3` at (40, 8) and (41, 9), on the old exit, and at Coldrun (0, 18) all resume in place and cross the seam both ways.
- **Defect fixed:** the cairn at (79, 5) used `0x2DC`, which draws as flat snow on its own, so the sign seemed to sit on an empty cell. It's now the native crag spike `0x2D8`. Neon confirmed the crag shows and is solid on `cs5`.
- **Static checks:** the validator passes on all 95 maps with no new advisories, including the new Siv-coverage and cairn checks. Legality finds 0 problems.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Cloudstep Path | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |

**Why the 8s:**
- **V:** the snowfield between the snow blocks is open, plain white. Its upper tier repeats the west tier, although the two are never on screen together. At the exit, Cloudstep's east sign and Coldrun's entrance sign can both show in one frame.
- **R:** Sol chose Icy Rock for the cairn in place of my placeholder Never-Melt Ice. It isn't installed yet.

## Badge 8: the Coldrun Gym juniors and Sol's calls (2026-11-24)

Claude placed and wired four optional juniors in the existing 21 × 18 Gym, with no walkable cell changed. Sol's balance and item calls went in at the same time: Mina gives TM Brick Break after the pressure log, the guide gives a FIGHTING and ELECTRIC hint, and the Cloudstep cairn gives Icy Rock. Neon walked ROM `ea5afc46…6bf9` with D-pad input (`.local/qa/neon-badge8-gym-walk/`, 78 frames, 4 sheets). Every checkpoint passed.

- **Avoidable:** with all four juniors unbeaten, the guide, both intake signs, the footbridge and Petra were all reached without entering a junior's sight.
- **Juniors:**
  - Each one's sight line starts the battle: Vail from (12, 5), Ross from (3, 5), Neve from (17, 14) and Elsie from (3, 14).
  - All four were beaten with the starter at the top level or tied for it, at Delphox 37–38.
  - The repeat talks give each junior's after-battle line.
- **Petra:**
  - Beaten at parity on the third try, Delphox 42/42, after 36 wild wins in Cloudstep's meadow. The first two tries, at 38/38 and 40/40, were losses.
  - Then the badge and Ice Beam, followed by Save and Continue twice on the Gym floor.
  - This is a pacing reading for Sol's balance call, not a map defect. It's logged for the Badge 8 earned pacing runs.
- **Mina:**
  - On a fresh talk she gives the log, then the TM.
  - With a full TM pocket she keeps the TM and the flag stays clear. The next talk gives it.
  - A `cs5` save that already had the log gets the TM on the next talk.
  - Her repeat line hasn't changed.
- **Text:** no line in the 78 frames is clipped.
- **Static checks:** the validator passes on all 95 maps, including the new check that the juniors can be avoided. Legality finds 0 problems.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Coldrun Gym | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |

The juniors stand in the four corners the Gym already had, by the two intakes and at either end of the upper hall, so each one adds a fight without blocking the bridge or the intakes.

## Moor Road, with the Highmoor and Bellmouth mouths (2026-11-24)

Claude composed and wired the route under the extended arrangement, for Sol's audit ([wiring](docs/sideroutes/MOOR_ROAD_WIRING.md), [zoning](docs/sideroutes/MOOR_ROAD_ZONING.md)). Neon researched the native moorland assemblies, drafted the six teams, and walked both builds with D-pad input.

- **First walk, ROM `1ce346a2…d561`** (`.local/qa/neon-moor-walk/`, 84 frames): everything passed except two defects, both fixed in `db7f5bc`.
  - **The drovers' gate shut again after Continue.** At x 39 it sat inside the view that Bellmouth's connection snapshots when the player crosses. `MoveMapViewToBackup` pasted the closed tiles back over `ON_LOAD`'s reopening. The gate now sits at x 33, ten cells in, at the head of a tree-lined drove lane.
  - **Garbled tiles across the east seam.** Moor Road was on Fortree, so Bellmouth's Slateport pavement and building drew as garbage. The route now shares General + Slateport with both towns. Its stones are General's 2 × 2 rock, and its cliff ends are primary tiles.
- **Re-walk, ROM `b0868221…f2d3`** (`.local/qa/neon-moor-rewalk/`, 32 frames): every checkpoint passed.
  - The gate is closed from Bellmouth before the badge.
  - Unlatching it, then Continue on either side of the seam, leaves it open both times.
  - Both seams are clean both ways, with no garbled or wrong-palette tile.
  - The outlook shows Bellmouth's harbor, quay and moored boat.
- **Carried from the first walk, unchanged by the fix:**
  - The warden holds the north gap until the Summit Badge.
  - The pen, the ring, the far bank, the outlook spur, the ledge shortcut and its stairs back, and the rough-grass flat all return to the main track.
  - All six trainers can be skipped, start their battles from their sight lines, and were beaten.
  - All three items work, including the full-Bag case, and stay collected after Continue.
  - Wild Mudbray Lv. 36 appeared in the grass.
  - Old `g1` saves in Highmoor and Bellmouth resume in place.
  - No text is clipped.
- **Static checks:** the validator passes on all 96 maps with no new advisories, including the new gate stages. Legality finds 0 problems.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Moor Road | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Highmoor Town | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Bellmouth City | 9 | 9 | 9 | 9 | 8 | 9 | 9 | 9 |

**Why the 8s:**
- **Moor Road (V):** the upper moor and the ring's clearing are wide, plain grass, and the tarn is a hard rectangle.
- **Moor Road (R):** the Star Piece, Sharp Beak and Revive are placeholders until Sol's item pass.
- **Highmoor (V, R):** carried from its rebuild. The new south lane is a clean two-wide cut through whole tree pairs.
- **Bellmouth (R):** carried. Its new west track continues the street past the pavement caps, and the edge trees were re-paired so none is split.

## Slice 5A: Coldrun Pass, the pass tunnel and Crown Landing (2026-11-24)

Claude composed and wired batch 5A under the extended arrangement, for Sol's audit ([wiring](docs/slice5/WIRING_5A.md), [zoning](docs/slice5/ZONING.md)). Neon researched the native assemblies, drafted the nine teams, and walked ROM `66fed378…d190` with D-pad input (`.local/qa/neon-s5a-walk/`, 124 frames, 6 sheets). Every checkpoint passed.

Before the walk, the validator caught four of my own mistakes, all fixed before `a3`:
- The crew stood one cell inside the snowfield, so the player could walk round him.
- The falls and pool were walkable, which bypassed SANDER.
- Lilycove's mixed elevations cut off the chart house and made its roof walkable.
- The arrival nook let the player bypass FINN.

Victor caught two more on the first Crown Landing draft:
- The copied department store had no roof. It now sits against the top edge the way Lilycove uses it, and the composer asserts that no walkable cell near it lets the camera show past its top.
- The chart house had lost its side walls. It now keeps them, framed by tree pairs.

- **Gate:**
  - Before the Glacier Badge, the crew at (2, 17) and the fence at (2, 18) hold the pass. The seam with Coldrun's new east lane is clean both ways.
  - With the badge he's gone. SANDER battles from either stair, at starter parity: Delphox 42/42.
  - The falls and pool can't be walked on.
- **The tunnel:**
  - The bend goes round the boulder wall, from the west exit to the east exit.
  - CASPER and KIRSTY can be skipped.
  - Wild Hariyama Lv. 42 and Golbat Lv. 41–43 appeared.
- **Crown Landing:**
  - **FINN:** he battles on the road from the mouth. The shortest-path attempt at 42/42 lost to his Lv. 44 Pelipper and whited out cleanly. After the optional fights the rematch won at 45/45 with no wild training. That's a balance note for Sol.
  - **The clinic:** it heals and is the whiteout point after a tunnel loss. Save and Continue work.
  - **IONA:** her scene sets the clearance flag, her repeat line works, and the flag survives Continue.
  - **Other checks:** the dockhand's two lines and all four signs pass, and the store's top edge never enters the camera from rows 7–8.
- **Optional fights and items:**
  - All seven optional trainers can be skipped, and each one's sight line starts the battle. Each was beaten at parity.
  - The four items work, including the full-Bag case, and stay collected after Continue.
- **Old saves:** `mr2` saves in the Coldrun clinic and on the east bank load and walk through to Crown Landing.
- **Text and tiles:** across 124 frames, no text is clipped and no tile is garbled.
- **Note for 5B:** the ferry office's doorway (41, 37) is a walkable recess with no warp yet. There's no softlock. 5B adds the warp.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Coldrun Pass | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Pass tunnel | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Crown Landing | 9 | 8 | 9 | 9 | 8 | 9 | 8 | 9 |
| Crown Landing clinic | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Crown Landing chart house | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Coldrun Village | 8 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |

**Why the 8s:**
- **Coldrun Pass (V):** the snowfields are wide and plain between the snow blocks.
- **Pass tunnel (V):** a single room with a boulder bend.
- **Crown Landing (V):** open grass between the avenue blocks, and the sea is a flat band below one cliff row.
- **Crown Landing (F):** five doors don't open until 5B, and the ferry doorway is walkable with no warp.
- **R on all three:** the items are placeholders, and the hub's services arrive in 5B.
- **Chart house (V):** the Oceanic Museum furniture is unchanged.
- **Coldrun Village (T):** the snow edge at x 37 simply stops above and below the new lane, with no end piece. The rest is carried from its review.

## Slice 5B: Crown Landing's hub (2026-11-24)

Claude wired the six interiors and the town's residents under the extended arrangement ([wiring](docs/slice5/WIRING_5B.md)). Neon walked ROM `e063e9e3…6ac1` with D-pad input (`.local/qa/neon-s5b-walk/`, 137 frames, 4 sheets). Every checkpoint passed with no issues.

- **Doors:** all six work both ways, and Save and Continue inside the tutor house returns cleanly.
- **Late market:** both counters buy and sell. The walled-over elevator and escalator are solid wall with no warp. The native "1F" floor mat stays as a harmless cosmetic note.
- **Tutor house:** the Move Deleter, on Emerald's script, deleted three moves in turn and refused the last one.
- **Changing lines:** the ferry clerk, the lamp keeper and the fisher each change after Iona's clearance.
- **Battle hall:** its back doors don't warp anywhere.
- **Residents:** none of the eight new outdoor residents blocks a door, the stairs, the avenue or the quay. The high road stays at least two cells wide, and three past FINN.
- **Old save:** an `a3` save loads, and every new door works.
- **Text and tiles:** no text is clipped and no tile is garbled in any of the six rooms.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Crown Landing (re-score) | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| Late market | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Tutor house | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Ferry office | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| Battle hall preview | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| House A | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |
| House B | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 |

**Why the 8s:**
- **Crown Landing:** F rises to 9 now that every door works. V and R stay at 8: the grass is still open in places, and the items and market stock are placeholders.
- **The interiors (V):** each is a native Emerald room with its furniture unchanged. That's queued for the final polish pass.

**Phase 4 is complete:** all 44 pieces are built, walked and scored at 8 or higher.

## Phase 4 gameplay audit (Sol)

Audit ROM SHA-256 `986cb52861a472ea54f4a170af77c17c09a076ec249aa71e89781f3e10933956`. [ROM](.local/qa/sol-phase4-audit/final/pokeemerald.gba) · [ELF](.local/qa/sol-phase4-audit/final/pokeemerald.elf) · [Build log](.local/qa/sol-phase4-audit/build-final.log)

- **IDs and progression.** Compared Badge 7, Badge 8, Moor Road and both Slice 5 batches with the pre-wiring revision. Group 75 appended maps 88–106, layout IDs 874–892, trainer IDs 949–990, defeat flags `0x4AD`–`0x4D6`, and event flags `0x278`–`0x287`. Existing IDs and warp slots retain their values. The validator passed 107 maps, including reciprocal warp targets, seam offsets, badge gates, both Day Care attendants, and both market counters. The trainer legality scan reported zero problems. [ID check](.local/qa/sol-phase4-audit/ids.log) · [Validator](.local/qa/sol-phase4-audit/validator-resume.log) · [Trainer legality](.local/qa/sol-phase4-audit/legality.log)
- **Old saves and Continue.** The final ROM passed the Signal Tower migration cases, including HALE once on load, a walkable pending coordinate, a blocked pending coordinate, and pending warps by slot. Moor Road previously sent a save standing on the opened gate back to `(20, 2)`. Normal and pending-coordinate Continue now keep `(33, 72)` and `(33, 73)` when the latch flag is set. Both cells survived two native Continue cycles and remained traversable. Older Coldrun clinic and east-lane saves reached Crown Landing, and the old Crown Landing save reached all six new interiors. [Tower](.local/qa/sol-phase4-audit/continue-final.log) · [Moor Road](.local/qa/sol-phase4-audit/gate-resume.log) · [Coldrun](.local/qa/sol-phase4-audit/pass-migration.log) · [Crown Landing](.local/qa/sol-phase4-audit/crown-resume.log)
- **Rewards.** Approve the Signal Tower Magnet for late-game Electric coverage and the hidden Ultra Ball for a catch. Keep Moor Road's Star Piece at the stones, Sharp Beak on the outlook, and hidden Revive. Keep Coldrun Pass's Max Ether, Full Heal and hidden Revive as supplies for the crossing, and the tunnel's Dragon Fang in the side chamber. Cloudstep keeps the meadow Hyper Potion and the cairn Icy Rock. The earlier item walks verified pickup and persistence, including the indicated full-Bag cases. [Signal Tower](.local/qa/neon-badge8-tower-walk/REPORT.md) · [Moor Road](#moor-road-with-the-highmoor-and-bellmouth-mouths-2026-11-24) · [Cloudstep](.local/qa/neon-badge8-cloudstep-walk/REPORT.md) · [Coldrun Pass](.local/qa/neon-s5a-walk/REPORT.md)
- **Market.** Approve the first counter's balls and travel supplies, and the second counter's X items and Dusk Stone. Bought an Ultra Ball and a Dusk Stone on the final ROM. The Dusk Stone is for Lampent's planned evolution, and Litwick's encounter stays on the roster plan. [Market walkthrough](.local/qa/sol-phase4-audit/crown/summary.json) · [Roster plan](docs/POKEDEX_ROSTER_PLAN.md)
- **Encounters.** Approve the Moor Road grass table at Lv. 34–37 and Cloudstep's grass table at Lv. 32–38. The snowy stretch and outdoor Coldrun Pass remain clear walking routes. The Pass Tunnel has Gible at Lv. 41–43 in its 1% slot. A natural Lv. 42 Gible appeared on the final ROM. The compiled Dex preserves entries 1–120 and appends Gible, Gabite and Garchomp as 121–123. Capture and evolution of the new line are untested. [Availability](docs/AVAILABILITY.md) · [Compiled table and Dex](.local/qa/sol-phase4-audit/wild.log) · [Gible encounter](.local/qa/sol-phase4-audit/pass/frames/gible_pass_tunnel.png)
- **Balance.** Roan keeps Close Combat on his optional Staraptor. Sonja keeps her existing set, and mandatory Lark keeps Keen Eye. Petra's Walrein drops from Lv. 44 to 42. The final mGBA recheck won at 37/37, and an earlier run on the same team data lost at 38/38 before winning at 40/40 after meadow training. Finn's Pelipper uses Water Pulse in place of Surf. The shortest-route party still lost at 42/42 in a replay, and an earned party with the encounter reset on a disposable save won at 46/46 on the final ROM. [Petra final](.local/qa/sol-phase4-audit/petra-resume.log) · [Petra earlier replay](.local/qa/sol-phase4-audit/petra.log) · [Finn shortest-route diagnostic](.local/qa/sol-phase4-audit/pass.log) · [Finn earned-party replay](.local/qa/sol-phase4-audit/finn-resume.log)
- **Day Care.** Three engine regression tests cover regular Ability fallback, both split families, and Everstone form inheritance. Neon's baseline walk passed all six checkpoints, and the final ROM passed the same suite. The recheck covered pending-Egg Continue, full-party refusal and pickup after freeing space, attendant reset, a Lv. 1 Mudbray hatch, the withdrawal fee and move replacement, and two pre-Day-Care saves. The text scan found no clipped lines in 75 dialogue frames. [Tests](.local/qa/sol-phase4-audit/daycare-tests.log) · [Baseline walkthrough](.local/qa/neon-daycare-walk/REPORT.md) · [Final ROM results](.local/qa/sol-phase4-audit/daycare/summary.json) · [Mechanics](docs/TECHNICAL_ARCHITECTURE.md#clayturn-day-care)
- **Story drafts.** Walked Finn's encounter and repeat dialogue, and Iona's first and repeat scenes. Iona sets clearance `0x287`, which survives two native Continue cycles. The ferry clerk, lamp keeper and fisher respond to it. The drafts are ready for Claude's edit and map review. [Dialogue frames](.local/qa/sol-phase4-audit/dialogue-check.png) · [Continue](.local/qa/sol-phase4-audit/iona-continue.log) · [Story plan](docs/STORY.md#story-beats)

Run the complete earned Badge 8 pacing matrix with Phase 5's route and wild-level pass, after fixing the new Leader and junior curve. Log the starter level and party maximum at turn one for HALE, LARK, SIV, TESS and PETRA across all three starters with Exp. Share on and off. Extend that check through SANDER and FINN. Compare shortest-path and optional-fight routes and count any training. Use those arrivals when setting the League's teams. [Gym-curve scope](docs/ROADMAP.md#gym-curve-closer-to-emerald-victor-2026-11-23)

## Claude's review of Sol's Phase 4 audit (2026-11-26)

I checked Sol's audit ROM `986cb528…3956` and its evidence. Sol approved every placeholder reward and the market stock, and the Cloudstep cairn now holds Icy Rock. So the R scores that were held at 8 for placeholders rise to 9. No layout, event coordinate or warp slot changed.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Signal Tower 1F | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Signal Tower 2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Cloudstep Path | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Moor Road | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Coldrun Pass | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Pass tunnel | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |
| Crown Landing | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 |

- **V stays at 8** for the reasons given in each map's own review.
- **Moor Road's tarn is walkable water.** The [Surf zoning](docs/phase5/SURF_ZONING.md#3-water-that-can-be-walked-on-my-defects) found it, and it will be fixed in Surf batch S1. Moor Road's score stands until then, because the player can't Surf yet.
- **Dialogue.** I edited Sol's drafts for Finn at Crown Landing and Iona's clearance scene. Every paragraph now fits in two lines, because the draft frames showed third-line scrolls. Iona's Wingull line was also reworded so it doesn't contradict itself. The voice and the story beats are unchanged. **Still to do:** read the revised lines in mGBA on a new build.

# Development log

Entries before the 2026-11-18 naming pass use the original names. Breakwater Reach is now Seabell Town, Brackish Path Route 1, Lantern Station Lantern Center, Lantern Causeway Route 2, Saltwick Saltbloom Town, Tide Caves Tidepool Cave, and Fenrow Reedbud Town. Sedge is now Professor Larch, Tern is Finn, Neri is Nora, and Mica is Gemma. Map IDs such as `MeridianBreakwater` and `MeridianSaltwick` keep the original names for save compatibility.

## 2026-12-01 · Phase 7 patch round trip

A clean build from expansion 1.17.2 reproduced the shared ROM and ELF byte for byte after the integration patch captured two shared-engine edits. The Ash-Greninja back sprite uses its existing 56 × 56 size, and the inherited Slateport shipyard border keeps the exact bytes already linked into the reference. The content validator passed all 144 maps, and headless mGBA reached the New Game menu. [Rebuild instructions](TECHNICAL_ARCHITECTURE.md#rebuild-from-scratch) · [Comparison evidence](../.local/qa/sol-p7-roundtrip/REPORT.md)

## 2026-11-19 · Reedbud and Cinder Gym juniors

Each Gym now has three juniors. The expansion curve reads the four budgeted teams from the registered trainer data. All four use legal Gen 9 level-up moves and abilities from the pinned engine. [Legality audit](../.local/qa/reedbud-cinder-juniors-sol/legality.log)

| Junior | Standing cell, sight | ID, defeat flag | Party |
| --- | --- | --- | --- |
| Sorrel | (6, 5), right 5 | 911, `0x914` | Lotad 12, Budew 13 |
| Mallow | (11, 14), left 2 | 912, `0x915` | Shroomish 13, Grotle 14 |
| Pyra | (12, 8), left 4 | 913, `0x916` | Numel 16 |
| Clay | (12, 5), left 3 | 914, `0x917` | Growlithe 16, Torkoal 17 |

Muted mGBA runs from prepared saves entered both Gyms through their normal doors. All four sprites drew, all four trainers triggered at maximum sight range, and all four defeat flags and repeat lines persisted through Continue. Native saves from the previous build on the four new standing cells resumed and could step away. [Reedbud frames](../.local/qa/reedbud-cinder-juniors-sol/reedbud-junior-frames.png) · [Cinder frames](../.local/qa/reedbud-cinder-juniors-sol/cinder-junior-frames.png) · [Older saves](../.local/qa/reedbud-cinder-juniors-sol/legacy.log)

Reedbud's column 8 clears Mallow, and the far east perimeter at x 16 clears Sorrel. The test reached and started Isla's battle with all juniors unfought. In Cinder, all three lower lanes were blocked with both shutters closed. Pyra triggered after opening the lower shutter while the upper shutter was still closed. The middle hall allows a walk around Pyra via x 7, and x 8 clears Clay above the open upper shutter. This route started Tilda's battle with all juniors unfought. Leader checks ended at battle entry. [Reedbud walk](../.local/qa/reedbud-cinder-juniors-sol/reedbud.log) · [Cinder shutters and walk](../.local/qa/reedbud-cinder-juniors-sol/cinder.log)

All 69 maps passed validation, and the regenerated availability report matched the checked-in report. ROM SHA-256 `72fb94f3554f9788c5d9f42770835611d51ef6b96ef4c4d4ba636039841a6615`. [Validator](../.local/qa/reedbud-cinder-juniors-sol/validator.log)

## 2026-11-19 · Saltbloom Gym juniors

Hiker Ellis (909, flag `0x912`) faces east at (5, 5) with four tiles of sight. Picnicker Nava (910, flag `0x913`) faces west at (15, 8) with two. Ellis moved one row south with Claude's approval so the east corridor can turn along row 4 after the restored dais closed the row 3 approach. Cole stays in the middle. Ellis brings Lv. 8 Roggenrola and Rockruff. Nava brings Lv. 9 Binacle and Geodude. Both use the planned two-Pokémon budget with Gen 9 level-up moves and normal abilities. The expansion curve reads these teams from the registered trainer data. [Legality audit](../.local/qa/saltbloom-juniors-sol/legality.log)

In mGBA, both sprites drew fully. Walking into (9, 5) and (13, 8) triggered the respective battles at maximum sight range. Both corridors reached Gemma with the opposite junior still available. Defeat flags and repeat dialogue persisted through Save and Continue. Saves made on the prior build at both new trainer cells resumed and could move away. All 69 maps passed validation and the availability report matched. ROM SHA-256 `34e6cd7e93de83bbc92d71f7594d279e9085a1a97a2183617c94189dd399ed58`. [Corridor frames](../.local/qa/saltbloom-juniors-sol/corridors.png) · [Controller checks](../.local/qa/saltbloom-juniors-sol/controller-final.log) · [Validator](../.local/qa/saltbloom-juniors-sol/validator-final.log)

Started a fresh Fennekin opening with Exp. Share off and beat all nine route trainers between Seabell and Saltbloom. After Cole and a clinic heal, copied that native save into three branches and loaded each on the final ROM. Fennekin stayed Lv. 11 and Wingull Lv. 3 throughout. Shellos earned all the junior battle EXP. Healed before recording each arrival.

| Checkpoint | Shellos | Potions |
| --- | --- | --- |
| After Cole, before the new juniors | Lv. 8 (612 EXP) | 2 |
| At Gemma after Ellis | Lv. 9 (792 EXP) | 2 |
| At Gemma after Nava | Lv. 9 (841 EXP) | 1 |
| At Gemma after both | Lv. 10 (1,011 EXP) | 1 |

The both-juniors branch beat Roggenrola and Rockruff before Binacle stopped the first attempt. A Lv. 7 Makuhita from Tidepool Cave and a Potion restock got the party through the rematch with two Potions used. No dedicated grinding. Native Continue restored the badge, Rock Tomb and all three junior defeat flags. The single-junior runs stopped at arrival. [Shared checkpoint](../.local/qa/saltbloom-juniors-sol/opening/gym-prep.log) · [West](../.local/qa/saltbloom-juniors-sol/opening/west-final.log) · [East](../.local/qa/saltbloom-juniors-sol/opening/east-final.log) · [Both](../.local/qa/saltbloom-juniors-sol/opening/both-final.log) · [First attempt](../.local/qa/saltbloom-juniors-sol/opening/gemma-final.log) · [Rematch](../.local/qa/saltbloom-juniors-sol/opening/rematch-final.log) · [Continue](../.local/qa/saltbloom-juniors-sol/opening/continue-final.log)

## 2026-11-19 · Fennekin opening after the Lantern Bridge expansion

Started a blank save in muted mGBA with Fennekin and Exp. Share off on Route 2 build `2f1e0ad`, ROM SHA-256 `6f15ae7c338a490357a1c85f51cc8fe5390cb516ab588f84bf54305eb97e1bb2`. Caught Lv. 2 Wingull on Route 1 and Lv. 7 Shellos with Lantern's Old Rod in both runs. Beat all five Route 2 trainers on the expanded build, including Fern, Rill and Walt, read both gauges and reported to Nora. Both first-arrival checkpoints are in front of Gemma after beating Cole and healing at Saltbloom Clinic.

| Route 2 build | Fennekin | Shellos | Wingull | Potions on first arrival |
| --- | --- | --- | --- | --- |
| 48 × 30, two trainers (`c9c1e0d`) | Lv. 10 (681 EXP) | Lv. 8 (576 EXP) | Lv. 2 (8 EXP) | 1 |
| 66 × 30, five trainers (`2f1e0ad`) | Lv. 10 (612 EXP) | Lv. 9 (839 EXP) | Lv. 2 (8 EXP) | 3 |

Shellos beat Roggenrola on both first attempts, and Rockruff stopped both parties. On the longer route's rematch, Fennekin entered at Lv. 10, Shellos at Lv. 9, Wingull at Lv. 2 and the newly caught Tidepool Cave Makuhita at Lv. 7. Makuhita weakened Rockruff with Arm Thrust before fainting. Shellos finished Rockruff and Binacle, using three Potions against Binacle. No dedicated grinding was needed.

The expanded run had two Route 1 whiteouts, against Bram and Kitto, and one on Route 2. Walt's Binacle knocked out Shellos, then Lena beat the depleted party. After healing at Lantern, Shellos returned and beat Lena. This guided run used different battle rolls, catch timing and experience distribution from the baseline. It shows the arrival levels for two runs. To measure the effect of the three new fights alone would require controlling those differences.

Native Continue restored the Shoal Badge, Rock Tomb, Old Rod, survey and trainer progress, and the Exp. Share setting. Gemma's post-badge dialogue and the clinic visit passed. [New Game](../.local/qa/route2-opening-sol/start.log) · [Route 1](../.local/qa/route2-opening-sol/route1.log) · [Route 2](../.local/qa/route2-opening-sol/bridge.log) · [First Gym attempt](../.local/qa/route2-opening-sol/gym.log) · [Cave catch](../.local/qa/route2-opening-sol/cave.log) · [Rematch](../.local/qa/route2-opening-sol/rematch.log) · [Continue](../.local/qa/route2-opening-sol/continue.log)

## 2026-11-19 · Lantern Bridge expansion

Integrated the 66 × 30 Route 2 layout. All 1,440 original cells preserve collision and elevation after shifting 18 columns east. Both existing trainers, both gauges and both direction signs moved with the original road. Three optional battles use Gen 9 legal parties. Fern's marsh sight line catches the player in the reeds. Rill and Walt are talk-to battles. Walt stands on sand at (42, 6), one tile south of the handed-off water cell.

Older Route 2 saves and pending warps shift 18 columns east once. A save from old sandbar cell (24, 6) resumes at (42, 7) to clear Walt's standing tile. Native Continue verified saves at both old seams, both gauges and the sandbar, then resaved without a second shift. Party, Bag and progression flags carried forward. New Game marks the migration complete. [Older saves](../.local/qa/route2-wiring-sol/legacy.log)

The Oran and Cheri trees use the pinned engine's native berry interaction. The plot seeds once per save when first entering the route. Harvested both trees and replanted an Oran Berry in mGBA. Continue preserved the empty and replanted plots. The inlet produced an Old Rod encounter from (13, 12). Walked both seams in both directions, won all five trainer battles, and completed the survey with Nora from the shifted gauges. All 69 maps passed validation. The regenerated availability report matched the checked-in report. The fresh opening run below is the baseline for the shorter Route 2. ROM SHA-256 `6f15ae7c338a490357a1c85f51cc8fe5390cb516ab588f84bf54305eb97e1bb2`. [Walk](../.local/qa/route2-wiring-sol/walk.log) · [Fishing](../.local/qa/route2-wiring-sol/inlet.log) · [Replant](../.local/qa/route2-wiring-sol/replant.log) · [Validator](../.local/qa/route2-wiring-sol/validator.log)

## 2026-11-19 · Fresh opening through Gemma

Started from a blank save in muted mGBA on ROM SHA-256 `b66aab189b5e4fd8fbe1744cccbdceda1f9d6e7ac11ec57d123f22008d831edd` (`c9c1e0d`). Chose Fennekin and left Exp. Share off. Used a guided controller run with native captures, battles, purchases and saves.

| Checkpoint | Party | Pacing |
| --- | --- | --- |
| Lantern arrival | Fennekin 8, Wingull 2 | Beat Finn and all four Route 1 trainers. Caught Wingull on Route 1. Went into Fisher Bram after Molly with Fennekin at 7/24 HP and a whiteout sent the party home. Beat Bram from full health on the retry, using three Potions. |
| Saltbloom arrival | Fennekin 10, Shellos 7, Wingull 2 | Healed in Lantern, got the Old Rod, then hooked and caught Shellos off the jetty. Read both gauges, beat Ollie and Lena, and reported to Nora. Shellos fainted against Lena's Tympole. |
| First Gemma attempt | Fennekin 10, Shellos 8, Wingull 2 | Bought five Potions and spent four on optional Cole. Healed before the leader. Shellos beat Roggenrola, then Rockruff stopped the party. |
| Second Gemma attempt | Fennekin 11, Shellos 8, Makuhita 8, Wingull 2 | Caught Makuhita in Tidepool Cave and won one wild battle on the way out. Restocked and healed. Shellos beat Roggenrola and finished Binacle. Makuhita took out Rockruff with Arm Thrust. The win used three Potions and Makuhita was the only faint. |

The Old Rod supplied a useful Gym answer without a cave trip before the first attempt. The new Route 1 fights supplied experience for Fennekin and one early recovery trip. Shellos joined after those fights and got its pre-Gym trainer experience from Cole. One early catch, one fishing catch and all pre-Gym route trainers still left this Fennekin party needing a Fighting answer for Rockruff. No dedicated grinding was needed. The route test deliberately took optional battles and covers one starter and one sequence of battle rolls.

A native Continue restored the Shoal Badge, Rock Tomb, Old Rod, trainer flags and survey flags. The player spoke to Gemma again, walked out and healed at Saltbloom Clinic. [New Game](../.local/qa/lantern-opening-sol/start.log) · [Route 1](../.local/qa/lantern-opening-sol/route1.log) · [Fishing and Route 2](../.local/qa/lantern-opening-sol/bridge.log) · [Gym](../.local/qa/lantern-opening-sol/gym.log) · [Cave detour](../.local/qa/lantern-opening-sol/cave.log) · [Continue](../.local/qa/lantern-opening-sol/continue.log)

## 2026-11-19 · Route 1 pond nook

A hidden Antidote sits at the base of the tree at (19, 3), reached from the reopened north bank. It uses the engine's hidden-item interaction and permanent flag `0x266`. Muted mGBA checks walked from the road to the tree and back. A full Bag left the Antidote available. After pickup, repeat interaction and native Continue awarded no duplicate. All 69 maps passed validation. ROM SHA-256 `b66aab189b5e4fd8fbe1744cccbdceda1f9d6e7ac11ec57d123f22008d831edd`. [Pickup and Continue](../.local/qa/route1-nook-sol/pickup.log) · [Full Bag retry](../.local/qa/route1-nook-sol/full-bag.log)

## 2026-11-19 · Route 1 expansion and Center move

Integrated the 56 × 28 Route 1 layout. Added Kitto and Fisher Bram as optional trainers with legal Lv. 5 Gen 9 teams. The Lantern Center keeps its interior map, heal location, scripts, and both exit slots. The new town door opens at slot 0.

Muted mGBA checks crossed the Seabell, Lantern and Route 2 road seams and the Route 1–Lantern beach seam in both directions. Both trainer sight lines started battles off the main road. Repeat dialogue, the one-way ledge, the relocated Potion, keeper dialogue, nurse healing, the PC menu and both Center exits passed. Old Rod fishing worked on the Route 1 coast. The preserved pond bank rejected casts where tested. All 69 maps passed validation, and the regenerated availability report matches the checked-in copy. [Walk](../.local/qa/route1-wiring-sol/walk.log) · [Route render](../.local/qa/route1-wiring-sol/maps/MeridianBrackish.png) · [Validator](../.local/qa/route1-wiring-sol/validator.log)

Native saves in Route 1's former east section resumed at (24, 12). The west-side and Center saves kept their positions. Pending Continue, a second save in the rebuilt area, and a whiteout with the old Center as the heal point all passed. ROM SHA-256 `e8c0193d23b4fc5b0089c6a71f80d068455284c81ee41e034791ea51a335588d`. [Older saves](../.local/qa/route1-wiring-sol/legacy.log) · [Whiteout](../.local/qa/route1-wiring-sol/whiteout.log)

## 2026-11-19 · Lantern Town wiring

Registered Lantern Town as map 75:65, followed by its three houses at 75:66–68. The current Route 1 and Route 2 connect through the town. The new Center door reserves slot 0. The original Route 1 Center remains open pending the resize and Continue migration.

Muted mGBA checks crossed the road seams in both directions, used both exit mats in each house, read all eight residents and both sides of the signal lamp, and verified the reserved Center door. The Old Rod moved from Seabell to the Lantern jetty. Tested receipt, full Bag retry, repeat dialogue, an existing Seabell claim, and native Continue. The jetty and beach both produced fishing battles. The validator passed 69 maps. The beach seam still differs on rows 18–19 on the temporary Route 1, and the east seam has a collision advisory at row 10. The jetty capture shows water continuing below the pier. ROM SHA-256 `c4d108b79b1f9aa522eec73e7c62b71e8447f379d3b384df6a711e9a1fa3ee78`. [Walk](../.local/qa/lantern-wiring-sol/walk.log) · [Validator](../.local/qa/lantern-wiring-sol/validator.log) · [Jetty capture](../.local/qa/lantern-wiring-sol/jetty-cast.png)

## 2026-11-19 · Gym leader sprites

All eight new field sprites and battle portraits drew in mGBA on `bf751aa`. Isla currently uses Phoebe in the field and Erika in battle. Erika's FireRed/LeafGreen battle portrait draws, while her field sprite is invisible in this Emerald build. Give Isla matching original art in the original-portrait pass. [Overworld frames](../.local/qa/leader-sprites-sol/overworld-sheet.png) · [Battle intros](../.local/qa/leader-sprites-sol/intro-3-sheet.png)

## 2026-11-19 · Regional music

Assigned Emerald music to the 47 remaining silent maps. The 65 registered maps now use 25 tracks. Examples include Route 113 for Kiln Road, Slateport for Bellmouth, the Aqua/Magma Hideout theme for the Sluice office, Abandoned Ship for Dry Dock, and Sootopolis for Coldrun. [Cue assignments](TECHNICAL_ARCHITECTURE.md#map-music)

The 65-map validator passed. Using disposable Continue fixtures and muted mGBA, verified the active song and advancing playback clock in every map. Controller checks crossed seven outdoor seams and nine door or stair pairs in both directions. The clock kept advancing across Clayturn's cottage doorway and between the floors of Bellmouth's store and Sluice office. ROM SHA-256 is `e4a507738ee56092b9f35a956c37045658cde56cd9b37a7981df11219723f649`. [Map sweep](../.local/qa/region-music/sweep.log) · [Outdoor seams](../.local/qa/region-music/seams.log) · [Doors and stairs](../.local/qa/region-music/doors.log)

## 2026-11-19 · Opening music

Assigned existing Emerald themes to ten map headers from Seabell through Saltbloom. The houses share their town themes. The lab, health services and shop use their original location cues, and Routes 1 and 2 use distinct early-journey and coastal-road themes. [Cue assignments](TECHNICAL_ARCHITECTURE.md#map-music)

Headless mGBA controller checks read the active song from the sound engine. Verified New Game, the uninterrupted home-to-Seabell theme, doors and route crossings in both directions, Finn's battle and field return, the clinic fanfare and field return, and Continue on a copy of an older Lantern Center save. Host audio stayed muted. The 65-map validator passed. ROM SHA-256 is `d962cc9d806eac1220ce7570782c5b90f7eb6e5033e899c2ea2b55546ff3cb52`. [Seabell checks](../.local/qa/opening-music/controller-opening.log) · [Lantern and Saltbloom checks](../.local/qa/opening-music/controller-saltbloom.log)

## 2026-11-19 · Battle Bond starter

Larch's Froakie keeps Protean through its Lv. 16 evolution and gains Gen 7 Battle Bond as Greninja at Lv. 36. Verified the native evolutions, the alternate outcome for a Frogadier with a different met location, and Save and Continue in mGBA. In a singles trainer battle, a knockout triggered Ash-Greninja and applied its form stats. The battle ending restored Greninja. Verified the close-up back sprite with the wrapped scarf in a trainer battle in both the normal and shiny palettes. [Mechanics and sprite credits](TECHNICAL_ARCHITECTURE.md#mechanics-baseline)

## 2026-11-18 · Rayquaza campaign setup

Made Rayquaza the campaign's main Legendary and planned its arrival on the Victory Road headland. The story leads through the last Sluice transmitter at Hush Trench. Pell now mentions the sighting during the playable survey handoff, and the Signal Tower's watch record identifies Rayquaza afterward. [Campaign plan](STORY.md#rayquaza-encounter)

## 2026-11-18 · Pokédex and existing habitats

Added Rockruff to Tidepool Cave, Pineco to Sedge Flats, Torkoal to Kiln Road, and Gligar to Foghorn Walk. Reedbud Supply and Quay Supply now stock evolution items. The availability report includes friendship, held items, and shop reachability, bringing the current count to 110 entries and 100 obtainable on one fresh save. Sixteen species have original Meridian field notes. The 250-species roster plan assigns future habitats and gates. [Playtest evidence](../MAP_AUDIT_ARCHIVE.md#pokédex-and-existing-habitats) · [Roster plan](POKEDEX_ROSTER_PLAN.md)

## 2026-11-18 · Cloudstep Path and the Glacier Badge

Opened Highmoor's east cut after Pell's survey and linked a snowy pass to Coldrun. The reservoir town adds a clinic, a sliding-ice habitat, and Mina's handwritten pressure log. Using the winter intake in the Gym lowers the bridge to Petra. Her victory dialogue awards the eighth badge and reusable TM13 Ice Beam. Eleven entries append to the regional Pokédex. [Map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#cloudstep-path-and-coldrun-badge-8)

## 2026-11-18 · Copperhold terraces and the Summit Badge

Rebuilt Copperhold around a lower depot and upper green-roofed station, with a connected boarding approach and an overlook. The sixth badge opens Copperline's north cut. The route's storm rescue restores the footbridge, then Highmoor adds the clinic, two-lever Flying Gym, and Signal Tower receiver. Corwin's victory leads to the Summit Badge and Aerial Ace. Pell shares the raw survey once the receiver comes back online. [Map review and playtest evidence](../MAP_AUDIT_ARCHIVE.md#copperhold-and-highmoor-badge-7)

## 2026-11-18 · Copperhold and the Copper Badge

The Dock Badge opens the north road to Wrackyard. The lift turnout has Soft Sand and an optional trainer. Copperhold's three relays restore the hill tram between its lower street and the Gym terrace. Halda's test bay features an animated center beam and an optional match with Luce. Halda awards the sixth badge and reusable TM34 Shock Wave. Six Pokédex entries append to the prior roster. [Map review and playtest evidence](../MAP_AUDIT_ARCHIVE.md#copperhold-and-the-copper-badge)

## 2026-11-18 · Wrackford and the Dock Badge

The Signal Badge and Pell's berth lead open Foghorn Walk. Follow the quay past Wrackford Clinic to Finn and the submerged device at Dry Dock. The berth report enables the Gym's west winch. Renn's team is Pelipper, Lombre and Drednaw. Speak to him after the win for the Dock Badge and reusable TM03 Water Pulse. Four Pokédex entries append to the existing roster. [Map review and playtest evidence](../MAP_AUDIT_ARCHIVE.md#wrackford-and-the-dock-badge)

## 2026-11-18 · Bellmouth Gym and the Signal Badge

Bellmouth's Gym teaches the harbor's short-then-long signal. Mara runs an optional practice battle. Orrin Bell's three-Pokémon Normal team awards the fourth badge and reusable TM05 Roar. A full TM pocket leaves Roar available from Orrin on a return visit. Whismur now appears on Kiln Road, and its family follows the existing 79 Pokédex entries. [Map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#bellmouth-gym-and-the-signal-badge)

## 2026-11-18 · Kiln Road opens to Bellmouth

Finished the north-cut visual pass and opened the freight gate with the native Kiln Badge. Kiln Road now connects in both directions to Cinder Quay and Bellmouth. The playable northbound stretch includes a brickworks yard, Bellmouth Clinic, the harbor pier, and Pell's shipping records scene. The existing Pokédex order and battle rules carry into the new route. See the [map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#kiln-road-and-bellmouth-opening) and the [remaining Badge 4 work](ROADMAP.md#phase-4-first-milestone).

## 2026-11-18 · Phase 4 handoff

Started the Cinder Quay to Bellmouth milestone with a pass on three existing layouts. Route 2 has two sand shoulders. Reedbud's sluice recess has a continuous bank and a clearer nursery turn. Cinder's marked freight bay leaves a clear lane between the shed and pier. The revised layouts and the current Tidepool Cave were inspected in mGBA. The [handoff audit](../MAP_AUDIT_ARCHIVE.md#phase-4-handoff) records the ROM, comparisons, controller checks, and open findings. The [roadmap](ROADMAP.md#phase-4-first-milestone) specifies the third-badge gate, road connections, and Bellmouth acceptance checks.

## 2026-11-18 · Phase 3 closeout verification

Cleared the complete introduction dialogue window and moved starter acceptance to a separate No-default confirmation. Guided fresh games verified both intro appearances, all three starters through Nora's survey, and a native Continue.

Shaped Sedge Flats around a shallow backwater and finished the gauge approach and dry turn to Linn. Cinder Quay now has a visible but closed north road. Continued older saves on both changed maps, preserving the party, badge and story state.

Raised the levels of the catches the two late-act Gym guides recommend. Isla's Shroomish now uses Poison Heal and still uses Stun Spore. Tilda's Torkoal is Lv. 19 with no held item. These are encounter and trainer data choices under the same pinned battle rules. The closeout build passed all three Gym victories, native save checks and the return to Tidepool Cave. See the [map audit and pacing evidence](../MAP_AUDIT_ARCHIVE.md#phase-3-closeout).

## 2026-11-18 · Cinder Quay and Phase 3 closeout

The Reed Badge opens Reedbud's east gate to Sedge Flats. The flats have an old gauge, a training detour, and Finn's first rematch. At Cinder Quay, players can heal, shop, and visit the pier before inspecting the shipping manifest. Rusk steps over to discuss it and gives the player a lead on Sluice's replacement program. Two valves open the practice floor at Tilda's gym. Her third badge and Overheat reward close the first act and point toward Bellmouth.

| Priority | Playtest or visual finding | Repair |
| --- | --- | --- |
| 1 | Walking onto the kiln shed mat left the player inside. The intended exit used the Building tileset's mat numbers under the Facility tileset. | Used the Facility tileset's matched exit mats, checked both directions in mGBA, and added a warp-behavior check to the map validator. |
| 1 | The closed shutters looked like open floor, and the short sand strips beside the map seams suggested false exits. | Gave the shutters solid red panels and continued the terrain along each seam, with a single road opening. |
| 2 | The old gauge read as loose equipment, and the pier's cargo text called the visible drum a sack. | Placed the dial on a railed apron overlooking the channel and named the drum in both pier interactions. |
| 2 | Parts of the clinic furniture looked separated. | Moved the complete desk assembly and simplified the open floor. |

Compared the placement of the town services and kiln shed with Emerald references. Captured 18 position-checked mGBA views and two additional water frames. The gameplay run supplied separate views of the closed and opened shutters and Rusk's movement. [Lavaridge map](https://github.com/pret/pokeemerald/blob/master/data/maps/LavaridgeTown/map.json), [Fallarbor map](https://github.com/pret/pokeemerald/blob/master/data/maps/FallarborTown/map.json), [Slateport shipyard](https://github.com/pret/pokeemerald/blob/master/data/maps/SlateportCity_SternsShipyard_1F/map.json), [Porymap connections](https://huderlem.github.io/porymap/manual/editing-map-connections.html)

In mGBA, the Reedbud watchman blocked a pre-badge save and cleared the road for an existing Reed Badge save. Caught a Lv. 15 Buizel. Won Finn's rematch and crossed past his turnout. A separate rematch loss returned to Reedbud Clinic and left the bridge closed. In Cinder Quay, bought Super Potions, collected one Charcoal, played Rusk's scene, and continued on an open shutter. Defeated both optional trainers. A loss to Tilda returned to Cinder Clinic with both shutters open and the rewards still pending.

Trained the same Buizel to Lv. 21 in ordinary encounters and beat Tilda's original team with one Super Potion. Continue retained all three badges, the story and trainer flags, and one copy of Overheat. A repeat visit granted no duplicate. Walked back through Sedge Flats, Reedbud, and Tidetop Trail to Tidepool Cave. A copy of the existing Desktop save continued and could walk in Saltbloom. These were guided runs on disposable saves. First-time pacing across the full act and the full-Bag Overheat retry remain playtest items.

The validator passed all 22 maps. All 79 compiled Pokédex positions matched the source order, and the report lists 61 entries obtainable per fresh save. A clean pinned engine build matched the delivered ROM byte for byte. The extended trainer flag regression passed.

ROM SHA-256 `17aab4b5d871cca05400d67f3f4998332f8a43d79fcb469b375ed782059060f3`.

## 2026-11-18 · Tidetop Trail and the Reed Badge

The Shoal Badge opens the Tidepool Cave ladder to Tidetop Trail. Reedbud has a clinic, a supply shop, and a Grass gym. At the Sluice Works, Bess points out the wheel that lowers the plank. The old drum and its replacement receipt advance the story and open the gym. Defeating Isla grants the Reed Badge and the reusable Bullet Seed TM. The receipt points to Cinder Quay, where the next chapter is planned.

| Priority | Finding in the first layout | Repair |
| --- | --- | --- |
| 1 | The trail's cave exit looked like an isolated rock arch. | Extended the surrounding bluff and cleared the landing, so the cave mouth reads from the trail and remains an easy way back. |
| 1 | The closed sluice looked like a small hole in an otherwise continuous deck. | Framed both ends of the lowerable plank with native end tiles and kept visible water between them until the wheel turns. |
| 2 | Short repeated beds made the gym aisles hard to distinguish. | Grouped the beds, separated the side aisles from the practice match, and kept Isla visible from the front approach. |

Checked official [Fortree City](https://github.com/pret/pokeemerald/blob/master/data/maps/FortreeCity/map.json) and [Shoal Cave](https://github.com/pret/pokeemerald/blob/master/data/maps/ShoalCave_LowTideInnerRoom/map.json) map data, the [Porymap bridge collision example](https://huderlem.github.io/porymap/manual/editing-map-collisions.html), and [Gaia's release screenshots](https://www.pokecommunity.com/threads/pok%C3%A9mon-gaia-version.326118/) while refining the original layouts. Captured 13 fixed viewpoints and two additional water animation frames in mGBA, as well as controller-driven views of the closed and open crossing.

Walked the round trip from the cave to Reedbud, confirmed the warden stops players without the Shoal Badge, used the clinic and shop, and checked the blocked gym, the drum, and Continue from a save on the open plank. Caught Starly and Fletchling on Tidetop, beat Hollis, Ren, and Taiga, and tested a loss to Isla and the return to Reedbud Clinic. Trained Starly into Staravia in wild battles, defeated Isla, and verified the badge, the one-time TM, and the trainer defeat flags after Continue. A copy of the existing Desktop save continued and moved in Saltbloom. The map validator passed all 16 maps and the availability report regenerated byte for byte.

The guided run used a Fennekin save. A fresh, unguided run with each starter and the full-Bag TM retry still need coverage.

ROM SHA-256 `2b94150f835bc1336b19f3d770aa433916a48615547c1509ae43d7ca3d7752a5`.

## 2026-11-18 · Phase 2 audit and Phase 3 start

Reviewed the independent availability audit against the engine and the current event scripts. The report now marks unavailable evolution parents, lists the Own Tempo route to Dusk Lycanroc, and distinguishes 43 entries across starter choices from 37 obtainable on one fresh save. The validator rejects new encounter methods, and the report checks for new scripted gifts, static battles, hidden evolution items, and trade or breeding entry points that need their own availability rules. The older Timid Froakie entry describes an interim build. The shipped gift remains Naive.

Nora gives one progression direction when visited after the badge with the survey incomplete. The Tidepool Cave warden stays visible after the badge and stands beside the passage. He directs the player to the ledger and has a return line after it is read. Confirmed both cave states, the revised Nora branch, the ledger, and Continue in mGBA on disposable copies of existing saves.

Reserved trainer IDs 864–922 for Phase 3. Their defeat flags use previously unused permanent bits at `0x8E5–0x91F`. The engine regression test verified both ends of that range and preserved the existing trainer, starter, and badge flag values. A source snapshot that includes the title banner built from a fresh pinned engine checkout and produced a byte-identical ROM. Tidetop Trail and Reedbud Town are the next playable milestone.

ROM SHA-256 `ed7eae928e5f8970cc566523a92d07de0eb7024d0ab80024fac84e10c54eece7`.

## 2026-11-18 · Phase 2 core systems and availability

Published the 52-entry regional availability report through the Shoal Badge. The generator uses validated map reachability and land encounter slots together with the pinned engine's configured evolution data. A fresh save can obtain 34 entries independent of starter choice plus the three from its chosen starter line. Sixteen species are direct wild catches. The badge clears the ledger gate and adds no encounter source. Later badges remain outside the playable build.

Checked all 52 entries against the ordered national indices stored in the ROM. In mGBA, Froakie appeared as No. 007 and an earlier save's owned Mudkip appeared as No. 050. At Saltbloom Supply, bought TM17, verified a second purchase was rejected as sold out, and sold one Poké Ball. The one TM taught Protect to both Turtwig and Shellos. TM39 replaced Shellos's Mud-Slap, and the summary relearner restored Mud-Slap at full PP. The moves and TMs persisted after Continue. Also verified the cave warden before the badge and the ledger from a continued badge save.

The map validator passed all 11 maps, and a second report generation matched the published file byte for byte. These checks used ROM SHA-256 `7c50af124f818bc715b597bb3a39a9f9df6222af65444c22a9182bf0aec9ba6e`.

## 2026-11-18 · Paths and destinations

| Priority | Finding | Repair |
| --- | --- | --- |
| 1 | From the lab, the gaps between the trees looked like the way to Finn. The first-time playtester followed them and had to double back. | Carried the lab's paving east into the sandy gate road and closed the false opening with trees. |
| 2 | Seabell's pier invited a walk to the end, with its only interaction back at the landing. | Widened the deck and moved the dockhand to the end, where he explains why he watches for Wingull there. |
| 2 | The long beach strips on Route 2 and the far bank of Saltbloom's saltworks read as paths. | Used trees and low vegetation to close the unused banks. The two survey approaches, optional trainer approaches, and saltworks apron remain reachable. |

Compared 13 matched mGBA viewpoints and three follow-up animation frames. The guided fresh-game walk used the new bend to reach Finn, spoke with the dockhand and returned to shore, collected the Shell Cove Potion, reported both Route 2 gauges, visited the saltworks and clinic, and continued an in-game save. Old saves made on the removed Causeway and Saltbloom paths recovered to walkable positions on their respective maps with party and progression intact. The content validator passed all 11 maps. A separate visual review noted that the new hedge lines are still straight at both shorelines.

ROM SHA-256 `7c50af124f818bc715b597bb3a39a9f9df6222af65444c22a9182bf0aec9ba6e`.

## 2026-11-18 · Map placement pass after a player run

| Priority | Finding | Repair |
| --- | --- | --- |
| 1 | A grass seam separated the two paved areas in Saltbloom, and grass-backed signs cut square holes into the paths. | Joined the gym, survey square, and saltworks on continuous paving. Set the lab, Lantern Center, cove, and salt beds signs in grass beside their approaches. |
| 1 | The drying beds looked like pale ground patches. The sluice hardware stood on an isolated strip. | Framed both beds with native stone rims and set the sluice on a paved footing. Kept the reservoir and channel footprint and the worker's approach. |
| 2 | Short rails ended abruptly at Seabell, stray bluff pieces sat beside the Route 1 pond, and cut corners interrupted paths and bridge joins. | Capped the rails across the town boundary, cleaned the pond edges and cove turn, and continued Lantern Bridge's landing stones past both rails. |
| 2 | The gym's east lane put much of the camera outside the court. The display platforms and markers read as disconnected pieces. | Extended the gym eastward from 15 to 20 tiles, completed the practice platform cap, and grouped the fixtures. Existing exits, approaches, and trainer coordinates are intact. |
| 2 | The dry shelf and ledger ledges bordered a flat cave void. | Added depth to their impassable rock boundaries. The original animated pool and badge gate are intact. |

Compared 47 matched mGBA viewpoints and 11 animation frames. A fresh Froakie run covered Finn, Pip, the pier, Route 1 in both directions, the cove cache, healing, and the Route 2 survey, including a deliberate missing reading. A copy of the player's Saltbloom save continued at the same tile and reached the shop, clinic, moved saltworks sign, and both gym approaches. Gemma awarded the badge and Rock Tomb. The cave berries, pre-badge warden, post-badge ledger, and an older gym save also passed. The content validator passed all 11 maps.

ROM SHA-256 `d903ce76e65b22e978f0a2c1ad37daf0b0ccaa5b6bdfc5c4e6d493be1525100a`.

## 2026-11-18 · Naive Froakie and evolution audit

Froakie's starter gift now uses Naive for increased Speed and reduced Special Defense. mGBA verified the gift, Protean against Finn, and the nature after Continue. Checked the regional roster against the pinned evolution tables and recorded the special conditions and item availability in the content tracker. ROM SHA-256 `074daf469fac93d1b37be4962862383d2f1f81f0236172a0dc5ca251c5f37851`.

## 2026-11-18 · Froakie as the Water starter

This interim build gave Larch's Lv. 5 Froakie its legal hidden ability, Protean, and a Timid nature. The subsequent Naive build is recorded above. The gift uses the native starter script and Froakie's regular level-up moves. Froakie, Frogadier, and Greninja occupy regional entries 007–009. The Mudkip line remains in the Pokédex at 050–052 for earlier saves. Seen and caught records are still stored by National Pokédex number.

Protean uses the pinned Gen 9 battle rules. It changes Froakie's type before its first eligible off-type move each time it enters battle. In mGBA, Pound changed the starter from Water to Normal against Finn. Water Gun on the next turn left it Normal. The three upstream Protean test cases passed, including the switch-in reset. Verified starter selection and cancellation, the Timid summary, the Route 1 gate, Continue, and an older Mudkip badge save. ROM SHA-256 `ca7296f3201e78b4b992eaf58619fe32b8458d09496f121a8e6f9d9c6019f9a6`.

## 2026-11-18 · Opening quality and starter balance

| Priority | Finding | Repair |
| --- | --- | --- |
| 1 | An underprepared team could reach Gemma easily and then lose most of its HP to Rock Tomb. Stealth Rock also punished the switches the gym encouraged. | Removed Stealth Rock from Roggenrola and set Rockruff to Lv. 11. Rockruff keeps Rock Tomb and its Oran Berry. The gym guide names Shellos and Makuhita and the moves they already know. The game still uses the pinned Gen 9 battle rules. |
| 1 | A full Ball pocket stopped Nora from recording the survey. Reporting after earning the badge could also give obsolete gym directions. | Record both readings independently of the item grant. Hold the three Great Balls for a later visit and give directions based on the badge and ledger. Existing saves retain their claimed reward state. |
| 2 | The gauge pads looked separate from the bridge path. Both healing rooms had nearly identical furniture. | Connected the gauges to the trail with native sand transitions. Kept the bridge deck and abutments. Grouped Lantern Center's reading and waiting areas and cleared Saltbloom Clinic's storage aisle. |
| 2 | Gemma asked the player to show the badge to a warden who leaves automatically. Larch inferred the direction of travel from the gauge counts. | Corrected the two instructions to match what the game shows. |
| 2 | The title still said Emerald Version and exposed the developer quickstart. | Typeset Meridian in the existing GBA title banner and disabled quickstart. The title backdrop and character portraits still use inherited assets. |

The build now stops if it cannot apply an integration patch to the pinned engine. A bad patch used to fall through and could reverse the installed overlay. A disposable checkout confirmed the failure leaves the prior overlay intact.

### Controller play in mGBA

Started a new game with each starter and used ordinary saves to resume the corresponding runs. Turtwig learned Absorb after fighting Route 2 trainers. Mudkip's team benefited from Cole's warm-up fight. Fennekin's team used Shellos and Makuhita from Tidepool Cave. All three won the badge, received Rock Tomb, and opened the ledger. The underprepared Turtwig and Mudkip attempts whiteouted to the clinic and could retry. The successful runs used four Potions each.

| Starter | In-game clock at survey turn-in | In-game clock after Gemma |
| --- | --- | --- |
| Turtwig | 13:11 | 42:10 |
| Fennekin | 11:47 | 36:26 |
| Mudkip | 11:32 | 34:03 |

The clock readings include scripted pauses and, where applicable, prior attempts. An unguided human playthrough remains open, along with original portraits and title backdrop art.

Simulated full pockets on disposable saves and played the reward conversations through the regular UI. Nora recorded the readings while her reward was pending, and granted exactly three Great Balls after a slot was freed. Gemma awarded Rock Tomb once after room became available. Both rewards persisted after saving and continuing. An older bridge save loaded onto dry ground and could move in the current layout. Reopened both healing-room PCs and walked back to the central aisles.

The content validator passed all 11 maps and the eight targeted engine smoke tests passed. Compared 47 fixed mGBA viewpoints and 11 follow-up animation frames. The Tidepool Cave pool still animates. The Desktop ROM booted to the title and continued all three badge saves in mGBA. ROM SHA-256 `a74de5a9e31d48ba0ca43ffe4f36d516ef09961bbcc78dae202790eff24b2e8f`.

## 2026-11-18 · Gameplay and shoreline pass

Recorded the minimum map and dialogue standard in [AGENTS.md](../AGENTS.md). A Terra reviewer played the previous build in mGBA. A solo level 6 Fennekin lost to Hank's Geodude in Tidepool Cave, and a solo level 9 Mudkip lost to Gemma. The visual and dialogue reviews separately flagged the saltworks joins, a broken pond edge, repetitive props, and quest directions that stayed the same after the objectives changed.

| Priority | Finding | Repair |
| --- | --- | --- |
| 1 | The Saltbloom screenshots showed isolated sand fragments inside the reservoir and a bank protruding into the settling pan. | Rebuilt the reservoir, channel, receiving pan, and lower berm as one footprint with native connecting corners. Made the sluice wheel readable and checked the shoreline and animation in mGBA. |
| 1 | Players could miss a gauge and arrive in town before learning that both were needed. | The keeper explains the objective before Lantern Bridge. Nora names the missing reading. Larch and other characters give directions based on the readings, badge, and ledger. The survey and badge requirements still use their original triggers. |
| 2 | Trainer sight lines crossed the through routes. The cave supplies looked like ordinary rock. | Moved the sight lines for Pip, Ollie, Lena, and Hank onto side approaches. Signed the Shell Cove detour at its fork, made the cave berries visible, and left the empty shelf readable from the same spot. |
| 2 | Repeated cargo, plants, and seats competed with clear approaches. | Grouped the Seabell cargo at the quay, joined the pond shoreline, gave the bridge ends stone landings, and removed redundant fixtures in the lab, Centers, and gym. |

### Controller play in mGBA

- A fresh Mudkip run went from home through Finn, chose to fight Pip, visited the signed cove, collected its Potion, caught a Surskit, and healed at Lantern Center. A separate fresh run used the dry trail and reached Lantern Center without fighting Pip or Molly.
- Continued the catch run across Route 2 without an optional trainer fight. Deliberately arrived with one gauge reading, got Nora's missing-gauge directions, returned for it, and turned in both. Started Ollie and Lena's battles separately from the revised side approaches.
- Walked to the cave berries and warden before the badge and returned to town. Collected the visible berries and checked the empty shelf. A separate solo Fennekin run used the west approach and returned with 16 of 21 HP. Both gym side lanes remained usable after speaking to the guide.
- From copies of a clinic save, lost to Gemma with a level 11 Mudkip and no in-battle healing, then won using Potions. Saved in the gym, reloaded, verified the badge and TM, and used the newly earned badge to read the ledger. Also recovered an older bridge save.

These were guided runs rather than a blind pacing study. No full starter-by-starter difficulty comparison or full-Bag reward test was run this pass. Route 2 still has long open approaches, and the two service interiors could use more distinct silhouettes.

The build and validator passed for all 11 maps, along with eight engine smoke tests. Inspected 47 fixed overworld viewpoints and 11 animation frames. ROM SHA-256 `3bbbc24a809cc48d412ecb46bec7642e3797639934dc691c1d03fb16cca59b6d`.

## 2026-11-18 · Seabell and Saltbloom naming and layout pass

Renamed the opening to Seabell Town, Route 1, Lantern Center, Route 2, Saltbloom Town, and Tidepool Cave. The bridge on Route 2 is Lantern Bridge. Professor Larch, Finn, Nora, and Gemma now lead the opening, with shorter names for the supporting trainers. The cave ledger points to Reedbud Town. Updated dialogue, signs, map banners, and trainer labels while retaining the map and trainer IDs used by saves.

| Priority | Finding | Repair |
| --- | --- | --- |
| 1 | Route 1's pond cut straight from water to grass. A dark square interrupted the near edge of the Tidepool Cave pool. | Added a native sloped sand bank to the pond and matched the cave tile to the adjacent animated water. Checked both sides of the cave pool and the route pond across animation frames. |
| 1 | A gym camera started a battle before the screenshot, despite matching the intended coordinates. | Moved the sparring-dais view out of Cole's sight line and made the capture runner verify the overworld callback for each frame. |
| 2 | The starting pier and town square lacked a clear relationship, and Saltbloom's basins looked independent of the drying beds. | Connected Larch's lab to the paved harbor and beacon, extended the pier, and built the stone quay. Reworked the saltworks into connected reservoirs, a sluice, a settling pan, and separate drying trays. |
| 2 | The routes and interiors used repeated shapes and a few clipped furnishings. | Recut the coves and gauge landings, rebuilt the lab furniture, organized the clinic and shop aisles, and gave the gym a sparring dais with routes around Cole. Added rock shelves to frame the cave chamber. |
| 3 | Character introductions sounded interchangeable and technical exposition slowed down the opening. | Tied Finn's rivalry to Rockruff, Larch's request to missing Wingull, Nora's reward to the gauge readings, and Gemma's dialogue to the new court. Checked representative text boxes and map banners in mGBA. |

The ROM built and the map validator passed. Inspected 47 overworld positions and 11 alternate animation frames in mGBA. A fresh Mudkip run reached Finn's battle and crossed Route 1 in both directions. Continued older saves through both gauges, Nora's turn-in, both gym bypasses, the cave exit, and the post-badge ledger. Recovered a save made on the previous bridge, then saved and continued again from the updated position. Eight engine smoke tests passed. The trainer data matches the previous build apart from the display names.

The remaining map-design review is on the longer stretches of Route 2 and how the two town squares guide a player who arrives without directions.

ROM SHA-256 `db3567adf656e152c3fca21898fc56ff7fe3cc711242149facf00ad154977138`.

## 2026-11-18 · Second visual and dialogue overhaul

Revised all 11 implemented layouts and their NPC scripts. Used the pinned Emerald layouts to check marsh banks, pier layering, rock courts, seating, and cave mouths. The maps retain their event coordinates and warp IDs.

| Priority | Defect | Repair and check |
| --- | --- | --- |
| 1 | Continue could restore the old map viewport and collision on top of a revised layout. | Reproduced the old straight bridge on the revised ROM with an in-game Causeway save. Continue now reloads Meridian's current layout. It retains a valid saved position or uses a walkable position on the same map when the saved tile is blocked or underwater. Verified an older bridge save's recovery and a new save and reload after moving. |
| 1 | The end of Breakwater's dock showed the tree border under the ocean. Brackish's first revision also showed seams between water tiles. | Extended the nonwalkable ocean behind Breakwater's dock. Rebuilt Brackish's basin with moving water, native rock banks, and a shallow rim. Paired captures show the water animation. |
| 2 | Oversized paving, one long bridge, and undifferentiated fields obscured landmarks. | Added Breakwater's beacon overlook and defined the lab approach, marsh and station approaches, and two offset crossings at Lantern Causeway. Saltwick's civic approach, covered yard, brine beds, and quarry ridge have distinct surfaces and circulation. |
| 2 | Interior furniture floated in unused space. The gym and cave had abrupt exposed edges. | Grouped lab and shop work areas, differentiated the station and clinic seating, and fixed the home wall cap. Rebuilt the gym platform and checked both bypasses around Flint. Recessed the Tide Caves pool, fitted a native cave-mouth apron, and retained the badge gate. |
| 3 | Directions and survey dialogue sounded alike across characters. | Revised Sedge, Tern, Neri, Mica, the keeper, wardens, and supporting NPCs. Updated directions for the current layouts and checked representative branches in mGBA text boxes. |

The ROM and 11-map validator passed. A fresh Mudkip run reached Tern's battle and crossed the opening connection in both directions. Older station and clinic saves reached both gauges, Neri's turn-in, the cave, and the gym. Verified the cave return to town, both routes around Flint, and access to the ledger with a previously earned badge. Eight targeted expansion smoke tests passed with the Continue change.

Inspected 41 fixed-position mGBA views plus nine nearby animation frames. Tide Caves water changed within the pool at both camera positions. The pass still falls short of the 9/10 visual target. The saltworks needs more believable working details, and the gym and outdoor areas can communicate their identities more strongly through the layouts.

ROM SHA-256 `e630930e8452db1b0e322930a7af8813c6f2c84123ac720fb823dada9a97a615`.

## 2026-11-18 · Existing-map quality pass

Audited all 11 playable maps in mGBA. Used the pinned engine's Littleroot, Dewford, Route 101, Birch's Lab, Shoal Cave, and Rustboro Gym layouts for Emerald reference. Also inspected FireRed's Pallet Town, Oak's lab, and Pewter Gym map and tileset data. Kept Meridian's layouts original and used the stock metatile families with their native layers and collision.

| Priority | Defect | Repair |
| --- | --- | --- |
| 1 | Earlier Tide Caves captures alternated between dark fill, debug texture, and water. The current pool also had hard, exposed end caps. | Reproduced the blue fill by restoring the historic `0x287` metatile in a disposable copy of the ROM. The border came from the build's tile selection. The actual cave has no tide-state switch. Retained solid dark `0x023` under the cave and built a separate recessed pool with rock banks. |
| 1 | Breakwater's dock drew its surface over the player. A draft layout also let players cross the town boundary around Tern. | Used the native deck layer for the walkable center and collision on the two side rails. Sealed both ends of the town-to-route boundary except the original gate. |
| 1 | Empty metatiles could draw debug fill. Saltwick's gym facade still used empty tile `0x2DF`, and an interim shop border rendered magenta. | Replaced both with matching defined tiles. The validator now rejects undefined and empty layout or border metatiles. |
| 2 | Wide paving, abrupt terrain changes, and sparse landscaping weakened the town and route shapes. The Brackish shoreline showed the repeated tree border beyond the water. | Reworked the civic squares, path junctions, field edges, bridge approaches, and Saltwick saltworks and cave ridge. Extended background water beyond the visible shore on both routes. |
| 2 | The house, lab, services, and gym lacked readable work areas and aisles. | Arranged the kitchen and sleeping area, added lab workstations, organized shop aisles, cleared the healing counters, and gave the gym separate display terraces and an open central lane. |
| 3 | Directions and survey dialogue repeated information or made claims ahead of the evidence. | Tightened dialogue in eight maps. Aligned Sedge's starter prompt and Lio's directions with the layouts. The gym guide now distinguishes cave catches from earlier Grass-type options. |

### Mechanics and save checks

- `GEN_LATEST` resolves to Gen 9 with the per-move physical/special split. Audited the pinned source for species stats, HP and non-HP formulas, IVs, EV caps, Nature modifiers, abilities, damage and RNG, accuracy and stages, type effectiveness, move data and priority, status, experience, evolutions, capture modifiers, and held items. Breeding and trade evolution have no normal play path in the current slice.
- Corrected level-up moves for Pip's Surskit, Nella's Tympole, Flint's Geodude, and Mica's team against the engine's selected data. Rockruff retains Rock Tomb through TM compatibility. The battle formulas and trainer levels remain in the pinned engine and content.
- The pinned configuration includes reusable TMs, regional Pokédex-based critical capture counts, trainer item interactions, and extrapolated flags for legacy moves. Species absent from Scarlet and Violet use the latest supported learnsets supplied by the pin.
- Passed 55 targeted engine tests covering damage, critical hits, type effectiveness, accuracy stages, burn, paralysis, capture, experience, and evolution tracking. Passed the content validator for all 11 maps and three encounter tables.
- Walked a fresh Mudkip run from home past Sedge, Tern, Pip, and Lantern Station to the Saltwick survey turn-in. Crossed the causeway in both directions. Confirmed the shop opens, lost to Mica and returned to the clinic, then won with a separate copy of an earlier save. The final ROM continued both the completed survey and newly awarded Shoal Badge and Rock Tomb saves.
- Compared 31 matched camera positions and five follow-up animation frames per build at 240 × 160. The fixed cave entrance and gate frames were identical 24 frames apart. Only the water region changed in the pool camera. Inspection also covered live text and transitions around the lab, gym, cave, shop, and route.

Delivery ROM SHA-256 `b9a69a78e8ac4f4869ce116dfc85f7b6b4a15e26a6642cfd6ea3b87bd39bc09c`. The capture procedure is in the test plan. Next quality priorities are an unguided pacing run, other starter matchups, native-resolution title and portrait work, and repeat navigation checks from older saves. World expansion stays paused.

## 2026-11-17 · Saltwick Gym and Tide Caves

Saltwick now has its first gym. Mica Voss uses Roggenrola Lv. 10, Binacle Lv. 11, and Rockruff Lv. 12. The Shoal Badge opens the Tide Caves inspection shelf and its Fenrow survey clue. Mica awards reusable TM39 Rock Tomb. Tide Caves has two optional trainers, a dry-shelf Oran Berry cache, and six new wild species. Sixteen wild species are catchable before badge 1, and the regional Pokédex now has 49 entries.

### Verification

- Built the Meridian ROM at SHA-256 `730ad8df027f167c4236fa7a2d2487e114aaf98bc681c9fa70377ff1d7901095`. The content validator passed 11 maps and three land tables, and all eight targeted Absorb engine tests passed.
- Loaded a copy of the previous Saltwick Clinic save. In mGBA, entered and exited Tide Caves, caught a Lv. 8 Shellos, and confirmed that the unearned badge blocked the inspection shelf. The berry cache granted three berries once.
- Lost to Mica and returned to Saltwick Clinic with no badge or TM. Won later with a Mudkip starting at Lv. 12, Shellos at Lv. 8, and two Potions. Shellos finished Binacle after Mudkip fainted in one win. Mica awarded only one TM. The badge, Mica's defeat flag, Shellos, and the TM survived an in-game save and reset.
- Re-entered Tide Caves after a win, read the Fenrow ledger, and walked back to Saltwick. Inspected the gym, cave entrance and inspection shelf at native resolution.
- A guided fresh Fennekin save reached Neri's survey turn-in in 11:23 of game time. The run defeated Pip, lost to Lio, verified a home whiteout, and read both gauges. The 20–40 minute opening target still needs tuning and a first-time player test.

Tidetop Trail and Fenrow are next. The first gym fills the last reserved trainer slot. Future trainers need save-compatible IDs before more battles are added. The title and temporary portraits still need original art.

## 2026-11-17 · Lantern Causeway and Saltwick

Extended the opening with four original maps. Lantern Causeway links Lantern Station to Saltwick by a two-lane boardwalk, with two trainer battles, a second Lv. 4–6 encounter pool, and two survey readings. Neri exchanges both readings for three Great Balls once. Saltwick adds native shopping, healing, storage, and its own heal checkpoint.

Added the initial 34-entry Meridian Pokédex and TM17 Protect to the shop. The existing save format and the original map and trainer IDs are unchanged. Upgrading a prepared engine checkout now applies the difference from the last installed integration patch. A test upgraded a copy of the opening checkout and preserved a separate local edit.

### Verification

- ROM built successfully using the pinned Apple Silicon toolchain. SHA-256 is `c557aa723481650543985b2fa49d330e478a386b30c17d5494ea541ecb693f91`.
- The validator passed all nine maps and both route tables. Eight targeted battle tests and two Pokédex text tests passed.
- A copy of the prior Lantern Station save continued in mGBA with its Lv. 7 Mudkip and caught record. The regional list displayed Mudkip as No. 007.
- Traversed both banks of the Causeway and entered Saltwick's services. A loss to Sol returned to Lantern Station. Defeated Nella and encountered a Lv. 6 Taillow in Causeway grass.
- Neri withheld the reward with one reading, granted three Great Balls after both, and kept the completed state across an in-game save and reload. Reload returned to Saltwick Clinic. The clinic restored Mudkip from 14/28 to 28/28, and its heal warp remained active after leaving the town.
- Bought TM17, taught Protect, confirmed the TM stayed in the bag, and relearned Tackle from the summary screen. Sold one Potion after reloading. Replaced the shop's bright debug border and inspected the corrected interior on the final ROM.

The opening's 20–40-minute pacing target still needs a fresh-player run. Home and Saltwick whiteout outcomes remain to be played through. The complete regional roster, its badge-by-badge availability, the first gym, and original title art are planned.

## 2026-11-17 · Foundation and first playable slice

Pinned expansion 1.17.2 at `79dd436920845ebc145577649de624f65298c209`. Set up Apple Silicon ARM GCC, Porymap 6.3.1, Poryscript 3.6.1, and mGBA 0.10.5. The devkitARM instructions are linked from the architecture. This Mac built with the documented Arm GNU toolchain override. Upstream host tools and data generators ran successfully, and the first playable ROM from the setup is Meridian.

Created Breakwater Reach, the starting home, Sedge's lab, Brackish Path, and Lantern Station. Added the starter choices, Tern's battle, two route trainers, six wild species, one item cache, home and Center healing, and native save support. Added a shorter original opening speech and the `MERIDIAN` cartridge title. The eight planning documents cover the whole campaign.

### Build and test evidence

- The Apple Silicon build linked with the standard expansion RWX linker warning. GBA output is 32 MiB after padding, with a valid header checksum, cartridge title `MERIDIAN`, and code `MRDE`.
- Local ROM SHA-256 is `491c4cc6d1dbd3e4a75ec6f643a69524cfad04d26b6525dc7da3d04d9cb6c96d`.
- The static validator passed map and layout registration, binary dimensions, event bounds, reciprocal map links, and on-foot gate reachability across the five maps.
- Eight targeted upstream Absorb tests passed in expansion's macOS mGBA test runner.
- Native mGBA 0.10.5 frame stepping booted a new game, reached the home, tested the locked gate, opened the lab, cancelled a choice, and granted one Pokémon from each starter choice. Subsequent visual edits kept the starter scripts intact.
- A later playthrough confirmed Tern's Lv. 4 Rockruff, a win, a loss, and egress after the loss. It defeated Pip and Lio and healed Mudkip from 3/24 to 24/24 at Lantern Station.
- The delivered ROM reopened the recorded in-game save at Lantern Station (7, 5) with one Pokémon. The Center PC opened, the return door reached Brackish Path, and the path yielded a catchable Lv. 2 Surskit. Catching it increased the party count to two. The cove item granted a Potion.

### Fixes and open work

- The early-rival heal bit also matched the upstream tutorial mask. Meridian now requires the full mask for a tutorial battle. This corrected the opponent and intro behavior.
- Interior borders used a debug-colored metatile. Replaced them with the tilesets' black room borders and reworked the home furnishings, starter displays, field lab facade, shoreline, and dock. Inspected the revised scenes in mGBA. The plaza and grass entrance can still use more visual variety.
- Whiteout at both heal locations, the cache state after a full reload, and the full 20–40-minute pacing target still need acceptance tests. The stock engine title art, temporary portraits, and legacy region map remain visible. Overworld music and the next settlement are planned.

Next content pass: Lantern Causeway and Saltwick's first shop, followed by a fresh-player pacing run and an original title and landmark art pass.

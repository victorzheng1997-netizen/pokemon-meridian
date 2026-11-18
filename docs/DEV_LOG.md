# Development log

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

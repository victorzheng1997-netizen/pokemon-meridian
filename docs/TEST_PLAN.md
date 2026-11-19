# Test plan

## Build checks

- Run `./scripts/build-rom` and check the compiler and linker output. A successful link is the start of a gameplay check.
- Run `python3 scripts/validate-content.py` after `./scripts/build-rom --prepare` when changing registration, collision, events, or warps.
- Run expansion's targeted regression tests on engine edits. On macOS, make `stdbuf` from Homebrew coreutils available, for example `PATH="$(brew --prefix coreutils)/libexec/gnubin:$PATH" ./scripts/build-rom check 'TESTS=Absorb*'`.
- Exercise a fresh save and an opening save in mGBA 0.10.5. Preserve a separate QA save so earlier progress can be recovered.

## Opening acceptance

| Step | Expected result |
| --- | --- |
| Boot, choose appearance and name, start | Home at (5, 4), with controls and readable room boundaries |
| Choose each appearance on a separate run, then proceed to naming | The previous prompt clears across the full box before the next prompt appears. |
| Leave home, walk to east gate | Finn blocks the passage and directs a player without a starter to Larch |
| Inspect all three starters and decline with A on No, or with B | The description appears before the choice. No starts selected. The party and Bag stay unchanged and all three choices remain available. |
| Choose each starter in separate runs | Exactly one level 5 Pokémon in the party, correct species, Pokédex unlocked, supplies granted once |
| Talk to Finn and win | Battle loads Rockruff at level 4, player party heals, east passage opens |
| Lose to Finn | Scene resumes at the gate with a healed party and an open east passage |
| Cross the town boundary in both directions | Only the existing walkable opening connects the maps. No edge collision trap. |
| Walk through tall grass, catch a Pokémon | A legal route species spawns in the listed level range and can be caught |
| Battle Pip and Molly | Each starts and resolves with the expected party. Wins persist across map reload. |
| Pick up the cove cache | One Potion is granted. Re-entering the route leaves the cache collected. |
| Take the lower trail on Route 1 | Reach Lantern Center without battling Pip or Molly. Turning into their practice areas still offers their battles. |
| Speak to the keeper and leave for Route 2 | The keeper identifies both gauges and Nora before the player crosses the bridge. A repeat visit gives the shorter reminder. |
| White out before visiting Lantern Center | Respawn in the home with a healed party |
| Heal and access storage at Lantern Center | Healing restores HP, status, and PP. Storage opens without a dead end. |
| White out after visiting Lantern Center | Respawn in the Center with a healed party |
| Save and reset | Continue returns to the saved map, position, party and state. Finn and collected items stay resolved. |

Inspect the maps at 240×160 during scrolling and transitions. Capture room edges, warps, sign readability, the beach and dock, the route canopy, and battle transitions. Test compile and play separately and record which ROM hash was tested.

## Route 2 and Saltbloom acceptance

| Step | Expected result |
| --- | --- |
| Continue a copy of a prior Lantern Center save | The player, party, location, items, and regional caught records carry over |
| Continue a copy of a save made on the previous Causeway crossing at (27, 8) | The current layout loads and a saved position that is now underwater moves to dry ground on the same map. Movement, party state, and progression flags carry over. Saving on the new layout and restarting uses the new saved position. |
| Walk from Route 1 to Saltbloom and back | Both new connections work in both directions. The bridge and clinic doors stay passable. |
| Stay on Route 2's main trail | Reach the gauges and Saltbloom without entering Ollie or Lena's sight lines. Taking the side paths still offers their battles. |
| Fight Ollie and Lena | The expected parties load. Trainer wins persist on revisiting the route. |
| Encounter Pokémon in Causeway tall grass | A listed species appears at Lv. 4–6 |
| Visit Nora with no readings or only one | Nora prompts for both readings and grants no reward |
| Read both gauges and visit Nora in either order | Three Great Balls are granted once. Repeat visits and reloads keep the turn-in state. |
| Report both readings with a full Ball pocket | Nora records the survey and holds the Great Balls. Free room after saving and continuing, then collect exactly three Great Balls once. |
| Report the readings after earning the badge or reading the ledger | Nora acknowledges current progress and handles any outstanding reward. |
| Buy and sell at Saltbloom Supply | Valid transactions update funds and inventory. A rejected purchase preserves both. |
| Buy and use TM17 Protect | The learned move appears and the TM remains in the bag. Check summary-screen relearning independently. |
| Heal and access storage at Saltbloom Clinic | HP, PP, and status reset. The storage PC is reachable. A later whiteout returns to this clinic. |
| Inspect the Pokédex on the prior save | The known starter appears under its new regional number and keeps its seen and caught state |

Run the static verifier for the current encounter probabilities and roster coverage. Test both the engine-overlay upgrade and a clean build when changing the integration patch.

Regenerate the regional report when changing the Pokédex order, encounter tables, progression gates, or evolution availability. The report uses the prepared, pinned engine and the map validator's reachable tiles at each opening badge stage.

```sh
./scripts/build-rom --prepare
python3 scripts/validate-content.py --availability > docs/AVAILABILITY.md
```

Check the published order against the compiled ROM. Compare owned records in a current starter save and a legacy Mudkip save in mGBA. For the shop and move checks, buy TM17, use the same copy on two eligible Pokémon, sell one ordinary item, then save and continue. Replace a level-up move with a TM and use Start on the summary screen's Battle Moves page to relearn it.

## Saltbloom Gym and Tidepool Cave acceptance

| Step | Expected result |
| --- | --- |
| Continue a Saltbloom Clinic save from the previous build | The existing party, inventory, Pokédex records, and location load |
| Enter Tidepool Cave before the gym | Lv. 7–9 wild Pokémon spawn. The Saltbloom exit and clinic remain available. |
| Inspect the dry shelf cache twice | Exactly three Oran Berries are added. The empty tin remains empty after a save and reload. |
| Follow the west shelf route with a Fire starter | Reach the berries without crossing Hank's sight line. Wild battles still occur. The player can return before facing Gemma. |
| Approach the warden through the cave | The inspection shelf is blocked until the first badge. The return path stays open. |
| Take the center lane in the gym | Cole challenges the player with Geodude and Makuhita at Lv. 9. Side approaches bypass Cole. |
| Challenge Gemma and lose | Whiteout returns to the last healing point. Gemma remains available and no badge or TM has been awarded. |
| Beat Gemma | The trainer card shows one badge. Gemma gives reusable TM39 Rock Tomb, or holds it if the Bag is full. Repeat visits give no duplicate. |
| Return to Gemma after making room for a held TM | Receive one Rock Tomb TM. The badge and TM persist through Continue. |
| Revisit the caves after the win | The warden stands aside and directs the player to the ledger. Read it, check the update to his dialogue, then return to Saltbloom on foot. |
| Save and reset | The badge, TM, cache, and trainer flags persist. |

Time a first-time player separately from the guided regression route. Record game time at the survey turn-in and at the first badge along with the battles, catches, and optional stops taken.

When adding trainers, run the `Meridian extended trainer flags` engine test and check an older save with a defeated trainer and the Shoal Badge. Exercise an undefeated trainer's sight line, a loss, a win, and a repeat conversation after Continue. Verify its flag stays clear after a loss and persists after a win.

For a play-based review, begin with a fresh game and capture the choices made through the opening. Walk a dry route and a detour with real controller inputs. Record trainer choices, attempted catches, healing, and setbacks. Run unprepared and prepared gym attempts on separate copies of a save. Report a scripted or guided run as such, and use fixed-position screenshots for visual comparison only.

## Tidetop Trail and Reedbud acceptance

| Step | Expected result |
| --- | --- |
| Visit the upper Tidepool Cave shelf before and after Gemma | The warden blocks the approach before the Shoal Badge. The ladder behind the ledger leads to Tidetop Trail after the badge and has a working return. |
| Cross Tidetop in both directions | The main trail bypasses both side trainers. The reed banks offer weighted Lv. 9–14 encounters, including Lv. 13–14 Starly and Fletchling. |
| Heal and shop from the Reedbud approach | The clinic heals the party and updates the whiteout checkpoint. The PC and shop are reachable before the sluice event. |
| Inspect the gym and closed sluice before turning the wheel | The watchman directs the player to Bess and blocks the gym. The gap stops the player before the old drum. |
| Turn the wheel and save on the lowered plank | The gap closes immediately. Continue restores the open crossing and the same saved position. |
| Read the drum and enter the gym | The old receipt points to Cinder Quay and the watchman clears the door. Both side aisles bypass Taiga. |
| Lose and win against Isla on separate save copies | A loss returns to Reedbud Clinic. A win sets the Reed Badge and awards reusable Bullet Seed. The trainer flag, badge, TM, and town puzzle persist after Continue. |

## Sedge Flats and Cinder Quay acceptance

| Step | Expected result |
| --- | --- |
| Try the Reedbud east gate before and after Isla | The watchman blocks travel before the badge and stands beside the road afterward. An older Reed Badge save opens the route. |
| Follow the gauge detour and walk back to the main road | The old gauge is readable and the path returns to the crossing. Wild Buizel and Mudbray are available before the rematch. |
| Walk into the backwater and approach Linn from the road | The shallow tiles ripple and remain walkable. Linn can be approached without stepping into encounter grass. |
| Challenge Finn on separate save copies | A loss returns to Reedbud Clinic and leaves Finn ready. A win moves Finn to the bridge turnout. Continue and a return from Cinder preserve the open crossing. |
| Use Cinder's clinic and supply shop, then visit the pier | Healing sets the local checkpoint, the shop carries Burn Heals, and the cargo gives one Charcoal. All three are reachable before the shed scene. |
| Approach the gym, then inspect the shed's return manifest | The foreman keeps the gym closed until Rusk's scene plays. The scene leaves both characters and the exit reachable on repeat visits. |
| Turn the kiln valves in order | Each vent redraws and opens its shutter immediately. Continue from either opened shutter restores the same tile and both resolved gate states. |
| Lose, win, and revisit Tilda | A loss returns to Cinder Clinic and preserves the opened shutters. A win awards the Kiln Badge and one Overheat TM. The badge, TM, and trainer state persist after Continue. |
| Read the road sign and follow the paved north approach | The fence visibly closes Kiln Road. The player can turn around and walk back to the Gym forecourt. |
| Return to the cave from the quay | Walk back through Finn's crossing, Reedbud and Tidetop Trail. |

## Town destinations and south bank acceptance

| Action | Expected result |
| --- | --- |
| Leave Saltbloom's main street for the salt stall | The path leads to Brine House. Etta gives two Oran Berries once, and the salt tally can be read. |
| Follow the lane north of Reedbud's main street | The Field House door leads to the field station. Wren gives two Super Potions once and shares training advice. |
| Follow the lane beside the Cinder loading quay | Crew House is accessible from its front door. The work roster is readable, and Milo explains the local Gym conditions and gives two Burn Heals once. |
| Repeat each gift conversation with a full pocket, after making space, and after Save and Continue | A full pocket leaves the gift claimable. A successful gift adds exactly two items and persists. All three doors return to the same town lane. |
| Approach Reedbud's south bank before and after turning the wheel | The nursery is inaccessible before the plank lowers. Afterward, visit the drum, nursery sign, and keeper, collect two Pecha Berries once, and walk back. Check foliage from the boardwalk and both garden ends. |
| Follow the Sedge Flats gauge trail off the main road | The sign and path lead to the original gauge, with a clear return to the route. Both outdoor crossings still work. |

## Kiln Road and Bellmouth acceptance

| Step | Expected result |
| --- | --- |
| Approach Cinder's north lane without the Kiln Badge, before and after Continue | The three fence tiles stop northbound travel. The sign names the badge. |
| Continue a prior Kiln Badge save, including one with Overheat pending | The freight gate is open. The road can be reached with the badge alone. |
| Walk Cinder Quay → Kiln Road → Bellmouth, then return | Both outdoor seams work in both directions. Each road approach matches its landing. |
| Walk the grass near the brickworks | A land encounter uses the registered Lv. 17–20 table. The main gravel and sand road stays clear of encounter grass. |
| Visit Bellmouth Clinic and read the shipping record | The nurse heals the party and the clinic is the whiteout checkpoint. Pell's dialogue and the record text persist through Continue. |
| Follow the harbor pier and east street before obtaining the Signal Badge | The pier has a walkable return. The Foghorn Walk fence blocks eastbound travel. |

## Bellmouth Gym acceptance

| Step | Expected result |
| --- | --- |
| Continue a Kiln Badge save from the earlier Bellmouth build | Pell's state and the existing badges persist. Enter the Gym from the forecourt and return to town. |
| Approach the rail and try the long bell first | The rail blocks both tiles. The long bell gives directions to the short bell. |
| Ring the short bell, save, continue and ring the long bell | The short bell state persists. The long note opens both tiles immediately. Continue, reentry, and a loss keep the rail open. |
| Approach Mara from her sight line | Her optional Whismur battle sets only Mara's defeat flag. Her repeat line is available afterwards. |
| Lose to Orrin, then return | Whiteout takes the party to Bellmouth Clinic. The practice call remains complete. Orrin and the badge stay available. |
| Beat Orrin and revisit after a native Continue | The trainer card shows four badges. Orrin gives one reusable Roar TM. Pell's record state and Orrin's shipping directions persist. |
| Win with a full TM pocket and return with room | The badge is awarded and Roar stays pending. Free one slot and claim the TM on a repeat conversation. A subsequent Continue preserves the single claim. |
| Walk from the Gym toward Foghorn Walk after the Signal Badge | The gate opens if Pell's berth lead is recorded. Otherwise the sign points to the shipping office. |

## Wrackford Gym acceptance

| Step | Expected result |
| --- | --- |
| Continue an older Bellmouth save and walk east | The cut opens only after the Signal Badge and Pell's berth lead. All three outdoor seams work in both directions. |
| Visit the Foghorn signal and roadside grass | The lookout has a Magnet with a clear return. The registered Lv. 21–24 table supports native encounters and captures. |
| Heal at Wrackford Clinic and try the west winch before the report | The clinic becomes the local whiteout checkpoint. The winch directs the player to berth three and the gap blocks Renn's platform. |
| Meet Finn, inspect the berth, save and continue | The report is recorded once. Finn and the device use repeat dialogue after Continue. |
| Raise the gangway, save on it, and continue | Both lanes open and the player resumes on the gangway. Return to the clinic and reenter the Gym with the span raised. |
| Lose to Renn and return | Whiteout heals the party at Wrackford Clinic and preserves the report and gangway. |
| Defeat Renn and speak to him with and without TM space | Winning records the battle. If the player saves before speaking, Continue retains the win and Renn can award the Dock Badge. Water Pulse is given when the Bag has room. Revisit after Continue and verify the single TM and the route back to Bellmouth. |

## Copperhold Gym acceptance

| Step | Expected result |
| --- | --- |
| Approach Wrackford's north cut before and after claiming the Dock Badge | The fence blocks the road before the badge. Both Wrackyard connections work in both directions after it opens. |
| Explore the lift turnout and grass | Pick up one Soft Sand, read the hull plaque, and return to the through road. Dax offers an optional battle. Wrackyard encounters and captures use the native land table. |
| Enter Copperhold Clinic and inspect the tram | The clinic heals and updates the whiteout checkpoint. The shutter blocks boarding with zero, one, or two relay repairs. |
| Repair all three relays and ride from both stations | Each relay keeps its indicator and flag across Continue. The third repair opens the shutter. Both station doors work and the Copperline road has a visible closure. |
| Inspect and test the Gym beams | The center beam blocks Halda until the player flips the test switch. Save and Continue on the open tiles, then check return to the lower street. Luce's optional battle has its own defeat flag. |
| Lose to Halda and return | Whiteout heals at Copperhold Clinic. The repaired tram and Gym test bay stay open. |
| Beat Halda, save, continue, and speak to her | The native defeat flag keeps the Copper Badge claim pending. The trainer card shows six badges after claiming. Shock Wave can be claimed once, including after clearing space in a full TM pocket. |

## Copperline and Highmoor acceptance

| Step | Expected result |
| --- | --- |
| Continue a Badge 6 save and visit both Copperhold stations | The relays and party persist. The player boards at the lower red door and returns through the red door under the green roof. The player stays visible at both landings. |
| Approach the north cut before and after claiming the Copper Badge | The fence holds before the badge. The cut and its matching sand lanes cross into Copperline in both directions after the badge. |
| Speak to Finn and turn the winch | The unbraced winch gives a hint. Finn's state survives Continue. The injured Wingull waits across the broken bridge. The winch restores the deck after Finn braces it. The rain clears. |
| Save on the bridge and continue | The player stays visible and can exit at both ends. Finn and Wingull appear by Highmoor Clinic. The Hard Stone remains a single claim. |
| Check the tower and Gym before the badge | Pell points the player to Corwin. The receiver stays off. The west lever opens the path to the east lever, and the east lever opens Corwin's deck. |
| Lose to Corwin, then win and save before the reward | Whiteout goes to Highmoor Clinic. Both gates stay open. Continue after the win lets Corwin award the Summit Badge. A full TM pocket keeps the Aerial Ace claim pending. |
| Reset the tower and speak to Pell | The receiver comes back on. Continue between the reset and survey preserves the pending handoff. Finn and Pell acknowledge the survey. Cloudstep is visibly closed until Pell's handoff, then both lanes open. The route back to Copperhold stays open. |

## Cloudstep Path and Coldrun acceptance

| Check | Expected result |
| --- | --- |
| Continue earlier saves before and after the Summit Badge | Both trail lanes require the Summit Badge and Pell's survey. Walk both sides of both new map seams and return to Highmoor. |
| Approach from the west and follow side paths | The clinic is accessible from the arrival street. The signed wind shelter and spillway have a return. Coldrun Pass is visibly closed before and after Petra. |
| Talk to Mina and slide toward the far shelf | A boulder stops the blocked lane. The clear lane reaches Never-Melt Ice. Return down the ice, exit, and Continue with the log and pickup intact. |
| Enter the Gym before and after the log | The summer intake and missing-log paths leave the crossing closed. The winter intake opens it after the log. Continue on the crossing and reach Petra. |
| Battle Petra, lose, win, and save before the reward | Whiteout goes to Coldrun Clinic. The log and crossing persist. Reopen after winning and claim the eighth badge and Ice Beam. With a full TM pocket, save the badge and claim the TM once when space is available. |
| Face Runa and Skye and encounter wild Pokémon | Both optional battles have different permanent defeat flags. Native wild encounters and captures work on Cloudstep Path and in the Icehouse. |

## Pokédex and existing habitats

- Regenerate [availability](AVAILABILITY.md) with `python3 scripts/validate-content.py --availability`. Check the original 106 entries retain their numbers and the four appended entries match the [roster plan](POKEDEX_ROSTER_PLAN.md).
- In mGBA, catch Rockruff in Tidepool Cave, Pineco in Sedge Flats, Torkoal on Kiln Road, and Gligar on Foghorn Walk. Confirm each is registered, open its field note, and Save and Continue.
- Buy the two stones at Reedbud Supply and the four items at Quay Supply. Test a purchased stone, the friendship level-up routes, and Gligar's nighttime level-up with and without a Razor Fang. Use an emulator clock with known local hours to verify the time gates and both ordinary Lycanroc forms.
- Open a legacy Mudkip entry and a fresh Froakie entry on the rebuilt ROM. Compare location, party, and story flags when continuing a copy of the Desktop save on both builds.

## Reproducible visual capture

Use the headless mGBA frame runner with disposable saves from each stage. For Copperhold, supply a Dock Badge save from before tram repair and a save with all three relays and Halda's test bay open. The capture script makes temporary continue-warp fixtures, checks the actual position in emulator memory, and writes native PNGs and a manifest. This procedure covers fixed views and alternate animation frames. Use a normal playthrough to verify warps and progression.

The saves are fixtures kept in this workspace. `release-froakie.sav` has the survey done and no badge, `gemma-milestone.sav` has the Shoal Badge with the sluice closed, and `isla-milestone.sav` has the Reed Badge with the sluice open and Cinder Gym still closed. The script copies each save before warping, so the fixtures stay unchanged. Compile the runner against a locally built mGBA 0.10.5 library. These paths match this workspace's local source and build folders. The capture script needs Python with Pillow.

```sh
clang -I .local/tools/mgba-source/include -I .local/tools/mgba-build/include \
  -L .local/tools/mgba-build -Wl,-rpath,"$PWD/.local/tools/mgba-build" \
  scripts/qa/mgba-capture.c -lmgba -o .local/qa/mgba-capture

.local/venv/bin/python scripts/qa/capture-maps.py \
  --runner .local/qa/mgba-capture \
  --nm .local/tools/arm-gnu-toolchain-14.2.rel1-darwin-arm64-arm-none-eabi/bin/arm-none-eabi-nm \
  --rom .local/engine/pokeemerald.gba --elf .local/engine/pokeemerald.elf \
  --save .local/qa/phase3-closeout/release-froakie.sav \
  --badge-save .local/qa/phase3-closeout/gemma-milestone.sav \
  --reed-save .local/qa/phase3-closeout/isla-milestone.sav --kiln-save .local/qa/cinder/tilda-win.sav \
  --signal-save .local/qa/badge4/orrin-won.sav --dock-save .local/qa/badge5/tour.sav \
  --yard-save .local/qa/badge5/renn-won.sav --copper-save .local/qa/badge6/tour.sav \
  --output .local/qa/visual/candidate
```

Preserve the baseline ROM and matching ELF, then capture with the same saves and coordinates for each candidate. A fixed midday clock prevents time-of-day palette changes from obscuring comparisons. Optional `--scenes` selects a smaller batch. Check framing and sprite layering at native resolution, compare water at both captured frames, and inspect the geometry before accepting a build. Record the ROM hash and review the affected scene again after each revision.

For a layout update, also save from the earlier ROM on a changed tile and continue that save in the candidate. Continue-warp captures load the current map directly and cannot reproduce a stale viewport from a normal save.

## Full-map audit

Prepare the pinned engine before generating the native 16 px per metatile renders. Review the stitched outdoor strips, the full layout of each interior, and native mGBA captures from both sides of a changed connection.

```sh
./scripts/build-rom --prepare
.local/venv/bin/python scripts/qa/render-maps.py .local/qa/layouts
python3 scripts/validate-content.py --all-advisories
python3 scripts/qa/scan-assemblies.py
```

Follow [Map QA techniques](MAP_QA_TECHNIQUES.md) to read the renders, scan candidates, and validator advisories.

Inspect collision, object layering, changing water, and scripted tile changes in mGBA, because the static render flattens the background layers. Record the checked ROM and findings in [MAP_AUDIT.md](../MAP_AUDIT.md).

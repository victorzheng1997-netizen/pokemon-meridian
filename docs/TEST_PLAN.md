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
| Leave home, walk to east gate | Finn blocks the passage and directs a player without a starter to Larch |
| Enter lab, cancel a choice | No party member, no items, and all three choices still available |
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
| Buy and sell at Saltbloom Supply | Valid transactions update funds and inventory. A rejected purchase preserves both. |
| Buy and use TM17 Protect | The learned move appears and the TM remains in the bag. Check summary-screen relearning independently. |
| Heal and access storage at Saltbloom Clinic | HP, PP, and status reset. The storage PC is reachable. A later whiteout returns to this clinic. |
| Inspect the Pokédex on the prior save | The known starter appears under its new regional number and keeps its seen and caught state |

Run the static verifier for the current encounter probabilities and roster coverage. Test both the engine-overlay upgrade and a clean build when changing the integration patch.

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
| Revisit the caves after the win | The warden is gone. Read the Reedbud Town ledger, then return to Saltbloom on foot. |
| Save and reset | The badge, TM, cache, and trainer flags persist. |

Time a first-time player separately from the guided regression route. Record game time at the survey turn-in and at the first badge along with the battles, catches, and optional stops taken.

For a play-based review, begin with a fresh game and capture the choices made through the opening. Walk a dry route and a detour with real controller inputs. Record trainer choices, attempted catches, healing, and setbacks. Run unprepared and prepared gym attempts on separate copies of a save. Report a scripted or guided run as such, and use fixed-position screenshots for visual comparison only.

## Reproducible visual capture

Use the headless mGBA frame runner with two disposable save sources. Choose a Meridian save with a starter and a second save with the Shoal Badge. The capture script reads both files, makes temporary continue-warp fixtures, checks the actual position in emulator memory, and writes native PNGs and a manifest. It does not write back to the source saves. This procedure covers fixed views and alternate animation frames. Use a normal playthrough to verify warps and progression.

Compile the runner against a locally built mGBA 0.10.5 library. These paths match this workspace's local source and build folders. The capture script needs Python with Pillow.

```sh
clang -I .local/tools/mgba-source/include -I .local/tools/mgba-build/include \
  -L .local/tools/mgba-build -Wl,-rpath,"$PWD/.local/tools/mgba-build" \
  scripts/qa/mgba-capture.c -lmgba -o .local/qa/mgba-capture

.local/venv/bin/python scripts/qa/capture-maps.py \
  --runner .local/qa/mgba-capture \
  --nm .local/tools/arm-gnu-toolchain-14.2.rel1-darwin-arm64-arm-none-eabi/bin/arm-none-eabi-nm \
  --rom .local/engine/pokeemerald.gba --elf .local/engine/pokeemerald.elf \
  --save .local/qa/pre-badge.sav --badge-save .local/qa/post-badge.sav \
  --output .local/qa/visual/candidate
```

Preserve the baseline ROM and matching ELF, then capture with the same saves and coordinates for each candidate. A fixed midday clock prevents time-of-day palette changes from obscuring comparisons. Optional `--scenes` selects a smaller batch. Check framing and sprite layering at native resolution, compare water at both captured frames, and inspect the geometry before accepting a build. Record the ROM hash and review the affected scene again after each revision.

For a layout update, also save from the earlier ROM on a changed tile and continue that save in the candidate. Continue-warp captures load the current map directly and cannot reproduce a stale viewport from a normal save.

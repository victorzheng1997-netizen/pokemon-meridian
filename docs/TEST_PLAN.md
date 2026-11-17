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
| Leave home, walk to east gate | Tern blocks the passage and directs a player without a starter to Sedge |
| Enter lab, cancel a choice | No party member, no items, and all three choices still available |
| Choose each starter in separate runs | Exactly one level 5 Pokémon in the party, correct species, Pokédex unlocked, supplies granted once |
| Talk to Tern and win | Battle loads Rockruff at level 4, player party heals, east passage opens |
| Lose to Tern | Scene resumes at the gate with a healed party and an open east passage |
| Cross the town boundary in both directions | Only the existing walkable opening connects the maps. No edge collision trap. |
| Walk through tall grass, catch a Pokémon | A legal route species spawns in the listed level range and can be caught |
| Battle Pip and Lio | Each starts and resolves with the expected party. Wins persist across map reload. |
| Pick up the cove cache | One Potion is granted. Re-entering the route leaves the cache collected. |
| White out before visiting Lantern Station | Respawn in the home with a healed party |
| Heal and access storage at Lantern Station | Healing restores HP, status, and PP. Storage opens without a dead end. |
| White out after visiting Lantern Station | Respawn in the Center with a healed party |
| Save and reset | Continue returns to the saved map, position, party and state. Tern and collected items stay resolved. |

Inspect the maps at 240×160 during scrolling and transitions. Capture room edges, warps, sign readability, the beach and dock, the route canopy, and battle transitions. Test compile and play separately and record which ROM hash was tested.

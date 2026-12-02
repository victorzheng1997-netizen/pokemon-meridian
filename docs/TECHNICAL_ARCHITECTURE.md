# Technical architecture

## Engine and sources

- The build pins pokeemerald-expansion tag `expansion/1.17.2`, commit `79dd436920845ebc145577649de624f65298c209`.
- `game/data/maps/Meridian*/` contains Porymap map events and Poryscript sources. `game/data/layouts/Meridian*/` holds the corresponding native binary layouts and borders.
- `game/data/meridian/` contains standalone project event data. `patches/meridian.patch` registers Meridian with upstream and carries narrow engine edits.
- `.local/engine/` is the prepared editor and build tree. It contains generated assembly, engine assets, intermediate objects, debug symbols, and the local ROM. Keep saves and debugging files under `.local/`.
- Battle, inventory, Pokémon storage, save serialization, and naming are engine features. The save structure is unchanged from the pinned engine, and Meridian uses the independent cartridge code `MRDE`.

### Rebuild from scratch

Run from a fresh Meridian checkout on Apple Silicon macOS with Homebrew and Xcode Command Line Tools. The Phase 7 piece 33 reference build used Arm GNU Toolchain 14.2.Rel1 (GCC 14.2.1, Binutils 2.43.1) and Poryscript 3.6.1, both pinned by `scripts/setup-macos`. The host used macOS 27.0.1, Apple Git 2.50.1, Apple clang 17.0.0, GNU Make 3.81, Python 3.9.6, pkg-config 3.0.10, and libpng 1.6.59.

```sh
(
    set -eu
    test ! -e .local/engine
    ./scripts/setup-macos
    git clone --depth 1 --single-branch --branch expansion/1.17.2 \
        https://github.com/rh-hideout/pokeemerald-expansion.git .local/engine
    test "$(git -C .local/engine rev-parse HEAD)" = 79dd436920845ebc145577649de624f65298c209
    git -C .local/engine apply --verbose --check --whitespace=error-all \
        "$PWD/patches/meridian.patch"
    ./scripts/build-rom
    printf '%s  %s\n' \
        92c13780955c3cc5e4cbaf7dab1cb4173c573054396a45187774903f4d1054b4 \
        .local/engine/pokeemerald.gba | shasum -a 256 -c
)
```

The build script applies the patch, syncs `game/`, compiles the Poryscript sources, and links the ROM. It creates `.local/applied-integration.patch` and `.local/content-hashes.json` during the build. The checksum above is for the 2026-12-01 reference ROM.

## Opening state

New Game initializes normal expansion save data, then starts on the home heal point at tile (5, 4). The lab grants a level 5 starter, enables the party and Pokédex, and adds 10 Poké Balls and 3 Potions. Flags use the engine's persistent flag storage. The three starter objects are suppressed by the standard party-unlock flag. Finn occupies the only connected exit tile before their battle resolves and is removed on either outcome. The cove cache uses its own permanent one-time flag.

Meridian appends map group and layout IDs. Keep existing IDs stable for development saves.

## Expansion trainer allocation

Allocate overworld trainer IDs sequentially. The existing 35 spare IDs and 93 additional bits provide **128 slots** after trainer 887.

| Trainer IDs | Permanent defeat flags | Status |
| --- | --- | --- |
| 0–863 | `0x500 + id` | Existing native mapping, including Meridian's opening at 855–863 |
| 864–887 | `0x8E5 + (id - 864)` | Existing Meridian trainers |
| 888–922 | `0x8E5 + (id - 864)` | Available in the current ROM |
| 923–1015 | `0x493 + (id - 923)` | Available in the second bank |

The second bank uses the 93 contiguous unused permanent flags between Emerald's last visible-item flag at `0x492` and its first Gym completion flag at `0x4F0`. Every bit in the bank has an unused declaration in the pinned Emerald header. The matching symbols have no Emerald engine or Meridian callers. Reserve the bank from future item, object and quest flags. Each bit already fits in the existing 300-byte flag array. The daily clear begins at `0x920` and ends at `0x95F`. The temporary clear also lies outside both banks. Existing save offsets and trainer defeat mappings carry forward unchanged.

The pilot fits in the first bank. The engine supports both banks with a maximum of 1016 overworld trainer slots. Update `TRAINERS_COUNT_EMERALD` to one past the highest assigned trainer as parties are registered. Partner pseudo-IDs derive from the configured maximum, so rebuild all consumers together.

The disposable trainer 923 ROM was tested in mGBA using an older Badge 5 save. A real battle set `0x493`. Using the in-game Save command and restarting through Continue on the same RTC day preserved that bit, both original trainer ranges, and seeded daily flags `0x920` and `0x95F`. Interacting again returned to ordinary NPC dialogue. Continuing the same save with the RTC advanced one day cleared both daily sentinels and preserved all trainer flags. The test trainer and its event are excluded from the normal ROM. The upper boundary is covered by compile-time range checks.

### Side route reservations

Reserve these IDs for the approved Reedwater Loop and Old Quarry Road batch. Append the entries to the integration patch when each route enters implementation.

| Route | Group 75 map ID | Layout ID | Trainer IDs | Trainer defeat flags | Visible item flags | Hidden item flag | Latch flag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Reedwater Loop | 75 | 861 | 922–925 | `0x91F`, `0x493`–`0x495` | `0x269`, `0x26A` | `0x26B` | |
| Old Quarry Road | 76 | 862 | 926–930 | `0x496`–`0x49A` | `0x26C`, `0x26D` | `0x26E` | `0x26F` |

Reedwater uses `FLAG_BADGE02_GET` and Old Quarry uses `FLAG_BADGE03_GET`. Keep Lantern Tunnel's existing warp slots 0 and 1 and append the quarry exit at slot 2.

The engine fills all cardinal connections and selects a walking transition by direction and coordinate. On Reedwater, the planned north offsets of −36 and 60 put the Tidetop and Reedbud mouths at x 4–5 and x 72–73 respectively. Walk both mouths in both directions on the wired ROM. In Cinder Quay, keep the existing Kiln Road connection before the new quarry connection. The engine's inclusive upper bounds check can match the quarry at x 27, where Kiln Road begins. Keep their rendered spans disjoint at x 26/27 and check the existing Kiln Road crossing during quarry review.

### Badge 5 reservations

Victor approved this batch in [Badge 5 zoning](badge5/ZONING.md). Reserve the following slots and append the entries in this order as the maps enter implementation.

| Map | Group 75 index | Layout ID |
| --- | ---: | ---: |
| Fogwatch Village | 77 | 863 |
| Fogwatch Shop | 78 | 864 |
| Fogwatch Keeper's Cottage | 79 | 865 |
| Salvage Barge Deck | 80 | 866 |
| Salvage Barge Hold | 81 | 867 |

| Trainers | Trainer IDs | Permanent defeat flags |
| --- | --- | --- |
| Barge guard and three optional crew | 931–934 | `0x49B`–`0x49E` |
| Two optional Wrackford Gym juniors | 935–936 | `0x49F`–`0x4A0` |

Reserve `0x270` as `FLAG_MERIDIAN_BARGE_DEVICE_READ`. The hold records this evidence and Finn uses it to file the existing `FLAG_MERIDIAN_DOCK_LOGS` report (`0x3C`). The guard uses its native defeat flag. Dock Bridge, Dock Badge, and Water Pulse TM flags keep their existing meanings.

The reservation audit found 77 registered maps in group 75 (indices 0–76), 862 layouts, and trainer IDs assigned through 930. The six trainer bits are in the existing second bank and `0x270` was unused.



The engine distinguishes tutorial mode from healing after an early rival loss. Meridian checks the full tutorial mask so the heal bit alone starts an ordinary trainer battle. The Gen 3-style whiteout uses the last visited Meridian heal location. The in-game region map and bespoke title presentation remain planned. [Geographic design reference](REGION_PLAN.md#world-map-north-star)

## Map music

Meridian assigns the pinned engine's Emerald tracks in each map header. Clinics and shops use the standard Center and Mart themes. The eight Gyms use the Gym theme. Homes and ordinary civic interiors generally share their settlement's track. The engine carries a shared track across the doorway and plays its native battle music and fanfares when appropriate.

| Stretch | Cues and location fit |
| --- | --- |
| Seabell to Saltbloom | Littleroot for Seabell and home, Birch's lab theme for Larch, Routes 101 and 104 for the first route and coastal boardwalk, and Dewford for Saltbloom and Brine House. |
| Tidepool and Reedbud | Shoal Cave's Mt. Pyre cue for the tidal cave, Route 119 for the marsh trail, and Verdanturf for Reedbud and its field house. |
| Sedge Flats to Clayturn | Route 110 for the lowland road and Finn's rematch stretch, the Oldale theme used at Lavaridge for Cinder Quay and its working interiors, Route 113 for the ash and kiln road, and Fallarbor for the freight village. |
| Bellmouth | Slateport for the harbor, records, ferry and residential interiors. The Oceanic Museum theme marks the museum. The Aqua/Magma Hideout theme carries across both Sluice floors, and the Mart theme across both store floors. |
| Foghorn Walk to Copperhold | Route 104 returns along the coast, Lilycove marks Wrackford's port, Abandoned Ship underscores Dry Dock's salvaged hulls and hidden device, and Route 110 leads through Wrackyard to Copperhold's Rustboro industrial-town cue. |
| Copperline to Coldrun | Route 119 fits Copperline's rain and footbridge. Fortree marks Highmoor, and Mt. Pyre's summit theme marks the Signal Tower. Route 120 plays on the exposed Cloudstep climb. Sootopolis fits the enclosed Coldrun reservoir, and Shoal Cave's theme returns in the Icehouse. |

## Sluice Worker trainers

Use `TRAINER_CLASS_SLUICE_WORKER`, the native Emerald Sailor front pic (`TRAINER_PIC_SAILOR`), and his standard encounter cue (`TRAINER_ENCOUNTER_MUSIC_MALE`) in each Sluice Worker party record. The class uses the default Poké Ball and a payout rate of 8, the same as Sailor. This class has no battle mechanics overrides.

## Survey and regional Pokédex

The two gauge readings use separate permanent flags. Nora records the turn-in when both are present. If the Ball pocket is full, she holds the three Great Balls behind a separate pending flag until there is room. Entering Saltbloom's clinic updates the whiteout destination. New map, trainer, flag, and heal IDs append to the existing opening data.

The engine's Emerald regional order points to `game/include/constants/meridian_dex.h`. Caught and seen bits use national indices. The first 106 regional numbers are preserved. Gligar, Gliscor, Pineco, and Forretress append as 107–110. Original field notes in `game/src/data/pokemon/meridian_pokedex_descriptions.h` supply text for 16 species through the engine's description lookup. Other entries use the pinned species descriptions. The validator reads native metatile behaviors, checks each weighted land encounter slot against the roster, and reports which wild species are reachable before the first badge. The Shoal Badge uses the engine's first badge flag. The cave warden stands off the main ledge when a badge holder enters.

The availability report combines reachability checks with the configured engine evolution data and covers the playable opening through the Glacier Badge. Flags open the cave approach, lower Reedbud's plank, and clear the gym door after the old drum is read. Reedbud's east gate moves when the second badge is earned. Sedge Flats and Cinder Quay restore NPC positions from the rematch and manifest flags. Reedbud's plank and Cinder's shutters keep their passable layout in the base map so an opened crossing is a valid Continue position. Their load scripts draw the closed state while each flag is unset. [Regional availability](AVAILABILITY.md)

The Cinder freight gate uses the same loaded-tile pattern with the native third badge flag. Kiln Road and Bellmouth use map numbers 25–28. Bellmouth Gym appends map 29. Bellmouth Clinic has its own heal location. Pell's record uses flag `0x38`. The short bell, open signal rail, and Roar reward use flags `0x39–0x3B`. Orrin sets the native fourth badge flag. Bellmouth's fog uses a local overworld blend setting.

Foghorn Walk, Wrackford, Dry Dock, Wrackford Clinic, and Wrackford Gym append maps 30–34. The Foghorn gate checks both Pell's record and the fourth badge. Dry Dock's report, Gym gangway, Water Pulse claim, and Magnet use flags `0x3C–0x3F`. Wrackford Clinic registers the new whiteout checkpoint. Renn's battle writes the native trainer defeat flag. The ensuing conversation awards the native fifth badge, which is the engine's Surf badge requirement. The Surf HM and a playable field unlock remain future progression.

Wrackyard, Copperhold, Copperhold Clinic, and Copperhold Gym append maps 35–38. The fifth badge opens Wrackford's three-tile north gate. Copperhold's relays use flags `0x40–0x42` and enable the reciprocal station doors. The Gym test bay, pending TM claim, and Soft Sand use flags `0x43–0x45`. The clinic sets the local whiteout checkpoint. Halda sets the native sixth badge flag after the battle has returned to the field.

Copperline, Highmoor, its clinic, the Signal Tower, and the Gym append maps 39–43. The north cut checks the native sixth badge flag. The brace, rescue, and Hard Stone use flags `0x46–0x48`. The paired bridge landings use native transition tiles and fixed elevation 4, which restores sprite priority when Continue starts on the deck. The rescue state switches the route from rain to clear weather. The west and east levers, Aerial Ace, signal reset, and raw survey use flags `0x49–0x4D`. Corwin awards the native seventh badge flag. The survey is a permanent story flag.

Cloudstep Path, Coldrun, its clinic, the Icehouse, and the Gym append maps 44–48. Cloudstep checks the native seventh badge flag and the survey flag. The Icehouse uses native `MB_ICE` sliding on elevation 3. Mina's log and the Gym crossing use `0x4E` and `0x4F`. Never-Melt Ice and Ice Beam use `0x54` and `0x55`. Trainer IDs 883–885 use permanent defeat flags. Petra sets the native eighth badge and the TM can be claimed on a later visit if the Bag is full.

All 49 Meridian maps through Badge 8 are registered in group 75 and have a Continue fallback for a saved position that lands outside a revised layout or on collision. Future town insertions append map IDs and preserve existing warp slots and progression. [Settlement implementation plan](SETTLEMENT_IMPLEMENTATION_PLAN.md#save-and-progression-contracts)

## Mechanics baseline

The pinned expansion sets `GEN_LATEST` to `GEN_9`. Meridian uses the modern per-move physical/special split and the engine's selected stats, move data, and level-up learnsets. Species and moves absent from Scarlet and Violet use the latest definitions supported by the pin.

- Battle Bond uses the expansion's Gen 7 setting. Greninja transforms into Ash-Greninja after a direct knockout if the battle continues and reverts at the end. In Ash form, Water Shuriken uses 20 power per hit and a fixed three-hit count. Meridian grants this ability to Larch's Frogadier at its existing Lv. 36 evolution requirement. The game recognizes this starter from its original met location and level. The starter retains its gender through evolution and transformation, so the Battle Bond forms use the regular Greninja gender ratio. All Greninja forms share the same Pokédex entry.
- Reusable TMs use the engine's Gen 5–8-style setting so players can teach the same move to multiple team members. The summary relearner handles eligible level-up moves and restores the relearned move's PP.
- The engine scales critical capture thresholds by regional Pokédex size and counts national caught records. With 123 regional entries, the five positive tiers start at 6, 29, 57, 86, and 114 caught, compared with 6, 28, 56, 84, and 111 on the 120-entry roster. The capture formula, ordinary shake calculation, and RNG use the pinned engine.
- Quay Supply sells the Thunder Stone for Magneton. The pin also recognizes leveling up in New Mauville, a legacy rule whose location is outside Meridian.
- Linking Cord is the pinned engine's single-player alternative to ordinary trade evolution and is sold by Quay Supply. Trades requiring particular held items need their own access and verification.
- Gligar evolves on a nighttime level-up while holding a Razor Fang. The pin includes a direct-use rule for the optional bag-use mode. Meridian's configuration keeps that mode disabled.

### Clayturn Day Care

Clayturn opens after the Kiln Badge. Meridian uses the Emerald-style two-slot Day Care, with deposit, level gains and withdrawal fees, the paddock display, and pickup from the attendant. A Pokémon that learns a move while in care replaces its oldest move if all four slots are full. The engine checks for Eggs on a 256-step cycle and uses the Emerald-era 20%, 50%, and 70% compatibility rates before any Oval Charm modifier. Eggs hatch as the party walks. This replaces Scarlet and Violet's picnic, Egg Basket, and Egg Power flow. The save stores the deposited Pokémon and a pending Egg flag. Offspring data is generated on pickup, so an older save with an Egg waiting uses the current inheritance rules when the attendant hands it over. Eggs already in the party retain their data.

The pinned Gen 9 configuration governs Egg Groups, Ditto restrictions, Lv. 1 hatching, Egg Move inheritance, Poké Ball inheritance, Everstone natures, and IV inheritance. A Destiny Knot changes three inherited IVs to five. Depositing the second Pokémon can trigger Gen 9 Mirror Herb transfer if the recipient holds the item, has an empty move slot, and can learn an Egg Move known by the other Pokémon. Azurill and other cross-generation babies require no incense.

The integration patch gives a parent with two regular Ability slots an 80% chance to pass its slot and 20% to pass the other. Hidden Ability inheritance uses the pin's 60% roll and regular fallback. Nidoran♀/Nidoran♂ and Illumise/Volbeat use a 50:50 species roll at pickup, including compatible male-parent pairings with Ditto. An Everstone can pass the father's foreign regional form when both parents resolve to the same offspring family. The mother's Everstone retains its precedence. [Pinned Day Care source](https://github.com/rh-hideout/pokeemerald-expansion/blob/79dd436920845ebc145577649de624f65298c209/src/daycare.c) · [Scarlet and Violet picnic overview](https://press.pokemon.com/en/releases/NEW-POKEMON-PICNICS-AND-MORE-REVEALED-FOR-THE-POKEMON-SCARLET-AND-POKE)

Ash-Greninja uses the pinned `pokeemerald-expansion` front sprite and palettes. The close-up player-side sprite adapts MM980's Ash-Greninja back sprite from PorousMist326's DPPt-style resource. It uses the engine's shared normal and shiny palettes and is framed to show the wrapped tongue scarf and water shuriken above the battle text box. [DPPt-style back sprite resource](https://www.pokecommunity.com/threads/the-dppt-style-gen-vi-and-beyond-backsprite-resource.448065/)

The build records the applied integration patch under `.local/`. When that patch changes, it computes and applies the difference in the engine checkout. A conflicting editor change blocks the update before the checkout is modified. The first opening commit is recognized when upgrading a pre-existing build that predates this record.

## Tooling and map edits

1. Run `./scripts/setup-macos` for the documented libpng and pkg-config dependencies and local ARM GCC, Porymap 6.3.1, Poryscript 3.6.1, and mGBA 0.10.5. If using an existing devkitARM, export `DEVKITARM`. For another toolchain, set `TOOLCHAIN` to its root. A custom `PORYSCRIPT` executable needs its adjacent command and font configs.
2. Run `./scripts/build-rom --prepare`. It materializes the pinned checkout and compiles the Poryscript sources into engine assembly includes.
3. Open `.local/engine/` as an Emerald project in Porymap. For existing Meridian maps, copy the saved native map JSON and layout binaries back to their paths under `game/`. The build detects editor changes that have yet to be copied back.
4. For registry or engine edits, regenerate the integration patch with `git -C .local/engine diff > patches/meridian.patch`. Keep newly authored files under `game/`; the patch is for changes to upstream tracked files.
5. Run `./scripts/build-rom` and follow the test plan. Verify a fresh boot after map ID or save changes.

The first checkout needs network access. Afterwards, a build uses the pinned checkout and the installed tools. The stock expansion campaign was used as a source dependency. Baseline validation covered upstream host tooling and source generation. The boot and gameplay checks use Meridian's ROM.

## Optional Exp. Share

The Gen 6 key item and the in-game Options row both toggle permanent flag `0x68`. It starts off. The title-screen Options menu omits this save-specific setting. Proposed item pickup is from a researcher at Bellmouth's planned maritime museum, before Orrin and independent of the Sluice story. The item can serve as an introduction to the setting while players can toggle it earlier from Options.

Run `python3 scripts/level-curve.py --exp-share off` to tune Gym arrival levels. Repeat with `--exp-share on` to check the extra experience. In the current two-member model with optional fights and eight wild wins per stretch, median arrivals with it off/on are Lv. 20/21 vs. 21/21 at Orrin, 23/23 vs. 23/24 at Renn, and 33/33 vs. 36/36 at Petra. The model gives non-participants half base experience before level scaling and assumes all modeled party members are eligible for experience. These results are arrival estimates for the current trainer roster.

## Fishing and the real-time clock

| Rod | Gift | Permanent claim flag |
| --- | --- | --- |
| Old Rod | Seabell dockhand after the opening battle with Finn | `0xE9` |
| Good Rod | Bellmouth dock watch after the Kiln Badge | `0x1AA` |
| Super Rod | Wrackford salvager after the Dock Badge | `0x1AB` |

All three flags were unused in the pinned Emerald engine. The NPC records the claim only after the Bag accepts the rod. The tables cover Seabell, Routes 1 and 2, Saltbloom, Reedbud, Cinder Quay, Bellmouth, Wrackford and Coldrun. Fishing uses native rod slot weights and controls. Seabell and Bellmouth have distinct night tables from 20:00 to 05:59 on the in-game RTC. Other periods and maps use their default table. The availability report combines first shoreline access and rod milestones.

### Expansion systems emulator checks

On a disposable copy of an older save, the Exp. Share Key Item was provided as test inventory. Using it from the Bag switched sharing on and off. Each state persisted through the in-game Save command and a fresh Continue.

With the revised Wrackford piers, the Super Rod started battles from (10, 22) and (28, 24) facing south. It also worked at the west quay from (2, 17) facing south. The Good Rod started a battle from Bellmouth (13, 5) facing north. The validator derives bank reachability from the map blocks.

A controller-driven grass encounter on Tidetop Trail produced the 1% Lv. 11 Ralts. The disposable test varied mGBA's initial RNG state between attempts so the case could be reproduced. A Master Ball added Ralts to the party through the normal battle Bag. ROM SHA-256: `b3c1d58a368b399ec799c51268d38942566611243e581ede101b16664cafd0bb`.

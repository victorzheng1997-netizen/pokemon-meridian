# Technical architecture

## Engine and sources

- The build pins pokeemerald-expansion tag `expansion/1.17.2`, commit `79dd436920845ebc145577649de624f65298c209`.
- `game/data/maps/Meridian*/` contains Porymap map events and Poryscript sources. `game/data/layouts/Meridian*/` holds the corresponding native binary layouts and borders.
- `game/data/meridian/` contains standalone project event data. `patches/meridian.patch` registers Meridian with upstream and carries narrow engine edits.
- `.local/engine/` is the prepared editor and build tree. It contains generated assembly, engine assets, intermediate objects, debug symbols, and the local ROM. Keep saves and debugging files under `.local/`.
- Battle, inventory, Pokémon storage, save serialization, and naming are engine features. The save structure is unchanged from the pinned engine, and Meridian uses the independent cartridge code `MRDE`.

## Opening state

New Game initializes normal expansion save data, then starts on the home heal point at tile (5, 4). The lab grants a level 5 starter, enables the party and Pokédex, and adds 10 Poké Balls and 3 Potions. Flags use the engine's persistent flag storage. The three starter objects are suppressed by the standard party-unlock flag. Finn occupies the only connected exit tile before their battle resolves and is removed on either outcome. The cove cache uses its own permanent one-time flag.

Meridian appends map group and layout IDs. Keep existing IDs stable for development saves. Trainer IDs 855–863 cover the playable slice and exhaust the upstream Emerald trainer flag array. System flags begin immediately after it. Reclaim unused legacy trainer slots or design a save migration before expanding trainer capacity.

The engine distinguishes tutorial mode from healing after an early rival loss. Meridian checks the full tutorial mask so the heal bit alone starts an ordinary trainer battle. The Gen 3-style whiteout uses the last visited Meridian heal location. Opening music uses the engine's silent track, with standard battle and service cues. A regional map and bespoke title presentation remain planned.

## Survey and regional Pokédex

The two gauge readings use separate permanent flags. Nora checks both flags before offering the reward and sets the turn-in flag only when the bag accepts it. Entering Saltbloom's clinic updates the whiteout destination. New map, trainer, flag, and heal IDs append to the existing opening data.

The engine's Emerald regional order points to `game/include/constants/meridian_dex.h`. Caught and seen bits use national indices. The patch changes which entries appear in the regional list and their display numbers while keeping the save fields and national indices intact. The validator reads native metatile behaviors, checks each weighted land encounter slot against the roster, and reports which wild species are reachable before the first badge. The Shoal Badge uses the engine's first badge flag. The cave warden uses that flag to clear the inspection shelf on entry.

The build records the applied integration patch under `.local/`. When that patch changes, it computes and applies the difference in the engine checkout. A conflicting editor change blocks the update before the checkout is modified. The first opening commit is recognized when upgrading a pre-existing build that predates this record.

## Tooling and map edits

1. Run `./scripts/setup-macos` for the documented libpng and pkg-config dependencies and local ARM GCC, Porymap 6.3.1, Poryscript 3.6.1, and mGBA 0.10.5. If using an existing devkitARM, export `DEVKITARM`. For another toolchain, set `TOOLCHAIN` to its root. A custom `PORYSCRIPT` executable needs its adjacent command and font configs.
2. Run `./scripts/build-rom --prepare`. It materializes the pinned checkout and compiles the Poryscript sources into engine assembly includes.
3. Open `.local/engine/` as an Emerald project in Porymap. For existing Meridian maps, copy the saved native map JSON and layout binaries back to their paths under `game/`. The build detects editor changes that have yet to be copied back.
4. For registry or engine edits, regenerate the integration patch with `git -C .local/engine diff > patches/meridian.patch`. Keep newly authored files under `game/`; the patch is for changes to upstream tracked files.
5. Run `./scripts/build-rom` and follow the test plan. Verify a fresh boot after map ID or save changes.

The first checkout needs network access. Afterwards, a build uses the pinned checkout and the installed tools. The stock expansion campaign was used as a source dependency. Baseline validation covered upstream host tooling and source generation. The boot and gameplay checks use Meridian's ROM.

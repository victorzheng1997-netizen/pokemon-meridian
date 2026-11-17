# Development log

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

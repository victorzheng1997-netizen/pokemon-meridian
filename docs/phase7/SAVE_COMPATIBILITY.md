# Save compatibility from the release candidate

Victor approved one clean save break before his playthrough. The manifest in this slice is a development baseline. Freeze it against the first release candidate used for the playthrough, then keep the frozen manifest, ROM, ELF, engine source revision and native saves together. Every fix build must pass the lock check and load the release candidate's saves in mGBA. Claude and Victor must both approve any change to the frozen lock.

## Check and update the lock

Run from the checkout root with the ARM toolchain installed. Point `--engine` at the engine source that produced the ELF. Without `--elf`, the command reads that engine's `pokeemerald.elf`.

```sh
python3 scripts/qa/save_lock.py check
python3 scripts/qa/save_lock.py write --engine "$rc_engine" --elf "$rc_elf"
python3 scripts/qa/save_lock.py check --engine "$fix_engine" --elf "$fix_elf"
```

`check` leaves the manifest untouched and exits nonzero on an incompatible change. `write` is the deliberate regeneration step. Before the freeze, review the generated diff before committing. After the freeze, keep using `check` against the frozen file unless both owners have approved its replacement. Bit-packed IDs and all existing field offsets and widths are pinned. A new entry can follow an existing table or use a supported unused tail, such as the suffix of the daily flag bank. An addition still has to satisfy the existing save sizes, sector geometry and ID width. A new warp or object may be appended to a map, and the order of all existing entries is checked.

A numeric `FLAG_UNUSED_0x…` placeholder can be renamed at the same value if the value has one name in each build and is outside the temporary and arithmetic trainer flag banks. Bits referenced by saved map objects remain reserved.

The extractor reads ROM data and symbol addresses from the linked ELF. The pinned ARM compiler evaluates the paired headers for constants and C layouts. The extractor checks the linked map, layout and script tables, object flags and warp records, compiled regional Dex order, TM/HM item mappings and rematch rows. The flash chunk table and linked SaveBlock3 symbol verify the structure sizes from the compiler probe. Object entries capture local-ID bindings to names, scripts, flags and clone targets where present. Flash budgets record payload and spare space per block. The manifest includes the engine IDs and inherited maps present in the build. [Save lock manifest](save_lock.json)

Each map's `walkability` grid records its linked layout before scripted tile changes. Rows start at the upper left. A `#` denotes nonzero collision or the engine's undefined tile. A hex digit records the elevation of a collision-free cell, including Surf and bridge elevations. If a fix blocks or removes a previously collision-free cell, or changes its elevation, `check` reports the map and zero-based coordinate. Opening a blocked cell passes. Map scripts, directional metatile behavior and connections still need the regular seam and Continue checks.

| Coverage | Count |
| --- | ---: |
| Flag / variable symbols | 2,352 / 502 |
| Trainer symbols / Frontier IDs / trainer flag overrides | 1,789 / 300 / 25 |
| Rematch symbols / compiled rematch rows | 80 / 78 |
| Active map groups / maps / layout IDs | 35 / 673 / 922 |
| Map cells covered by the collision and elevation check | 413,909 |
| Warp slots / map object records / named local-ID constants | 1,661 / 3,492 / 1,251 |
| Special slots / script opcodes / map script types | 643 / 231 / 7 |
| Item / species / move symbols | 1,027 / 1,673 / 984 |
| National Dex symbols / regional Dex positions / linked TM and HM mappings | 1,027 / 183 / 78 |
| Stored structure layouts | 18 |

The item symbols include Meridian's Survey Log and Lunar Feather. The regional Dex position is also the index for saved DexNav search levels. The special count includes the reserved former migration slot.

| Flash payload | Used bytes | Budget | Spare |
| --- | ---: | ---: | ---: |
| SaveBlock1 | 15,568 | 15,872 | 304 |
| SaveBlock2 | 3,884 | 3,968 | 84 |
| SaveBlock3 | 312 | 1,624 | 1,312 |
| Pokémon Storage | 34,144 | 35,712 | 1,568 |

The Meridian SaveBlock3 fields `itemFlags` and `dexNavSearchLevels` start at `0x01` and `0x6f`. The existing `dexNavChain` starts at `0x00`.

## Piece 35 release-candidate carry-over

Save normally on the frozen release candidate at an early checkpoint and a late or postgame checkpoint. Archive the originals and run the following against the first fix build with the same manifest. The runner uses normal title and Save input in mGBA and only writes disposable copies in the new output folder. It can also take pre-made pending fixtures as `--fixture` inputs. The two `--pending-*` options copy a native build-A fixture and change only the pending destination fields and their sector checksums.

```sh
python3 scripts/qa/save_lock.py check --engine "$rc_engine" --elf "$rc_elf"
python3 scripts/qa/save_lock.py check --engine "$fix_engine" --elf "$fix_elf"
.local/venv/bin/python scripts/qa/save-carryover.py \
  --a-engine "$rc_engine" --a-rom "$rc_rom" --a-elf "$rc_elf" \
  --b-engine "$fix_engine" --b-rom "$fix_rom" --b-elf "$fix_elf" \
  --manifest "$frozen_manifest" --out "$evidence_dir" \
  --fixture "$rc_route_save" --fixture "$rc_postgame_save" \
  --pending-coordinate MeridianFogwatch 10 9 --pending-slot MeridianFogwatchShop 0
```

The harness checks the selected Continue action and flash generation, the live party and party count, decrypted bag quantities, persistent flags and vars, PC boxes, map and player tile, and a play clock that resumes. It saves again on build B and repeats Continue twice. The vars comparison covers the saved bank outside the temporary range. The PC comparison covers Pokémon in all 14 boxes, the selected box, names and wallpapers. The engine can reset map-local flags, set visit flags, and initialize `VAR_DAYS` from the RTC on the first Continue of an older seed. The harness checks those arrival changes and still compares the full persistent vars between builds. A fix build that changes a fixture's arrival state needs review. The emulator check covers battery saves.

## Collision and carry-over follow-up

The piece 36 reservation build at `d0b3cae3` supplied both test ROMs. The dev ROM was `2dea476f79cb9294022d82a3b468792ed29c21b62ab80d061832e9fc45e1d526` and the `RELEASE=1` ROM was `3e7f7bf951ec4d1b42b3e0b12b709b6f2fd9c6c2043eed33197432ec5373a843`. Both passed the updated save lock, and the release ROM passed smoke. Linked-map probes rejected blocking, removing and changing the elevation of a previously collision-free coordinate. They accepted opening a blocked cell and a metatile change with the same collision and elevation.

The dev-to-release replay passed for two native saves at Brackish (5, 10) and Farwater Shoals (0, 1), and for pending coordinate and warp-slot saves arriving in Fogwatch and Fogwatch Shop. The Farwater save held seven boxed Pokémon. All four cases preserved story vars and PC data across the native re-save and two repeat Continues. Changing the expected postgame chapter or a boxed Pokémon in a replay made the comparison fail. [Carry-over log](../../.local/qa/sol-piece31-followups/carryover-final.log) · [Carry-over probes](../../.local/qa/sol-piece31-followups/carryover-negative.log) · [Smoke log](../../.local/qa/sol-piece31-followups/smoke-final.log) · [Save-lock probes](../../.local/qa/sol-piece31-followups/lock-regressions.log)

## Development evidence

Build A is the final piece 28 dev ROM. The difference from its source commit `fbe9e452` to piece 31's starting HEAD `767725f0` is a roadmap-only commit. Build B came from a private engine copy with the Continue-screen label changed from `PLAYER` to `TRAINER`. The negative control was rebuilt from that copy with `FLAG_MERIDIAN_COVE_CACHE` (`0x21`) and `FLAG_MERIDIAN_WEST_GAUGE_READ` (`0x22`) swapped.

| Build | ROM SHA-256 | ELF SHA-256 |
| --- | --- | --- |
| A, current dev | `fd12dcdfde2e0b1c3d3bad3d63b5dc4d1c1515c2192c9e4863c659f5cef92eb0` | `8f8537a53d632556f3a878a45eaaef04684df68b06cf7c67add048736f307800` |
| B, scratch dev | `7f8847e68c2cf5832cff611a97b7e295d21915ac339cd8536100566a992a3f2b` | `70b0e3e7058b9752b4bab3ce79ca0462abd67cc90ef98fd1767bee27d9e4ed72` |
| Broken, scratch dev | `4c3cdea661c16e31d10d46d66f9911d2a8b1d4b3d0d3109144f2b00e4e93fe55` | `38cf91fac4a892995ef10f303970254b5dff33cada49693ef9a2eb31a421259d` |
| Piece 28 release, lock check | `f5e2a659c8df68eefbb77ba26003f6b340112d730a5de4d3b3e313a1dec4211b` | `b37be29ace7266044355390f26e1c028bbe2bc80df5fa62da981aa9fae5ac363` |

The dev and release ELFs agreed with the manifest. The broken build exited 1 and reported both swapped values and the compiled Brackish cache object flag. Additional comparison probes rejected warp order, object removal, var and opcode renumbering, field offset changes and allocation into an earlier flag hole. They accepted append-only daily flag, item and warp additions.

| mGBA case | Arrival | A to B | Current build |
| --- | --- | --- | --- |
| Native Route 1 | Brackish (5, 10) | Passed | |
| Pending coordinate | Fogwatch (10, 9) | Passed | Passed |
| Pending warp slot | Fogwatch Shop (3, 7) | Passed | Passed |
| Native postgame | Farwater Shoals (0, 1) | Passed | Passed |

Every case included native Save and two repeat Continues. The A-to-B postgame fixture carried six party members and 16 occupied bag stacks. The other three A-to-B fixtures carried one party member and two stacks. The pending cases set the Fogwatch visit flag in both builds. The archived postgame input initialized the clock flag when build A made its fresh native save.

### Exact development commands

These commands record the original development run at `16dbe587` with its corresponding engine and manifest. The deliberate negative-control command is expected to exit 1. Run the mGBA commands in order because the current-build matrix reads the coordinate fixture generated by the first run. Use a fresh output directory if repeating a run.

```sh
qa=.local/qa/sol-p7-piece31
python3 scripts/qa/save_lock.py check
python3 scripts/qa/save_lock.py check --elf .local/qa/sol-p7-piece28-slice2/final-release.elf
python3 scripts/qa/save_lock.py check --engine "$qa/scratch-engine" --elf "$qa/broken/pokeemerald.elf"
python3 "$qa/lock-regressions.py"
.local/venv/bin/python scripts/qa/save-carryover.py \
  --a-rom "$qa/build-a/pokeemerald.gba" --b-rom "$qa/build-b/pokeemerald.gba" \
  --out "$qa/carryover" --fixture .local/qa/sol-p7-piece28-slice2/native-route.sav \
  --fixture .local/qa/sol-postgame-coast/fixtures/continue-133-True-True-marin.sav \
  --pending-coordinate MeridianFogwatch 10 9 --pending-slot MeridianFogwatchShop 0
.local/venv/bin/python scripts/qa/save-carryover.py \
  --a-rom "$qa/build-a/pokeemerald.gba" --b-rom "$qa/build-a/pokeemerald.gba" \
  --out "$qa/current-continue" --fixture "$qa/carryover/pending-coordinate-build-a.sav" \
  --fixture .local/qa/sol-p7-piece28-slice2/final-pending-warp-slot.sav \
  --fixture .local/qa/sol-postgame-coast/fixtures/continue-133-True-True-marin.sav
```

The frozen candidate to fix-build replay and cartridge checks remain open.

## Proposed roadmap wording

- **Piece 31. Save-ID lock and carry-over harness.** Generated a save contract from the built game, rejected a rebuilt flag swap, and verified mGBA carry-over between two dev ROMs. Current-build coordinate-pending, warp-slot-pending, repeat and Farwater postgame Continue passed. Save stability starts with the release candidate. [Save compatibility report](SAVE_COMPATIBILITY.md)
- **Piece 35. Frozen release-candidate save carry-over.** Freeze the save lock on the `RELEASE=1` candidate and archive its native saves and hashes. On each fix build, check the lock and replay the release candidate's native and pending saves in mGBA. Verify repeat Continue, party, bag, flags, story vars, PC boxes, player position and play clock. [Commands](SAVE_COMPATIBILITY.md#piece-35-release-candidate-carry-over)

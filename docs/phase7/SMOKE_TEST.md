# Per-build smoke test

Run from the project checkout with the ARM toolchain, the project's Python environment and the headless mGBA capture runner installed. Use the ROM and its matching ELF and engine source. The run allocates fresh flash and writes all saves, frames and logs to a new evidence folder.

```sh
.local/venv/bin/python scripts/qa/smoke.py --engine .local/engine
.local/venv/bin/python scripts/qa/smoke.py --rom .local/engine/pokeemerald-release.gba
```

For an archived or private build, pass its prepared `--engine` directory, the exact `--rom` and, if its filename differs, `--elf`. Use `--source` for the matching project checkout and `--manifest` for the frozen save lock. Omit `--out` for a new folder under `.local/qa/`, or specify a path that does not yet exist.

The runner checks the title task and Start menu selection in memory. It starts a new game, receives Froakie at Larch's lab, wins the opening rival battle and crosses onto Route 1. It waits for a wild encounter from normal movement and wins through the battle command menu. It checks a native Save in flash, uses the in-game soft-reset chord, and repeats Continue twice, comparing the saved party, bag, persistent flags, position and clock. It makes a pending warp-slot fixture from the same native save and confirms the arrival tile in Fogwatch Shop. The content validator and save-lock checker run afterward, with separate logs.

The command exits nonzero on a failure and names the step. It saves six key frames on a successful run and captures the field state on an emulator-step failure when the runner is still responding.

## Verification

Both positive builds include `fbaa30e0`, the text sweep. The deliberately broken dev build removed only Seabell's east connection to Brackish in its private engine data. It reached the east edge at `(31, 13)` and failed the `reach Route 1` step with exit 1. The broken build passed the save lock on its own.

| Build | Result | Time | ROM SHA-256 |
| --- | --- | ---: | --- |
| Current dev | Pass | 10.2 s | `9318223bcd76d3641281111043db5f2ace4b50c4e7f892810932fe7a46233243` |
| Current `RELEASE=1` | Pass | 10.1 s | `d0a9fc2c45cf83e7ba81788b232acba0389ed0be8de1d6f4c20c755b6118d3d3` |
| Scratch dev with Route 1 connection removed | Fail at Route 1 | 4.4 s | `aa1f0e8059e7eced91bd831ae3307ac67247dee5f9ca4e538a3fc30cd4765156` |

The release ELF strips the deprecated player-party pointer aliases. The smoke test and piece 31 carry-over runner now use the linked player slots in `gParties` and `gPartiesCount`. The standalone carry-over check also passed a Route 1 save from dev to release and the pending shop fixture, each with native Save and two repeat Continues.

```sh
qa=.local/qa/sol-p7-smoke
.local/venv/bin/python scripts/qa/smoke.py --rom "$qa/dev/pokeemerald.gba" --out "$qa/dev-run"
.local/venv/bin/python scripts/qa/smoke.py --rom "$qa/release/pokeemerald.gba" --out "$qa/release-run"
.local/venv/bin/python scripts/qa/smoke.py --engine "$qa/broken-engine" --out "$qa/broken-run"
python3 scripts/qa/save_lock.py check --engine "$qa/broken-engine"
.local/venv/bin/python scripts/qa/save-carryover.py \
  --a-rom "$qa/dev/pokeemerald.gba" --b-rom "$qa/release/pokeemerald.gba" \
  --fixture "$qa/dev-run-pre-final/route1.sav" --pending-slot MeridianFogwatchShop 0 \
  --out "$qa/dev-to-release-carryover"
```

The ROM and ELF hashes, exact step logs and frames are in `.local/qa/sol-p7-smoke/`. Coverage is the early Froakie route and one native pending slot per build. Other starters, full campaign, broader seam or gate walks, cartridge behavior and frozen release-candidate carry-over have separate release checks.

## Proposed piece 35 checklist entry

- [ ] **Per-build smoke test.** Run `scripts/qa/smoke.py` on the frozen `RELEASE=1` candidate and every fix build. Archive the ROM and ELF hashes, the complete PASS log, and key frames. The command covers New Game through the first wild battle, native Save, two soft-reset Continues, one pending warp-slot Continue, the content validator and the save lock. [Commands and evidence](SMOKE_TEST.md)

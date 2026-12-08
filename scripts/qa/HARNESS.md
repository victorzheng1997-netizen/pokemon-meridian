# Meridian native QA

Run from the repo root with `.local/venv/bin/python` (Python 3.11+ and Pillow). All three tools take ROMs and their matching ELFs. They use the ARM toolchain and engine headers from `.local/engine` by default. Give each run a new `--out .local/qa/<name>` directory. The tools work on copies of the save fixtures.

| Tool | Run and fixtures |
| --- | --- |
| `harness/native.py` | `--rom ROM --fixture SAVE --plan PLAN.json --out DIR`. Seed a map position or pending warp slot, set or clear saved flags in SaveBlock1 and Meridian’s length bank, walk, interact, capture, Save and Continue. The Sleetfold example uses `.local/keep/fixtures/sol-pre-corwin.sav`, an earned Froakie-line checkpoint from before Corwin. |
| `harness/carryover.py` | `--a-rom OLD --b-rom NEW --fixture SAVE --out DIR`. Continue the same flash on both builds, compare location, party, bag, PC, story vars, SaveBlock1 flags and play time, then Save and Continue twice on B. Repeat `--fixture` for multiple saves. Use a player backup under `.local/keep/saves/` or an RC1 save under `.local/keep/rc1/saves/`. |
| `harness/batch.py` | `--rom ROM --runner RUNNER --fixture SAVE --trainer-id ID --starter-slot SLOT --out DIR`. Run 20 controller-driven single trainer battles by default. Use a native save at the approach tile and identify the original starter or evolution's one-based party slot. Logs include seeds, turn-one levels, Exp. Share, decisions, item use and outcomes. The Petra example uses `.local/keep/fixtures/sol-pre-petra-fennekin-on.sav`, a prepared diagnostic party at the approach tile. |

Field and carry-over checks default to `.local/qa/mgba-capture`. Use the [mGBA 0.10.5 build command](../../docs/TEST_PLAN.md#reproducible-visual-capture) if the binary needs rebuilding. For battle batches, compile the in-memory checkpoint runner with the same library.

```sh
mkdir -p .local/qa
clang -I .local/tools/mgba-source/include -I .local/tools/mgba-build/include \
  -L .local/tools/mgba-build -Wl,-rpath,"$PWD/.local/tools/mgba-build" \
  scripts/qa/harness/mgba-batch.c -lmgba -o .local/qa/mgba-batch
```

## Native field plan

Pass a JSON plan like this to `native.py`. Omit `seed` to boot the input save as-is. Use `"slot": 1` in place of `point` for a pending warp-event slot. A walk may assert the original tile for a blocked direction or a different map and tile for a seam or door. `tap` sends a button press and waits the given frames, `step` advances frames with an optional held button, and `interact` presses A while facing an object and checks its dialogue. Advance or close the dialogue with further taps.

`expect_flag` accepts a hex string or a `FLAG_` name and a Boolean. `expect_weather` waits for the named overworld weather. A plan can put multiple seed/action pairs in a named `cases` object. If the seed sets `FLAG_SYS_CLOCK_SET`, `clock_hour` can set the hour on that disposable copy. `capture` optionally takes a primary tileset animation phase and a sample count so comparisons can hold animation phase fixed.

For the story effects prototype, run `scripts/qa/plans/story-stakes/build-proto.sh` in the private story worktree. Run `proto.json` against the ROM in `.local/qa/sol-story-stakes/proto-rom/` with the pre-Corwin fixture, then pass the capture folder to `scripts/qa/plans/story-stakes/check-proto.py`. Inspect the follower and staged tile frames from the same run. A regular build restores the normal scripts in the worktree ROM.

```json
{
  "seed": {
    "map": "MeridianSleetfold",
    "point": [24, 12],
    "flags": {"0x86d": true, "0x86e": false, "0x899": true}
  },
  "actions": [
    ["expect", "MeridianSleetfold", [24, 12]],
    ["walk", "down", "MeridianSleetfold", [24, 13]],
    ["walk", "up", "MeridianSleetfold", [24, 12]],
    ["capture", "forecourt.png"],
    ["save"],
    ["continue"],
    ["expect", "MeridianSleetfold", [24, 12]],
    ["continue"],
    ["expect", "MeridianSleetfold", [24, 12]]
  ]
}
```

For carry-over, pair each build with its source headers using `--a-engine` and `--b-engine`. If only the old ROM, ELF and saved `save_lock.json` survive, pass `--a-lock` and use it with a B build that shares A's runtime ABI. The two ROMs may come from `.local/keep/` or another build archive.

## Single trainer batch

```sh
.local/venv/bin/python scripts/qa/harness/batch.py \
  --rom .local/engine/pokeemerald.gba --runner .local/qa/mgba-batch \
  --fixture .local/keep/fixtures/sol-pre-petra-fennekin-on.sav \
  --trainer-id 885 --starter-slot 1 --face up --ace Walrein \
  --answer-type 14 --answer-type 2 --answer-type 6 --answer-type 13 \
  --prep-note 'Prepared Petra diagnostic fixture' --out .local/qa/petra-batch
```

Use the development ELF for battle symbols. Supply `--source-revision` for pacing evidence. `--trigger up` takes a step into a sight line or trigger tile. Use the type IDs from the build's headers. The batch advances the native RNG with distinct frame delays. Forecasts guide inputs and approximate some reserve matchups. The engine resolves all moves and effects. The batch measures the supplied party at one target. Follow the [fair-player protocol](../../docs/phase5/FAIR_PLAYER.md) for its approach, training and supplies before treating the results as campaign pacing evidence.

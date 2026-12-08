# Story Stakes (Storm Wall) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild the main story's middle and end around a storm you can see, a silent Wingull (PIP), a best-friend rival and the mother's boat, with no changes to maps, battles or levels.

**Architecture:** All changes are dialogue, staging and story state in existing maps. Every scene hangs off a milestone flag the game already saves, and one new flag (`0x9DF`) covers the pier reunion. Each map's load script rebuilds lights, actors and weather from those milestones, so Continue never depends on a half-played scene. A small rendering prototype comes first, because the gray flashback, the lights and the red board are the only effects we haven't done before.

**Tech Stack:** pokeemerald-expansion (pinned in `.local/engine`), Poryscript map scripts, `patches/meridian.patch` sub-diffs for C and constants, Python QA in `scripts/qa/`, and the mGBA native harness `scripts/qa/harness/native.py`.

**Spec:** `docs/superpowers/specs/2026-12-08-story-stakes-design.md` (approved by Vic 12-08, last change 59cc6acd). Read it in full before any task. This plan cites it as "spec".

## Global Constraints

- Ships after Vic's run, as a new game. **No build starts until Vic says go.** Fix builds are `RELEASE=1`.
- **Ownership (AGENTS.md):**
  - Sol owns `scripts.pory`, `map.json` events, `patches/meridian.patch`, trainers and QA parsers.
  - Claude owns layouts and tiles, and writes and edits all dialogue (this project's voice pass).
  - Neon runs the QA walks.
  - Report any edit in another owner's files to that owner. Tell the other agent before changing a shared script under `scripts/qa/`.
- **Save budget:**
  - Exactly one new flag: `FLAG_MERIDIAN_PIER_REUNION_SEEN 0x9DF`.
  - Zero new saved vars.
  - No `FLAG_UNUSED` renames.
  - Map IDs, warp slot order and existing local IDs are unchanged, and new object IDs are appended.
  - A `save_lock.json` refresh needs both owners' approval.
- **Battles and levels:** no party, level, item or move changes. The only party change is the nickname `PIP` on the rival's Wingull line.
- **Weather is looks only (Vic):**
  - Playable maps use `WEATHER_SHADE`.
  - Rain or thunder appears only inside locked scenes, then goes back.
  - Existing header weather is unchanged except where the spec's weather table says otherwise.
- **Text:**
  - No em or en dashes.
  - Plain words a 10-year-old understands (spec plain-words table).
  - Gen 3 warmth.
  - Casing rules from `docs/STORY.md`.
  - The rival's voice is bold and competitive, with jokes when scared (spec, The rival).
- **Scene safety:**
  - Hide the follower before staging and restore it after, using the pattern in `game/data/maps/MeridianBreakwater/scripts.pory:47-52`.
  - Same-map fades use `fadescreenswapbuffers` (`MeridianHushTrench/scripts.pory:46`).
  - A scene interrupted before its milestone is saved may replay. It must never block.
- **Every build gets:**
  - `scripts/validate-content.py`;
  - `scripts/qa/check-trainer-legality.py` with 0 problems;
  - `scripts/qa/save_lock.py check --elf`;
  - `scripts/qa/smoke.py` with 14 PASS;
  - `scripts/qa/check-text.py`;
  - `scripts/qa/check-softlocks.py`;
  - the guide rebuild, with both browser sweeps at 0 problems.
- Commit by path: `git commit -- <paths>`. Run one shared-engine build at a time, and announce it.

## Milestone map (used by every task)

| Scene | Milestone flag (existing unless noted) | Map(s) |
|---|---|---|
| 1 opening | `FLAG_MERIDIAN_RIVAL_RESOLVED` | `MeridianBreakwater` (Seabell) |
| 2 Bellmouth | `FLAG_MERIDIAN_SLUICE_VAULT_SCENE` | `MeridianBellmouthSluice2F` |
| 3 booster | `FLAG_MERIDIAN_BARGE_DEVICE_READ`; Dry Dock beat `FLAG_MERIDIAN_DOCK_LOGS` | `MeridianSalvageBargeDeck`, `...Hold`, `MeridianDryDock` |
| 4 blackout | `FLAG_MERIDIAN_COPPERHOLD_FEED_RESTORED` + the three `FLAG_MERIDIAN_TRAM_RELAY_*` | `MeridianCopperhold`, `MeridianCopperholdRelayHqB1F` |
| 5 bridge | `FLAG_MERIDIAN_COPPERLINE_RESCUE` | `MeridianCopperline` |
| Mast line | `FLAG_MERIDIAN_LENGTH_MAST_DONE` | `MeridianWindbreakMastDeck` |
| 6 tower | `FLAG_MERIDIAN_LENGTH_TOWER_OBSERVATION` | `MeridianSignalTower4F` |
| 7 board | `FLAG_MERIDIAN_LENGTH_STATION_DONE` | `MeridianStormStation1F`, `2F` |
| Coldrun thaw | `FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG` | `MeridianColdrunIcehouse` |
| 8 radio | `FLAG_MERIDIAN_TRENCH_CLEARANCE` | `MeridianCrownLanding`, `...ChartHouse` |
| 9 entry cutaway | `FLAG_MERIDIAN_DROWNED_GAUGE_ENTRY` | `MeridianDrownedGauge1F` |
| 9 switch | `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`; also sets `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN` | `MeridianDrownedGaugeB2F` |
| 9b reunion | **new** `FLAG_MERIDIAN_PIER_REUNION_SEEN` (0x9DF), after `FLAG_MERIDIAN_IONA_RETURN_SEEN` | `MeridianCrownLanding`, `MeridianHome` |

## Review Focus

1. **Continue twice in a row on a map whose scene just finished** (pending-warp and in-place forms). Expected: no replay, correct weather, lights, actors, and no dark or pale palette. Pinned by each scene's native plan in Tasks 4 to 7.
2. **Night plus weather during fades.** Expected: the palette returns to normal after every fade. Pinned by the day and night pair in each native plan.
3. **A player who skips or loses an optional battle** (Crown Landing rival). Expected: the radio handoff still plays on IONA's clearance. Pinned in Task 7.
4. **Leaving a scene's map by Fly, Escape Rope or whiteout mid-arc** (Relay HQ B1F, the trench). Expected: on return the state matches the saved milestones. Pinned in Tasks 5 and 7.
5. **A save already past a scene's milestone** (new game only, but a dev save will do). Expected: a repeatable line and correct world state, with no orphaned actor. Pinned by `seed.flags` set to "after" in every plan.

---

### Task 1: PIP nickname and parser support

**Files:**
- Modify: `scripts/qa/check-trainer-legality.py:94` (species from `NICK (Species)` heads)
- Modify: `scripts/level-curve.py` (same parsing)
- Modify: `patches/meridian.patch` (new sub-diff on `src/data/trainers.party` and `src/data/battle_partners.party`)
- Create: `scripts/qa/check-story-stakes.py`

**Interfaces:**
- Produces: `check-story-stakes.py [--engine PATH] [--section pip|weather|words|all]`. It exits 0 when clean and prints one line per problem. Later tasks add sections to it.

- [ ] **Step 1:** Write `check-story-stakes.py --section pip`. It asserts that every Wingull-line mon in the rival trainers (both versions of `TRAINER_MERIDIAN_FINN_REMATCH`, `_DRYDOCK`, `_CROWN`, `_SUMMIT`, their VS Seeker tiers, `TRAINER_MERIDIAN_HALL_RIVAL` both versions) and the two Farwater partners in `battle_partners.party` has the head `PIP (Wingull|Pelipper)`. That is 18 slots, and the count must be exactly 18.
- [ ] **Step 2:** Run it. Expected: FAIL with 18 problems.
- [ ] **Step 3:** In both party files, change each head to `PIP (Pelipper) @ <item>` or `PIP (Wingull)`, keeping items, levels and moves. Then fix the legality and level-curve parsers to read the species inside the brackets when one is present.
- [ ] **Step 4:** Run:
  - `check-story-stakes.py --section pip`: PASS, 18 slots.
  - `check-trainer-legality.py`: 0 problems.
  - `scripts/level-curve.py` before and after: the output diff is empty.
- [ ] **Step 5:** Apply the patch check (`git apply -R --check`), then commit.

### Task 2: Rendering prototype (private build)

**Files:**
- Modify: `patches/meridian.patch` (new `src/meridian_story_fx.c` + `include/meridian_story_fx.h` + specials in `data/specials.inc`)
- Modify: `scripts/qa/harness/native.py` (two new plan actions; tell Sol first if Claude does it)
- Create (Claude): staged metatiles, in the existing tilesets of `MeridianCopperhold` (lit and unlit windows) and `MeridianStormStation1F` (board idle and red)

**Interfaces:**
- Produces:
  - Harness actions `["expect_flag", "0xNNN", true|false]` and `["expect_weather", "WEATHER_X"]`, which read SaveBlock or the length bank and `gWeatherPtr->currWeather` through the ELF symbols. Every later plan uses them.
  - `special MeridianFlashbackTintOn`: grayscale overworld palettes, scoped to the current map's loaded palettes.
  - `special MeridianFlashbackTintOff`: restores them through the normal day/night and weather palette path, not a saved copy.
  - Metatile ID constants `METATILE_Meridian_CopperholdWindow_{Lit,Dark}` and `METATILE_Meridian_StationBoard_{Idle,Red}`, used with `setmetatile`.

- [ ] **Step 1:** Add the two harness actions. Then write the native plan `scripts/qa/plans/story-stakes/proto.json`. On `MeridianBreakwater` at night and in rain, it runs a test script that calls TintOn, captures, then TintOff, captures, Save, Continue, Continue, captures. Plan files live under `scripts/qa/plans/story-stakes/`, one per scene.
- [ ] **Step 2:** Run it on the current ROM. Expected: FAIL (unknown special).
- [ ] **Step 3:** Implement the two specials. Claude draws the four staged metatile pairs.
- [ ] **Step 4:** Run the plan on a private build. Expected:
  - the tint capture is gray;
  - every capture after TintOff is pixel-identical to the matching pre-tint capture in the night and rain run (the rain particles are masked);
  - no follower is visible during the tint.
- [ ] **Step 5:** If any of these fails twice, take the spec's fallback: a plain fade, no tint. Record the choice in the spec's Left to the builder section. Commit.

### Task 3: Storm sky (looks only)

**Files:**
- Create: `game/data/meridian/storm_sky.pory`, holding the shared script `Meridian_StormSky`, included the same way as `data/meridian/intro.inc` in the patch.
- Modify: `MAP_SCRIPT_ON_TRANSITION` and `MAP_SCRIPT_ON_RESUME` of each ramp map in the spec's weather table, plus `MeridianCopperline/scripts.pory:4-6`.
- Modify: `scripts/qa/check-story-stakes.py` (`--section weather`).

**Interfaces:**
- Produces: `call(Meridian_StormSky)`. It reads the milestones (`FLAG_MERIDIAN_SLUICE_VAULT_SCENE`, `FLAG_MERIDIAN_LENGTH_MAST_DONE`, `FLAG_MERIDIAN_LENGTH_STATION_DONE`, `FLAG_MERIDIAN_TRENCH_CLEARANCE`, `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`) and calls `setweather` and `doweather` for the current map per the spec table. After the shutdown it calls `resetweather` and `doweather`, which restore the map header's weather; Copperline becomes `WEATHER_SUNNY` after the rescue.

- [ ] **Step 1:** Add the `--section weather` check. It asserts:
  - every ramp map calls `Meridian_StormSky` in both hooks;
  - no ramp map has its own `setweather` outside `Meridian_StormSky` and locked scene blocks;
  - no `WEATHER_RAIN*`, `WEATHER_DOWNPOUR` or `WEATHER_*THUNDER*` value is left set at the end of any scene block.
- [ ] **Step 2:** Run it. Expected: FAIL for every ramp map.
- [ ] **Step 3:** Implement `Meridian_StormSky` and wire the hooks.
- [ ] **Step 4:** Run the weather check (PASS) and the native plan `weather.json`. The plan seeds each milestone stage on one map per row of the table, walks across a seam both ways, then Save, Continue, Continue, and runs `expect_weather` against the table at each stop.
- [ ] **Step 5:** Commit.

### Task 4: Act 1 scenes (scene 1, scene 2, timeline)

**Files:**
- Modify: the existing NPC scripts in Seabell (`MeridianBreakwater`), Lantern Town (`MeridianLanternTown`) and Reedbud (`MeridianReedbud`) (foreshadowing lines), `MeridianBreakwater/scripts.pory` (opening around the `TRAINER_MERIDIAN_TERN` meeting at `:40`), `MeridianBreakwaterRivalHouse`, `MeridianHome`, `MeridianLab`, `MeridianBellmouthSluice2F/scripts.pory:85`
- Create: `docs/phase7/story-stakes/LINES.md`. Claude writes every new or changed line here, per map, before Sol installs.
- Test: `scripts/qa/plans/story-stakes/scene1.json`, `scene2.json`

**Interfaces:**
- Consumes: the Task 2 specials (or the fade fallback), and `Meridian_StormSky`.

- [ ] **Step 1:** Claude writes `LINES.md` sections for:
  - Seabell and the Lab, Bellmouth Sluice 2F, and the RivalHouse;
  - every "yesterday" or "last night" mention of 05:40, which becomes "this morning" (found with `grep -rn "05:40" game/data/maps`);
  - the Badge 1 to 3 foreshadowing (spec, through-line 1): AUNT JUNE says the mother's boat is late because of odd weather past the trench, fishermen say storms keep turning away just before they hit the shore, and the sky far to the south looks dark. These are lines only, on existing NPCs in Seabell (`MeridianBreakwater`), Lantern Town (`MeridianLanternTown`) and Reedbud (`MeridianReedbud`).
- [ ] **Step 2:** Write the native plans. Scene 1 seeds a new-game save before the Seabell meeting. It runs the scene, then:
  - expects the rival object removed;
  - expects `FLAG_MERIDIAN_RIVAL_RESOLVED` set;
  - captures at day and at night;
  - Save, Continue, Continue: no replay.

  Scene 2 seeds Bellmouth before `FLAG_MERIDIAN_SLUICE_VAULT_SCENE` and triggers on entering Vane's room, then the same checks. Both run once with the milestone already set, and expect only the repeatable lines.
- [ ] **Step 3:** Run them. Expected: FAIL (old scenes).
- [ ] **Step 4:** Sol installs the staging and lines.
  - **Scene 1:** flashback, then dawn on the dock. A flock of Wingull objects moves off screen, `ShakeCamera` plays, PIP lands and gets a silent emote, and the rival "catches" it. Then the existing battle.
  - **Scene 2:** bell sound, shake, a fade to a cutaway (`special SpawnCameraObject` pan), back, then the confession.
- [ ] **Step 5:** Run the plans: PASS. Then the build check list (Global Constraints). Commit.

### Task 5: Badges 5 and 6 (scenes 3, 4, 5)

**Files:**
- Modify:
  - `MeridianSalvageBargeDeck`, `MeridianSalvageBargeHold/scripts.pory:51`;
  - `MeridianDryDock/scripts.pory:11` (rival page tear, PIP evolved line, the mother's first radio call);
  - `MeridianCopperhold/scripts.pory:40`, `MeridianCopperholdRelayHq1F/B1F` (kids, lantern, `setmetatile` windows from saved milestones);
  - `MeridianCopperline/scripts.pory:43-112` (Pelipper actor; the player walks the young Wingull in).
- Modify: `LINES.md`.
- Test: `scene3.json`, `scene4.json`, `scene5.json`

- [ ] **Step 1:** Claude writes `LINES.md` for these maps.
- [ ] **Step 2:** Write the plans with the same checks as Task 4. Scene 4 also covers:
  - B1F restore, then Fly out, then Fly back: windows lit;
  - whiteout in B1F before the restore: windows dark.

  Scene 5 also checks that Copperline weather is `WEATHER_SHADE` after the rescue, and `WEATHER_SUNNY` with `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN` set.
- [ ] **Step 3:** Run them. Expected: FAIL.
- [ ] **Step 4:** Sol installs the staging and lines. Window tiles are rebuilt in `MAP_SCRIPT_ON_LOAD` from `FLAG_MERIDIAN_COPPERHOLD_FEED_RESTORED`.
- [ ] **Step 5:** Run the plans: PASS. Then the build check list. Commit.

### Task 6: Badges 7 and 8 (Mast line, scenes 6 and 7, Coldrun)

**Files:**
- Modify:
  - `MeridianWindbreakMastDeck` (BRIGID's line);
  - `MeridianSignalTower4F` (rival present, flyover reuse with a circle path, the mother's second call);
  - `MeridianHighmoor` (old sailor's tale);
  - `MeridianStormStation1F/2F` (red board via `setmetatile`, rebuilt on load);
  - `MeridianColdrunIcehouse/scripts.pory:22-60` (readings become thaw interactions on the same flags, still before `PETRA`).
- Modify: `LINES.md`.
- Test: `scene6.json`, `scene7.json`, `coldrun.json`

- [ ] **Step 1:** Claude writes `LINES.md`.
- [ ] **Step 2:** Write the plans. Scene 6 checks the 4F to outdoor cutaway and back, with no rain or thunder leaking indoors. Scene 7 checks that the board stays red after re-entry. Coldrun checks that `PETRA` stays gated until `FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG`.
- [ ] **Step 3:** Run them. Expected: FAIL.
- [ ] **Step 4:** Sol installs the staging and lines. Run `scripts/qa/check-progression-gates.py`: unchanged gate order.
- [ ] **Step 5:** Run the plans: PASS. Then the build check list. Commit.

### Task 7: Finale (scenes 8, 9, 9b, Victory Strait)

**Files:**
- Modify:
  - `patches/meridian.patch`: `#define FLAG_MERIDIAN_PIER_REUNION_SEEN 0x9DF` in `include/constants/flags.h`, then refresh the save lock with both owners' approval.
  - `MeridianCrownLanding/scripts.pory:32,93`, `MeridianCrownLandingChartHouse/scripts.pory:3`: the radio handoff on clearance, with lines for a skipped battle and a lost battle.
  - `MeridianDrownedGauge1F`: the radio cutaway with RUSK.
  - `MeridianDrownedGaugeB2F:28`: lightning, then `special MeridianPlayRayquazaDescent`, then set `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN`, then the pier cutaway, then back to B2F.
  - `MeridianCrownLanding`: the reunion beside IONA, with an approach trigger and a talk trigger.
  - `MeridianHome/scripts.pory:3`: the mother placed beside JUNE, JUNE's heal kept, a repeatable account.
  - `MeridianVictoryStrait/map.json:160` and its scripts: a flyover trigger keyed on `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`, not the arrival flag.
  - `MeridianCloudbreakSummit/scripts.pory:58`: no behavior change.
- Modify: `LINES.md`.
- Test: `scene8.json`, `scene9.json`, `reunion.json`, `strait.json`

- [ ] **Step 1:** Claude writes `LINES.md`, including IONA's or the rival's "the wall is spilling over" line (spec, story logic).
- [ ] **Step 2:** Write the plans.
  - **scene8:** a clearance that bypasses the battle, and one with the battle lost: the radio handoff plays in both.
  - **scene9:** Save after beating Vane but before the switch, then Continue and pull the switch. Also whiteout to Vane, then the rematch.
  - **reunion:** the approach tiles, a missed approach then the talk trigger, then Fly from the trench back to Crown Landing.
  - **strait:** flyover only, no second descent, and the Summit still loads Rayquaza at Lv. 65/70.
- [ ] **Step 3:** Run them. Expected: FAIL.
- [ ] **Step 4:** Sol installs the staging and lines.
- [ ] **Step 5:** Run the plans: PASS. Run the build check list, plus `save_lock.py check` after the approved refresh. Commit.

### Task 8: Rival voice and plain-words sweep (all game text)

**Files:**
- Modify: every rival line (about 25 maps; `grep -rln "{RIVAL}" game/data/maps`), then every map script, sign and item description that has a word in the spec's plain-words table.
- Modify: `scripts/qa/check-story-stakes.py` (`--section words`, reading `scripts/qa/plain_words.txt`). Tell Sol before touching shared QA scripts.

- [ ] **Step 1:** Write `plain_words.txt` from the spec table. Each line is `banned_word -> plain_word`, and place names like `CINDER QUAY` are allow-listed.
- [ ] **Step 2:** Run `--section words`. Expected: FAIL, with a list per map.
- [ ] **Step 3:** Claude rewrites the lines in `LINES.md`, starting with the rival, and Sol installs them. Item descriptions go through the patch.
- [ ] **Step 4:** Run `--section words` (0), `check-text.py` (0 dashes, 0 overflow), and `check-story-stakes.py --section all`.
- [ ] **Step 5:** Commit.

### Task 9: Docs, guide, full walk, release candidate

**Files:**
- Modify:
  - `docs/STORY.md`: new story, Surf is RENN's, PIP, the *Sea Lark*.
  - `docs/WALKTHROUGH.md:269`: Rayquaza at the trench and the Summit.
  - `MeridianLab/scripts.pory:299`: postgame signal from spare gear.
  - The guide walkthrough and the New in Meridian text in `scripts/guide/`.
  - The Chart House, NELL and League Gate reactions.

- [x] **Step 1:** Update the docs and the guide. Rebuild the guide. Run both browser sweeps: 0 problems.
- [x] **Step 2:** Neon runs the full campaign walk on a new game, using the spec's QA section as the checklist, with the highest-risk scenes first. Report under `.local/qa/neon-story-stakes/`.
- [x] **Step 3:** Run the carry-over: `save-carryover.py` from FB72 to the new build on Vic's final save. Expected: a clean load, no story regression, and a repeatable account at home.
- [x] **Step 4:** Claude scores any map whose tiles changed (Copperhold, Storm Station 1F) in `MAP_AUDIT.md`. Each must score 8 or more.
- [x] **Step 5:** Commit. Hand off to Vic with the ROM hash, what was tested and what wasn't. Install only when Vic says.

**Installed 2026-12-08 as FB73** (Vic: "just switch it over to the new version now"). RELEASE=1 ROM sha1 `c5e06355`, sha256 `f5ea41ee`, built from `6cbf02ca`; `main` fast-forwarded to the story branch. Vic's Desktop save (Victory Strait, sha1 `a2fd0810`) carried over from FB72 with PASS (`save-carryover.py`, manifest = FB72's `save_lock.json`). The guide comes from Sol's `6cbf02ca` build (both sweeps 0 problems). Backups: `.local/qa/claude-fb73/desktop-backup/`; ROM, ELF and guide in `.local/keep/builds/FB73/`.

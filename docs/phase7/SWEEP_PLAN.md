# Release sweep plan: maps and bugs

> **Status:** done 2026-12-10. The final sweep ROM is FB86 (SHA-256 `84102304…`). Started 2026-12-10. Vic said go, approved all three Neon jobs (the map looks, the bot runs and the fresh-eyes playthrough) and chose to run the sweep before the code cleanup. The cleanup follows the sweep and stays small: dead files and scripts only, no game code. Vic's postgame notes feed in as they come.
>
> **Sweep ROM:** FB85, RELEASE=1, from `main` `50f17d4b`: `.local/keep/builds/FB85/Meridian-FB85.gba`, SHA-256 `b9a1f983b8d0810cd2cba66984c14fa2cc700ec5eb24665185f13537f3ed54f3`. Vic has this build on his Desktop.
>
> **For agents:** follow [AGENTS.md](../../AGENTS.md) for ownership, commits and builds, and [Working pace](../standards/WORKING_PACE.md) for batches and handoffs. Tick the steps (`- [ ]`) as you go.

**Goal:** a last broad check of the whole game before the release package (piece 35). Each slice review so far has looked at one area at a time. This sweep looks at everything at once. It has two parts:
- a **map sweep**: tile breaks, heads under objects, invisible walls, misaligned pieces, empty or confusing maps, and the push from 8 to 9;
- a **bug sweep**: freezes, softlocks, story switches that never clear, lost items, broken warps, text overflow, and anything else that's odd.

**Idea:** Vic, 2026-12-05: "when Neon comes back, all 3 models do a tile/map sweep … also a full on bugs sweep."

## How it's split

The three models never run the same check on the same thing. Each one gets a different **lens**, and every map still gets **two sets of eyes** that score it blind. This keeps the AGENTS.md rule "one check, one checker" and spares Neon's usage.

| Model | Lens | Main jobs |
| --- | --- | --- |
| **Claude** | Composition and judgment | Act 3 and postgame maps (first look); second look at Sol's act; final scores; all layout fixes; dialogue and naming consistency; guide against the ROM; triage of every finding |
| **Sol** | Mechanics and data | The automatic scans; Act 2 maps (first look); second look at Neon's act; the script and data audit; building the bots; all fixes in Sol's files |
| **Neon** | The player's view | Act 1 maps (first look); second look at Claude's act; running the bots; the fresh-eyes playthrough |

What each lens looks for on a map:
- **Neon:** can a new player read it, find the way on, and tell what's optional? Does it feel empty or repetitive?
- **Sol:** do collision, height, events, warps, sight lines, seams, and Continue all behave?
- **Claude:** is each building and prop a complete Emerald-style assembly? Is there a landmark, and does it reach the [map standards](../standards/MAP_STANDARDS.md)?

## When

Start after all three of these, so nothing gets swept twice:
1. Vic's playthrough (piece 30) and its fix builds. Vic's notes feed the sweep's starting list.
2. The length pass close-out (slice 4 curve and Task 18).
3. The Gym redesign, if Vic schedules it before release. The Gyms get rebuilt, so sweeping them first would be wasted.

Neon must be back from its usage pause. If the sweep has to start without Neon, Sol takes Neon's act and the bot runs, and Neon's fresh-eyes playthrough waits.

## Steps

### Step 0: Prep (Claude, about half a day)

- [x] Freeze a **sweep ROM** (a `RELEASE=1` build from a clean `main`) and record its SHA-256 here. Every check in steps 1–3 runs on that one ROM.
- [x] Write the **map list** ([SWEEP_MAPS.md](SWEEP_MAPS.md)): every Meridian map, grouped into Act 1, Act 2, and Act 3 plus postgame, following the `MAP_AUDIT.md` table groups. Note the first and second reviewer for each group.
- [x] Move Claude's private scanners into `scripts/qa/` (`scan-invisible-walls.py`, `scan-head-clipping.py`, and its helper `scan-blocked-steps.py`) so every model can run them, and tell Sol first (shared-script rule):
  - the invisible-wall scanner (`.local/qa/claude-gate/walls2/scan.py`);
  - the head-under-object check (`.local/qa/claude-gate/walls/clipcheck.py`). Only PC doors (`0x059`) are expected.
- [x] Render every map once (`scripts/qa/render-maps.py`) into `.local/qa/sweep/renders/`, so all reviewers look at the same images.
- [x] Set up the findings folders (see [Findings](#findings)).

### Step 1: Automatic scans (Sol, about a day)

Run every scanner across every map in one pass, on the sweep ROM:
- [x] `scan-tile-pairs.py` with the tree rules, and `scan-assemblies.py`;
- [x] invisible walls: walkable cells that look blocked, and blocked cells that look walkable;
- [x] heads under objects (the layer check);
- [x] reachability: walkable floor no one can reach, and items or people you can't get to;
- [x] height under events: map cells whose elevation doesn't match the person or trainer standing there;
- [x] trainer sight lines that cross a blocked cell;
- [x] seams: both directions of every map connection line up;
- [x] warps: every warp lands on a walkable cell and has a way back;
- [x] `check-text.py`, `check-trainer-legality.py`, `check-progression-gates.py`, `validate-content.py`, `save_lock.py check` and `smoke.py`.

**Output:** one suspect list in Sol's findings file, one line per cell, with the scanner that flagged it. Advisory flags that an earlier review already accepted are marked "known" with a link to that review, so nobody re-reviews them.

### Step 2: Map sweep by eye (all three, about two days)

- [x] **First look.** Each model scores its act: Neon Act 1, Sol Act 2, Claude Act 3 and postgame. Use the renders, in-game frames from key spots, and the step 1 suspects for that act. Each map gets a score row (T V W N R C F G), its issues with coordinates, and ranked fix ideas.
- [x] **Second look, blind.** Each model scores the next act along: Neon reviews Claude's, Sol reviews Neon's, Claude reviews Sol's. Write your row before you open the first reviewer's notes or `MAP_AUDIT.md`.
- [x] **Re-review.** Claude re-reviews every map where the two reviewers are 2 or more points apart in any category, or where either gave a category below 8. Claude gives the official score in `MAP_AUDIT.md`.

Small evidence: look at key or failing frames only, and keep contact sheets small.

### Step 3: Bug sweep (Sol and Neon, with Claude, about three days)

**3a. Script and data audit (Sol).**
- [x] Story switches: every flag or var that's set but never checked, checked but never set, or never cleared when it should be.
- [x] Duplicate IDs: item balls, hidden items or trainers sharing a flag.
- [x] Every gift, trade and reward with a full party, a full Bag and a full PC box.
- [x] Shops: every item is sellable or buyable as intended, and every price is set.
- [x] Every warp, script and movement points at a real map, event or object.
- [x] Text: overflow, missing `{PLAYER}` or rival name swaps, and leftover Emerald names (with `check-text.py`).

**3b. Bots (Sol builds, Neon runs).** Each bot runs headless in mGBA on the sweep ROM, logs to a file, and keeps a frame only on failure.
- [x] **Touch everything:** walk every map, face every person, sign and object, and press A. Flag a freeze, a box that never closes, a player stuck after the scene, or a sprite in a wall.
- [x] **Continue everywhere:** save on every walkable cell, Continue twice, and check that the player can move off the cell. This extends `check-softlocks.py`.
- [x] **Whiteout everywhere:** lose a battle in every area that has battles, and check where the player wakes up.
- [x] **Fly and Escape Rope:** Fly to every town from several places, before and after the Badge 5 unlock, and use an Escape Rope in every cave.
- [x] **Follower on and off:** rerun the touch-everything bot on the story scenes with the follower setting on and off.

**3c. Fresh-eyes playthrough (Neon).** This is the Phase 7 extra. Neon plays act by act like a new player, with battles run by a scripted driver, never fought turn by turn by the agent (Vic, 2026-11-28). It writes down every moment of confusion, a missed signpost, a dead end, or a grind wall.

**Status (2026-12-10).**
- **Bots:** 3b found 0 confirmed bugs. The Continue bot was sampled: 6 cells on each of 161 maps, plus 266 on Breakwater. The full 46,731-cell grid would take about 13 hours, and the piece 32 softlock sweep already covers Continue.
- **Playthrough:** 3c Acts 1 and 2 are done (N-020 to N-029). Vic chose to skip the scripted Act 3 run (2026-12-10): he had already played and tuned Act 3. Claude checked it without battles instead, and every direction and next-step line matches the map links.
- **Words pass:** 3d's pass fixed the item, move and Pokémon casing and two leftover Clinic wordings (`e0d388a8`). The guide sample matches the game.

**3d. Words and the guide (Claude).**
- [x] One pass over names, places and story facts across all dialogue, for consistency.
- [x] Rebuild the player's guide from the sweep ROM, and check that a sample of its pages matches the game.

### Step 4: Triage and fixes (Claude leads)

- [x] Claude merges all findings into one list, removes duplicates, and gives each finding a severity (below) and an owner.
- [x] **Vic decides** on anything that changes gameplay, story, levels, rewards, or a collision or elevation under the save lock.
- [x] Fixes go out in **batched fix builds**, highest severity first, installed on Vic's save as usual. The owner fixes their own files. Claude does every layout change.
- [x] Every fixed map is re-scored and gets a blind second look, as usual.

### Step 5: Regression (Sol, half a day)

- [x] Rerun every step 1 scan, plus the continue-everywhere and touch-everything bots, on the last fix build. Nothing new should be flagged, and every S1 and S2 finding is closed.
- [x] Record the final ROM hash. This is the input to the release package.

## Findings

Each model writes only its own file, so nobody edits the same file at once:
- `.local/qa/sweep/claude/findings.md`
- `.local/qa/sweep/sol/findings.md`
- `.local/qa/sweep/neon/findings.md`

Each file uses one table:

| ID | Map | Cell | Severity | What's wrong | How to see it | Evidence | Suggested fix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-012 | MeridianFrostlineTrail | (57,12) | S3 | Crag piece has no end cap | Walk east along the upper terrace | `frames/s-012.png` | Native Sootopolis end piece |

IDs start with the model's letter: C, S or N. Claude merges them into `docs/phase7/SWEEP_FINDINGS.md`, which records each finding's owner, status, and the fix commit.

**Severity:**
- **S1, blocker:** a freeze, a softlock, save loss, or no way to progress.
- **S2, broken:** wrong behavior a player will notice, such as a lost item, a switch that never clears, an invisible wall on the path, or a broken warp.
- **S3, visible:** a tile break, a head under an object, text overflow, or a misaligned piece.
- **S4, polish:** a category below 9, or a small nit.

## Rules

- Every check runs on the frozen sweep ROM, until step 4's fix builds.
- Blind means blind: write your score row before reading anyone else's.
- Neon's scores run about one point harsh. They're prompts to re-review, not final scores.
- Report findings only. Don't fix anything during steps 1–3, except the owner's own trivial fixes (AGENTS.md "Crossing over").
- One shared-engine builder at a time. Neon runs the bots in its private engine copy.
- Small evidence: logs to files, read the tails, and keep frames only for failures.

## Rough size

About a week and a half of agent time, spread across the three models:

| Step | Time |
| --- | --- |
| Prep | ½ day |
| Scans | 1 day |
| Map sweep | 2 days |
| Bug sweep | 3 days |
| Fixes | 2–4 days, depending on what's found |
| Regression | ½ day |

Neon's share is the act 1 maps, the bot runs and the fresh-eyes playthrough, which keeps it within a normal weekly budget.

## Vic decides

1. Go, and the start date (after the three items in [When](#when)).
2. Each Neon job (step 2 first and second looks, step 3b bot runs, step 3c playthrough).
3. Every finding that changes gameplay, story, levels or rewards, or touches the save lock.

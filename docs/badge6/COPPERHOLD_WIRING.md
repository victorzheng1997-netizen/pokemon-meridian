# Copperhold wiring (tasks 3 and 4)

Sol was short on budget, so Victor approved Claude doing the mechanical Badge 6 wiring in Sol's files on 2026-11-23. Sol reviews it in one pass. Balance and save-migration decisions stay with Sol.

## What changed

- **Engine patch** (`patches/meridian.patch`, one block appended at the end):
  - `LAYOUT_MERIDIAN_COPPERHOLD` grows to 54 × 44.
  - Layouts 868–871 and group-75 maps 82–85 are added in the reserved order: bike shop, Trainer School, tutor house and house. Their scripts are included, and their fallback Continue positions sit one cell inside each exit mat.
  - `FLAG_RECEIVED_MERIDIAN_MACH_BIKE` is reserved as `0x274`.
- **Copperhold:**
  - **Layout:** the [layout handoff](COPPERHOLD_LAYOUT.md) is installed (`ad6aadf6…5001`).
  - **Warps:** slots 4–7 lead to the bike shop (14, 33), school (26, 33), tutor (31, 33) and house (36, 33). Slots 0–3 are unchanged.
  - **Signs:** the HQ gate (41, 19) and the Commons (16, 38).
  - **Residents:** the 14 from [COPPERHOLD_RESIDENTS.md](COPPERHOLD_RESIDENTS.md).
  - **Relay text:** the tramkeeper's relay line now says "one just past the lower station", because the street runs on to the works.
- **Interiors:** each has map JSON, scripts and the installed layouts from [INTERIORS_LAYOUT.md](INTERIORS_LAYOUT.md). Exit mats go back to warps 4–7. Every NPC and object from that handoff has a line.
  - **Bike shop:** the clerk gives the Mach Bike once, with a full-Bag fallback line.
  - **Trainer School:** the teacher and the boards cover the Electric matchups and the Ground immunity.
- **Cycling:** Every Meridian map had `allow_cycling: false`, which would have made the bike unusable. Emerald allows cycling in all 35 towns and cities and 91 of its 94 routes; the three exceptions are unused or special. On 2026-11-23 Victor approved matching that: all 25 Meridian routes and towns now allow cycling. Caves (3) and interiors stay off. Sol decides the caves, because a cave puzzle may depend on walking.
- **Validator:**
  - The bike shop is in `NO_WILD_ENCOUNTERS`, because the native Mauville bike shop floor (BikeShop `0x23F`) has the indoor-encounter behaviour and no table.
  - The bike shop's staff lane behind the counter is listed as intentional.

## Trainers, Gym juniors and the relay HQ (tasks 6 and 7, commit after `edfaf85`)

- **Trainers 941–948:** Neon's legal drafts (`.local/qa/neon-badge6-teams/`). RUSK uses the Hiker pic, which matches his Bellmouth sprite. The legality check finds 0 problems.
- **Gym juniors:**
  - Coil (2, 13) looks up with sight 4.
  - Mica (2, 3) and Ohm (15, 3) look down with sight 3.
  - The sprites are Emerald's: `MAN_5`, `LASS` and `MAN_3`.
- **Relay HQ:** maps 86 and 87 and layouts 872 and 873.
  - **Warps:** Copperhold warp slot 8 at (44, 19) ↔ the 1F exit mat (9–10, 13). The 1F stairs (12, 1) ↔ the B1F stairs (6, 10). The temporary doorman is gone.
  - **Flags:** `FLAG_MERIDIAN_COPPERHOLD_FEED_RESTORED` (`0x273`), `FLAG_MERIDIAN_RELAY_HQ_BLAST_DOOR` (`0x276`) and `FLAG_MERIDIAN_RELAY_HQ_GREEN_PRESSED` (`0x277`).
  - **1F:** the console (7, 3) opens the blast door. Drew (W1, 15, 6) looks down with sight 3, so the player can pass him at x 16.
  - **B1F, green button:** a coord event at (17, 12) drops G1 and G2 and raises B1.
  - **B1F, VERN:** coord events on (17, 4) **and** (17, 5) start the required battle, so nobody can slip past him on row 5. VAR_TEMP_1 is set on load once he's beaten.
  - **B1F, RUSK and the log:** RUSK (21, 6) is required. Touching the power log (24, 2) before beating him starts his battle. Reading it afterwards sets the feed flag, flips the red switch and turns the generator on.
  - **On load:** both floors redraw every state from the flags, so a Continue or a floor change keeps the door, barriers and generator as they were.
  - **Crew after the feed:** they carry the feed flag as their hide flag, so they've left on the next load.
- **Option A gate (Copperhold):**
  - The three relays won't latch until the feed flag is set.
  - The tramkeeper's first line points to the substation, and FINN's power-log line waits for the feed.
  - **Old saves:** Copperhold's on-load sets the feed flag for saves that already had any relay, a running tram or the Copper Badge. That makes the HQ the quiet optional visit ZONING describes: crew gone, door open, generator running, and no forced warp.
- **Story text:** RUSK's lines, the log and the crew lines are Claude's drafts. They're for Sol to review as story dialogue.

## Sol's review (2026-11-23) and follow-ups

Sol approved the wiring, the teams, the legacy feed rule and the story text. Claude made the changes Sol asked for:
- **Move tutor:** Thunder Punch, Light Screen and Dig, free and repeatable. A menu offers the three moves plus NEVER MIND, and the native `move_tutor` chooser handles cancelling, incompatible Pokémon, moves already known and replacing a move. Eligibility comes from the pinned engine's teachable learnsets (`teachable_learnsets.h`, built by `make_teachables.py`). Those follow Gen 9 where the species is in SV, and the expansion's latest-generation data otherwise.
- **School gift:** one Air Balloon from the teacher. `0x275` is set only after the item is delivered, and a full Bag keeps the gift waiting. Her line explains that any non-Ground hit pops it.
- **Curve model:**
  - `docs/pilot/expansion-curve.json` now names the real HQ trainers, with VERN and RUSK required.
  - `scripts/level-curve.py` counts them, and the Gym juniors, in the standard Halda projection.
  - Required-only arrival at Halda is 24/24, every optional fight gives 27/28, and 8 wild wins give 28/29 (`.local/qa/claude-badge6/wire5/curve.log`). These are projections; the earned runs are still pending.
- **Text:**
  - RUSK's log line now leaves the cause open: "I checked those gauges myself. They were working when I left."
  - Cora names the green button.
  - The gate sign adds "Crews clock out once the feed is restored."
- **Validator:** a scoped green-button model. It checks that the button is reachable before the press and the generator room is closed. After the press, VERN, RUSK, the log and the return stairs must be reachable. VERN's two triggers must cover every way to RUSK and the log, the log must start RUSK's battle until he's beaten, and all three relays must wait for the feed. Removing VERN's (17, 5) trigger makes the check fail. The room R advisory is gone. The 4-tile 1F spur stays a composition advisory.
- **Caves:** cycling stays off in this batch.

## Evidence

- **Latest ROM (`wire5`):** `4b46965b41d12567fcf1b8fccf6438b52c9d9cad64bc9cf1c3b7d329b8294233`, ELF `6a48aab655a72f303835308dc8d87153da514ca817e60bb3de96ebd07f738581`.
- **First wiring ROM:** `.local/qa/claude-badge6/wire1/pokeemerald.gba`, SHA-256 `c833047521f998f8477b031321763ec37489402b66359fb1adfbfaeafa16de74`.
- **ELF:** SHA-256 `4dd9145d76e56d5b45088747dbd5b56ab709e47a40ce88b12a687538a0ab3964`.
- **Validator:** passes (`wire1/validator.log`).
- **Assembly scan:** its only Copperhold finding is the existing hedge column at the Copperline cut, (28, 7).
- **Neon's pre-wiring check:** `.local/qa/neon-badge6-prewire/` covers events, door pairs, seams, residents and old-save fixtures against the layout.
- **Not yet tested in mGBA:** doors, NPC text, the bike gift and full-Bag case, cycling, and both seams. That's the next walk.

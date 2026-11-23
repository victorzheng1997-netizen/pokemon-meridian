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

## Still open

- **Move tutor:** says "come back later" until Sol picks the moves from Neon's options. Claude suggests Thunder Punch, Light Screen and Dig.
- **School gift (`0x275`):** not wired. Claude suggests the Air Balloon.
- **Validator, Sol's call:** the story-state walk doesn't model the green button, so it flags room R (25 tiles) and its three interactions as unreachable. It also flags a 4-tile turbine-hall spur on 1F (20, 2).
- **Optional workers:** undefeated ones also leave once the feed is restored. That's a small loss of optional battles, for Sol to decide.

## Evidence

- **ROM:** `.local/qa/claude-badge6/wire1/pokeemerald.gba`, SHA-256 `c833047521f998f8477b031321763ec37489402b66359fb1adfbfaeafa16de74`.
- **ELF:** SHA-256 `4dd9145d76e56d5b45088747dbd5b56ab709e47a40ce88b12a687538a0ab3964`.
- **Validator:** passes (`wire1/validator.log`).
- **Assembly scan:** its only Copperhold finding is the existing hedge column at the Copperline cut, (28, 7).
- **Neon's pre-wiring check:** `.local/qa/neon-badge6-prewire/` covers events, door pairs, seams, residents and old-save fixtures against the layout.
- **Not yet tested in mGBA:** doors, NPC text, the bike gift and full-Bag case, cycling, and both seams. That's the next walk.

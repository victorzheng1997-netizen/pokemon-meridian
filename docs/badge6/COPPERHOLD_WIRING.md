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

## Placeholders until later tasks

- **Relay HQ door (44, 19):** no warp yet. A crew member at (44, 20) says the substation is crew only. Sol's HQ task (7) replaces him with warp slot 8 and the option A gate.
- **Move tutor:** a "still sorting my notes" line until Sol picks the moves from Neon's draft (`.local/qa/neon-badge6-teams/`).
- **School gift (`0x275`):** not wired. Sol picks the item from Neon's draft.
- **Gym juniors (task 6):** wait for the HQ trainers, so trainer IDs 941–948 go in together without a gap.

## Evidence

- **ROM:** `.local/qa/claude-badge6/wire1/pokeemerald.gba`, SHA-256 `c833047521f998f8477b031321763ec37489402b66359fb1adfbfaeafa16de74`.
- **ELF:** SHA-256 `4dd9145d76e56d5b45088747dbd5b56ab709e47a40ce88b12a687538a0ab3964`.
- **Validator:** passes (`wire1/validator.log`).
- **Assembly scan:** its only Copperhold finding is the existing hedge column at the Copperline cut, (28, 7).
- **Neon's pre-wiring check:** `.local/qa/neon-badge6-prewire/` covers events, door pairs, seams, residents and old-save fixtures against the layout.
- **Not yet tested in mGBA:** doors, NPC text, the bike gift and full-Bag case, cycling, and both seams. That's the next walk.

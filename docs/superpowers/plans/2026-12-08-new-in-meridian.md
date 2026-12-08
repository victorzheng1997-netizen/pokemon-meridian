# New in Meridian Tab Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the guide's "New in Meridian" tab skimmable. It gets an "At a glance" strip of 8 picture tiles, then short picture cards with a "More" list.

**Architecture:** A new pure parser, `scripts/guide/differences.py`, turns each section body of `docs/EMERALD_DIFFERENCES.md` into structured cards. `extract.py` resolves each card's art to an asset URL and fails the build on a miss. `site.py`'s `renderDifferences()` draws the strip and the cards from that data.

**Tech Stack:** Python 3 (stdlib `unittest`), the guide's single-file JS/CSS in `scripts/guide/site.py`, and `scripts/guide/browser-sweep.js` (playwright-core in `.local/tools/pw`).

**Spec:** `docs/superpowers/specs/2026-12-08-new-in-meridian-design.md`

## Global Constraints

- `docs/EMERALD_DIFFERENCES.md` stays the only source. Card syntax:
  - Card: `- **Title:** One short line. <!-- art: KIND NAME -->`
  - Details: indented sub-bullets, `  - one fact`.
  - Glance pick: `<!-- art: KIND NAME; glance -->`.
- Art kinds:
  - `item` uses `assets/items/<name>.png`;
  - `mon` uses a species sprite;
  - `trainer` uses a trainer pic;
  - `map` uses the town map.

  An unresolved art tag fails the build.
- The card line is at most about 90 characters. The glance strip has 4 tiles per row on desktop and 2 at phone width (375 px).
- Keep every fact on the page today. Plain words, and no em or en dashes (U+2014, U+2013) anywhere in the file.
- The spoiler section and its glance tiles stay hidden while spoilers are off. No glance art or line may spoil the story: the storm tile uses Pelipper, not Rayquaza.
- Exactly 8 glance tiles, in this order:
  1. New region and 8 Gyms
  2. Storm story
  3. Gen 9 battles
  4. Whole-party Exp. Share
  5. Following Pokémon
  6. DexNav
  7. No HM blockers
  8. Every Pokémon on one save

## Review Focus

- A card with no art tag renders without an empty picture box. Pinned in Task 1 (`test_card_without_art`).
- A non-card line (lead-in paragraph or `**Subheading:**`) inside a section still renders as a lead-in or subheading, as it does today. Pinned in Task 1 (`test_lead_and_subheading_kept`).
- A glance tile whose card sits in the spoiler section is hidden with spoilers off. Pinned in Task 3 by the spoilers-off sweep plus a strip count check.
- Bold and italic inside card lines (`**Fast**`, `*Sea Lark*`) still render through `inline()`, with no stray asterisks. Pinned in Task 3's text check.
- The art tag text never leaks into visible copy. Pinned in Task 1 (`test_art_tag_stripped`).

---

### Task 1: Card parser

**Files:**
- Create: `scripts/guide/differences.py`
- Create: `scripts/guide/test_differences.py`

**Interfaces:**
- Produces: `parse_cards(body: str) -> list[dict]`. It returns blocks in source order, each one of:
  - `{"kind": "lead", "text": str}`
  - `{"kind": "sub", "text": str}`
  - `{"kind": "card", "title": str, "line": str, "art": None | {"kind": str, "name": str}, "glance": bool, "details": list[str]}`

- [ ] **Step 1: Write the failing tests** in `scripts/guide/test_differences.py` (unittest, loading `differences.py` with `runpy.run_path`, as `scripts/qa/test-softlocks.py` does):
  - `test_card_with_art_and_details`: the body `"- **Exp. Share:** On for the whole party. <!-- art: item exp_share; glance -->\n  - Balanced around it.\n  - Toggle in OPTION."` gives one card with title `"Exp. Share"`, line `"On for the whole party."`, art `{"kind": "item", "name": "exp_share"}`, glance `True` and details `["Balanced around it.", "Toggle in OPTION."]`.
  - `test_card_without_art`: `"- **Rival:** Rowan or Marin."` has art `None`, glance `False` and details `[]`.
  - `test_art_tag_stripped`: no field of any card contains `"<!--"`.
  - `test_lead_and_subheading_kept`: `"Intro text.\n**Exceptions:**\n- **A:** b."` gives `lead`, then `sub` (text `"Exceptions"`), then `card`.
  - `test_unknown_art_kind_raises`: `"<!-- art: song x -->"` raises `ValueError`.
- [ ] **Step 2: Run them and confirm they fail.** Run `.local/venv/bin/python scripts/guide/test_differences.py -v`. Expected: an error, because `differences.py` doesn't exist yet.
- [ ] **Step 3: Implement `parse_cards`.** Allowed art kinds are `{"item", "mon", "trainer", "map"}`. A detail is any line indented by 2 or more spaces that starts with `- `, and it attaches to the card above it.
- [ ] **Step 4: Run the tests and confirm all 5 pass.**
- [ ] **Step 5: Commit** with `git commit -m "Guide: parse New in Meridian cards" -- scripts/guide/differences.py scripts/guide/test_differences.py`.

### Task 2: Rewrite the source doc and wire it into the build

**Files:**
- Modify: `docs/EMERALD_DIFFERENCES.md`, the whole file.
- Modify: `scripts/guide/extract.py`, around lines 1976–2001 (`parse_markdown_sections`) and line 2100 (`"emerald_differences"`).

**Interfaces:**
- Consumes: `parse_cards(body)` from Task 1.
- Produces: each entry of `G.emerald_differences` keeps `title`, `spoiler` and `tip`, and gains `blocks: list[dict]`. That's the Task 1 output, with every card's `art` replaced by `art_url: str | None`.

- [ ] **Step 1: Rewrite `docs/EMERALD_DIFFERENCES.md` in the card syntax.**
  - Keep the same `##` sections and the `<!-- spoiler -->` marker.
  - Give each card one short line and move every other fact into detail sub-bullets, one fact per line.
  - Tag the 8 glance cards from Global Constraints. Suggested art:
    - region: `map meridian`;
    - storm: `mon pelipper`;
    - Gen 9 battles: `mon sylveon`;
    - Exp. Share: `item exp_share`;
    - following Pokémon: `mon turtwig`;
    - DexNav: an item or mon icon that exists;
    - HM blockers: `item tm_water`, or an HM icon if one exists;
    - one save: `mon eevee`.
  - Give the other cards art where a fitting icon exists, for example:
    - `mon greninja_battle_bond`;
    - `trainer aqua_admin_m` for the harbor company;
    - `item linking_cord`.
  - Check the source for dashes: `grep -nP '[\x{2013}\x{2014}]' docs/EMERALD_DIFFERENCES.md` must return nothing.
- [ ] **Step 2: In `extract.py`, run `parse_cards` on each differences section and resolve its art:**
  - `item NAME` resolves to `assets/items/NAME.png`;
  - `mon NAME` resolves to `assets/sprites/NAME.png`;
  - `trainer NAME` resolves to `assets/trainers/NAME.png`;
  - `map …` resolves to `assets/meridian-town-map.png`.

  Each file must exist in the output dir, or the build raises `SystemExit("New in Meridian: missing art <kind> <name>")`. Export the trainer pic if it isn't already exported. Keep `body` for the walkthrough, which is unaffected.
- [ ] **Step 3: Sync the shared engine and build.** Main is on the story source, but `.local/engine` is still at FB72.
  - Run `scripts/build-rom RELEASE=1 > .local/qa/claude-newin/build.log 2>&1`, then `shasum .local/engine/pokeemerald-release.gba`. Expected: `c5e063551b4ac7c4ea0ac40dc0378dbc91ea8d4f` (FB73). If the hash differs, say so and use `.local/keep/builds/FB73/` as the ROM and ELF.
  - Then run `.local/venv/bin/python3 scripts/build-guide.py --rom .local/keep/builds/FB73/Meridian-FB73.gba --elf .local/keep/builds/FB73/Meridian-FB73.elf --out .local/qa/claude-newin/guide`. Expected: `PASS: Built Meridian Player's Guide`.
- [ ] **Step 4: Check the data.** In `guide_data.json`, exactly 8 cards have `glance: true`, every `art_url` file exists, and no card text contains `<!--`.
- [ ] **Step 5: Commit** with `git commit -m "Guide: New in Meridian source in card form, art resolved at build" -- docs/EMERALD_DIFFERENCES.md scripts/guide/extract.py`.

### Task 3: Render the strip and cards, verify, install

**Files:**
- Modify: `scripts/guide/site.py`:
  - `renderDifferences()`, around lines 1215–1247;
  - the `/* New in Meridian */` CSS, around lines 628–637.

**Interfaces:**
- Consumes: the `blocks` and `art_url` fields from Task 2.

- [ ] **Step 1: Replace the line-splitting `cards()` helper.** The new renderer draws from `s.blocks`:
  - `lead` becomes `p.diff-lead`, and `sub` becomes `h3.diff-sub`.
  - `card` becomes `div.diff-card` with an id of `diff-card-<sectionIndex>-<cardIndex>`. Inside it:
    - `img.diff-art`, only when `art_url` is set (pixelated, 40 px);
    - `h3`, then `p.diff-line`;
    - when there are details, `<details><summary>More</summary><ul>…</ul></details>`.
  - All text goes through `inline()`.
- [ ] **Step 2: Add the "At a glance" strip.** It goes after the header and before the jump nav. It builds from the visible sections' glance cards, in source order. Each tile is a `button.glance-tile` containing:
  - a 64 px art image;
  - the card title;
  - the card line.

  Clicking a tile runs `scrollToEl` on that card and opens its `<details>`.
  - CSS: `.glance` is a grid of `repeat(4, 1fr)`, changing to `repeat(2, 1fr)` under 640 px. Use the existing tokens (`--paper`, `--line`, `--sea`, `--ink`). The cards get a two-column picture-and-text layout.
- [ ] **Step 3: Rebuild the guide** into `.local/qa/claude-newin/guide`, with the command from Task 2 Step 3.
- [ ] **Step 4: Run the sweeps.** Use `node scripts/guide/browser-sweep.js .local/qa/claude-newin/guide spoilers-on` and `… spoilers-off`, with `NODE_PATH=.local/tools/pw/node_modules`. Expected: `0 problems` in both.
- [ ] **Step 5: Check visually and with counts.** Screenshot `#differences` at 1280 px and 375 px, saving to `.local/qa/claude-newin/desktop.png` and `phone.png`. Check that:
  - there are 8 tiles with spoilers on, and 8 minus the spoiler-section picks with spoilers off;
  - there's no horizontal scroll at 375 px;
  - the page text contains no `**`;
  - clicking tile 4 scrolls to the Exp. Share card and opens it.
- [ ] **Step 6: Install and commit.**
  - Move `~/Desktop/Pokémon Meridian/Player's Guide` to `.local/qa/claude-newin/desktop-backup/`.
  - Copy in `.local/qa/claude-newin/guide`. The ROM is unchanged, so Vic doesn't need to close the game.
  - Run `git commit -m "Guide: At a glance strip and short cards for New in Meridian" -- scripts/guide/site.py`.
  - Tick this plan's boxes and commit the plan.

# Text audit (Vic, 2026-12-05)

In his playthrough, Vic found many words, terms and phrases that weren't intuitive. This pass reads every line of Meridian text in story order, with its context, and improves it.

## Decisions (Vic, 2026-12-05)

- **Neon audits and drafts** every sign, dialogue line and other piece of Meridian text, in a new Neon thread. Neon considers the story, each NPC's role and location, and when in the story the line appears.
- **General dialogue improvement is in scope.** That covers voice, warmth, flow and length, not just unclear terms.
- **Claude edits and installs.** Claude edits each batch for voice and installs the approved changes. They are wording only: no flags, events, IDs or coordinates. Sol checks the diff.
- **Scope.**
  - All of Meridian's own text, including the item descriptions for Meridian's own items.
  - A light pass on kept Emerald engine text: only leftovers that name an Emerald place, team or character, or that clash with Meridian terms. Emerald's menu and battle wording otherwise stays.

## Yardstick (Vic, 2026-12-05)

"It's a Pokémon game. Would a 10-year-old know what's going on, and know where to go next?" Every chapter applies three checks:
- plain words, with each story term shown or explained simply the first time;
- after each story beat, a kid can say in one sentence what just happened;
- a **next-step trail**, where every story step has a line that names where to go next, and it stays true until the player gets there.

## House style (Vic, 2026-12-05, after the chapter 01 calibration)

Vic chose Claude's edits over Neon's first drafts as the voice for every chapter.

- **Explain a word once,** where the player first meets it. Later lines just use it.
- **Short, eerie lines stay short.** A gauge sign can be two plain sentences.
- **No em dashes or en dashes, ever** (Vic). The game font can't print them. Use a full stop, a comma or a new sentence.
- **At most one "!" per text box.**
- **No new lore.** If a line needs a fact, take it from `docs/STORY.md`.
- **Every next-step line names the place and the direction:** "Follow it east to REEDBUD TOWN."
- **Gauge words:** tide gauge, paper drum, pen. Drop *storm gauge*, *survey gauge*, *brass case*, *stylus* and *ribbon*. The pen marks the paper drum.
- **Healing buildings are Pokémon Centers** everywhere: SALTBLOOM POKéMON CENTER on signs, "the Pokémon Center" in dialogue. *Clinic* goes.
- **Shops keep their local names,** and each sign adds "Poké Mart": "SALTBLOOM SUPPLY ¶ Poké Mart".
- **Ledger becomes logbook** everywhere.
- **Plain game words:** *knack* becomes *Ability*, and a Gym *cut* becomes a *lane*. Town directions use the town's name (LANTERN TOWN), never a building's.
- **Casing** follows `docs/STORY.md` (Bag, Old Rod, Rayquaza), and the ellipsis is "…".
- **A tip must match the current team.** When a line is wrong about a trainer's Pokémon or moves, fix the line, not the team.
- **Stale lines** (true early, wrong after the story moves on) are flagged with a suggested later line. Claude bundles them for Sol, because they need a script branch.

## Inputs (Claude, `.local/qa/claude-textaudit/`)

- `extract.py` → `lines.json`: 2,226 player-visible lines from 177 maps. Each line has:
  - its event (person, sign or step trigger) and the speaker's sprite;
  - the trainer's name, for trainer lines;
  - the if/elif/else conditions that select it;
  - its source line.
- `render.py` → `chapters/01.md`–`11.md`. Each chapter is the opening, one Badge stretch, the League, or the postgame. Maps are placed by the validator's progression stages, with Gym maps pinned to their town's chapter.
- `glossary.py` → `GLOSSARY_CANDIDATES.md`:
  - every ALL-CAPS name, with where it's first seen;
  - words Meridian uses 3 or more times that never appear in Emerald's text, the likely jargon: gauge, drum, ledger, needle, receipt, relay, receiver, intake, canister, transmitter, clearance, carbon, and so on.
- Story references: `docs/STORY.md` and `docs/phase7/STORY_REVIEW.md`.

## Process

1. **Calibration.** Neon audits chapter 01 and stops. Claude edits it and shows Vic a short before/after list. Vic sets the style.
2. **Chapters 02–11** follow, one report per chapter, plus a glossary that Neon builds as it goes.
3. **Claude** edits each batch, installs it and runs `scripts/qa/check-text.py`. A fix build follows every 2–3 chapters, and Neon spot-reads the changed lines in mGBA.
4. **Re-extract** after each install, so later chapters see the current text.

## What counts as an issue

| Severity | Meaning |
| --- | --- |
| P1 | Wrong: the line contradicts the game, gives a wrong direction or names the wrong thing |
| P2 | Confusing: a term the player can't understand yet, an unexplained name, a line out of story order, stale after the story moves on, or names used inconsistently |
| P3 | Improvement: the voice is flat or robotic, the line is too long or overwritten, or it doesn't fit the speaker's role or place |
| P4 | Nit |

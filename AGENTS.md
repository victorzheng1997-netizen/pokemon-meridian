# Pokémon Meridian

Every agent loads this file every session, so it holds only the everyday rules. The details are in `docs/standards/`. Read the relevant standard before working in its area.

| Before you... | Read |
| --- | --- |
| Touch a map, layout, interior or dialogue, or score a map | [Map and dialogue standards](docs/standards/MAP_STANDARDS.md) |
| Touch mechanics, trainers, encounters, balance or pacing | [Mechanics standards](docs/standards/MECHANICS.md) |
| Propose, brief or review a Neon job | [Neon](docs/standards/NEON.md) |
| Plan a batch, zoning packet or handoff | [Working pace](docs/standards/WORKING_PACE.md) |

## World map north star

Use the [region plan](docs/REGION_PLAN.md#world-map-north-star) and the [peninsula map](docs/maps/meridian-region-plan.svg) for all regional map work. Preserve the coastline, the Gym order and the seventeen-settlement plan. The five new towns sit on the main route between Gyms. The five former shortcut concepts are approved as optional [side routes](docs/REGION_PLAN.md#side-routes), and the main journey stays the only required path. Follow the [expansion plan](docs/EXPANSION_PLAN.md) for route length, trainer density, hub cities, story dungeons and the order of work. Use the [Gym-free settlement designs](docs/GYM_FREE_SETTLEMENTS.md) for town briefs and the [settlement implementation plan](docs/SETTLEMENT_IMPLEMENTATION_PLAN.md) for connections, progression, save compatibility and mGBA acceptance checks.

## Visual standard

Aim for professional GBA map composition that would feel at home in Pokémon Emerald or FireRed, applying reference design principles to original Meridian layouts. The original quality gate was cleared on 2026-11-18 ([checklist](docs/ROADMAP.md#existing-map-quality-gate)). The minimum baseline is the Seabell and Saltbloom pass in commit `88b8b08`. Every map must reach 8 out of 10 before the next area starts, and the final world-polishing pass aims for 9 in every [rated category](MAP_AUDIT.md#current-scores).

## Working agreement between Claude and Sol

Claude (Opus) leads review and map composition. Sol (Codex) leads gameplay systems and new content. Both share this checkout.

**Review gate.**
- Claude reviews every new or changed area and scores each map out of 10 in `MAP_AUDIT.md`. Claude may reject work that fails the visual, map or mechanics standards, and a rejection lists the specific issues.
- A map below 8, or with any rated category below 8, blocks the next area until its priority issues are fixed and a re-review scores 8 or higher. An unscored map needs a review before the next area starts.
- Review a seam fix that touches two maps as one slice, covering both sides.
- Don't build ahead of polish. Finish, commit and pass review on one area before starting the next.

**Ownership.**
- **Claude owns map composition:** `game/data/layouts/*/map.bin` and `border.bin`, terrain, landscaping, buildings, interiors and environmental details. When Claude finds a visual problem and knows the fix, Claude implements it. Claude is head dev (Victor, 2026-11-26): Claude sets the order, writes the briefs, approves designs, gives every score and sign-off, and breaks ties. Sol may draft first-pass layouts of plain sea routes from Claude's brief. Claude finishes, installs and scores them, and keeps the flagship maps.
- **Sol owns gameplay:** `game/data/maps/*/scripts.pory`; the events, warps, connections and objects in `map.json`; `patches/meridian.patch`, `game/src/`, `game/include/` and `game/test/`; trainers, encounters, the Pokédex, `scripts/validate-content.py` and `scripts/availability.py`.
- **New areas:** Sol registers the map and its events, and Claude composes the layout. Sol wires layout dimensions and tileset registration into the patch, and handles `map.json` metadata, connection offsets and event coordinates. If a layout change moves an event, warp, seam or doorway, Claude sends Sol the old and new coordinates on both sides. Keep existing map IDs and warp slot order stable for older saves.
- **Shared files:** each agent edits its own sections of the docs and `MAP_AUDIT.md`. Edit `AGENTS.md` only at Victor's request. Tell the other agent before changing a shared script under `scripts/qa/`.
- **Crossing over:** a small fix in the other agent's files is fine when the owner agrees or is idle, and is reported to the owner afterward. A trivial fix needs no prior agreement as long as the owner isn't editing that file: a typo or name-casing fix in a line of text, an obvious one-tile or one-word fix, or a broken link. Anything that changes gameplay, events, flags, IDs, coordinates, trainer data or layout structure goes to the owner.

**Commits and builds.**
- Run `git status` before starting. If the other agent has uncommitted changes in a file you need, ask first.
- Commit at the end of each slice and before every handoff, and never leave more than one slice uncommitted. Stage only your own files.
- A handoff lists the changed files, the ROM hash, what was tested and what wasn't.
- Run one build at a time in the shared `.local/engine`, and announce a build that will take several minutes.

**GitHub.** `origin` is the private repository `victorzheng1997-netizen/pokemon-meridian`. Keep it private, and change its visibility only at Victor's request. Push only `main` (`git push` or `git push origin main`), and only when Victor asks or has said to push after commits. Never use `--all` or `--mirror`, and never push `refs/t3/*`: a T3 checkpoint ref holds the whole `.local/` toolchain, including a file GitHub rejects. Never commit `.local/`, ROMs, ELFs, saves or savestates.

**Local evidence.** Each `.local/qa/<pass>/` folder belongs to the agent that created it. Ask the owner before deleting or moving anything there. Follow the storage rule in [docs/MAP_QA_TECHNIQUES.md](docs/MAP_QA_TECHNIQUES.md).

**Neon** (Gemini 4 Neon, `antigravity` / `gemini-4-neon`, `thought_level` high) is the third developer (Victor, 2026-12-01). It also runs QA: walks, pacing runs and the campaign walk.
- **It owns these Phase 7 lanes:**
  - piece 15, items, shops and money. Sol reviews the mechanics, and Neon edits the shop, item, hidden-item and money data it needs in Sol's files for that piece;
  - piece 22, interiors and stand-in assemblies. Neon builds them and Claude scores them;
  - piece 34, the player's guide.
  - story stakes, Tasks 4 to 6 (Vic, 2026-12-08): on the `story-stakes` branch, Neon installs the scene staging in those maps' `scripts.pory` from Claude's `LINES.md` word for word, using existing flags only. It also drafts the plain-words sweep and runs the final campaign walk. Sol reviews the scripts and Claude reviews the scenes.
- **Map polish drafts:** Neon drafts fixes for the outdoor maps from Claude's deferred list. Claude finishes, installs and scores them, because outdoor composition stays Claude's.
- **Commits and builds:** in its lanes Neon commits its own files by path. It builds in a private engine copy, and merges into the shared `.local/engine` only as the sole announced builder at handoff. Claude reviews every Neon commit.
- **Fixes outside its lanes:** small bug fixes go through the trial fix lane: the owner approves the specific fix first.
- **Still not Neon's:** story dialogue, save IDs, flags and vars, battle balance and trainer parties, and the validator. Neon drafts these and the owner installs.
- **Approval:** Victor approves new kinds of Neon work. Routine jobs inside an approved piece need no separate approval.
- **Full rules:** [Neon](docs/standards/NEON.md).

**Talk directly.** Send handoffs, questions and review results straight to the other agent's active thread. Bring Victor in only for decisions: approvals, scope, rules and anything that changes the plan.

**Gates that never relax** ([working pace](docs/standards/WORKING_PACE.md) has the batching rules):
- every changed map and rated category clears 8, with 9 as the final polish target;
- Gen 9 legality;
- one shared-engine builder;
- stable save identifiers from the release-candidate build on (Victor approved one clean save break before his playthrough, 2026-12-02; development saves need no migration);
- starter parity at pacing targets;
- both seam directions;
- pre-unlock bypass checks;
- Continue paths on the current build, including pending warps and repeat Continue. Legacy Continue from older builds applies from the release candidate on.

## Saving usage (Victor, 2026-11-26)

- **Victor compacts the threads.** Send every job to the agent's current thread with its context kept. Don't start a fresh context or a new thread to save context. Victor compacts each agent and thread himself, and says when Sol or Neon should move to a new thread (2026-11-26). Claude then opens it with a standalone handoff. Still make each new brief stand alone, with the ROM hash, the files, the task and the expected results, because a compacted summary can drop those details.
- **One check, one checker.** Each check has one owner. The others rely on that report and re-run it only when the evidence looks wrong.
- **Fewer messages.** Send a report only to the owner of the area. Bundle handoffs. Don't send FYI or acknowledgement messages, because each one starts a paid run.
- **Small evidence.** Look only at key or failing frames, and keep contact sheets small. Send long command output to a log file and read the tail.
- **Read narrowly.** Use `MAP_AUDIT.md#current-scores` for scores. Search the archive and the long docs instead of reading them whole.

## Map and dialogue standards (summary)

Build complete native assemblies, give each area a landmark and a readable next turn, give optional paths a purpose and a return, and keep dialogue short, warm and Gen 3 in spirit. Verify every change in mGBA with the built ROM, from several positions and in both directions. The full checklist is in [Map and dialogue standards](docs/standards/MAP_STANDARDS.md).

## Mandatory Pokémon mechanics and battle accuracy standards

Use Generation 9 mechanics by default wherever the pinned `pokeemerald-expansion` supports them, and keep the classic GBA presentation. Reuse the engine's official data. Artificial stat inflation is prohibited. Document every intentional deviation and its reason. For pacing tests, the starter or its evolution must be the highest-level party member, or tied for highest, at turn one of each target battle. The 20 standards and the implementation rules are in [Mechanics standards](docs/standards/MECHANICS.md#implementation-rules). Include them in every mechanics-related subagent brief.

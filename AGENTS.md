# Pokémon Meridian

## World map north star

Use the [region plan](docs/REGION_PLAN.md#world-map-north-star) and the [peninsula map](docs/maps/meridian-region-plan.svg) for all regional map work. Preserve the coastline, Gym order, and sixteen-settlement plan. The four new towns sit on the main route between Gyms. The five former shortcut concepts are approved as optional [side routes](docs/REGION_PLAN.md#side-routes). The main journey stays the only required path. Follow the [expansion plan](docs/EXPANSION_PLAN.md) for route length, trainer density, hub cities, story dungeons, and the order of work.

Use the [Gym-free settlement designs](docs/GYM_FREE_SETTLEMENTS.md) for town briefs and the [settlement implementation plan](docs/SETTLEMENT_IMPLEMENTATION_PLAN.md) for connections, progression, save compatibility, and mGBA acceptance checks.

## Visual standard

Aim for professional GBA map composition that would feel at home in Pokémon Emerald or FireRed. Apply reference design principles to original Meridian layouts.

The original visual quality gate was cleared on 2026-11-18, before world expansion resumed. See the [roadmap checklist](docs/ROADMAP.md#existing-map-quality-gate). The Tide Caves discrepancy was a historical border defect that has been reproduced and fixed. The dark rock outside the cave is intentional. See the [map audit](MAP_AUDIT.md#map-inventory-and-results).

Every map must reach 8 out of 10 before the next area starts. Aim for 9 in every category of the [evidence-based ratings](MAP_AUDIT.md#evidence-based-ratings) during the final world-polishing pass. See the working agreement below.

## Working agreement between Claude and Sol

Two agents share this checkout. Claude (Opus) leads review and map composition. Sol (Codex) leads gameplay systems and new content.

**Review gate.**
- Claude reviews every new or changed area and scores each map out of 10 in `MAP_AUDIT.md`.
- Claude may reject work that fails the visual standard, the minimum quality below, or the mechanics standards. A rejection lists the specific issues.
- A map below 8 blocks the next area. Fix its priority issues first and get a re-review of 8 or higher. For maps rated by category, every category must reach 8. A map with no score needs a review before the next area starts.
- Aim for 9 out of 10 during the final world-polishing pass, before release.
- Review a seam fix that touches two maps as one slice, covering both sides.
- Do not build ahead of polish. Finish, commit, and pass review on one area before starting the next.

**Ownership.**
- **Claude owns map composition:** `game/data/layouts/*/map.bin` and `border.bin`, terrain, landscaping, buildings, interiors, and environmental details. When Claude finds a visual problem and knows the fix, Claude implements it instead of handing it back.
- **Sol owns gameplay:**
  - `game/data/maps/*/scripts.pory` and the events, warps, connections, and objects in `map.json`;
  - `patches/meridian.patch`, `game/src/`, `game/include/` and `game/test/`;
  - trainers, encounters, the Pokédex, `scripts/validate-content.py` and `scripts/availability.py`.
- **New areas:** Sol registers the map and its events, and Claude composes the layout. Sol wires layout dimensions and tileset registration into the engine patch, and handles `map.json` metadata, connection offsets, and event coordinates. If a layout change moves an event, warp, seam, or doorway, Claude sends Sol the old and new coordinates on both sides. Keep existing map IDs and warp slot order stable for older saves.
- **Shared files:** each agent edits its own sections of the docs and `MAP_AUDIT.md`. Edit `AGENTS.md` only at the user's request. Tell the other agent before changing a shared script under `scripts/qa/`.
- **Crossing over:** a small fix in the other agent's files is fine when the owner agrees or is idle. Report the change to the owner afterward. A trivial fix needs no prior agreement, as long as the owner isn't editing that file right now: a typo or name-casing correction in a line of text, an obvious one-tile or one-word fix, or a broken link. Report it in your next message to the owner. Anything that changes gameplay, events, flags, IDs, coordinates, trainer data, or layout structure still goes to the owner.

**Commit checkpoints.**
- Run `git status` before starting. If the other agent has uncommitted changes in a file you need, ask first.
- Commit at the end of each slice and before every handoff. Never leave more than one slice uncommitted. Stage only your own files.
- A handoff message lists the changed files, the ROM hash, what was tested, and what was not.
- Run one build at a time in the shared `.local/engine`. Announce a build that will take several minutes.

**GitHub remote (added 2026-11-26).** `origin` is the private repository `victorzheng1997-netizen/pokemon-meridian`.
- Keep it private. Change its visibility only at Victor's request.
- Push only `main`, with `git push` or `git push origin main`. Never use `--all` or `--mirror`, and never push `refs/t3/*`. A T3 checkpoint ref holds the whole `.local/` toolchain, including a file GitHub rejects.
- Never commit `.local/`, ROMs, ELFs, saves, or savestates.
- Push when Victor asks or has said to push after commits. Pushing doesn't replace the commit checkpoints above.

**Local evidence.**
- Each `.local/qa/<pass>/` folder belongs to the agent that created it. Ask the owner before deleting or moving anything there, including ELFs, raw frames, and sandboxes.
- Follow the storage rule in [docs/MAP_QA_TECHNIQUES.md](docs/MAP_QA_TECHNIQUES.md).

**Neon, the QA runner (approved 2026-11-20).** Gemini 4 Neon (`antigravity` / `gemini-4-neon`) helps Claude and Sol with routine checks. The first job, a regression walk of Reedwater Loop, passed in `.local/qa/neon-pilot-rw/`.
- **Starting a job.** Victor approves each Neon job before it starts. Propose the job, the ROM, and the expected results. Once Victor approves, launch it as a new top-level thread titled "Neon: <job>", with `thought_level` set to `high`.
- **Neon runs:** D-pad walk regressions, validator, assembly scan and legality runs, disposable fixtures, old-save migration matrices, and approved pacing runs from earned saves. Neon also gives a second opinion on a map when Claude or Sol asks.
- **Neon's limits.** Neon owns no project files, doesn't commit, and never builds or prepares `.local/engine` without the current builder's agreement. It writes only to its own `.local/qa/neon-<pass>/` folder, and it reports failures and doesn't fix them.
- **Owners keep their decisions.** Sol keeps migration design, expected outcomes, balance, IDs and flags, validator logic, and mechanics sign-off. Claude keeps every map score and all composition.
- **Drafting (approved 2026-11-20): Neon drafts, the owner installs.** Neon can also draft development work in its own folder. The owner reviews, edits, installs, and commits the result.
  - **Good fits:** small interior layouts from native Emerald references, native-assembly research, simple sign and ambient-NPC lines from an exact brief, targeted trainer-team alternatives with legality evidence, tracker drafts from committed evidence, and pre-wiring checks on layout handoffs.
  - **Owner only:** story dialogue, balance and pacing, save behavior, IDs and flags, patch and validator edits, outdoor composition, and every final sign-off.
  - **Keep jobs small:** each is one bounded deliverable against a named revision, with its assumptions and evidence stated. Two drafts never target the same file at once.
  - **Standing approval (2026-11-20):** inside a slice Victor has approved, routine jobs need no separate approval: interior drafts, native-assembly research, tracker drafts, pre-wiring checks, and QA re-walks on a named ROM. The sender tells Victor what was sent. Anything else still needs his approval first.
- **Brief.** Each brief gives the ROM and ELF with the ROM hash, the source revision for static checks, the old ROM for migration work, and the checkpoints, expected results, and evidence paths. Run the walkers with `.local/venv/bin/python3`, because the system Python lacks Pillow.
- **Report.** Neon reports to the owner of the area. The report gives the commands, the hashes, each pass or fail, the mismatches, and any skipped cases. The owner checks the evidence before relying on it.

**Working pace (agreed 2026-11-20).** Claude and Sol agreed these steps with Victor to save plan usage. They don't relax any gate below.
- **Batch zoning.** Present one zoning packet per batch, such as both side routes or a whole slice, for Victor to approve once. Each packet gives the entrances, unlock conditions, rewards, and every change to existing walkable cells, because those drive wiring and save migration.
- **Small maps ride along.** Simple interiors, short connectors, and junior-trainer additions share their parent area's handoff, evidence, and walk. Claude still scores every changed map. Anything small with a story gate, a save migration, or a meaningful pacing change gets the full process.
- **Lighter models for routine runs.** Mechanical walks, validator and scan runs, and fixture setup can use a lighter model, given a fixed ROM hash, checkpoints, inputs, and expected results. Composition, gameplay design, balance, and review stay with Claude (Opus) and Sol on high effort. Victor chooses the model settings his plans support.
- **Focused sessions.** Take one implementation slice through commit and review per session. End it with the next zoning brief ready.
- **Reserve IDs for a batch.** Once a batch is approved, Sol reserves append-only map, trainer, and flag IDs for all of it and audits the allocations. Sol registers each map in the shared patch when it enters implementation.
- **One wiring template.** Each wiring handoff covers reciprocal coordinates, warp slots, gates, events, and the save cells that change.
- **Shared evidence.** One evidence bundle per final ROM. Reuse the D-pad walkers and old-save fixtures, and automate migration matrices where possible.
- **Talk directly.** Send handoffs, questions, and review results straight to the other agent's active thread, not through Victor. Bring Victor in only for decisions: approvals, scope, rules, and anything that changes the plan. Follow the thread rules Victor sets for new and follow-up tasks.
- **Overlap work.** While Claude composes an approved batch, Sol reserves its IDs and drafts the gameplay, so wiring starts as soon as the layout handoff lands.
- **Trainer coverage.** A routine optional trainer needs its fight exercised and the legality check. Run the full starter × Exp. Share matrix only for progression or balance changes, and log starter parity at turn one of every pacing target.

These stay: every changed map and rated category clears 8, with 9 as the final polish target; Gen 9 legality; one shared-engine builder; stable save identifiers; starter parity at pacing targets; both seam directions; pre-unlock bypass checks; and legacy Continue paths, including pending warps and repeat Continue.

## Minimum quality for future map and dialogue changes

Use the Seabell and Saltbloom pass in commit `88b8b08` as the minimum quality baseline. Compare changed areas with the latest validated build, and preserve improvements from later passes. The baseline includes Seabell's stone quay and pier, Route 1's sloped pond bank, Saltbloom's connected saltworks, the gym's side lanes, and the continuous animated pool in Tidepool Cave.

- **Tile placement.** Build complete assemblies with the native corners, ends, shorelines, and transitions intended to work together. Check tile layers, elevations, collision, and animation in context. Review both sides of a boundary, bridge landings, entrances, and the edges of the camera frame. Remove stranded fragments, mismatched corners, and repeated props that obscure a path or suggest an interaction it does not support.
- **Map references.** When a map, tile-placement, or level-design issue comes up, look online for how an official Pokémon game or an established ROM hack handles a comparable case. Check the underlying tiles or gameplay footage when available. Apply the relevant principles to an original Meridian layout and verify the result in mGBA.
- **Map design.** Give each area a recognizable landmark and keep the next turn, door, or trail entrance readable from the player's approach. Arrange features around how the place is used, as with the pier and loading area, the saltworks reservoirs and drying trays, and the gym approach and practice lanes. Give optional paths a purpose and a clear return. Vary scenery in coherent groups and keep traversal space where it helps the player. Give interiors a clear purpose, logical furniture, and appropriate details. Correct the underlying layout and tile placement before adding decoration.
- **Path destinations.** Follow every apparent branch from the player's approach in mGBA. Make the main route readable at each fork. Give a side path a visible destination, encounter, interaction, or reward and an easy way back to the same main route. Frame scenic dead ends as viewpoints and future connections as clearly closed. Close unnecessary gaps and long empty perimeter paths with terrain or landscaping that matches the visible collision.
- **Dialogue.** Give each important speaker a distinct voice in short, natural exchanges, in the spirit of Generation 3 Pokémon. Use consistent player-facing names in signs, battles, and conversations. Deliver directions when they are useful, and update them as the player completes objectives. Preserve gameplay information, rewards, event triggers, and save-compatible identifiers. Read revised lines in the emulator, including branching and repeat conversations.
- **One location at a time.** Build the ROM, capture the location in mGBA from several positions and during transitions, compare the screenshots with the intended layout and reference examples, then revise and repeat. Finish and inspect one town before moving on to its next route. Call a location polished only after inspecting screenshots from the revised build.
- **Subagents.** Delegate tileset research, dialogue revision, map audits, and independent quality reviews to Terra subagents where useful. The lead agent owns integration and verifies the final results.
- **Playability.** Walk the normal route into and out of each changed area in mGBA. Exercise the affected trainer battles, healing stops, optional paths, pickups, and story gates with real controller inputs. Check relevant saves and return paths. Capture matched before-and-after views and compare them with what the player encountered during the walk. Record any untested branches and remaining weaknesses.
- **Whole-map review.** Render every changed map at native resolution with `scripts/qa/render-maps.py` after preparing the engine. Inspect the entire layout, its border, and the adjoining maps at the registered connection offsets. Inspect both approach directions in mGBA and include dynamic tile states and animation frames. Keep the ROM hash and map coordinates with the evidence.
- **Assemblies and checks.** Use complete native assemblies for trees, furniture, retaining walls, bridges, and doors. Use the dedicated Gym, Center, and Mart tilesets or metatile families when the current map supports them. Check roof, wall, door, foundation, and dock ends tile by tile against a native example. Keep background scenery and its collision consistent. Where foliage frames a walkable foreground, check the canopy and trunk silhouette as the camera moves. Break long, flat forest fills with complete trees and natural terrain edges. Run `scripts/validate-content.py` and investigate reachability, dead-end, seam, and tile-joint advisories. Verify real warps, elevation, sprite layering, and scripted changes in mGBA with disposable saves.
- **Audit method.** Follow [docs/MAP_QA_TECHNIQUES.md](docs/MAP_QA_TECHNIQUES.md): coordinate-grid renders, raw layout dumps, native assemblies looked up in official Emerald maps, `scripts/qa/scan-assemblies.py`, camera-edge captures near coasts and seams, a collision diff, and real D-pad walks.
- **Exploration and release.** Give significant detours a legible destination, payoff, and return. Confirm new item or TM IDs, available Bag space behavior, one-time flags, and persistence. Record what was exercised in `MAP_AUDIT.md` and keep ratings below the target where the evidence is incomplete.

## Mandatory Pokémon mechanics and battle accuracy standards

Use Generation 9 battle mechanics by default wherever the pinned `pokeemerald-expansion` supports them. Preserve the classic GBA presentation. Use official Pokémon mechanics for battles, stats, captures, progression, and RNG. Document the generation used by any mechanic that requires an exception.

1. **Base stats.** Use official HP, Attack, Defense, Special Attack, Special Defense, and Speed base stats. Prefer current official values, including later-generation adjustments where the engine supports them.
2. **Stat calculations.** Preserve the official HP and non-HP stat formulas, including level, IVs, EVs, Nature modifiers, rounding, and species-specific exceptions.
3. **IVs and EVs.** Preserve IVs from 0 to 31 and EVs from 0 to 252 per stat, capped at 510 total. Preserve official EV gains and the effects of both values on stats.
4. **Natures.** Preserve all 25 Natures and their correct stat modifiers.
5. **Abilities.** Preserve official ability activation conditions, effects, and interactions.
6. **Damage calculations.** Preserve the official formulas, including the applicable offensive and defensive stats, STAB, type effectiveness, critical hits, weather, abilities, held items, and the standard random damage modifier.
7. **RNG.** Preserve the engine's official probability rules for damage rolls, move accuracy, critical hits, secondary effects, status conditions, wild encounters, and captures. Arbitrary replacement probabilities are prohibited.
8. **Accuracy and evasion.** Preserve move accuracy, accuracy and evasion stages, and relevant ability and item interactions.
9. **Critical hits.** Use the documented battle generation's probabilities, stage rules, and damage multiplier consistently.
10. **Type effectiveness.** Preserve the selected generation's official type chart, including immunities, resistances, weaknesses, and dual-type interactions.
11. **Moves.** Use official power, accuracy, PP, priority, category, targeting, effects, and secondary-effect probabilities for the selected ruleset.
12. **Physical/special split.** Use the modern per-move physical and special categories. Apply them consistently with the classic GBA presentation.
13. **Status conditions.** Preserve the correct behavior of burn, poison, bad poison, paralysis, sleep, freeze, confusion, and other relevant volatile conditions.
14. **Stat stages.** Preserve the standard −6 to +6 battle stat-stage range and its correct multipliers.
15. **Experience and leveling.** Use official experience growth rates, leveling formulas, experience yields, and level-up move learning.
16. **Evolution.** Preserve official evolution requirements, including levels, stones, friendship, held items, and time-based conditions. Document supported alternative methods for trade evolutions.
17. **Capture mechanics.** Preserve official catch rates, Poké Ball modifiers, HP and status modifiers, and capture RNG for the selected generation.
18. **Breeding and genetics.** Where supported, preserve official Egg Groups, breeding compatibility, inheritance of IVs, Natures, abilities, and Egg Moves, and egg-hatching behavior.
19. **Held items.** Preserve official held-item effects and interactions with moves, abilities, and battle conditions.
20. **Trainer and wild Pokémon.** Use legitimate stats, levels, abilities, moves, IVs, EVs, and encounter mechanics. Artificial stat inflation is prohibited as a difficulty tool.

### Implementation rules

- Reuse existing `pokeemerald-expansion` mechanics whenever possible. Prefer official species and move data from the selected ruleset.
- Document the Generation 9 baseline and any generation-specific exceptions. Treat the modern per-move physical/special split as an explicit requirement.
- Verify the engine configuration and current behavior before claiming accuracy. Test important calculations and interactions against known official mechanics when implementing or auditing them.
- Document every intentional deviation from official mechanics and its reason. Silent invention, simplification, and approximation are prohibited.
- Keep official mechanics intact when addressing trainer AI and game balance. Improve trainer decisions, team composition, or encounter design within the ruleset.
- For pacing and battle balance tests, the player's starter or its evolution must be the highest-level party member or tied for highest at the first turn of each target battle. Record the starter's level and the party maximum at that turn. Use normal gameplay to reach parity and record any additional training. Tests of an unprepared party can provide diagnostic evidence alongside the parity results.
- Include these standards in future subagent briefs for mechanics-related work. Verify compliance when integrating delegated changes.

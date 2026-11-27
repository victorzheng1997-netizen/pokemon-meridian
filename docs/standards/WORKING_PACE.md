# Working pace

Moved verbatim from `AGENTS.md` on 2026-11-26. Read this when planning a batch, zoning packet or handoff.

**Working pace (agreed 2026-11-20).** Claude and Sol agreed these steps with Victor to save plan usage. They don't relax any gate below.
- **Batch zoning.** Present one zoning packet per batch, such as both side routes or a whole slice, for Victor to approve once. Each packet gives the entrances, unlock conditions, rewards, and every change to existing walkable cells, because those drive wiring and save migration.
- **Asset check before approval (Victor, 2026-11-27).** Before a zoning packet goes to Victor, Neon checks every landmark, mechanism and set piece in it against native tilesets and sprites as a routine research job. That covers whether the piece exists, which tileset pairs carry it, and whether its top, edges or states are drawn. The packet then shows only what can be built, or says plainly what it substitutes. Hush Trench's tower, jetty and valve wheel each changed at build time because this check came after approval.
- **Smallest re-run (Victor, 2026-11-27).** After a fix, re-run from the nearest earned checkpoint before the change and continue through any untested legs. A New Game re-run happens only when the change affects everything from the start.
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

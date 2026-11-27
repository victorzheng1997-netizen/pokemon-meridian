# Neon, the QA runner

Moved verbatim from `AGENTS.md` on 2026-11-26. Read this before proposing, briefing or reviewing a Neon job.

**Neon, the QA runner (approved 2026-11-20).** Gemini 4 Neon (`antigravity` / `gemini-4-neon`) helps Claude and Sol with routine checks. The first job, a regression walk of Reedwater Loop, passed in `.local/qa/neon-pilot-rw/`.
- **Starting a job.** Victor approves each Neon job before it starts. Propose the job, the ROM, and the expected results. Once Victor approves, launch it as a new top-level thread titled "Neon: <job>", with `thought_level` set to `high`.
- **Neon runs:** D-pad walk regressions, validator, assembly scan and legality runs, disposable fixtures, old-save migration matrices, and approved pacing runs from earned saves. Neon also gives a second opinion on a map when Claude or Sol asks.
- **Neon's limits.** Neon owns no project files and doesn't commit. It never builds in or prepares the shared `.local/engine`. It writes only to its own `.local/qa/neon-<pass>/` folder, and it reports failures and doesn't fix them.
- **Sandbox builds (Victor, 2026-11-26).** To test its own drafts, Neon may clone the engine into its pass folder (`cp -Rc .local/engine .local/qa/neon-<pass>/engine`), apply its draft there and build, render and validate. A sandbox ROM is draft evidence only. It never counts as sign-off evidence, and sign-off always uses a shared-engine build. Delete the sandbox engine once the pass is recorded.
- **Owners keep their decisions.** Sol keeps migration design, expected outcomes, balance, IDs and flags, validator logic, and mechanics sign-off. Claude keeps every map score and all composition.
- **Drafting (approved 2026-11-20): Neon drafts, the owner installs.** Neon can also draft development work in its own folder. The owner reviews, edits, installs, and commits the result.
  - **Good fits:** small interior layouts from native Emerald references, native-assembly research, simple sign and ambient-NPC lines from an exact brief, targeted trainer-team alternatives with legality evidence, tracker drafts from committed evidence, and pre-wiring checks on layout handoffs.
  - **Expanded drafting (Victor, 2026-11-26):**
    - **Outdoor edge closures:** rock and reef lines and river-mouth banks, copied exactly from native Emerald assemblies, at edges where Claude has already made the close-or-open call. Claude installs them and scores the map.
    - **Encounter tables:** Surf and rod tables built from the roster plan, using Sol's rules for species, levels, rod tiers and access stage. Each row cites its evidence. Sol validates and installs. Start with one pilot.
  - **Owner only:** story dialogue, balance and pacing calls, save behavior, IDs and flags, patch and validator edits, freeform outdoor composition, and every final sign-off.
  - **Keep jobs small:** each is one bounded deliverable against a named revision, with its assumptions and evidence stated. Two drafts never target the same file at once.
  - **Standing approval (2026-11-20):** inside a slice Victor has approved, routine jobs need no separate approval: interior drafts, native-assembly research, tracker drafts, pre-wiring checks, QA re-walks on a named ROM, and (from 2026-11-26) edge-closure drafts, encounter-table drafts, and multi-leg pacing and campaign runs. The sender tells Victor what was sent. Anything else still needs his approval first.
- **Brief.** Each brief gives the ROM and ELF with the ROM hash, the source revision for static checks, the old ROM for migration work, and the checkpoints, expected results, and evidence paths. Run the walkers with `.local/venv/bin/python3`, because the system Python lacks Pillow.
- **Report.** Neon reports to the owner of the area. The report gives the commands, the hashes, each pass or fail, the mismatches, and any skipped cases. The owner checks the evidence before relying on it.

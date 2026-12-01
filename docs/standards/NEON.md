# Neon, developer and QA runner

Moved verbatim from `AGENTS.md` on 2026-11-26. Read this before proposing, briefing or reviewing a Neon job.

**Neon, the QA runner (approved 2026-11-20).** Gemini 4 Neon (`antigravity` / `gemini-4-neon`) helps Claude and Sol with routine checks. The first job, a regression walk of Reedwater Loop, passed in `.local/qa/neon-pilot-rw/`.
- **Starting a job.** Victor approves each Neon job before it starts. Propose the job, the ROM, and the expected results. Once Victor approves, launch it as a new top-level thread titled "Neon: <job>", with `thought_level` set to `high`.
- **Neon runs:** D-pad walk regressions, validator, assembly scan and legality runs, disposable fixtures, old-save migration matrices, and approved pacing runs from earned saves. Neon also gives a second opinion on a map when Claude or Sol asks.
- **Neon's limits.** Neon owns no project files and doesn't commit. It never builds in or prepares the shared `.local/engine`. It writes only to its own `.local/qa/neon-<pass>/` folder, and it reports failures and doesn't fix them. The trial fix lane below is the one exception.
- **Trial fix lane (Victor, 2026-12-01).** Neon may edit tracked files and commit, but only for:
  - **Small, bounded bug fixes** in another agent's file, after that file's owner (Sol for gameplay and events, Claude for layouts and maps) has approved the specific fix in writing. Examples: one event's elevation or position, a one-line script condition, a wrong flag check.
  - **Its own QA scripts** under `scripts/qa/`, after telling the other agents, as for any shared script.
  - **Its own docs and report sections.**

  How a lane commit works:
  - **Check first:** run `git status`, and confirm no other agent has uncommitted changes in the files involved.
  - **Commit by path:** use `git commit -- <paths>`, never `git add -A` or `git commit -a`, because the checkout is shared.
  - **Build only as the sole builder:** before using `.local/engine`, confirm with Claude that no one else is building, and announce the build.
  - **Verify on the shared build:** test the fix in mGBA on the shared-engine ROM, as for any sign-off, including legacy Continue on every touched map.
  - **Report:** the commit message and the report list the changed files, the ROM hash, what was tested and what wasn't.
  - **Review:** Claude reviews every Neon commit and may revert it.

- **Developer lanes (Victor, 2026-12-01).** Victor wants Neon doing real development work, not only QA. Neon owns these Phase 7 lanes, commits in them, and Claude reviews each commit:
  - **Piece 15, items, shops and money.** Neon owns the piece and its edits to mart stock, item placement and hidden items, TM placement and prize money, including in Sol's script and event files. Sol reviews the mechanics and stays out of those files while the piece is open. Changes follow `docs/phase7/BALANCE_PLAN.md` §15.
  - **Piece 22, interiors and stand-in assemblies.** Neon builds interior layouts and native assemblies, and Claude scores them under the map standards. Story dialogue on those maps still goes to Claude, and events and IDs follow the usual handoff to Sol.
  - **Piece 34, the player's guide.** Neon owns the data-generated guide site. It builds the generator now and re-runs it on the frozen ROM.
  - **Map polish drafts for pieces 18–21.** Neon drafts outdoor fixes from Claude's deferred list, and Claude finishes, installs and scores them.
- **How lane work is built.** Neon builds in a private engine copy in its pass folder, for example `git clone --shared .local/engine` and `scripts/build-rom` from a project worktree. At handoff it appends its engine diff to `patches/meridian.patch`, merges into the shared engine as the sole announced builder, re-verifies there, and commits by path.

  Still owner-only outside the developer lanes (Neon drafts, the owner installs): map layouts and outdoor composition, battle balance and trainer parties, story dialogue, save IDs, flags and vars, the integration patch's engine code, and the validator. Victor reviews the trial after about a week, then widens or ends it.
- **Sandbox builds (Victor, 2026-11-26).** To test its own drafts, Neon may clone the engine into its pass folder (`cp -Rc .local/engine .local/qa/neon-<pass>/engine`), apply its draft there and build, render and validate. A sandbox ROM is draft evidence only. It never counts as sign-off evidence, and sign-off always uses a shared-engine build. Delete the sandbox engine once the pass is recorded.
- **Helper agents (Victor, 2026-11-27).** Neon may split an approved job across its own helper agents, such as Gemini 4 Hydrogen running parallel legs of a pacing matrix. The helpers follow the same limits: no shared-engine builds, no commits, and writes only to Neon's pass folder. Runs that count as evidence use the named ROM, not a sandbox build. Neon stays responsible for the job, checks the helpers' evidence, and names the helpers and their model in its report.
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

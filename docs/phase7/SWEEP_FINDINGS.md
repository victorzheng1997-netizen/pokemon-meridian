# Release sweep findings

The merged list from the [release sweep](SWEEP_PLAN.md). Each finding has a severity (S1 blocker to S4 polish), an owner, a status and the fix commit.

## Claude's early bug pass (2026-12-06)

Vic asked for a bug sweep before the full three-model sweep. Claude ran it alone on **FB40** (ROM `6a39a1ff`, source `fd569eac`). It covers the parts that don't need Neon's bots or a playthrough: the automatic checks, the script and data audit, and the event geometry. The three-model sweep still runs later as planned.

**What ran, and the result:**

| Check | Result |
| --- | --- |
| `check-text.py` | 4,405 records, 0 hard errors |
| `check-trainer-legality.py` | 0 problems |
| `validate-content.py` | pass, 177 maps |
| `save_lock.py check` | pass |
| `check-links.py` | 0 broken |
| `check-softlocks.py --escape` | pass, every Gym and directed exit |
| Event geometry, every Meridian map: people, signs, hidden items, item balls and triggers against height, collision and reachability from every warp, connection, scripted warp and Fly spot | 0 real problems. 26 flags, all scripted gates (Copperhold Gym relays, Relay HQ doors, Windbreak Gallery circuits) or legendary step triggers, already proved in play |
| Fly spots (18) and heal spots (14) | all land on a free, walkable cell |
| Trainers facing a wall | none |
| Gifts with a full Bag, party or PC | every gift checks the result |
| Static encounters: caught, fainted and fled | every one handled |
| Story flags read but never set | none. Every flag on the list is set by a trainer win, an item pickup, Fly or a legacy-save migration |
| Item balls and hidden items sharing a flag | none by mistake. The three Lab starters and the two Copperline clues share one on purpose |
| Shop prices | one item at ₽0 (C-001) |
| Key items given twice | one (C-001) |

The audit scripts are in `.local/qa/sweep/claude/` (`geo.py`, `scripts_audit.py`). They move to `scripts/qa/` in sweep step 0, after Sol is told.

| ID | Map | Severity | What's wrong | Owner | Status |
| --- | --- | --- | --- | --- | --- |
| C-001 | MeridianSleetfoldClinic, MeridianBellmouthGym | S3 | The Escape Rope is a reusable key item in this engine, and the Saltwick nurse gives one. Sleetfold Clinic sold it for ₽0, and a Bellmouth Gym item ball held a second one. | Claude (small fix in Sol's files, Vic's "just fix obvious" rule) | Fixed in FB41: Sleetfold sells a Max Repel instead, and the Gym ball holds a Super Repel. Flag and script names kept for save stability. |
| C-002 | MeridianCopperline | S4 | The feather and torn-net clues before the Wingull rescue live in temporary state, so leaving the route before bracing the winch resets them. Re-reading both clues is all it takes, so it's no softlock. It's the same pattern Vic hit at Relay HQ. | Sol | Logged for Vic. Vic is past it on his run. |

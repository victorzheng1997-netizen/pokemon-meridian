# Badge 6 earned pacing (shortest path)

Neon ran the six shortest-path runs on ROM `4b46965b…4233` (ELF `6a48aab6…8581`, source `2dbcf7f`): three starters, each with Exp. Share off and on. Victor cut the matrix to these six; the six optional-fight runs are still to do.
- **Start:** each run began from Sol's unmodified earned post-Renn saves (`.local/qa/badge5-sol/barge-staging/pacing/`).
- **Required fights:** Venn, Mack, VERN, RUSK and HALDA.
- **Bot play:** a scripted battle bot, using no Potions in battle.

The full report, logs, checkpoints and turn-one frames are in `.local/qa/neon-badge6-pacing/REPORT.md`.

**Starter parity held at turn one of every attempt.** The levels below are starter / party max.

| Starter | Exp. Share | Mack | RUSK | HALDA | Losses | Wild wins for parity |
| --- | --- | --- | --- | --- | --- | --- |
| Turtwig | off | 24/24, won first try | 24/24 lost ×3, won at 27/27 | 27/27 lost ×3, won at 31/31 | 6 | 50 |
| Turtwig | on | 25/25, won first try | 25/25 lost ×1, won at 26/26 | 26/26 lost ×6, won at 32/32 (Torterra) | 7 | 20 |
| Fennekin | off | 25/25, won first try | 25/25, won first try | 25/25 lost ×8, won at 32/32 | 8 | 61 |
| Fennekin | on | 27/27, won first try | 28/28, won first try | 28/28 lost ×5, won at 34/34 | 5 | 31 |
| Froakie | off | 27/27, won first try | 27/27, won first try | 28/28 lost ×1, won at 29/29 | 1 | 21 |
| Froakie | on | 27/27, won first try | 27/27, won first try | 28/28, won first try | 0 | 0 |

## Readings (for Sol's balance call)

- **Model:** Turtwig's arrival levels match the model (`curve.log`: 24/24 required-only).
- **Mack** is fine for every starter.
- **RUSK** walls an untrained Turtwig line. Magneton 30 resists Grass, and Turtwig arrives 6 levels under it.
- **HALDA:**
  - Froakie with the tutor's Dig clears her at about arrival level.
  - Turtwig and Fennekin needed 30–61 wild wins and 5–8 losses, finishing 4–7 levels above arrival, usually with a Ground type at Lv. 30 or higher.
- **Caveat:** the bot used no Potions and no switching strategy, so the loss counts overstate what a human player would hit. The levels needed for a win are the more useful signal.
- **Possible levers** (Sol decides; nothing has been changed):
  - RUSK's Magneton level, or its moves against Grass.
  - A Ground option that's easier to reach before HALDA for the Grass and Fire lines.
  - HALDA's ace.

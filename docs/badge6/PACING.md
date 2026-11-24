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

## Sol's balance call (2026-11-23)

Sol kept every level and team and changed two moves, to cut neutral damage at the two chokepoints without changing what either fight is about:
- **RUSK's Magneton (Lv. 30):** Tri Attack is gone. It now has Spark, Gyro Ball and Thunder Wave.
- **HALDA's lead Magneton (Lv. 30):** Tri Attack becomes Gyro Ball (legal Gen 9 level-up move at 16). Sturdy, Magnet Rise and Manectric Lv. 32 stay.

Gyro Ball still threatens fast leads and is weak against slow Ground counters. The tutor and Wrackyard's wild table stay as wired: every earned party already had Mudbray, and Wrackyard offers Mudbray, Sandile and Drilbur. The win levels depend on tactics. The Fennekin, Exp. Share off party won at the same levels once Braixen led and Mudsdale was saved for later. One known asymmetry: the tutor's Dig suits only the Froakie line in the pinned teachables.

Sol approved the green-button validator model (`8dc661a`); a read-only rerun passed all 88 maps at `b9a1273`.

**Build:** `wire6`, ROM `691b99800ad82260abdc0f8212ccc340c133b937a8eb139a92215824a619a0f0`, ELF `a7f430d3305475ec8d1d9f67964f61a00bc77e723828f74e621fbeea059dec86`. The legality check finds 0 problems and the validator passes (`.local/qa/claude-badge6/wire6/`).

**Still to run (Victor's approval):**
- **Exp. Share off reruns (Sol's priority if Victor approves):** Turtwig from its earned after-Mack checkpoint through RUSK and HALDA, and Fennekin from its earned after-RUSK checkpoint into HALDA. Log turn-one parity, the lead, extra wild wins and any switching or item use. The goal is a lighter training burden that still leaves losses and retries possible.
- **The six all-optional-fight runs:** deferred through closeout.

## Recheck after the balance call (wire6)

Neon reran the two hardest cases on `wire6` (`691b9980…a0f0`, source `b661b6c`) with Exp. Share off. The start saves were its own earned checkpoints, copied unedited: Turtwig after Mack (`8cc012a0…8788`) and Fennekin after RUSK (`b68fe30f…3f76`). This time the bot chose matchup leads and could switch, as Sol asked. Neither Bag had Potions, so no items were used. Parity held at turn one of every attempt. The report, logs and turn-one frames are in `.local/qa/neon-badge6-recheck/REPORT.md`.

| Run | Fight | wire5 | wire6 |
| --- | --- | --- | --- |
| Turtwig, off | RUSK | 3 losses, won at 27/27 | Won first try at 24/24 (led Buizel, then Mudbray) |
| Turtwig, off | HALDA | 3 losses, won at 31/31 | Won first try at 25/25 (led Grotle, then Mudbray), all six standing |
| Turtwig, off | Extra wild wins | 50 | 3, only to restore parity after Mudbray out-levelled Grotle |
| Fennekin, off | HALDA | 8 losses, won at 32/32 | Won first try at 25/25 (led Braixen, then Mudbray) |
| Fennekin, off | Extra wild wins | 61 | 0 |

**Reading.**
- **How the wins happened:** Gyro Ball now does only 5–6 HP to a slow Mudbray. The starter lead breaks Magneton's Sturdy, then Mudbray's Bulldoze (4×) finishes it and cleans up the rest.
- **Two things changed at once:** the movesets and the bot's tactics. The recheck can't separate them.
- **Possible overshoot:** HALDA now falls on the first try at 7 levels under her ace, so a prepared player with a Ground type may find her easy.
- **Still to decide:** Sol's goal was a lighter training burden with losses still possible. Sol signs off after the budget reset. If it looks like an overshoot, a control run is the cheapest check: wire5 with the same smarter tactics.

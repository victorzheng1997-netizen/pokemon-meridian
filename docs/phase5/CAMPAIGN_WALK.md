# Phase 5 campaign walk

**Status:** plan by Claude, 2026-11-28, for Victor's approval. This is the last Phase 5 piece. One earned playthrough to the Hall of Fame closes it, and so do the three items [folded into it](GYM_CURVE_PIECE_2.md#pacing-close-out-decision-victor-2026-11-28): Finn and Petra balance, the Badge 8 pacing runs, and route and wild re-pacing. It also closes the Phase 4 acceptance walk to the Victory Road approach ([ROADMAP](../ROADMAP.md#acceptance-checks-for-each-stretch)).

## 1. Shape

| | |
| --- | --- |
| **Runner** | Neon, in its current thread. Victor approves the job once, and the legs below run inside it. |
| **Line** | **Fennekin, Exp. Share off.** It's one line, not the six-run matrix. |
| **Start** | Sol's earned pre-Renn save (`.local/qa/sol-hand-followup/current/fennekin-off/saves/pre-renn.sav`, sha `cb7e3da6…`): four badges, earned under fair play. Fennekin lost Renn's first attempt in the paused close-out, so the walk opens on a real test. |
| **ROM** | Sol's next build, with Rayquaza's post-Hall of Fame level 70 and the text edits already on `main`. Neon's sandbox builds aren't evidence. |
| **Rules** | [FAIR_PLAYER.md](FAIR_PLAYER.md) in full: natural routes through grass, the catch rule, Mart top-ups before each Leader, and the post-hit heal rule. |

**Why Fennekin, Share off.** It's the furthest earned save, so nothing is replayed. Share off is the case Sol's League estimate models (§11 of the [League packet](LEAGUE_ZONING.md#11-balance-pass-victors-option-3-2026-11-28)), and it's the hardest case for levels.

## 2. Keeping the cost down

The close-out was paused because hand-playing every turn cost 10–15 minutes per Gym cycle per line. This walk is one line, and only the target battles are hand-played:
- **Hand-played, turn by turn:**
  - Renn, Halda, Corwin and Petra;
  - Finn at Crown and at the summit;
  - Vane;
  - Rayquaza (a catch attempt with the earned bag);
  - the four Elite Four members and Iona.

  That's 13 target battles.
- **Driver-played:** route trainers, Gym juniors and wild battles. The driver picks attacks by expected damage and uses the post-hit heal rule (no HP thresholds, which would make the run diagnostic). It hands over to manual play if the starter faints or the party is down to its last Pokémon.
- **Small evidence:** a turn-one frame for each target battle, a frame at each stop, and failing frames. Logs go to files, and the reports quote only the tails.

## 3. Legs

Each leg ends with a native Save, a Continue, a walk back to the previous clinic and a heal there, and a five-line leg report to me. The next leg starts without waiting for a reply unless a stop rule fires.

| Leg | From → to | Target battles | Also checked on the way |
| --- | --- | --- | --- |
| 1 | pre-Renn → Badge 5 | Renn | Bellmouth office and Foghorn re-paced trainers and wilds |
| 2 | → Badge 6 | Halda | Wrackyard and relay HQ |
| 3 | → Badge 7 | Corwin | Copperline climb |
| 4 | → Badge 8 + Crown | Petra, Finn at Crown | Badge 8 pacing; Finn and Petra balance |
| 5 | → transmitter off | Vane | Surf unlock, Lapras, Surf and rod tables on the path, Hush Trench, the Gauge Station |
| 6 | → League gate | Rayquaza, Finn at the summit | Victory Strait, the four Victory Road maps, the guard check |
| 7 | → Hall of Fame | Mira, Anvil, Sable, Liss, Iona | the lobby clinic and shop, the Hall of Fame, the credits, post-Hall of Fame Continue |

**Rayquaza and parity.** If the catch succeeds and Rayquaza would sit above the starter at the next target, it's benched through the PC (FAIR_PLAYER's bench rule) and logged. A KO or flee is fine too: the League never depends on it.

## 4. What every target logs

- Each party member's level at turn one, and whether the starter is highest or tied.
- First attempt and retries kept apart, with the bag before and after, whiteouts, and Mart visits.
- The starter's level against Sol's projection: Lv. 48–51 at the summit, 48–52 at the lobby, 51–55 entering Iona.

## 5. Stop rules (tuning only if the walk stalls)

- **Two fair-play losses at the same target**, or a parity break at turn one that benching can't fix: Neon stops and reports.
- Sol proposes the smallest lever, in [the agreed order](GYM_CURVE_PIECE_2.md#head-dev-call-on-tilda-and-orrin-claude-2026-11-27): the opponent's lead first, then its ace, then required EXP. I approve it, Sol builds, and Neon resumes from the save before that target, on the new ROM.
- A map, warp or script fault: Neon stops and reports to the owner (me for layouts, Sol for events), and resumes after the fix.

## 6. Closing

When leg 7 passes, I write the result into `MAP_AUDIT.md`: the ROM, the line, every target's levels, and the untested branches. Then Phase 5 is 27/27.

**Known untested branches (recorded, not run):**
- Turtwig and Froakie past Badge 3–4. The paused close-out left Turtwig at Tilda and Froakie at Orrin.
- Exp. Share on.
- The other starters through the League.

Those stay with the Phase 7 full-game pass unless the walk turns up a curve problem.

## 7. Automated target battles (Victor, 2026-11-28)

Victor approved a cheaper way to play the target battles. It applies to every target, including Renn on lever 1. No target is hand-played any more (Victor, 2026-11-28: an agent hand-testing everything doesn't make sense).

- **A script plays the player's side.** Neon's scripted fair-player driver plays every target battle with no agent reasoning per turn. It picks moves by expected damage, switches, and replaces a fainted Pokémon with its best matchup. It also follows the post-hit heal rule with the earned bag. The engine's `B_FLAG_AI_VS_AI_BATTLE` was tried first and dropped, because in that mode the engine skips EXP and asserts on a forced switch (Sol, `.local/qa/sol-ai-vs-ai/HOWTO.md`). Its flag reservation `0x2A4` is harmless and stays unset.
- **Many runs instead of one.** For each target, Neon runs the battle headless in mGBA from the pre-battle save. That's 20 runs, each seeded by a different recorded frame delay, and Neon logs only the summary: wins, turns, and turn-one levels and parity.
- **Pass rule (Victor, 2026-11-28).** Each target is tested at set levels, not earned ones. Rare Candies raise the whole party by the same amount.
  1. Run one batch with the starter at the **ace's level + 2**, which is the Emerald guide level. **≥ 6/20** wins passes.
  2. If it fails, run one batch at the **ace's level + 4**, and also raise every teammate to at least the **ace's level**, as a player who grinds the whole team would. **≥ 6/20** passes. (Added 2026-11-29 after Vane: under Share off the starter arrives above ace + 2 while its teammates trail 7–17 levels behind, so leveling the starter alone tested nothing.)
  3. If both fail, it's a stall under §5: Sol makes a balance change, I approve it, and both batches re-run.

  The walk continues from a winning run. Sol's guide-level EXP budget pass makes sure normal play actually reaches ace + 2 by each target.
- **Restock before every target (2026-11-29).** Before every target batch, not only Gym Leaders, the party heals at the nearest clinic and tops up at the nearest Mart reachable with earned progress. That covers the strongest HP medicine to five and Revives to two, with earned money. A player rests and restocks before a boss.
- **League kit (2026-11-29).** The Elite Four and Iona are a locked run of five battles. Before the Lobby door, the bag holds what players typically bring (Victor: "most people stock up"): **30 Hyper Potions, 15 Revives, 5 Full Restores and 5 Full Heals**, added directly. Items aren't the check here. Whether normal play earns the money for such a stock is a separate economy check, owned by Sol. Between seats, heal from the bag on the field menu as a player would, reviving and then topping up anyone below half HP. Continue from the winning run with the most total HP left, not the first win.
- **Everything else stays the same.** The route battles stay on the scripted driver. The legs, the Save and Continue at each stop, the logs, and the §5 levers and resume all work as before. Neon's role is to run the scripts, look only at failing frames, and write the reports.

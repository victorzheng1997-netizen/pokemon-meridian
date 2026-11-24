# Badge 7 earned pacing (shortest path)

Neon ran six earned runs on ROM `wire6` (`7efcc852…43e6`, ELF `24ac6ccc…6bccf`, source `5d82c0a`), for three starters with Exp. Share off and on. The full report, logs, checkpoints and 26 turn-one frames are in `.local/qa/neon-badge7-pacing/REPORT.md`.

- **Starts:** every save was earned and copied without edits.
  - **Turtwig off and Fennekin off:** the after-Halda saves from the Badge 6 recheck.
  - **The other four:** each replayed VERN, RUSK and HALDA on this ROM from its after-Mack save, because their old after-Halda saves came from the pre-change balance.
- **Required fights:** Lis and Corwin. No optional trainers were fought.
- **Rules:**
  - The bot chose leads by matchup and could switch.
  - No items were used, because none of the Bags had Potions.
  - Starter parity held at turn one of all 26 attempts.

Levels are starter / party max.

| Run | Badge 6 replay | Lis | Corwin arrival | Corwin result | Copperline wild wins |
| --- | --- | --- | --- | --- | --- |
| Turtwig, off | from recheck | 27/27, first try | 28/28 | lost 2, won at 31/31 | 30 (6 for parity, 24 for retries) |
| Turtwig, on | RUSK 25/25, HALDA 26/26, first try | 27/27, first try | 27/27 | lost 1, won at 28/28 | 1 |
| Fennekin, off | from recheck | 28/28, first try | 28/28 | lost 2, won at 30/30 | 24 (7 / 17) |
| Fennekin, on | RUSK 28/28, HALDA 28/28, first try | 31/31, first try | 32/32 | won first try | 11 (all parity) |
| Froakie, off | RUSK 27/27, HALDA 28/28, first try | 28/28, first try | 28/28 | lost 1, won at 29/29 | 8 |
| Froakie, on | RUSK 27/27, HALDA 28/28, first try | 29/29, first try | 29/29 | won first try | 0 |

## Readings (for Sol's balance call)

- **Curve model:** it projects 25/26 at Corwin on required fights only. The earned zero-wild arrivals came in at 27–29, carrying extra levels from Badges 5 and 6.
- **Parity training:** three runs needed 6–11 wild wins only to restore parity after Mudbray or Mudsdale out-levelled the starter.
- **Lis:** won on the first try in all six runs.
- **Corwin** (Pelipper 34, Corvisquire 35, Staraptor 37):
  - Intimidate Staraptor is the real gate.
  - With Exp. Share on, runs won at 28–29 with 0–1 retry wins.
  - With it off, they won on the second or third try at 29–31, needing 8–24 retry wins. That's close to the curve's "3 Pokémon, 8 wild wins" line (31/31/32).
  - An unevolved Lv. 25 Electrike gets knocked out by Pelipper, while a Lv. 26+ Manectric knocks Pelipper out in one hit.
- **Badge 6 cross-check:** all four replays beat RUSK and HALDA on the first try with no extra training. That adds weight to the possible HALDA overshoot noted in [Badge 6 pacing](../badge6/PACING.md#recheck-after-the-balance-call-wire6).
- **Starters at Corwin:** they look even. Every starter wins by 31 with Exp. Share off.

Nothing has been changed. Sol owns the balance sign-off.

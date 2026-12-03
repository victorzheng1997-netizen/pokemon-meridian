# Scripted campaign walks for Phase 7 piece 29

The three Exp. Share-on walks started at New Game on ROM SHA-1 `0be502832e05857adc845777a48ccc080df6906c` (checkout `f91475d4`). Piece 29 remains open at the Fennekin League stall. The exact ROM and ELF SHA-256, all new-game and inherited source saves, and per-target, per-checkpoint evidence are in [the local ledger](../../.local/qa/sol-p29/EVIDENCE.md).

## Earned chains

| Starter | Campaign | Postgame |
| --- | --- | --- |
| Turtwig | All eight badges, Finn at Crown Landing, Vane, Finn at the League Gate, the Elite Four and Iona. Hall of Fame and both Continues at 8:52:13. | Cleared the survey, the remnant, the Gull's Rest nightmares, Farwater and the rig. Caught Kyogre and Groudon in Chapter 6 and repeated Continue after each. The final save records both catches at 10:20:56. |
| Fennekin | All eight badges and the route to the League. Won Mira and stopped at Anvil. A replay took the two Everstones through the party menu and evolved the starter into Delphox and Roggenrola into Boldore through earned EXP. The replay won Mira and stopped at Anvil again. | Separate current-ROM postgame walk from the Piece 16 Hall of Fame save. |
| Froakie | All eight badges, Finn at Crown Landing, Vane, Finn at the League Gate, the Elite Four and Iona. Hall of Fame and both Continues at 8:37:04. | Cleared the survey, the remnant, the Gull's Rest nightmares, Farwater and the rig. Caught Kyogre and Groudon in Chapter 6 and repeated Continue after each. The final save records both catches at 9:58:15. |

Both fresh Champion chains entered the Gauntlet Tower lobby and each Regi's inner chamber on native branches from their earned checkpoints. All six Regi fights ended in knockouts and passed both Continues. Rayquaza was attempted at Lv. 49 on side branches of each earned Victory Road save. All three escaped and both Continues preserved the approach party and position.

## Badge clocks

Each badge cell is the in-game clock immediately before the native Save. Both Continue attempts preserved map, coordinates, badge flags and party species, levels and HP at all 24 badge stops. These clocks include scripted menu waits and earned recovery. Human playtime remains unmeasured.

| Starter | Shoal | Reed | Kiln | Signal | Dock | Copper | Summit | Glacier |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Turtwig | 0:40:05 | 1:20:02 | 2:08:05 | 2:47:19 | 3:29:13 | 4:03:15 | 4:38:06 | 5:48:15 |
| Fennekin | 0:41:56 | 1:16:47 | 2:00:59 | 3:02:23 | 3:54:32 | 4:49:10 | 5:31:00 | 6:32:40 |
| Froakie | 0:39:26 | 1:09:03 | 1:33:03 | 2:07:53 | 2:58:16 | 3:43:19 | 4:23:42 | 5:34:01 |

## Coverage and caveats

- Current-build seeded runs use 20 distinct RNG states and the guide's six-win threshold. The party used its earned level when already above a band's cap. Candy-assisted continuations log every level-up. The [Piece 16 matrix](../../.local/qa/sol-p16/MATRIX.md) and [postgame probes](../../.local/qa/sol-p16/POSTGAME.md) give the prior candidate's rates and exact parity levels. Some current legs have one native target win and retain the earlier candidate as their pacing comparison. Chapter 6 capture retries used separate delays from the native approach and carried the accepted result forward.
- The League runs bought supplies with earned money. Froakie entered with ₽76 after topping its Hyper Potions from four to eight. Turtwig entered with ₽44, 30 Hyper Potions, six Revives, one Full Restore and four Full Heals. The approved direct-grant kit is covered by the earlier matrix. These walks preserved earned inventories.
- The route driver skips optional doubles and needed current coordinates for Reedbud's Gym, Cinder's signs, and Coldrun's doors. The Cinder shutters passed with an in-place turn. Entering Regice and saving directly on its return warp caused Continue to move one tile inland. Both ordinary Continue attempts preserved the interior checkpoint at `(8,27)`.
- The initial Fennekin route reached Anvil at Lv. 61/61 and won 2/20 at ace +2 and 1/20 at ace +4. The evolved replay reached at Lv. 61/61 and won 0/20 and 1/20. Delphox had 44/180 HP, Pelipper 21/158, Boldore 84/169 and Hariyama was fainted. Both replay bands started without HP medicine or Revives after Mira. The ace +4 band raised Manectric and Lapras to Lv. 53. Both League entries bought two Hyper Potions and entered with one Revive and ₽0. Fennekin held nothing at Lv. 5 and held an Everstone by Gemma at Lv. 13. These results combine battle difficulty with an exhausted carryover kit. The §5 stop applies before any trainer tuning. [Initial checkpoint and seeds](../../.local/qa/sol-p29/fennekin-anvil-everstones/) · [Evolved replay](../../.local/qa/sol-p29/logs/Fennekin-evolution-replay.log)
- Inherited Hall of Fame saves from Piece 16 support separate current-ROM postgame checks. All three reached the Gauntlet Tower lobby, reported all eight gauges, cleared the remnant, entered all three Regi chambers, resolved both nightmare encounters, crossed to Farwater, won the rig tag battle and unlocked Chapter 6. The inherited saves already carried `0x2A8/0x2A9` at Hall of Fame. The fresh Turtwig and Froakie saves reached Chapter 6 with both bits clear and set them through native catches.

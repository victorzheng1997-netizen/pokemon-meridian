# Scripted campaign walks for Phase 7 piece 29

Piece 29 closed after the evolved Fennekin party cleared the League with the standard §7 kit. The three Exp. Share-on walks started at New Game on ROM SHA-1 `0be502832e05857adc845777a48ccc080df6906c` (checkout `f91475d4`). The ROM SHA-256 is `59a2e141e6761a77d50ab828d588c1ad9ba81a4bd378b6c294f467674868dac3`. The ELF hash, source saves and checkpoint records are in [the local ledger](../../.local/qa/sol-p29/EVIDENCE.md).

## Earned chains

| Starter | Campaign | Postgame |
| --- | --- | --- |
| Turtwig | All eight badges, Finn at Crown Landing, Vane, Finn at the League Gate, the Elite Four and Iona. Hall of Fame and both Continues at 8:52:13. | Cleared the survey, the remnant, the Gull's Rest nightmares, Farwater and the rig. Caught Kyogre and Groudon in Chapter 6 and repeated Continue after each. The final save records both catches at 10:20:56. |
| Fennekin | All eight badges and the route to the League. The earned kit ran out after Mira. The evolved party resumed from pre-Mira with the §7 kit, cleared all five League battles and passed Save and both Continues after the Hall of Fame. The save clock was 10:27:35. | Separate current-ROM postgame walk from the Piece 16 Hall of Fame save. |
| Froakie | All eight badges, Finn at Crown Landing, Vane, Finn at the League Gate, the Elite Four and Iona. Hall of Fame and both Continues at 8:37:04. | Cleared the survey, the remnant, the Gull's Rest nightmares, Farwater and the rig. Caught Kyogre and Groudon in Chapter 6 and repeated Continue after each. The final save records both catches at 9:58:15. |

Both fresh Champion chains entered the Gauntlet Tower lobby and each Regi's inner chamber on native branches from their earned checkpoints. All six Regi fights ended in knockouts and passed both Continues. Rayquaza was attempted at Lv. 49 on side branches of each earned Victory Road save. All three escaped and both Continues preserved the approach party and position.

## Badge clocks

Each badge cell is the in-game clock immediately before the native Save. Both Continue attempts preserved map, coordinates, badge flags and party species, levels and HP at all 24 badge stops. These clocks include scripted menu waits and earned recovery. Human playtime remains unmeasured.

| Starter | Shoal | Reed | Kiln | Signal | Dock | Copper | Summit | Glacier |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Turtwig | 0:40:05 | 1:20:02 | 2:08:05 | 2:47:19 | 3:29:13 | 4:03:15 | 4:38:06 | 5:48:15 |
| Fennekin | 0:41:56 | 1:16:47 | 2:00:59 | 3:02:23 | 3:54:32 | 4:49:10 | 5:31:00 | 6:32:40 |
| Froakie | 0:39:26 | 1:09:03 | 1:33:03 | 2:07:53 | 2:58:16 | 3:43:19 | 4:23:42 | 5:34:01 |

## Fennekin League retest

The retest resumed the evolved party's earned pre-Mira save with the [§7 kit](../phase5/CAMPAIGN_WALK.md#7-automated-target-battles-victor-2026-11-28) granted once on entry. The driver carried the highest-HP win forward at each seat and healed from the same bag of 30 Hyper Potions, 15 Revives, five Full Restores and five Full Heals. All five targets met the six-win threshold over 20 distinct seeds apiece in the ace +2 band. Delphox entered above the level floor and was the highest-level party member at turn one in every trial. [League controller log](../../.local/qa/sol-p29/logs/Fennekin-controlled-league-resume.log)

| Target | Wins in ace +2 | Delphox / party max at turn one |
| --- | ---: | ---: |
| Mira | 20/20 | 61 / 61 |
| Anvil | 14/20 | 61 / 61 |
| Sable | 20/20 | 62 / 62 |
| Liss | 20/20 | 63 / 63 |
| Iona | 16/20 | 64 / 64 |

The evolved party's earned attempt opened Anvil with Delphox at 44/180 HP, Hariyama fainted and the HP medicine and Revives spent. It won 0/20 in ace +2 and 1/20 in ace +4. In the controlled retest Delphox entered Anvil at full HP, all six party members were standing, and the bag still held 29 Hyper Potions. [Earned attempt](../../.local/qa/sol-p29/logs/Fennekin-evolution-replay.log)

The original starter began with an empty held slot. The saved party and engine code trace Fennekin's Everstone to Magician hitting the wild Roggenrola in Tide Caves. The catch restored Roggenrola's native held item. The driver later took both stones through the party menu, and both Pokémon evolved through earned EXP. [Everstone evidence](../../.local/qa/sol-p29/EVIDENCE.md#piece-30-economy-watch)

## Piece 30 economy watch

- **Fennekin** carried eight whiteouts into the earned League entry, with ₽34,716 in reconstructed losses. Badge wallets from Shoal through Glacier were ₽5,752, ₽5,756, ₽5,396, ₽7,680, ₽14,576, ₽24,408, ₽25,244 and ₽55,988. The League wallet went from ₽3,400 to ₽0 after stocking.
- **Turtwig** carried four whiteouts into the earned League entry, with ₽7,368 in reconstructed losses. Badge wallets were ₽5,752, ₽7,156, ₽8,388, ₽16,544, ₽23,440, ₽40,772, ₽41,608 and ₽77,352. The League wallet went from ₽46,344 to ₽44 after stocking. [Wallet and loss ledger](../../.local/qa/sol-p29/EVIDENCE.md#piece-30-economy-watch)

## Coverage and caveats

- Current-build seeded runs use 20 distinct RNG states and the guide's six-win threshold. The party used its earned level when already above a band's cap. Candy-assisted continuations log every level-up. The [Piece 16 matrix](../../.local/qa/sol-p16/MATRIX.md) and [postgame probes](../../.local/qa/sol-p16/POSTGAME.md) give the prior candidate's rates and exact parity levels. Some current legs have one native target win and retain the earlier candidate as their pacing comparison. Chapter 6 capture retries used separate delays from the native approach and carried the accepted result forward.
- Froakie bought supplies with earned money and entered with ₽76 after topping its Hyper Potions from four to eight. Turtwig entered with 30 Hyper Potions, six Revives, one Full Restore and four Full Heals. Fennekin's original earned entry had two Hyper Potions and one Revive.
- The route driver skips optional doubles and needed current coordinates for Reedbud's Gym, Cinder's signs, and Coldrun's doors. The Cinder shutters passed with an in-place turn. Entering Regice and saving directly on its return warp caused Continue to move one tile inland. Both ordinary Continue attempts preserved the interior checkpoint at `(8,27)`.
- The initial, unevolved Fennekin attempt at Anvil won 2/20 at ace +2 and 1/20 at ace +4. Starter parity was 61/61 in both bands. [Initial checkpoint and seeds](../../.local/qa/sol-p29/fennekin-anvil-everstones/)
- Inherited Hall of Fame saves from Piece 16 support separate current-ROM postgame checks. All three reached the Gauntlet Tower lobby, reported all eight gauges, cleared the remnant, entered all three Regi chambers, resolved both nightmare encounters, crossed to Farwater, won the rig tag battle and unlocked Chapter 6. The inherited saves already carried `0x2A8/0x2A9` at Hall of Fame. The fresh Turtwig and Froakie saves reached Chapter 6 with both bits clear and set them through native catches.

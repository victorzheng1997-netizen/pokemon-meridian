# Badge 4–8 level curve

On the baseline ROM tested in `871f09c`, a pair at Lv. 22 after Orrin that alternates knockouts, clears every optional trainer, and wins eight wild encounters per stretch reaches Renn at Lv. 23, Halda at Lv. 25, Corwin at Lv. 29, and Petra at Lv. 31–32. The gap to the ace grows from four levels at Renn to 12–13 at Petra. Even doubling the wild wins puts the pair at Lv. 34–35 against Walrein at Lv. 44. The first tuning pass is recorded below. The original budget and projections are retained as the baseline.

## Experience available before each Gym

Mara, Olin, Leda, Dax, Luce, Bram, Nila, Runa, and Skye can all be bypassed. There are no mandatory trainer battles between Gym leaders. The wild column shows EXP per win averaged over native land slots and their level ranges. The reference level is fixed for the entire row so the sources can be compared. The Gym column is earned after arrival and counts toward the following stretch.

| Gym | Ace | Reference level | Optional trainers | Wild EXP per win | Gym EXP |
| --- | --- | ---: | --- | --- | ---: |
| 4 · Orrin | Loudred 23 | 20 | Mara 212 | Kiln Road 216 (Lv. 17–20) | 1,900 |
| 5 · Renn | Drednaw 27 | 23 | Olin 466 + Leda 604 = 1,070 | Foghorn Walk 299 (Lv. 21–24) | 2,566 |
| 6 · Halda | Manectric 32 | 27 | Dax 595 + Luce 671 = 1,266 | Wrackyard 346 (Lv. 24–28) | 3,369 |
| 7 · Corwin | Staraptor 37 | 32 | Bram 1,665 + Nila 2,014 = 3,679 | Copperline 910 (Lv. 28–34) | 4,201 |
| 8 · Petra | Walrein 44 | 37 | Runa 1,866 + Skye 1,652 = 3,518 | Cloudstep Path 500 (Lv. 32–37), Coldrun Icehouse 557 (Lv. 33–39) | 5,762 |

Copperline pays the most wild EXP per win, even at a higher reference level than Wrackyard, because many of its slots hold evolved Pokémon. From Corwin to Petra, the Gym ace jumps seven levels while the optional trainer and wild payouts both fall against their respective reference levels. Wrackyard is an earlier bottleneck for players carrying the same team, though local Ground catches can help well below Halda's ace level.

## Projected levels on arrival

Orrin is modeled separately from the post-Orrin route. Each result is the median level for each party position after sorting by level. The simulation takes 2,000 samples for each model. Wild counts are wins per stretch, split evenly between Cloudstep and the Icehouse for Badge 8. Every row except “Gym wins only” includes all available optional fights. Previous Gym wins contribute to later arrivals. They are assumed to be winnable for the purpose of projecting EXP.

| Play pattern | After Tilda | Orrin 23 | After Orrin | Renn 27 | Halda 32 | Corwin 37 | Petra 44 |
| --- | ---: | --- | ---: | --- | --- | --- | --- |
| Two Pokémon, Gym wins only | 20 | 20/20 | 22 | 22/22 | 22/23 | 24/24 | 25/26 |
| Two Pokémon, optional trainers only between Gyms | 20 | 20/20 | 22 | 22/22 | 23/24 | 26/26 | 28/29 |
| Two Pokémon, eight wild wins | 20 | 20/21 | 22 | 23/23 | 25/25 | 29/29 | 31/32 |
| Two Pokémon, eight wild wins, both get EXP for each Gym's first knockout | 20 | 20/21 | 22 | 23/23 | 25/26 | 29/30 | 32/33 |
| Two Pokémon, sixteen wild wins | 20 | 21/21 | 22 | 24/24 | 26/27 | 31/32 | 34/35 |
| Three Pokémon, eight wild wins | 20 | 20/20/20 | 22 | 22/22/23 | 24/24/24 | 27/27/28 | 29/29/30 |
| One lead, eight wild wins | 20 | 21 | 22 | 24 | 28 | 33 | 37 |
| Two Pokémon, eight wild wins, higher starting levels | 22 | 22/22 | 24 | 24/25 | 26/27 | 30/30 | 32/33 |

The Lv. 22 starting point is a scenario, not a measurement of first-time players. The older prepared Signal Badge save had Lv. 21 Carkol, Lv. 22 Makuhita, and Lv. 24 Hariyama after Orrin. The Lv. 24 sensitivity run shows that starting two levels higher still leaves a sizable gap at Coldrun. In the Lv. 22 pair with eight wild wins, the middle 80% of simulations finish at Lv. 31–32 and Lv. 32–33. This range reflects wild encounter draws only.

The retained-party projections leave out the option of replacing a team member with a fresh catch. Foghorn Walk has Lv. 21–24 Electrike, Wrackyard has Lv. 24–27 Mudbray and Drilbur, and Copperline has Lv. 30–33 Boldore and Lv. 32–34 Manectric. Before Petra, the Icehouse has Lv. 35–39 Sealeo and Lv. 36–39 Piloswine. Those catches can raise the immediate team level and change matchups. Ace parity is not required for victory, and the model does not estimate win rates, item use, time spent, or how many wild encounters a player will fight while following the route.

## Rules and emulator checks

The model uses the pinned engine's Gen 9 EXP yields, Medium Slow growth for the three starter lines, and the integer scaling table. Base EXP is `floor(yield × foe level / 5)`. The engine multiplies that by the ratio of its scaling factors at `2 × foe level + 10` and `foe level + recipient level + 10`, floors the result, and adds one. Trainers do not add a separate multiplier. There is no level cap or party-wide Exp. Share in this build. Each eligible participant can earn the full scaled award. The baseline rotates one recipient per knockout. The switch scenario gives both Pokémon EXP for the first knockout in each Gym, provided both participated and survived. It excludes EXP from catching, delayed evolution, affection, and EXP-boosting items or trades. Land slots use their configured weights and approximately uniform levels within each slot, with no lead ability, lure, or Repel effects. Trainer teams are processed in data order, which can differ from the battle AI's send-out order. [Pinned calculation](https://github.com/rh-hideout/pokeemerald-expansion/blob/79dd436920845ebc145577649de624f65298c209/src/battle_script_commands.c) · [Battle configuration](https://github.com/rh-hideout/pokeemerald-expansion/blob/79dd436920845ebc145577649de624f65298c209/include/config/battle.h)

Two replay observations matched the calculation exactly. Lv. 21 Buizel gained 1,054 EXP from Tilda's three opponents, and the leading Lv. 43 Manectric gained 4,897 EXP from Petra's three opponents. The battle replays used disposable fixtures and tested the legality fixes. The projections help locate pacing pressure without those prepared teams. A no-candy run through the full route, including ordinary catches and party switches, is still needed to measure arrival levels and establish whether any encounter or team levels need adjusting. [Battle evidence](../MAP_AUDIT.md#badge-68-review-and-copperhold-terrace)

Run `./scripts/build-rom --prepare` followed by `python3 scripts/level-curve.py` to calculate the tables for the prepared data. Use the data from commit `871f09c` for the original projections. [Level-curve script](../scripts/level-curve.py)

## Targeted route tuning

- Wrackyard's common Ground catches, Mudbray, Sandile, and Drilbur, now arrive at Lv. 26–29. Dax adds a Lv. 27 Mudbray with Bulldoze, Stomp, and Double Kick.
- Cloudstep's 5% high-level Vanillite slot now yields Lv. 36–38 Vanillish. Combined Vanillish odds are 10%. Runa adds Lv. 37 Corvisquire with Pluck, Taunt, and Hone Claws.
- The Icehouse's 5% Spheal slot now yields Lv. 36–39 Sealeo. Combined Sealeo odds are 16%. Skye adds Lv. 39 Vanillish with Icy Wind, Icicle Spear, and Mirror Coat.

| Stretch | Optional trainer EXP before → after | Wild EXP per win before → after | Eight-wild-win pair before → after |
| --- | ---: | --- | --- |
| Before Halda | 1,266 → 1,682 | Wrackyard 346 → 389 | Lv. 25/25 → 25/26 |
| Before Corwin | 3,679 → 3,679 | Copperline 910 → 910 | Lv. 29/29 → 29/30 |
| Before Petra | 3,518 → 5,606 | Cloudstep 500 → 532, Icehouse 557 → 593 | Lv. 31/32 → 32/33 |

The before-and-after budgets use the same reference levels and assumptions as the baseline. Most of the extra pre-Petra EXP comes from the two added trainer Pokémon. The pair still reaches Lv. 35/35 at Petra with sixteen wild wins per stretch. [Revised simulation output](../.local/qa/level-tuning/final/level-curve.log)

## Required route battles

Mack gives about 716 EXP to one Lv. 27 participant from Lv. 25 Magnemite and Lv. 27 Mudbray. Tess gives about 2,088 EXP to one Lv. 37 participant from Lv. 34 Swellow and Lv. 36 Piloswine. Their native sight lines cover the through road. Players who already earned the Copper or Glacier Badge bypass the respective trainer on an older save.

Under the same Lv. 22 starting assumptions, a rotating pair that skips all optional trainers and wild wins improves from Lv. 25/26 to Lv. 26/27 on arrival at Petra. With all optional trainers and eight wild wins per stretch, the projection moves from Lv. 32/33 to Lv. 33/33. The route now guarantees some preparation EXP. A full playthrough still needs to measure how often players take the optional fights and where they spend time training or healing. [Required-battle simulation](../.local/qa/route-trainer-trial/level-curve.log) · [mGBA evidence](../MAP_AUDIT.md#required-battles-in-wrackyard-and-cloudstep)

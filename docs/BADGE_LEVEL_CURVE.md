# Gym level curve

## Phase 5 Gym teams

The first pass uses Emerald's first-battle level spread and party size for all eight Leaders. Meridian keeps its existing aces and type themes. Each existing junior gets the levels and party size of one individual Emerald Gym trainer. This keeps the juniors in their current Gym cells and uses Meridian's existing single-battle format in Highmoor. [Emerald trainer parties](https://github.com/pret/pokeemerald/blob/8cf518839e529eeb2477905ede1df7213ac134b8/src/data/trainer_parties.h) · [Emerald trainer-to-party assignments](https://github.com/pret/pokeemerald/blob/8cf518839e529eeb2477905ede1df7213ac134b8/src/data/trainers.h)

| Badge | Leader | Previous ace | New party in data order | Juniors and Pokémon levels |
| --- | --- | ---: | --- | --- |
| 1 · Shoal | Gemma | 11 | Roggenrola 12, Binacle 12, Rockruff 15 | Cole 10, Ellis 8/8, Nava 8/8 |
| 2 · Reed | Isla | 16 | Shroomish 16, Lombre 16, Roselia 19 | Taiga 13, Sorrel 13, Mallow 13 |
| 3 · Kiln | Tilda | 20 | Growlithe 20, Numel 20, Carkol 22, Torkoal 24 | Kit 23, Pyra 23, Clay 22/22 |
| 4 · Signal | Orrin | 23 | Staravia 24, Linoone 24, Noctowl 26, Loudred 29 | Mara 17/17, Rue 17/17, Nico 17/17 |
| 5 · Dock | Renn | 27 | Pelipper 27, Lombre 27, Palpitoad 29, Drednaw 31 | Leda 26, Iva 26, Orla 26 |
| 6 · Copper | Halda | 32 | Flaaffy 29, Chinchou 29, Magneton 30, Dedenne 31, Manectric 33 | Luce 27/27/27, Coil 29/29, Mica 29/29, Ohm 30 |
| 7 · Summit | Corwin | 37 | Pelipper 41, Corvisquire 41, Swellow 42, Staraptor 42 | Nila 36, Finch 36, Shear 36, Kite 36, Eider 36 |
| 8 · Glacier | Petra | 42 | Abomasnow 41, Piloswine 41, Vanillish 43, Froslass 43, Walrein 46 | Skye 35/37/39, Elsie 39/39, Neve 39/39, Ross 39/39, Vail 40 |

Junior matches in table order are Josh, Tommy and Marc in Rustboro, then Takao, Jocelyn and Laura in Dewford. Cinder uses Cole, Danielle and Jeff from Lavaridge. Bellmouth uses Kirk, Shawn and Ben from Mauville. Wrackford uses Randall, Jody and Mary from Petalburg. Copperhold uses Jared, Edwardo, Flint and Humberto from Fortree. Highmoor uses Preston, Virgil, Blake, Hannah and Samantha from Mossdeep. Coldrun uses Olivia, Crissy, Tiffany, Annika and Andrea from Sootopolis.

Added party slots use the pinned engine's Gen 9 species data, learnsets and abilities, with no custom stat values. The next piece tunes route trainers and wild levels around these teams, updates the level-curve model and runs the [earned pacing matrix](phase5/GYM_CURVE_NEON_QA.md). The Badge 4–8 results below describe earlier builds.

## Historical Badge 4–8 baseline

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

Two replay observations matched the calculation exactly. Lv. 21 Buizel gained 1,054 EXP from Tilda's three opponents, and the leading Lv. 43 Manectric gained 4,897 EXP from Petra's three opponents. The battle replays used disposable fixtures and tested the legality fixes. The [continuous playthrough](#continuous-badge-48-playthrough) follows one party's arrival levels, catches, and rematches with no Rare Candy.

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

Under the same Lv. 22 starting assumptions, a rotating pair that skips all optional trainers and wild wins improves from Lv. 25/26 to Lv. 26/27 on arrival at Petra. With all optional trainers and eight wild wins per stretch, the projection moves from Lv. 32/33 to Lv. 33/33. The route now guarantees some preparation EXP. A full playthrough still needs to measure how often players take the optional fights and where they spend time training or healing. [Required-battle simulation](../.local/qa/route-trainer-trial/level-curve.log) · [mGBA evidence](../MAP_AUDIT_ARCHIVE.md#required-battles-in-wrackyard-and-cloudstep)

## Continuous Badge 4–8 playthrough

The guided mGBA run used the archived required-battles ROM from `f5ac4f8`, SHA-256 `bafb02e0d23bb0610fc33b4d0587a0da004d3216b553526048bdaf4291326e17`. It started with a disposable copy of the Phase 3 Kiln Badge save, with Lv. 19 Buizel, Lv. 18 Staravia, and three teammates at Lv. 8–12. The same native save carried every subsequent capture, level, move, purchase, and badge. The driver read emulator state to guide controller inputs and kept the engine's encounter and battle RNG. Aborted controller sequences restarted at the last native save. Counts describe this guided route, including its chosen rematches and training detours. [ROM snapshot](../.local/qa/route-trainer-trial/pokeemerald.gba) · [Starting save](../.local/qa/phase3-closeout/tilda-verified.sav)

| Gym | First approach | Recorded result and preparation |
| --- | --- | --- |
| Orrin | Buizel 19, Staravia 18 | Three saved whiteouts. Caught Mudbray 19 and Torkoal 17 on Kiln Road. Across 56 wild wins while searching and training, Mudbray reached 26. Its Rock Tomb and Double Kick cleared Staravia and Linoone, and Torkoal finished Loudred with Overheat. [Training and win](../.local/qa/continuous-badges/orrin-trained.log) |
| Renn | Mudbray 26, Electrike 24, Staravia 20 | The Foghorn catch beat Olin and Leda, then the team lost to Drednaw and lost a second attempt on Lombre. Fifteen wild wins in this stretch, including the training trips, plus EXP from Pelipper brought Electrike to Manectric 26. On the winning attempt Manectric and Mudbray cleared the opening pair, and Staravia beat Lombre. [First attempt](../.local/qa/continuous-badges/renn.log) · [Training and second attempt](../.local/qa/continuous-badges/renn-rematch.log) · [Win](../.local/qa/continuous-badges/renn-halda.log) |
| Halda | Mudbray 27, Manectric 26 at 14 HP after Luce | Dax, Mack, and Luce fell on the first pass. After a whiteout, 15 Wrackyard wins and six training visits to Copperhold Clinic brought Mudbray to Mudsdale 30. Leading with Ground damage still lost when Magneton used Magnet Rise. The next attempt used Manectric's Overheat for Magneton and saved Mudsdale for Manectric and Dedenne. [First attempt](../.local/qa/continuous-badges/renn-halda.log) · [Training and second attempt](../.local/qa/continuous-badges/halda-rematch.log) · [Win](../.local/qa/continuous-badges/halda-strategy.log) |
| Corwin | Mudsdale 31, Boldore 31, Manectric 29 | Caught Boldore and beat Bram and Nila on the way in. The first complete attempt won with Shock Wave for Pelipper and Rock Tomb for Corwin's remaining team. Boldore stayed in reserve. [Approach](../.local/qa/continuous-badges/halda-strategy.log) · [Win](../.local/qa/continuous-badges/corwin-play.log) |
| Petra | Sealeo 37, Mudsdale 32, Manectric 31 | Caught Sealeo in the Icehouse. Seven whiteouts and 124 Icehouse wins followed the first approach. On the winning attempt, Manectric 43 took out Abomasnow, Sealeo 40 defeated Piloswine with two Brines, and Sealeo's Body Slam chipped Walrein before Manectric finished with two Discharges. Manectric had 11 HP at the end. [First attempt](../.local/qa/continuous-badges/petra-route.log) · [First training block](../.local/qa/continuous-badges/petra-training.log) · [Second training block](../.local/qa/continuous-badges/petra-prepared.log) · [Final training and win](../.local/qa/continuous-badges/petra-support.log) |

Mack and Tess both triggered through their native sight lines. After Tess, Runa beat the depleted party and returned it to Highmoor Clinic. The party beat Runa on its return and later beat Skye, with clinic recovery between stretches. The walk from Coldrun to Cinder's shop and back covered every intervening seam in both directions and both tram rides. The trip bought seven Super Potions with battle earnings. [Cloudstep](../.local/qa/continuous-badges/corwin-play.log) · [Coldrun approach](../.local/qa/continuous-badges/petra-route.log) · [Resupply trip](../.local/qa/continuous-badges/petra-resupply.log)

Native Save and Continue restored all eight badges, one Ice Beam TM, the required trainer defeats, and the Signal Tower, pressure log, and winter intake flags. The party walked out of Coldrun Gym and healed at the clinic. [Trainer Card](../.local/qa/continuous-badges/eight-badges-after-continue.png) · [Continue log](../.local/qa/continuous-badges/continue.log) · [Disposable save](../.local/qa/continuous-badges/route.sav)

Petra was the largest pacing bottleneck in this run, even after the local Sealeo catch, both optional fights on the stretch, and the resupply trip. Orrin was the next largest training detour with this uneven starting party. Use these results to compare preparation routes on the same starting save and gather an unguided run with a more evenly leveled party before changing Gym teams. This evidence covers the archived ROM. Later map revisions need their own playability checks.

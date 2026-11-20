# Kiln Road to Foghorn Walk pilot

The [pilot parties](teams.party) use the pinned Gen 9 move and ability data. The route, field office, and Bellmouth Gym junior teams are registered in the original Meridian flag bank. Mara, Olin, and Leda keep their original IDs and teams. New parties have no held items or custom IVs or EVs.

| Location | Trainers in order | Placement brief |
| --- | --- | --- |
| Kiln Road | Ivo (888), Beck (889), Nell (890), Sal (891), Edda (892) | Ivo guards the rock cut on the main road. The other four are optional, around the cut, clay yard, haul road, and kiln turnout. |
| Bellmouth Gym | Mara (existing), Rue (893), Nico (894) | All three optional. Rue calls the short bell from the west side of the upper hall. Nico keeps the long-bell log on the east side. |
| Sluice field office | Moss (895), Jory (896), Tamsin (897), Wick (898), Arden (899) | Jory and Arden on the route to the vault. The other three optional. See the [scene draft](FIELD_OFFICE.md). |
| Foghorn Walk | Olin (existing), Alba (900), Eno (901), Bess (902), Kell (903) | All five optional. Alba watches the cliff road. Olin is at the western end, Eno and Bess at the overlooks, and Kell near the east-end shelter. |
| Wrackford Gym | Leda (existing) | Retain the existing junior. Count her battle as optional before Renn in the curve. |

Use the Sluice Worker class, Emerald Sailor front pic and standard Sailor encounter cue for all five crew. The Gym juniors practice the matchups Orrin uses. Mara demonstrates sound moves, Rue leads with a fast Flying type, and Nico uses Hone Claws before the Linoone matchup. The route and office fights introduce Ground, Water, and Electric coverage ahead of the leaders. The office needs clear return access to Bellmouth Clinic.

## Arrival model

Run `python3 scripts/level-curve.py --pilot --exp-share off`, then repeat with `--exp-share on`. The model starts each team at Lv. 20 after Tilda, rotates one participant per knockout, and carries Orrin's battle experience into the office and Foghorn Walk. The wild scenarios use eight wins per stretch in its default land table. Reported levels are medians across 2,000 runs.

| Party and route | Orrin, off | Renn, off | Orrin, on | Renn, on |
| --- | --- | --- | --- | --- |
| Pair, required fights only, zero wild wins | 20/20 | 21/21 | 20/20 | 22/22 |
| Pair, all trainers, zero wild wins | 21/21 | 24/24 | 22/22 | 25/26 |
| Pair, all trainers, eight wild wins | 22/22 | 25/25 | 23/23 | 27/27 |
| Trio, all trainers, eight wild wins | 21/21/21 | 23/24/24 | 22/22/22 | 26/26/26 |

Keep Orrin's Lv. 23 ace and Renn's Lv. 27 ace for the first playtest. With sharing off, a pair taking every fight and eight wild wins per stretch arrives within two levels of each ace. With sharing on, the same pair reaches ace level. Test matchup difficulty in mGBA with all three starters. The model estimates experience and omits battle decisions, faints, items, and matchup difficulty.

## Pilot balance and older saves

The pre-junior baseline used the registered route fights, the Sluice field office crews, Mara and Leda. It predates the two new Bellmouth Gym fights. Alba is optional in both models.

| Pilot before Rue and Nico, two Pokémon starting at Lv. 20 | Orrin off | Renn off | Orrin on | Renn on |
| --- | --- | --- | --- | --- |
| Required fights, zero wild wins | 20/20 | 21/21 | 20/20 | 22/22 |
| All trainers, zero wild wins | 21/21 | 24/24 | 21/21 | 25/25 |
| All trainers, eight wild wins per stretch | 21/21 | 25/25 | 22/22 | 26/27 |

The pinned Gen 9 legality audit reported zero problems. Native battles against Beck, Nell, Sal, Edda, Olin, Eno, Bess, Kell and Alba all set their expected defeat flags. Save and Continue retained those flags, and speaking again showed repeat dialogue. These isolated flag checks used a late-game party. [Legality audit](../../.local/qa/pilot-balance-sol/legality.log) · [Optional battle log](../../.local/qa/pilot-balance-sol/optionals.log)

| Leader | Exp. Share off | Exp. Share on |
| --- | --- | --- |
| Orrin | Win in 9 turns, 0 healing items, 0 faints | Win in 20 turns, 2 healing items, 4 faints |
| Renn | Win in 9 turns, 2 healing items, 1 faint | Win in 13 turns, 3 healing items, 3 faints |

Each leader's two runs started from copies of the same prepared save. Orrin's team used Lv. 20 Carkol and Lv. 24 Hariyama as its lead and main answer. Renn's team led with Lv. 25 Electrike and also brought Lv. 23 Staravia, Lv. 24 Hariyama and Lv. 24 Breloom. Exp. Share was set through Options and persisted with the badges, TM rewards and defeat flags through Save and Continue. Bench Pokémon gained experience with sharing on. Battle RNG and choices differed across the four runs. Both leaders required real damage management with these parties, so keep their current teams. See the [continuous Fennekin-route check](#cinder-quay-to-wrackford-starter-pacing) below. [Orrin runs](../../.local/qa/pilot-balance-sol/orrin.log) · [Renn runs](../../.local/qa/pilot-balance-sol/renn.log)

Native saves made on the pre-pilot ROM loaded on the new ROM at walkable cells. Kiln Road's obstructed (11, 4) fell back to (10, 52) and its walkable (10, 4) stayed in place. Foghorn Walk's obstructed (3, 9) fell back to (4, 13) and its walkable (12, 6) stayed in place. All four saves preserved their parties, tested Bag contents, badge and story flags, and trainer defeat flags. Controller movement and a second Save and Continue passed. [Legacy save log](../../.local/qa/pilot-balance-sol/legacy.log)

ROM SHA-256 `7d13ef69de9d3b2b61d1b1004134b54fd2b0a015c5b187c96737479e1b319f0b`. All 65 maps passed validation. Foghorn's west sign read from (6, 13) facing up, and neither adjusted route produced an assembly candidate. [Validator](../../.local/qa/pilot-balance-sol/validator.log) · [Sign capture](../../.local/qa/pilot-balance-sol/west-sign-read.png)

## Bellmouth upper hall

Rue (893, flag `0x902`) calls the short bell from (4, 5) and faces east with four tiles of sight. Nico (894, flag `0x903`) keeps the long-bell log at (11, 6) and faces west with three tiles of sight. Nico uses the previously drafted east junior party. The new name distinguishes him from Kit in Cinder Quay. Both parties passed the pinned Gen 9 legality check.

Muted mGBA checks opened the rail with both bells, walked straight up column 8, fought Nico and Rue through their sight lines, and reached Orrin. Native Save and Continue preserved both flags and the repeat dialogue. Separate west- and east-side walks reached Orrin with both juniors still available. [Controller log](../../.local/qa/bellmouth-juniors-sol/controller.log)

The live pilot model now includes both new trainers and reproduces the original full-roster projections above. With all available fights and eight wild wins per stretch, a pair starting at Lv. 20 reaches Orrin at 22/22 with sharing off or 23/23 with sharing on. That is one level per Pokémon above the pre-junior projections. The required-only projection stays at 20/20. [Sharing off](../../.local/qa/bellmouth-juniors-sol/curve-off.log) · [Sharing on](../../.local/qa/bellmouth-juniors-sol/curve-on.log)

Tested ROM SHA-256 `9fcfa6dd2d20c062526736ada880dfb5c40640c7542f1dca52139df2c7ec6fd4`. All 65 maps passed validation.

## Cinder Quay to Wrackford starter pacing

The guided mGBA run started after Tilda awarded the Kiln Badge on the Fennekin route. The native save held Buizel at Lv. 19, Staravia at Lv. 18, Shellos at Lv. 12, Makuhita at Lv. 9, and Fennekin at Lv. 8. Exp. Share stayed off. The driver used controller inputs and read emulator state to guide choices. Captures, training, purchases, whiteouts, and progression used the game's own rules. Interrupted controller sequences resumed from the last native save, and the totals cover progress retained on that save. [Starting save](../../.local/qa/phase3-closeout/tilda-verified.sav)

The party won all five Kiln Road battles, caught a Lv. 19 Mudbray, and taught it Rock Tomb from the Bag. It cleared all three Bellmouth juniors after a whiteout to Nico while depleted, then healed before Orrin. Mudbray entered at Lv. 20 and won on the first attempt with Rock Tomb, Double Kick, and two Super Potions. The party had one wild knockout between Tilda and Orrin. [Kiln Road](../../.local/qa/pilot-pacing-sol/kiln.log) · [Bellmouth](../../.local/qa/pilot-pacing-sol/bellmouth.log)

After Orrin, the party won all five Sluice and all five Foghorn battles. It caught a Lv. 24 Electrike, picked up the Foghorn Magnet, and resupplied in Bellmouth after a whiteout to Bess. It collected the berth three evidence, raised the Wrackford gangway, and beat Leda. Renn's Drednaw stopped the first attempt with Electrike at Lv. 24 and Mudbray at Lv. 24. The next attempt added a local Lv. 22 Lombre and also stopped at Drednaw. [Sluice and Foghorn](../../.local/qa/pilot-pacing-sol/foghorn-resume.log) · [Wrackford first attempt](../../.local/qa/pilot-pacing-sol/wrackford.log) · [Lombre attempt](../../.local/qa/pilot-pacing-sol/rematch.log)

Electrike evolved at Lv. 26 after ten wild wins. On the third attempt Manectric took Pelipper and left Drednaw at 33 HP before fainting. The party caught a Lv. 23 Shroomish and evolved it into Lv. 24 Breloom during five more wild wins. On the fourth attempt Manectric used Shock Wave against Pelipper and Drednaw, then Breloom finished Drednaw with Mach Punch and Lombre with Headbutt. The win used no battle items and Manectric was the only faint. In this run, the extra route trainers and a local catch got the party through Orrin with one wild win. Renn still took three leader whiteouts and 15 wild wins in his stretch, with Drednaw stopping each loss. That identifies where this party needed extra preparation. [Manectric attempt](../../.local/qa/pilot-pacing-sol/training.log) · [Shroomish catch](../../.local/qa/pilot-pacing-sol/breloom.log) · [Renn win](../../.local/qa/pilot-pacing-sol/breloom-switch.log) · [Counts](../../.local/qa/pilot-pacing-sol/counts.json)

Native Save and Continue restored the Signal and Dock Badges, Roar and Water Pulse, the pilot story flags, and all 21 trainer defeat flags across the stretch. The party walked out of Wrackford Gym and healed at the port clinic. [Continue log](../../.local/qa/pilot-pacing-sol/continue.log) · [Completed save](../../.local/qa/pilot-pacing-sol/route.sav)

The run used the [museum-fix ROM](../../.local/qa/bellmouth-museum-sol/pokeemerald.gba) from `5eee882`, SHA-256 `e9d0bbbb865b0045a39bc3059b0df845c9cc6fb25a1592e57104b96034660789`. Starting save SHA-256 `1bcb38eb605c16ceb0a40642dcc20e48295f6be14cb38c627a491f3c084873ef`.

### Fennekin replay with Exp. Share on

Loaded the same native Kiln Badge save and enabled sharing through Options. Used muted mGBA controller input and the same museum-fix ROM and encounter route as the off run. The party won 9 trainer battles through Orrin and 12 from the Sluice office through Renn. It caught Lv. 18 Mudbray on Kiln Road and Lv. 23 Electrike on Foghorn Walk. It recorded one wild win before Orrin and zero between the leaders. The replay used supplies from Cinder and Bellmouth, including a Bellmouth resupply and heal after one whiteout to Bess. The recovery resumed from the native Magnet checkpoint and replayed the walk back to Bellmouth before retrying Bess.

| Leader | Arrival party | Result |
| --- | --- | --- |
| Orrin | Mudbray 20, Braixen 16, Makuhita 17, Shellos 15, Staravia 21, Buizel 20 | First attempt, three Super Potions, no faints |
| Renn | Electrike 24, Braixen 21, Shellos 20, Mudbray 24, Staravia 23, Buizel 23 | First attempt, two Super Potions, Electrike and Mudbray fainted |

Electrike chipped Drednaw with Shock Wave and Mudbray finished it with Bulldoze. Staravia finished Lombre after Mudbray weakened it. The party arrived with Electrike and Mudbray ready, with no dedicated training detour. The replay used the same starting party but different battle RNG, catches, and choices. Native Continue verified Exp. Share on, both new badges, both TM rewards, the pilot story flags and all 21 trainer defeat flags. The party walked out and healed in Wrackford. [Controller log](../../.local/qa/pilot-pacing-on-sol/run.log) · [Continue log](../../.local/qa/pilot-pacing-on-sol/continue.log)

### Froakie and Turtwig with Exp. Share off

Both pilot runs use the [Reedbud and Cinder juniors ROM](../../.local/qa/reedbud-cinder-juniors-sol/pokeemerald.gba) from `4c78e6f`, SHA-256 `72fb94f3554f9788c5d9f42770835611d51ef6b96ef4c4d4ba636039841a6615`. Froakie started from New Game on that ROM. Turtwig used an earlier native Shoal Badge save. Both earned the Reed and Kiln Badges in mGBA on this build. The totals below start after Tilda awarded the Kiln Badge. The runner used native controller input and read emulator state, as in the Fennekin run. Each route took all 21 trainer fights and kept Exp. Share off. [Froakie earned Badge 3](../../.local/qa/pilot-starter-runs-sol/froakie/tilda-retry3.log) · [Turtwig earned Badge 3](../../.local/qa/pilot-starter-runs-sol/turtwig/pre-kiln2.log)

#### Froakie

The [earned checkpoint](../../.local/qa/pilot-starter-runs-sol/froakie/kiln-badge.sav) held Buizel 20, Staravia 19, Shellos 15, Froakie 10 and Wingull 2. The run caught a Lv. 17 Mudbray on Kiln Road and taught it Rock Tomb. Orrin caused five whiteouts. The party trained Mudbray to Lv. 26 and went back to Reedbud for Wren's two free Super Potions after running out of healing and spending money. It sold six spare Poké Balls and Great Balls during the resupply attempts. On the win, Rock Tomb handled Staravia, and Bulldoze slowed Linoone and Loudred for Double Kick. The route recorded 9 trainer wins and 51 wild wins through Orrin, including two wild wins before the first attempt. [First Orrin attempt](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-a.log) · [Wren resupply](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-e.log) · [Orrin win](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-f.log)

| Leader | First arrival | Winning arrival | Winning battle |
| --- | --- | --- | --- |
| Orrin | Mudbray 18, Wingull 2, Shellos 17, Froakie 10, Staravia 20, Buizel 21 | Mudbray 26, Wingull 2, Shellos 18, Froakie 10, Staravia 21, Buizel 21 | Sixth attempt, one Super Potion, Staravia fainted |
| Renn | Manectric 26, Shellos 18, Froakie 13, Buizel 21, Mudbray 28, Staravia 22 | Same | First attempt, zero battle items or faints |

The party resupplied at Bellmouth after the Sluice office, stored Wingull, and caught Lv. 21 Electrike on Foghorn Walk. Kell caused two whiteouts, one with a depleted party and the other after a clinic heal. The party used Wrackford Clinic as a base to train Electrike into Manectric at Lv. 26 before retrying Kell. Renn then fell to Manectric's Shock Wave, including two hits on Drednaw. The route recorded 12 trainer wins and 41 wild wins from Orrin to the Dock Badge. Native Continue restored both badges, both TM rewards, all pilot story flags and all 21 trainer defeat flags. The party walked out and healed. [Foghorn catches and fights](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-g.log) · [Kell and Renn wins](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-j.log) · [Continue](../../.local/qa/pilot-starter-runs-sol/froakie/continue.log) · [Counts](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-counts.json)

#### Turtwig

The [earned checkpoint](../../.local/qa/pilot-starter-runs-sol/turtwig/kiln-badge.sav) held Buizel 19, Staravia 17, Turtwig 13 and Shellos 10. The run caught Mudbray at Lv. 17 on Kiln Road and taught it Rock Tomb. It recorded 9 trainer wins and 41 wild wins through Orrin. One junior whiteout came against Nico. Orrin caused five more while the party trained Mudbray and ran short on healing. Selling five Great Balls and the Cinder pier's Charcoal funded two separate Super Potion purchases. Rock Tomb slowed Loudred on the winning attempt, and Staravia finished Linoone with 1 HP left. [First Orrin attempt](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-b.log) · [Orrin win](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-i.log)

| Leader | First arrival | Winning arrival | Winning battle |
| --- | --- | --- | --- |
| Orrin | Mudbray 18, Shellos 11, Staravia 18, Turtwig 13, Buizel 20 | Mudbray 25, Shellos 11, Staravia 18, Turtwig 13, Buizel 22 | Sixth attempt, one Super Potion |
| Renn | Manectric 26, Shellos 11, Turtwig 15, Mudbray 27, Staravia 21, Buizel 22 | Manectric 27, Turtwig 15, Mudbray 27, Staravia 21, Buizel 22, Lombre 23 | Second attempt, zero battle items, Manectric and Turtwig fainted |

From Orrin to the Dock Badge the run recorded 12 trainer wins, 29 wild wins, four whiteouts to Kell and one to Renn. The party caught a Lv. 23 Electrike, gave it the Foghorn Magnet, and evolved it before finishing Kell. Drednaw stopped the first Renn attempt. The retry added a Lv. 23 Lombre and stored Shellos. Manectric weakened Drednaw, Lombre finished it with Mega Drain, and Staravia took Renn's Lombre. Native Continue restored both badges, both TM rewards, all pilot story flags and all 21 trainer defeat flags, then the party walked out and healed. [First Renn attempt](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-p.log) · [Renn win](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-r.log) · [Continue](../../.local/qa/pilot-starter-runs-sol/turtwig/continue.log) · [Counts](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-counts.json)

Orrin was the largest recovery cost for both parties. Each first arrived with a Lv. 18 Mudbray and eventually won with it at Lv. 25 or 26. Froakie and Turtwig played supporting roles, and both parties relied on their catches. Their different parties, supplies, choices, and battle rolls limit the starter-to-starter comparison. [Native checkpoint and completed save verification](../../.local/qa/pilot-starter-runs-sol/checkpoints.log)

### Orrin and Kell balance retest

Linoone ended four of five Orrin losses on each route. Loudred ended the other loss on each route. Staravia's Intimidate and Flying damage made Mudbray spend HP before it could use Double Kick. The Froakie party's highest two levels on first arrival were 21 and 20. The Turtwig party's were 20 and 18. The pilot projects 21/21 for an Exp. Share-off pair that takes all optional fights and wins zero wild encounters, or 22/22 with eight wild wins. On both routes the Lv. 18 Mudbray was five levels below the ace. The original turn logs record enemy species and HP. The separate move traces from the retest show Staravia using Wing Attack and Quick Attack, Loudred using Stomp and Bite, and Linoone following Hone Claws with Fury Swipes, Headbutt, or Covet. [Froakie original first attempt](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-a.log) · [Turtwig original first attempt](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-b.log) · [Fennekin original-team control trace](../../.local/qa/orrin-kell-balance-sol/fennekin/native-control-retry.log)

At Kell, the original Froakie run lost once to Gligar and once to Drednaw. The Turtwig run lost twice to each. Both first attempts started with depleted parties. Each had a Lv. 27 Mudbray, above the local Lv. 21–24 wild range, but it had 7 HP on the Froakie route and had fainted on the Turtwig route. The other useful attackers were mostly around Lv. 21–23, and Froakie and Turtwig were still Lv. 13 and 15. Gligar's itemless Acrobatics and Quick Attack taxed the party before Drednaw's Razor Shell and Strong Jaw Bite. The later move traces observed these moves on the same Kell team. [Froakie original attempts](../../.local/qa/pilot-starter-runs-sol/froakie/pilot-h.log) · [Turtwig original attempts](../../.local/qa/pilot-starter-runs-sol/turtwig/pilot-l.log) · [Turtwig original-team retest trace](../../.local/qa/orrin-kell-balance-sol/turtwig/native-final-baseline.log)

The retest used disposable copies of the same Kiln Badge saves with Exp. Share off. The starter was at the highest party level or tied at each target battle's first turn. The route driver fought and switched to earn the EXP in mGBA. The two parties beat the original Orrin in one attempt each with one and two Super Potions, respectively. Both parties walked past Kell to Wrackford Clinic, healed, walked back, and won on the first attempt. The Fennekin control lost three times to the original Orrin, once with Lv. 20 Braixen and twice with Lv. 21 Braixen. Linoone finished all three losses.

Orrin's Lv. 22 Linoone now uses Tail Whip in place of Hone Claws. It can still set up against the current Pokémon, whose Defense stages reset upon switching. The earlier Attack and accuracy boosts carried across successive opponents and made Fury Swipes and Headbutt especially costly. The pinned Gen 9 data validates Tail Whip as a level-up move. The prepared parties' first-attempt wins supported retaining both of Kell's Lv. 23 Pokémon and his optional shelter encounter. [Trainer data](../../patches/meridian.patch#L2047) · [Gen 9 legality log](../../.local/qa/orrin-kell-balance-sol/candidate/legality.log)

| Battle and route | Starter at final replay entry | Attempts, original pilot → final replay | In-battle items across target attempts, original → final | Wild wins through the fight, original → prepared route |
| --- | --- | --- | --- | --- |
| Orrin, Froakie | Frogadier 22 | 6 → 1 | 4 → 1 | 51 → 25 (21 initial starter catch-up, 4 before first attempt) |
| Orrin, Turtwig | Grotle 20 | 6 → 1 | 2 → 3 | 41 → 24 (22 initial starter catch-up, 2 before first attempt) |
| Orrin, Fennekin control | Braixen 21 | 1 → 1 | 2 → 1 | 1 → 20 (17 initial starter catch-up, 3 for parity during the original-team control) |
| Kell, Froakie | Frogadier 23 | 3 → 1 | 1 → 0 | 41 → 1 (starter parity) |
| Kell, Turtwig | Grotle 23 | 5 → 1 | 0 → 2 | 29 → 1 (starter parity) |

At Orrin the wild counts start at the Kiln Badge. At Kell they start after Orrin. The final ROM replay loaded the native pre-fight saves earned on the archived builds, so its five fights added zero wild wins. The Fennekin comparison uses the exact prepared save from its third original-team attempt. Each comparison is a guided run with one set of battle rolls per attempt. The starter catch-up measures the cost of repairing those inherited parties. A fresh starter-first campaign was outside this retest.

Final ROM SHA-256 `24faf7f5259623c76cb8eb54679ed3e18ce6f6b3040d12c528aaccaf24350ffe`. Controller inputs in muted mGBA verified all five victories, both eastward exits to Wrackford, and Save and Continue in five separate sessions. The Orrin saves retained the Signal Badge and TM05 Roar. The Kell saves retained his defeat flag and the Foghorn story gate, with Renn still available. Static validation passed all 73 native maps. [ROM](../../.local/qa/orrin-kell-balance-sol/candidate/pokeemerald.gba) · [Orrin Froakie](../../.local/qa/orrin-kell-balance-sol/candidate/orrin/froakie/replay.log) · [Orrin Turtwig](../../.local/qa/orrin-kell-balance-sol/candidate/orrin/turtwig/replay.log) · [Orrin Fennekin](../../.local/qa/orrin-kell-balance-sol/candidate/orrin/fennekin/replay.log) · [Kell Froakie](../../.local/qa/orrin-kell-balance-sol/candidate/kell/froakie/replay.log) · [Kell Turtwig](../../.local/qa/orrin-kell-balance-sol/candidate/kell/turtwig/replay.log) · [Validator](../../.local/qa/orrin-kell-balance-sol/candidate/validator.log)

### Pacing test queue

- [x] Froakie, Exp. Share off. Completed through the Dock Badge and native Continue.
- [x] Turtwig, Exp. Share off. Completed through the Dock Badge and native Continue.
- [x] Fennekin, Exp. Share on. Replayed from the recorded starting save.

### Approved Renn hint

On ROM SHA-256 `37920acf004ac59ddf50eb0b5fe07bf03517a793fd0259f56a1694d9f00c68c3` (`a47ae33`), the player walked to the salvager from a native pre-Renn save with berth three logged. The approved three paragraphs read in full, with one normal two-line scroll in the middle paragraph. The final jolt line opens its own box and the dialogue returns control to the player. The validator passed all 65 maps. [First box](../../.local/qa/renn-hint-sol/renn-hint-page-1.png) · [Middle scroll](../../.local/qa/renn-hint-sol/renn-hint-page-3.png) · [Final box](../../.local/qa/renn-hint-sol/renn-hint-page-4.png)

# Gym curve piece 2 audit

Planning baseline `54af1c3`, with the [piece 1 Gym parties](../BADGE_LEVEL_CURVE.md) and installed S3 water tables. The proposed levels below are starting points for the first balance candidate. Use the [mechanics standards](../standards/MECHANICS.md) and keep Gym leader teams, progression gates and trainer identities stable through this pass.

## What the current game awards

I ran the existing Gen 9 EXP calculation on the registered parties and default land slots, replacing the old expansion projection's hypothetical parties with the built route. The table shows the higher median level of two Medium Slow Pokémon after starting both at Lv. 5. The model rotates the participant per knockout, assumes each listed battle is won, and samples 2,000 runs with eight ordinary wild wins per stretch. It omits catches that replace a team member, losses, extra training, optional side routes, fishing and Surf. It assigns wins to a fixed roster, so it cannot certify starter parity or show that a particular starter wins. [Projection inputs](../../.local/qa/sol-gym-curve-piece2-plan/project.py) · [Full projection](../../.local/qa/sol-gym-curve-piece2-plan/projection.log)

Each cell shows the current projection followed by the candidate. The solo column credits the starter with every modeled knockout. Its current line is **9/16/20/23/27/31/35/39**. [Candidate projection](../../.local/qa/sol-gym-curve-piece2-plan/candidate-projection.log) · [Exact candidate inputs](../../.local/qa/sol-gym-curve-piece2-plan/candidate-levels.json)

| Gym | Ace | Required, Share off | Required, Share on | Complete, Share off | Complete, Share on | Solo, required |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gemma | 15 | 8 → 9 | 9 → 9 | 12 → 12 | 13 → 13 | 9 → 10 |
| Isla | 19 | 14 → 14 | 15 → 15 | 15 → 16 | 17 → 17 | 16 → 16 |
| Tilda | 24 | 17 → 17 | 18 → 19 | 19 → 20 | 21 → 21 | 20 → 20 |
| Orrin | 29 | 20 → 20 | 22 → 22 | 22 → 23 | 24 → 25 | 23 → 24 |
| Renn | 31 | 23 → 24 | 25 → 26 | 26 → 28 | 29 → 30 | 27 → 28 |
| Halda | 33 | 27 → 28 | 29 → 30 | 31 → 32 | 34 → 35 | 31 → 32 |
| Corwin | 42 | 30 → 30 | 33 → 33 | 35 → 36 | 38 → 40 | 35 → 36 |
| Petra | 46 | 34 → 34 | 37 → 38 | 40 → 42 | 44 → 46 | 39 → 40 |

The narrowest EXP routes are the opening, the run to Orrin and the climb to Corwin. Halda already has four mandatory fights in Wrackyard and the relay HQ. Her full path with Share on puts the modeled pair one level above Manectric. A regional level increase would add EXP to the stretches where the current budget already works. Blocking Pip, Sol or Hollis's sight in the current layout still leaves a route to their next town, so the required projection excludes those three.

The review targets are ace level to three below on the complete path with Share off, at most five below on the required path with Share off, and at most one above on the complete path with Share on. Corwin's required-path target is Lv. 34 and his complete Copperline path is the design target. The candidate gives Ivo a third Pokémon, Mudbray Lv. 21. Orrin's required path still arrives at Lv. 20, so the complete Kiln Road path is also the design target there.

The first candidate meets the complete Share-off target at Gemma, Isla, Renn and Halda. Tilda and Petra are one level short, and Orrin and Corwin are three short. The Halda complete Share-on path exceeds its cap by one. The required Share-off pair reaches the target at Isla and Halda. It falls short by one at Gemma, two at Tilda and Renn, four at Orrin and Corwin, and seven at Petra. The solo projection reaches Lv. 10 at Gemma and Lv. 36 at Corwin. It reaches Lv. 40 at Petra, which still leaves a six-level gap to Walrein.

I also tested more legal Pokémon in existing parties. Additional slots on Kiln Road and Copperline and modest early adjustments moved the complete Share-off path to **25 at Orrin, 38 at Corwin and 43 at Petra**. The required pair reached 21, 31 and 35, respectively. Halda still reached 35 on the complete Share-on path. The proposed level changes and this larger party trial leave a choice about how much optional EXP to add and what required-path preparation to budget for. [Party-size sensitivity](../../.local/qa/sol-gym-curve-piece2-plan/optional-budget-sensitivity.log)

## First balance candidate

| Stretch | Current trainer and wild ranges | Proposed changes |
| --- | --- | --- |
| Gemma | Route 1 trainers 4–5, Route 2 6–7, cave 8–9. Land 2–4, 4–6 and 7–9 respectively. | Keep Finn's first Rockruff at 4 and the Route 1 floor at 2. Bring Pip to 5 and Lio to 5/6. Bring Route 2's singles to 7–8 and Nella to 8/9. Bring Reeve and Inlet to 9–10 and the cave's common catches to 8–10. Keep Makuhita, Shellos, Wooper and Shroomish accessible before Gemma, with Wooper and the Grass answer available before Binacle. Test the normal trainer path with no deliberate grinding for every starter before settling the changes. |
| Isla | Tidetop trainers 11–12 and land 9–14. Pump House workers 12–13. | Move the trail fights to 12–14 and common Starly and Fletchling catches to 11–13. Try Noll 13, Etta 14 and Nibs 14/13. Keep the three existing required fights and preserve a healing stop between the Pump House and Gym. |
| Tilda | Linn 16, Finn 15/16 and Sedge grass 13–17. Reedwater is optional, with trainers 14–16 and land 13–16. | Try Finn at 17/18 and Linn at 18. Lift Sedge's common Buizel and Tympole to 16–18. Keep Reedwater distinct as a short, lower-pressure optional source of EXP and freshwater catches. Check Fennekin's legal coverage before increasing Fire-resisting opponents further. |
| Orrin | Kiln Road trainers 17–19 and land 17–20. Ivo is required. Juniors are 17 and the ace is 29. Quarry's optional trainers 18–21 and land 17–20. | Try Ivo at 21/21 and give him a third legal, thematically appropriate slot at 21 if the first model and controller run show too little EXP. Move the optional Kiln trainers to 21–24 and common Mudbray or Whismur catches to 20–23. Use the Quarry as a slower optional alternative, with its late two trainers around 22–23. Keep the Gym juniors' matched levels. |
| Renn | Bellmouth office 20–22, Foghorn Walk 22–23 with land 21–24, barge 21–24. Jory, Arden and Breck are required. | Move the office to 24–26 and give Breck 26/27. Put Foghorn trainers around 24–27 and Electrike around 23–26, with Shroomish around 23–25. Keep the Magnet, preserve the fishing alternatives, and verify that an Electric answer for Pelipper and a Grass answer for Palpitoad and Drednaw can join without putting the starter below the party maximum. |
| Halda | Wrackyard trainers 25–27 and land 25–29, relay HQ 26–30. | Leave these bands in the first candidate. The Renn changes will already feed this leg. Retest Venn, Mack, the HQ guard and Rusk before changing any of their levels. Keep day and night land bands aligned. |
| Corwin | Copperline trainers 30–32, land 28–34. Lis is the only required fight. | Try Lis at 34/35, the optional field teams rising from 33 to 37 and common land at 32–36. Keep eligible Boldore and Manectric among the useful catches near Highmoor. Try a third eligible slot for Lis only if the required route still trails badly. Give the player EXP before Corwin without turning the optional trainers on the ridge into gates. |
| Petra | Tower trainers 32–35, Cloudstep trainers 34–38 and land 32–38, Icehouse land 33–39. Moor Road's optional trainers 35–38 and land 34–37. | Try the tower at 37–40, with Hale 37/38 and Lark 38/39. Bring Siv and Tess to 39–41 and raise the optional upper Cloudstep fights selectively to 39–42. Try common Cloudstep wilds at 35–40 and Icehouse at 36–41. Leave Moor Road as lower-pressure optional training and check both routes from the same earned Summit save. Keep cold-weather catch identity and the existing starter parity check. |
| Crown Landing | Coldrun Pass trainers 42–46, Pass Tunnel trainers 44–46 and land 41–45, Finn 44–47. | Keep the post-Glacier bands initially. Recheck Sander and Finn after the Petra retune, then review the new Coldrun and Crown Landing water levels against native Glacier arrivals. Keep the existing rare Gible slot and Lv. 35 gift Lapras. |

## Rod cap candidate

Cap each row at the ace of the first reachable Gym after both its bank and its rod become available. The stage is the later of those two prerequisites. Audit results cover 220 rows, including the separate night tables. Twenty rows first become available after the Gym circuit. The 46 changes all affect the Super Rod. Forty-one use Halda's Lv. 33 cap, including Foghorn Walk, Fogwatch, Dry Dock, Wrackford, Bellmouth and earlier banks reachable by backtracking. Five in Coldrun Village use Petra's Lv. 46 cap because the village opens after the Summit Badge. [Slot-by-slot proposal](../../.local/qa/sol-gym-curve-piece2-plan/candidate-rod-slots.json)

Shift each over-cap band down to its cap while keeping its width where the evolution floor allows it. Use Binacle in twelve slots capped below Barbaracle's Lv. 39 evolution floor. Replace the one pre-Halda Seismitoad slot with Palpitoad because Seismitoad evolves at Lv. 36. Palpitoad can still evolve at Lv. 36, and Barbaracle remains available after Halda. Preserve the native slot weights. Surf remains a post-Glacier method in the model and enters the Crown Landing playcheck. [Audit log](../../.local/qa/sol-gym-curve-piece2-plan/candidate-rods.log)

## Junior evolutions

The review named four evolution cases across six junior trainers. Keep their current levels and party sizes. Rebuild any affected move list from the evolution's Gen 9 learnset and confirm the existing role still reads in battle.

| Junior | Current | Proposal |
| --- | --- | --- |
| Kit | Rolycoly 23 | Carkol 23, threshold 18. Keep the warm-up line and verify its Fire and Rock options. |
| Coil and Mica | Electrike 29 each | Manectric 29 each, threshold 26. Keep their existing Magnemite and Dedenne partners and differentiate the legal movesets. Mica's Dedenne lines still apply. |
| Elsie and Ross | Swinub 39 each | Piloswine 39 each, threshold 33. Keep the snow and priority lesson and verify it against the new moves. Ross's other Pokémon is already the Vanillish named in his line. |
| Neve | Vanillite 39 | Vanillish 39, threshold 35. Keep Sealeo and their Water/Ice matchup. |

Leave Luce's Electrike 27, Iva's Tympole 26 and Kite's Staravia 36 in the first candidate. Their levels are within two of their respective thresholds. Leave Shear's Fletchinder 36, which evolves at 35. Check species-naming dialogue and rendered text for any later swaps.

## Acceptance

Update the live curve inputs and compare required, optional and eight-wild-win routes for both Share settings. The most important early test is a Gemma win at starter parity for all three starters without dedicated grinding, with separate first-attempt and retry results. Run the [six earned starter × Exp. Share configurations](GYM_CURVE_NEON_QA.md) through the existing checkpoints, including native Continue after each Gym and paired required/optional legs after Summit. Log turn-one starter level and party maximum, catches, trainer and wild wins, supplies and whiteouts. Run the pinned legality check and regenerate availability from the final candidate. The planning audit used source data and modeled EXP only.

Apply Claude's approved two-line text when a build next touches the Coldrun guide. It reads “FIGHTING moves crack ICE, but” on line one and “they can't touch FROSLASS.” on line two.

## ROM candidate after review

The candidate implements Claude's approved three-part EXP variant, the six junior evolutions, the rod caps and the Coldrun guide edit. It adjusts 70 parties, adds 20 Pokémon to existing teams and edits 65 land encounter slots. The one optional EXP trim brings Foghorn Kell's pair down to Lv. 26. The complete Exp. Share-on model still projects Lv. 35 before Halda, two above her ace. Claude approved recording that deviation after one trim. The required Exp. Share-off medians before Orrin, Corwin and Petra are 21, 31 and 35. [Final projection](../../.local/qa/sol-gym-curve-piece2/projection.log) · [Exact levels](../../.local/qa/sol-gym-curve-piece2/candidate-levels.json)

Bram's Lv. 36 Gigalith uses Boldore's supported Linking Cord evolution as its single-save method. Quay Supply stocks Linking Cords. The pinned Generation 9 trainer audit reported zero problems. The changed wild rows passed the evolution-floor check, including Palpitoad at Lv. 33 above its Lv. 25 floor. The validator passed 107 maps and generated the updated availability report. The revised Coldrun page and its repeat interaction passed in mGBA. [Trainer legality](../../.local/qa/sol-gym-curve-piece2/legality.log) · [Coldrun dialogue](../../.local/qa/sol-gym-curve-piece2/coldrun-guide.log)

### Gemma parity check

Three muted New Game runs used Exp. Share off. Each scored attempt started with the starter tied for the highest party level. These routes used trainer fights, catches, clinic stops and shop purchases, with zero dedicated wild training wins. The Froakie preparation branch used an earned save before its first Gym attempt.

| Starter | First attempt, starter / party max | Retry, starter / party max |
| --- | --- | --- |
| Turtwig | Lost at 12 / 12 | Won at 12 / 12 after a clinic return and potion restock. |
| Fennekin | Lost at 12 / 12 | Won at 12 / 12. Shellos and Makuhita covered the Rock matchups. |
| Froakie | Lost at 12 / 12 | Lost at 13 / 13 with Lv. 9 Makuhita, then at 14 / 14 after catching Lv. 9 Shellos and beating Reeve and Inlet. Rockruff ended all three attempts. |

The original Froakie driver also ran ten unadjusted retries after its first loss before it was stopped. Its Save and Continue progression and accumulated battle EXP stay outside the preparation branch. Turtwig and Fennekin passed native Continue with the Shoal Badge, Rock Tomb and their party intact, then walked out the Gym door. [Turtwig](../../.local/qa/sol-gym-curve-piece2/gemma-turtwig.log) · [Fennekin](../../.local/qa/sol-gym-curve-piece2/gemma-fennekin.log) · [Froakie](../../.local/qa/sol-gym-curve-piece2/gemma-froakie.log) · [Makuhita retry](../../.local/qa/sol-gym-curve-piece2/gemma-froakie-adapted.log) · [Cave retry](../../.local/qa/sol-gym-curve-piece2/gemma-froakie-cave.log)

ROM SHA-256 `d2c25946fbc186c8fe20bd4dd2c559ec3173ef394d5ce87c951776f4142043fa`. ELF SHA-256 `ffb34733fa458b855fb3c6b2cf5e1b182ec60bd7d70ef097f4454697a28a8910`. [ROM](../../.local/qa/sol-gym-curve-piece2/pokeemerald.gba) · [ELF](../../.local/qa/sol-gym-curve-piece2/pokeemerald.elf)

#### Froakie controller recheck

The revised driver prefers attacks in KO range, checks whether a Potion can outheal the next hit and picks reserves with effective moves. The reruns used the same ROM and Exp. Share off. The Lv. 12 replay started at the original earned Gym save. The separate cave branch restarted from the saved Lv. 13 clinic return with Makuhita, caught a Lv. 11 Shellos, defeated Reeve and Inlet, and learned Water Pulse at Lv. 14. It then saved before Gemma. The branch gained no EXP from defeating wild Pokémon. The two Gemma attempts on that branch were consecutive, with a clinic return and no intervening battles. [Cave preparation](../../.local/qa/sol-gemma-parity/driver-stall-14.log)

| Earned checkpoint | First attempt, starter / party max | Retry, starter / party max |
| --- | --- | --- |
| Lv. 12 Gym arrival | Lost to Rockruff at 12 / 12. | Only the opener was replayed from this checkpoint. |
| Lv. 14 cave branch | Lost to Binacle at 14 / 14 after Makuhita beat Rockruff. | Won at 14 / 14. Froakie's Water Pulse and Quick Attack weakened Rockruff, and Makuhita finished Rockruff and Binacle with Arm Thrust. |

Froakie passed native Save and Continue with the Shoal Badge, Rock Tomb, the defeated-trainer flag and the winning party, then exited the Gym. The win keeps Gemma's approved team and ROM. The six-run matrix will test earned arrivals across the full campaign. [Lv. 12 opener](../../.local/qa/sol-gemma-parity/froakie-12.log) · [Lv. 14 attempts and Continue](../../.local/qa/sol-gemma-parity/froakie-14.log)

### Earned pacing matrix results

Neon ran the six starter and Exp. Share combinations on the candidate ROM above. I verified the ROM and ELF hashes, attempt rows, native save flags and last earned checkpoints. Every configuration won Gemma within two attempts at parity, including both Froakie runs on their second attempt. The Rock Throw fallback remains unused. All six eventually cleared the Pump House, Isla and the Finn rematch at parity. Fennekin with Share off reached Nibs's winning attempt at 17 / 17 after ten logged losses, two of those below parity, and seven Reedcross wild wins to restore parity.

| Configuration | Tilda, starter / party max | Orrin, starter / party max | Last earned badge |
| --- | --- | --- | --- |
| Turtwig, Share off | 18 / 18 loss → 19 / 19 loss | Unreached | Reed |
| Turtwig, Share on | 17 / 17 loss → 18 / 18 loss | Unreached | Reed |
| Fennekin, Share off | 20 / 20 loss → 21 / 21 win | 23 / 23 loss → 24 / 24 loss | Kiln |
| Fennekin, Share on | 19 / 19 loss → 20 / 20 loss | Unreached | Reed |
| Froakie, Share off | 18 / 18 win | 22 / 22 loss → 22 / 22 loss | Kiln |
| Froakie, Share on | 18 / 18 loss → 18 / 18 win | 21 / 21 loss → 22 / 22 loss | Kiln |

The three runs that reached Orrin won only Ivo on the Kiln leg and earned no wild wins there. Froakie with Share on earned zero wild wins in the entire run, making its two losses the clearest match for the required-path review trigger. Tilda stopped three other runs. These results record the tested parties and tactics. They do not establish which Tilda change, if any, would fix the stall. Renn onward and the paired Summit branches remain untested on this candidate. No balance changes were made after the matrix. [Neon report](../../.local/qa/neon-gym-curve-pacing/REPORT.md) · [Evidence audit](../../.local/qa/sol-gym-curve-matrix-review/audit.log)

### Checkpoint recheck candidate

Beck now stands at (23, 28) on Kiln Road and faces east with sight 2. The validator checks that avoiding his sight tiles cuts off every route to Clayturn. Native controller checks triggered his existing battle from both tiles and let an older save with his defeat flag set pass after two successive Continues. Pump House Nibs uses Lv. 14 Whismur with Soundproof, Pound, Echoed Voice and Howl in the former Shellos slot. Whismur takes neutral damage from all three starter types. The pinned trainer legality check found zero problems, and native battle entry showed the expected three Pokémon with each Exp. Share setting. The content validator passed 108 maps. [Smoke checks](../../.local/qa/sol-gym-curve-route-recheck/smoke.log) · [Legality](../../.local/qa/sol-gym-curve-route-recheck/legality.log) · [Validator](../../.local/qa/sol-gym-curve-route-recheck/validator.log)

ROM SHA-256 `71dfd749d0dc09fa321c59116ee2723b11257c9f311dc9e02c4780a979ac4352`. ELF SHA-256 `aeb07ac2534373b1467721c68f43f1a06c6e0e5f27c88fec21b570a9920ffa24`. Both are in `.local/qa/sol-gym-curve-route-recheck/`.

### Tilda exchange diagnosis

The Fennekin Share-on replay on the original matrix ROM lost at 19 / 19 and won its diagnostic retry at 21 / 21. On the loss, Buizel spent three Water Guns on Growlithe, then managed one 14-HP Water Gun against Torkoal before Clear Smog knocked it out. Shellos and Wooper chipped Torkoal before going down. The driver logged a Super Potion selection for Wooper. A repeat of that opener confirmed the bag stayed at six and the heal did not land. Makuhita cleared Carkol, then fell to Numel's Bulldoze with all the Water users down. On the win, Mudbray cleared Growlithe and chipped Torkoal with Bulldoze, Makuhita's Force Palm cleared Carkol, and Shellos saved Water Pulse for Numel and survived at 5 HP. The retry deliberately caught Mudbray under the earlier test policy and cleared the Gym floor trainers. [Fennekin exchanges](../../.local/qa/sol-gym-curve-route-recheck/trace-fennekin-on.log) · [Item readback](../../.local/qa/sol-gym-curve-route-recheck/isolated-fennekin-on.log)

The matrix logged two losses for each Turtwig configuration. Both brought Lv. 17 Buizel. Share off had Lv. 3 Wingull and Lv. 9 Shellos in reserve, while Share on had Lv. 15–16 Wingull and added Lv. 13 Chewtle on retry. Local route replays stopped before Tilda, so I positioned copies of the earned Reed saves in Cinder Quay to isolate the matchups. Those copies arrived at 16 / 16 and 17 / 17, before the original parties added Buizel. Both got past Growlithe and lost to Carkol. Share off let Carkol gain Speed with Rapid Spin and Flame Charge after using up Shellos on Growlithe. Share on chose Quick Attack for 2 HP after Wingull's Water Gun had done 12 HP, then Staravia stayed in to use a resisted Wing Attack on Carkol. These controls show how the earlier parties lose their Water coverage. The original matrix did not record individual exchanges. [Share-off control](../../.local/qa/sol-gym-curve-route-recheck/isolated-turtwig-off.log) · [Share-on control](../../.local/qa/sol-gym-curve-route-recheck/isolated-turtwig-on.log)

Tilda's team stayed in the candidate. The recheck used earned saves at `01-shoal` for Nibs, `02-reed` for Tilda and `03-kiln` for Orrin.

### Earned checkpoint recheck results (`1bad8b1`)

Both ROM and ELF hashes matched. All 21 copied source saves matched their originals byte for byte. The eight branch logs contain 31 target attempts, all at starter parity with the expected Exp. Share setting. Every counted target battle item matched a decrease in the bag. [Neon report and exchanges](../../.local/qa/neon-gym-curve-recheck/REPORT.md)

| Target | Configuration | Attempt 1 | Attempt 2 |
| --- | --- | --- | --- |
| Nibs | Fennekin, Share off | 14 / 14 loss | 15 / 15 win |
| Nibs | Fennekin, Share on | 15 / 15 win | — |
| Tilda | Turtwig, Share off | 18 / 18 loss | 18 / 18 loss |
| Tilda | Turtwig, Share on | 18 / 18 loss | 18 / 18 loss |
| Tilda | Fennekin, Share on | 19 / 19 loss | 21 / 21 loss |
| Orrin | Fennekin, Share off | 24 / 24 loss | 25 / 25 loss |
| Orrin | Froakie, Share off | 23 / 23 loss | 24 / 24 loss |
| Orrin | Froakie, Share on | 23 / 23 loss | 23 / 23 loss |

Both Fennekin runs cleared Pump House Noll and Etta on their first attempt, confirmed Whismur in Nibs's party, and passed native Continue after Pump House. They fought and won three and two incidental wild encounters respectively.

All three Reed branches beat Finn. Both Turtwig parties lacked the Lv. 17 Buizel they had brought to the original matrix and lost all four attempts to Tilda's lead Growlithe. Staravia's Wing Attack repeatedly did about 10 HP while Growlithe built up Attack. Fennekin with Share on reached Torkoal on the retry, with the party's Water coverage already down. The recheck uses a stricter route than the earlier Mudbray diagnostic, which won at the same starter level. These losses establish the result for the tested parties and tactics.

All three Kiln branches beat Beck and Ivo. Compared with the original Orrin attempts, first arrivals rose by one or two levels. All six Orrin attempts reached Loudred, and two beat it before losing to Linoone. The Froakie Share-on opener logged a Potion that left Frogadier at 23 HP after the exchange, down from 40 HP. The driver verified consumption but still allowed some heals to lose HP overall under its faster-attacker exception.

The shortest Sedge Flats and Kiln Road paths crossed no grass. All six campaign branches recorded zero incidental wild battles under the new policy. The final earned checkpoints stayed at Reed or Kiln. Renn, Halda, Corwin, Petra and both Summit continuations remain untested. These results add evidence about the shortest road and the checkpoint parties. A balance decision should account for both the limited preparation and the remaining driver behavior.

### Head-dev call on Tilda and Orrin (Claude, 2026-11-27)

**No tuning yet.** The recheck parties aren't fair parity evidence. They were built under flee-all (both Turtwig parties lack the Lv. 17 Buizel they had in the matrix), and the shortest roads on Sedge Flats and Kiln Road cross no grass, so the drivers met zero wild battles. A real player walks through some grass and catches a partner or two.

1. **Sol writes `docs/phase5/FAIR_PLAYER.md` first.** Beyond the interim rules in MECHANICS.md it sets the route rule (walk the route's natural path through its grass, not the grass-free shortest thread), a catch rule (a party under four members catches the first new species it meets on each route, as a player building a team would), and fixes the heal rule: a heal counts only when the user's HP after the opponent's next hit is higher than without it, with no faster-attacker exception.
2. **Neon re-runs** under that spec from the nearest earned checkpoints before Sedge Flats and Kiln Road (smallest re-run rule), then continues Renn → Petra and both Summit paths.
3. **Tune only if fair play still stalls.** The first lever is Tilda's lead Growlithe (one level lower, or Howl moved later), then Orrin's Loudred. Required EXP comes after that.

**Map note for Phase 7 (Claude):** the shortest Sedge Flats and Kiln Road paths should cross at least one grass band, as Gen 3 routes do. I'll look at it in the polish pass; it doesn't block this re-run.

### Pacing close-out decision (Victor, 2026-11-28)

Neon's fair-player close-out (Renn → Halda → Corwin → Petra → Finn at Crown, one Share-off line per starter) was **paused by Victor** on cost: hand-playing every turn ran 10–15 minutes per Gym cycle per line. Before the pause, every logged battle held starter parity. Fennekin lost Renn's first attempt (Pelipper swept). Froakie cleared Beck and Ivo, lost Orrin's first attempt, and stopped mid Orrin 2. Turtwig lost Tilda's first attempt. The inputs and harness are kept in `.local/qa/neon-pacing-closeout/`.

**Victor chose option 3:**
- No more dedicated pacing runs.
- The League balance pass (the Elite Four, Iona, Rayquaza and Finn's summit team) sets levels from this curve table (Petra 46) and Sol's hand-played checks.
- The open items fold into the Phase 5 campaign walk, which verifies them on one earned playthrough: Finn and Petra balance, the Badge 8 pacing runs, and route/wild re-pacing.
- Tuning happens only if the walk stalls.

Campaign-walk lever 1 (2026-11-28): Renn's Pelipper Water Pulse → Water Gun, after two fair-play losses on the Fennekin Share-off line.

Campaign-walk lever 3 (2026-11-28): Renn's Drednaw Razor Shell → Water Pulse after the ace-answer prep produced 0/20 wins at earned levels and 1/20 after the +3 grind.

## Guide-level EXP budget

**Model proposal for approval.** Target **ace + 2** at battle entry. The complete path is the comparison for that target. It includes all 167 modeled one-time battles through Iona, including optional Gym juniors, the early Tide Caves excursion, all four accessible side routes, the full story-dungeon and late-route trainer rosters, and the optional Lv. 49 Rayquaza encounter. The required reference follows the main story gates. Each line counts one natural crossing of the encounter terrain on its route, including grass cuts and the two required Surf passages. The budget uses earned battle EXP through Iona.

**EXP and parity.** This extends the [Gym EXP model](../../.local/qa/sol-guide-exp/project.py) and the [League reference](../../.local/qa/sol-league-balance/projection.py). The baseline uses Fennekin's Medium Slow line with Exp. Share off to match the harder campaign setting. After the first viable catches, the starter gets credit for about 60% of foes, as in the earlier League reference. It takes more if no lower-level partner can participate. A reserve above the starter is benched at the target. In Meridian's Gen 9 config the starter gets the full scaled award for a foe it participated against if eligible when EXP is awarded, with Share on or off. Share on also gives the starter the scaled half award for eligible foes it never faced. A successful capture triggers the same battle award once.

The 2,000 draws use the pinned species EXP yields, integer level scaling, native encounter rates and slot weights. Terrain steps come from representative paths on the installed layouts, with the native four-step encounter grace and the 60% check on a changed terrain behavior. The catch model uses the first eligible new species per route while below four party members, and one level-up STAB type-answer catch per Gym if a qualifying encounter comes up on that pass. It assumes successful qualifying catches with the earned bag and team wins on one attempt. The baseline assumes ordinary EXP without friendship, trade or item multipliers. This estimates arrival, with actual win rate, supplies and alternate starters left for play checks. The earlier Fennekin evidence came in at Lv. 12 at Gemma and Lv. 28 after Renn prep, within a level of the complete-path medians. [Opening arrival](../../.local/qa/sol-gym-curve-piece2/gemma-fennekin.log) · [Renn prep](../../.local/qa/neon-campaign-walk/REPORT.md)

| Target | Ace | Guide | Required before → after | Complete before → existing slots | Complete after guide-target trial | Proposed source of EXP |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Gemma | 15 | 17 | 6 → 6 | 13 → 16 | 17 | Brackish, Causeway and Tide Caves optional parties. Model adds 2 optional route fights |
| Isla | 19 | 21 | 13 → 13 | 16 → 19 | 21 | Lantern Tunnel and Tidetop optional parties. Model adds 4 optional route fights |
| Finn, Sedge Flats | 18 | 20 | 15 → 15 | 18 → 21 | 22 | Reedwater optional parties |
| Tilda | 24 | 26 | 16 → 16 | 21 → 23 | 26 | Reedwater and Linn on Sedge Flats. Model adds 4 optional route fights |
| Orrin | 29 | 31 | 21 → 21 | 25 → 27 | 31 | Optional Kiln Road parties. Model adds 5 optional route fights |
| Renn | 31 | 33 | 24 → 24 | 29 → 33 | 33 | Carry the earlier gains |
| Halda | 33 | 35 | 27 → 27 | 33 → 35 | 36 | Carry the earlier gains |
| Corwin | 42 | 44 | 29 → 29 | 38 → 42 | 44 | Copperline optional parties and Signal Tower Vera. Model adds 5 optional route fights |
| Petra | 46 | 48 | 33 → 33 | 45 → 48 | 48 | Carry the earlier gains |
| Finn, Crown | 47 | 49 | 36 → 36 | 49 → 51 | 51 | Carry the earlier gains |
| Vane | 48 | 50 | 40 → 40 | 51 → 53 | 54 | Carry the earlier gains |
| Rayquaza (optional) | 49 | 51 | 44 → 44 | 54 → 55 | 57 | Victory Strait and 1F optional parties in the Iona trial |
| Finn, summit | 50 | 52 | 44 → 44 | 55 → 56 | 58 | Headland and Upper optional parties in the Iona trial. Model adds 3 optional route fights |
| Mira | 51 | 53 | 45 → 45 | 55 → 57 | 59 | The lobby has no pre-seat EXP source |
| Anvil | 53 | 55 | 46 → 46 | 56 → 57 | 59 | Mira win |
| Sable | 55 | 57 | 47 → 47 | 56 → 58 | 59 | Anvil win |
| Liss | 57 | 59 | 49 → 49 | 57 → 58 | 60 | Sable win |
| Iona | 59 | 61 | 50 → 50 | 58 → 59 | 61 | Liss win |

The **existing-slots column** is a bounded experiment. It adds at most two Pokémon to an existing optional route trainer, up to four per party, and tests raising existing members by up to two levels within the approach band. It keeps mandatory trainer and Gym teams fixed. It already needs **48 changed parties, 85 added Pokémon and 63 existing Pokémon raised** and still misses Gemma, Isla, Tilda, Orrin and Corwin as well as Liss and Iona. In the five early gaps the broad wild test adds just tens to low hundreds of starter EXP at native rates. The current comparison with Share on still leaves Gemma at 13, Tilda at 22, Orrin at 26 and Corwin at 41. A starter taking 80% of foes with Share off puts those four at 13, 22, 26 and 41.

The **guide-target trial** works forward from Gemma, tries existing optional parties first, then wild levels, and budgets fresh optional fights where the selected existing-party limits still leave a gap. Under those limits it meets every complete-path median, with some runs still arriving a level short. It changes **39 existing parties**, adding **68 Pokémon** and raising **63**. Four land slots rise by two levels apiece. Lantern Tunnel Geodude and Roggenrola move from 8–10 to 10–12, and Tide Caves Shellos and Tidetop Budew move from 9–11 to 11–13. The trial also needs **23** new optional battles. Their parties are legal species and evolution-floor templates for costing new slots. Final matchup, moveset and placement review would follow approval. The installed trainer count and cap both sit at **1,016**. This would require an explicit trainer-ID and save-flag allocation decision.

**League impact.** Current complete-path arrival is **Lv. 55 at Mira and Lv. 58 at Iona**. The guide-target trial reaches **59 / 59 / 59 / 60 / 61** for the **51 / 53 / 55 / 57 / 59** aces. It puts Mira's entrant **8 levels above her ace** because all extra training has to come before the League. Starting Mira at exactly 53 and crediting the starter with EXP for every Elite Four knockout projects Lv. 57 at Iona. With zero EXP from the optional Rayquaza encounter, the guide-target trial reaches Lv. 60 at Iona. With the current teams, a high-friendship multiplier from Petra also raises the complete-path median to Lv. 60 at Iona. I recommend holding the League data and the late EXP top-up for curve review before approval. The opening-through-Corwin budget also needs a placement and ID decision before it can ship. The first changes would land in Brackish, so that branch would need an earned checkpoint before Route 1. [Rayquaza sensitivity](../../.local/qa/sol-guide-exp/rayquaza-sensitivity.log)

[Per-target XP, percentiles and sensitivity runs](../../.local/qa/sol-guide-exp/medians-final.log) · [Final guide-target trial](../../.local/qa/sol-guide-exp/finalize.log) · [Exact party and encounter inputs](../../.local/qa/sol-guide-exp/guide-target-trial.json) · [Route and trainer inventory](../../.local/qa/sol-guide-exp/inventory.log)

### Uniform route-level variants

Median starter levels from 2,000 Share-off draws per path and variant. A adds one level and B adds two to route trainer parties and wild bands from after Isla through Petra's approach. Gym teams, Finn, Vane and post-Petra data keep their current levels. [Full results and checks](../../.local/qa/sol-guide-exp/uniform-variants.log)

| Target | Guide | Required before → A → B | Complete before → A → B |
| --- | ---: | ---: | ---: |
| Tilda | 26 | 16 → 16 → 16 | 21 → 21 → 21 |
| Orrin | 31 | 21 → 21 → 21 | 25 → 25 → 25 |
| Renn | 33 | 24 → 24 → 24 | 29 → 29 → 30 |
| Halda | 35 | 27 → 27 → 27 | 33 → 33 → 33 |
| Corwin | 44 | 29 → 30 → 30 | 38 → 39 → 39 |
| Petra | 48 | 33 → 34 → 34 | 45 → 45 → 46 |
| Finn, Crown | 49 | 36 → 36 → 36 | 49 → 49 → 49 |
| Vane | 50 | 40 → 41 → 41 | 51 → 52 → 52 |
| Rayquaza (optional) | 51 | 44 → 44 → 44 | 54 → 54 → 54 |
| Finn, summit | 52 | 44 → 45 → 45 | 55 → 55 → 55 |
| Mira | 53 | 45 → 45 → 46 | 55 → 55 → 56 |
| Anvil | 55 | 46 → 46 → 46 | 56 → 56 → 56 |
| Sable | 57 | 47 → 47 → 47 | 56 → 56 → 57 |
| Liss | 59 | 49 → 49 → 49 | 57 → 57 → 57 |
| Iona | 61 | 50 → 50 → 50 | 58 → 58 → 58 |

### Decision on the guide level (Victor, 2026-11-28)

The current curve stays, and the route levels don't change. On the complete path, normal play arrives near the ace: a few levels under it early, and above it from Crown onward. That matches Emerald, where guides expect a little grinding to reach 2–4 levels above the ace. The campaign walk tests each target at ace + 2, then ace + 4 (CAMPAIGN_WALK.md §7). Neither the guide-target budget nor the uniform +1/+2 variants are adopted: the variants raise arrivals by at most one level.

## Money economy check

The League kit costs **92,000 Pokédollars**. The complete path can afford it with **69,610 left**. The required path is **58,664 short** after restocking and would have only 64,336 even with zero spending. The League Lobby Mart and Crown Landing Late Market both sell the entire kit at the same prices. At checkout, 30 Hyper Potions at 1,500 cost 45,000, 15 Revives at 2,000 cost 30,000, 5 Full Restores at 3,000 cost 15,000, and 5 Full Heals at 400 cost 2,000. [Lobby stock](../../game/data/maps/MeridianLeagueLobby/scripts.pory) · [Crown stock](../../game/data/maps/MeridianCrownLandingMarket/scripts.pory)

The ledger uses the current guide EXP paths through summit Finn, with **161 complete-path or 41 required-path trainer wins**. The pinned engine pays four times the last listed Pokémon's level times the trainer class's base, with a base of 5 when unspecified. A single double-battle trainer pays twice and a two-opponent battle pays each trainer's share. These totals assume one win per trainer, no whiteouts and a money multiplier of 1. Both paths start with 3,000, included in cash but excluded from earned income. Rayquaza pays zero. The gift audit found no scripted cash awards before the lobby. [Prize ledger](../../.local/qa/sol-money-economy/ledger.log)

| Checkpoint | Complete earned | Of which treasure sales | Complete spent | Complete cash | Required earned (prizes) | Required spent | Required cash |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Gemma | 4,372 | 0 | 200 | 7,172 | 1,564 | 400 | 4,164 |
| 2. Isla | 11,376 | 1,000 | 900 | 13,476 | 4,776 | 2,500 | 5,276 |
| 3. Tilda | 18,898 | 1,250 | 4,400 | 17,498 | 7,464 | 6,000 | 4,464 |
| 4. Orrin | 26,570 | 1,250 | 7,900 | 21,670 | 12,164 | 9,500 | 5,664 |
| 5. Renn | 46,034 | 2,750 | 11,400 | 37,634 | 17,728 | 13,000 | 7,728 |
| 6. Halda | 63,366 | 2,750 | 14,900 | 51,466 | 24,548 | 16,500 | 11,048 |
| 7. Corwin | 83,902 | 2,750 | 18,400 | 68,502 | 30,428 | 20,000 | 13,428 |
| 8. Petra | 133,082 | 8,750 | 21,900 | 114,182 | 40,012 | 23,500 | 19,512 |
| Crown, after Finn and the Mart, before Hush | 147,910 | 8,750 | 29,400 | 121,510 | 42,828 | 31,000 | 14,828 |
| League Lobby, before kit | 188,010 | 14,750 | 29,400 | 161,610 | 61,336 | 31,000 | 33,336 |

- **Treasure.** The complete path sells Tidetop's Pearl (1,000), Reedwater's Tiny Mushroom (250), Old Quarry's Stardust (1,500), Moor Road's Star Piece (6,000), Hush Trench's Big Pearl (4,000) and hidden Pearl (1,000), and Drowned Gauge B1F's Pearl (1,000). The required-path baseline skips treasure stops. Taking the Big Pearl alone cuts its shortfall to 54,664. Taking all 7,000 of treasure on main-path maps cuts it to 51,664. The current placements contain no Nuggets. Medicines, TMs and held items stay in the bag for use.
- **Spending.** Budget up to five of the strongest HP medicine per Gym, with no carryover between Gym restocks. Buy Potions at Saltwick for 200 and Super Potions for 700 at Reedbud, Cinder, Bellmouth 1F and Fogwatch, the nearest stocked shop for Gyms 5–8. The lab's three Potions and Wren's two Super Potions offset both paths' purchases. The complete path also uses the Brackish Potion and the Lantern Tunnel and Tidetop Super Potions. The catch projection averages about four catches on complete and six on required, including type answers. Two throws per planned catch and one optional Rayquaza throw on complete fit the lab's ten Poké Balls and Nora's three survey Great Balls. Ball spending is zero with those gifts. If the required path skips Nora, two extra Poké Balls cost 400 at Saltwick, Reedbud, Cinder or Bellmouth, or two Great Balls cost 1,200 at Crown. The ledger also budgets five Hyper Potions at Crown for use before the lobby. It assumes no purchased Repels on the natural encounter passes. Two optional Max Repels from Crown add 1,800.
- **Campaign walk.** Neon arrived with 1,392 on ROM `326d570d…`. From the winning pre-Renn save, the logs reconcile to 608 starting cash + 48,588 in prizes − 33,400 in purchases − 14,404 in whiteout losses. The prize total matches the required-route segment from Renn through the lobby plus the optional Tavis fight (1,880). The walk then received its kit directly. [Walk report](../../.local/qa/neon-campaign-walk/REPORT.md) · [Renn restock](../../.local/qa/neon-campaign-walk/batches/leg1-prep/fennekin-off/prep/restocks.jsonl) · [Kit log](../../.local/qa/neon-campaign-walk/leg7_prep_vickit.log)
- **Smallest change if the required path must fund the full kit.** Add a one-time 60,000 League supply allowance to the existing summit Finn win event, payable before the Lobby Mart. That covers the modeled gap with 1,336 left and keeps battle levels and shop prices fixed. At current sell prices it would take 12 Nuggets or 15 Big Pearls to cover the same gap. A Lv. 50 Gentleman pays 4,000, and a Lv. 50 Rich Boy pays 10,000. The complete path already funds the kit.

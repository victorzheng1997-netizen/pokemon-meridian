# Gym curve piece 2 audit

Planning baseline `d824abf`, with the [piece 1 Gym parties](../BADGE_LEVEL_CURVE.md). The proposed levels below are starting points for the first balance candidate. Install S3 first so land, Surf and rod levels can be reviewed together. Use the [mechanics standards](../standards/MECHANICS.md) and keep Gym leader teams, progression gates and trainer identities stable through this pass.

## What the current game awards

I ran the existing Gen 9 EXP calculation on the registered parties and default land slots, replacing the old expansion projection's hypothetical parties with the built route. The table shows the higher median level of two Medium Slow Pokémon after starting both at Lv. 5. The model rotates the participant per knockout, assumes each listed battle is won, and samples 2,000 runs with eight ordinary wild wins per stretch. It omits catches that replace a team member, losses, extra training, optional side routes, fishing and Surf. It assigns wins to a fixed roster, so it cannot certify starter parity or show that a particular starter wins. [Projection inputs](../../.local/qa/sol-gym-curve-piece2-plan/project.py) · [Full projection](../../.local/qa/sol-gym-curve-piece2-plan/projection.log)

| Gym | Ace | Required, Share off | Required, Share on | All main-route trainers and juniors, off | All main-route trainers and juniors, on |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gemma | 15 | 8 | 9 | 12 | 13 |
| Isla | 19 | 14 | 15 | 15 | 17 |
| Tilda | 24 | 17 | 18 | 19 | 21 |
| Orrin | 29 | 20 | 22 | 22 | 24 |
| Renn | 31 | 23 | 25 | 26 | 29 |
| Halda | 33 | 27 | 29 | 31 | 34 |
| Corwin | 42 | 30 | 33 | 35 | 38 |
| Petra | 46 | 34 | 37 | 40 | 44 |

The narrowest EXP routes are the opening, the run to Orrin and the climb to Corwin. Halda already has four mandatory fights in Wrackyard and the relay HQ. Her full path with Share on puts the modeled pair one level above Manectric. A regional level increase would add EXP to the stretches where the current budget already works. Blocking Pip, Sol or Hollis's sight in the current layout still leaves a route to their next town, so the required projection excludes those three.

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

Check the rod level bands against their earliest reachable bank and obtained rod. Test whether a catch from the Bellmouth Good Rod or Wrackford Super Rod jumps too far ahead of its Gym stretch before changing those bands. S3 Surf unlocks after the Glacier Badge, so leave it outside pre-Gym EXP projections and use it when checking the first Crown Landing arrivals.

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

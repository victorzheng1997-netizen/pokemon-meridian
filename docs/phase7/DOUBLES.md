# Route double battles (Phase 7 piece 3, as built 2026-11-30)

Victor asked for 12 paired-trainer double battles across the route maps, plus a few spots where two trainers see the player at once ([ROADMAP decision 2](../ROADMAP.md#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor)). Claude built the 12 pairs on 2026-11-30, taking over Sol's piece and doing the object placement as map composition. ROM `39d9bcce94b43a11`.

## The pairs

| Route | Pair | Class | Team | Tiles, facing, sight |
| --- | --- | --- | --- | --- |
| Route 2 (Causeway) | BEA & BEX | Twins | Marill 8, Wingull 8 | (31,10) (32,10), up, 1 |
| Tidetop Trail | JUNE & JOE | Sis & Bro | Taillow 13, Lotad 13 | (30,14) (31,14), up, 1 |
| Reedwater Loop | LEO & LARA | Young Couple | Lombre 15, Surskit 15 | (30,9) (31,9), down, 1 |
| Sedge Flats | ODA & ELLA | Sr. & Jr. | Mudbray 18, Wooper 17 | (38,11) (39,11), down, 1 |
| Old Quarry Road | DOT & DASH | Twins | Roggenrola 21, Carkol 21 | (18,12) (19,12), down, 2 |
| Kiln Road | ABE & ROSE | Old Couple | Numel 23, Growlithe 23 | (17,37) (18,37), down, 2 |
| Foghorn Walk | CORA & JED | Young Couple | Electrike 25, Linoone 25, Pelipper 26 | (30,14) (31,14), down, 2 |
| Copperline | GWEN & GUS | Sis & Bro | Boldore 34, Manectric 35, Corvisquire 35 | (30,13) (31,13), up, 1 |
| Moor Road | HUGH & MAE | Old Couple | Gligar 36, Loudred 36, Swellow 37 | (20,40) (21,40), up, 2 |
| Cloudstep Path | IDA & EDIE | Sr. & Jr. | Vanillish 39, Piloswine 40, Staraptor 40, Talonflame 40 | (52,13) (53,13), down, 2 |
| Coldrun Pass | SIF & SUNA | Twins | Vanillish 43, Sealeo 43, Abomasnow 44, Piloswine 44 | (14,13) (15,13), down, 2 |
| Hush Trench | NIA & NILS | Sis & Bro (swimmers) | Sealeo 43, Lanturn 44, Floatzel 44, Pelipper 44 | (10,28) (11,28) in the water, down, 3 |

- **Levels and teams.** Every team sits at or below the levels of that route's existing trainers, so the starter parity rule holds. Teams grow from two Pokémon to four along the journey.
- **Species.** All are regional and appear in the wild on or near that route.
- **Moves and abilities** are the engine's defaults for the species and level. `scripts/qa/check-trainer-legality.py` reports 0 problems for all 12 trainers.
- **AI.** Pairs from Foghorn Walk on use the same AI flags as the late route trainers (Check Bad Move / Try To Faint / Check Viability). Earlier pairs use the default AI, like their routes.
- **Placement.** Each pair stands beside the main path, facing it, so the path stays open after the battle. Both trainers see the player, and each has their own intro line. They share a defeat line, a "bring two Pokémon" line and their own post-battle line. Sprites follow Emerald's pairs: twins, an expert couple for the old couples, a picnicker and camper or two swimmers for siblings, a woman and girl for Sr. and Jr., and a man and woman for young couples.

## How it works

- **Trainer IDs.** There are 12 new IDs, `TRAINER_MERIDIAN_DOUBLE_*`, numbered 1029–1040. `TRAINERS_COUNT_EMERALD` rises to 1041. The parties are in `src/data/trainers.party` with `Double Battle: Yes`. Each object runs `trainerbattle_double`.
- **Defeat flags.** Both Meridian trainer-flag banks are full, and default IDs above 1028 would land inside bank 1. So `GetTrainerDefeatFlag` maps each pair explicitly, as it already does for the Farwater and rig trainers. The flags are 12 Emerald story flags that a scan showed only unreachable Hoenn maps set: `0x8C`, `0x8D`, `0x9E`, `0x9F`, `0xA0`–`0xA4` and `0xAA`–`0xAC`, aliased as `FLAG_MERIDIAN_DOUBLE_*`.
- **Vs. Seeker rematches.** Sol built them on 2026-11-30 (`9850bf0`, ROM `dc9070fb`). There are 31 rematch parties, IDs 1041–1071 in tier order. The first seven pairs get three tiers and the last five get two, since those routes come later. Defeat flags are `0x3E8`–`0x406`, and the new Continue stamp is `0x4FA`. Causeway and Foghorn share save slot 99 using separate bits, so the save layout stays at 100 bytes. A visible pair makes one response roll between them. Sol also fixed the pinned `trainerbattle_rematch_double` macro, which skipped the two-usable-Pokémon check.
  - **Tested in mGBA:** wins at Causeway (Dock), Copperline (Glacier) and Foghorn (Champion), with the starter tied for the highest level. Also the one-usable-Pokémon refusal and 18 legacy save cases, including pending warps and repeat Continue.
  - **Hush Trench follow-up:** on ROM `9ce22a99`, both swimmers started their Glacier-tier double rematch while the player was Surfing. Both wins paid ₽1,080 and survived two native Continues. A forced whiteout to Nils returned the player to Crown Landing Clinic at (7, 5), healed the party, cleared the invitation and preserved the original win without granting a rematch win. Save and two Continues passed after the loss. The scripted checks used a disposable eight-badge save and are in `.local/qa/sol-p7-balance-b/rematch-check.py`.
  - **Checked by reading the code only:** the other eight pairs' rematches.

## Tested in mGBA

`.local/qa/claude-p7-doubles/doubles_check.py` (logs `run1.log`–`run4.log`) and `reedwater_walk.py`, run on the postgame save.

**What each check does:** the player stands just outside one trainer's sight line, then takes a real step into it. The check expects a double battle (`gBattleTypeFlags` bit 0) against the right trainer ID. Then, with the pair's defeat flag set, the same step must start no battle. That proves the new flag mapping.

**Results:** all 12 pairs pass both checks. The battles aren't played out, under the no-hand-play rule.

**Test inputs:**
- The player is placed by writing the save-block location, saving and Continuing.
- Some maps move a Continued player:
  - Sedge Flats, Kiln Road and Moor Road move the player within the same map, so the test walks over.
  - Reedwater Loop hangs on Continue after that teleport. The test instead walks in from Reedbud, then does a real save and Continue on Reedwater Loop. That works, so the hang comes from the teleport, not the game.
- On Moor Road and Reedwater Loop, the route trainers along the walk are marked beaten.

**Not tested:**
- playing a pair battle to the end and the prize money;
- the "bring two Pokémon" refusal with a one-Pokémon party;
- walking every pair's sight line from both directions;
- a fresh-save pacing run. The pairs add XP, so Neon's next pacing run should include them.

## Left open

- **Two-trainer sight lines.** Emerald starts a double whenever two single trainers spot the player at once. Hush Trench already has one such pair (KERR and MARRIS). Adding more means moving existing trainers, so it goes to the map polish (pieces 17–23), where each route gets re-scored anyway. Victor approved this on 2026-11-30.
- **Vs. Seeker rematches for the pairs.** A full pacing run and the Hush Trench Champion tier are still open.

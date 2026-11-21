# Salvage barge gameplay wiring

[Approved zoning](ZONING.md) · [Layout handoff](BARGE_LAYOUT.md)

## Registration and travel

| Map | Group 75 index | Layout | Dimensions |
| --- | ---: | ---: | --- |
| Dry Dock | 32 | existing | 28 × 30 |
| Salvage Barge Deck | 80 | 866 | 18 × 12 |
| Salvage Barge Hold | 81 | 867 | 20 × 14 |
| Wrackford Gym | 34 | existing | unchanged |

| Departure | Input and destination |
| --- | --- |
| Dry Dock slot 0 at (18, 23) | Up to Deck slot 0 at (0, 11) |
| Deck slots 0 and 2 at (0–1, 11) | Down to Dry Dock slot 0 at (18, 23) |
| Deck slot 1 at (16, 2) | Right to Hold slot 0 at (18, 2) |
| Hold slot 0 at (18, 2) | Right to Deck slot 1 at (16, 2) |

Dry Dock gains three rows beneath its original layout. The berth clue and Finn keep their original cells. Wrackford Gym gains two trainer events. Existing map IDs and Gym warp slots are preserved. Neither barge map has wild encounters.

## Report and save states

- With the report clear, Finn and the old cable clue point to the barge. The hold loads the four closed crate words from the layout handoff. They block the device bay while leaving the stair and optional trainer reachable.
- Defeating Breck opens the bay. Reading the canister at (0, 2) sets evidence flag `0x270`. Finn compares the evidence to the gauges and files the existing report `0x3C`. The Gym winch still requires that report.
- An old save with the report already filed can tour the barge. The crew are absent, the bay is open, and the canister has already been copied. The visit leaves evidence and trainer flags as saved.
- Legacy Dry Dock and Gym positions keep their original coordinates. Native and pending-warps use the existing Continue paths. The new maps register fallback coordinates (2, 11) on the deck and (17, 2) in the hold.

## Trainers

| Trainer | ID | Defeat flag | Team | Role |
| --- | ---: | --- | --- | --- |
| Breck | 931 | `0x49B` | Loudred 22, Binacle 23 | Required |
| Tove | 932 | `0x49C` | Magnemite 21 | Optional |
| Hob | 933 | `0x49D` | Makuhita 22 | Optional |
| Gann | 934 | `0x49E` | Carkol 24 | Optional |
| Iva | 935 | `0x49F` | Tympole 23 | Optional Gym junior |
| Orla | 936 | `0x4A0` | Wingull 23, Marill 24 | Optional Gym junior |

## Candidate evidence

- ROM SHA-256 `097f656fecbb710cde778ff3cc4b46ab5ac4aa78392bc625275d5e783980e0cf`
- ELF SHA-256 `f7ac2c7e492bbc93680d7cda5f97a9e16d9d762f351b8b760f2cfd10cbbf0b9b`
- Both files are in `.local/qa/badge5-sol/barge-staging/candidate/`. Log and capture names below are relative to its parent.
- `story.log` and `winch_without_report.log` cover all warp slots, the crate gate in both states, the device from both reading cells, Continue with evidence before reporting, Finn's handoff and the approach to Renn without either junior. The winch stays closed with evidence alone.
- `whiteout.log` covers healing at Wrackford Clinic and retrying Breck after an actual defeat. `optional_fights.log` covers all five optional sight battles and persistence.
- `legacy-baseline.log` and `legacy-candidate.log` cover four native and four pending-warp saves on the prior Fogwatch ROM and the candidate. All eight kept the same position, party, Bag, money and story state through Continue, in-game Save and repeat Continue.
- `validation.log` covers 82 maps, `legality.log` reports zero trainer legality problems, and `assemblies.log` contains the same nine hedge advisories. The generated availability table is unchanged. Whole-map renders are in `renders/`.
- `scenes.log` records camera captures around the gangway, deck mats, closed and open gate, and device bay. Claude's review covers independent visual inspection and scores.

## Badge 5 pacing

Six mGBA runs used earned parties and set Exp. Share in the native Options menu. Starter and party maximum matched at turn one of both target battles. All six beat Breck on their first attempt and bypassed the optional fights. Renn's existing team stayed at Lv. 25/25/27. In each combination we verified the Dock Badge and Water Pulse TM after a Renn win, then saved and confirmed both rewards on Continue.

| Starter | Exp. Share | Breck level / party max | Winning Renn level / party max | Route to the verified rewards |
| --- | --- | --- | --- | --- |
| Grotle | Off | 23 / 23 | 23 / 23 | First-try win on the initial run and the post-report replay |
| Grotle | On | 23 / 23 | 23 / 23 | First-try win on the initial run and the post-report replay |
| Braixen | Off | 24 / 24 | 25 / 25 | First-try win initially, second try on the replay |
| Braixen | On | 25 / 25 | 26 / 26 | Third-try win initially, first try with a trained Manectric holding Magnet on the replay |
| Frogadier | Off | 23 / 23 | 26 / 26 | Four losses at Lv. 23–24, then a first-try win after 25 wild wins in the preparation replay |
| Frogadier | On | 23 / 23 | 26 / 26 | Four losses at Lv. 24–25, then a first-try win after nine wild wins in the preparation replay |

Both Frogadier wins used a Lv. 26 Manectric holding Foghorn Walk's Magnet. Frogadier also trained to Lv. 26 for starter parity. Braixen started behind a teammate in the older earned checkpoint and won 13 wild battles with Exp. Share off or 19 with it on to reach parity before Breck. The disposable Braixen start cleared only the old report and bridge bits to replay the replacement quest. The original saves, parties and levels were preserved.

The original `<starter>-<mode>.log` files show both battle checkpoints. `turtwig-*-post-report.log`, `fennekin-*-post-report.log`, and `froakie-*-trained.log` cover the verified reward and repeat Continue runs. The reward replay corrected the walker to advance Renn's post-battle dialogue after the battle result.

# Release sweep findings

The merged list from the [release sweep](SWEEP_PLAN.md). Each finding has a severity (S1 blocker to S4 polish), an owner, a status and the fix commit.

## Claude's early bug pass (2026-12-06)

Vic asked for a bug sweep before the full three-model sweep. Claude ran it alone on **FB40** (ROM `6a39a1ff`, source `fd569eac`). It covers the parts that don't need Neon's bots or a playthrough: the automatic checks, the script and data audit, and the event geometry. The three-model sweep still runs later as planned.

**What ran, and the result:**

| Check | Result |
| --- | --- |
| `check-text.py` | 4,405 records, 0 hard errors |
| `check-trainer-legality.py` | 0 problems |
| `validate-content.py` | pass, 177 maps |
| `save_lock.py check` | pass |
| `check-links.py` | 0 broken |
| `check-softlocks.py --escape` | pass, every Gym and directed exit |
| Event geometry, every Meridian map: people, signs, hidden items, item balls and triggers against height, collision and reachability from every warp, connection, scripted warp and Fly spot | 0 real problems. 26 flags, all scripted gates (Copperhold Gym relays, Relay HQ doors, Windbreak Gallery circuits) or legendary step triggers, already proved in play |
| Fly spots (18) and heal spots (14) | all land on a free, walkable cell |
| Trainers facing a wall | none |
| Gifts with a full Bag, party or PC | every gift checks the result |
| Static encounters: caught, fainted and fled | every one handled |
| Story flags read but never set | none. Every flag on the list is set by a trainer win, an item pickup, Fly or a legacy-save migration |
| Item balls and hidden items sharing a flag | none by mistake. The three Lab starters and the two Copperline clues share one on purpose |
| Shop prices | one item at ₽0 (C-001) |
| Key items given twice | one (C-001) |

The audit scripts are in `.local/qa/sweep/claude/` (`geo.py`, `scripts_audit.py`). They move to `scripts/qa/` in sweep step 0, after Sol is told.

| ID | Map | Severity | What's wrong | Owner | Status |
| --- | --- | --- | --- | --- | --- |
| C-001 | MeridianSleetfoldClinic, MeridianBellmouthGym | S3 | The Escape Rope is a reusable key item in this engine, and the Saltwick nurse gives one. Sleetfold Clinic sold it for ₽0, and a Bellmouth Gym item ball held a second one. | Claude (small fix in Sol's files, Vic's "just fix obvious" rule) | Fixed in FB41: Sleetfold sells a Max Repel instead, and the Gym ball holds a Super Repel. Flag and script names kept for save stability. |
| C-002 | MeridianCopperline | S4 | The feather and torn-net clues before the Wingull rescue live in temporary state, so leaving the route before bracing the winch resets them. Re-reading both clues is all it takes, so it's no softlock. It's the same pattern Vic hit at Relay HQ. | Sol | Logged for Vic. Vic is past it on his run. |

## Three-model sweep, map part (2026-12-10)

The sweep ROM is FB85 (SHA-256 `b9a1f983…`). Every one of the 181 maps had two blind looks (362 score rows; see [SWEEP_MAPS.md](SWEEP_MAPS.md)), and Sol ran the automatic scans across all of them. The raw files are `.local/qa/sweep/{claude,sol,neon}/findings.md`.

**Scores.** No map scored below 8 from either reviewer. Only one map had reviewers 2 or more points apart: Kiln Road (R: Neon 9, Sol 7). I re-reviewed it, and Sol is right. The PP Up at (1,28) can't be reached, so R is 8 until it moves (M-01). Every other map keeps its `MAP_AUDIT.md` score. Fixed maps are re-scored after the fix build.

**Scanner advisories.** Sol's step 1 list has 2,996 cells: 577 known, 2,415 advisory and 4 confirmed. The advisories went to the map reviewers as hints. Only the cells a reviewer confirmed by eye or in mGBA are listed below. The rest stay advisory and aren't fixed.

**Merged map findings.** IDs start with M so they don't clash with the 12-06 pass. The results of the fix build are in the table under this one.

| ID | From | Map | Cell | Sev. | What's wrong | Owner | Plan |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M-01 | S-001, Sol re-review | Kiln Road | (1,28) | S2 | PP Up with no normal approach: its only neighbour (0,28) is cut off | Sol (event) | Move the ball to reachable ground on the west side. The flag stays the same, so Vic's save is unaffected |
| M-02 | C-001, N-009, S-004 | Windbreak Mast Yard | (13,14) | S3 | Terminal box `3D9` draws over the player's head | Claude | Make the box's top layer covered, as on the native Fortree gate box |
| M-03 | S-002, S-003 | Copperline | (14,12), (12,15) | S3 | `0x322` and `0x321` above walkable cells draw over the head | Claude | Same layer fix, or a native alternative |
| M-04 | N-001 | Cinder Quay | (35,5–7) | S3 | One-column hedge fragment against the Gym wall, with a dead-end pocket | Claude | Fold it into a full native hedge edge or into lawn |
| M-05 | N-002 | Reedbud Gym | (8,1) | S3 | A stray blue `0x215` breaks the top rail | Claude | Use the matching rail piece |
| M-06 | N-003, N-012 | Home, Breakwater Rival House, Saltwick Brine House, Cinder Crew House, Coldrun House 6 | (0,1), (8,1) or (3,1) | S3 | Littleroot 1F stair-rail post and cut sink window left in one-floor houses | Claude | Use plain wall at the rail post, and the whole window or plain wall at the sliver |
| M-07 | N-010 | Sleetfold | (15,11), (16,12) | S3 | Two broken pine joins in the grove | Claude | Native tree-edge pieces |
| M-08 | N-011 | Cloudstep | (35,8), (81,11) | S3 | Stray `2FD` breaks the east cliff edge, the same fix as Coldrun Pass (53,5) | Claude | `2D8` |
| M-09 | N-013 | Headland Ledge | (3,10–27); six boulders | S3 | A sliver of sky shows along the west cliff edge, and the terrace boulders sit on sand squares | Claude | Close the edge column. Use grass-backed boulders |
| M-10 | N-014 | Drowned Gauge B2F | (14–15,2) | S3 | Console pieces stacked over a second console row | Claude | Native single console unit |
| M-11 | C-002 | Hush Trench | (2–15,31–40), (24–29,31–49) | S4 | Hard rectangular Dive patches and two stray one-row strips | Claude | Round the outlines as in Victory Strait. Check the Dive spots under the strips |
| M-12 | C-003 | Windbreak Mast Yard | (16,13) | S4 | The east gate post doesn't match the west one | Claude | Mirror the west post |
| M-13 | C-005 | Salvage Barge Deck | (0,5–6), (17,8), (0–1,11) | S4 | Shapes cut off at the map edges | Claude | Check them against the native Abandoned Ship deck and trim |
| M-14 | N-015 | Coldrun Icehouse | (10,18) | S4 | Brown dirt exit mat on snow | Claude | Snow exit mat |
| M-15 | N-016 | Crown Landing Battle Hall | (11,1) | S4 | Back-wall mismatch `211→208` | Claude | Matching wall piece |
| M-16 | N-004 | Reedcross East House | (9,4) | S4 | The urn sits on shaded tatami, but the tile above it is unshaded | Claude | Match the shading |
| M-17 | N-007 | Kiln Road | (0,48) | S4 | Tree-top halves have different collision (`c1e0` / `c0e3`) | Claude | Match the pair |
| M-18 | N-005, N-006, N-017, N-018; Sol's V 8 on interiors | 10 houses | rooms | S4 | Copied house layouts with bare rugs, which feels repetitive across towns | Claude | Optional: vary furniture in the repeated houses (Vic's call on scope) |
| M-19 | C-004 | Route 16 | (18–31,5–40) | S4 | Flat forest block | Claude | Optional: notch the west edge |
| M-20 | N-019 | Gull's Rest Harbor | border cells | S4 | Six advisories where the Frontier layout is cropped | none | Accepted: native Frontier crop |
| M-21 | S-2997 | Fogwatch Home West | (8–9,1) | S4 | A forced Continue strands the player behind the plants (diagnostic only) | none | Accepted: you can't reach those cells in play |

Done already: N-008 (the Cinder B1F corner notch) shipped in FB85.

**Map fix results (FB86 candidate, 2026-12-10).** The candidate ROM `de7c11a8…` was built from `70ccf726` plus these layouts. Neon's blind check of the changed maps comes before any map counts as closed.

| ID | Result |
| --- | --- |
| M-01 | Fixed by Sol in `70ccf726`. The PP Up moves to (2,25), with the same local ID, flag, script and elevation. Sol walked both approaches on FB85. |
| M-02 | Fixed. Mossdeep `0x3D9` now has a covered top layer, so the box draws under the player. |
| M-03 | Fixed. Fortree `0x321` and `0x322` now have covered top layers. |
| M-04 | Fixed. The hedge stack is gone. (35,4) and (35,5) are lawn. (35,6) has to stay solid, because otherwise you can walk around the Kiln Road block before Badge 3 (Sol caught this with the validator). It is now a grass-backed boulder `0E0`, which goes with the rocks beside it. |
| M-05 | Fixed. Row 1 at x7–11 reads `213 214 215 216 217` over `21B–21F`, the native Fortree top assembly. |
| M-06 | Fixed. There's plain wall at the rail post (`26E 216 205` down x0), and `21E` sits above each sink. Coldrun House 6 shares Saltwick Brine House's file, so it's fixed too. |
| M-07 | No change. On a second look the pine joins use native tree-edge pieces and read fine. |
| M-08 | No change. `2FD` is the correct SE corner piece at both cells. |
| M-09 | Fixed. The cliff sides are swapped to the correct edges (`072` at x5 and `070` at x9, rows 13–19), and the six boulders are grass-backed `0E0`. The west sky sliver at x3 stays as is: it's the custom edge already held at G 8. |
| M-10 | Fixed. (14,3) and (15,3) are the native console base `26B 26C`. |
| M-11 | No change. These are the current tiles you ride, so they're gameplay. They use Emerald's straight-band current style (Pacifidlog `283`/`284`). |
| M-12 | No change. `04D` then `04E` is the native fence end cap. |
| M-13 | No change. The edge pieces are native Abandoned Ship deck pieces. |
| M-14 | No change. Emerald has no snow exit mat. Shoal Cave's ice room uses a ladder. |
| M-15 | No change. The wall piece reads correctly in game. |
| M-16 | Fixed. (9,4) is the shaded `2B4`. |
| M-17 | No change. The pair sits on the map edge, where collision doesn't matter in play. |
| M-18 | Fixed (Vic approved). Coldrun Houses 2, 4, 5 and 8 used to share a file with a house in another town. Each now has its own file (Sol rewired the patch in `70ccf726`): grey Coldrun carpet in 2 and 4, the hut rearranged in 5, and the tile floor rearranged in 8 without the bare rug. Sleetfold House 1 uses the native Dewford-style mat room. Sleetfold House 2 and Fogwatch Home West are rearranged around a long table. Doors, warps and NPC cells are unchanged. A flood fill reaches every floor cell and every NPC from the door. |
| M-19 | Fixed (Vic approved). There are two clearings in the Route 16 forest: x24–28, rows 18–22 and x26–29, rows 28–32. |
| M-20, M-21 | Accepted, as planned. |

Checks on the candidate: validator 0 (181 maps, gates through Coldrun Gym), text 0, save lock rewritten for the changed walkability. The wall scan matches FB85 exactly. The head-clip scan no longer lists Mast Yard or Copperline. The carry-over uses an FB85∩FB86 intersection lock.

## Three-model sweep, bug part and close-out (2026-12-10)

**Sources.**
- Sol's 3a script and data audit: 0 new findings.
- 3b bots (Neon on FB85): 0 confirmed game bugs. Sol fixed three bot issues in `6ff435de`, and all 22 Escape Rope cases now pass.
- Neon's fresh-eyes Acts 1 and 2: N-020 to N-029.
- Act 3: Claude's check without battles (Vic's call, because he had already played and tuned Act 3).
- 3d words pass: `e0d388a8`.

| ID | Sev. | Finding | Decision | Fix |
| --- | --- | --- | --- | --- |
| N-020 | S3 | Reedbud's welcome sign pointed west to Tidetop Trail | Fix | `c151b25e`: it now says REEDCROSS VILLAGE |
| N-028 | S3 (Neon said S2) | Renn, Halda, Corwin and Petra gave the badge only on a second talk. Vic hit this on his own run | Fix | `7e25916e`: native Won scripts, with the old second-talk path kept for older saves |
| N-023 | S4 | Checking the Reedbud drum before the Pump House meant walking back to it for the receipt | Vic approved | `cf277545`: Merrit hands over his copy. New flag `FLAG_MERIDIAN_REEDBUD_DRUM_INSPECTED` (0x9E6) |
| N-029 | S3 | An all-Water team hits a wall at Halda's Electric Gym | Vic approved a hint only | `cf277545`: the Copperhold Hiker names Ground types and Wrackyard's grass. No level change |
| N-021 | S3 | Grind before Isla | Vic approved grass, but it's not needed | Reedcross already has 34 grass cells, with the same levels as Tidetop. Neon's driver missed them |
| N-022, N-024, N-026, N-027 | S3 | Grinding before Gemma, Marin (twice) and Orrin, plus a long Orrin battle | No change (Vic) | Vic tuned these levels on his own run, and the scripted driver plays worse than a person |
| N-025 | S4 | The Tidetop twins sit on the main lane | No change | Placement Vic approved 12-06 |
| 3d | S4 | Engine casing and leftover Clinic wordings | Fix | `e0d388a8` |

**Step 5 regression (Sol, FB86, `.local/qa/sweep/sol/fb86/REPORT.md`).**
- **Game bugs:** no new ones, and no S1. Both S2s are closed: S-001 (the PP Up) and N-028 (the badges).
- **Scans:** 2,996 → 3,024 suspect cells (+39, −11), all from the planned edits. Head clips went from 14 to 11. There are no new seam, warp, sight-line or height findings.
- **Touch bot:** 1,360 cases. The 154 raw failures repeat FB85, apart from one note verified by hand.
- **Continue bot:** 1,080 samples, 0 failures. A native Surf replay covered Ferry Run.

**Final sweep ROM:** FB86, SHA-256 `8410230414a841e4a59463993b87620fdd47a62474cb2d501bf4e4c44287118a` (sha1 `374a252a`), source `db1a70b4`. Its checks:
- validator: 181 maps;
- save lock;
- text;
- trainer legality;
- smoke;
- carry-over of Vic's save, using an FB85∩FB86 intersection lock;
- the guide and both browser sweeps, with 0 problems.

This is the input to the release package.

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

**Merged map findings.** IDs start with M so they don't clash with the 12-06 pass. All of them are open.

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

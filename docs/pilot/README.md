# Kiln Road to Foghorn Walk pilot

The [pilot parties](teams.party) use the pinned Gen 9 move and ability data. The route and field office teams are registered in the original Meridian flag bank. Rue and Kit are still drafts. Mara, Olin, and Leda keep their original IDs and teams. New parties have no held items or custom IVs or EVs.

| Location | Trainers in order | Placement brief |
| --- | --- | --- |
| Kiln Road | Ivo (888), Beck (889), Nell (890), Sal (891), Edda (892) | Ivo guards the rock cut on the main road. The other four are optional, around the cut, clay yard, haul road, and kiln turnout. |
| Bellmouth Gym | Mara (existing), Rue (893), Kit (894) | All three optional. Rue on a side practice lane. Kit at the last signal station. Keep Orrin's normal route readable. |
| Sluice field office | Moss (895), Jory (896), Tamsin (897), Wick (898), Arden (899) | Jory and Arden on the route to the vault. The other three optional. See the [scene draft](FIELD_OFFICE.md). |
| Foghorn Walk | Olin (existing), Alba (900), Eno (901), Bess (902), Kell (903) | All five optional. Alba watches the cliff road. Olin is at the western end, Eno and Bess at the overlooks, and Kell near the east-end shelter. |
| Wrackford Gym | Leda (existing) | Retain the existing junior. Count her battle as optional before Renn in the curve. |

Use the Sluice Worker class, Emerald Sailor front pic and standard Sailor encounter cue for all five crew. The Gym juniors practice the matchups Orrin uses. Mara demonstrates sound moves, Rue leads with a fast Flying type, and Kit uses Hone Claws before the Linoone matchup. The route and office fights introduce Ground, Water, and Electric coverage without changing Gym teams. The office needs clear return access to Bellmouth Clinic.

## Arrival model

Run `python3 scripts/level-curve.py --pilot --exp-share off`, then repeat with `--exp-share on`. The model starts each team at Lv. 20 after Tilda, rotates one participant per knockout, and carries Orrin's battle experience into the office and Foghorn Walk. The wild scenarios use eight wins per stretch in its default land table. Reported levels are medians across 2,000 runs.

| Party and route | Orrin, off | Renn, off | Orrin, on | Renn, on |
| --- | --- | --- | --- | --- |
| Pair, required fights only, zero wild wins | 20/20 | 21/21 | 20/20 | 22/22 |
| Pair, all trainers, zero wild wins | 21/21 | 24/24 | 22/22 | 25/26 |
| Pair, all trainers, eight wild wins | 22/22 | 25/25 | 23/23 | 27/27 |
| Trio, all trainers, eight wild wins | 21/21/21 | 23/24/24 | 22/22/22 | 26/26/26 |

Keep Orrin's Lv. 23 ace and Renn's Lv. 27 ace for the first playtest. With sharing off, a pair taking optional fights arrives within two levels of each ace. With sharing on, a pair taking every fight and eight wild wins reaches ace level. Test matchup difficulty in mGBA with all three starters once maps and placements are ready. The model estimates experience and does not simulate battle decisions, faints, items, or matchup difficulty.

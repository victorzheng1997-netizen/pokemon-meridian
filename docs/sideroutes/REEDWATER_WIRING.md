# Reedwater Loop gameplay handoff

Reedwater Loop is an optional return path between Tidetop Trail and Reedbud Town after the Reed Badge. Map 75 in group 75 uses layout 861, General + Slateport, Route 119 music, and region map cell (9, 11). The current ROM SHA-256 is `522fd884de1b44ad675cbaefd0c5469596597d91773bfbd9c6255915b2ffa315`. [Layout handoff](REEDWATER_LAYOUT.md) · [Zoning](ZONING.md) · [Current ROM](../../.local/qa/reedwater-sol/rev3/pokeemerald.gba)

## Connections and saves

| Approach | Edge cells | Connection | Arrival |
| --- | --- | --- | --- |
| Tidetop Trail | (40–41, 31) | Down, offset 36 | Loop (4–5, 0) |
| Reedwater west | (4–5, 0) | Up, offset −36 | Tidetop (40–41, 31) |
| Reedbud Town | (12–13, 31) | Down, offset −60 | Loop (72–73, 0) |
| Reedwater east | (72–73, 0) | Up, offset 60 | Reedbud (12–13, 31) |

The wardens at (5, 4) and (72, 4) hide on `FLAG_BADGE02_GET`. Before the badge, each approach reaches its sign and eight grass-free lane cells, then returns to the originating map. The signposts remain solid. The new connections append to both arrays. Existing warps, object IDs, and save coordinates are stable. The two mouths open 14 formerly blocked cells. Older saves outside the new entrances use the same coordinates, including pending Continue warps. The Loop’s fallback landing is (42, 10).

## Encounters and rewards

| Event | Cell | Registration |
| --- | --- | --- |
| Fisherman Moss | (14, 17) | Trainer 922, defeat flag `0x91F`. Wooper Lv. 14 and Tympole Lv. 15. One-tile sight north, ending before the deck transition. |
| Fisherman Pike | (61, 16) | Trainer 923, defeat flag `0x493`. Shellos Lv. 15 and Buizel Lv. 16. One-tile sight west along the tip. |
| Picnicker Sana | (56, 9) | Trainer 924, defeat flag `0x494`. Lotad Lv. 15 and Budew Lv. 16. Her one-tile sight leaves row 11 open. |
| Bug Catcher Nico | (20, 7) | Trainer 925, defeat flag `0x495`. Surskit Lv. 14 and Venipede Lv. 16. |
| Net Ball | (8, 4) | Pickup flag `0x269`. |
| Ether | (73, 19) | Pickup flag `0x26A`. |
| Hidden Tiny Mushroom | (39, 19) | Pickup flag `0x26B`. |

Land encounters use the stock 12-slot selector at rate 18, with Lv. 13–16 marsh species and 1% Budew. The Old Rod table is 70% Wooper (Lv. 12–14) and 30% Tympole (Lv. 13–15). The table also supplies the native Good and Super Rod slots. [Regional availability](../AVAILABILITY.md)

## Deck layering and verification

The wiring and first deck checks below used ROM `2f3b7c42…7eff`. The cap recheck used the current ROM. [Earlier ROM](../../.local/qa/reedwater-sol/final/pokeemerald.gba)

The north rail covered the player’s head while its deck used the default sprite priority. The revised layout raises the rows beneath the rail and pier caps to elevation 4 and uses elevation 0 for the adjoining transitions. The fishing tips and fisher sight tiles keep elevation 3. The same fix applies to the Tidetop bridge and upper Reedbud sluice deck. The installed binaries and compiled ROM match the revised handoff hashes. [Before](../../.local/qa/reedwater-sol/candidate/bridge-clipped-north.png) · [After](../../.local/qa/reedwater-sol/final/bridge-right-10-38.png) · [Layout verification](../../.local/qa/reedwater-sol/final/layouts.log)

- Controller inputs checked each Reedwater mouth from both directions before and after the badge, both bridge rows in both directions, the bank walk, and both pier tips. A native save made on the bridge on the previous ROM continued on the raised deck at the same coordinates with the corrected priority. [Walk](../../.local/qa/reedwater-sol/final/route_walk.log) · [Deck checks](../../.local/qa/reedwater-sol/final/bridge_review.log)
- All four trainer sight battles, wins, repeat dialogue, and saved defeat flags were exercised with a disposable late-game party. An earned Reed Badge save walked past Sana without a fight and encountered wild Lotad in the grass. The Gen 9 legality check found zero issues. [Battles](../../.local/qa/reedwater-sol/final/battles.log) · [Bypass and encounter](../../.local/qa/reedwater-sol/final/bypass_and_grass.log) · [Legality](../../.local/qa/reedwater-sol/final/legality.log)
- Native casts landed Old Rod encounters at both tips. The Good and Super Rod also landed on the west and east tips respectively. Each of the three rewards handled a full pocket, a successful retry, and a native Continue. [Fishing](../../.local/qa/reedwater-sol/final/fishing.log) · [Pickups](../../.local/qa/reedwater-sol/final/loot.log)
- Older native and pending-coordinate saves beside both new mouths and the Lantern Tunnel cut continued twice with their party, Bag, money, and story flags intact. The content validator passed all 76 maps. Its west pier border advisory was checked in mGBA, where the pond has a visible bank and hedge. The assembly scan found no new candidates on the three changed maps. [Save tests](../../.local/qa/reedwater-sol/final/old_saves.log) · [Validation](../../.local/qa/reedwater-sol/final/validation.log) · [West pier](../../.local/qa/reedwater-sol/final/west-platform.png)

The trainer runs exercise the events and flags. Story pacing and the full starter × Exp. Share matrix are outside this optional route’s checks. Claude’s independent map scores follow the gameplay handoff.

## Walkable cap recheck

Revision 3 raises the walkable caps to elevation 4 and uses elevation 0 on the approaches. The installed and compiled binaries match the handoff. mGBA checks crossed the stub, cap, and raised deck in both directions at the west pier (14, 13), east pier (61, 13), and Reedbud sluice (20, 15). Each showed the full player sprite. An older native save made on each cap continued at the same coordinates with the corrected priority and preserved progress through another Save and Continue. The Old Rod still worked at both tips, with Good and Super Rod spot checks also passing. The content validator passed all 76 maps and the assembly scan matched the earlier result. [Cap walks and saves](../../.local/qa/reedwater-sol/rev3/caps.log) · [West pier](../../.local/qa/reedwater-sol/rev3/west-pier-southbound-20.png) · [East pier](../../.local/qa/reedwater-sol/rev3/east-pier-southbound-15.png) · [Reedbud sluice](../../.local/qa/reedwater-sol/rev3/reedbud-sluice-continue-2-20.png) · [Fishing](../../.local/qa/reedwater-sol/rev3/fishing.log)

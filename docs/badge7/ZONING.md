# Badge 7 zoning: the longer Copperline, Windbreak Village and the Highmoor Gym juniors

**Status:** Victor approved this batch on 2026-11-23. He first picked option A (a Day Care in Windbreak), then moved the Day Care earlier, to a new building in **Clayturn Town** between Gyms 3 and 4 (see [Day Care](#day-care-clayturn-town)). Windbreak's third door is a house. Claude drafted it from the maps at `b661b6c`, Sol's earlier late-Gym proposal ([late-gyms](../pilot/late-gyms/README.md)) and the curve drafts in [`expansion-curve.json`](../pilot/expansion-curve.json). Rows marked **Sol** are proposals that Sol confirms or replaces before reserving IDs. This is the first batch of Slice 4 (Badges 7–8 in the [expansion plan](../EXPANSION_PLAN.md#order-of-work)).

## Slice 4 in three batches

Slice 4 is too big for one approval, so it follows Slice 3's pattern of one packet per batch. Each batch is built, walked and scored before the next starts.

| Batch | Pieces | Why this order |
| --- | --- | --- |
| **Badge 7 (this packet)** | Longer Copperline, Windbreak Village, Highmoor Gym juniors | The main road to Corwin; the curve counts these fights before Corwin. |
| **Badge 8** | Three-floor Signal Tower, longer Cloudstep Path, Coldrun Gym juniors | The curve counts the tower crew and Cloudstep before Petra. |
| **Moor Road** | The optional ridge side route between Bellmouth City and Highmoor Town | A large optional route. It has to open from the Highmoor end after the Summit Badge, so nobody can use it to skip Badges 5–6. |

**Save safety in this batch.** Copperline grows only to the east, so no existing coordinate, warp slot, map ID or flag moves. The only rewired seams are Copperline's east edge and Highmoor's west edge, which both lead to Windbreak Village instead of each other. No walkable cell becomes blocked. No saved position should need migrating. Old saves standing on either side of that seam are in the checks below.

## Copperline (route, Copperhold City → Windbreak Village)

Today it's 42 × 26. The path leaves Copperhold, climbs the west bank, crosses Finn's footbridge and leaves east to Highmoor at rows 8–10. It has one trainer, Bram. Emerald-scale mid routes are 40 × 60–80 or about 80 × 20, with 5–8 trainers.

| Item | Plan |
| --- | --- |
| Map | 42 × 26 → **about 84 × 26**, General + Fortree (unchanged). The new columns are added on the **east**, past the bridge. Columns 0–41 keep their coordinates, and the bridge, Finn, the Wingull, the winch, the Hard Stone, Bram and the signs stay where they are. |
| Seams | The `down` −24 seam with Copperhold stays the same. The `right` seam moves to the new east edge and leads to Windbreak Village. Today's east exit (x 41, rows 8–10) becomes ordinary trail continuing east. |
| Gate | The repaired bridge is the gate. Everything new sits east of it, so a pre-rescue save can't reach it. |
| Landmark | A storm-scoured ridge trail: wind-bent trees, a rocky saddle and a signed lookout over the river gorge. |
| Layout | The main trail runs east along the ridge, dipping once through a grass pocket. An optional lookout spur (Rho) has a visible destination and comes back to the same trail. |
| Trainers | **8 in total.** Bram stays (optional, high side). Lis is **required** on the public lane after the bridge, with room to turn back. Rho is optional at the lookout. **Sol:** five more optional trainers from the curve drafts (Boldore/Rookidee 30 up to Gligar/Swellow 32), one of them required if the curve still wants `required_drafts: 1`. |
| Items | **Sol:** one visible item at the lookout and one hidden item. |
| Wild | The new grass shares Copperline's existing table: Manectric Lv. 32–34 and Boldore Lv. 30–33, which are the counters Sol's late-Gym note wants visible before Corwin. |
| Polish carried in | Claude's open item, the river seam into the north woods, gets fixed while Copperline's layout is open. |
| North star | Claude redraws Copperline's longer footprint and adds Windbreak Village as playable on the [peninsula map](../maps/meridian-region-plan.svg). The coastline doesn't change. |

## Windbreak Village (new through-town)

The [settlement design](../GYM_FREE_SETTLEMENTS.md#windbreak-village--copperhold-city-to-highmoor-town): ridge residents stack a low stone screen around a public shelter, with a bench and an exposed viewpoint. Residents talk about the weather and the bridge crew. Highmoor covers healing, battle and the receiver story.

| Item | Plan |
| --- | --- |
| Map | **About 32 × 24**, new. Claude picks the tileset during layout. Candidates are General + Slateport (matching Highmoor's buildings) or General + Fallarbor (rural houses). Either way, the houses use native exteriors the tileset can load. |
| Seams | **West:** Windbreak's left edge ↔ Copperline's new east edge. **East:** Windbreak's right edge ↔ Highmoor's left edge (rows 13–15). Today's Copperline ↔ Highmoor link is replaced, so both of Highmoor's approaches get old-save checks. |
| Main lane | One obvious public lane, west to east. Both exits are readable from the shelter. |
| Landmark | The stone windbreak around an open-air shelter with a bench, a route board and a lookout over the crossing. |
| Doors | **3**, which meets the 3–5 target for through-towns: three houses. Interiors come from native layouts (`LAYOUT_HOUSE1`/`HOUSE2`), as for Copperhold's. |
| Residents | **About 8 outdoors**, within the 6–10 target. The lines cover the bridge rescue, the storm and the trail ahead, and change after the Summit Badge. Ambient lines can be Neon drafts from an exact brief, then edited by Claude for voice. |
| Healing | None. Highmoor Clinic is one seam away. The route board points to it. |

## Day Care (Clayturn Town)

Victor moved the Day Care earlier on 2026-11-23, because Gym 7 is late for one. Most main-series games put it around the second or third Gym: Emerald's Route 117 and HGSS's Route 34 both sit just before Gym 3. FRLG's Four Island is the late outlier.

| Item | Plan |
| --- | --- |
| Where | **Clayturn Town**, between Gyms 3 and 4, in a **new building** on the town lane. The four existing cottages, their residents and their warp slots don't change. |
| Interior | Neon's draft of `LAYOUT_ROUTE117_POKEMON_DAY_CARE`, keeping the native counter and couple cells so the engine's Day Care scripts work. |
| Mechanics (**Sol**) | Use the engine's native Day Care and Egg flow. Sol checks it against the Gen 9 standards (AGENTS.md rule 18), including whether a deposited Pokémon should gain experience per step. Later generations removed that, and an early Day Care makes it matter more. |
| Cost | Clayturn is a finished town scored 8+. The new building is a small layout change. Claude walks Clayturn again and re-scores it, and old saves in Clayturn get a check. |

## Highmoor Gym juniors

- Nila stays. Add **4 optional juniors**, Finch, Shear, Kite and Eider, which makes 5. That meets the 4–5 target for Gyms 6–8. **Sol:** their teams from [`expansion-juniors.party`](../pilot/expansion-juniors.party).
- Claude places them in lanes the player can avoid, inside the existing 20 × 19 Gym. The west and east levers must stay reachable without a forced fight, and a clear path to Corwin stays open. No walkable cell changes.

## ID reservations

Sol was out of budget, so on 2026-11-23 Victor had Claude reserve these as the next append-only IDs. Sol audits them after its reset. Each one was checked as unused in the prepared engine at `1618b2e`.

| Map | Group 75 index | Layout |
| --- | ---: | ---: |
| Windbreak Village | 88 | 874 |
| Windbreak House A | 89 | 875 |
| Windbreak House B | 90 | 876 |
| Windbreak House C | 91 | 877 |
| Clayturn Day Care | 92 | 878 |

| Trainer | ID | Permanent defeat flag |
| --- | ---: | --- |
| Copperline Lis (required) | 949 | `0x4AD` |
| Copperline Rho | 950 | `0x4AE` |
| Copperline draft A | 951 | `0x4AF` |
| Copperline draft B | 952 | `0x4B0` |
| Copperline draft C | 953 | `0x4B1` |
| Copperline draft D | 954 | `0x4B2` |
| Copperline draft E | 955 | `0x4B3` |
| Highmoor Gym Finch | 956 | `0x4B4` |
| Highmoor Gym Shear | 957 | `0x4B5` |
| Highmoor Gym Kite | 958 | `0x4B6` |
| Highmoor Gym Eider | 959 | `0x4B7` |

`TRAINERS_COUNT_EMERALD` becomes 960. Defeat flags come from the second Meridian bank (`0x493 + id − 923`).

| Flag purpose | ID |
| --- | --- |
| Copperline lookout item | `0x278` |
| Copperline hidden item | `0x279` |

Existing flags are reused unchanged: `FLAG_MERIDIAN_COPPERLINE_RESCUE`, `FLAG_MERIDIAN_COPPERLINE_BRACE`, `FLAG_MERIDIAN_COPPERLINE_HARD_STONE` and `FLAG_BADGE07_GET`. The Day Care uses the engine's own save data, so it needs no new flag.

## Checks

- **Copperline:**
  - the Copperhold seam in both directions;
  - pre-rescue and post-rescue saves on both banks;
  - an old save standing at the old east exit (x 40–41, rows 8–10);
  - the lookout spur and its return;
  - the river seam fix.
- **Windbreak Village:**
  - both seams in both directions;
  - old saves on Highmoor's west edge (rows 13–15) and on Copperline's old east edge;
  - all doors and their returns;
  - the walk to Highmoor Clinic and back.
- **Clayturn Day Care:**
  - the new door and its return;
  - old saves standing in Clayturn and inside each cottage;
  - deposit, withdraw and Egg pickup, then Save and a repeat Continue;
  - Claude's re-walk and re-score of Clayturn.
- **Highmoor Gym:**
  - every junior's sight line;
  - both levers;
  - the path to Corwin with every junior unbeaten;
  - a loss and a win.
- **Pacing:**
  - earned runs for all three starters, with Exp. Share off and on;
  - starter parity logged at turn one of Lis and Corwin;
  - the shortest route first, then every optional fight if Victor approves.
- **Standard checks:** the validator, Gen 9 legality, the assembly scan, and Claude's mGBA walk with scores for every changed map.
- **Order:** Copperline first, then Windbreak Village and its interiors, then the Gym juniors, all on shared fixtures.

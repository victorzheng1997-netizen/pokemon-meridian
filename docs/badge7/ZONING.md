# Badge 7 zoning: the longer Copperline, Windbreak Village and the Highmoor Gym juniors

**Status:** Victor approved this batch on 2026-11-23 with **option A** (Windbreak's third door is a Day Care). Claude drafted it from the maps at `b661b6c`, Sol's earlier late-Gym proposal ([late-gyms](../pilot/late-gyms/README.md)) and the curve drafts in [`expansion-curve.json`](../pilot/expansion-curve.json). Rows marked **Sol** are proposals that Sol confirms or replaces before reserving IDs. This is the first batch of Slice 4 (Badges 7–8 in the [expansion plan](../EXPANSION_PLAN.md#order-of-work)).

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
| Doors | **3**, which meets the 3–5 target for through-towns: two houses and one more building (see the Day Care option). Interiors come from native layouts (`LAYOUT_HOUSE1`/`HOUSE2`), as for Copperhold's. |
| Residents | **About 8 outdoors**, within the 6–10 target. The lines cover the bridge rescue, the storm and the trail ahead, and change after the Summit Badge. Ambient lines can be Neon drafts from an exact brief, then edited by Claude for voice. |
| Healing | None. Highmoor Clinic is one seam away. The route board points to it. |

**Day Care option (Sol and Victor).** The expansion plan says to "put Day Care at a nearby through-town". Windbreak is the first through-town after the mid-game, and Emerald's Day Care sits on a quiet route near a small town.
- **A (approved):** the third door is a Day Care, using the engine's native Day Care and its Egg flow. It gives the village a reason to come back. **Sol** checks breeding against the Gen 9 standards, because AGENTS.md rule 18 applies.
- **B:** the third door is a third house, and Day Care waits for Crown Landing or another through-town.

## Highmoor Gym juniors

- Nila stays. Add **4 optional juniors**, Finch, Shear, Kite and Eider, which makes 5. That meets the 4–5 target for Gyms 6–8. **Sol:** their teams from [`expansion-juniors.party`](../pilot/expansion-juniors.party).
- Claude places them in lanes the player can avoid, inside the existing 20 × 19 Gym. The west and east levers must stay reachable without a forced fight, and a clear path to Corwin stays open. No walkable cell changes.

## ID reservations (Sol)

These are proposals. Sol reserves and audits the final IDs.

| Kind | Need | Next free, if appended |
| --- | --- | --- |
| Maps in group 75 | Windbreak Village plus 3 interiors | Indices 88–91, layouts 874–877 |
| Trainers | Lis, Rho, 5 Copperline drafts, Finch, Shear, Kite, Eider: 11 | 949–959 (capacity runs to 1015) |
| Flags | 2 Copperline items, plus any Windbreak gift | From `0x278` |

Existing flags are reused unchanged: `FLAG_MERIDIAN_COPPERLINE_RESCUE`, `FLAG_MERIDIAN_COPPERLINE_BRACE`, `FLAG_MERIDIAN_COPPERLINE_HARD_STONE` and `FLAG_BADGE07_GET`.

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
  - with option A, deposit, withdraw and Egg pickup, then Save and a repeat Continue;
  - the walk to Highmoor Clinic and back.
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

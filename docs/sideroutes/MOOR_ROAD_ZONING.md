# Moor Road zoning (Slice 4, batch 3)

**Status:** Victor approved this packet as drafted on 2026-11-24. He also extended the Badge 7–8 arrangement, so Claude reserves the IDs and wires the route, and Sol audits afterward. He approved a Neon job to draft the six teams. This is the third and last packet of [Slice 4](../badge7/ZONING.md#slice-4-in-three-batches). Claude drafted it from the maps at `58903aa`, the [side-route rules](../REGION_PLAN.md#side-routes) and the [two earlier side routes](ZONING.md). Sol is low on budget until about 2026-11-26. If Victor extends the Badge 7–8 arrangement, Claude reserves the IDs and wires the route, and Sol audits them and makes the balance calls afterward. Rows marked **Sol** are proposals that Sol confirms or replaces at that audit.

## What it is

Moor Road is the optional **ridge return** between Highmoor Town and Bellmouth City. It's an open upland of rough grass, rock outcrops and peat-dark tarns that drops off the ridge south of Highmoor toward Bellmouth's harbor. Today the main journey runs the long way round, through Foghorn Walk, Fogwatch, Wrackford, Wrackyard, Copperhold, Copperline and Windbreak. Moor Road closes that loop once the player has the Summit Badge, as a two-way shortcut with its own trainers, items and encounters.

**Why the Summit Badge, and why from the Highmoor end:** Bellmouth is reached at Badge 4 and Highmoor after Badge 6. If the road opened from Bellmouth, a Badge 4 player could walk to Highmoor and skip Wrackford and Copperhold. So the road opens only from the Highmoor end, after Corwin. The Bellmouth end stays latched until the player first walks down from the moor, which is the same pattern as Old Quarry Road's tunnel latch.

## Placement

Bellmouth's north edge is the harbor, so the road leaves Bellmouth to the **west** and climbs north to Highmoor's **south** edge. That matches the peninsula map, where Highmoor sits north-west of Bellmouth.

| Item | Plan |
| --- | --- |
| Map | New, about **44 × 80** (General + Fortree, Route 119/120's moorland vocabulary). Claude confirms the tileset after the assembly research. The padded size, 59 × 94 = 5,546, is well under the 10,240 limit. |
| Highmoor Town | About (20–21, 21–28) change from trees to a path lane between the pond and the pink outcrop. Highmoor gains a `down` connection. No existing walkable cell changes. |
| Bellmouth City | About (0–2, 21–22) change from trees to path, continuing the west end of the main street. Bellmouth gains a `left` connection. No existing walkable cell changes. |
| Moor Road connections | `up` to Highmoor and `right` to Bellmouth. Claude sets the exact offsets with the layout handoff. Moor Road's east edge above the Bellmouth seam is solid ridge or trees. |
| Highmoor gate | A moor warden stands in a one-cell gate a few rows inside Moor Road's north end. Before the Summit Badge he says the moor is closed in the storm. With the badge, he steps aside, like the Reedwater wardens. There's no grass before the gate. |
| Bellmouth latch | A drovers' gate a few cells inside Moor Road's east seam stays latched until the player reaches it from the moor side. From Bellmouth it reads as clearly closed, with a sign: "MOOR ROAD. Gate latched from the moor side." After the first unlatch, the route is two-way. |

## The route

| Item | Plan |
| --- | --- |
| Landmark | **The tarn stones:** a ring of standing stones on a rise above a dark moorland tarn, about halfway down. It can be seen from the main track above and below it. |
| Layout | One main track winds south from the warden's gate, past the tarn stones, then down a broken ridge in two steps to the latched gate and Bellmouth's street. Optional pieces: a rough-grass flat with a hidden item, a high spur to an outlook over Bellmouth's harbor, and the tarn's far bank. Every branch returns to the same track. No field moves are needed. |
| Ledges | One-way ledges are allowed only where the track also has a walkable way back up, so the route stays two-way. |
| Trainers | **6, all optional**, about Lv. 35–38, like Cloudstep. They're moor folk and walkers: a drover, a hiker, a bird watcher and a pair at the tarn. **Sol:** the final teams and classes. Neon can draft them with legality evidence, if Victor approves that job. |
| Items | 2 visible items, one on the outlook spur and one at the tarn stones, and 1 hidden item in the rough-grass flat. **Sol:** which items. The warden gives nothing. |
| Wild | A moor land table at Lv. 34–37 in the rough grass. Candidates from the roster: Gligar, Staravia/Staraptor, Mudbray/Mudsdale, Boldore and Corvisquire. **Sol:** the exact table. The Machoke pocket stays out, by Sol's call. |
| Residents | The warden, plus one sign at each end and a sign at the tarn stones. |
| North star | Claude draws Moor Road on the [peninsula map](../maps/meridian-region-plan.svg) as a thin side-route line from Highmoor south-east to Bellmouth, and adds it to the map description. The coastline doesn't change. |

## Save safety

- The only changes to existing maps are two tree-to-path lanes, in Highmoor and Bellmouth. No walkable cell becomes blocked. No warp slot, sign, NPC or existing seam moves.
- Moor Road is a new map, so no old save can stand on it.
- **Old saves to check:** one standing in Highmoor beside the new lane, and one in Bellmouth on the west end of the street. Both should load in place and see the new lanes, with the warden's gate and the latched gate closed until the badge or the latch.

## ID reservations

Claude reserved these on 2026-11-24 as the next append-only IDs. Each was checked as unused in the prepared engine at `58903aa`: group 75 holds indices 0–94, and flags `0x27F`–`0x282` are `FLAG_UNUSED`.

| Kind | IDs |
| --- | --- |
| Map | group 75 index **95**, layout **881** |
| Trainers | **976–981** (bank 2 defeat flags `0x4C8`–`0x4CD`), so `TRAINERS_COUNT_EMERALD` becomes 982 |
| Flags | `0x27F` for the Bellmouth latch, `0x280`–`0x282` for the three items |

The Highmoor gate reuses `FLAG_BADGE07_GET`. The warden steps aside with a temporary object flag, like the Reedwater wardens.

## Checks

- **Gating:**
  - Before the Summit Badge, Moor Road can't be entered from Highmoor or from Bellmouth.
  - After the badge, Bellmouth's latch can only be opened from the moor side.
  - After the latch, the route works in both directions.
  - The validator gets stage checks for all three states.
- **Seams:** both seams in both directions, with camera-edge captures. The closed latch and the warden's gate must read as closed from the town side.
- **Content:**
  - Every trainer can be skipped on the main track.
  - Each branch returns to the track.
  - The items and the hidden item stay collected after Continue.
  - The wild table works in the rough grass.
- **Old saves:** in Highmoor and Bellmouth, as above.
- **Standard checks:**
  - the validator, Gen 9 legality and the assembly scan;
  - Claude's mGBA walk and scores for Moor Road, plus re-scores for Highmoor and Bellmouth, since both edges change;
  - Neon's D-pad walk.

## Order of work

1. **Research.** Neon researches the native moorland assemblies in Routes 119, 120 and 114 under the standing approval for this slice: tall-grass edges, rock outcrops, tarn shores, ledges and standing-stone candidates.
2. **Layout.** Claude composes Moor Road and the two lanes, renders them, and fixes them to 8+.
3. **Wiring.** Claude reserves the IDs and wires the route, if Victor extends the arrangement. Neon drafts the teams, if Victor approves that job.
4. **Testing and scoring.** Build, then the validator and legality, then Neon's walk. Claude scores Moor Road, Highmoor and Bellmouth. Then the peninsula map.

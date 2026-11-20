# Lantern Town layout handoff

Claude composed Lantern Town on 2026-11-20 from the [approved zoning](../../.local/qa/claude-gate/lantern/zoning.png). Victor's decisions: the Old Rod is given here, and there is no shop. Systems plan: [LANTERN_SYSTEMS.md](../LANTERN_SYSTEMS.md). Composition script: `.local/qa/claude-gate/lantern.py`. Render: `.local/qa/claude-gate/lantern/grid.png`.

## Binaries

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Lantern Town | `.local/qa/claude-gate/lantern/map.bin` | 32 × 28 | General + Slateport | `7894a264…034f` |
| West house | `.local/qa/claude-gate/int/lantern_west.bin` | 11 × 8 | Building + GenericBuilding | `e3249fbb…1fb4` |
| East house | `.local/qa/claude-gate/int/lantern_east.bin` | 11 × 8 | Building + GenericBuilding | `c2446167…0b12` |
| Survey volunteers' house | `.local/qa/claude-gate/int/lantern_survey.bin` | 13 × 8 | Building + GenericBuilding | `809f74a8…a4f8` |

The house exits use the same pattern as the Bellmouth houses:
- **11 × 8 houses:** exit mats at (4, 7) and (5, 7).
- **Volunteers' house (13 × 8):** exit mats at (5, 7) and (6, 7).

## Seams

| Side | Rows | Offset | Notes |
| --- | --- | --- | --- |
| West → Route 1 | 8–9 (street), 18–19 (beach sand) | 0 | Route 1's new east edge matches: road on rows 8–9, beach sand on rows 18–19, waterline on row 20, sea from row 21. Every other edge cell is forest. |
| East → Route 2 | 8–9 (street) | 0 | Route 2's west road is already on rows 8–9. The east woods run down to the waterline on row 19, and the sea starts at row 20, matching Route 2's spit at (0, 20–21). |

## Doors (in door order)

| Door | Exterior cell | Interior |
| --- | --- | --- |
| Lantern Center | (14, 6) | existing `MeridianCenter`, exits (6, 10) and (7, 10) |
| West house | (4, 7) | `lantern_west` |
| East house | (21, 7) | `lantern_east` |
| Survey volunteers | (4, 14) | `lantern_survey` |

## Objects and interactions

| What | Cell | Facing | Notes |
| --- | --- | --- | --- |
| Jetty angler (Old Rod) | (10, 24) | down | Stands at the pier tip. The player talks from (10, 23). The pier's walkable lanes are x 9–10, rows 19–24. |
| Older kid | (12, 11) | wander, radius 1 | On the green, beside the tree at (10–11, 12–13) |
| Younger kid | (13, 13) | left | On the green |
| Passer-by | (25, 10) | up | On the grass verge facing the street, near the lamp lane |
| Volunteer, partner | survey house (3, 6) and (8, 6) | up | Below the tally desk and the kitchen table |
| West house parent | west house (8, 6) | | |
| East house grandparent | east house (5, 6) | left | Beside the mending table on the rug |
| Town sign | (6, 10) | sign | "LANTERN TOWN", read from the street |
| Lamp sign | (21, 13) | sign | Beside the lamp platform |
| Jetty sign | (12, 17) | sign | Beside the beach path |
| Signal lamp | (24, 15), (25, 15) | facing up | Optional short interaction from the platform's south row, (24–25, 16) |

The signal lamp stands on a paved platform at (22–27, 13–16). Its top cell sits in the lane at (24–25, 12), and the lane on rows 11–12 leads to it from the center path.
- **Continue anchor:** (14, 9).
- **Encounters:** the town has no grass. The water and the pier are for fishing only.

## Dialogue edit (Sol's drafts in LANTERN_SYSTEMS.md)

All eight drafts are approved, with one fix: the town has no well. The older kid's line becomes:

> "I can make it from the CENTER to the lamp without stepping on a crack. Want to see? Wait! That one doesn't count!"

The rest stand as written: the angler's three states, the younger kid's Wingull game, the volunteer and partner, the Wooper-in-a-soup-pot parent, the grandparent mending coats for the bridge crews, and the passer-by pointing to LANTERN BRIDGE.

## Route 1 (56 × 28)

Binary: `.local/qa/claude-gate/route1/map.bin`, SHA-256 `0c2e12c5…c9bc`, General + Slateport. Composition script: `.local/qa/claude-gate/route1.py`. Seam view: `.local/qa/claude-gate/lantern/seam-strip.png`.

**Kept columns.** Columns 0–21 match the original 36 × 28 layout except for four path cells:
- (21, 9–11) open toward a new connector, so the pond-side road now joins the new road.
- (21, 19) is the beach's grass-edge tile, which closes an old grass gap.

The Seabell seam (rows 12–16), the sloped pond, Pip (8, 10), Lio (22, 13) and the Start sign (3, 12) are unchanged. Lio still stands at the road junction, as in the original.

**New east half (x 22–55):**
- **Main road:** from the junction it runs east on rows 12–13, turns north at x 32–33, and runs east on rows 8–9 to Lantern Town.
- **Connector:** at (22–23, 9–11), joining the pond-side road.
- **North nook:** the grass north of the pond, (16–23, 2–6), is reachable again through x 22–23. It's a candidate spot for a hidden item.
- **North spur:** tall grass at (34–41, 3–6), entered from row 7.
- **Shell Cove:** sand at (22–29, 14–17), opening onto the beach. The tree headland at (30–33, 14–17) closes it to the east.
- **South field:** tall grass at (39–47, 13–16).
- **One-way ledge:** row 11 at x 34–49, built from Route 102's native south ledge (`0x0D5`, `0x087`, `0x0D6`). Jump south from row 10 to row 12. The field is also reachable on foot from the road at x 32–33, rows 12–13.
- **Beach:** top edge on row 18 and sand on row 19 from x 24, waterline on row 20, sea from row 21. The waterline steps up one row at x 24 (`0x146` over `0x12D`) to meet Lantern Town. A sea rock sits at (40–41, 23–24).
- **East edge (x 55):** walkable only on rows 8–9 (road) and 18–19 (beach). Every other cell is forest.
- **Reachability:** a flood fill from (24, 12) reaches every walkable land cell.

| What | Cell | Notes |
| --- | --- | --- |
| Bug Catcher Kitto | (37, 4) | Faces down, sight 2: covers (37, 5–6) in the spur grass. Off the main lane. |
| Fisher Bram | (29, 16) | Faces left, sight 3: covers (26–28, 16) in the cove. Off the main lane. |
| Cove item (existing Potion flag) | (28, 17) | Moved from (29, 18) |
| Cove sign | (28, 14) | Replaces the Cove sign at (24, 15). Read facing up from (28, 15). |
| LANTERN TOWN sign | (51, 10) | Replaces the Causeway sign at (33, 10). Read facing down from road cell (51, 9). |
| Removed | Station sign (26, 7), Center door (29, 6) | That ground is now tall grass. The Center moves to Lantern Town. |
| Migration safe cell | (24, 12) | A road cell just east of the kept columns |

**Wild grass:** the patches at (22–24, 7–8), (26–30, 7–10), the spur and the south field.

## Route 2 / LANTERN BRIDGE (66 × 30)

Victor approved the [zoning](../../.local/qa/claude-gate/lantern/route2-zoning.png) on 2026-11-20. Binary: `.local/qa/claude-gate/route2/map.bin`, SHA-256 `a86c5fe9…3193`, General + Slateport. Composition script: `.local/qa/claude-gate/route2.py`. Render: `.local/qa/claude-gate/route2/grid.png`.

**The original route moves +18 columns.** Old x 0–47 becomes x 18–65, unchanged except for the old edge columns:
- Old x 0–1 (now x 18–19) were edge hedge filler. On rows 0–7 and 10–19 they're now proper tree pairs, because they sit inside the map. No collision changed.
- The road cells at (18, 8–9) are recomputed as a through road.

The Saltbloom seam (east edge, rows 16–17) is unchanged. Every existing event moves +18:

| Event | Old | New |
| --- | --- | --- |
| Youngster (Sol) | (9, 7) | (27, 7) |
| Picnicker (Nella) | (39, 19) | (57, 19) |
| West sign | (3, 7) | (21, 7) |
| West gauge | (15, 12) | (33, 12) |
| East gauge | (32, 12) | (50, 12) |
| East sign | (42, 15) | (60, 15) |

**New west section (x 0–17):**
- **West edge:** walkable only on the road, rows 8–9. Forest covers rows 0–7 and 10–18, the waterline is on row 19 and the sea starts at row 20. This matches Lantern Town's east edge.
- **Road:** rows 8–9, joining the original road at x 18.
- **North clearing:** (2–15, 3–7), with tall grass at (3–8, 5–6) and a tree at (4–5, 3–4).
- **Berry plot:** Route 104's native soil assembly. Soil row 5: `0x14B 0x14C 0x14C 0x14D` at x 11–14. Rim row 6: `0x113 0x114 0x114 0x115`. The two soil cells (12, 5) and (13, 5) are blocked, ready for berry tree objects, and are reached from (12–13, 4) or (12–13, 6).
- **Reed marsh:** tall grass at (2–9, 11–16).
- **Estuary inlet:** water at (11–14, 14–19), open to the sea. The head lip is on row 13, the banks are x 10 (`0x125`) and x 15 (`0x123`), and the corner pieces are `0x146`/`0x145` at the head and `0x12D`/`0x12B` at the mouth. It's fishable from the head, rows 12–13.
- **Reachability:** a flood fill from the road reaches every walkable land cell.

| New object | Cell | Notes |
| --- | --- | --- |
| Lass (marsh) | (5, 13) | Faces right, sight 3: covers (6–8, 13). Off the road. |
| Fisher (inlet) | (12, 12) | Faces down toward the inlet. A talk-to fight or sight 1, your call. Off the road. |
| Fisher (sandbar) | (42, 5) | On the sandbar's north tip (old (24, 5)), facing up toward the estuary, so effectively a talk-to fight. Off the bridge crossing. |
| Berry trees | (12, 5), (13, 5) | If berry trees are enabled in this build. Otherwise leave the plot as it is and tell me. |
| Marsh sign | (9, 10) | Read facing down from (9, 9) |

That makes five trainers: the two existing ones plus the Lass and two Fishers. The new grass patches are the clearing and the marsh, and the inlet is a new Old Rod spot.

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

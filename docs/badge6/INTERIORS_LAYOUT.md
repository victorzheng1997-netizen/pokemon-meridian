# Copperhold interiors layout handoff

These are the four small interiors from the approved [Badge 6 zoning](ZONING.md). Neon drafted them from native Emerald rooms ("Neon drafts, the owner installs"). Claude reviewed both rounds and accepted rev2 for three rooms and rev1 for the house. The installable copies are in `.local/qa/claude-badge6/interiors/`. Neon's source drafts, reports and three-way comparisons are in `.local/qa/neon-badge6-interiors/`.

| Room | Copperhold door | Size | Tilesets | `map.bin` SHA-256 | Exit warps (slots 0, 1) | Based on |
| --- | --- | --- | --- | --- | --- | --- |
| Bike shop | (14, 33) | 12 × 9 | General + BikeShop | `14df4570…109d707c` | (3, 8), (4, 8) | Mauville bike shop, Acro side removed, workbench cap (rev2 option B) |
| Trainer school | (26, 33) | 12 × 11 | Building + PokemonSchool | `4bd1e906…b7a697cc` | (5, 10), (6, 10) | Rustboro school: blackboard, window, blackboard; six desks (rev2) |
| Move tutor house | (31, 33) | 11 × 8 | Building + GenericBuilding | `26e2ef85…b94777b6` | (3, 7), (4, 7) | House 2, with Steven's study table and a rug mat (rev2) |
| House | (36, 33) | 10 × 9 | Building + GenericBuilding | `cdd66e87…1bea5f9c` | (3, 8), (4, 8) | House 1, with a kitchen wall and a four-chair table (rev1) |

Each folder also has `border.bin`, a `grid2x.png` render and Neon's `meta.json`, which lists every assembly with its native source.

## NPC and interaction cells (Neon's proposals, checked by Claude)

| Room | Who | Cell | Facing | Spoken to from |
| --- | --- | --- | --- | --- |
| Bike shop | Clerk (Mach Bike gift) | (4, 2) | down | (4, 4), across the counter at (4, 3) |
| Bike shop | Mechanic | (8, 6) | right | (9, 6) |
| School | Teacher | (5, 5) | down | (5, 6) |
| School | Student 1 | (3, 6) | right | (4, 6) |
| School | Student 2 | (8, 8) | left | (7, 8) |
| Tutor house | Move tutor | (7, 4) | down | (7, 5) |
| House | Parent | (7, 3) | down | (7, 4) |
| House | Family member | (2, 4) | up | (2, 3) |

- **Bike shop:** the behind-counter lane (3–5, 2) is staff space that the player can't reach. Like Fogwatch Shop, it needs the same intentional-isolation note in `validate-content.py`. That's Sol's file.
- **Reachability:** every room's door reaches every NPC's front cell. The figures are in Neon's reports: 50/53 cells reachable in the bike shop (only the staff lane is excluded), and 92/92, 58/58 and 65/65 in the other three rooms.

## Not yet tested

These are drafts on disk only. Sol registers the four maps and layouts from the batch's reserved IDs and wires the warps. Claude then walks each door in mGBA, reads each NPC, and scores each room in `MAP_AUDIT.md`.

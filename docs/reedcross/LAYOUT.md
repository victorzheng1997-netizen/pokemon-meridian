# Reedcross Village layout handoff

Victor approved the [zoning](../../.local/qa/claude-gate/lantern/reedcross-zoning.png) on 2026-11-20. Claude composed the village from native assemblies. Composition script: `.local/qa/claude-gate/reedcross.py`. Render: `.local/qa/claude-gate/reedcross/grid.png`.

## Binaries

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Reedcross Village | `.local/qa/claude-gate/reedcross/map.bin` | 34 × 26 | General + Slateport | `888f3ac1…41c1` |
| West house | `.local/qa/claude-gate/int/reedcross_west.bin` | 11 × 8 | Building + GenericBuilding | `758e82ee…75a6` |
| East house | `.local/qa/claude-gate/int/reedcross_east.bin` | 11 × 8 | Building + GenericBuilding | `9571f10f…2217` |
| Net mender's house | `.local/qa/claude-gate/int/reedcross_mender.bin` | 13 × 8 | Building + GenericBuilding | `22560c14…36a0` |

Exits:
- **11 × 8 houses:** mats at (4, 7) and (5, 7).
- **Mender's house (13 × 8):** mats at (5, 7) and (6, 7).

## Placement in the world

The village goes between Tidetop Trail and Reedbud Town:
- **Tidetop's east connection:** points to Reedcross.
- **Reedbud's west connection:** points to Reedcross.
- **Reedcross:** left connection to Tidetop and right connection to Reedbud.

All offsets are 0. Both neighbors carry a 4-row road on rows 11–14 with open land on rows 7–17. Reedcross's edges are walkable on exactly rows 7–17 on both sides, so no seam cell turns into an invisible wall.

## Layout

- **North shelf (rows 4–8):** three houses facing a sand lane on row 8. Ramps at x 2–3 and x 30–31 take the lane down to the road.
- **Main street (rows 11–14):** the road enters from both edges.
  - It crosses two marsh ponds on native horizontal bridges (Tidetop's `0x1AB`, `0x1B3`, `0x1B9` assembly). The decks run along rows 12–13 at x 6–13 and x 20–27.
  - The street touches land on the central peninsula at x 14–19.
  - A lane at x 15–16, rows 9–10, joins the street to the shelf lane.
- **Ponds:** at x 6–13 and x 20–27, rows 9–21, using the estuary's shore vocabulary: lip `0x12C`, banks `0x125`/`0x123`, south shore `0x11C`, corners `0x146`/`0x145`/`0x13E`/`0x13D`. Each pond has a water rock. They're fishable from the shelf banks and the work deck, and surfable later. The bridge decks have native rails, so you can't cast from them.
- **Work deck (x 14–19, rows 16–20):** a paved deck south of the street, with a drying-rack canopy at (14–18, 16–18) and the flood-mark post at (19, 16).
- **Reeds:** tall grass at (0–5, 15–17) and (28–33, 15–17), with forest beyond.
- **Reachability:** a flood fill from the road reaches every walkable cell.

| What | Cell | Notes |
| --- | --- | --- |
| West house door | (5, 7) | `reedcross_west` |
| Net mender's house door | (20, 7) | `reedcross_mender` |
| East house door | (27, 7) | `reedcross_east` |
| Net mender (Net Ball gift) | (17, 19) | On the work deck under the rack, facing up. Talked to from (17, 20). |
| Tide checker | (11, 7) | On the shelf grass, facing down toward the west pond. Kept off the one-row lane. |
| Flood marks | (19, 16) | Sign, read facing up from (19, 17) |
| West village sign | (1, 10) | Read facing down from (1, 11) |
| East village sign | (32, 10) | Read facing down from (32, 11) |
| Continue anchor | (16, 12) | Street on the peninsula |

Please draft residents (one or two per house) in the Gen 3 voice, plus the net mender and the tide checker, for me to edit. The brief is in [GYM_FREE_SETTLEMENTS.md](../GYM_FREE_SETTLEMENTS.md#reedcross-village--saltbloom-town-to-reedbud-town). Check the Net Ball against the early supply curve before committing to it.

**After wiring:** the walkable roof-top row behind the west house, (4–7, 4), is native cottage behavior. It's a short spur from (2–3, 4), and it ends at a hidden item at (7, 4).

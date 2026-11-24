# Clayturn Town Day Care layout handoff

On 2026-11-23 Victor moved the Day Care earlier, to Clayturn Town between Gyms 3 and 4 ([zoning](ZONING.md#day-care-clayturn-town)). The town was full at 34 × 24: four cottages, the scale yard, the lookout and the Drivers' Rest are all scored features. So Clayturn widens **east** to give the Day Care its own plot, and nothing existing moves.

## Clayturn: 34 × 24 → 46 × 24

- **File:** `.local/qa/claude-badge7/ct1/map.bin`, SHA-256 `b807273eeb79ab60663a09dcf2c8812171fd046c94a45f412dfd2414d2f7937b`.
- **Script:** `.local/qa/claude-badge7/clayturn.py`. It rebuilds the file from the committed 34 × 24 layout at `979604a`.
- **Renders:** `ct1/grid.png` and `ct1/plain.png`.
- **Tilesets and border:** General + Slateport and the border are unchanged.

**What changes.**
- **Main street:** it now runs on east, from its old end at x 25 to x 39 on rows 10–11, using the same Slateport cobble.
- **East tree border:** the old border at x 32–33 opens up, and a new one stands at x 44–45.
- **Day Care cottage:** at (36–39, 6–9), with its door at **(37, 9)**, facing the street. It's a copy of the east cottage assembly, with trees behind it and one tree pair beside it at (42–43, 6–7).
- **Paddock:** a closed white-rail paddock at (34–43, 13–19), in the lookout's rail pieces, with trees under it.

**Old cells.** Of the old 34 columns, 50 cells change, all in x 25–33. No walkable cell becomes blocked. The opened border cells and the old street end become walkable or stay walkable. Both seams stay on x 16–17 with the same offsets: Bellmouth `up` −13 and Kiln Road `down` 0. Every old warp, object and sign stays where it was, except the fork sign below.

## Events (for whoever wires)

| What | Cell | Notes |
| --- | --- | --- |
| **Fork sign (moved)** | (26, 11) → **(32, 9)** | The street now runs through (26, 11). The new cell was tree, so no old standing cell gets blocked. Its text should say the lookout steps are back by the fence. |
| Day Care door | (37, 9) | New **warp slot 4**. Slots 0–3, for the four cottages, stay as they are. |
| Day Care sign | (35, 9) | Read from (35, 10). Text: "POKéMON DAY CARE". |
| Day Care man | (36, 12), facing up | Proposal. He stands outside the paddock by the street, like Route 117's. |
| Paddock interior | (35–42, 14–18) | Walkable but closed in by the fence on purpose, as a yard. `validate-content.py` needs an intentional-isolation entry, like the bike shop's staff lane. |

- **Interior:** Neon is drafting it from `LAYOUT_ROUTE117_POKEMON_DAY_CARE`, keeping the native counter and couple cells.
- **Patch:** `LAYOUT_MERIDIAN_CLAYTURN` width 34 → 46, plus one new map and layout for the interior.

## Checks done on the draft

- Every walkable cell outside the paddock is reachable from the Kiln Road seam.
- The door front (37, 10) and both sign fronts, (32, 10) and (35, 10), are reachable.
- No old walkable cell becomes blocked.

## Not yet done

The interior, the wiring and Sol's Day Care mechanics check. After that, Claude walks Clayturn in mGBA, re-scores it, and checks an old save standing in town and inside each cottage.

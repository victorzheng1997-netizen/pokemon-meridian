# Tidetop Trail layout handoff

Victor approved the [zoning](../../.local/qa/claude-gate/lantern/tidetop-zoning.png) on 2026-11-20. Claude composed the longer trail from native assemblies.

- **Composition script:** `.local/qa/claude-gate/tidetop.py`
- **Renders:** [grid](../../.local/qa/claude-gate/tidetop/grid.png), [plain](../../.local/qa/claude-gate/tidetop/plain.png) and the [old 42 × 24 map](../../.local/qa/claude-gate/tidetop/before-grid.png)

## Binaries

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Tidetop Trail | `game/data/layouts/MeridianTidetop/map.bin` | 62 × 32 | General + Slateport | `40657f28…3822` (final) |

- **Border:** `border.bin` is unchanged (`0x0C7` hedge, `dfab29d8…1356`).
- **Padded size:** (62 + 15) × (32 + 14) = 3,542, under the 10,240 limit.

**Revision after wiring:** this binary replaces the handoff's `1a374bc8…2260`. It changes 14 blocked bluff cells and nothing else:
- the terrace step on row 1 at x 36–41;
- the grass-base bottom row (`0x079`) at (36–41, 6).

No event or walkable cell moved. The score is in [MAP_AUDIT.md](../../MAP_AUDIT_ARCHIVE.md#tidetop-trail-expansion-2026-11-20).

## How the old map moves

- Old columns 0–32 stay at x 0–32.
- Old columns 33–41 shift **+20** to x 53–61.
- Old rows 0–23 keep their row numbers, and the new rows are 24–31.
- Three openings are cut through the old south hedge band (rows 21–23). Everything else from the old map is word-for-word unchanged:
  - **West:** x 12–14, between the two old trees.
  - **East:** x 28–30, a sand path.
  - **Far east:** x 54–56.
- **Seams:**
  - **East seam:** Reedcross stays at offset 0. Tidetop's east edge is walkable on rows 7–17, matching Reedcross's west edge exactly, so Reedcross doesn't change.
  - **Map edges:** the west edge, the top row and the bottom row have no walkable cells. The river still runs off the top and bottom edges, as before.
- **Older saves:** a save standing on Tidetop at old x ≥ 33 needs to move +20 columns. This matches the Route 1 and Route 2 migrations (`0x1E1`, `0x1E2`). Sol owns this.

## Event table: old → new

| What | Old | New |
| --- | --- | --- |
| Tidepool Cave warp | (7, 5) | (7, 5) |
| Camper Hollis | (13, 10) | (13, 10) |
| Repel item ball | (5, 16) | (5, 16) |
| West sign | (10, 10) | (10, 10) |
| Bug Catcher Ren | (35, 16) | **(55, 16)** |
| East sign | (37, 11) | **(57, 11)** |
| Reedcross connection | right, offset 0 | right, offset 0 |

## New objects (proposed cells and sight lines)

All cells are on plain walkable ground at elevation 3.

| What | Cell | Facing / sight | Notes |
| --- | --- | --- | --- |
| Lass (north grass) | (40, 9) | Down, sight 3 → (40, 10–12) | Plain-grass gap at x 39–41 between the two tall-grass beds. She catches a player on road rows 11–12. |
| Hiker (by the road) | (46, 15) | Up, sight 3 → (46, 14–12) | Plain verge at x 45–47 between the south grass and the tree at (48, 15). Kept six columns east of the Lass so their lines don't overlap. |
| Fisher (west bank) | (17, 26) | Up, sight 2 → (17, 25–24) | On the sand margin beside the river. The natural approach comes down this strip from the west opening. Facing right toward the water is fine if you'd rather make him talk-only. |
| Lookout item | (44, 2) | — | Shelf corner against the bluff, visible from the entry gap along row 2. |
| Tidepool item | (37, 27) | — | Sand nook between the two pools, reached from (37, 26). |
| Hidden item (suggested) | (26, 29) | — | Behind the beach rock by the river. It gives the validator's only new spur (a 3-tile one) a purpose. Your call. |

This brings the trail to five trainers (Hollis, Ren, Lass, Hiker, Fisher), the top of the early-route band in the expansion plan.

## Layout

- **Bluffs (x 33–52), main road on rows 11–14:**
  - **The bluff:** a Route 118 mesa (Emerald `Route118` x 6–13, rows 0–6), widened to 10 columns by repeating its flat middle column twice. It occupies x 34–43, rows 0–6, and runs off the top edge into the hedge border, as the native mesas on Routes 116 and 103 do.
  - **Lookout shelf:** x 44–50, rows 2–6, plus the corner cell (43, 6). It has a short tall-grass bed (46–49, 4–5) and flowers.
    - **Ledge:** a native south ledge on row 7 (`0x0D5` at x 43, `0x087` at x 44–49, `0x0D6` at x 50). It starts at the bluff's foot.
    - **Entry:** from the east meadow through a gap at (51–52, 2–3), above two stacked trees at (51–52, 4–7).
    - **Return:** hop the ledge back down to the north grass.
  - **North grass:** tall grass at (33–38, 8–10) joins the old west meadow bed, with more at (42–49, 8–10).
  - **South grass:** an irregular bed at x 35–44 and x 48–52, with trees at (33, 15), (48, 15) and (38, 19).
  - **Road:** the same 4-row profile as on both sides, with roadside flowers at (41–42, 14).
- **Riverside flats (rows 24–31):**
  - **River:** continues at x 18–25 with the old bank profile and gets a third water rock at (20–21, 27–28).
  - **West bank:** the sand margin continues at x 17. Riverside reeds (tall grass) fill (9–16, 25–28). The west meadow has two trees, flowers and a grass rock. You enter through the west opening.
  - **East bank:** a sand flat at x 26–42 with two tidepools in the Reedcross pond vocabulary:
    - **Pool A** at (31–36, 25–28) holds a water rock.
    - **Pool B** sits at (38–41, 26–28).
    - **Rocks:** a native 3×3 sand rock (Route 118 `0x080`–`0x092`) stands at (26–28, 26–28), and a loose sand rock sits at (37, 28).
  - **East meadow:** x 43–59, with tall grass at (46–53, 25–28), trees and a grass rock.
  - **Loop:** the flat and the meadow loop between the east and far-east openings.
  - **Bottom:** closed with the same hedge (rows 30–31) and `0x00E` crowns as the old south band.

## Reachability and checks

- **Flood fill:** starting from the road, with ledges treated as south-only, it reaches all 1,085 walkable cells. The shelf is reachable through the gap, and the ledge can't be climbed.
- **Spur tips:** the only spur tips are:
  - the cave mat (7, 5);
  - the old strip end (17, 21);
  - the shelf corner (43, 6);
  - the tidepool item nook (37, 27);
  - the beach-rock spur (26, 29), with the suggested hidden item;
  - the corner crown (59, 29);
  - the old seam edge (61, 17).
- **Validator:** `scripts/validate-content.py --all-advisories` ran on a temporary root with this layout, the shifted events and 62 × 32 dimensions. It passed all 73 maps. Its only new advisory is the (26, 29) spur. [Output](../../.local/qa/claude-gate/tt/validate.txt)

## mGBA walk on a private build

The private ROM is `.local/qa/claude-gate/tt/pokeemerald.gba`, SHA-256 `6492fc1e…5df1`. It was built in a scratch copy of the engine with only Tidetop's layout, its dimensions and the two shifted events changed. The new trainers and items aren't wired in it.

A D-pad walk (`.local/qa/claude-gate/walk-tt.py`) re-planned on the real layout every step:
- It entered from Reedcross (2, 12) and crossed the seam to Tidetop (61, 12).
- It followed the road to (33, 12), then went through the gap onto the shelf at (45, 2).
- It jumped the ledge from (45, 6) to (45, 8), and the ledge then blocked north.
- It took the east opening to the tidepools (37, 26) and the beach (28, 25), then the meadow (50, 24) and the far-east opening (55, 22).
- It crossed the bridge to the west opening (13, 21), then went to the reeds (13, 25), the Fisher's bank (17, 25) and the west flats (5, 26).
- It returned along the road and out to Reedcross (0, 12).

[Walk log](../../.local/qa/claude-gate/tt/walk.log) · [Key frames](../../.local/qa/claude-gate/tt/frames-key.png) · [Transit frames](../../.local/qa/claude-gate/tt/frames-mid.png) · [All frames](../../.local/qa/claude-gate/tt/frames/)

**Not tested yet:**
- the new trainers, items and hidden item (not wired);
- Surf on the pools and river;
- an older-save migration;
- the west-approach walk from Tidepool Cave.

The final score goes in `MAP_AUDIT.md` after Sol wires the map and I walk the wired ROM.

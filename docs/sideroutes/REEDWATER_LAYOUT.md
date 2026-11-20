# Reedwater Loop layout handoff

This follows the approved [zoning](ZONING.md). Claude composed the Loop and both town mouths from native assemblies. Sol reserved the IDs in `63b174b` (map 75, layout 861).

- **Composition scripts:**
  - `.local/qa/claude-gate/reedwater.py` builds the Loop.
  - `.local/qa/claude-gate/mouths-rw.py` builds the two mouths.
- **Renders:**
  - the [grid](../../.local/qa/claude-gate/reedwater/grid.png) and [plain](../../.local/qa/claude-gate/reedwater/plain.png) views;
  - the [stitch at the registered offsets](../../.local/qa/claude-gate/reedwater/stitch.png), with the [west seam](../../.local/qa/claude-gate/reedwater/seam-west.png) and [east seam](../../.local/qa/claude-gate/reedwater/seam-east.png);
  - town grids for [Tidetop](../../.local/qa/claude-gate/reedwater/tidetop-grid.png) and [Reedbud](../../.local/qa/claude-gate/reedwater/reedbud-grid.png).

## Binaries

All files are in `.local/qa/claude-gate/reedwater/`. Please install them with the wiring, so no commit has a mouth that leads nowhere.

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Reedwater Loop | `map.bin` | **76 × 22** | General + Slateport | `8a990a00…0220` (revision 3) |
| Reedwater Loop border | `border.bin` | 2 × 2 | | `dfab29d8…1356`, Tidetop's `0x0C7` hedge |
| Tidetop Trail (revised) | `tidetop.bin` | 62 × 32 (unchanged) | General + Slateport | `e8ce7f3d…d11d` (revision 2, unchanged in revision 3) |
| Reedbud Town (revised) | `reedbud.bin` | 38 × 32 (unchanged) | General + Slateport | `1d3603d9…a243` (revision 3) |

The padded size is (76 + 15) × (22 + 14) = 3,276, under the 10,240 limit.

## Deck layering (revision 2)

Victor found the player's head clipped on the bridge's north deck row. Sol reproduced it at (38, 10) on ROM `37dd2db8…52d7`, and also below both pier caps at (14, 14) and (61, 14). The cap and rail pieces (`0x1AA`–`0x1AC`) draw their top layer over a z3 sprite standing directly below them. The same capture build shows the defect on the existing bridges in Tidetop Trail and Reedcross Village.

The fix follows Copperline's z4 deck and Mossdeep's `41AB` pier top. It's applied by `.local/qa/claude-gate/tools/bridgez.py`:
- each walkable cell directly below a cap or rail moves to **z4**;
- each walkable z3 cell beside one of those becomes a **z0** transition.

Every other deck cell stays z3, so both platform tips remain at the elevation fishing needs.

**Revision 3.** Claude's walk on ROM `2f3b7c42…7eff` found one more case. A walkable cap also hides the player standing on it: only the hat shows at (14, 13), (61, 13) and Reedbud's (20, 15). [Frames](../../.local/qa/claude-gate/walk/rw2-caps.png) So revision 3 raises the walkable cap cells to z4 as well.

| Map | z4 | z0 |
| --- | --- | --- |
| Reedwater Loop, bridge | (34–41, 10) | landings (33, 10) and (42, 10); deck (34–41, 11) |
| Reedwater Loop, west pier | cap (13–15, 13) and deck (13–15, 14) | stub (13–15, 12); deck (13–15, 15) |
| Reedwater Loop, east pier | cap (60–62, 13) and deck (60–62, 14) | stub (60–62, 12); deck (60–62, 15) |
| Tidetop Trail, bridge | (18–25, 12) | landings (17, 12) and (26, 12); deck (18–25, 13) |
| Reedbud Town, sluice crossing | cap (20–21, 15) and deck (20–21, 16) | paving (20–21, 14); deck (20–21, 17) |

- **Unchanged:** the platform tips (13–15, 17) and (60–62, 16) stay z3. The fishers at (14, 17) and (61, 16) keep event elevation 3. No event sits on a changed cell in any of the three maps.
- **Reachability:** the elevation-aware flood fill is unchanged. It reaches all 681 cells in the Loop, 1,089 in Tidetop Trail and 480 in Reedbud Town.
- **Held back for a follow-up slice:** Reedcross Village, Route 2, Sedge Flats and Cinder Quay's pier use the same pieces and need the same fix. Their scratch binaries are in `.local/qa/claude-gate/bridgez/`. They stay out of this build until Sol has checked impact and event coordinates. Sedge Flats' camper at (21, 12) stands on a changed cell.

## Connections

| Map | Direction | Offset | To |
| --- | --- | --- | --- |
| Tidetop Trail | `down` | 36 | Reedwater Loop |
| Reedbud Town | `down` | −60 | Reedwater Loop |
| Reedwater Loop | `up` | −36 | Tidetop Trail |
| Reedwater Loop | `up` | 60 | Reedbud Town |

Loop x = Tidetop x − 36 = Reedbud x + 60. The Loop's top two rows are `0x0C7` hedge across the whole width. Under Reedcross Village (Loop x 26–59), rows 0–3 are solid, so both cameras show forest there.

## Town mouth changes

No cell becomes blocked, and no warp, sign, NPC, seam or existing connection moves.

- **Tidetop Trail:** (40–41, 30–31) change from hedge to open sand `0x121`. That's 4 cells, blocked to walkable, at the south rim of the sandy flats.
- **Reedbud Town:** (12–13, 27–31) change from a tree pair and hedge to open sand. That's 10 cells, blocked to walkable. The lane's west end turns south, retiling (12–13, 25–26), which were already walkable.

## Loop layout

- **Mouths:** the lanes run down at x 4–5 and x 72–73, through the hedge band (rows 0–3), to the main trail.
- **Gates (row 4):**
  - **West:** a sign post at (4, 4), with the warden's cell at **(5, 4)**.
  - **East:** a sign post at (73, 4), with the warden's cell at **(72, 4)**.
  - **Closed:** with the wardens in place, only the 8 lane cells above each gate are reachable from the towns, and there's no grass in them.
- **Main trail:** 2-wide sand on rows 10–11 from x 4 to x 73.
- **Weir Pool:** the trail crosses its neck on the native bridge at x 34–41. Rails are on rows 9 and 12, and the deck is on rows 10–11. Below the bridge, the old weir is a line of four 2 × 2 sea rocks at x 30, 35, 40 and 45 on rows 14–15. The weir sign post is at (42, 12), beside the east bridge end.
- **South shore walk:** grass at x 26–52 on rows 12–19. It loops round the south of the pool and rejoins the trail on both sides.
- **Fishing platforms (Cinder's pier assembly):**
  - **West:** x 12–16 on rows 13–17. The deck is x 13–15, and the open end is at (13–15, 17).
  - **East:** x 59–63 on rows 13–16. The deck is x 60–62, and the open end is at (60–62, 16).
  
  Each pier joins the trail by a 3-cell stub on row 12.
- **Habitat:** tall grass in the north-west reed bed (x 8–19, rows 4–8), the east meadow (x 52–69, rows 4–8), and around both ponds.
- **Reachability:** a flood fill from (4, 0) reaches all 681 walkable cells, including the east mouth. It finds no spur tips. The assembly scan finds nothing in the Loop and nothing new in either town.

## Suggested event cells

| What | Cell | Notes |
| --- | --- | --- |
| West warden | (5, 4) | Facing up. Hides on `FLAG_BADGE02_GET`. |
| East warden | (72, 4) | Facing up. Hides on `FLAG_BADGE02_GET`. |
| Sign, west | (4, 4) | Route sign, for example "REEDWATER LOOP ↑ Tidetop Trail" |
| Sign, east | (73, 4) | "REEDWATER LOOP ↑ Reedbud Town" |
| Sign, weir | (42, 12) | The old weir |
| Fisherman (west platform) | (14, 17) | Facing up, sight 3, covering (14, 16–14) |
| Fisherman (east platform) | (61, 16) | Facing up, sight 2, covering (61, 15–14) |
| Picnicker (main trail) | (56, 9) | Facing down, sight 2, covering (56, 10–11) |
| Bug Catcher (reed bed) | (20, 7) | Facing left, sight 5, covering (19–15, 7) |
| Item (`0x269`) | (8, 4) | North-west corner of the reed bed |
| Item (`0x26A`) | (73, 19) | South-east pocket past the east pond |
| Hidden item (`0x26B`) | (39, 19) | South shore walk, facing the weir |
| Old Rod | Both platform ends and the pool shores | The Loop's own fishing table |

The trainers are only suggestions: move them or change their classes as the curve needs. Please keep the gate cells, signs and platform ends where they are.

## Not yet tested

Nothing here has run in mGBA yet, because the map isn't registered. After wiring, I'll walk both mouths in both directions before and after the Reed Badge, cross the bridge, walk the south shore loop, walk out to both platform ends, and take camera-edge captures under Reedcross. Then I'll score the Loop, Tidetop Trail and Reedbud Town in `MAP_AUDIT.md`.

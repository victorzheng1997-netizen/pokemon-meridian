# Salvage barge, Dry Dock gangway and Wrackford Gym juniors: layout handoff

This follows the approved [Badge 5 zoning](ZONING.md) and Sol's IDs (`977a4fa`). Claude composed the Dry Dock berth, the hold and the Gym junior cells. Neon drafted the deck, and Claude reviewed and accepted it.

- **Composition scripts:** `.local/qa/claude-gate/barge-dock.py` and `.local/qa/claude-gate/barge-hold.py`
- **Renders:**
  - [Dry Dock grid](../../.local/qa/claude-gate/barge/drydock-grid.png)
  - hold [grid, gate open](../../.local/qa/claude-gate/barge/hold-grid.png) and [grid, gate closed](../../.local/qa/claude-gate/barge/hold-closed-grid.png)
  - [plain, gate open](../../.local/qa/claude-gate/barge/hold-plain.png) and [plain, gate closed](../../.local/qa/claude-gate/barge/hold-closed-plain.png)

## Binaries

| File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- |
| `.local/qa/claude-gate/barge/drydock-map.bin` → `MeridianDryDock/map.bin` | **28 × 30** (was 28 × 27) | General + Slateport | `93ff09c7…40fa` |
| `.local/qa/claude-gate/barge/hold-map.bin` → `MeridianSalvageBargeHold/map.bin` (layout 867) | **20 × 14** | General + InsideShip | `61098b20…78b5` |
| `.local/qa/claude-gate/barge/hold-border.bin` | 2 × 2 | | `9ff63640…a24d`, `0201` ×4 as in the native ship maps |

Dry Dock keeps its border.

## Dry Dock: boarding at berth three

The native reference is Route 108's Abandoned Ship, which uses the same Slateport hull (`0x351`–`0x365`). Its ladder `0x369 0x36A 0x36B` sits on the row below the hull. `0x36A` is `MB_STAIRS_OUTSIDE_ABANDONED_SHIP`, which the engine treats as a north-arrow warp: stand on it and press up.

- **Pier:** extended south, with deck at x 11–14 on rows 22–24. It turns east under the hull along row 24 (x 15–19). The arm's end wall is at (20, 24), and the rail runs along row 25, with its shadow on row 26.
- **Ladder:** `0x369` (17, 23), **`0x36A` (18, 23)**, `0x36B` (19, 23), all walkable at elevation 3 like the native.
- **Height:** 27 → **30**. Rows 27–29 repeat the old row 26 of open sea and the east shore. From the arm, the camera reaches row 29. The border is hedge, so without these rows hedge would show under the water. Appending rows moves no coordinate, connection or saved position.
- **Unchanged:**
  - Finn (12, 16), the clue at (15, 20), cells (14, 20–21) and the walk to the berth;
  - the barrels (11, 21) and (14, 19), the warehouse and the west connection.
  - **Every walkable cell stays walkable.** The only changes are water and rail cells becoming deck, wall or ladder.

| Warp | Cell | Destination | Notes |
| --- | --- | --- | --- |
| Dry Dock warp **0** | **(18, 23)** | Barge deck warp 0 | The landing for the return trip too. The player arrives on the ladder and walks down to (18, 24). |

The walk from Finn is (12, 16) → down the pier to (14, 24) → east to (18, 24) → up onto the ladder (18, 23) → press up.

## Hold (map 81, layout 867)

The native reference is S.S. Tidal's lower deck (`SSTidalLowerDeck`):
- the grate floor `320D`, with `321D` along the north wall and the west edge;
- the mustard bulkhead `06A9`/`06B1`;
- crate stacks `06E8`–`06F5` with lids `32E0`–`32E5`, and shadows `32E7` (below), `32EE` (east side) and `32F6` (corner);
- the up-stair `3215`, with `0608`/`060E`/`0616` in the NE corner.

**Layout:**
- **Arrival from the deck** at the stair head **(18, 2)**. The east lane (x 17–19) runs down to the main aisle.
- **Main aisle:** rows 9–10, running west to the aft crate wall at x 4–5.
- **North aisle:** rows 2–4, a side lane with Gann at its west end.
- **Crate rows:** crate row A (rows 5–8) has connectors at x 10, x 14 and x 17–19. Crate row B (rows 11–13) is solid along the bottom edge, like the native.
- **Aft crate wall (x 4–5, rows 1–13):** its only opening is Breck's gate at rows 9–10.
- **Salvage bay** behind the wall (x 0–3, rows 2–13): it runs north to the device drum in the NW corner, where the native S.S. Tidal hold has a drum at (0, 2) too.

| Item | Cell | Notes |
| --- | --- | --- |
| Hold warp **0** | **(18, 2)** `0x3215` | Up-stair to deck warp 1. Native east-arrow: stand on it and press right. Arrival lands on it. |
| **Breck** | **(6, 10)**, facing **right**, sight **3** | Sight cells (7–9, 10). He stands on the entry side next to the gate cell (5, 10) and can be talked to from (7, 10) or from (6, 9). If he walks to the player along row 10, row 9 stays clear for the retreat. The opened gate is reached from (6, 9) → (5, 9) without passing his cell, so his position doesn't need saving. |
| **Gann** (optional) | **(6, 4)**, facing **right**, sight **4** | Sight cells (7–10, 4), in the north aisle's west end. The route from the stair down the east lane to Breck never enters them. |
| **Device** | bg event at **(0, 2)**, drum `0x067F` | Read from (0, 3) facing up or from (1, 2) facing left. The drum is `MB_TRASH_CAN`, so the bg event must stay on this cell. Without it, the native "It's empty." plays. It is the hold's only drum. |

**Breck's gate:** four cells. The base layout is **open**. The on-load script closes it and Breck's win script opens it.

| Cell | Closed (crate, blocked) | Open (layout) |
| --- | --- | --- |
| (4, 9) | `0x06E8` | `0x32E7` |
| (5, 9) | `0x06EA` | `0x32E7` |
| (4, 10) | `0x06F0` | `0x320D` |
| (5, 10) | `0x06F2` | `0x320D` |

- **Closed:** a 2 × 2 native crate stack in line with the crate wall.
- **Open:** grate floor, shadowed under the crate at (4–5, 8).
- **Scripts:** Sol writes the closed words with `setmetatileinrange`, because plain `setmetatile` keeps the existing elevation and would not write the z0 crate words exactly. The open path restores the grate in two row operations, then calls `DrawWholeMapView`.
- **Reachability (BFS from the stair):**
  - gate open: both device read cells are reachable;
  - gate closed: no bay cell is reachable, and nothing else is lost.
- **No wild encounters:** the grate is `MB_INDOOR_ENCOUNTER` like the native, and the hold has no encounter table, as agreed.

## Deck (map 80, layout 866)

Neon drafted the deck to Claude's brief. Claude reviewed it against the native `AbandonedShip_Corridors_1F` and accepted it unchanged ([Neon's report](../../.local/qa/neon-barge-deck/REPORT.md), [cells](../../.local/qa/neon-barge-deck/CELLS.md)).

**Renders:** [grid](../../.local/qa/claude-gate/barge/deck-grid.png), [plain](../../.local/qa/claude-gate/barge/deck-plain.png), [events and sight cells](../../.local/qa/claude-gate/barge/deck-events.png)

| File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- |
| `.local/qa/claude-gate/barge/deck-map.bin` → `MeridianSalvageBargeDeck/map.bin` | **18 × 12** | General + InsideShip | `f37dafa4…d0fd` |
| `.local/qa/claude-gate/barge/deck-border.bin` | 2 × 2 | | `9ff63640…a24d`, `0201` ×4 |

**Layout:**
- the native corridor wall with portholes;
- a shut cabin block at x 4–9, rows 3–9, whose two doors at (5, 9) and (8, 9) are the native locked bottom `0x3633`, a non-warp tile;
- a crate stack in the NW corner and a crate pile at x 12–14, rows 5–7;
- two rusted hull holes on the edges.

The main lane runs along rows 10–11 from the mat, then up x 15–16 to the stair. The map has no `MB_TRASH_CAN` tile. Its only warp-behavior cells are the three below.

| Item | Cell | Notes |
| --- | --- | --- |
| Deck warp **0** | **(0, 11)** `0x329B` | Exit mat leading to Dry Dock warp 0. Arrival lands here. Native south-arrow mat from Corridors_1F (0–1, 11). |
| Deck warp **1** | **(16, 2)** `0x320A` | Down-stair to hold warp 0. Native east-arrow, with treads `0x360B` at (17, 2) and rail `0x3213` at (17, 3). Arrival from the hold lands here. |
| Deck warp **2** | **(1, 11)** `0x329C` | The mat's other half, also leading to Dry Dock warp 0. |
| **Tove** (optional) | **(2, 5)**, facing down, sight 2 | Sight cells (2, 6–7), in the west salvage alcove |
| **Hob** (optional) | **(11, 6)**, facing down, sight 1 | Sight cell (11, 7), beside the east crate pile |
| Return sign | bg event at **(4, 9)** | The cabin block's west end, facing the main lane |

**Warp slots (Sol's order):** the stair stays warp 1, as Sol staged it, so hold warp 0 leads to deck warp 1. The mat's second cell is appended as warp 2.

**Reachability:** Claude reran the BFS independently on `f37dafa4…`. The stair is reachable from the mat without entering either trainer's sight cells.

## Wrackford Gym juniors

The existing Gym layout is unchanged. Neither cell is a door, winch, gangway or saved position.

| Junior | Cell | Facing, sight | Sight cells | Why it stays off the route |
| --- | --- | --- | --- | --- |
| **Iva** (Tympole 23) | **(13, 13)** | left, 3 | (10–12, 13) | The east side of the entrance hall, beside Leda's corner. The route runs up x 8–9 from the mat and west along row 12 to the winch (5, 11), and enters none of these cells. |
| **Orla** (Wingull 23, Marill 24) | **(4, 4)** | right, 3 | (5–7, 4) | The west end of the walkway in front of Renn. The route crosses row 4 at x 8–9. |

Both stand at elevation 3, matching the floor.

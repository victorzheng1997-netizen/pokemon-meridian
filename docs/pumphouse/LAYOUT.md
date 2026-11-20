# Reedbud Pump House layout handoff

Victor approved the zoning on 2026-11-20:
- [exterior zoning](../../.local/qa/claude-gate/pump/zoning-exterior.png)
- [interior zoning](../../.local/qa/claude-gate/pump/zoning-interior.png)

Claude composed both layouts from native assemblies.

- **Exterior script:** `.local/qa/claude-gate/pump-ext.py`
- **Interior script:** `.local/qa/claude-gate/pump-int.py`

## Binaries

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Reedbud Town (revised) | `.local/qa/claude-gate/pump/reedbud.bin` | 38 × 32 (unchanged) | General + Slateport | `965e9ad1…b357` |
| Pump House | `.local/qa/claude-gate/pump/pumphouse.bin` | **22 × 14** | General + Facility | `293380ed…22e7` |

- **Renders:**
  - [Reedbud zoom](../../.local/qa/claude-gate/pump/reedbud-zoom.png)
  - [Reedbud full grid](../../.local/qa/claude-gate/pump/reedbud-grid.png)
  - [Pump House grid](../../.local/qa/claude-gate/pump/pumphouse.png)
- **Size change:** the interior grew from the zoning's 18 × 13 to 22 × 14 so the native Shipyard pump block fits whole, with room for the foreman's office.
- **Padded size:** (22 + 15) × (14 + 14) = 1,036.
- **Border:** use the Bellmouth Sluice office's border.

## Reedbud exterior

- **Building:** Slateport's harbor warehouse (`SlateportCity` x 24–31, rows 32–38), narrowed natively to 6 × 6:
  - I dropped the repeated middle plank columns 28–29 and one of its two identical roof rows (row 35).
  - It stands at **x 28–33, rows 19–24** on the south shore of the east sluice pool, with its back half over the water like an intake.
  - Its east wall meets the forest edge.
- **Door:** **(30, 24)**, the native non-animated door (behavior `0x60`). The player enters from (30, 25), facing up.
- **Pool:** the old sand spit under the building is gone. The pool's south shore now runs straight along row 22 (x 23–27) to the pump house wall, with open water at (26–27, 20–21).
- **Forecourt:** the south-bank path (rows 24–26) now runs east to x 32. Cells right under the building read as open sand. The tree pairs at (30–33, 23–26) were removed.
- **Unchanged:** nothing else in Reedbud moved:
  - the drum (22, 21), the deck, the plank cells (19–22, 18–20) and the lever;
  - every warp, sign and NPC cell.
- **Nursery keeper:** she's still at (26, 24), now right beside the pump house's west wall. That's fine, but you could move her a step west.
- **Older saves:** no walkable cell an older save could stand on was removed. The cells at (28–33, 23–24) were trees, and the spit cells (26–29, 20–22) were reachable. A save standing on the spit at (28–29, 20–22) now lands inside the building. Please treat that as a migration case: move it to (30, 25), or to the spit's remaining cells (26–27, 22).
- **Reachability:** a flood fill from the street reaches all 470 walkable cells. The new spur tips are the door's upper frame (30, 23), which is native walkable and only reachable through the door, so it isn't actually reachable.

[mGBA frames](../../.local/qa/claude-gate/pump/ext-frames.png) are from a private build, ROM SHA-256 `38bb710d…811f`, with only Reedbud's layout changed. The door has no warp in that build.

## Pump House interior (22 × 14)

- **Back wall:** rows 0–1 use Shipyard wall pieces, with a gauge panel at (3, 0–1). The control panels (10–12, 1) and the pillar (14, 0–1) come from the stamped pump block.
- **Floor:** green grating throughout, with Shipyard's worn patches. The foreman's office floor is teal at x 18–21, rows 2–6.
- **Intake basin:** at **x 1–5, rows 3–9**. It's Aqua Hideout 1F's railed tank, narrowed by dropping repeated middle columns and lengthened by repeating its open-water row. The rail shadow falls on row 10 and x 6. The water is native tank water, which needs Surf, as in Aqua Hideout.
- **Pump core:** Stern's Shipyard 1F block (x 6–15, rows 0–12), stamped whole at **x 8–17**. It includes the vertical pipe on x 8, the overhead pipe on row 4, the console (11–12, 5–7), the tank (14–17, 4–9) and the scaffolds.
  - **Pipe crossing:** the pipe can be crossed at **(8, 9–10)** on grating, and along the bottom row 13. Those are the only links between the west and east halves.
  - **Scaffolds:** the scaffold cells at (9, 4–6), (12, 9–11) and (16, 10–11) are native walk-behind cells. The scaffold bases block.
- **Foreman's desk:** a Shipyard PC desk at **(18–19, 3–4)**, with a stool at (20, 4).
- **Spare-parts store:** crate stacks at (18–19, 9–11) and (21, 8–12), with a nook at x 20, rows 8–13.
- **Exit mat:** **(4, 13) and (5, 13)**.
- **Reachability:** a flood fill from the mat reaches all 172 walkable cells. The spur tips are the console corner (10, 6) and the room corner (21, 13).

### Suggested event cells

All of these are walkable and their sight lanes are clear.

| What | Cell | Facing / sight |
| --- | --- | --- |
| Crew 1, by the mat lane | (7, 11) | Left, sight 3 → (6–4, 11). Meets the player walking up from the mat. |
| Crew 2, the basin's east lane ("catwalk") | (7, 3) | Down, sight 4 → (7, 4–7) |
| Crew 3, under the scaffolds past the crossing | (15, 11) | Left, sight 3 → (14–12, 11) |
| Foreman | (20, 5) | On the office floor beside the desk |
| Work order on the desk | desk (18–19, 3–4) | Read from (18, 5) facing up |
| Item ball | (20, 10) | In the crate nook |

**The intended route:** mat → up the basin lane past Crew 1 and Crew 2 → across the pipe at (8, 9–10) → past Crew 3 → the foreman and the desk. The bottom row 13 is a quieter way back to the mat.

## Not yet tested

The interior has no in-game evidence yet, because it isn't registered. I'll walk and score both maps after Sol wires them.

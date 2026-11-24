# Copperline layout handoff, and the Highmoor Gym junior lanes

This covers two pieces of the approved [Badge 7 zoning](ZONING.md): Copperline's eastern extension and the junior positions in Highmoor Gym. Windbreak Village follows once Neon's tileset research is in.

## Copperline: 42 × 26 → 84 × 26

- **File:** `.local/qa/claude-badge7/cl1/map.bin`, SHA-256 `905d869ce1623f7e92cbf00d863c6fff81f6bd8dd01788a4da81ca7ceb9e672b`.
- **Script:** `.local/qa/claude-badge7/copperline.py`. It rebuilds the file from the committed 42 × 26 layout at `996d584`.
- **Renders:** `cl1/grid.png` and `cl1/plain.png`.
- **Tilesets:** General + Fortree, unchanged. The border is unchanged.

**Old cells.** Columns 0–41 are kept word for word, except four path-edge tiles at the old east exit: (40, 8), (41, 8), (40, 10) and (41, 10). Those were seam tiles and are now ordinary trail edges. No old cell changes collision, and every old event cell stays where it is.

**The new section (x 42–83).**
- **High ground (rows 4–10):** the trail continues east on rows 8–10, past a tall-grass bed at (44–51, 4–6).
- **Ledge band (rows 11–12, x 42–65):** this uses the same rock pieces as the east bank's ledge. Stairs at (58–59, 11–12) lead down.
- **Lower meadow (rows 13–21):**
  - The trail runs down at x 58–59, then east on rows 16–18.
  - There's a tall-grass basin to the west at (46–55, 15–20) and smaller grass beds at (74–79, 13–14) and (60–63, 20–21).
- **Rocky saddle (x 66–71):** two four-row rock masses leave a one-tile dirt pass on row 17. It's the only way east.
- **Lookout (x 60–65, rows 4–10):** the east end of the high ground, above the ledge, with a sign at (64, 5).
- **Windbreak sign:** at (81, 15), read from (81, 16).
- **East seam:** (83, 16–18) leads to Windbreak Village.

**Checks on the draft:**
- Every walkable cell is reachable from the Copperhold seam, except the river, which was already like that.
- With Lis's sight cells (70–72, 17) treated as solid, the east exit can't be reached, so Lis covers the only pass.
- New ground is reachable only across the bridge, so a pre-rescue save can't get there.

### Proposed events (for whoever wires; IDs from Sol's reservation)

| Who / what | Cell | Facing, sight | Role |
| --- | --- | --- | --- |
| Lis | (73, 17) | left, 3 | **Required**: covers the saddle pass |
| Rho | (61, 4) | down, 2 | Optional, at the lookout |
| Draft A | (52, 6) | left, 4 | Optional, over the high grass bed |
| Draft B | (56, 17) | left, 3 | Optional, over the west basin |
| Draft C | (76, 15) | down, 1 | Optional. Touches trail row 16 only, so rows 17–18 pass by. |
| Draft D | (78, 19) | up, 1 | Optional. Touches trail row 18 only. |
| Draft E | (36, 20) | left, 3 | Optional. Gives the old east-bank pocket (Boldore rocks) a purpose. |
| Bram | (34, 7) | unchanged | Optional |
| Lookout item (visible) | (65, 4) | | Sol picks the item |
| Hidden item | (44, 21) | | Sol picks the item |
| Lookout sign | (64, 5) | | New text |
| Windbreak sign | (81, 15) | | New text: "WINDBREAK VILLAGE ahead" |
| Old east sign | (38, 7) | | The text now points to Windbreak Village, then Highmoor Town |

- **Connections:** Copperline `right` → Windbreak Village, with its offset set when Windbreak's size is fixed. Highmoor's `left` → Windbreak Village. The Copperhold `down` −24 seam is unchanged.
- **Wild:** the new grass uses Copperline's existing table.

## Highmoor Gym juniors (no layout change)

| Junior | Cell | Facing, sight | Sight cells |
| --- | --- | --- | --- |
| Finch | (17, 16) | left, 3 | (14–16, 16): the lower east alcove |
| Shear | (2, 12) | right, 2 | (3–4, 12): the lower west corner |
| Kite | (17, 10) | left, 2 | (15–16, 10): the middle east floor |
| Eider | (4, 4) | right, 3 | (5–7, 4): the upper west deck |

Nila at (4, 8) and the guide at (12, 15) stay where they are.

With both decks open, all four juniors and their sight cells treated as solid, the door still reaches every front cell of the west lever (4, 14), the east lever (16, 8), Nila, and Corwin's front cell (10, 3). So every junior is optional and neither lever needs a fight.

## Not yet done

- Windbreak Village's layout, its offsets and its interiors (Neon is researching the tileset and drafting the rooms).
- Engine registration, events and text.
- The mGBA walk and the scores.

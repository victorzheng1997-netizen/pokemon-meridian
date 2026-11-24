# Copperline layout handoff, and the Highmoor Gym junior lanes

This covers two pieces of the approved [Badge 7 zoning](ZONING.md): Copperline's eastern extension and the junior positions in Highmoor Gym. Windbreak Village follows once Neon's tileset research is in.

## Copperline: 42 × 26 → 84 × 26

- **File:** `.local/qa/claude-badge7/cl1/map.bin`, SHA-256 `fd4b9a855f8b4cbf706ac0693a3af2dc4dd9641d6a634e6b05c258feac35a990`.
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
- **East seam:** (83, 16–18) leads to Windbreak Village. Trees close the rest of the east edge (82–83, 13–15 and 19–21), so only the trail crosses.

**Checks on the draft:**
- Every walkable cell is reachable from the Copperhold seam, except the river, which was already like that.
- With Lis's sight cell (72, 17) treated as solid, the east exit can't be reached, so Lis covers the only pass.
- **Fix after Neon's walk (wire6):** with sight 3, Lis walked into the one-tile pass to start the battle and then stayed at (71, 17), blocking it. Every traveller must step on (72, 17) to leave the pass, so sight 1 still guarantees the fight, and she never moves.
- New ground is reachable only across the bridge, so a pre-rescue save can't get there.

### Proposed events (for whoever wires; IDs from Sol's reservation)

| Who / what | Cell | Facing, sight | Role |
| --- | --- | --- | --- |
| Lis | (73, 17) | left, **1** | **Required**: covers the saddle pass exit (72, 17) |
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

## Wiring (Claude, 2026-11-23, for Sol's audit)

Victor had Claude wire this batch while Sol is out of budget. The IDs are in [ZONING.md](ZONING.md#id-reservations).
- **Installed:** the layout above. `LAYOUT_MERIDIAN_COPPERLINE` is now 84 wide.
- **Trainers 949–959:**
  - **Copperline:** Lis and Rho use Sol's late-Gym drafts. Thane, Wren, Avery, Rowan and Perrin use the curve drafts' species and levels with the engine's default level-up moves.
  - **Highmoor Gym juniors:** Finch, Shear, Kite and Eider, from `expansion-juniors.party`.
  - The legality check finds 0 problems.
- **Items:** a PP Up at the lookout (`0x278`) and a hidden Revive at (44, 21) (`0x279`). Sol may swap either.
- **Events:** as tabled above. The old east sign and the west directions sign now name Windbreak Village.
- **Interim seam:** until Windbreak Village exists, Copperline's `right` seam goes straight to Highmoor at offset 3, and Highmoor's `left` is at −3. That joins the new trail (rows 16–18) to Highmoor's entrance (rows 13–15). Windbreak replaces both.
- **Curve:** `scripts/level-curve.py` and `docs/pilot/expansion-curve.json` now count the new fights, with Lis required. Projected Corwin arrival: required only 25/26, every optional fight 32/32, eight wild wins 34/34 (`.local/qa/claude-badge7/wire2/curve.log`).
- **Build `wire2`:**
  - ROM `54b79a208ae41c0bfd7de53b6fa042eeac9b7a6604d7af746392d4426b511053`;
  - ELF `be82e43722c013d2232ec9734a5f2bcffc7bd122be9f5c106710c220dbbd82b8`;
  - the validator passes all 88 maps with no seam advisories;
  - none of the new lines scroll to a third line.

## Not yet done

- Windbreak Village's layout, its offsets and its interiors (Neon is researching the tileset and drafting the rooms).
- The mGBA walk and the scores.

## River source (2026-11-23)

The river used to run off Copperline's north edge into the woods. Rows 0–4 of the water (x 18–23) are now Route 119's native waterfall: lip `0BB`/`0B3`, body `0B9` and foam `02C`/`034`/`03C`, all water at elevation 1, as in Route 119. The gorge walls and everything else are unchanged.
- **Layout:** `map.bin` SHA-256 `04db902fd3a5c3d26b27fd5526bc6b9d2f9f6bd0c1ee59884d3858e535bcc860`.
- **ROM `wire7`:** `6b1de67151e4c20c5b79e95c291d95e69009eab7417c9a5e561598eefc9f9d56`.
- **Validator:** passes.

# Slice 5A wiring: Coldrun Pass, the tunnel and Crown Landing

Claude composed and wired batch 5A on 2026-11-24 under the extended arrangement, for Sol's audit ([zoning](ZONING.md)). Neon's research is in `.local/qa/neon-s5-research/` and its teams are in `.local/qa/neon-s5-teams/`. The composers are `.local/qa/claude-s5/`: `coldrun_lane.py`, `pass.py`, `tunnel.py` and `crown.py`.

## Maps (group 75, layouts)

| Map | Index | Layout | Size and tilesets | Links |
| --- | --: | --: | --- | --- |
| Coldrun Pass | 96 | 882 | 56 × 26, General + Sootopolis | `left` to Coldrun at offset 0 (lane rows 17–18). Tunnel mouth (46, 2) is warp 0. |
| Pass tunnel | 97 | 883 | 24 × 16, General + Cave | West exit (5, 12) to the pass. East exit (18, 12) to Crown Landing. |
| Crown Landing | 98 | 884 | 60 × 45, General + Lilycove | Warp 0 at the mouth (45, 3), warp 1 at the clinic (53, 7), warps 2–3 at the chart house (21–22, 27) |
| Crown Landing clinic | 99 | 885 | 14 × 11, a clone of Coldrun's clinic | Heal point `HEAL_LOCATION_MERIDIAN_CROWN_LANDING_CLINIC` (7, 5) |
| Chart house | 100 | 886 | 20 × 9, Oceanic Museum 1F with its stairs walled over | Doors (9–10, 8) |

## Coldrun Village

- **East road:** the snow lane at (37–39, 17–18) is cut through the edge and the trees beside the pass sign. Rows 17–18 keep every tree pair whole. A `right` connection at offset 0 leads to the pass.
- **Text:** the pass sign, Finn's post-badge line and Petra's repeat line now point east to Crown Landing.

## Coldrun Pass

- **Gate:** the pass crew member (`HIKER`) stands at (2, 17), flagged `FLAG_BADGE08_GET`, with a fence stub at (2, 18). Before the badge, only the lane at x 0–3 is reachable.
- **Layout:**
  - The lower snowfield runs to the white stairs at (24–25, 11). The upper tier holds the tarn.
  - The outlet falls drop from the tarn's lip (crest, row 10) over the tier edge (row 11) into a pool on the lower field. Water is at elevation 1.
  - The mouth shelf's stairs are at (46–47, 5), below the Ever Grande arch.
- **Trainers:** SANDER (982, required) stands at (23, 10), facing right, sight 2, covering both stair cells. BJORN, SIGRID, MAGNUS, FREYA and INGRID (983–987) are optional.
- **Items:** Max Ether (`0x283`) on the shelf, Full Heal (`0x284`) on the field, and a hidden Revive (`0x285`). All are placeholders.
- **Wild:** none. The pass is snow with no grass. **Sol:** add a grass patch for the zoning's mountain table, or leave the pass encounter-free.

## Pass tunnel

- **Layout:** one cave room with ridge walls and a sandy floor (`201`, the encounter tile). A boulder wall at x 11–12 makes the bend. A boulder screen at row 6 closes the side chamber, leaving a gap at x 20.
- **Trainers:** CASPER (988) at (20, 4) guards the chamber gap. KIRSTY (989) is at (4, 4).
- **Item:** Dragon Fang (`0x286`) in the chamber.
- **Wild:** Golbat, Graveler, Boldore and Hariyama, Lv. 41–45. **Gible is not in the regional Pokédex yet, so Sol adds it with the Pokédex.**

## Crown Landing

- **High terrace:**
  - **The late market:** Lilycove's department store against the top edge, as in Lilycove. No walkable cell within eight columns of it is above row 7, so the camera never shows past its top. The composer asserts this.
  - **The clinic:** General's Center.
  - **The tunnel mouth:** door (45, 3).
  - **FINN** (990) at (44, 7), facing right, sight 2. He covers the road from the mouth, and a railing keeps the arrival area from bypassing him.
- **Town:** the tutor house, houses A and B, the market avenue, and the battle hall preview (Contest Hall). The doors of the store, tutor house, houses and battle hall don't open until 5B.
- **Quay:**
  - The chart house is Lilycove's museum with its side walls. It's framed by tree pairs, with its steps down to the quay.
  - Also the ferry office (harbor), the beacon lamp and the sea, which is closed until Surf in Phase 5.
- **Elevation:** copied Lilycove cells are normalized. Walkable cells on elevation 1 (roofs, tree tops) are blocked, and elevation 5 becomes ground (3).
- **Story:** IONA at the chart house compares Mina's log with her storm charts and sets `FLAG_MERIDIAN_CROWN_TRENCH_CLEARANCE` (`0x287`). The lines are **placeholders for Sol's story pass**.

## Engine patch

Layouts 882–886, maps 96–100, the five script includes, the region-map sections `COLDRUN_PASS` (19, 6) and `CROWN_LANDING` (20, 6), the heal location, the Continue cells, flags `0x283`–`0x287`, trainers 982–990 (`TRAINERS_COUNT_EMERALD` 991) with Neon's teams unchanged, and the tunnel's encounter table.

## Validator

- **New stage:** `after_glacier` (the survey, the log and the Glacier Badge). It's in the badge stages, the heal-point and warp checks, and the reachability sets. The tunnel and Crown Landing are eighth-badge maps.
- **New checks:** the crew holds the pass. SANDER covers the first stairs. FINN covers the road from the mouth. IONA is reachable after the badge.
- **Intentional areas:** the two display counters in the chart house.
- **Result:** pass, 101 maps. Legality: `0 problem(s)`.

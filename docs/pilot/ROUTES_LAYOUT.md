# Pilot routes layout handoff (Claude → Sol): Kiln Road, Clayturn Town, Foghorn Walk

Claude owns these coordinates. Sol owns registration, `map.json`, scripts, and the patch. Copy each binary byte-for-byte in the same commit as its new dimensions. Each map was flood-filled: every walkable cell is reachable from its seams. Composition scripts are in `.local/qa/claude-gate/` (`kilnroad.py`, `clayturn.py`, `foghorn.py`).

## Clayturn Town (new map)

- **File:** `.local/qa/claude-gate/clay/map.bin`, SHA-256 `93eec2485acc2997b3e751598d343102615237c34ef374e89d1156ee71db2679`.
- **Size:** 34 × 24. Tilesets: `gTileset_General` + `gTileset_Slateport`. Use the Bellmouth border. Rows 18–23 are General-only for the Lavaridge seam.
- **North:** Bellmouth. The road is (16–17, 0), meeting Kiln Avenue (29–30, 43). Clayturn `up` offset **−13**, Bellmouth `down` offset **+13**. This replaces Bellmouth's temporary Kiln Road connection.
- **South:** Kiln Road. The road is (16–17, 23), meeting the new Kiln Road (16–17, 0). Clayturn `down` offset **0**, Kiln `up` offset **0**.
- **Continue fallback:** (16, 13).
- **Optional house:** Osa's door is at **(10, 6)**. For the interior, register a map that shares the House D layout (`.local/qa/claude-gate/int/house_d.bin`, 11 × 8), with exits at (4, 7) and (5, 7).

**Revision 2:** Victor asked for more buildings, so Clayturn now has four. Use the hash above.

| Door | Cell | Interior |
| --- | --- | --- |
| Osa's house | (10, 6) | Shares the House D layout. Exits (4, 7) and (5, 7) |
| Yard cottage (new) | (5, 6) | Shares the House A layout. Exits (4, 7) and (5, 7). One or two freight-family residents |
| East cottage (new) | (20, 16) | Shares the House B layout. Exits (4, 7) and (5, 7). One or two residents |
| Drivers' rest (new) | (27, 16), green-roof hall with a porch on row 17 | New layout `.local/qa/claude-gate/int/clayturn_rest.bin` (af5f523c09c436bf), 13 × 8, Building + GenericBuilding. Exits (5, 7) and (6, 7). A crew common room with two tables. Good for Rafe's crew, a cook, and the Mudbray handler |

| Sign / inspection | Cell | Read from |
| --- | --- | --- |
| Arrival, CLAYTURN TOWN | (15, 18) | either side of the road |
| South return, KILN ROAD | (18, 20) | road |
| Yard sign, CART SCALE | (11, 9) | the lane entrance |
| Tally board (paved native sign) | (3, 10) | (3, 11) or (4, 10) |
| Scale inspection | (7, 9), the scale floor under the canopy | (7, 10), facing up |
| Lookout fork | (26, 11) | the fork |
| Lookout rail | (25, 3), the fence | (25, 4), facing up |
| Osa's house | (13, 7) | — |

| Resident | Cell | Facing |
| --- | --- | --- |
| Ada, steward, beside the scale | (10, 9) | left |
| Rafe, driver, watching the cart | (12, 8) | left |
| Toma, load hand, at the yard end of the freight lane | (6, 13) | down |
| Nellie, at the lookout rail | (23, 4) | up |

The lookout is a fenced terrace at (21–28, 3–9), reached by the stone steps at (24–25, 9) from the fork.

## Kiln Road (33 × 27 → 33 × 55)

- **File:** `.local/qa/claude-gate/kiln/map.bin`, SHA-256 `e46dec55682c33000f6512c293b9b722bea94d3fab01aa3df19ccad531f5a759`.
- **Tilesets** are unchanged: General + Lavaridge.
- The validated brickworks map is now **rows 28–54, unchanged**. Rows 0–27 are new: the quarry cut (the road between two rock outcrops), the clay yard, and the haul road up to Clayturn.

**Moved events (old → new; every old cell moves +28 rows):**
- Hiker: (8, 13) → (8, 41).
- Signs:
  - South: (8, 23) → (8, 51).
  - Yard: (13, 18) → (13, 46).
  - North: (26, 5) → (26, 33). Its text should now say Clayturn Town is north.
  - Kiln: (6, 17) → (6, 45).
- **Continue fallback:** (10, 24) → **(10, 52)**.
- **Cinder Quay connection:** unchanged horizontally.
- **North connection:** Clayturn (offset 0). Kiln Road no longer connects to Bellmouth.

**New signs:**
- (18, 2): north to CLAYTURN TOWN.
- (11, 17): clay yard.
- (26, 22): turnout and route sign.

**Trainers** (your pilot README roles):

| Trainer | Cell | Facing / sight | Role |
| --- | --- | --- | --- |
| Ivo | (15, 3) | right, 2. Covers both road lanes (16–17, 3) at the north mouth of the rock cut. Rows 3–6 of that cut are the only link between the route and the Clayturn seam, so this fight is unavoidable from both directions. (15, 3) is plain grass, and the Clayturn sign at (18, 2) stays readable from (18, 3). | Required, main road |
| Beck | (12, 8) | right, 2. Grass west of the cut | Optional |
| Nell | (8, 18) | up | Optional, in the clay yard |
| Sal | (15, 20) | up, 1. Covers the yard spur | Optional, on the haul spur |
| Edda | (11, 46) | left | Optional, at the kiln turnout below the brickworks |

**Optional pickup:** the clay yard floor at (9, 14), if you'd like a reward on the spur.

**Wild encounters:** there are four tall-grass beds in the new half, at (4–9, 3–7), (26–29, 12–19), (19–22, 21–24) and (3–8, 22–24). They use the existing Kiln Road table.

## Foghorn Walk (36 × 23 → 72 × 26)

- **File:** `.local/qa/claude-gate/fog/map.bin`, SHA-256 `cf1c12b585373478cba302b7b13d88dbf2a89af43520c979d6dd09758d5ca139`.
- **Tilesets** are unchanged: General + Slateport.
- **Coast:** sea to the north with offshore rocks, and a beach along Dewford's north-facing shore tile (`0x11C`).
- **Road:** the crest road runs west rows 13–14, climbs at x 40–41, and continues east on rows 9–10.
- **Features:** the fog-signal garden at (29–34, 7–11); beach detours at (12–13, 7–12) and (58–59, 7–8); a shelter canopy at (63–67, 11–13).

**Connections:**
- **West:** Bellmouth. Foghorn's road (0, 13–14) meets Harbor Street (59, 21–22). Foghorn `left` offset **−8**, Bellmouth `right` offset **+8**. This replaces the +10/−10 pair.
- **East:** Wrackford. Foghorn's road (71, 9–10) meets Wrackford's road (0, 12–13). Foghorn `right` offset **−3**, Wrackford `left` offset **+3**. This replaces −4/+4.
- **Edges:** each edge column is solid except its road rows.

**Continue fallback:** (4, 11) → **(4, 13)**.

**Moved and new events:**

| Event | Old | New |
| --- | --- | --- |
| Magnet item ball | (8, 5) | **(33, 8)**, inside the fog-signal garden |
| Fog signal (Horn) | (9, 6) | **(31, 10)**, the lighthouse base, read from (31, 11) facing up |
| West sign | (3, 10) | (3, 12) |
| East sign | (31, 10) | (68, 9) |
| West overlook sign | new | (11, 12) |
| Fog signal sign | new | (36, 11) |
| East overlook sign | new | (60, 9) |

| Trainer | Cell | Facing / sight | Role |
| --- | --- | --- | --- |
| Olin (existing; was the fisherman object at (21, 8)) | (9, 9) | right, 2. Grass beside the west detour | Optional, west end |
| Alba | (25, 12) | down, 2. Covers both road lanes (25, 13–14) | Main road, avoidable: the cliff-top field is open from rows 5 to 21. Ivo is the stretch's required fight. |
| Eno | (14, 6) | left, 1. The beach end of the west detour | Optional overlook |
| Bess | (61, 6) | left, 2. The beach end of the east detour | Optional overlook |
| Kell | (66, 14) | up, by the shelter | Optional, east end |

## Still to verify (Claude, after wiring)

- mGBA walks of every seam in both directions.
- Each trainer's sight line.
- The Magnet, the lookout, and the steps.
- Camera edges at both coastal corners.

# Moor Road: layout and wiring

Claude composed and wired Moor Road on 2026-11-24 under the extended Badge 7–8 arrangement, for Sol's audit. The plan is in [MOOR_ROAD_ZONING.md](MOOR_ROAD_ZONING.md). Neon's assembly research is in `.local/qa/neon-moor-research/` and its team drafts are in `.local/qa/neon-moor-teams/`. The layout is built by `.local/qa/claude-moor/moor.py`, and the two town lanes by `.local/qa/claude-moor/lanes.py`.

## Layout

**`MAP_MERIDIAN_MOOR_ROAD`** is group 75, index 95, with layout 881. It's 44 × 80 on **General + Slateport**, the same pair as Highmoor and Bellmouth, and every walkable cell is at elevation 3.

The first build, `mr1`, used Fortree. GBA connections draw a neighbor's cells with the current map's tilesets, and Bellmouth's west edge has Slateport-only pavement and buildings within the camera's reach of the seam. Neon caught those cells drawing as garbage, so the route now shares Slateport. Its features are all primary tiles anyway.

- **Main track:**
  - From the north mouth at x 20–21, it passes the warden's fence gap at (20, 6) and the drovers' fold.
  - It runs west along the ridge on rows 20–21, then south past the tarn stones on x 8–9.
  - It takes the first ridge step by the stone stairs at (8–9, 46–47), then runs east along the middle tier.
  - It takes the second step by the stairs at (24–25, 60–61), crosses the lower moor, and runs east on rows 72–73 to the drovers' gate at x 33, then along a tree-lined drove lane to Bellmouth.
- **Landmark:** the tarn stones. Six standing stones form a ring. Each is General's 2 × 2 rock (`068/06A` over `078/07A`), which draws almost the same as Route 120's Fortree monolith. They around the clearing at x 11–25, rows 27–38. The tarn is a Route 117 grass-bank pond at (28–34, 30–38).
- **Optional areas, each with a return to the main track:**
  - **The drovers' fold:** a post-and-rail pen at (24–31, 11–17), open on the west.
  - **The ring, and the tarn's far bank.**
  - **The high spur:** it runs from the far bank to the outlook rail on the map's east edge, at x 43, rows 50–57, which looks over Bellmouth's harbor across the seam.
  - **The ledge shortcut:** a Route 119 ledge at (12–19, 61) drops from the middle tier. The stairs at x 24–25 are the walkable way back up.
  - **The rough-grass flat** on the lower moor.
- **Ridge steps:** each is a two-row brow of `07C` over `091`, with `074`/`075` at the west end and `07A`/`07D` at the east end, and stone stairs `0AF`/`0CF`.

## Town lanes

No walkable cell is blocked. `lanes.py` asserts this for both maps.

| Map | Change | Connection |
| --- | --- | --- |
| Highmoor Town | (19–20, 15–28) becomes a dirt lane from the main street south, between the pond and the lone tree | `down` to Moor Road, offset −1 (Moor Road's `up` is +1) |
| Bellmouth City | (0–2, 21–22) becomes a dirt track west of the street's pavement caps. The x 0–1 tree column flips parity so no tree is split, and (0–1, 39) becomes hedge filler. | `left` to Moor Road, offset −51 (Moor Road's `right` is +51) |

## Gates

- **Highmoor end:** the warden (`MAN_3`) at (20, 6) stands in the gap of a `149` fence that runs between the trees. His object flag is `FLAG_BADGE07_GET`, so he's gone once the player has the Summit Badge.
- **Bellmouth end:**
  - The drovers' gate is closed in the layout: gate cells `142` at (33, 72–73), between the trees of the drove lane.
  - It's ten cells from the seam on purpose. In `mr1` it sat at x 39, inside the view that Bellmouth's connection snapshots when the player crosses the seam. `MoveMapViewToBackup` pasted the closed tiles back over the `ON_LOAD` reopening, so the gate shut again after Continue. That was Neon's M2 fail.
  - Both gate cells are bg events running `MeridianMoorRoad_Gate`.
  - From the west, the moor side, the event lifts the latch: it sets `FLAG_MERIDIAN_MOOR_ROAD_LATCH` (`0x27F`) and sets the gate cells to track `119`/`129`. From the east, the gate reads as latched from the moor side.
  - `ON_LOAD` reopens the gate once the flag is set.
- **Reachable before the Summit Badge:** from Highmoor, the north clearing above the fence. From Bellmouth, the drove lane east of the gate (x ≥ 34). The validator checks both.

## Events

| Event | Where | Notes |
| --- | --- | --- |
| GARTH (976, Pkmn Breeder, `MAN_4`) | (23, 13), facing down, sight 3 | Beside the fold |
| CALLUM (977, Hiker) | (5, 53), facing right, sight 2 | West nook of the middle tier |
| ROAN (978, Bird Keeper, `MAN_5`) | (38, 57), facing up, sight 3 | On the outlook spur |
| MORAG (979, Parasol Lady, `WOMAN_5`) | (36, 30), facing down, sight 3 | On the tarn's far bank |
| DUNCAN (980, Ruin Maniac, `HIKER`, the native sprite) | (18, 30), facing down, sight 3 | Inside the ring, watching the item |
| FIONA (981, Triathlete) | (21, 68), facing left, sight 3 | Beside the rough-grass flat |
| Star Piece, `0x280` | (18, 34) | In the ring |
| Sharp Beak, `0x281` | (40, 49) | On the outlook spur |
| Hidden Revive, `0x282` | (10, 68) | In the rough-grass flat |
| Signs | (23, 4) north mouth, (10, 25) tarn stones, (30, 70) south mouth | |

- **Trainers:** all six are optional and off the main track. Their teams are Neon's drafts, unchanged. Legality: `0 problem(s)`.
- **Music and weather:** `MUS_ROUTE120`, `WEATHER_SHADE`.

## Engine patch (appended hunks)

- `layouts.json`: layout 881, General + Slateport. The Fortree line from `240d031` is switched in a later hunk.
- `map_groups.json`: map 95.
- `event_scripts.s`: the include.
- `region_map_sections.json`: `MAPSEC_MERIDIAN_MOOR_ROAD` at (13, 7).
- `overworld.c`: Continue cell (20, 2).
- `flags.h`: `0x27F`–`0x282`.
- `opponents.h`: trainers 976–981. `TRAINERS_COUNT_EMERALD` becomes 982.
- `trainers.party`: the six teams.
- `wild_encounters.json`: the moor table, Lv. 34–37:
  - Staravia 30%, Mudbray 30%, Gligar 15%, Boldore 11%;
  - Corvisquire 6%, Mudsdale 4%, Staraptor 4%.

## Validator

- Moor Road joins the third-badge map group, because the pocket outside the gate is reachable from Bellmouth.
- **Before the Summit Badge:** only the north clearing (rows 0–5) and the drove lane east of the gate (x ≥ 34) can be reached, and both gate cells are blocked in the layout.
- **After the badge:** the track behind both gates, the latch, the three signs and both items are reachable.
- **Result:** pass, 96 maps, with no new advisories.

## Sol's audit

- **IDs:** map 95, layout 881, trainers 976–981, flags `0x27F`–`0x282`.
- **Items:** the Star Piece, Sharp Beak and Revive are placeholders.
- **Wild table:** the encounter table above.
- **Balance:** ROAN's Staraptor knows Close Combat. On Cloudstep you kept Close Combat off SONJA's.

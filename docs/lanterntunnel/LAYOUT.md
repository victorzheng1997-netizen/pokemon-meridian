# Lantern Tunnel layout handoff

Victor approved the side-route placement and the Lantern Tunnel zoning on 2026-11-20:
- [overview](../../.local/qa/claude-gate/side/overview.png)
- [tunnel mouths](../../.local/qa/claude-gate/side/tunnel-ends.png)
- [interior](../../.local/qa/claude-gate/side/tunnel-interior.png)

The tunnel is an optional quarry cave under the ridge north of Route 2, between Lantern Town (by the Lantern Center) and Saltbloom Town. Victor approved opening it **with the Shoal Badge**, so it's a return shortcut and not a way around Route 2's trainers before Gemma.

The two other approved side routes come later as their own slices:
- **Reedwater Loop:** from Tidetop's flats to Reedbud's south side, opening with the Reed Badge.
- **Old Quarry Road:** from Saltbloom's north edge to Cinder Quay's north-west edge, opening from the Cinder side with the Kiln Badge.

## Binaries

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Lantern Town (revised) | `.local/qa/claude-gate/side/lantern.bin` | 32 × 28 (unchanged) | General + Slateport | `54bc0747…7484` |
| Saltbloom Town (revised) | `.local/qa/claude-gate/side/saltbloom.bin` | 39 × 26 (unchanged) | General + Slateport | `f34f2026…e6d8` |
| Lantern Tunnel | `.local/qa/claude-gate/side/tunnel.bin` | **40 × 15** | General + Cave | `46f2983b…37e3` |

- **Scripts:**
  - `.local/qa/claude-gate/tunnel-ends.py` builds both mouths.
  - `.local/qa/claude-gate/tunnel.py` builds the interior.
  - `.local/qa/claude-gate/tools/cavekit.py` is the cave edge autotiler. I validated it against Tidepool Cave's own walls.
- **Renders:**
  - [Lantern zoom](../../.local/qa/claude-gate/side/z-lantern.png)
  - [Saltbloom zoom](../../.local/qa/claude-gate/side/z-saltbloom.png)
  - [Tunnel grid](../../.local/qa/claude-gate/side/tunnel.png)
- **Tunnel border:** please use Tidepool Cave's border (`0x023` void).
- **Padded size:** (40 + 15) × (15 + 14) = 1,595.

## Town mouths

Both mouths are Saltbloom's existing cave-entrance hill, copied word for word from Saltbloom x 26–32, rows 3–6. It's 7 × 4, with the door on the hill's bottom row in column 4: the native `0x0A7` door under `0x09F`.

### Lantern Town

- **Hill:** x 25–31, rows 2–5. The door is at **(29, 5)**, and the player enters from (29, 6) facing up.
- **Trees above:** the trees above the hill keep Lantern's round-tree skyline. Row 1 x 24–31 now uses open-below bases (`0x1E4`/`0x1E5`), as on native hill tops (Battle Frontier, Sootopolis) and Lantern's own row 1.
- **Forecourt:** a grass forecourt at x 25–30, rows 6–7, replaces two tree pairs down to the street.
- **Seam:** x 31, rows 6–7 stays blocked (hedge), so the Route 2 seam is unchanged.
- **Newly blocked:** only (25, 2–5), which were grass. An older save standing there needs moving to (25, 6).

### Saltbloom Town

- **Hill:** x 7–13, rows 2–5, between the Brine House and the Gym. The door is at **(11, 5)**, and the player enters from (11, 6) facing up. The doorstep at (11, 6) is plain grass.
- **Route out:** from the door the player walks west along row 6 and down past the Mart's west side to the path.
- **Hedge:** hedge sits above the hill on rows 0–1, as at Saltbloom's Tidepool entrance.
- **Gym strip:** the hill cut off the old grass strip behind the Gym (row 3, x 14–20, and two cells beside the Gym's east wall), leaving a nine-tile dead end. I closed it with the hedge above it.
- **Newly blocked:** (7, 1), (10–11, 1), (7, 2), (10–13, 2), (7–20, 3), (13, 4–5) and (20, 4–5). An older save on any of these needs moving to (11, 6), or to (12, 6) for the cells east of x 13.

Nothing else in either town moved: no warp, sign, NPC, seam or connection.

## Tunnel interior (40 × 15)

- **Haul road:** three bending segments: x 2–13 on rows 9–12, x 11–26 on rows 8–11, and x 24–37 on rows 9–12.
- **Upper areas:**
  - the west quarry shelf at x 3–10, rows 3–6, reached by a passage at x 6–7, rows 7–8;
  - the dig-face alcove at x 14–21, rows 3–5, reached by a passage at x 17–18, rows 6–7;
  - the east shelf at x 26–36, rows 3–5, reached by a passage at x 29–30, rows 6–8.
- **Rubble cut:** x 36, rows 6–8. It's a one-cell passage from the east shelf down to the road. Please put a Rock Smash rock object at **(36, 7)**. Until Rock Smash, both ends are short spurs.
- **Exits:** Tidepool Cave's mouth assembly (`0x258`/`0x259`/`0x25A`) sits in the south lip, with the arrow-warp floor `0x207` above it. The warp cells:
  - **(4, 12)** → Lantern Town (29, 6), facing south;
  - **(35, 12)** → Saltbloom Town (11, 6), facing south.
- **Texture:** rough floor (`0x201`) patches and quarry boulders (`0x202`/`0x203`) sit off the travel lines.
- **Reachability:** a flood fill from (4, 12) reaches all 244 walkable cells, including the east exit. The only spur tip is the alcove corner (21, 5).

### Suggested event cells

| What | Cell | Notes |
| --- | --- | --- |
| Hiker | (20, 10) | On the haul road, facing left, sight 4 → (19–16, 10) |
| Quarry worker | (17, 3) | In the dig alcove, facing down. Talk-only or a trainer, your call. |
| Item, west shelf | (4, 5) | |
| Item, east shelf | (32, 3) | |
| Rock Smash rock | (36, 7) | Opens the shortcut later |
| Shoal Badge gate | your design | For example, a quarry worker who stands aside at the Saltbloom mouth, or one inside by the east exit |

Please give the tunnel its own wild table in your file (a quarry cave, for example Roggenrola or Geodude with Zubat), and check it against the Badge 1–2 curve.

## Checks

- **Validator:** passes on a scratch root with both town binaries, with **no new advisories**. The scan's only hit in those towns is Saltbloom's hedge fragment at (28, 22), which was already there.
- **mGBA:** a private build with only the two town layouts changed, ROM SHA-256 `422221a0…66f2`. The doors had no warps. The frames cover the Lantern mouth, the street approach, the Route 2 seam corner, the Saltbloom mouth, its path past the Mart, and the closed strip behind the Gym. [Frames](../../.local/qa/claude-gate/side/mouth-frames.png)
- **Not yet tested:** the tunnel interior has no in-game evidence because it isn't registered. I'll walk and score all three maps after wiring.
- **Pacing:** please test this with the starter parity rule now in AGENTS.md, at the tunnel's trainer fights and wherever else it shifts the Badge 1–2 curve.

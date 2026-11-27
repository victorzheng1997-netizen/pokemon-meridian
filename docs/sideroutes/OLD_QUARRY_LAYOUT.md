# Old Quarry Road layout handoff

This follows the approved [zoning](ZONING.md). Claude composed the road, the Cinder Quay mouth and the Lantern Tunnel exit from native assemblies. The IDs are reserved in [the technical architecture](../TECHNICAL_ARCHITECTURE.md): map 76 in group 75, layout 862.

- **Composition scripts:**
  - `.local/qa/claude-gate/quarry.py` builds the road. The terrace stamps are in `.local/qa/claude-gate/tools/terrace.py`.
  - `.local/qa/claude-gate/mouths-oq.py` builds the Cinder mouth and the tunnel exit.
- **Renders:**
  - the [grid](../../.local/qa/claude-gate/oldquarry/grid.png), [plain](../../.local/qa/claude-gate/oldquarry/plain.png) and [event](../../.local/qa/claude-gate/oldquarry/events.png) views;
  - the [Cinder stitch at the registered offset](../../.local/qa/claude-gate/oldquarry/stitch-cinder.png);
  - the [tunnel exit, closed and open](../../.local/qa/claude-gate/oldquarry/tunnel-closed-open.png).

## Binaries

All files are in `.local/qa/claude-gate/oldquarry/`. Please install them with the wiring, so no commit has a mouth that leads nowhere.

| Map | File | Size | Tilesets | SHA-256 |
| --- | --- | --- | --- | --- |
| Old Quarry Road | `map.bin` | **56 × 27** | General + Fallarbor | `a77274c5…49b7` as handed off. Review revision `3604645a…6594` in `.local/qa/claude-gate/oq2/` adds rounded forest tips at (46–47, 23). |
| Old Quarry Road border | `border.bin` | 2 × 2 | | `e765406e…8929`, olive canopy `26B 26C / 273 274` |
| Cinder Quay (revised) | `cinder.bin` | 42 × 34 (unchanged) | General + Slateport | `53796808…0de5` |
| Lantern Tunnel (revised) | `tunnel.bin` | 40 × 15 (unchanged) | General + Cave | `f948a684…7dd4` |

- **Height.** The road is 27 rows, not the zoning's "about 24". The camera shows only four rows above the player, so the lower face, the ledge and the upper face need the extra rows to read from the road.
- **Padded size.** (56 + 15) × (27 + 14) = 2,911, under the 10,240 limit.
- **Vocabulary.** The quarry uses Route 114's Fallarbor terrace grammar: lips `31E`/`314`/`2FD`/`31D`/`31F`, side faces `272`/`270`, two-row south face `269` with corners `26A`/`27A`/`278`, and base lip `271`. The trees are Fallarbor olive on dirt. The door is Fossil Maniac's Tunnel's `347` over `34F`. The steps are General's `0AF`/`0CF`, as on Route 115.

## Connections

| Map | Direction | Offset | To |
| --- | --- | --- | --- |
| Old Quarry Road | `down` | 29 | Cinder Quay |
| Cinder Quay | `up` | −29 | Old Quarry Road. Append it after the existing Kiln Road `up`, offset 27. |

Quarry x = Cinder x + 29.
- The quarry spans Cinder x −29 to 26, and Kiln Road begins at Cinder x 27, so the two spans stay disjoint at x 26/27.
- Cinder's camera reaches quarry x 24 and up on the bottom rows. Rows 19–26 for x 20 and up use primary metatiles only (forest, sand road and rim water). Cinder's rows 0–7 at x 0–26 are primary only as well. Rendering those rows with the other map's secondary tileset gives a pixel diff of 0.
- The cove stays west of x 20, so Cinder never shows water sitting on Sedge Flats' tree line.

## Mouth changes

No cell becomes blocked. No existing warp, sign, NPC, seam or connection moves.

- **Cinder Quay:** (15–16, 0–1) change from `0C7` hedge to sand path: `120`/`122` on row 0 and `128`/`12A` on row 1, all walkable z3. That's 4 cells, blocked to walkable. Row 2 below is already grass.
- **Lantern Tunnel:** Granite Cave's native north-wall doorway, from Steven's Room.
  - `20B 20C 20D` at (18–20, 1) and `213`/`215` at (18, 2) and (20, 2): wall to arch pieces, all still **blocked**.
  - **(19, 2), the door cell, installed closed:** `0x3637`, the `0x237` barred slab under the dark arch, impassable z3. It was wall `0x219`, also blocked.
  - **Open state:** `0x3214`, `0x214` with MB_NON_ANIMATED_DOOR, walkable z3. Set it with `setmetatile 19, 2, 0x214, FALSE` once `0x26F` is set.
  - No walkable cell in the tunnel changes. The worker at (17, 3), the boulder at (21, 3) and slots 0 and 1 stay as they are.

## Road layout

- **Upper tier:** olive forest standing on its lip (row 4), with the face on rows 5–6. The whole tier is scenic and solid.
- **Lower tier:**
  - L1a covers x 0–14 and L1b covers x 25–55. Their lip is row 7 and their face rows 8–9.
  - The **haul-tunnel door** sits in L1a's face at (11, 8–9).
  - Between the two blocks, the **winch recess** (x 16–23, rows 7–13) opens the upper face to view from the road.
- **Winch (landmark):** a timber headframe, with beam `322`–`324` on (18–21, 7), posts `287`/`285` at (18, 8) and (21, 8), and haul drum `320`/`321` at (19–20, 8).
- **Haul road:**
  - Fallarbor sand on dirt, 2 wide, on rows 14–15 from x 10 to x 45.
  - A spur runs up x 10–11 to the door.
  - The steps at (44–45, 17–18) lead down to the Cinder corridor.
- **Stone yard:** cut blocks quarried from the face, at the lower face's foot. There's a two-high stack at x 37–39 (rows 10–13) and single blocks at x 34–35 and x 40–42 (rows 11–13).
- **Cove overlook:** the floor's south edge is a cliff, with its lip on row 16 and its face on rows 17–18.
  - West of x 20 it drops into Kiln Cove (rim water `189`/`181`/`192` with three sea stacks), and that view lasts the whole way along the west road. The sign is at (14, 16).
  - East of x 20 it drops to forest.
  - Boulders at (7, 16) and (48, 16) close the cliff path where the woods begin.
- **Corridor:** the sand road (44–45, 19–26) runs between hedges. The gate is on row 22. A 2 × 2 grass pocket at (46–47, 21–22) opens only from the road beyond the gate.
- **Habitat:** tall grass `0x212` (MB_TALL_GRASS) in two beds, at (13–15, 10–12) and (24–31, 10–12). There's none on the road or in the corridor.
- **Elevation:** all walkable land is z3. Water is z1, with no Surf content. Everything else is blocked z0. The door word is `0x334F`, walkable z3.

**Reachability.** The elevation-aware flood fill from (44, 26) reaches all **297** walkable cells, including the door at (11, 9). With the foreman at (45, 22), it reaches only **8**: the corridor cells (44–45, 23–26). The spur tips are the door (11, 9), the Revive corner (23, 7), and (8, 10) beside the woods.

## Event cells

| What | Cell | Notes |
| --- | --- | --- |
| Warp slot 0, haul-tunnel door | (11, 9) | To Lantern Tunnel slot 2. Approach and arrival at (11, 10). |
| Lantern Tunnel warp slot 2 | (19, 2) in the tunnel | To quarry slot 0. Approach and arrival at (19, 3). Latch flag `0x26F`. |
| Quarry foreman | (45, 22) | Facing down. Talk tile (45, 23). After `FLAG_BADGE03_GET`, stands at **(46, 22)**. |
| Sign, gate | (44, 22) | Solid. The road narrows to x 45 on row 22, and the sign is readable from (44, 23). |
| Sign, haul tunnel | (12, 10) | Beside the door spur. |
| Sign, cove overlook | (14, 16) | On the cliff edge. Readable from (14, 15). |
| Revive (`0x26C` or `0x26D`) | (23, 7) | Back corner of the winch recess. |
| Hidden Stardust (`0x26E`) | (8, 16) | West end of the cliff path, looking over the cove. |
| Hiker, door yard | (9, 12) | Facing right. Sight 1 covers (10, 12) and leaves spur lane x 11 open. |
| Worker, winch recess | (21, 10) | Facing down. Sight 3 covers (21, 11–13). The road isn't covered. |
| Picnicker, overlook | (24, 16) | Facing left. Sight 3 covers (21–23, 16), on the cliff path only. |
| Camper, east grass | (32, 12) | Facing left. Sight 3 covers (29–31, 12), inside the bed. |
| Hiker, stone yard | (43, 12) | Facing down. Sight 2 covers (43, 13–14). Road row 15 and the steps stay open. |

Every sight lane is on z3 floor. The trainers are only suggestions, so move them or change their classes as the level curve needs. Please keep the gate, door, signs and pocket cells where they are.

## Not yet tested

Nothing here has run in mGBA yet, because the map isn't registered. After wiring, Claude will do the following:
- Walk the Cinder mouth in both directions, before and after the Kiln Badge.
- Check that the Kiln Road crossing at Cinder x 36–38 still loads Kiln Road.
- Walk the road end to end, down the steps, into the recess and along the cliff path.
- Take the door to the tunnel and back. Check the tunnel exit's closed state from Lantern Town's side before the latch, and its open state after.
- Take camera-edge captures at both ends and over the seam.
- Check sprite layering under both faces, at the door and on the steps.

Then Claude will score Old Quarry Road, Cinder Quay and Lantern Tunnel in `MAP_AUDIT.md`. Neon's old-save fixtures for every changed cell are ready in `.local/qa/neon-oldsaves-oq/`, with a 10/10 baseline on `bdfbfa7a…`.

**Done 2026-11-20.** Claude walked all of the above on Sol's candidate, revised the forest tips at (46–47, 23), and scored the three maps in [the map audit](../../MAP_AUDIT_ARCHIVE.md#old-quarry-road-cinder-quay-and-lantern-tunnel-2026-11-20).

# Phase 5 zoning: Surf

**Status:** Victor approved this packet on 2026-11-26, including Iona as the HM giver and Lapras from the ferry clerk. S1 passed review and gameplay checks on `e0bde13`. [S1 sign-off](../../MAP_AUDIT.md#surf-s1-gameplay-sign-off-2026-11-26)

This packet covers the five Surf pieces of the [Phase 5 checklist](../ROADMAP.md#phase-5-checklist-victor-2026-11-26). Rows marked **Sol** are proposals. Sol confirms or replaces them, because they are gameplay. The Hush Trench sea route and everything beyond it are in the next packet.

The initial survey uses the validator's on-foot reach and the engine's Surf rules at the Glacier Badge stage. Its script and results are in `.local/qa/claude-surf/`. The Checks below also cover S2 and S3.

## What the survey found

### 1. Surf is already unlocked by the fifth badge (bypass risk)
The engine's field-move table unlocks Surf with `FLAG_BADGE05_GET`, Renn's Dock Badge (`src/field_move.c`). No Surf HM is given yet, but several Gen 9 learnsets teach Surf by level-up, and Meridian already offers them:

| Species | Surf by level-up | How Meridian offers it |
| --- | --- | --- |
| Swampert | Lv. 1, so the summary-screen Move Reminder can teach it | Mudkip line, from Tidepool Cave at 0 badges |
| Mudkip | Lv. 30 | Same, if the player keeps it unevolved |
| Spheal / Sealeo / Walrein | Lv. 40 / 46 / 48 | Coldrun Icehouse and rods, 7 badges |

So after Renn, a player with a Swampert can Surf today. At the Glacier stage the survey finds this opens **no gated land**: one tile at Tidetop (37, 27), the item ball's own islet. Earlier stages haven't been surveyed, and they don't need to be if the unlock moves.

**Proposal (Sol):** unlock Surf with a new Meridian flag that is set when the player receives the Surf HM at Crown Landing, not with the fifth badge. Then no learnset or relearn can open the coast before Crown Landing. The party menu's locked message must stop mentioning a badge.

### 2. Which water Surf opens
In Emerald, the player starts surfing from land at elevation 3 onto surfable water at a different elevation, and gets off onto elevation-3 land. With those rules, the survey counts **4,377 water tiles on 18 maps** that can be reached from land, all inside the current world.

| Mountable now | Water bodies (largest first) |
| --- | --- |
| Lantern Town, Breakwater, Brackish Shore, Causeway, Saltbloom Town | The opening's coast and the saltworks reservoir |
| Tidetop Trail, Sedge Flats, Reedbud Town, Reedcross Village, Reedwater Loop | The river, the marsh channels and the loop's three pools |
| Cinder Quay, Bellmouth City, Foghorn Walk, Dry Dock, Wrackford Port, Fogwatch Village | The harbor coast |
| Coldrun Village, Coldrun Pass | The reservoir and the outlet gorge's two pools |

| Has water but can't be reached | Proposal |
| --- | --- |
| **Crown Landing**: 240 tiles of sea on rows 41–44 below a solid quay wall, and no map connections | **Open it.** This is the sea exit piece below. |
| Copperline: the river gorge has elevation-4 banks | Keep it as scenery. It's a gorge. |
| Old Quarry Road: the flooded pit | Keep it as scenery, a quarry pond behind its rim. |
| Tidepool Cave: the animated pool | Keep it as scenery. It's the baseline showpiece. |
| Moor Road: the tarn | See defect 3. Once fixed, it becomes a small surfable pond with its own table. |

### 3. Water that can be walked on (my defects)
Every native Emerald use of these water metatiles sits at elevation 1. Some Meridian copies sit at elevation 3, so the player can walk on the water like ground:

| Map | Cells | What it is |
| --- | --- | --- |
| **Moor Road** | 56, the whole tarn at (28–34, 30–37) | Route 117's pond copied at elevation 3. MORAG's "far bank" can be reached across the water. |
| **Fogwatch Village** | 26, row 22 from x = 6 | A line of `0x12C` sea along the shore |
| Breakwater | 5: (12, 18), (7, 19), (24, 18), (3, 19), (28, 19) | Shore corners `0x145`/`0x146` |
| Brackish Shore, Causeway, Lantern Town | 1 each: (24, 20), (40, 13), (27, 19) | Shore corners |

The fix sets them to elevation 1, as native Emerald does. These are my files. Each fix removes walkable cells, so it's listed under Save safety.

### 4. Seas that run off the map
On 12 maps the player could Surf to the edge of the map and stop against an invisible wall:

| Map | Edge hits |
| --- | --- |
| Causeway | 72 |
| Cinder Quay | 65 |
| Brackish Shore | 57 |
| Foghorn Walk | 56 |
| Bellmouth City | 54 |
| Breakwater | 40 |
| Wrackford Port | 38 |
| Lantern Town | 32 |
| Dry Dock | 29 |
| Fogwatch Village | 26 |
| Sedge Flats | 21, where the river runs off the top edge |
| Tidetop Trail | 16, the same river |

AGENTS.md asks for dead ends to be framed and future connections to read as clearly closed. The plan is under the coast check below.

### S2 edge calls (Claude, 2026-11-26)

These calls follow Neon's walks of all 20 maps (`.local/qa/neon-surf-s2/`). Since Sol's `3970f38`, the off-map border also draws open water under General sea rocks.

- **Open horizon, kept as is.** The south edges of Lantern Town, Breakwater, Brackish Shore, Causeway, Cinder Quay, Dry Dock, Wrackford Port, Fogwatch Village and Crown Landing, and the north edges of Bellmouth City and Foghorn Walk. The short invisible walls where a sea seam meets a shorter neighbour (Brackish (0,27), Causeway (0,28–29), Cinder Quay (0,24–33) and Dry Dock (0,27–29)) count as part of that horizon.
- **Closed by composition in `8bcf4a5`.** Causeway's east sea now ends at a shore at x=61 instead of meeting Saltbloom's hedge. Breakwater's beach ends in a tree at its west edge. Reedbud's pond gets an east shore and the house a solid roof. Route 1's pond is surfable again.
- **Closed by native rock weirs, which Neon is drafting.** The Tidetop and Sedge Flats river mouths, plus a spur at the west end of the Sedge cove.
- **Accepted for now and logged for Phase 7.** Where land meets a water edge at a map corner, the single 2×2 border draws trees straight over the off-map sea. This affects Crown Landing's west and east edges, the north-west and north-east of Bellmouth and Foghorn, Cinder Quay's east edge, Dry Dock's south-east and Wrackford's south-west. Fixing it needs an engine rule for shore lips past the boundary, not more layout work. Dry Dock's single-tile notch beside the gangplank and Wrackford's pavement launch at (2,17) are minor and read correctly.

## The five Surf pieces

| Piece | Plan | Owner |
| --- | --- | --- |
| **Surf HM and unlock** | **Iona** hands over the Surf HM at the chart house when she clears the player, because she charts the safe approach to the trench. A player who already has the clearance flag (`0x287`) from an old save gets it on the next talk. The new flag drives the field-move unlock (finding 1). The TM case fallback follows Mina's TM pattern. | **Sol:** the giver, flag, text and engine change. Claude edits the lines. |
| **Lapras at Crown Landing** | A one-time gift after the HM, with Gen 9 legal moves and a level at or below the curve. It follows the [gift rules](../PHASE7_POLISH_NOTES.md), including the full-party fallback. The ferry clerk gives it, as the old tow companion of a ferry that can't sail yet. | **Sol:** the species entry, level, flag and giver. Claude places any new object. |
| **Coast and river check** | Fix the walkable water (finding 3). Then go through all 18 mountable maps in mGBA:<br>- Every shore must read as a shore.<br>- Every landing point must be a clean bank.<br>- No seam across water may jump to land.<br>- Each map edge from finding 4 gets one of two treatments. Where the sea plainly continues, add a native rock or reef line a few tiles out, so the edge reads as closed. Where it already reads as open horizon, as on Emerald's sea routes, keep it and confirm the border water draws correctly.<br>The Sedge Flats and Tidetop river mouths get a closing bank or rocks. | Claude |
| **Crown Landing sea exits** | **Built in S1:** the seawall on row 40 became a low grass bank over the shore water (x 4–57), using Slateport's harbor bank assembly, so the whole quay is a launch point. The open south edge east of x=29 is reserved for **Hush Trench** in the next packet.<br>**Victory Strait** stays closed until the transmitter falls. The shutdown flag hides the patrol boat at (24,43), opening the one-tile lane to (24,44). The future south connection must stay within x=20–28, offset 20 and width at most 9, so it cannot bypass the reef.<br>**Ferry Run** is reserved for the west edge, which remains an open horizon until the postgame connection. The ferry clerk and harbor notice announce that service is suspended. | Claude composes. **Sol** owns the patrol boat's flag and script. |
| **Surf and rod tables** | Give every mountable body of water a Surf table, plus rod tables where its banks are fishable. That's 18 maps plus the fixed Moor Road tarn, following the [roster plan](../POKEDEX_ROSTER_PLAN.md) by badge. Each table must be reachable at the stage it's listed. Update the availability report. | **Sol** |

**Group A inputs for S3.** Route 1's inland pond (32 water tiles, x=11–21 and y=5–8) needs a freshwater pool. The native lookup uses one water table and one fishing table per map, so S3 needs to account for the pond and coast sharing Route 1. The bank at (10,6) faces fishable water and is reachable at zero badges. The Reedwater Loop north pool (72 tiles, x=30–45 and y=4–8) has a bank at (31,8) reachable with the Reed Badge. Surf in both spots requires HM03. Use the revised water extents for the Causeway sea, which ends at x=61, and Reedbud's smaller east pond. Regenerate availability when the S3 tables are integrated.

## Save safety
- **Cells that change on existing maps:**
  - The walkable-water fixes: Moor Road (56), Fogwatch (26), Breakwater (5), and Brackish Shore, Causeway and Lantern Town (1 each). These cells become blocked on foot.
  - Crown Landing's launch stair. This opens cells and blocks none.
  - The rock and reef lines are all on water. At Crown Landing, old saves on the new reef at x=20–23 or 25–28 and y=43–44 resume on the quay at the same x on row 40.
  - In Group A, Causeway's new forest (x=62–65, y=22–29) sends Continue north to the same column on row 18 for x=62–63 or row 17 for x=64–65. Breakwater's new tree at x=0–1 and y=17–18 sends Continue to (2,17). Reedbud's new solid roof at x=28–33 and y=19 sends Continue to (28,18). The 187 raised tiles, including nine Reedbud water-to-grass cells, keep their coordinates and resume on foot.
- **Old saves standing on a fixed water cell** Continue on a nearby bank on the same map. The same recovery applies to pending Continue warps by coordinates. A pre-HM save therefore cannot resume on water and skip the new unlock.
- **Saving while surfing:** once the Surf HM is received, Continue keeps the player's coordinates on collision-free surfable water. The engine restores the surfing avatar from the destination tile. Neon tests it on the sea, a pond and a seam.
- No map ID, warp slot, sign or NPC moves. The new flags and the gift are append-only.

## ID reservations
| ID | Purpose |
| --- | --- |
| `0x288` | `FLAG_MERIDIAN_SURF_RECEIVED`, set after Iona's HM gift succeeds |
| `0x289` | `FLAG_MERIDIAN_CROWN_LAPRAS_RECEIVED`, set after the ferry clerk gives Lapras to the party or PC |
| `0x28A` | `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`, reserved for the transmitter and the patrol boat's hide flag |
| Crown Landing outdoor object 12 | Reserved for the patrol boat. The Lapras gift uses the existing ferry clerk. |

Meridian uses Iona's HM gift as its field Surf authorization, in place of Emerald's fifth badge requirement. This keeps level-up and relearned Surf from opening the coast early.

## Checks
- **Before the HM:** a party Swampert that relearned Surf can't Surf anywhere, before or after Renn.
- **After the HM:**
  - Surf works from every mountable map.
  - Swampert, Lapras and any HM learner can use it.
  - Getting off works on every clean bank.
- **Bypass:** re-run the survey on the final layouts. Nothing gated should open, except Crown Landing's sea.
- **Walkable water:** in mGBA, the fixed cells block on foot and allow surfing. An old save standing on the Moor Road tarn Continues onto the bank.
- **Saves:** Save and Continue twice while surfing on the sea, a pond and a seam.
- **Closures:** before the shutdown, the patrol boat holds the strait. The west horizon has no Ferry Run crossing until the postgame connection.
- **Gift:** Lapras with a full party, then Continue.
- **Tables:** one encounter per new table. The availability report and the validator are updated.
- **Standard checks:** the validator, Gen 9 legality, the assembly scan and Neon's D-pad walks. Claude scores every changed map.

## Building order
| Batch | Pieces |
| --- | --- |
| **S1** | The walkable-water fixes, the Surf HM and unlock, the Continue changes and Crown Landing's launch bank. The ROM can then Surf safely. |
| **S2** | The coast and river check across all 18 maps, the edge closures, and Lapras. |
| **S3** | The Surf and rod tables and the availability report. Sol can draft these in parallel with S2. |

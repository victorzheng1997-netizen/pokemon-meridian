# Windbreak Village and the Clayturn Day Care: layout and wiring

Claude composed and wired these on 2026-11-23 while Sol was out of budget, for Sol's audit. The IDs are in [ZONING.md](ZONING.md#id-reservations). Neon's research is in `.local/qa/neon-badge7-research/` and its room drafts are in `.local/qa/neon-badge7-interiors/`.

## Windbreak Village (map 88, layout 874), 32 × 24, General + Slateport

Neon's research picked General + Slateport, the only pairing with a real walk-under shelter. It also matches Highmoor.
- **Layout files:** `.local/qa/claude-badge7/wb1/map.bin` (SHA-256 `039bfc5412469c6c442c50fd355f7a27100869729ce54d7586f86dd87b5a3fbc`), built by `.local/qa/claude-badge7/windbreak.py`.
- **Lane:** a dirt lane runs west to east on rows 11–13. Both seams are on those rows.
- **Landmark:** a low white-stone rim on three sides (General `03D`–`04F`) shelters a grass court. Inside is Slateport's walk-under canopy (`270`–`27A`, posts `263`/`264`), with a paver walk down to the lane and a route board at (12, 8).
- **Houses:**
  - A: Route 114's five-wide General cottage, door (4, 7).
  - B: the Slateport townhouse, door (25, 7).
  - C: Route 117's four-wide General cottage, door (23, 18), reached down the x 26–27 corridor.
- **Lookout:** a fenced terrace above a rock ledge, south-west, with a sign at (8, 15).
- **No bench:** neither tileset has one, so the canopy is the place to rest.
- **Seams:**

  | Map | Seam | Offset |
  | --- | --- | --- |
  | Copperline | `right` | 5 |
  | Windbreak | `left` | −5 |
  | Windbreak | `right` | −2 |
  | Highmoor | `left` | 2 |

  These join Copperline's trail (rows 16–18) to the lane (rows 11–13), and the lane to Highmoor's entrance (rows 13–15). They replace the interim Copperline ↔ Highmoor link.
- **Events:**
  - 8 residents: the shelter keeper, a bridge-crew worker, a kid, the lookout watcher, a neighbour, a wind-diary girl, a traveller and an elder.
  - Two lines change after the Summit Badge.
  - 3 door warps, plus the route board and lookout signs.
- **Region map:** the new `MAPSEC_MERIDIAN_WINDBREAK` ("WINDBREAK VILLAGE") shares Copperline's cell, (15, 6).

## Interiors (maps 89–92, layouts 875–878)

Neon's drafts are installed unchanged. Claude reviewed each render, and every room's BFS reaches every NPC.

| Map | Room | Size | Exit to |
| --- | --- | --- | --- |
| 89 Watch House | Weather watcher's cottage (house A) | 10 × 9 | Windbreak slot 0 |
| 90 Hearth House | Soup-on-the-stove rest house (house B) | 11 × 8 | Windbreak slot 1 |
| 91 Bunkhouse | Bridge-crew bunkhouse (house C) | 10 × 9 | Windbreak slot 2 |
| 92 Clayturn Day Care | Native Route 117 Day Care room | 12 × 9 | Clayturn slot 4 |

## Clayturn Day Care

- **Layout:** the widened Clayturn from [CLAYTURN_DAYCARE_LAYOUT.md](CLAYTURN_DAYCARE_LAYOUT.md) is installed, and `LAYOUT_MERIDIAN_CLAYTURN` is 46 wide. The new door (37, 9) is warp slot 4. The fork sign moved to (32, 9), and its text is shortened. A Day Care sign stands at (35, 9).
- **Native scripts:** the Day Care Lady is object 1 in the room, because the native script moves `LOCALID_DAYCARE_LADY` (= 1). She runs `Route117_PokemonDayCare_EventScript_DaycareWoman`. The Day Care Man stands outside at (36, 12) and runs `Route117_EventScript_DaycareMan`.
- **Clayturn's on-transition** follows Route 117:
  - the man steps to (38, 12) while an Egg is waiting;
  - deposited Pokémon appear in the paddock (`OBJ_EVENT_GFX_VAR_0/1`, `getdaycaregfx`, `FLAG_TEMP_1/2`), facing each other by compatibility.
- **Sol's check:** whether the engine's Day Care step experience fits the Gen 9 standards. It's unchanged native behaviour for now.

## Validator

- The Windbreak maps join the post-Copper-Badge reachability group, alongside Copperline and Highmoor.
- The paddock interior (40 tiles) and the space behind the Day Care counter (5 tiles) are listed as intentional disconnected areas.
- The two paddock Pokémon objects show up as unreachable objects. That's expected, because they're inside the fence.

## Evidence

- **ROM `wire5`:** `9686827e191eb47c125ae946a3b66d64b9f3ba2e40e5d7e80281b2178fae1e87`. **ELF:** `65c24523065c16b1eda0e07db9d34a221e7dea5bfd2dc1b0023acd05fe5a1951`. Both are in `.local/qa/claude-badge7/wire5/`.
- **Validator:** passes on all 93 maps.
- **Legality:** 0 problems.
- **Text:** none of the new lines scroll to a third line.

## Not yet done

- **mGBA walk and scores:** Copperline, Windbreak and its three houses, Clayturn and its Day Care, and the Highmoor Gym, all with mGBA captures. This includes both new seams in both directions and old saves standing on the old Copperline ↔ Highmoor seam.
- **Day Care checks:** deposit, withdraw, Egg pickup and paddock display, then Save and a repeat Continue.
- **Pacing runs** for the Badge 7 stretch.
- **Sol's audit** of the IDs, the wiring, the item picks and the Day Care mechanics.

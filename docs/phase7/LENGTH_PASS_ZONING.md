# Length pass zoning packet

**Claude, 2026-12-04. Approved by Vic the same day.** Vic also asked that Emerald assets be reused wherever they make sense, indoors and outdoors: native buildings, set pieces and tilesets on the new outdoor maps, and native Emerald room layouts for interiors when one fits, such as the Weather Institute floors for the Storm Station or the standard clinic and houses. **Slice 3 reuse rule (Vic, 2026-12-04):** reuse as many Emerald assets as make sense, especially indoors. Generic rooms (the clinic, the small houses, shop counters) are copied exactly from the native layouts into Meridian's own layout files. Story places and dungeons, such as the Storm Station, keep the native assemblies and room style but get a Meridian floor plan, not a floor-by-floor copy. Signal Tower 4F and Frostline Trail are built from the tilesets they must match. This is the one packet for the whole [length pass](LENGTH_PASS.md), as [Working pace](../standards/WORKING_PACE.md) asks. For each site it lists the entrances, the unlock, the rewards, the footprint and any existing walkable cell that changes. Sol's level bands come with it as a separate table. The asset check was done against native renders in `.local/qa/claude-length/ref/`.

## Summary of changes to existing maps

Only two existing walkable or solid cells change in the whole pass. Everything else is new maps, retargeted connections, events and scripts.

| Map | Change | Why |
| --- | --- | --- |
| Windbreak Village | Trees at (8–9, 0–1) become a path north, which runs down the open lane at x 8–9 to the road (row 11). Windbreak gains an **up** connection to the Mast yard at offset −6, so Windbreak x 8–9 meets yard x 14–15. *(Moved from (22–23) at composition, because hedges at (23, 5–7) narrowed that lane to one tile.)* | Entrance to the Windbreak Mast |
| Signal Tower 3F | One free floor cell on the north wall becomes an up-stair. Its warp is appended after the down stair (slot 0). | Entrance to 4F |
| Cloudstep Path | No cells change. The **right** connection moves from Coldrun to Sleetfold. | New road |
| Coldrun Village | No cells change. The **left** connection moves from Cloudstep to Frostline Trail. | New road |
| Copperline, Relay HQ 1F/B1F, Icehouse, Gyms 6–8 | No cells change. Only events and scripts. | Jobs and juniors |

Opening the Windbreak trees adds walkable cells. It doesn't remove any, so it passes the walkability lock.

## Badge 5 → 6

**Relay HQ second job** (Relay HQ 1F and B1F, Copperhold)
- **Entrance and unlock:** the existing Relay HQ door, on arrival as now.
- **Flow:** part one restores local power so the stuck worker at the B1F console can leave. Part two reroutes the same panel to print the power log. Copperhold's tram relay prompt then points onward.
- **Cells:** none. It uses the existing floor and console tiles, with new events only.
- **Reward:** the power log (story). The worker gives a small item, which Sol picks from what's in stock.

**Copperhold Gym:** 2 new juniors on existing floor cells, off the forced line to Halda.

## Badge 6 → 7

**Copperline storm-watch** (Copperline)
- **Unlock:** as now. The rescue starts at the bridge.
- **Flow:**
  1. Feathers and a torn net trail lead from the west bank toward the river.
  2. The player picks which side of the windbreak to brace. The east side is the right one, and the wrong side gives a hint and lets the player try again.
  3. The rival works the winch while the player reaches the Wingull.
- **Cells:** none. The trail is made of object events on open grass, away from the crossing.
- **Payoff:** the first house in Windbreak has a lookout who saw "a light on the ridge" when the storm turned. That points to the Mast.

**Windbreak Mast** (3 new maps)

| Map | Size | Tilesets | Native reference | Contents |
| --- | --- | --- | --- | --- |
| Mast Yard (outdoor) | about 30×24 | General + Mossdeep | Mossdeep's red lattice launch towers, white fences, rock ledges and red-roof sheds | The mast is two red lattice towers on a fenced pad. A control shed with a door leads to B1. A guard hut, a supply shed, cliff ledges and 3 trainers. |
| Cable Gallery (B1) | about 30×24 | General + BikeShop | New Mauville's floor switches and the barriers they toggle | The cable runs are New Mauville's switch barriers, with 3 switches whose states show on the floor. 4 trainers. The lift to the deck is at the far end. |
| Mast Deck | about 16×12 | General + Facility | Mossdeep Space Center 2F consoles | The storm board and consoles. BRIGID and 2 crew. |

- **Entrance:** the new path north from Windbreak at (8–9, 0–1).
- **Unlock:** after the Copperline rescue. Before that, a SLUICE guard stands in the path ("Restricted while the weather's up").
- **Gate:** the Highmoor Gym stays locked until the Mast is done. The door shows "Corwin is up on the ridge with the watch." Saves with Badge 7 skip the gate, and for them the Mast is still there as optional content.
- **Rewards:** the supply shed has a **Damp Rock**. BRIGID gives a **Heat Rock** after the battle ("I won't be needing these"). The gallery has one hidden item. VANE's note is on the deck.
- **Fixed:** the lift and every switch state are visible, the gallery resets to a known state on Continue, and the exit stays reachable.

**Highmoor Gym:** 1 new junior on an existing floor cell.

## Badge 7 → 8

**Signal Tower 4F** (new map, about 16×12, Building + Facility as 3F)
- **Entrance:** the new up-stair on 3F.
- **Unlock:** the same post-Corwin climb as now. Hale's gate and the 3F reset don't move.
- **Contents:** the antenna room and 2–3 watch trainers. The storm observation gives PELL's survey its bearing. A window rail looks out over HUSH TRENCH.
- **Reward:** one item, for example a **Max Elixir**.

**Sleetfold Village** (new town, about 40×30, General + Fortree)
- **Entrance:** from Cloudstep Path's east edge. The seam rows match Cloudstep's existing exit (rows 13–14).
- **Layout:**
  - The clinic is on the arrival street and has a shop counter.
  - 3 houses use the General 4×4 house.
  - The sheep folds are General wooden fences on grass. They are **wooden, not stone**, because no native stone wall reads right at this scale.
  - The **weather cairn** is a General 2×2 boulder with a signpost and a wind sock. There's no native cairn, so this is a stand-in.
  - The **Storm Station** stands at the upper end, using Route 119's Weather Institute exterior, which is on the Fortree tileset.
  - The Frostline gate is on the east edge.
- **Snow:** Sleetfold sits *below* the snow line on purpose, because Fortree can't share a map with the Sootopolis snow. The snow starts on Frostline Trail, the way Cloudstep's white cliffs already lead into Coldrun.
- **Interiors:** the clinic uses the standard clinic layout. The 3 houses use the standard small house. Claude designs them (Vic, 2026-12-04: Claude designs every new map).
- **Fly:** the landing is in front of the clinic, using the map-section cell from Sol's Town Map trial.

**Storm Station** (2 new maps, the Weather Institute interiors at about 20×13 and 20×11, Building + Lab)
- **Entrance:** the station door in Sleetfold.
- **Unlock:** open on arrival.
- **Contents:**
  - 1F: forecasters at their desks and the storm board, built from the Lab tileset's wall computers. 4 trainers.
  - 2F: the instrument loft. 3 trainers, then BRIGID.
  - VANE's scene plays after the battle.
- **Gate:** a SLUICE crew member blocks the Frostline gate until the Station is done. Saves with Badge 8, or that have already been in Coldrun, skip it.
- **Rewards:** BRIGID gives an **Icy Rock** and a **Smooth Rock** after the battle. That completes the four weather rocks with the Mast. The station log is a story item for IONA, if Sol's flags allow it. Otherwise it's a line of dialogue.

**Frostline Trail** (new route, about 70×30, General + Sootopolis like Cloudstep and Coldrun)
- **Entrance:** from Sleetfold's east edge. Its east edge meets Coldrun's existing west entry rows (about 26–28) and its tree line.
- **Layout:**
  - It climbs from grass in the west to snow in the east. The snow uses the kit already used on Cloudstep and Coldrun.
  - 8 trainers.
  - An optional **tarn** pocket to the north: a cold still pool ringed with white rock, using the same Sootopolis water as Coldrun's reservoir. It has an item and a view back down the coast, and returns to the trail. The pool is **still water, not ice**, because Sootopolis has no ice floor.
- **Wild:** a new table of snow-line species, chosen by Sol from the regional Pokédex.
- **Reward in the pocket:** one item, for example a **Big Pearl** or an evolution item that isn't sold yet.

**Icehouse pressure test** (Icehouse)
- **Unlock:** as now. Talking to MINA starts it.
- **Flow:** take the upstream reading on the north shelf and the downstream reading near the lower exit. MINA then signs the log, which keeps the existing log flag. The existing slide and the Never-Melt Ice shelf stay on a branch marked with a sign.
- **Cells:** none. The two gauges are background events on rock or wall tiles. The readings use existing walkable paths, including one slide.

**Coldrun Gym:** 1 new junior on an existing floor cell.

## Asset check

| Set piece | Native source | Verdict |
| --- | --- | --- |
| Relay mast | Mossdeep red lattice towers | ✓ Used without the rocket |
| Satellite dish | Mossdeep Space Center roof | Only as part of the Space Center building, so it isn't used |
| Fenced compound and sheds | Mossdeep white fence and red-roof houses | ✓ |
| Cable runs and switches | New Mauville barriers and floor switches | ✓ A native toggle mechanic |
| Lift | New Mauville or Facility stairs | ✓ Shown as a stair or lift pad |
| Storm board and consoles | Weather Institute and Space Center wall computers | ✓ |
| Storm Station exterior | Route 119 Weather Institute, Fortree tileset | ✓ |
| Sheep folds | General wooden fences | Stand-in: wooden, not stone |
| Weather cairn | General boulder, sign and wind sock | Stand-in: no native cairn |
| Snow-line terrain | Sootopolis white rock and the snow kit | ✓ Already in use |
| Tarn | Sootopolis water ringed with white rock | Stand-in: still water, not ice |

## Checks on every new or changed map

Vic, 2026-12-04: no invisible walls, no broken tree trunks or tips, and no misaligned tiles. Run the invisible-wall scanner, `scan-tile-pairs.py` with the tree rules and `scan-assemblies.py`, then check the full render and walk frames by eye.

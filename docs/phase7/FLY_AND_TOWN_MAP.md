# Fly and the Meridian Town Map: design (Phase 7 slice 6a)

This is the design for Phase 7 piece 6. Claude wrote it on 2026-11-30, taking over the draft Sol started in thread f809def5 before that thread died. It's a design only: nothing is wired yet. Slice 6b wires it, and 6c signs it off in mGBA on the same ROM as the new map art.

**Victor's decisions** ([ROADMAP](../ROADMAP.md#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor), decisions 8 and 9):
- Fly is given after Badge 5 (Renn, Wrackford Port), and its use in the field unlocks at Badge 5.
- Towns without a clinic land at a town landmark.
- The Town Map opens from a **MAP** entry in the Start menu, not from a key item.
- The map screen is redrawn from Hoenn into the Meridian peninsula.

## 1. Engine facts this design rests on

- **The region map grid** is 28 × 15 cells (`src/region_map.c`, `MAP_WIDTH`/`MAP_HEIGHT`). Each map section has one cell (`x`, `y`, `width`, `height`) in `src/data/region_map/region_map_sections.json`. The Meridian sections are already appended there with names, but they're placed on Emerald's Hoenn art.
- **Fly eligibility** comes from `GetMapsecType()` in `region_map.c`. Each Hoenn city checks its `FLAG_VISITED_<TOWN>`. The landing spot comes from `sMapHealLocations[mapsec]`, which points at a heal location.
- **Meridian's heal locations** (`src/data/heal_locations.json`) put `map`/`x`/`y` *inside* each clinic. They're used only as whiteout respawns, and the saved `lastHealLocation` is matched against them. **Don't change them.** If their coordinates moved, old saves' last heal location would stop matching. Fly gets its own destination table (§3).
- **The 16 Hoenn visited flags** (`FLAG_VISITED_LITTLEROOT_TOWN` … `FLAG_VISITED_EVER_GRANDE_CITY`, system flags `0x86F`–`0x87E`) are set only by the scripts of the Hoenn town maps themselves, and no Meridian warp reaches those maps. So they are clear on every Meridian save, and there are exactly 16 of them for our 16 settlements. We reuse them, renamed through `#define` aliases. That needs no new save space and leaves the flag IDs unchanged.
- **Fly's field permission** is `FIELD_MOVE_FLY` in `src/field_move.c`, currently `BADGE_UNLOCK` at `FLAG_BADGE06_GET`. It moves to `FLAG_BADGE05_GET`.

## 2. Destinations, landings and visited flags

There are 17 Fly destinations: the 16 settlements of the [region plan](../REGION_PLAN.md) plus the Pokémon League.

The **landing** is the walkable tile directly south of the named door, the same way Emerald lands in front of a Pokémon Center. Every landing has to be confirmed in mGBA in 6c: it must be walkable, not blocked by an object, and face the right way.

| # | Destination | Map (section) | Landing | Landmark | Visited flag (reused) |
|---|---|---|---|---|---|
| 1 | Seabell Town | MeridianBreakwater (BREAKWATER) | 6,8 | player's home door, as in Littleroot | `0x86F` LITTLEROOT |
| 2 | Lantern Town | MeridianLanternTown | 14,7 | red-roof Center door | `0x870` OLDALE |
| 3 | Saltbloom Town | MeridianSaltwick | 24,11 | clinic door | `0x871` DEWFORD |
| 4 | Reedcross Village | MeridianReedcross | 20,8 | Mender's house, the boardwalk centre (no clinic) | `0x872` LAVARIDGE |
| 5 | Reedbud Town | MeridianReedbud | 6,10 | clinic door | `0x873` FALLARBOR |
| 6 | Cinder Quay | MeridianCinderQuay | 7,10 | clinic door | `0x874` VERDANTURF |
| 7 | Clayturn Town | MeridianClayturn | 37,10 | Day Care door (no clinic), handy for breeding | `0x875` PACIFIDLOG |
| 8 | Bellmouth City | MeridianBellmouth | 24,37 | clinic door | `0x876` PETALBURG |
| 9 | Fogwatch Village | MeridianFogwatch | 10,9 | market shop door (no clinic) | `0x877` SLATEPORT |
| 10 | Wrackford Port | MeridianWrackford | 7,12 | clinic door | `0x878` MAUVILLE |
| 11 | Copperhold City | MeridianCopperhold | 11,19 | clinic door | `0x879` RUSTBORO |
| 12 | Windbreak Village | MeridianWindbreak | 25,8 | Hearth House door (no clinic) | `0x87A` FORTREE |
| 13 | Highmoor Town | MeridianHighmoor | 10,12 | clinic door | `0x87B` LILYCOVE |
| 14 | Coldrun Village | MeridianColdrun | 9,16 | clinic door | `0x87C` MOSSDEEP |
| 15 | Crown Landing | MeridianCrownLanding | 53,8 | clinic door | `0x87D` SOOTOPOLIS |
| 16 | Gull's Rest | MeridianGullsRestHarbor | 19,30 | clinic door. Harbor and Heights share the section, so the harbor is the landing. | `0x87E` EVER GRANDE |
| 17 | Pokémon League | MeridianLeagueGate (LEAGUE_GATE) | 15,6 | League lobby door | existing `FLAG_ENTERED_ELITE_FOUR` (`0x107`) |

Route, cave and dungeon sections are never Fly destinations. They show on the map but can't be selected.

## 3. How it works

1. **The destination table.** Add one `sMeridianFlyDestinations[]` in `region_map.c`, keyed by map section and holding `{map group, map num, x, y, visited flag}`. Three things read it:
   - the cursor's can-fly check (`GetMapsecType`);
   - drawing the town icons;
   - the warp when Fly is confirmed (`SetFlyDestination` / `CB2_FlyMap` exit).

   One table keeps them in step. Hoenn sections stay in the engine but are unreachable.
2. **Marking a town visited.** On every map load, including Continue and warps but not on the fly map itself, find the current map's section in the table and set its flag. A single C hook in the overworld load path covers all 17, so no per-map script is needed.
3. **The Fly gate.** Using Fly needs:
   - Badge 5 (`field_move.c`);
   - a Pokémon that knows Fly;
   - being outdoors. Emerald's `MAP_TYPE` rules stay, so there's no Fly from interiors, caves or the League.

   On the fly map, only visited destinations can be picked.
4. **Story-sequence safety.** Fly is outdoor-only, which already rules out most scripted interiors. 6b audits the outdoor scenes that hold the player in a sequence: the salvage-rig chapters, the postgame survey stages, and any route coordinate trigger that expects the player to arrive from a direction. Each one either blocks Fly for its duration or is shown to be safe to leave and come back to.

## 4. Old saves

There's a one-time migration on Continue, guarded by a new permanent flag (`FLAG_MERIDIAN_FLY_MIGRATED`, taken from a confirmed spare). It runs after the pending-warp and last-location handling. It sets a town's visited flag only from proof:
- the current map's section;
- the section of the saved last heal location;
- the town's own Gym badge (Badges 1–8 → Saltbloom, Reedbud, Cinder, Bellmouth, Wrackford, Copperhold, Highmoor, Coldrun);
- Seabell and Lantern for any save past the opening, since both are on Route 1 before the first Gym;
- for the Gym-free towns (Reedcross, Clayturn, Fogwatch, Windbreak) and for Crown Landing and Gull's Rest, a one-time flag that can only be set inside that town. 6b lists the exact flags. If a town has no such flag, the player unlocks it by walking in again.

**The migration never infers a town from badge count alone.** It's idempotent, because the guard flag is set last, and it's tested with repeat Continue.

## 5. Getting Fly

- **After Renn's badge at Wrackford Port, the rival (Rowan or Marin) hands over HM02.** This sets a new permanent flag, `FLAG_MERIDIAN_FLY_RECEIVED`.
- The rival waits in Wrackford until HM02 has been received. That also covers old saves that already have Badge 5 or more.
- The handoff can be repeated if the Key Items pocket is full.

## 6. The MAP entry in the Start menu

- **The new entry.** Add `MENU_ACTION_MAP` to `src/start_menu.c`, shown in the normal field menu from the start of the game. The order is POKéDEX, POKéMON, BAG, **MAP**, PLAYER, SAVE, OPTION, EXIT.
- **It leaves out** the Battle Pyramid menu, Safari, link and multiplayer menus.
- **The callback** opens the same region-map viewer the Town Map key item uses, then returns to the field.
- **It only views.** Fly still goes through the party menu, as in Emerald, so the map needs no Fly checks of its own.
- **Save data.** The cursor position is RAM only, so the new row adds nothing to the save.

## 7. Grid for the peninsula art

These cells are projected from the [north-star map](../maps/meridian-region-plan.svg), so the coastline and order are kept. Claude draws the art against these cells and keeps the section IDs unchanged. Only `x`/`y`/`width`/`height` change in `region_map_sections.json`. Routes stretch across several cells to link their towns.

| Row | Cells (x → section) |
|---|---|
| 1 | 10 Crown Landing · 11 Coldrun Pass · 13 Coldrun |
| 2 | 13 Cloudstep Path |
| 3 | 9 Victory Strait · 14 Highmoor · 16 Copperline |
| 4 | 11 Hush Trench / Drowned Gauge · 16 Windbreak |
| 5 | 17 Wrackyard · 18 Copperhold |
| 6 | 7 Ferry Run · 8 Victory Road / Headland Ledge / League Gate · 14 Moor Road · 18 Fogwatch · 20 Wrackford |
| 7 | 10 Farwater Shoals · 16 Bellmouth · 18 Foghorn Walk · 20 Dry Dock |
| 8 | 17 Clayturn |
| 9 | 9 Gull's Rest · 18 Kiln Road |
| 10 | 15 Old Quarry Road · 16 Tidetop Trail |
| 11 | 15 Tidepool Cave · 16 Reedcross · 19 Sedge Flats |
| 12 | 10 Route 1 · 12 Route 2 · 16 Reedwater Loop · 19 Cinder Quay |
| 13 | 8 Seabell · 11 Lantern · 14 Saltbloom · 17 Reedbud |

The islands (Newmoon Islet, the Salvage Rig) go in the sea cells south of Gull's Rest. The Pokédex AREA page reads this same grid, so its habitat glows get checked in 6c.

## 8. Tests for 6b and 6c

- **Every destination:**
  - each of the 17 landings is walkable;
  - flying in and out of each one works;
  - whiteout still returns to the right clinic.
- **Unlocks:**
  - towns you haven't reached can't be picked;
  - with no Badge 5 there's no Fly;
  - with Badge 5 but no HM there's no Fly.
- **Where Fly can be used:** not indoors, not while surfing past a gate, and not during the story sequences from §3.4.
- **Old saves:**
  - legacy saves at Badge 4, at Badge 5 and above, and postgame;
  - migration results, with no late town seeded without proof;
  - pending warps, and repeat Continue.
- **Getting Fly:** the rival handoff from a fresh save and from old saves, plus the full-pocket retry.
- **The MAP entry:** it opens and closes from every normal field state, and it is absent in the Pyramid, Safari and link menus.
- **The Pokédex:** AREA glows for land, fishing, day/night and the Safari Zone on the new art.

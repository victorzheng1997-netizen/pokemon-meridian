# Cloudbreak Summit Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give Rayquaza its own map, Cloudbreak Summit, reached by stairs from the Headland Ledge nook, with a short arrival scene before the battle.

**Architecture:**
- One new map and layout, appended at the end of the Meridian map group and the layout list.
- The map uses a new secondary tileset, `gTileset_MeridianSummit`, because Pacifidlog has all 504 of its tiles in use. The new set copies Pacifidlog's palettes and the Sky Pillar tiles it reuses, and adds drawn cloud, pillar and circle tiles.
- No new flags or vars. The Rayquaza flags and its hide flag are reused, and the scene runs off a temp var.

**Tech stack:** poryscript, pokeemerald-expansion 1.17.2 data (`layouts.json`, `map_groups.json`, tileset headers), Python/PIL composers in `.local/qa/claude-rayquaza/`, mGBA harness.

**Spec:** `docs/superpowers/specs/2026-12-07-rayquaza-summit-design.md`

Vic said "build it", so execution is native: Claude builds every task, and the checks below are the gate.

## Global Constraints

- No new flags or vars. Only one flag slot is left below the SB3 limit.
- No new MAPSEC. MAPSEC_NONE is 253, the same as METLOC_SPECIAL_EGG, so another section would turn Rayquaza's met location into the Egg value. The summit uses MAPSEC_MERIDIAN_HEADLAND_LEDGE with `show_map_name: false`, and the tablet carries the name.
- Existing map IDs, layout IDs, warp slots and object local IDs keep their values. New entries are appended.
- Rayquaza is Lv. 65 before the Hall of Fame and Lv. 70 after.
- The retry and capture rules don't change: the Hall of Fame clears TRIED when Rayquaza isn't caught.
- No em or en dashes in game text.
- Fix builds use RELEASE=1.
- Commit by path, and push only main.

## Review Focus

1. **Continue on the summit** before and after the scene. The player must move, and no frame-table script may lock the player (the FB63 lesson).
2. **Coming back after a run or loss before the Hall of Fame.** Rayquaza is hidden, the scene doesn't fire again and the weather is sunny.
3. **Coming back after the Hall of Fame without a catch.** Rayquaza is back, the scene plays again and the battle is Lv. 70.
4. **Headland Ledge never shows Rayquaza again**, whatever the flags.
5. **The stairs work both ways**, and you can't get stuck on a sky tile next to them.

---

### Task 1: Summit tileset and layout (Claude, composition)

**Files:**
- Create: `.local/qa/claude-rayquaza/summit.py`, an idempotent composer.
- Create: `game/data/tilesets/secondary/meridian_summit/{tiles.png,metatiles.bin,metatile_attributes.bin,palettes/00-15.pal}`
- Create: `game/data/layouts/MeridianCloudbreakSummit/{map.bin,border.bin}`, 24x22.
- Modify: `game/data/layouts/MeridianHeadlandLedge/map.bin`. The nook gets a Sky Pillar stair (Pacifidlog 0x244, MB_NON_ANIMATED_DOOR) on the top row.

**Tiles:**
- Sky: primary tile 0x11e, palette 1.
- Copied from Pacifidlog with remapped tile numbers: the Sky Pillar floor (0x234), the cracked-look floor (0x236's art with behaviour 0), the rubble edges (0x2ad, 0x20f) and the stairs (0x244, behaviour MB_NON_ANIMATED_DOOR).
- Drawn:
  - clouds in General palette 1 on sky index 9;
  - broken pillars, as a cap over a shaft, in palette 6;
  - a 5x5 carved circle in palette 6.

**Layout and collision:**
- Sky, clouds and pillar bases are impassable.
- The floor is passable at elevation 3.
- The arrival stair is at the bottom centre.

- [ ] Write the composer and run it. Render the summit and the Headland nook.
- [ ] Run `scan-tile-pairs.py` and `walkcheck.py` on both layouts with 0 new problems.

### Task 2: Register the map and tileset (patch)

**Files:**
- Modify `patches/meridian.patch` with an appended sub-diff covering:
  - `src/data/tilesets/{headers.h,graphics.h,metatiles.h}` and `include/tilesets.h`: gTileset_MeridianSummit, with no callback;
  - `data/layouts/layouts.json`: LAYOUT_MERIDIAN_CLOUDBREAK_SUMMIT, appended;
  - `data/maps/map_groups.json`: MeridianCloudbreakSummit, appended after MeridianVictoryRoadDepths;
  - `data/event_scripts.s`: include the new map's scripts.inc.
- Create `game/data/maps/MeridianCloudbreakSummit/map.json`:
  - music MUS_MT_CHIMNEY to match Headland Ledge;
  - weather WEATHER_SHADE, MAP_TYPE_ROUTE;
  - map section MAPSEC_MERIDIAN_HEADLAND_LEDGE, with show_map_name false;
  - warp 0 at the stair, going to Headland Ledge warp 2;
  - Rayquaza object (OBJ_EVENT_GFX_RAYQUAZA_STILL) on the circle, using FLAG_HIDE_MERIDIAN_HEADLAND_RAYQUAZA;
  - tablet bg event below the circle;
  - coord event at the foot of the circle, on VAR_TEMP_1 == 0.
- Modify `game/data/maps/MeridianHeadlandLedge/map.json`: append warp 2 at the stair, going to the summit warp 0.

- [ ] Build RELEASE=1. The make succeeds and the save lock accepts the appended map, layout and warp after a lock refresh.

### Task 3: Scripts

**Files:**
- `game/data/maps/MeridianCloudbreakSummit/scripts.pory`, new:
  - **ON_TRANSITION:** shows or hides Rayquaza with the same flag logic as Headland had. It sets VAR_TEMP_1 to 1 and the weather to sunny when Rayquaza is hidden, and leaves the weather on shade otherwise.
  - **ON_RESUME:** handles a catch the same way as before.
  - **Coord script:** lockall, set VAR_TEMP_1 to 1, change the weather to sunny, shake the camera, Rayquaza cries, then call the battle.
  - **Object script:** the same battle (Lv. 65 or 70), followed by "Rayquaza flew out over the sea…" if it isn't caught.
  - **Tablet:** "CLOUDBREAK SUMMIT", plus the storm line and the Dragon Ascent nudge.
- `game/data/maps/MeridianHeadlandLedge/scripts.pory`:
  - ON_TRANSITION always sets the hide flag;
  - remove the Rayquaza battle script;
  - give the object a no-op script so it compiles.
- `scripts/availability.py`: parse the Rayquaza levels from the summit's scripts.pory and change the label to "Cloudbreak Summit". **This is Sol's file; tell Sol afterward.**
- `scripts/guide/extract.py`:
  - static encounter map → MeridianCloudbreakSummit and "Cloudbreak Summit";
  - Lv. 65 text;
  - location row for the summit.
- `scripts/validate-content.py`: Headland warp list plus the summit warp, and a summit ID check. **This is Sol's file; tell Sol afterward.**
- `scripts/townmap.py`: CLOUDBREAK_SUMMIT → LEAGUE_GATE.

- [ ] Run the validator, smoke and save lock with Vic's save carried over.

### Task 4: mGBA checks and install

Use a test fixture that sets ARRIVAL_SEEN and warps to the Headland nook. Check each of these:

- [ ] Ledge to summit and back. The stair warps both ways.
- [ ] The scene fires at the trigger: the weather clears, the camera shakes and Rayquaza cries. Win the battle by memory write and run. Rayquaza is gone, the weather is sunny and re-entering doesn't fire the scene.
- [ ] Continue on the summit before the scene and after the battle. The player moves both times.
- [ ] Clear TRIED and set IS_CHAMPION. The scene plays again and the battle is Lv. 70.
- [ ] Score the summit and the nook in MAP_AUDIT (every category 8 or higher), rebuild and sweep the guide, install, write the run notes, commit by path, push and tell Sol.

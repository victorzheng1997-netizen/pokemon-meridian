# Fogwatch expansion implementation plan

> **For agentic workers:** this plan runs on the project's Claude + Sol split (AGENTS.md), not subagent-driven development. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** grow Fogwatch Village from 36×28 to about 52×38, with 4 new interiors and 8–10 townsfolk, without moving anything the RC1 save lock freezes.

**Architecture:** Claude composes the Fogwatch layout and four interiors from native Emerald pieces and hands Sol an anchor table. Sol, in a **new Business thread**, appends the four maps and layouts, the warps, objects and scripts, and builds a RELEASE=1 fix build (FB21). Claude edits the dialogue, scores the maps and installs the build.

**Tech stack:** pokeemerald-expansion with `patches/meridian.patch`, Poryscript, `scripts/maptools/*`, `scripts/qa/*`, headless mGBA.

**Spec:** [FOGWATCH_EXPANSION.md](FOGWATCH_EXPANSION.md)

## Global constraints

- The map grows **only east (x ≥ 36) and south (y ≥ 28)**.
- Every walkable cell of the old 36×28 grid in `save_lock.json` stays walkable at the same elevation.
- The doors stay at (10,8) slot 0 and (16,8) slot 1.
- Connections stay `left` Foghorn Walk offset 0 and `right` Wrackford offset 0.
- New map IDs, layout IDs, flags and local IDs are **appended only**. The existing objects 1–4 keep their local IDs.
- The TM Shadow Ball at (6,21) and the hidden Pearl at (11,16) stay.
- Native assemblies only, no HM obstacles, and every rated category at 8 or above.
- The fix build is `scripts/build-rom RELEASE=1`. Run one build at a time in the shared `.local/engine`. Sol builds in a private engine copy.
- Vic's FB20 save carries over (`.local/qa/claude-length/desktop-backup-fb20/Pokémon Meridian.sav`).

## Review focus

1. **Seam rows.** Foghorn Walk meets the road at rows 9–10, and Wrackford at rows 12–14. Walk both directions on both seams in mGBA (Task 3, Step 4).
2. **Surf continuity.** Surfing from the old basin into the new east water and across the Wrackford seam must not hit an invisible wall or a one-tile dead end. Test with `reachz.py` and one mGBA surf run (Task 1, Step 3; Task 3, Step 4).
3. **Saves standing in old Fogwatch.** Use a fixture saved at the plaza and one at the back lane, row 4. Each must Continue onto the same walkable cell (Task 3, Step 3).
4. **NPC wander boxes.** Townsfolk must not wander into doorways, onto the pier tip or into seam cells (Task 3, Step 2, movement ranges set to 1 near doors).
5. **The camera at the top edge.** The north-band homes sit at rows 0–3, so the border metatile must read as trees above them. Check the screenshot with the player at the row-4 lane (Task 1, Step 4).

---

### Task 1: Fogwatch layout (Claude)

**Files:**
- Modify: `game/data/layouts/MeridianFogwatch/map.bin` (52×38, about 1,976 words)
- Create: `.local/qa/claude-fogwatch/` (renders and logs)
- Create: `docs/phase7/FOGWATCH_EXPANSION_ANCHORS.md` (the handoff table)

**Interfaces:**
- Produces: the anchor table, which lists the new door cells (warp slots 2–5, in this order: keepers' house, west home, east home, net loft), the stand cells and wander boxes for 6–7 new NPCs, sign cells, hidden-item cells, the gift NPC cell, the final width and height, and the seam rows.

- [ ] **Step 1:** In a private engine copy (`cp -Rc .local/engine $SCRATCH/engine-fogwatch`), set the Fogwatch layout to 52×38. Compose the map with `mapkit.py`, using the Slateport and General assemblies for the houses, sea wall, net loft and pier.
- [ ] **Step 2: Lock test.** Run `save_lock.py check` against the private build. **Expected:** no `maps.MeridianFogwatch.walkability` or warp error.
- [ ] **Step 3: Map checks.** Run `scan-head-clipping.py`, `scan-invisible-walls.py`, `reachz.py`, `scan-tile-pairs.py` and `scan-assemblies.py` on Fogwatch. **Expected:** no new invisible walls and no heads under objects. Every door, the pier tip and the hidden-item cells can be reached from both seams, and the basin water connects to the east water.
- [ ] **Step 4: Visual review.** Look at a full render, plus mGBA captures at the west seam, the plaza, the row-4 lane, the keepers' terrace and the pier. Self-score in every category, with 8 or more in each.
- [ ] **Step 5: Commit by path.** Commit `map.bin` and the anchors doc. Sol owns the layout dimensions in the patch and registers them in Task 3, so the committed `map.bin` waits for Task 3 to build.

### Task 2: Four interiors (Claude)

**Files:**
- Create: `game/data/layouts/MeridianFogwatchKeepers/`, `MeridianFogwatchHomeWest/`, `MeridianFogwatchHomeEast/`, `MeridianFogwatchNetLoft/` (each with `map.bin` and `border.bin`)
- Modify: `docs/phase7/FOGWATCH_EXPANSION_ANCHORS.md`

**Interfaces:**
- Produces, for each interior: its size, its primary and secondary tilesets, the door/mat cell (warp 0, back to Fogwatch slots 2–5), and the NPC and sign cells.

- [ ] **Step 1:** Start each room from a native Emerald room that fits: the keepers' house from a two-room house with logbooks and a lamp bench, both homes from small houses, and the net loft from a shed or boathouse.
- [ ] **Step 2:** Run `scan-head-clipping.py` and `scan-assemblies.py`, and render each room. **Expected:** no heads under objects, and the mat is centred under the door.
- [ ] **Step 3:** Commit by path.

### Task 3: Wiring and the fix build (Sol, new Business thread)

**Files (Sol's):** `patches/meridian.patch` (Fogwatch dimensions, four appended layouts and maps), `game/data/maps/MeridianFogwatch/map.json` and `scripts.pory`, four new `game/data/maps/MeridianFogwatch*/`, the appended flags, and `docs/phase7/save_lock.json` (an append-only `write` after Claude reviews the diff).

**Interfaces:**
- Consumes: the anchor table from Tasks 1–2.
- Produces: the FB21 RELEASE=1 ROM and ELF in `.local/qa/fb21/release/`, plus `REPORT.md` with the hashes, the checks and what wasn't tested.

- [ ] **Step 1:** Register the maps and layouts. Append warps 2–5. Keep the connections and objects 1–4 unchanged.
- [ ] **Step 2:** Add 6–7 townsfolk, signs, the keepers' gift (one item that fills a gap near Badge 5, checked with `availability.py`) and 1–2 hidden items. The keeper's line explains why the sound signal matters. Sol drafts the dialogue for Claude to edit.
- [ ] **Step 3: Checks.**
  - **Expected:** PASS for each of `validate-content.py`, `save_lock.py check` (appended entries only), `smoke.py`, `check-softlocks.py`, `check-text.py`.
  - `save-carryover.py` from FB20 → FB21 with Vic's FB20 save, plus fixtures saved at the Fogwatch plaza and at the row-4 lane. **Expected:** PASS with the same cell after Continue.
- [ ] **Step 4: mGBA walk.**
  - Walk the west seam and the east seam, each in both directions.
  - Surf from the basin to Wrackford's harbour.
  - Enter and exit each of the 6 doors.
  - Talk to the gift NPC twice.
- [ ] **Step 5:** Commit by path and hand back to Claude with the changed files, the ROM hash, and what was tested and what wasn't.

### Task 4: Review, dialogue, install (Claude)

**Files:** Fogwatch `scripts.pory` text lines (a dialogue edit with Sol's agreement), `MAP_AUDIT.md`, `docs/phase7/VIC_RUN_NOTES.md`, the guide.

- [ ] **Step 1:** Edit the new lines for short, warm Gen 3 voice. Rebuild if any text changed.
- [ ] **Step 2:** Score Fogwatch and the four interiors in `MAP_AUDIT.md`. **Expected:** every category at 8 or above, otherwise fix and re-score.
- [ ] **Step 3:** Back up the Desktop ROM and save to `.local/qa/claude-fogwatch/desktop-backup-fb21/`, install the FB21 release ROM, and rebuild and install the guide.
- [ ] **Step 4:** Mark note 9 fixed in `VIC_RUN_NOTES.md`, update the spec status, and commit by path. Push only if Vic says.

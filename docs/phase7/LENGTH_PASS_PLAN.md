# Length pass build plan

> **For agents:** Follow [AGENTS.md](../../AGENTS.md) for ownership, commits and builds, and [Working pace](../standards/WORKING_PACE.md) for batches and handoffs. Tick the steps (`- [ ]`) as you go. Each slice is committed, built, reviewed, scored and installed on Vic's save before the next slice starts.

**Goal:** add about 3–5.5 hours of main-story play between Badge 5 and Badge 8, as designed in the spec.

**Architecture:** four slices, built in the order Vic plays them. Slice 0 extends the save lock and reserves every ID. Slices 1–3 each cover one leg. Slice 4 checks the level curve. New maps, layouts, trainers and flags are append-only. Existing IDs, warp slots and walkable cells don't move.

**Tech stack:** pokeemerald-expansion through `patches/meridian.patch`, Poryscript maps in `game/data/maps/`, layouts in `game/data/layouts/`, and the QA scripts in `scripts/` and `scripts/qa/`. Builds run with `scripts/build-rom` in the shared `.local/engine`, one builder at a time.

**Spec:** [LENGTH_PASS.md](LENGTH_PASS.md), approved by Vic 2026-12-04.

## Global constraints

- Approved names (Vic, 2026-12-04): **BRIGID**, **Sleetfold Village**, **Frostline Trail**, **Windbreak Mast**, **Storm Station**.
- The save lock is extended **append-only**. Vic approved this on 2026-12-04. No existing flag, var, trainer ID, map ID, warp slot or walkable cell changes value or position.
- No new persistent vars. Story state uses flags.
- New map sections reuse audited dormant Hoenn sections. No section ID at or above `0xFD`.
- Gen 9 legality, no stat inflation, and starter parity at Corwin, BRIGID ×2 and Petra. Vic owns every level and party.
- Every new or changed map scores 8 or more in every category before the next slice starts.
- Map checks on every new or changed layout (Vic, 2026-12-04): **no invisible walls, no broken tree trunks or tips, and no misaligned tiles.** Run the invisible-wall scanner (`.local/qa/claude-gate/walls2/scan.py`), `scripts/qa/scan-tile-pairs.py` with the tree rules, and `scripts/qa/scan-assemblies.py`. Then look at a full render and the walk frames by eye before scoring.
- Dialogue: Sol drafts, Claude edits. It must be short, warm and Gen 3 in spirit. VANE doesn't battle before the trench.
- No HM-style field blockers. The cable-gallery and Icehouse puzzles have a visible state and reset safely on Continue.
- Both seam directions, pre-unlock bypass checks, pending-warp Continue and repeat Continue on the current build.
- Vic plays to Badge 5, then holds. Each slice installs on his save. Log the ROM hash at every changeover in [VIC_RUN_NOTES.md](VIC_RUN_NOTES.md). Rebuild the player's guide after each install.

## Review focus

These are the failure modes most likely to bite a real player that no single task's checks cover by default. Each one has a check in the task that owns it.

1. **An older save past a new gate.** Example: an RC fixture or a save with Badge 7 already in Highmoor, before the Mast exists. The player must never be locked out, and must not have to redo content to reach the Gym (Tasks 9, 14).
2. **A save standing on a moved seam.** Example: a save on Cloudstep's east edge or Coldrun's west edge, from before the seams moved. Continue lands on a walkable cell, and walking on leads to the new neighbor (Task 14).
3. **Continue in the middle of a puzzle.** The cable gallery or Icehouse circuit with a half-set state, after a save, a pending warp or a repeat Continue. The puzzle resets or resumes, and the exit is always reachable (Tasks 9, 14).
4. **Whiteout or Fly around Sleetfold.** A loss in the Station or on Frostline returns the player to Sleetfold's clinic once they've been there, or to the last clinic otherwise. Fly to Sleetfold isn't offered before a visit (Task 14).
5. **Skipping a new site.** A player must not reach the Highmoor Gym without the Mast, or Frostline and Coldrun without the Station, by any route: Moor Road, Fly, an Escape Rope, Dig or a ledge (Tasks 9, 14).

---

## Slice 0: the lock, the IDs and the numbers

### Task 1: Append-only save-lock extension and ID reservation (Sol)

**Files:**
- Modify: `scripts/qa/save_lock.py`. Allow entries appended after the frozen manifest's last flag and trainer, and keep rejecting any change to existing entries.
- Modify: `docs/phase7/save_lock.json`. Regenerate it with `write` only after Claude reviews the diff.
- Modify: `patches/meridian.patch`. Add the new permanent flag bank and the trainer defeat-flag range, placed so new trainer IDs don't fall into the daily bank. ID 1073 does today.
- Create: `docs/phase7/LENGTH_PASS_IDS.md`, the reservation table.

**Produces:** the reserved IDs and names every later task uses. That is 12 maps and layouts:
- the three Windbreak Mast maps (yard, gallery, deck);
- the Signal Tower 4F;
- Sleetfold, its clinic and its three houses;
- the two Storm Station floors;
- Frostline Trail.

It also covers about 32 trainers, the story flags for each site (Mast done, Station done, the storm-watch steps, the Relay HQ steps, the Icehouse test, BRIGID ×2 and VANE's scene), Sleetfold's visited flag, its heal location and the two dormant map sections.

- [x] **Step 1:** write the reservation table, listing each ID with its value, owner task and purpose. Send it to Claude for review.
- [x] **Step 2:** extend the lock checker. Add a check proving that an appended flag passes, that changing an existing flag fails, and that a trainer added at the next ID gets a defeat flag outside the daily bank.
- [x] **Step 3:** run `python3 scripts/qa/save_lock.py check` on the unchanged FB13 build. **Expected:** PASS.
- [x] **Step 4:** add the flag bank and trainer range to the patch, build once in a private engine copy, and run `save_lock.py check`. **Expected:** PASS, with only appended entries reported.
- [x] **Step 5:** run `python3 scripts/qa/save-carryover.py --a-rom <FB13> --b-rom <new>` on Vic's FB13 save and the RC fixtures in `.local/rc1/saves/`. **Expected:** every save loads with the same position, party, badges and flags.
- [x] **Step 6:** Claude reviews the lock diff. Run `save_lock.py write` and commit by path.

### Task 2: Level bands (Sol proposes, Vic decides)

**Files:** a new section in `docs/phase7/LENGTH_PASS_IDS.md`.

- [x] **Step 1:** model the new trainers using `python3 scripts/level-curve.py --expansion` for both Exp. Share settings. Propose a band for each site:
  - Mast: 34–40, with BRIGID's ace about 40;
  - Signal Tower 4F: 42–43;
  - Storm Station: 42–45, with BRIGID's ace about 45;
  - Frostline Trail: 43–45;
  - the new Gym juniors, at their Gym's existing junior levels.

  Also show the predicted starter level at Corwin, BRIGID ×2 and Petra.
- [ ] **Step 2:** send the table to Vic. **Expected:** Vic approves or changes each band. Record his numbers.

### Task 3: One zoning packet for the whole pass (Claude)

Under [Working pace](../standards/WORKING_PACE.md), Vic approves one zoning packet per batch. Neon is paused, so Claude does the asset check. Sol checks the gameplay side.

**Files:** create `docs/phase7/LENGTH_PASS_ZONING.md`.

- [ ] **Step 1:** for every new site, give its entrances, unlock condition, rewards and footprint. Also give every existing walkable cell that changes:
  - the Windbreak north gate;
  - the Cloudstep east edge and Coldrun west edge;
  - the Signal Tower 3F stair;
  - the Copperline rescue area;
  - the Icehouse circuit.
- [ ] **Step 2:** asset-check every landmark against the native tilesets: the mast, fenced compound, cable runs, lift, storm board, sheep folds, weather cairn, frozen tarn and snow-line terrain. Name what substitutes for anything that isn't drawn.
- [ ] **Step 3:** send the packet to Vic. **Expected:** one approval. Commit by path.

## Slice 1: Badge 5 → 6

### Task 4: Relay HQ second job (Sol scripts, Claude handles any layout change)

**Files:**
- Modify: the `scripts.pory` and the `map.json` events of `game/data/maps/MeridianCopperholdRelayHq1F/` and `.../MeridianCopperholdRelayHqB1F/`, and `game/data/maps/MeridianCopperhold/scripts.pory` for the relay prompt.
- If floor tiles change, also modify `game/data/layouts/MeridianCopperholdRelayHq*/map.bin` (Claude).

**Behavior:** part one restores local power so a stuck worker can leave. Part two reroutes the same system to expose the power log. The city prompt then points to the tram, and the change is visible.
- The existing Relay HQ completion flag still marks the job done for older saves.
- The intermediate steps use temporary state that resets safely on Continue.

- [ ] **Step 1:** run `python3 scripts/qa/check-progression-gates.py` and `python3 scripts/qa/check-softlocks.py --inventory .local/qa/length/s1-softlocks.json`. **Expected:** PASS. The softlock inventory ran. The gate checker reached 5 of 157 maps and left 421 gates unproved, compared with 419 on FB13. In mGBA, the panel required Rusk's fight and a save past Halda could read the log without replaying the job.
- [ ] **Step 2:** in mGBA, play the job from Vic's FB13 save once he holds at Badge 5. Save mid-job and Continue twice. **Expected:** the job resumes or resets, and the exit is reachable (Review focus 3). A disposable Relay HQ save passed this check with both native and pending-coordinate Continue. Vic's supplied FB13 copy was at Badge 4 and passed carry-over.

### Task 5: Copperhold Gym juniors (Sol, with Claude placing them)

**Files:** `game/data/maps/MeridianCopperholdGym/map.json` and `scripts.pory`, the party data in `patches/meridian.patch`, and the Gym layout if a sight line needs a tile (Claude).

- [x] **Step 1:** add 2 juniors, for 6 non-leaders including Luce, at Task 2's levels. Trainer legality and content validation passed.
- [x] **Step 2:** won both fights in mGBA and verified their defeat flags after Continue. Walked from the entrance through the test-bay switch to Halda with both juniors undefeated.

### Task 6: Detour pointers (Sol drafts, Claude edits)

**Files:** the Bellmouth east contact NPC script and the Highmoor watch keeper NPC script, both under `game/data/maps/`.

- [x] **Step 1:** added the approved lines at Bellmouth Dock Watch and Hale. Verified both sides of the badge gates in mGBA, including Hale's dialogue with his defeat flag set. Text validation found zero hard errors.

### Task 7: Slice 1 build, review and install (Sol builds, Claude reviews)

- [x] **Step 1:** announced and ran the shared build. ROM SHA-256 is `a85ea958fd2800e02b3fec6d62c86bf9f0d28b9fe681ce6b86e3c780e2570cf1`.
- [x] **Step 2:** save lock and smoke passed. Vic's FB13 copy and all four RC fixtures passed carry-over, native Save and two repeat Continues. Live Salvage Rig battles loaded both partners after the runtime ID fix. Recorded battle playback remains unverified.
- [ ] **Step 3:** Claude scores every changed map in `MAP_AUDIT.md`. **Expected:** 8 or more in every category.
- [ ] **Step 4:** install on Vic's Desktop with his save carried over, rebuild the guide, and log the hash in the run notes. Commit by path. **Vic can now play to Badge 6.**

## Slice 2: Badge 6 → 7

### Task 8: Windbreak Mast layouts (Claude)

**Files:**
- Create: the `map.bin` and `border.bin` for the three Mast layouts under `game/data/layouts/`, using the reserved names from Task 1.
- Modify: `game/data/layouts/MeridianWindbreak/map.bin` for the north gate. Send the changed cells to Sol.
- Interiors: Claude designs every new map, interiors included (Vic, 2026-12-04). Sol wires events and scripts from Claude's anchor coordinates.

**Content:**
- **Yard:** fenced paths, a guard-hut gate and a supply shed.
- **Gallery, B1:** two or three cable runs that switch to bring up the lift. Every state shows on the map.
- **Deck:** the storm board, BRIGID's spot and the Wingull call point.

- [ ] **Step 1:** compose all three maps and render them with `python3 scripts/qa/render-maps.py`. Run `python3 scripts/qa/scan-assemblies.py` and `python3 scripts/qa/scan-tile-pairs.py`. **Expected:** no broken assemblies or invisible walls.
- [ ] **Step 2:** send Sol the coordinates of every warp, event and changed cell, using the wiring template.

### Task 9: Windbreak Mast wiring and story (Sol)

**Files:** new `map.json` and `scripts.pory` files for the three Mast maps; `game/data/maps/MeridianWindbreak/` for the gate and the watch keeper's lead; `game/data/maps/MeridianHighmoorGym/scripts.pory` and `map.json` for the gate; and the patch for registration, the 8–10 trainers and BRIGID's first party.

**Behavior:**
- The order is the spec's five steps.
- The Highmoor Gym stays shut until the "Mast done" flag is set. Saves with Badge 7 or later progress are exempt.
- Four floor buttons toggle the two cable runs. The generator powers the lift. Continue resets both temporary states, with the green crossing held open if the player saved on it.
- VANE's note sits on the deck.

- [ ] **Step 1:** the softlock inventory completed, and content validation and mGBA verified the closed Gym door, the Mast unlock and the Badge 7 exemption. The campaign gate checker still stops modeling the early game and leaves later gates unproved.
- [x] **Step 2:** an earned pre-Petra save with Badge 7 entered Highmoor Gym without the new Mast flag.
- [x] **Step 3:** mid-gallery Continue and repeat Continue reset the controls and allowed backtracking. A save on the green crossing could step off both ways. The lift worked in both directions, and a deck whiteout returned the party to the last clinic.

### Task 10: Copperline storm-watch (Sol, with Claude reviewing the scene)

**Files:** `game/data/maps/MeridianCopperline/scripts.pory` and `map.json` events, and Windbreak's first house for the payoff.

**Behavior:**
- Follow the Wingull's trail, brace the side the wind is hitting, then do a two-person recovery with the rival.
- The existing rescue-complete flag still opens the bridge for older saves.
- No new event goes on an occupied crossing cell.

- [x] **Step 1:** ran the gate and softlock checks. In mGBA, the west brace choice allowed a retry and the east choice led to the recovery. An older save with the rescue flag crossed without replaying the job.

### Task 11: Highmoor Gym junior (Sol)

- [x] **Step 1:** added Sidra at Lv. 38. Gen 9 legality passed, and a native win and Continue preserved her defeat flag.

### Task 12: Slice 2 build, review and install

- [ ] Repeat Task 7's steps 1–4 for slice 2, and add a seam check of Windbreak in both directions.

Both seam lanes passed in both directions, including Continue at the Windbreak edge and inside the yard. The shared ROM SHA-256 is `34e6caf045a1c9ca6765a6eca113e4a342343cb18ee0a1bd18f0a82953c2a1fc`. Map review and installation are pending.

## Slice 3: Badge 7 → 8

### Task 13: Sleetfold, Frostline, Storm Station, Tower 4F and the Icehouse layouts (Claude)

**Files:**
- Create: layouts for Sleetfold, its clinic and three houses, Storm Station 1F and 2F, Frostline Trail and Signal Tower 4F.
- Modify: the layouts for Cloudstep's east edge and Coldrun's west edge, so they meet their new neighbors, and the Icehouse layout for the reading circuit. Keep every existing walkable cell walkable at the same elevation.

**Content:**
- **Sleetfold:** the clinic on the arrival line, sheep folds, the weather cairn, the Station at the upper end, and the Frostline gate.
- **Frostline Trail:** it climbs across the snow line, with an optional frozen-tarn pocket and a clear return.
- **Tower 4F:** the antenna deck, entered by a new warp on 3F after the down stair.

- [x] **Step 1:** compose, render and scan every map, as in Task 8 step 1. **Expected:** no broken assemblies or invisible walls.
- [x] **Step 2:** send Sol the warps, events and seam offsets on both sides of each seam.

### Task 14: Slice 3 wiring and story (Sol)

**Files:**
- the new `map.json` and `scripts.pory` files;
- the connections in `game/data/maps/MeridianCloudstep/map.json` and `game/data/maps/MeridianColdrun/map.json`;
- the patch: registration, the heal location, the Fly table entry for Sleetfold with its visited flag, the two dormant map sections renamed, the Frostline wild table, about 20 trainers and BRIGID's second party;
- `game/data/maps/MeridianSignalTower3F/map.json`, appending the 4F warp;
- `game/data/maps/MeridianColdrunIcehouse/` for the reading circuit;
- `game/data/maps/MeridianColdrunGym/` for 1 junior;
- `scripts/townmap.py`, if it drives the Town Map art.

**Behavior:**
- The Station blocks the Frostline gate until the "Station done" flag is set. Saves with Badge 8, or already in Coldrun, are exempt.
- VANE's scene plays once, after BRIGID's second battle.
- The Tower 4F observation is part of the post-Corwin climb. Hale's gate, the 3F reset and PELL's handoff don't move.
- The Icehouse circuit uses temporary state, and the existing pressure-log flag still lets older saves reach Petra.

- [ ] **Step 1:** run `check-progression-gates.py`, `check-softlocks.py`, `validate-content.py`, `check-trainer-legality.py` and `save_lock.py check`. **Expected:** all PASS. There is no route to Frostline or Coldrun without the Station or an exemption, including via Moor Road, Fly, an Escape Rope or Dig (Review focus 5).
- [ ] **Step 2:** put saves on Cloudstep's old east edge and Coldrun's old west edge, then Continue and walk across each seam both ways. **Expected:** the player lands on a walkable cell, and each seam leads to its new neighbor (Review focus 2).
- [ ] **Step 3:** test Fly, the Town Map and whiteout. **Expected:**
  - Sleetfold is hidden on the Fly map until visited, then lands at its clinic;
  - a loss after the visit respawns there;
  - a Pokémon caught on Frostline shows Frostline Trail as its met location (Review focus 4).
- [ ] **Step 4:** save mid-circuit in the Icehouse, then Continue and repeat Continue. **Expected:** a safe reset, and the exit is reachable (Review focus 3).

### Task 15: Region plan and peninsula map (Claude)

**Files:** `docs/REGION_PLAN.md` (the main journey, the settlements table as 17, and a section for Sleetfold and Frostline) and `docs/maps/meridian-region-plan.svg`.

- [x] **Step 1:** update both to match the built layout and the Town Map cells, then commit by path.
- [x] **Step 2:** ask Vic to change "sixteen-settlement plan" in AGENTS.md. Only Vic edits AGENTS.md.

### Task 16: Slice 3 build, review and install

- [x] Repeat Task 7's steps 1–4 for slice 3, and add the seam checks at Cloudstep ↔ Sleetfold ↔ Frostline ↔ Coldrun. Done 12-04: FB16 (ROM 7042dccd) installed.

## Slice 4: The curve

### Task 17: Starter parity and the final curve (Sol, Vic decides)

**Replaced by Vic's run (2026-12-06).** Vic tests balance in his own playthrough and asked for no scripted battle batches (2026-12-03 and 12-05), so Steps 1 and 2 don't run. The parity evidence is Sol's static curve in FB30 (`.local/qa/fb30/REPORT.md`, 2,000 runs of the two-member model, eight wild wins per stretch): the starter is tied for highest at Corwin (median pair 39/39) and at Petra (43/43). The model doesn't include the BRIGID fights or the length-pass maps, so those two fights rest on Vic's run. Level changes stay Vic's call.

- [ ] **Step 1:** using the existing scripted-driver protocol, at ace +2 and then ace +4 if needed, run each starter with Exp. Share on and off into Corwin, both BRIGID fights and Petra. **Expected:** at turn one of each fight, the starter is the highest-level Pokémon in the party or tied for highest. Record the levels and win rates in [BALANCE_PLAN.md](BALANCE_PLAN.md).
- [ ] **Step 2:** if the new EXP puts the player too far ahead of Petra, propose +1 or +2. **Expected:** Vic decides. Any change ships in one small build, installed as in Task 7.

### Task 18: Close-out (Claude)

- [x] **Step 1a (2026-12-06):** updated the [playtime estimate](../ROADMAP.md#playtime-estimate-claude-2026-11-30) and marked the spec as built.
- [ ] **Step 1b:** log Vic's Trainer Card time at Badges 6, 7 and 8 as he reports them. Logged: Badge 6 at 8h28m, Badge 7 at 10h26m (VIC_RUN_NOTES batch 2 clock line); Badge 8 still to come. Original step: update the [playtime estimate](../ROADMAP.md#playtime-estimate-claude-2026-11-30) and mark the spec as built. Log Vic's Trainer Card time at Badges 6, 7 and 8 in the run notes as he reports them, then commit by path.

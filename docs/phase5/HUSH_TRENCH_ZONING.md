# Phase 5 zoning: Hush Trench

**Status:** **Approved by Victor on 2026-11-26.** H0 starts after the break. Drafted by Claude on 2026-11-26 at `885d68c`. Victor answered all five design questions on 2026-11-26 (§11). Sol's ID and feasibility check against `c93ebef` passed, and its changes are folded in below (§12). Every S2 map is already scored.

This packet covers the four Hush Trench pieces of the [Phase 5 checklist](../ROADMAP.md#phase-5-checklist-victor-2026-11-26): the trench sea route, the Drowned Gauge Station, Vane's final battle and the transmitter shutdown. Rows marked **Sol** are proposals. Sol confirms or replaces them, because they are gameplay. Victory Strait and Rayquaza's arrival are in the next packet.

Sources: [region plan](../REGION_PLAN.md#routes) (route 18 and the Hush Trench landmark), the [peninsula map](../maps/meridian-region-plan.svg), the [expansion plan](../EXPANSION_PLAN.md#targets), [story beat 6](../STORY.md#story-beats) and the [Surf packet](SURF_ZONING.md#the-five-surf-pieces).

## 1. World fit

| Place | Where it sits |
| --- | --- |
| **Crown Landing** | The League gateway on the peninsula's north-west lobe. Its quay is a launch bank along row 40. The sea fills rows 41–44. |
| **Hush Trench** | Open sea **south-south-east** of Crown Landing. The peninsula's west coast, below the Highmoor and Cloudstep uplands, runs down its east side. The trench is a deep cut in the sea floor along that coast. On the surface, a line of old stone gauge markers traces it. |
| **Drowned Gauge Station** | A rock stack at the trench's south end. An old stone tide-gauge works is built into it, and Sluice has refitted it with the last transmitter. The mast on the stack is the route's landmark. |
| **Victory Strait** | South-**west** of Crown Landing, through the reef lane at (24,43–44). It leads to the Victory Road headland, which lies west of the trench across open water. |
| **Victory Road** | The headland island south-west of Crown Landing. It's beyond this packet. |

The trench and the strait both leave Crown Landing's south edge, but they never meet. The trench runs along the coast, and the strait crosses to the headland. A reef line on the trench's west side keeps them apart.

## 2. Maps, sizes and connections

| Map | Size (w × h) | Tilesets (candidates) | Connections and warps |
| --- | --- | --- | --- |
| **Hush Trench** (route 18) | **40 × 80**. The padded size is 55 × 94 = 5,170, within the 10,240 limit. | General + **Pacifidlog** for the native current metatiles (Routes 132–134). Claude checks the stone markers and the stack in research. | **North:** Crown Landing, at offset **−30** from the trench's side (Crown's `down` connection at offset **30**). **East:** cliff coast, closed by composition. **West and south:** a reef line with open horizon beyond, closed. One door into the station at the stack's foot. |
| **Drowned Gauge Station 1F**, the Gauge Hall | about 24 × 18 | Candidates: Cave for the old stonework, Aqua Hideout for Sluice machinery. Research picks one per floor. | Door to the trench. Stairs down to B1F. A Sluice shutter to B2F's return stair, opened by the shutdown. |
| **Drowned Gauge Station B1F**, the Tide Wells | about 32 × 24 | Same | Stairs up to 1F and down to B2F |
| **Drowned Gauge Station B2F**, the Transmitter Well | about 22 × 20 | Same | Stairs up to B1F. The return stair to 1F, behind the shutter until the shutdown. |

**The Crown Landing south seam.**

| Span on Crown's row 44 | What it is | Notes |
| --- | --- | --- |
| x = 0–19 | Open horizon | Unchanged |
| x = 20–28 | The reef and the patrol boat's lane at x = 24 | Reserved for Victory Strait: offset 20, width 9 or less. Unchanged. |
| x = **29–30** | **New native rock**, blocked at rows 43–44 | Closes the column between the two connections. The engine's inclusive upper-bound check could otherwise match x = 29 to the strait once it exists. Neither connection is ever tested there. |
| x = 31–59 | **The trench mouth** | Matches trench x = 1–29. The trench's top-left corner gets a matching rock group at x = 0, so (0,0) is blocked. Trench **(30,0) is solid** as well: the reverse check's inclusive bound could otherwise map trench x = 30 to Crown x = 60, past Crown's width. |

The trench's columns 30–39 lie past Crown's east edge. They hold the start of the cliff coast, so the land on the east side reads as continuous with Crown's eastern headland. Crown's connection list gets the trench as its first `down` entry. Victory Strait is appended after it in the next packet.

## 3. Route brief for Sol's first pass

Sol drafts the plain sea route from this brief. Claude finishes the coast, the markers and the stack, installs the layout and scores it.

**Shape.** The route runs north to south and reads in four bands. The east side is the cliff coast the whole way down. The west side is open water inside the reef line.

| Rows | Band | What the player sees and does |
| --- | --- | --- |
| 0–12 | **The mouth** | Crown's sea continues. A floating Sluice notice buoy reads "HUSH TRENCH. Survey area. No entry." The first stone marker shows at the bottom of the frame and leads the eye south. |
| 12–30 | **The shelf** | Shallow water with sandbars. **Rest spot 1:** a beach islet against the east cliff. One trainer is on the main line, and one is optional on the islet. |
| 30–58 | **The trench** | The stone markers run down the middle in a broken line. On each side, **currents** push back north toward the shelf. Between them, a **slack-water lane** follows the markers. That lane is Iona's charted approach, and her clearance lines tell the player to follow the old stones. A side current carries the player out to a reward islet and back into the lane. One trainer is in the lane, and two are optional by the side current. |
| 58–80 | **The squall line and the stack** | **Rest spot 2:** a small rocky islet with Iona's survey buoy camp. The stack rises at the south end, with the old stone tower and Sluice's mast on top. A short jetty leads to the station door. The Sluice pair guards the jetty. |

**How the approach to the transmitter reads.**
- From the mouth, the markers point south.
- From the shelf islet, the mast's top shows at the bottom of the frame as the camera clears row 40.
- From the lane, the stack is always ahead.
- The rain gets heavier at the squall line (weather below).
- The jetty is the only landing on the stack, so there's no wrong door.

**Currents (not an HM gate).**
- They use the native Route 132–134 current metatiles.
- Every current pushes **north or toward the lane**, never into a pocket. A missed lane costs a few seconds and returns the player to open water they can steer from.
- No trainer's sight line crosses a current band.
- Surf is the only field move used.

**Trainers: 7 IDs, within the 5–8 target.**

| Where | Trainers | Path |
| --- | --- | --- |
| The shelf, main line | 1 Swimmer | Main path |
| Shelf islet | 1 Fisherman | Optional |
| The slack lane | 1 Swimmer or Sailor | Main path |
| By the side current | 2 Swimmers | Optional |
| The station jetty | **Sluice Worker pair**, a double battle with two IDs | Main path |

That's three main-path stops (four IDs) and three optional fights. Claude places them and sets the sight lines. Sol builds Gen 9 legal teams at the current curve, which Gym curve piece 2 retunes.

**Items:** 3 visible and 2 hidden.
- Visible: the shelf islet; the reward islet at the end of the side current; a ledge by the jetty.
- Hidden: the shelf beach; the buoy camp.
- Sol picks the final items. Leave out the Deep Sea Tooth, Deep Sea Scale and Dragon Scale for now. The pinned engine disables held-item evolution from the bag, and how a single save evolves Clamperl and Seadra is one of the open Phase 7 Pokédex decisions for Victor. Place them once that's settled.

**Rest and healing.** The buoy camp keeps one of Iona's survey assistants, who heals the party, as Emerald's Route 111 rest house does. Victor approved it (§11). Without it, the nearest heal is Crown Landing's clinic, about 80 tiles north.

**Weather.** Rain over the whole trench while the transmitter runs. After the shutdown it clears to sunny. Sol scripts the swap in `ON_TRANSITION`, with `0x28A` selecting the weather, so it holds across the seam and ordinary loads.

## 4. The Drowned Gauge Station (Claude composes, flagship)

The station is an **old stone tide-gauge works**, the "older stonework beneath the modern gauge network". Sluice ran cable through it and bolted a transmitter into its deepest well. Every floor shows both layers: old masonry and brass gauges, with Sluice crates, cable runs and lamps on top.

| Floor | Landmark | Play |
| --- | --- | --- |
| **1F, the Gauge Hall** | The **drowned gauge**: a great brass float drum in a round well, still turning with the tide. Sluice cable runs past it into the floor. | Two Sluice Workers, one on the main line to the stairs. **Rusk** sits on a crate. He's the last foreman left, sent the crews home and won't fight again. He tells the player how the old wells work. He doesn't battle. The shutter to B2F's return stair is closed. |
| **B1F, the Tide Wells** | Three linked wells under stone arches. A **valve wheel** stands on the centre pier. | **The water-level puzzle** (no HM obstacle). The wheel switches the wells between **Flooded** and **Drained**. When flooded, the player Surfs across the wells to the far pier. When drained, the well floors become walkways and stairs. The way down to B2F needs both states in order: surf across, turn a second wheel, walk down. Three Sluice Workers: one on the main line, and two optional guarding items in the side wells. |
| **B2F, the Transmitter Well** | A round chamber. The **mast** rises through a shaft in the centre to the stack above. The console sits on a stone dais. | **Vane's arena.** A straight stone causeway leads from the stairs to the dais, with the mast behind Vane. The player sees the whole fight setup on entry. One optional Sluice technician is at a side bench. The return stair sits behind the shutter. |

**Puzzle rules.** These come from Gen 4's Pastoria Gym water levels. They're built with the same scripted metatile swaps as the Pump House and the Relay HQ, and there's no engine change.
- Each wheel can be reached from land in **both** water states, so no state traps the player.
- The stairs up to 1F work in both states.
- The water state is saved in `VAR_MERIDIAN_WELLS_STATE` (`0x40F7`). Zero, the default, is Flooded. `ON_LOAD` reapplies the saved state.
- Plain `setmetatile` keeps the old elevation, so the swap uses the pinned `setmetatileinrange` helper or a full-entry special. That switches water at elevation 1 to floor at elevation 3 and back.
- The wheels and the arrival stairs stand on permanent land.
- A wheel never swaps the tile the player stands on.
- The wells have **no wild encounters**, so no water table is needed. The station is crews only, like Emerald's hideouts.

**Shortcut.** The shutdown opens the 1F shutter. The return stair from B2F then leads straight up to the Gauge Hall and the door, so the trip back is short.

## 5. Story beats and flag flow

| # | Beat | Trigger and flags |
| --- | --- | --- |
| 0 | Iona clears the player and gives HM03. Her lines name the stone markers as the safe approach. | Existing `0x287` and `0x288`. The trench is reachable only by Surf, so no new gate is needed. |
| 1 | Trench: the notice buoy, trainers, the buoy camp | Item and trainer flags only |
| 2 | Station 1F: the Rusk scene | `0x28B` scene seen |
| 3 | B1F: the wells puzzle | One var for the water state (Sol picks it) |
| 4 | B2F: **Vane.** He's warm and theatrical, and believes every storm he turns aside brings a fishing boat home. He battles. | Vane's trainer flag. `0x28C` marks the intro as seen, so a rematch after a loss gets a short line. |
| 5 | **The shutdown.** The console works once Vane's defeat flag is set, independent of `0x28A`. Vane steps aside: "Go on, then. You pull it." The player cuts power. The hum stops, the coastal call comes through (a cry and a message), and Vane listens despite himself. He leaves by the return stair. | **`0x28A` set** at the power cut, never earlier. That one flag hides Vane and the **patrol boat**, opens the 1F shutter, clears the trench weather and changes Crown Landing's lines. |
| 6 | **Return to Crown Landing.** Iona waits on the quay under the lamp she kept lit. The wind over the strait is easing. The ferry clerk and the harbour notice report that the reef lane is open. | `0x28D`: Iona's return scene, once. She stands at a new Crown outdoor object 13. |
| 7 | **Victory Strait opens.** `0x28A` has already removed the patrol boat at (24,43), so the lane to (24,44) is open. | The strait map and its connection come in the next packet. Until then, (24,44) still meets the open horizon, as it does today in a shutdown fixture. |

**How the shutdown opens Victory Strait.** The patrol boat object (slot 12) already uses `0x28A` as its hide flag. The player always returns to Crown through a map load, by the seam or by Fly, so the boat is gone on arrival. No other gate guards the strait.

**Vane's team (Sol).**
- 4 or 5 Pokémon, with a rain theme: a Drizzle lead, Swift Swim attackers and an answer to the player's Water switch-ins.
- Ace level between Petra's ace and the first Elite Four ace, set in [Gym curve piece 2](GYM_CURVE_PIECE_2.md).
- Gen 9 legal. No stat inflation.
- A loss sends the player to the Crown Landing clinic, and Vane waits for the rematch.

**Dialogue.** Sol drafts Vane, Rusk, Iona's return and the buoy camp lines. Claude edits them for Gen 3 warmth, with exclamations, hesitation and reactions, and a distinct voice for each speaker. The facts and flags stay intact.

## 6. Save safety

- **Existing cells that change:** only Crown Landing's new rock at **(29–30, 43–44)**. These are 4 water cells that become blocked. A save or pending coordinate warp on them resumes on the quay at the same x on row 40, as the S2 reef cells do. No other existing cell, warp slot, sign or NPC moves. Crown's warp list is unchanged.
- **New maps:** all four get the standard Meridian Continue fallback. A position outside the layout or on collision resumes at a safe spawn on foot: the **shelf islet** on the trench, or each station floor's arrival stair. A water-only fallback could start Surf from the tile behavior alone. Any trench Continue without HM03 resumes on Crown's quay. Pending warps onto new maps use the same fallback. The Continue handling covers only group 75's new maps.
- **Saving while surfing on the trench:** Continue keeps the surfing avatar on collision-free water, as the S1 rule says. A save on a **current tile** resumes in place, and the current takes over as normal.
- **The wells:** the var is saved, so the tiles match the state on load. Continue validation reads the base layout before `ON_LOAD`, so it checks the **effective** tile for the saved state. If a save ever shows the player surfing over floor, or standing on water, they resume at the B1F arrival stair on foot.
- **An interrupted shutdown:** if the power drops between Vane's defeat and the console, Vane's flag is set and `0x28A` is not. On load, Vane is hidden and the console is reachable and works. Neon tests this with a fixture.
- **Legacy Continue:** a pre-shutdown Crown save loads with the boat. A post-shutdown save loads without it. Repeat Continue is tested on both.
- Map IDs, layouts, trainers and flags are all append-only.

## 7. Encounter themes (Sol)

| Area | Theme | Roster sources |
| --- | --- | --- |
| **Trench Surf, story** | Storm-dark open water: seabirds riding the squall and the glow of lanternfish in the cut | Wingull/Pelipper and Chinchou/Lanturn ([roster plan](../POKEDEX_ROSTER_PLAN.md)). Horsea and the signature rare slot are kept for Victory Strait. |
| **Trench rods** | The cut's edge: fish that hold in deep water | Sol's call, from the roster. Horsea stays at Victory Strait. |
| **Trench after the Hall of Fame** | The **deep-water habitat return** in the region plan | Clamperl and Relicanth in a Hush-side habitat gated by `FLAG_SYS_GAME_CLEAR`, with native tables and its own availability stage. Huntail and Gorebyss come only by evolution, pending the Phase 7 decision on held-item evolution. |
| **Station** | No wild encounters. Sluice crews only. | — |

Give every table its availability-report entry by stage.

## 8. Checks and acceptance

- **Seam:** cross Crown ↔ trench in both directions across x = 31–59. (29,44) and (30,44) block. The reef and the patrol boat are unchanged. The camera across the seam shows matching water and the cliff start.
- **Bypass:**
  - The trench can't reach Victory Strait, Victory Road or any other map.
  - The west and south reef lines hold.
  - No Dive behaviors (`0x11`, `0x12`, `0x14`) or Waterfall (`0x13`) in the four maps. None of the 107 existing layouts has a Dive behavior, so Dive keeps its native gate while there's no Dive connection.
  - **Waterfall becomes `CANT_UNLOCK` in H0, before the trench is built.** Copperline's 24 and Coldrun Pass's 8 waterfall tiles are scenery, and Coldrun's sit beside Surf water. A tile ban in the new maps alone would leave that climb open to any Waterfall user.
  - Re-run the Surf survey on the final layouts.
- **Currents:** every current ends in steerable open water. No softlock, and no trainer fights triggered mid-current.
- **Puzzle:** both water states are solvable from either stair. The wheels work in both states. Save and Continue in each state, on foot and surfing.
- **Story:** lose to Vane, white out to the Crown clinic, return and win. Win, shut down, then Continue. The interrupted-shutdown fixture. The boat is hidden, the trench weather clears and the shutter opens. Iona's scene plays once and her repeat line works. The clerk and notice lines change.
- **Pacing:**
  - An earned run from a post-clearance save.
  - Starter parity logged at turn one against the Sluice jetty pair and Vane.
  - Vane is a progression battle, so the full starter × Exp. Share matrix applies. It runs after Gym curve piece 2 sets the levels.
- **Standard:** the validator, Gen 9 legality, the assembly scan and Neon's D-pad walks. Claude scores all four maps 8 or higher in every rated category, plus Crown Landing for the rock.
- **Dialogue:** read every new line in mGBA, including repeat and post-shutdown lines.

## 9. Building order

| Batch | Pieces | Owner |
| --- | --- | --- |
| **H0: prep** (parallel) | ID reservations and audit. Waterfall set to `CANT_UNLOCK` (Sol). Native-assembly research for the currents, stone markers, stack and mast, and the flooded-well and valve assemblies. | **Sol:** IDs. **Neon:** research, under standing approval. **Claude:** picks the assemblies. |
| **H1: the trench** | First-pass layout from §3. Claude finishes the coast, markers and stack, adds Crown's rock and sends Sol the coordinates. Sol registers the map and the connection, and wires trainers, items, weather and tables. Until H2, the station door shows a locked Sluice shutter, with no warp. | **Sol:** draft and wiring. **Claude:** layout, install, score. **Neon:** walk. |
| **H2: the station** | Claude composes 1F, B1F and B2F. Sol wires the warps, the wells var and scripts, the crews, the items and the Rusk scene. | **Claude:** composition, score. **Sol:** wiring. **Neon:** walks, puzzle states and save fixtures. |
| **H3: Vane and the shutdown** | Vane's team and scenes, the shutdown script, the weather swap, the shutter, and Iona's return. | **Sol:** teams and scripts, with first-draft dialogue. **Claude:** dialogue edit and object 13 placement. **Neon:** pacing and the matrix. |

Each batch is committed, walked and scored before the next starts. H1 closes the sea-route piece, and H2 closes the station. H3 closes both Vane's battle and the shutdown.

## 10. ID reservations (proposed, Sol confirms)

Checked against the prepared engine on 2026-11-26: group 75 holds indices 0–106, there are 892 layouts, `TRAINERS_COUNT_EMERALD` is 991, and `0x28B` and up are `FLAG_UNUSED`.

| Kind | IDs |
| --- | --- |
| Maps | Group 75 **107** Hush Trench, **108** station 1F, **109** B1F, **110** B2F |
| Layouts | **893–896**, in the same order |
| Trainers | **991–997**: the route, including the jetty pair as 996–997. **998–1003**: the station crews. **1004**: Vane. Defeat flags **`0x4D7`–`0x4E4`**, in the second bank (`0x493 + id − 923`). `TRAINERS_COUNT_EMERALD` becomes 1005. |
| Story flags | **`0x28B`** station entry and Rusk scene · **`0x28C`** Vane's intro seen · **`0x28D`** Iona's return scene. `0x28A` is the shutdown, already defined. |
| Item flags | **`0x28E`–`0x290`** route visible · **`0x291`–`0x292`** route hidden · **`0x293`–`0x295`** station visible · **`0x296`** station hidden |
| Var | **`VAR_MERIDIAN_WELLS_STATE` = `0x40F7`**, zero = Flooded |
| Objects | Crown Landing outdoor **object 13** for Iona's return scene |

**Budget notes for Sol.**
- After this packet, **11 overworld trainer slots** remain (1005–1015) before the 1016 maximum, for Victory Road and Finn's last battle. The League reuses the five native slots (Sidney–Drake 261–264 and Wallace 335) with Meridian teams and explicit League retry and reset behavior.
- Group 75 then has **17 map slots** left (111–127) for Victory Strait, Victory Road and the League. Ferry Run, Gull's Rest and Farwater Shoals get a postgame map group, planned once their interiors are counted.

## 11. Victor's decisions (2026-11-26)

Victor said yes to all five.

1. **The buoy-camp healer: yes.** One of Iona's survey assistants heals the party on the last islet before the station.
2. **Rusk's last scene: yes.** Rusk is in the Gauge Hall, having sent his crews home. He points the player to the wells and doesn't battle.
3. **Vane after the defeat: he walks away.** He leaves humbled and returns in the postgame Sluice follow-up.
4. **Currents: yes.** Sea currents and Iona's stone-marker lane are the trench's challenge. They push the player back, never trap them, and use no HM.
5. **The water-level puzzle: yes.** The station gets a Pastoria-style flood-and-drain puzzle, with Surf as its only field move.

## 12. Sol's feasibility check (2026-11-26, against `c93ebef`)

- **IDs:** all free as listed in §10. The hidden-item flags fit the engine's 8-bit offset from `0x1F4`. The §3 trainer count was corrected.
- **Budget:** the League reuses the native Elite Four and Champion slots. The postgame towns get their own map group.
- **Seam:** confirmed, with trench (30,0) made solid.
- **Field moves:** Waterfall moves to `CANT_UNLOCK` in H0. Dive keeps its native gate.
- **Wells and weather:** General + Pacifidlog is the native Route 132 pair with northward currents. Weather is set in `ON_TRANSITION`. The wells use elevation-aware swaps reapplied in `ON_LOAD`, and the console unlocks on Vane's defeat flag.
- **Saves and encounters:** a dry fallback on the shelf islet, a pre-HM03 return to the quay and wells without encounters. The postgame habitat is gated by `FLAG_SYS_GAME_CLEAR`. The Deep Sea items and Dragon Scale wait for the Phase 7 held-item evolution decision.

## 13. H0 implementation and verification (Sol)

The allocation in §10 is reserved. The integration patch assigns the story and item flags `0x28B`–`0x296` and `VAR_MERIDIAN_WELLS_STATE = 0x40F7`, with zero meaning Flooded. The map and layout IDs, trainer and defeat-flag ranges, and Crown object 13 are held for registration with their content. The active trainer count remains 991 through H0.

Waterfall uses `CANT_UNLOCK`. Meridian has no HM07 source, so the test used a disposable eight-badge save with HM07 added to its Bag and taught Waterfall to Lapras through the native menu. The scan counted 24 waterfall tiles on Copperline and eight on Coldrun Pass. Dive still uses the badge 7 gate, and none of the 107 Meridian layouts or borders uses a Dive behavior.

In mGBA, all six Copperline approaches and all four Coldrun Pass approaches blocked the climb with the D-pad, A interaction and the party action. The same Coldrun fixture climbed from `(31,12)` to `(31,9)` on the prior ROM. Both maps passed two successive Continues on foot and while surfing, from both older in-game saves and pending coordinate warps. Copies of two earlier dry saves also passed repeat Continue. Trainer legality reported zero problems, and the validator passed 107 maps. [Field and Continue checks](../../.local/qa/sol-hush-h0/runtime.log) · [Earlier saves](../../.local/qa/sol-hush-h0/legacy-unmodified.log) · [Legality](../../.local/qa/sol-hush-h0/legality.log) · [Validator](../../.local/qa/sol-hush-h0/validator.log)

H0 ROM SHA-256 `267e15d372f731f9c0c6ed9f20f59939398e5381d6a268f6bfdaf52997537685`. ELF SHA-256 `45ae99d1046f5e8ff44df781d4daaf34b05b6f6203b9eca060a12cc710db08f1`. [ROM](../../.local/qa/sol-hush-h0/pokeemerald.gba) · [ELF](../../.local/qa/sol-hush-h0/pokeemerald.elf)

## 14. Claude's assembly picks (2026-11-27)

The picks come from Neon's research in `.local/qa/neon-hush-assemblies/report.md`. Every metatile ID there is copied from a native Emerald layout.

**Hush Trench, General + Pacifidlog (H1):**

| Need | Pick | Source |
| --- | --- | --- |
| Open sea | `0x170` ocean water | Routes 132–134 |
| North currents (the trench bands) | `0x283`, behavior `0x52`. It meets `0x170` and the sea rocks directly, with no rim tile. | Route 132 (27,6) |
| Side currents toward the lane | `0x284` east (`0x50`) on the west side and `0x263` west (`0x51`) on the east side. The side current out to the reward islet and back uses the same tiles. | Route 132, Seafloor Cavern 6 |
| Shallow edges | Calm `0x246`, `0x23E` and `0x23F` on a south lip. **Never use `0x247`–`0x267` beside a north lane**, because all nine push west. | Route 132 |
| **Stone gauge markers** | The 2×2 sea rock `0x150/0x151/0x158/0x159`, set at a regular spacing down the lane. The tall rock `0x175`–`0x17E` alternates in. The regular spacing is what makes them read as markers. On the shelf shallows, `0x194` stones stand on `0x19E`. | Route 132 (21,1), Route 133 (44,25) |
| **The stack and its door** | The Sky Pillar sea-stack cliff with the door at its foot (`0x09F` arch, `0x0A7` door) over a sand landing (`0x124`). Until H2, the door has no warp. | Sky Pillar outside (10,17) |
| **The landmark tower** | The Sky Pillar stone tower (`0x2A0`–`0x2C2`) on top of the stack, with its door kept closed (`0x2CA`). | Sky Pillar outside (12,0) |
| Jetty | Pacifidlog deck planks and boarding stair (`0x208`–`0x22C`, `0x22A`) without the building. No bobbing log tiles. | Pacifidlog (5,11) |
| Reefs, islets and the east cliff coast | General sea rocks and the General cliff and sand set, finished by Claude | Routes 132–134 |

**Change to §1 and §3: no exterior mast.** Emerald has no mast in General + Pacifidlog. The only native steel truss is Mossdeep's, and that tileset has no currents. The old stone tower is now the route's landmark. The mast exists in B2F, rising up the shaft. Sluice's presence outside shows through the jetty pair, the notice buoy and the shut door. Dialogue that mentions the mast on the stack should say the tower instead.

**Station (H2, picked at composition):**
- B1F uses General + Cave with Shoal Cave's tide pairs, the most complete native flooded and drained set. Cave has no valve-wheel metatile, and no object sprite shows a wheel, so H2 settles how the wheel is shown before composing.
- 1F and B2F choose between New Mauville's brass drum, gates and wheel switch (BikeShop) and the Aqua Hideout's stone basin and machinery (Facility).

## 15. H1 composition as installed (Claude, 2026-11-27)

`game/data/layouts/MeridianHushTrench/` is 40 × 80, General + Pacifidlog. map.bin SHA-256 `955be823…3daa`, border.bin (open sea) `09e6b43c…0fbb`. The script and checks are in `.local/qa/claude-hush-h1/`. It builds on Sol's draft and keeps Sol's lane, markers, west shallows, trench currents and reward loop.

**Changes from §14:**
- **No tower and no jetty.** Emerald never draws the Sky Pillar tower's top, so a tower in open water would show a cut edge. The stack is Sky Pillar's whole island with the tower and its shadow replaced by plateau sand. Its door sits at the foot, with Route 131's beach under it. The beach is the only landing, so the Sluice pair stand there.
- **The stack** occupies x 6–30, rows 52–75. The station door is **(18,72)**. In H1 it's blocked, and a sign event reads the lock from **(18,73)**. H2 reopens the cell and adds the warp. The beach is x 16–20, rows 73–74, and it's boarded from the rim at row 75. The plateau's inner door at (20,65) can't be reached.
- **The east coast** follows Sky Pillar's west face, with its rim at x 33. It includes Sky Pillar's NW corner as a north tip at rows 0–5 and its SW corner as a south end at rows 75–77. Every cell at x ≥ 33 is blocked, so the furthest reachable column is x 32 and the camera never shows past the east edge.
- **The reefs:** native 2 × 2 sea rocks along the west edge (x 0–1, sometimes x 1–2) and along the south edge (rows 78–79). A bar of four rocks runs from (30,0) to the coast tip. Two more rocks frame the mouth, at (6,5) and (26,6).
- **The seam** is trench x 2–29, which matches Crown x 32–59. Trench (0–1, 0–1) is a rock under Crown's new rock at Crown **(29–30, 43–44)**. That's the native 2 × 2 sea rock, `0x150/151/158/159`, with collision.
- **The islets:** Route 125's sand islet is used twice. The shelf islet is at x 23–31, rows 17–25, and the buoy camp at x 2–10, rows 41–49. The reward islet is now a shallow shoal at x 29–32, rows 43–48 (`0x19E` with a `0x194` stone).
- **Currents:** the west trench runs x 2–15, rows 31–40, and the east trench x 24–29, rows 31–42, both pushing north. The reward loop is row 44 (x 24–27, pushing east) and row 49 (x 24–27, pushing west).

**Static check** (`check.py`). There are no Dive or Waterfall behaviors. All 220 current cells end in calm water with at least two calm neighbors, across 22 exits. There are 28 seam cells. 1,899 cells can be reached from the seam, and every one of them can get back to it. None of them is on the west, south or east edge.

**Proposed events for Sol** (Sol confirms them while wiring):

| Event | Cell | Notes |
| --- | --- | --- |
| 991 shelf Swimmer | (17,22), facing south, sight (17,23–25) | Main path, as in Sol's draft |
| 992 Fisherman | (29,18) on the shelf islet, facing south, sight (29,19–21) on sand | Optional |
| 993 lane Swimmer | (21,39), facing south, sight (21,40–42) | Main path |
| 994 Swimmer | (28,46), facing north, sight (28,45) and (28,44) | Optional |
| 995 Swimmer | (29,50), facing west, sight (28–26,50) | Optional |
| 996 / 997 Sluice pair | (17,73) facing east and (19,73) facing west | Both see (18,73), the only cell in front of the door, so the double battle can't be avoided |
| Notice buoy | (15,7) | Read from (15,8) |
| Shelf visible item / hidden item | (24,22) / (27,24) | On the islet's sand |
| Reward visible item | (31,46) | On the shoal |
| Buoy camp healer / hidden item | (4,42) / (7,48) | On the camp islet's sand |
| Beach item (was the jetty item) | (20,74) | |
| Dry Continue point | (25,18) on the shelf islet | On foot |

## 16. H1 gameplay wiring (Sol)

Hush Trench is map 107 in group 75, layout 893. Crown's first south connection is at offset +30 and the trench's north connection is at −30. The open seam is Crown x 32–59 and trench x 2–29. The beach shutter at `(18,72)` is a sign interaction from `(18,73)` with no warp. Iona's Surf gift and repeat lines point players to the stones.

The trainers keep the §15 cells and use IDs 991–997, defeat flags `0x4D7`–`0x4DD`, and Lv. 42–45 parties. Kerr and Marris use Emerald's overlapping-trainer approach for two opponents. The three visible items are a Dive Ball, Big Pearl and Hyper Potion. A Pearl and a Revive are hidden on the shelf and camp. The camp healer preserves the last clinic. Rain is the map default, and the transition script applies sun when `0x28A` is set.

The Surf table uses Pelipper (60%), Chinchou (30%), Wingull (5%) and Lanturn (5%). Old and Good Rod catches emphasize Chinchou with Shellos and Binacle. Super Rod catches are Lanturn, Gastrodon and Barbaracle. Chinchou and Lanturn append as regional entries 125 and 126. All four methods appear at the post-HM03 stage. Horsea and the postgame habitat remain reserved as described in §7. [Availability report](../../.local/qa/sol-hush-h1-wiring/availability.md)

On Continue, Crown's four newly solid cells go to the same x on row 40. A bad trench coordinate goes to `(25,18)` on foot, and a trench save without HM03 authorization goes to Crown `(32,40)`. Valid trench water and current saves preserve the Surf avatar. The current resumes when the player moves.

mGBA verified reciprocal crossings at x 32, 44 and 59, Crown x 31 blocked, pre-HM03 launch denial, rain and sun by flag, four native current runs, five individual trainer approaches and the two-opponent beach battle. Trainer evidence covers battle entry with a Lv. 46 starter at parity. Battle outcomes remain untested. The four Crown rock cells passed native and pending-coordinate Continue twice. The trench passed dry, Surf, current and invalid-position Continue, including a pre-HM03 fixture. The five items persisted after Continue, the healer restored HP, and one native encounter per method matched its table. The pinned legality audit reported zero issues, and the content validator passed 108 maps. [H1 evidence](../../.local/qa/sol-hush-h1-wiring/)

ROM SHA-256 `53f78d617c0d08ad085eb999e2441fe3c82e2f6d6397162a22b159daa1bcb781`. ELF SHA-256 `6700023c9dd47d412a98da6e70ffa6bc89ca2e4e472a7389c7780dc8caf40c17`. [ROM](../../.local/qa/sol-hush-h1-wiring/pokeemerald.gba) · [ELF](../../.local/qa/sol-hush-h1-wiring/pokeemerald.elf)

## 17. H2 station design (Claude, 2026-11-27)

**The control moves upstairs.** Neither General nor Cave has a valve wheel tile, and no object sprite shows one, so B1F holds no control. The wells are worked from two **Sluice pump consoles on 1F**, one in the west hall and one in the east hall, which reads naturally as part of Sluice's refit. Both consoles toggle `VAR_MERIDIAN_WELLS_STATE`. B1F only changes when it loads, so it never swaps tiles live.

**B1F, the Tide Wells, as two layouts, the way Emerald builds Shoal Cave's tides.** They are Shoal Cave's inner room at high tide (Flooded) and low tide (Drained), 46 × 38, General + Cave, installed at `game/data/layouts/MeridianDrownedGaugeB1F/` and `MeridianDrownedGaugeB1FDrained/`. B1F's `ON_TRANSITION` calls `setmaplayoutindex` to pick the drained layout when the var is set. **That needs one more layout ID, 897** (append-only; Sol confirms). The script is `.local/qa/claude-hush-h2/b1f.py`, and the reach check is in `reach.py`, which is elevation-aware: 0 and 15 never mismatch, and surf mounts and dismounts.

| Stair | Cell | Leads to | Flooded | Drained |
| --- | --- | --- | --- | --- |
| A, ladder | (6,10) on the west ledge | 1F west hall | reaches B by Surf | dead end (9 cells) |
| B, ladder | (20,11) on the centre floor, in the shallows when flooded | 1F east hall | reaches A | reaches C |
| C, doorway | (30,25), native `0x214` | B2F | water, no warp fires | dry |

The puzzle: start Flooded. Go down A, Surf to B, climb to the east hall and drain at its console. Climb back down B and walk to C. You can't get stuck: A and B each lead up to a console that works in both states. Shoal Cave's seven unused exits are closed with their own neighbouring tiles, including the wall bumps on row 34. **The wells have no wild encounters.**

**1F and B2F: General + Facility (Aqua Hideout).** BikeShop has no stairs going down, but Facility has stairs up (`0x2B3`–`0x2BD`), stairs down (`0x2C3`–`0x2CD`), consoles (`0x230/0x231`, pump unit `0x253`–`0x264`), turbine drums, a stone-rimmed `0x170` basin and the bulkhead wall (`0x219/0x221`) that serves as the shutter. The 1F plan:
- The **west hall** has the exit stairs to the trench, the drowned gauge (Aqua 1F's basin with a turbine drum at its head), Rusk, two Sluice workers, console W, and stair A down.
- The **east hall** has stair B down, console E, and the return stair from B2F.
- A bulkhead in the dividing wall opens at `0x28A` as the shortcut.

B2F is the causeway, the dais, the console and the mast shaft.

**Closing a bypass:** the return stair from B2F can't sit in the east hall. If it did, someone who reaches the east hall by flooded Surf could take it straight down to B2F and skip the drained doorway C. So the return stair sits in a **shutter alcove off the west hall**, behind a bulkhead (`0x219/0x221`) that opens at `0x28A`. On B2F, the return stair also sits behind a bulkhead. The east hall connects only to ladder B, and the west and east halls never connect.

**Drafting:** Neon drafts 1F and B2F from this brief into `.local/qa/neon-hush-station/` (interior drafts under standing approval). Claude finishes, installs and scores them.

## 18. H2 1F and B2F as installed (Claude, 2026-11-27)

Neon drafted both floors from §17 (`.local/qa/neon-hush-station/report.md`, full provenance there). I reviewed them in 2× collision renders and installed them unchanged: every walkable cell is elevation 3, water sits inside railings with no walkable cell beside it, and the halls and alcoves split the way §17 needs. Both use **General + Facility** with a solid `0x0201` border.

| Layout | Size | `map.bin` SHA-256 |
| --- | --- | --- |
| `MeridianDrownedGauge1F` (894) | 26 × 16 | `bbe46c7e…942654f` |
| `MeridianDrownedGaugeB2F` (896) | 24 × 18 | `1db0d69a…546f3a` |

**1F, the Gauge Hall.** All three stairs face south on arrival.

| Feature | Cell | Notes |
| --- | --- | --- |
| Exit stairs up to the trench door | warp (3,1), arrive (3,2) | the drum and basin show on the first frame |
| Stair A down to B1F ladder A (6,10) | warp (15,1), arrive (15,2) | west hall |
| Console W | panel (11–12,1), read from (11–12,2) facing north | toggles `VAR_MERIDIAN_WELLS_STATE` |
| Rusk, the `0x28B` scene | (3,11) facing east | beside the crates |
| Sluice worker 1, required | (7,11) facing south, sight 2 | blocks the only corridor (rows 11–13) round the basin |
| Sluice worker 2, optional | (17,4) facing west, sight 2 | |
| Return stair down to B2F | warp (16,7), arrive (16,8) | inside the shutter alcove (14–17, 8–9) |
| Shutter (bulkhead) | (15–16, 10–11) | closed `0x219`/`0x221`, collision; open at `0x28A` — see below |
| Stair B down to B1F ladder B (20,11) | warp (20,1), arrive (20,2) | east hall, which never meets the west hall |
| Console E | panel (23–24,1), read from (23–24,2) | toggles the same var |
| East hall item | (23,11) | |

**B2F, the Transmitter Well.**

| Feature | Cell | Notes |
| --- | --- | --- |
| Arrival stairs up to B1F doorway C (30,25) | warp (2,1), arrive (2,2) | |
| Walkway between the two railed wells | rows 6–7, x 4–8 | leads east to the dais |
| Vane (trainer 1004) | (13,6) facing west | hidden once `0x28A` is set |
| Shutdown console | panel (14–15,3), read from (14–15,4) facing north | under the mast conduit between the twin turbines |
| Optional technician | (8,13) facing south, sight 2 | side bench; item at (6,13) |
| Return stair up to 1F alcove | warp (20,9), arrive (20,10) | behind the B2F bulkhead |
| Bulkhead | (19–20, 12–13) | same words as 1F |

**Shutter words** (both floors, raw values with collision and elevation): closed top `0x0619`, bottom `0x0621`; open left column `0x3229`, right column `0x3228`. On 1F the left column is x 15, on B2F x 19. Swap them with `setmetatile` in `ON_LOAD` when `0x28A` is set, and live with `special DrawWholeMapView` right after the shutdown.

**Wiring notes for Sol.**
- Vane must be unavoidable. A player can walk row 7 under his westward sight and reach the console, so the console checks his defeat flag first ("The panel is locked from the dais.") and he also gets a coord trigger on the walkway at x 9, rows 6–7, or whatever Sol prefers.
- Both consoles on 1F work in both states, so nobody gets stuck. Each says which way the wells are set before asking.
- No wild encounters on any floor.
- The shutter is the only way the alcove connects. Before `0x28A`, the 1F alcove and the B2F return stair are unreachable from everything else (Neon's reach check: 123 → 136 cells on 1F, 187 → 202 on B2F when opened).

I score 1F, B1F (both states) and B2F in mGBA on Sol's wired build.

## 19. H2 station wiring (Sol)

Station 1F, B1F and B2F append as maps 108–110 in group 75. Their base layouts are 894–896. The B1F transition picks drained layout 897 whenever `0x40F7` is nonzero. The four console panels on 1F share one pump script. Rusk's approach scene plays once on the west hall's south passage and sets `0x28B`. Talking to Rusk also opens the scene and then gives his repeat line.

The trench's first warp is its existing shutter at `(18,72)`. Both jetty trainer defeats are required, and beating the last guard opens it on the same visit. The five reciprocal door and stair pairs use the cells in §§17–18. The 1F and B2F return alcoves open on map load when `0x28A` is set. The B2F panel checks Vane's defeat flag before any response that allows access. H3 adds his battle, the shutdown and the live shutter opening.

Lenn and Nera use 998–999 at the installed 1F cells. Tarn (1000) is required on the drained approach at `(31,17)`, facing west. Pella (1001) is optional at `(24,10)` and Carys (1002) at `(36,18)`. Both face west. Iven (1003) is optional at the B2F bench. The three visible items are a Max Potion in the east hall, a Max Revive at B1F `(36,17)` and an Elixir at the bench. A Pearl is hidden on B1F `(23,10)`. All floors are encounter-free.

On Continue, a blocked or invalid position uses `(3,2)`, `(6,9)` or `(2,2)` on the corresponding floor. Pending coordinate and warp-slot saves use the effective room and shutter state. Valid well positions retain the corresponding foot or Surf state. A saved water/land mismatch between B1F layouts resumes on the west ladder landing.

mGBA verified the trench door in both directions from a native H1 save, the gate with zero or one guard defeated, and immediate opening after beating either remaining guard. On the station floors, Rusk's approach and repeat lines, both pump directions on both consoles, ladders A and B, the flooded Surf crossing, both directions through the drained doorway, and the flooded return from B2F passed. The return stairs were blocked on both floors before `0x28A` and worked both ways with the flag set in a fixture. The transmitter stayed locked with Vane undefeated. All six crew fights entered at starter parity and were won in separate controller runs. All four items persisted through Continue. Twenty-three pending coordinate or slot cases and two mismatched well-state native saves passed the repeat Continue checks. The content validator passed 111 maps and the Gen 9 trainer audit found zero issues. Claude's map scores and the H3 story sequence are pending. [H2 evidence](../../.local/qa/sol-hush-h2-wiring/) · [mGBA contact sheet](../../.local/qa/sol-hush-h2-wiring/walk-contact.png)

ROM SHA-256 `dc78bfef8e0fa2725d6cdce29a236939b22f153cafd73eada3cb256d53d991eb`. ELF SHA-256 `b3fa09d54dec9f071d62934c736914cd97f541b6efaa8707e9de52642dfc1b83`. [ROM](../../.local/qa/sol-hush-h2-wiring/pokeemerald.gba) · [ELF](../../.local/qa/sol-hush-h2-wiring/pokeemerald.elf)

## 20. H3 Vane, the shutdown and Iona (Sol)

Vane is trainer 1004, with defeat flag `0x4E4`. He opens with Drizzle Pelipper at Lv. 46 and follows with Lv. 47 Floatzel and Ludicolo and Lv. 48 Kingdra, all with Swift Swim. Lv. 48 sits between Petra's Lv. 46 Walrein and the Lv. 49 ace in the current first Elite Four slot. The new team uses the pinned Generation 9 learnsets and ordinary trainer stats.

The causeway and the route south around the well both trigger Vane before the dais can be used. The intro sets `0x28C` before the battle and the loss destination is the Crown Landing clinic. His defeat opens the console choice. Declining leaves the power on. Vane remains beside the dais through a pre-cut Continue so he can react when the player cuts the power. The accepted choice sets `0x28A`, opens the B2F bulkhead live and clears the music. A Wingull calls and the camera follows Vane to the return stair. The 1F bulkhead opens on load. Returning to the trench applies sun.

Iona uses Crown outdoor object 13 at `(53,39)`, initially facing south. After the cut she waits beside the quay lamp and leaves the chart house. Her first conversation sets `0x28D`. The patrol boat goes home and the ferry office and notice give the new strait status. The Lapras gift still works if the player returns for it later.

mGBA verified both approaches, the locked panel, Drizzle and a Lv. 46 starter at turn-one parity, whiteout to Crown and a shorter rematch from the saved party. A controller-driven win used a disposable diagnostic party with Psychic on Delphox and Freeze-Dry and Ice Shard on Lapras, with original levels and stats. The native pre-cut save, the decline branch, confirmed shutdown, the live exit animation, both bulkheads, trench sun and repeat Continue passed. Crown pre- and post-cut H2 saves retained their states, Iona's scene played once, the patrol lane opened and the notice, clerk and deferred Lapras gift worked. The re-entry after loss used a pending warp fixture. The full earned starter × Exp. Share matrix and Claude's scene review are pending. [H3 evidence](../../.local/qa/sol-hush-h3/)

ROM SHA-256 `f2d79dd1896d0dd157fc571dbc784a42153991ef92ab7d6b3d2738e73953a042`. ELF SHA-256 `1a99988bc27426aa78ceda3c58ed12302761f117505f56aaeaa2803b1da3c927`. [ROM](../../.local/qa/sol-hush-h3/pokeemerald.gba) · [ELF](../../.local/qa/sol-hush-h3/pokeemerald.elf)

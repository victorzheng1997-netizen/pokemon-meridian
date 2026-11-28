# Phase 5 zoning: Victory Strait

**Status:** **Approved by Victor on 2026-11-27.** Written by Claude at `5074fbb`. V1 step 1 (Sol's first-pass sea) may start now; installation waits until Hush Trench is closed (Vane's pacing legs). Victor chose option B for Rayquaza's arrival and the 4 / 6 / 1 trainer split (§8). Neon's asset check came first, as the working-pace rule requires ([report](../../.local/qa/neon-victory-strait-assets/report.md)), so every set piece here is native or a named substitute. Sol checks the IDs and offsets (§9). Building starts only after Hush Trench H3 is scored.

This packet covers the two Victory Strait pieces of the [Phase 5 checklist](../ROADMAP.md#phase-5-checklist-victor-2026-11-26): the crossing once the wind eases, and Rayquaza's arrival over the headland. Rows marked **Sol** are proposals for Sol to confirm or replace. The Victory Road climb, the Rayquaza encounter, Finn's last battle and the League gate are in the next packet.

Sources: [region plan](../REGION_PLAN.md#routes) (route 14), the [peninsula map](../maps/meridian-region-plan.svg), the [expansion plan](../EXPANSION_PLAN.md#targets), [story beat 7](../STORY.md#story-beats), the [Surf packet](SURF_ZONING.md) (Crown's reef lane) and the [Hush Trench packet](HUSH_TRENCH_ZONING.md) §2 (the south seam).

## 1. World fit

| Place | Where it sits |
| --- | --- |
| **Crown Landing** | Its south reef runs along rows 43–44 from x 20 to 30. The patrol boat at (24,43) holds the one-tile lane to (24,44) until the shutdown (`0x28A`) hides it. |
| **Victory Strait** | Open sea **south-west** of Crown, from the reef lane down to the headland. Hush Trench lies to the east, beyond the trench's own west reef. The two never meet. |
| **The headland** | The north face of the Victory Road island: brown sea cliffs with one beach landing and the stair where the climb starts. Rayquaza comes down above it. |

## 2. Map, size and connections

| Map | Size | Tilesets | Connections |
| --- | --- | --- | --- |
| **Victory Strait** (route 14) | **40 × 80**. Padded 55 × 94 = 5,170, within 10,240. | **General + Pacifidlog**, the same as Hush Trench. It has the currents, and General carries the cliffs, the tidepool islets and the deep-water pockets. | **North:** Crown Landing's second `down` connection at offset **−11** (strait x = Crown x + 11). **South:** the Victory Road climb, set in the next packet; until then the stair at the landing is a sign, "The path up the headland. Not yet." **East and west:** reef and cliff, closed by composition. |

**The seam.** Only Crown (24,44) is open, and it meets strait **(35,0)**. The connection covers Crown x −11 to 29 inclusive, so the strait's row 0 is solid everywhere except x 35. Crown's x 29–30 rocks already stand between this connection and the trench's. Crown's row 44 is open water at x 0–19 (checked), so strait x 0–30 on row 0 sits under open sea: those cells keep the water picture with collision set and turn into a reef line by row 2. Strait x 31–34 and 36–39 continue Crown's reef blocks (Crown x 20–23 and 25–28) as native 2×2 sea rocks, so the lane reads as one gap in one reef across the seam. No Crown cell changes.

## 3. Route brief for Sol's first pass

Sol drafts the plain sea, as with the trench. Claude finishes the reef, the islets, the currents and the headland, installs the layout and scores it.

| Rows | Band | What the player sees and does |
| --- | --- | --- |
| 0–10 | **The lane** | The reef lane opens out from (35,0). Rocks run south-west on both sides, so the route's direction reads at once. One swimmer is on the main line. |
| 10–32 | **The shoals** | A **tidepool atoll** east of the line (Route 128's ring, General): sand, shallows and an inner pool, with a Surf landing on its north side. It's rest spot 1, with a fisherman trainer (optional) and an item. A **deep-water pocket** (Route 131's rectangular `0x14F`/`0x156`) sits west by a pinnacle rock (`0x175`–`0x17E`): the cue for the rare Super Rod slot. |
| 32–56 | **The race** | A band of **southward currents** down the west half carries the player toward the headland. The **calm lane** down the east half is the main path, and the only way back north. Every current ends in steerable open water. Two swimmers, one on the calm lane (required) and one by the current's foot (optional). The first cliff tops show at the bottom of the frame from row 45. |
| 56–80 | **The headland** | The brown sea cliffs (Ever Grande City's coast, General) fill the south and west, with their top edges drawn. A **sand beach landing** is the only shore. On the beach, a sailor (optional) and the climb stair, which waits for the next packet. The Rayquaza scene fires on the approach (§4). One hidden item is in the cliff foot. |

**How it reads.** From the lane, the reef points south-west. From the atoll, the race and the first cliff tops show. From the calm lane, the headland is always ahead, and the beach is the only landing, so there's no wrong shore.

**Substitutes, from the asset check.**
- **No buoy or lighthouse** exists. The lane and the race's edge are marked with native whitecap rocks (`0x150`) and pinnacle rocks.
- **No surface seagrass** exists above water. Horsea lives in the Surf and rod tables, and the deep-water pocket and atoll pool cue the habitat.
- **No wreck.** Abandoned Ship's hull is Slateport-only and needs a shoal, which would cost the currents. Dropped.
- **Islet trainers can't spot a surfing player** (elevation 3 against 1). Every islet trainer is optional and faces the landing, and every required trainer is a swimmer.

## 4. Story beats and flags

| # | Beat | Trigger and flags |
| --- | --- | --- |
| 0 | The shutdown hides the patrol boat. Iona's return scene says the wind over the strait is easing. | `0x28A` and `0x28D`, from Hush Trench H3. |
| 1 | **The crossing.** Overcast and still (`WEATHER_SHADE`) on the way down. | Map weather. |
| 2 | **Rayquaza's arrival.** As the player crosses row ~58 heading for the beach, a coord trigger plays: the camera shakes, Rayquaza's cry sounds, the clouds part (`setweather WEATHER_SUNNY_CLOUDS`, `doweather`), and Rayquaza passes over the headland and lands out of sight on the climb. The player says nothing. A short text: "Something came down on the headland…" | **New story flag** set once (§9). After it, the map loads with `WEATHER_SUNNY_CLOUDS`. |
| 3 | The beach stair leads up toward Rayquaza's ledge. | Next packet. |

**Rayquaza's presentation, two options (Victor picks, §8).**
- **A. Overworld flyover, no engine change.** `OBJ_EVENT_GFX_RAYQUAZA` (64 × 64) slides across and down over the cliffs, with `ShakeCamera` and the cry, as Sootopolis and Sky Pillar do. Pure script.
- **B. Emerald's descent scene.** `DoRayquazaScene` with `RAY_ANIM_DESCENDS`: the light beam through the clouds. It has no Groudon, Kyogre or Sootopolis dependency, but needs a short special Sol exposes in C, then the overworld landing as in A.

**Dialogue.** Sol drafts the trainer and beach lines. Claude edits them for Gen 3 warmth. The arrival text stays short; the picture does the work.

## 5. Save safety

- **No existing cell changes.** Crown's reef, lane and boat stay as they are. The only Crown change is one appended `down` connection.
- **The new map** gets the standard Meridian Continue fallback: a position on collision or outside the layout resumes on foot on the **atoll** landing. A save while surfing resumes in place on collision-free water. A save on a **current tile** resumes in place and the current takes over.
- **A save with the scene half-played** (flag unset) replays the scene on the next approach. A save after it loads clear weather.
- **Legacy Continue:** a pre-shutdown Crown save still meets the boat. Repeat Continue on the strait, surfing and on foot.
- All IDs are append-only.

## 6. Encounters (Sol)

| Table | Theme | Roster ([plan](../POKEDEX_ROSTER_PLAN.md)) |
| --- | --- | --- |
| **Surf, day** | Open strait | Tentacool, Wingull/Pelipper, Horsea, Chinchou |
| **Surf, night** | The tidepools glow | Staryu replaces a Wingull slot |
| **Old / Good / Super Rod** | Deep-water fish | Magikarp and Tentacool; Horsea and Chinchou; Gyarados and Seadra, with **Dratini as the rare signature slot** |
| **Land** | None. The atoll is sand and shallows with no grass. | — |

Levels follow the late curve in [Gym curve piece 2](GYM_CURVE_PIECE_2.md). Latias and Latios stay postgame on Ferry Run. Every table gets its availability-report entry.

## 7. Checks and acceptance

- **Seam:** cross Crown (24,44) ↔ strait (35,0) both ways. Every other strait row-0 cell and Crown's x 20–30 reef block. The camera shows one reef across the seam.
- **Bypass:** before `0x28A` the boat holds the lane. The strait reaches no other map: not the trench, Ferry Run's horizon or Victory Road (until the next packet). No Dive or Waterfall behaviors. Re-run the Surf survey.
- **Currents:** every current ends in steerable water, no trainer fires mid-current, and the calm lane always returns north.
- **Story:** the scene plays once, survives Save and Continue on both sides of it, and the weather matches the flag.
- **Pacing:** the required swimmers at parity on the fair-player route ([FAIR_PLAYER.md](FAIR_PLAYER.md) once written).
- **Standard:** validator, Gen 9 legality, assembly scan, Neon's walks. Claude scores the strait 8 or higher in every rated category, and re-checks Crown Landing's south edge.

## 8. Questions for Victor

1. **Rayquaza's arrival: A (overworld flyover, no engine change) or B (Emerald's beam-through-the-clouds scene, a small C special from Sol)?** **Decided: B** (Victor, 2026-11-27). Sol exposes `DoRayquazaScene` with `RAY_ANIM_DESCENDS` as a special in V0, then the overworld landing follows as in A.
2. **Trainer budget.** After Hush Trench, 11 trainer slots remain (1005–1015) before the 1016 maximum, for the strait, Victory Road and Finn. I propose **4** for the strait (2 required swimmers), 6 for Victory Road and 1 for Finn. That's under the 5–8 route target. If Sol can raise the cap safely, the strait gets 5–6. **Decided: 4 / 6 / 1** (Victor, 2026-11-27, after Sol's V0 check in §11: raising the cap needs a new save-compatible flag bank).

## 9. ID reservations (proposed, Sol confirms)

| Kind | IDs |
| --- | --- |
| Map | Group 75 **111** Victory Strait |
| Layout | **898** (897 went to the drained Tide Wells) |
| Trainers | **1005–1008**, defeat flags in the second bank (`0x493 + id − 923`) |
| Story flag | **`0x297`** Rayquaza's arrival seen |
| Item flags | **`0x298`–`0x299`** visible · **`0x29A`** hidden |
| Weather | Map default `WEATHER_SHADE`; `ON_TRANSITION` sets `WEATHER_SUNNY_CLOUDS` when `0x297` is set |

## 10. Building order

| Batch | Pieces | Owner |
| --- | --- | --- |
| **V0: prep** | ID and offset check; the trainer-cap answer; the Rayquaza special if Victor picks B. | **Sol** |
| **V1: the strait** | Sol's first-pass sea from §3. Claude finishes the reef, atoll, pocket, race and headland, installs and scores. Sol registers the map and connection and wires trainers, items, tables and weather. | **Sol:** draft and wiring. **Claude:** layout and score. **Neon:** walk. |
| **V2: the arrival** | The scene, the weather swap, the beach stair sign. | **Sol:** script and first-draft text. **Claude:** dialogue edit, mGBA review of the scene. **Neon:** Save/Continue fixtures. |

V1 closes the crossing piece and V2 closes the arrival piece. Each is committed, walked and scored before the next starts.

## 11. V0 feasibility check (Sol)

I confirmed group 75 map 111, layout 898, trainers 1005–1008 and flags `0x297`–`0x29A` against the prepared H3 engine. The trainer defeat flags are `0x4E5`–`0x4E8`. Keep Crown's existing trench connection first at +30. Append the second `down` connection at −11 and use +11 for the strait's `up` connection. Crown `(24,44)` and strait `(35,0)` align. Crown's solid x29 covers the engine's inclusive edge, which would otherwise yield strait x40. At V1, also test a pre-shutdown pending Continue at Crown `(24,44)`. A save there is already south of the boat, so recover it to `(24,42)` before it can use the seam.

Use the four strait trainers, six Victory Road trainers and one Finn slot from §8. The current second trainer flag bank ends at `0x4EF`. Raising 1016 in place would spill into the Gym story flags at `0x4F0` and up. A separate expansion could allocate a third bank without remapping existing defeats, after auditing the available flags and trainer ID range and testing old saves. The current 4 / 6 / 1 split fits without that migration.

The option B hook is small. Place a script-callable wrapper in `src/rayquaza_scene.c`, where the private `RAY_ANIM_DESCENDS` enum is in scope. It calls `DoRayquazaScene(RAY_ANIM_DESCENDS, TRUE, CB2_ReturnToFieldContinueScriptPlayMapMusic)`. Append a waitstate-enabled entry to the Emerald specials table. The descent uses its own backgrounds and Rayquaza sprites. With early exit enabled, the task returns to the field when that scene fades instead of advancing to the next animation. The common initializer unhides any Rayquaza object already loaded, so stage the overworld actor after the callback. This is a source check. The hook and scene still need a V2 ROM test.

`WEATHER_SHADE` is the correct default for overcast without field rain. Use `WEATHER_SUNNY_CLOUDS` on transition once `0x297` is set, and apply that same weather live after the descent. Both weather IDs and the existing weather wait are available in the pinned engine. [V0 audit](../../.local/qa/sol-victory-strait-v0/audit.log)

## 12. V1 composition (Claude, 2026-11-27)

Composed on Sol's V1 step 1 sea (`ae6b451c…`). **Installed 2026-11-27** after Hush Trench closed. The current `game/data/layouts/MeridianVictoryStrait/map.bin` is SHA-256 `4aa054dbafa0c17ac7f277832efd21893ee3f789a109b81e3e39978ab0a88448`, after the V1 score fix added seven rock groups ([review](../../MAP_AUDIT.md#claude-review-victory-strait-v1-2026-11-27)). It was first installed as `c536340c…`. This includes the Victory Road cave mouth from the [Victory Road packet](VICTORY_ROAD_ZONING.md) §2: arch `0x064` at (19,72), mouth `0x0A7` at (19,73) at elevation 3, flanks `0x0A9`, approach (19,74). The pre-mouth draft was `2d68f11a…`. Sol's `border.bin` is unchanged. The source is `compose.py`, the static check is `check.py`, and `render-full.png` is the native render. Rows 0–10 (the lane) and the side reefs are Sol's, unchanged.

| Band | What is built | Native source |
| --- | --- | --- |
| **Shoals, east** | Tidepool atoll at x 23–36, y 14–25. A shallow ring (walkable, elevation 3) lands from any side, around an inner pool with a dark centre. | Route 128 x 31–44, y 13–24, copied cell for cell. Mossdeep's one `0x23B` becomes General `0x14E`, and the two half-rocks the crop cut are removed. |
| **Shoals, west** | Deep-water pocket at x 4–17, y 15–27: a `0x156` rim around a `0x14F` core. A 3×3 pinnacle sits on its north-east shoulder at x 15–17, y 13–15. 2×2 pinnacles are at (2,20) and (14,28). | Route 131's deep water and pinnacles. |
| **The race** | South currents `0x26C` over x 2–17, rows 32–53, with stepped east and south edges. Every current ends in open water, on rows 47–54. Whitecap markers sit at (19,33), (19,40) and (19,47), with gaps to enter between them. Pinnacles stand in the calm lane at (34,37) and (31,49). | Pacifidlog currents (Routes 133–134), General 2×2 rocks. |
| **The headland** | An island at x 3–36, rows 58–78. The mountain massif (x 6–32, rows 62–74) steps its north lip down from the centre. A two-row sand beach (x 20–29, rows 60–61) faces the calm lane, inside a sand-and-shallows skirt that runs right round the island. Three tiers of ridges and faces give the plateau height. Row 79 keeps Sol's solid-water horizon. | Route 127's islet vocabulary: ring, sand edges, mountain lip, corners and junctions. Every edge word was learned from native General maps by its 8-neighbour shape. Pacifidlog's contour ridges (`0x06B`–`0x06D`, `0x0BE`/`0x0BF`) with Route 127's tier faces (`0x07B`–`0x07D`). |

**Change from §3.** The headland is an island massif with a beach in front, not Ever Grande's ridge stack. Ever Grande's cliffs only face south, so from the strait the player would see their backs. The beach is still the obvious landing, because it faces the calm lane head-on. The skirt is walkable all round, so any landing leads to it, and there is no wrong shore. The climb (stair or cave) comes in the next packet. The south face (row 73–74) is the natural place for a Victory Road mouth.

**Static check** (`check.py`). 2,385 cells are reachable from (35,0), and every one returns, with currents modelled as forced south moves. The only edge cell is (35,0). Every current ends in steerable open water. 354 land cells (elevation 3) are reachable, including the cave mouth.

**Event cells for Sol's V1 wiring** (suggested, all checked passable):

| Event | Cell | Note |
| --- | --- | --- |
| Lane swimmer (required) | (22,20) | Main line between the pocket and the atoll. Faces west. |
| Atoll fisherman (optional) | (30,15) | On the ring's north side, facing the north landing. |
| Atoll item | (35,20) | Ring, east side. |
| Calm-lane swimmer (required) | (27,42) | Faces west, toward the race. |
| Current-foot swimmer (optional) | (10,56) | Where the race lets out. Faces north. |
| Beach sailor (optional, Victory Road budget or dropped) | (21,61) | Faces north. |
| Pointer sign | bg at (25,62) | Read from the beach at (25,61), facing south. "VICTORY ROAD ↓ Follow the shore around the point." |
| Victory Road mouth | door (19,73), approach (19,74) | No destination until Victory Road 1F exists. Until then, block it with a short "The cave is dark and still. Not yet." script so the door never fires without a warp. |
| Hidden item, cliff foot | (5,69) | West skirt sand. |
| Rayquaza coord trigger (V2) | row 56, x 2–37 | Every approach to the island crosses it. Sol picks the final cells. |

## 13. V1 wiring (Sol)

Eda occupies **(34,2)** facing east. Her sight covers **(35,2)**, the only other Surf cell in that row. The player can turn west at (35,3) after the fight to clear the reef bend. Eda is the sole required trainer. Merrit stays at **(27,42)** as an optional calm-lane fight, alongside Tavis and Naia. Remove Merrit's battle from the required EXP budget. The future cave entrance has no trainer flag condition.

The atoll holds a Max Ether at (35,20). The west skirt hides a Max Revive at (5,69). `0x299` stays spare. The cave graphic at (19,73) has runtime collision, an approach sign and no warp in V1. Crown Continue at (24,43–44) before shutdown recovers to (24,42) with Surf authorization. Invalid Strait positions recover on foot at (31,15).

The installed layout and border are unchanged. The pocket uses native deep-water behaviors for its appearance. There is no Dive destination, and the Strait has no Waterfall tiles. Fishing tables apply throughout the map. Neon's Surf and rod tables are installed as drafted, with a 5% night Staryu and 5% Super Rod Dratini. [Availability report](../AVAILABILITY.md)

## 14. V2 review (Claude, 2026-11-28)

**Approved.** Sol's `45aa60b`, ROM `b50d9583…dbba52` ([report](../../.local/qa/sol-strait-v2/REPORT.md)). I reviewed the ROM key frames:
- The approach under shade.
- The shake and cry.
- The native beam descent, with no palette residue.
- The overworld flyover from the west (x6), centre (x22) and east (x36). Rayquaza enters in view each time and glides south toward the headland.
- The narration.
- Clear weather after the scene, and after Continue.
- The beach pointer and the blocked cave mouth.

The scene plays once, and recrossing row 56 doesn't replay it. The flag is set after the text, so a reset mid-scene replays it, as §5 requires.

**Dialogue edit.** The narration now reads "Something huge came down / on the headland…". It's a text-only change, and it ships with Sol's next build. The beach sign is approved as drafted. The cave line ("The cave is dark and still. Not yet.") is a placeholder that goes away when Victory Road 1F is wired.

**Save and Continue.** Sol's matrix covers it: before and after the scene, a reset during the descent, legacy saves with the flag clear on row 56 and south of it, repeat Continue on the beach, the Crown seam in both flag states, and the pre-shutdown legacy and pending fixtures. Under one check, one checker, Neon's planned fixture run (§10) is dropped as a duplicate. The arrival piece is closed. Phase 5 is at 14/27.

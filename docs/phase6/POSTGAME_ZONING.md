# Phase 6 zoning: the postgame story

**Status:** draft by Claude, 2026-11-29, for Victor's approval. Victor asked for the legendaries and a story-driven postgame in Phase 6, with Darkrai added. Planning only: nothing is built until it's approved. Then Neon checks the asset list (working pace: asset check before approval).

## 1. The idea

After the Hall of Fame the weather is calm, but it isn't finished. Shutting down Sluice's transmitter and Rayquaza's descent stirred up the legendaries that had been hiding from the noise. Larch and Finn start a **regional survey**. The eight tide gauges that drove the main story now pick up new, strange readings, and each reading is a clue. A remnant of Sluice wants those legendaries for itself.

The postgame sends the player back through places they already know, now changed, and it ends at one new location. It reuses existing maps wherever it can.

## 2. Chapters

| # | Chapter | What happens | Rewards |
| --- | --- | --- | --- |
| 1 | **The survey** | Larch gives the player the **Survey Log**, a key item that lists gauge readings. Finn joins in the field. Checking each of the eight gauges turns up a clue: a cold front on Coldrun Pass, a static storm over Copperline, a heat shimmer on Kiln Road. | The weather trio and the beast trio (§3) |
| 2 | **Sluice's last cell** | Rusk, Sluice's former field supervisor, leads a remnant crew that tries to restart the transmitters to trap the stirred legendaries. Short story dungeons revisit changed places: the **Drowned Gauge Station** after the story, the **Wrackyard** works and the **Coldrun Icehouse**. Marlow Vane, out on bail and humbled, gives the player the crew's routes, which is his redemption beat. | The Regi trio from sealed chambers the remnant cracked open |
| 3 | **Nightmares on Gull's Rest** | Gull's Rest residents start having the same nightmare, and the Rematch Hall's patrons can't sleep. Under a full moon, a night survey finds **Cresselia**, whose Lunar Feather lets the player cross to **Newmoon Islet**, a new small map off Ferry Run, and find **Darkrai**. The nightmares end. | Cresselia; Darkrai (Mythical) |
| 4 | **The restoration** | With the transmitters gone for good, the shoals recover and **Farwater Shoals** opens. Latias and Latios ride the sea routes. | Latias, Latios; Manaphy's egg on the restored shoals |
| 5 | **Finale** | Rusk's last stand on a salvage rig at **Farwater Shoals**, a new map. Then a **tag battle with Finn**, against Rusk and his crew chief. Iona thanks the player at the Tower, and her Champion rematch opens in the Rematch Hall. | Iona's rematch; the end of the survey |

## 3. Legendary placement

There are fifteen major rewards: 14 Legendaries plus Manaphy, with **Darkrai replacing Heatran** (Victor, 2026-11-29).
- **Why Heatran is the one cut:** Kiln Road already hosts Moltres and Entei, so it was carrying three. Darkrai also pairs with Cresselia, which gives the Gull's Rest nightmare chapter its story.
- **Roster change:** slot 249 moves from Heatran to Darkrai. Sol updates `POKEDEX_ROSTER_PLAN.md`, the regional dex and the availability report. Darkrai is Mythical, like Manaphy. Verify that its event-only flags and ability behave in the engine.

| Species | Site (from the roster plan) | Chapter, clue | Level |
| --- | --- | --- | --- |
| Rayquaza | Victory Road headland | the main story; Lv. 70 retry after the HoF | 49 / 70 |
| Articuno | Coldrun Pass | 1, cold-front gauge | 60 |
| Zapdos | Copperline | 1, static-storm gauge | 60 |
| Moltres | Kiln Road | 1, heat-shimmer gauge | 60 |
| Raikou | Foghorn Walk | 1, lightning gauge | 60 |
| Entei | Kiln Road | 1, after Moltres | 60 |
| Suicune | Sedge Flats | 1, clear-water gauge | 60 |
| Regirock | Tidepool Cave | 2, sealed chamber | 60 |
| Regice | Coldrun Icehouse | 2, sealed chamber | 60 |
| Registeel | Wrackyard | 2, sealed chamber | 60 |
| Cresselia | Gull's Rest, full-moon night | 3 | 65 |
| Darkrai | Newmoon Islet | 3, after Cresselia | 65 |
| Latias | Victory Strait | 4 | 65 |
| Latios | Ferry Run | 4 | 65 |
| Manaphy | Farwater Shoals egg | 4 | hatches at Lv. 1 |

**Encounter rules:**
- Each encounter is one-time and stationary, not roaming.
- Each uses Rayquaza's retry pattern: KO, flee or whiteout clears after the next chapter beat, and nothing is lost for good.
- All of them can be obtained on one save.

**Levels** follow the postgame band in `GAME_DESIGN.md` (60–75), below the Brains' teams.

## 4. New maps

Most of the postgame reuses existing maps with new event states. New Group 75 IDs, an estimate:
- **Newmoon Islet:** a small outdoor map off Ferry Run.
- **Farwater Shoals:** the sea route (already reserved, slot 133).
- **The salvage rig:** one interior or outdoor deck.
- **Three Regi chambers:** small native interiors, or sealed rooms carved into existing caves where the layout allows.

That's about 4–6 maps. Claude composes them, and Sol wires them.

## 5. Phase 6 checklist additions (for Victor to confirm)

These add **8 pieces**, so Phase 6 goes from 20 to **28**:
1. Survey Log and the gauge clues (chapter 1 wiring)
2. Weather and beast trios (six encounters)
3. Sluice's last cell (three revisited dungeons and Vane's beat)
4. Regi chambers (three encounters)
5. Gull's Rest nightmares, Cresselia and Darkrai (with Newmoon Islet)
6. Farwater Shoals, Latias, Latios and Manaphy's egg
7. The salvage rig finale and the Finn tag battle
8. Iona's rematch and the survey's end

## 6. Questions for Victor

1. **Heatran out, Darkrai in** (recommended). Or would you rather drop a different one?
2. **Vane's role:** the humbled informant who helps (recommended), or no return at all?
3. **The finale tag battle with Finn** (recommended), or a solo final battle?
4. **Levels:** 60 for the trios and Regis, 65 for the rest (recommended). Or scale them by chapter?

**Decided (Victor, 2026-11-29):** yes to all four §6 recommendations.
1. Heatran out, Darkrai in.
2. Vane returns as the humbled informant.
3. The finale is a tag battle with Finn.
4. Levels are 60 for the trios and Regis, 65 for the rest.

The 8 added pieces take Phase 6 to **28**. Next: Neon's asset check after its reset, or Claude's own check if Victor prefers. Then Sol reserves the IDs and Claude composes the new maps.

## 7. Sol wiring plan and reservations

Victor approved the five chapters on 2026-11-29. Rowan or Marin fills the rival's role throughout, including the finale. The approved list has **13 Legendaries and two Mythicals**, including the existing Rayquaza encounter and the Manaphy egg. The level bands in §3 apply. Darkrai takes planning slot 249. The [live Pokédex](../AVAILABILITY.md) still has 154 entries.

### Map reservations

Group 75 currently ends at Ferry Run (132). Farwater Shoals keeps its existing reservation at 133. The engine assigns indices from a contiguous list, so register the reserved slots in index order and keep Farwater's access closed until chapter 4. Keep existing identifiers and warp slot order, and add new warps at the end of each existing map's list.

| Group 75 index | Header | Layout or access |
| ---: | --- | --- |
| 134 | `MAP_MERIDIAN_REGIROCK_CHAMBER` | Propose native `LAYOUT_DESERT_RUINS` (131), off Tidepool Cave. |
| 135 | `MAP_MERIDIAN_REGICE_CHAMBER` | Propose native `LAYOUT_ISLAND_CAVE` (280), off Coldrun Icehouse. |
| 136 | `MAP_MERIDIAN_REGISTEEL_CHAMBER` | Propose native `LAYOUT_ANCIENT_TOMB` (281), off Wrackyard. |
| 137 | `MAP_MERIDIAN_NEWMOON_ISLET` | New outdoor layout. Approach off Ferry Run after obtaining the Lunar Feather. |
| 138 | `MAP_MERIDIAN_SALVAGE_RIG` | New layout off Farwater Shoals. |

All three native layouts are 17×33 and use General + Cave. Give each chamber Meridian-only events and a reciprocal exit to its parent. Verify the native collision and fixed doorway against Claude's approach cells before wiring. Dimensions and new layout IDs for the islet and rig follow composition.

### Save and item reservations

| IDs | Purpose |
| --- | --- |
| Item 874 | `ITEM_MERIDIAN_SURVEY_LOG`, append to the item enum. |
| Item 875 | `ITEM_MERIDIAN_LUNAR_FEATHER`, append after the log. |
| Vars `0x40FA`–`0x40FD` | `VAR_MERIDIAN_POSTGAME_CHAPTER` (0 unopened, 1–5 active chapter, 6 survey complete), `VAR_MERIDIAN_POSTGAME_GAUGES` (eight readings), `VAR_MERIDIAN_POSTGAME_TRIED` and `VAR_MERIDIAN_POSTGAME_CAUGHT` (one bit per new stationary battle). |
| Flags `0x2AC`–`0x2B0` | Survey Log received, Vane briefing seen, Drowned Gauge Station cleared, Coldrun Icehouse cleared, Wrackyard cleared, in that order. |
| Flags `0x2B1`–`0x2B7` | Lunar Feather received, Manaphy egg received, rig reached and scene started, tag battle won, Iona rematch unlocked, Moltres sighting resolved, full-moon survey started, in that order. |
| Flags `0x2BF`–`0x2C6` | Farwater swimmers Ivo, Sela, Rill and Nelle defeated, then Max Ether, Pearl String, PP Up and Rare Candy collected, in that order. |
| Trainer IDs `1019`–`1022` | Farwater swimmers Ivo, Sela, Rill and Nelle, in that order. |
| Trainer IDs `1023`–`1028` | Rig crew Tam, Loa and Kell, Rusk and the chief, and Iona’s Hall rematch, in that order. |
| Flags `0x4CA`–`0x4CC`, `0x299`, `0x2BB`, `0x2D9` | Rig crew defeated, then the Max Elixir pickup, Iona’s temporary Hall defeat state, and the Ability Capsule pickup. |
| Existing `0x29B`–`0x29D` | Rayquaza's attempt, capture and visibility flags. Preserve their current meanings and IDs. |

Assign bits 0–12 in both encounter vars to Articuno, Zapdos, Moltres, Raikou, Entei, Suicune, Regirock, Regice, Registeel, Cresselia, Darkrai, Latias and Latios, in that order. Set the attempt bit before starting a battle so it survives a whiteout. Set the capture bit only for `B_OUTCOME_CAUGHT`. On each new chapter beat, clear uncaught attempt bits and rearm uncaught Rayquaza using its existing flags. Derive object visibility from the chapter, the local unlock and the attempt/capture state. Preserve captures and story clues. Provide a repeatable survey report after the finale to rearm late attempts. Encounters are optional for story advancement. Manaphy's gift uses its receipt flag and remains claimable whenever delivery fails.

The allocations use existing unused save fields. Chapter 0 and a clear receipt flag allow an older champion save to start the survey at Larch's lab. Keep story flags, badge flags, map IDs and existing warp slots stable. Before sign-off, check old saves at both ends of each changed seam, on changed event or gate cells, and on ordinary and pending Continue paths. Exercise capture, KO, flee, whiteout, subsequent retry and repeat Continue from earned checkpoints.

### Chapter wiring

1. **The survey.** Gate Larch's briefing on the Hall of Fame. Confirm delivery before advancing to chapter 1. The Survey Log displays the eight readings as the player records them. Reuse existing gauge interactions with postgame branches and keep their main-story behavior. Enable each Lv. 60 stationary encounter from its clue. Entei follows the Moltres sighting, which can resolve without a capture.
2. **Sluice's last cell.** Advance after the gauge report. Vane's briefing gives the routes to the remnant. Add postgame branches at the Drowned Gauge Station, Icehouse and Wrackyard, and open the three Regi chambers through their associated leads. Stage the new scenes without reusing campaign defeat flags or reopening the original transmitter.
3. **Nightmares on Gull's Rest.** Use the local story state for the full-moon survey. Propose letting the player wait at the survey scene so a fixed or absent RTC cannot strand the chapter. Resolve the Cresselia sighting and award the Lunar Feather even if Cresselia escaped. Gate entry to Newmoon Islet from Ferry Run, with a clear return. Resolve the nightmares through the scene after Darkrai, including a return path after whiteout.
4. **The restoration.** Gate both Farwater approaches on the restoration state. Add stationary Lv. 65 Latias on Victory Strait and Latios on Ferry Run. Offer Manaphy's gift on the shoals. Confirm a successful, fateful delivery before setting the receipt flag, and handle a full party without quietly sending an unmarked Egg to the PC.
5. **Finale.** Gate the rig on chapter 5. Use Mossdeep's `multi_2_vs_2` flow for Rusk and the crew chief, select the Rowan or Marin partner before picking Pokémon, and restore the player's full party on cancel, win and loss. Save the win before the Tower debrief. Iona's Hall option unlocks after that debrief, alongside the nine existing bouts. Keep the rig retryable after loss and the survey available afterward.

### Engine and asset check

The Ferry Run and Hall QA ELF from `ebfa1ab` links overworld images, palettes and frame tables for Rayquaza, Articuno, Zapdos, Moltres, Raikou, Entei, Suicune, Regirock, Regice, Registeel, Latias, Latios, Cresselia and Darkrai. Manaphy's overworld art is also linked. Use the pinned species object path, `OBJ_EVENT_GFX_SPECIES`, for Cresselia and Darkrai, and keep Rayquaza's existing object. Individual sprite placement, palette budget and animation on the chapter maps still need mGBA review.

The same ELF has Manaphy's custom Egg icon, sprite, palette and hatch animation. A disposable mGBA script on the preserved build exercised `giveegg` through `ScriptGiveEgg`, the full-party PC result and the Lv. 1 hatch scene. The Egg had to be explicitly marked fateful and kept the bit after hatching. The same fixture caught Lv. 65 Darkrai and verified explicit marking on the captured Pokémon. For the actual chapter, mark Darkrai's staged enemy Pokémon before battle so either party or PC delivery retains the bit. Give Manaphy with a free party slot and mark that slot before committing the gift.

The configured data flags both species as Mythical and Frontier-banned. Generation 9 obedience comes from the battle engine. The eighth badge grants full obedience regardless of the fateful bit, so neither species needs an obedience override. The pinned ability test logs passed 7/7 for Darkrai's Bad Dreams and 2/2 for Manaphy's Hydration. Bad Dreams includes damage to sleeping foes and Comatose, doubles targeting and simultaneous faints. Hydration includes rain and weather suppression.

The checked Pokémon art is complete. Chapter scripting still needs the fateful handlers, Survey Log item and display, Lunar Feather registration, the full-moon story state and Rowan/Marin partner setup. The engine has time-of-day support. A search of the pinned engine found no lunar-phase system. Test the staged moon event with fixed RTC as part of the chapter pass. Final gates, map-specific art, battle retry, edge and warp traversal, both rival partner paths and old-save coverage are implementation checks.

**Claude review of §7 (2026-11-29): approved.**
- **Map IDs.** The reservations at 134–138 are approved, as is the order. The three Regi chambers reuse the native chamber layouts as proposed. I check each chamber's doorway against its parent cave when I place the approach cells.
- **Save data.** The flags, vars and the rule for re-arming an encounter are approved. Setting the attempt bit before battle, so it survives a whiteout, is the right call.
- **Full moon.** The full moon is a staged story event, not a lunar phase, with a wait option for a player whose clock is missing or wrong. Approved.
- **Next.** I compose Newmoon Islet (137), the salvage rig (138) and Farwater Shoals (133), then hand Sol the dimensions and approach cells. Sol builds no chapter before that.

## 8. Layout handoff: Farwater Shoals, Newmoon Islet and the salvage rig (Claude, 2026-11-29)

All three `map.bin` files are installed, with sea borders (`7011` ×4). **Sol registers the three layouts** (dimensions and tilesets below) and wires the connections. Composers: `.local/qa/claude-farwater/` (`farwater.py`, `newmoon.py`, `rig.py`, `crownfix.py`, seam previews `seam.py`). I walk and score all three on Sol's build.

| Map (index) | Layout dir | Size | Tilesets | `map.bin` |
| --- | --- | --- | --- | --- |
| Farwater Shoals (133) | `MeridianRoute17FarwaterShoals` | 32 × 64 | General + BattleFrontierOutsideEast | `b9302249…` |
| Newmoon Islet (137) | `MeridianNewmoonIslet` | 40 × 36 | General + Pacifidlog | `ebf80789…` |
| Salvage rig (138) | `MeridianSalvageRig` | 32 × 34 | General + Facility | `2653b47b…` |

### Connections

- **Farwater** is the east mirror of Ferry Run. It runs south along the island's east coast.
  - FW **left ↔ Crown Landing** at **−41**: Crown's east-edge sea, rows 41–44, meets FW rows 0–3. From Crown's side it's **right, +41**.
  - FW **left ↔ Gull's Rest Heights** at **+4**: Heights rows 0–47 meet FW rows 4–51. From Heights' side it's **right, −4**.
  - The island crossing is **Heights row 47** (the sea lane under the seawall, reached from the Harbor quay steps), which meets **FW row 51**.
  - FW **down ↔ rig** at **0**, and **rig up ↔ FW** at **0**.
- **Newmoon** sits under Ferry Run's south mouth.
  - **FR down ↔ Newmoon** at **−22**, and **Newmoon up ↔ FR** at **+22**.
  - FR's channel (x 10–16, row 55) meets Newmoon x 32–38, row 0. Both maps use Pacifidlog, so no seam band is needed.
- **Secondary tilesets at the seams:**
  - Farwater uses Heights' secondary, so the Heights seam draws correctly.
  - Farwater is all primary tiles, so Crown draws it correctly.
  - The rig's rows 0–8 are primary-only sea, so Farwater draws them correctly.

### Crown Landing seam fix (Crown `map.bin` `51cc2a9c…` → `8c7810b6…`)

Farwater draws Crown with its own secondary, so Crown's east band (x 51–59, rows 34–44) must be primary-only.
- The promenade path now ends at x 50. Rows 38–39, x 51–57, are grass at elevation 3.
- The two-tile Lilycove statue at (54, 37–38) is gone.
- Walkability: (54, 38) is newly walkable, and nothing else changed. No event, warp or trigger moved.
- **Sol:** re-run Iona's return scene (triggers at x 52–54, rows 39–40) once in passing.

### Farwater Shoals: cells

- **Landmarks:** the rock shore under the island's east cliff, with beach coves at x 1–3, rows 22–24 and x 1–2, rows 38–41. Sandbars at (10–15, 10–15), (22–28, 20–25), (9–13, 28–32) and (21–28, 42–46). Rock islets at NE (24–28, 8–12) and E (27–30, 31–37, with a beach spit at 24–26, 33–36). The open lane is x 5–20.
- **Restored shoals:** Manaphy's sandbar at (8–21, 52–59), with a low rock at (14–16, 54–55). Suggested egg-giver spot: (11, 55), facing right.
- **Item spots (suggested):** (12, 12), (1, 23), (1, 39), (25, 44).
- **Trainers:** 4–6 swimmers in the lane with crossing sight lines. Keep them off the sandbars, and keep the coves free.
- **Gate (chapter 4):** close both approaches until the restoration state. From Crown, block FW rows 0–3 near x 0–2, or Crown's sea at x 56–59, rows 41–44. Crown's south-east sea is reachable before the Hall of Fame through Hush Trench, so this gate must hold from the main story onward. From the island, block the crossing at FW (0–2, 51–52) or at Heights (50–55, 47). Run the pre-unlock bypass check on both.

### Newmoon Islet: cells

- **Route:** come out of the mist channel (x 32–38, rows 0–6) into open sea. Surf round the islet to the **south landing pier** (x 14–19, rows 30–33). Its walkable cells are x 15–18, and the player steps up from row 34. Take the **steps** at (16–17, 28–29) up through the cliff. A winding path through dense woods leads up to the **clearing** (x 12–21, rows 10–15).
- **Darkrai:** in the clearing, at about (16, 12), facing down. Flowers mark the clearing's rim.
- **Item:** the west pocket at (7–9, 20–21) is a good spot for one item.
- **Gate (Lunar Feather, flag 0x2B1):** a mist turn-back on Ferry Run's channel, row 54, x 9–16, before the seam. Suggest fog weather on Newmoon.
- **Return:** surf back north. Whiteout and Continue must not strand the player on the islet. Use the chapter's escape path.

### Salvage rig: cells

- **Boarding:** surf in from Farwater, past the north rim and round either side to the **landing pier** (x 13–18, rows 26–29). Its walkable cells are x 14–17, and the player steps up from row 30. The **hull stairs** at (15–16, 23–25) lead to the deck.
- **Lower deck:** rows 19–21, with side walkways at x 7–8 and x 23–24, rows 10–21. The **platform stairs** at (15–16, 17–18) lead up to the **upper platform** (x 10–21, rows 10–15).
- **Platform props:** Rusk's transmitter console at (15–16, 10), the derrick at (11–12, 10–13), the stacks at (19–20, 10–14) and crates.
- **Rusk and the crew chief:** suggested at about (15, 12) and (17, 12), facing down. The tag-battle scene plays on rows 13–15.
- **Crew trainers (suggested):** (7, 15) on the west walkway, (24, 14) on the east walkway and (10, 20) on the lower deck.
- **Sealed cabin door** at (11–13, 17–18) is blocked. Overcast weather fits.

## 9. Regi chamber doorways (Claude, 2026-11-29)

The sealed state is installed in each parent layout. When a lead opens, Sol's map script swaps in the open metatiles with `setmetatile`, both on transition and right after the clearing scene. In the open state, the door cell is the only passable cell. Each parent gets one warp appended at the end of its list, which leads to the chamber's native entrance warp 0 at (8, 29). The chamber's warp 0 returns to that parent warp. Skip the native braille wall: open each chamber's inner door (7–9, 19–20) to its `SealedChamberEntrance` tiles on load.

| Parent (layout SHA-256) | Door cells | Sealed | Open | Warp cell | Approach |
| --- | --- | --- | --- | --- | --- |
| Tide Caves → Regirock (`ab9b52f5…`) | (14–16, 5–6) | `0x229` ×3 over `0x235` ×3, native braille wall | `0x22A 0x22B 0x22C` over `0x232 0x233 0x234`, all impassable except `0x233` | (15, 6), `MB_NON_ANIMATED_DOOR` | (15, 7), step up |
| Coldrun Icehouse → Regice (`2248fe61…`) | (11, 3) | `0x37D` ice rock, impassable | `0x38B` ice ladder, passable | (11, 3), `MB_LADDER` | (11, 4), step up |
| Wrackyard → Registeel (`a7a6431d…`) | boulder (21–25, 5–7), widened from four columns to five | solid boulder: row 7 is `0x478 0x479 0x479 0x479 0x47A` | (22–24, 6) becomes `0x47B 0x464 0x47D`, and (23, 7) becomes `0x0A7`, the native Regi tomb cave mouth. Only (23, 7) is passable | (23, 7), `MB_NON_ANIMATED_DOOR` | (23, 8), step up |

No existing event sits on these cells. The Wrackyard boulder's new fifth column, (25, 5–7), was open lawn. The lawn stays reachable from row 8. Renders are in `.local/qa/claude-regi/doors.png` and `ice-door.png`.

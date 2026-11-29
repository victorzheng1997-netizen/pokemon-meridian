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

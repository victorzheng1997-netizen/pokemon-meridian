# World and story expansion plan

Victor approved this plan on 2026-11-19 after Claude and Sol each reviewed the Badge 8 build (`bb03a0d`). It raises Meridian's routes, towns, Gyms, dungeons, and wild habitats to Emerald's density. It doesn't change the coastline, the Gym order, or the sixteen-settlement plan. [World map north star](REGION_PLAN.md#world-map-north-star) · [Working agreement](../AGENTS.md#working-agreement-between-claude-and-sol)

## Why

The comparison figures come from pokeemerald's map data in `.local/engine/data/maps`.

| Area | Meridian at `bb03a0d` | Emerald reference |
| --- | --- | --- |
| Route trainers | 0–2 per route. Kiln Road and Dry Dock have none. | 4–9 on early routes and 10–17 mid-game (Route 110 has 14, Route 119 has 17) |
| Route size | About 33–48 × 23–30 tiles | 40 × 80 to 40 × 140, or 100–140 × 20 |
| Gym trainers | One junior per Gym | 3–8. Mossdeep Gym has 12. |
| Town population | 1–4 objects and 2–5 warps | Slateport has 35 objects and 11 warps, Lilycove 22 and 14, Rustboro 16 and 12 |
| Building dungeons | None | Weather Institute, Oceanic Museum, Space Center, Magma and Aqua Hideouts, Mt. Pyre, Abandoned Ship |
| Wild methods | Land tables only, 5–8 species each. Sedge Flats and Kiln Road share five species. | Land, Surf, and three rods |
| Total trainers | 33, including eight leaders and the rival | Over 300 |

The 124 wild wins in the [continuous Badge 4–8 run](BADGE_LEVEL_CURVE_ARCHIVE.md#continuous-badge-48-playthrough) come mostly from the thin trainer budget. The story's antagonist, Marlow Vane, appears in only two lines, and Sluice has no trainers.

## Decisions

1. **Bring back the five shortcut concepts as optional side routes.** Each side route opens in its stretch with trainers, encounters, and a clear return to the main road. The main journey stays the only required path. Add each one to the [peninsula map](maps/meridian-region-plan.svg) in the slice that builds it. [Side routes](REGION_PLAN.md#side-routes)
2. **Party-wide Exp. Share is on by default and optional.** Use the engine's Gen 6+ Exp. Share key item (`I_EXP_SHARE_ITEM`, `I_EXP_SHARE_FLAG`). The Options menu row bound to the same flag lets the player switch it on or off without the item. **Victor, 2026-12-01:** new games start with it on, as in Gen 6–9, and saves made before the change keep their setting. Tune Gyms with the share on, and confirm that with it off, every Leader is still beatable after the fair-player preparation. Off is the harder mode. Both modes stay in the piece 16 matrix. This is official Generation 6–9 behavior, not a deviation.
3. **Start with the pilot stretch:** Kiln Road → Clayturn Town → Bellmouth City hub → Sluice field office → Foghorn Walk.
4. **Story dialogue: Sol drafts and Claude edits.** Victor chose Sol's draft in a blind test of the field-office scene on 2026-11-19. He found both drafts robotic and procedural. Write the story dialogue for feeling first, with a distinct voice for each character, before cutting it to fit the text boxes. [Dialogue voice](#dialogue-voice)

## Ownership

| Claude: design and placement | Sol: gameplay and systems |
| --- | --- |
| Route, town, hub, and dungeon layouts and borders | Map registration, warps, connections, and event coordinates |
| Buildings, interiors, landscaping, and environmental detail | Trainer IDs, the Sluice Worker class, legal Gen 9 teams, and AI flags |
| Trainer positions and sight lines, NPC and item placement | Encounter tables, rods, Surf, and day and night |
| Dungeon floor plans and puzzle layouts | Scripts, flags, story events, and older-save compatibility |
| `MAP_AUDIT.md` scores and the review gate | Level-curve modeling, the validator, the availability report, and mGBA playthroughs |

Story dialogue follows the blind-test result. Sol integrates the text into `scripts.pory` either way. A layout change that moves an event, warp, seam, or doorway still needs both sides' coordinates sent to Sol.

## Step 0: blocking work

- **Claude:** Finish the 8/10 gate. Tidepool Cave is at 7. Bellmouth City, Bellmouth Gym, Foghorn Walk, Wrackford Port, Dry Dock, Wrackford Gym, Kiln Road, and the clinics and small interiors have no score yet. [Roadmap gate](ROADMAP.md#badges-58-and-the-league-approach)
- **Sol:** Only 35 trainer IDs remain (888–922, flags `0x8FD–0x91F`), and `0x920` starts the daily reset range. Design and audit a save-safe allocation for about 120 more trainers before the pilot needs them. Also add the Sluice Worker trainer class and the Exp. Share item and Options row. Enable and test day and night encounters, and choose milestones for the rods.

## Targets

| Content | Target |
| --- | --- |
| Early routes (Route 1, Route 2, Tidetop Trail) | 3–5 trainers, about 40 × 50 |
| Mid and late routes | 5–8 trainers, about 40 × 60–80 or 80 × 20, with one or two fights on the main path per stretch |
| Gyms 1–2 · 3–5 · 6–8 | 2–3 · 3–4 · 4–5 junior trainers |
| Building dungeons | 4–8 trainers each |
| Through-towns | 6–10 residents and 3–5 doors |
| Hub cities | 15–25 residents and 8–12 doors, about 60 × 45 or 80 × 40 |

**Engine limits (from Sol).** A map holds 64 object templates and 16 active objects, counting the player. Spread crowds across streets and interiors. The padded size limit is `(width + 15) × (height + 14) ≤ 10,240`. Group 75 can append maps through index 127. Inserting a route rewrites both neighbors' reciprocal seams and needs older-save checks on both approaches. [Map limits](../.local/engine/include/fieldmap.h)

## Hub cities

| City | Stretch | Model | Destinations |
| --- | --- | --- | --- |
| **Bellmouth City** | Badge 4 | Slateport and Lilycove harbors | Department store, Name Rater, maritime museum, ferry office, shipping office, Sluice field office, houses |
| **Copperhold City** | Badge 6 | Rustboro and Mauville industry | Hill tram, bike shop, move tutor, trainer school, Sluice relay headquarters, houses |
| **Crown Landing** | Before the League | Ever Grande and Lilycove | Chart house, ferry quays, late market, Move Reminder and Move Deleter, battle facility preview |

Put Day Care at a nearby through-town. Keep the full battle facility on Gull's Rest Island. Residents give directions, offer trades, share rumors, and change their lines after story events.

## Story dungeons

Sluice crews are the trainers in each one. Every dungeon keeps the flag that older saves already use for its story beat.

| Dungeon | Stretch | Beat |
| --- | --- | --- |
| Reedbud Pump House | Badge 2 | A small first look at Sluice crews beside the Sluice Works drum |
| Sluice field office, Bellmouth City | Badge 4 | Two floors and a records vault. Vane appears for the first time. Pell's berth lead remains the completion flag. |
| Salvage barge, Wrackford Dry Dock | Badge 5 | An Abandoned Ship-style interior with the first hush device. Dry Dock's report remains the flag. |
| Copperhold relay headquarters | Badge 6 | Rusk battle and an indoor relay puzzle, separate from the tram repair |
| Signal Tower, three floors | Badge 7 | Climb the tower during the storm to the receiver reset and Pell's survey |
| Drowned Gauge Station | Hush Trench | Final Vane battle and transmitter shutdown |

## Wild habitats

- Give each area its own table and one rare signature slot.
- Add the Old Rod, Good Rod, and Super Rod, along with Surf and day and night encounter tables. Reach Tidepool Cave's planned side rooms on foot.
- Keep Surf for water travel. Leave Cut, Rock Smash, and similar field-move obstacles out of Meridian.
- Place Psychic, Ghost, and Dragon families from the [roster plan](POKEDEX_ROSTER_PLAN.md) before the Elite Four (Ghost, Steel, Dragon, Fairy). Candidates include Ralts, Gastly, Duskull, Shuppet, Litwick, Dratini, and Bagon.
- Regenerate the [availability report](AVAILABILITY.md) with each slice.

## Order of work

Each stretch is one slice: build, commit, review to 8/10, then start the next. The [settlement acceptance checks](SETTLEMENT_IMPLEMENTATION_PLAN.md#acceptance-for-each-settlement) apply to every slice.

1. **Pilot, Badge 4:** a longer Kiln Road with 5 trainers, Clayturn Town, the Bellmouth City hub, the field office, Bellmouth Gym juniors, and a longer Foghorn Walk with 5 trainers. Sol re-runs the level curve and replays Orrin and Renn.
2. **Badges 1–3:** longer early routes, Gym juniors, Lantern Town, Reedcross Village, the Reedbud Pump House, Lantern Tunnel, Reedwater Loop, Old Quarry Road, and the first rods.
3. **Badges 5–6:** Fogwatch Village, the salvage barge, Wrackford Gym juniors, a longer Wrackyard, the Copperhold City hub, and the relay headquarters.
4. **Badges 7–8:** Windbreak Village, the three-floor Signal Tower, Moor Road, Cloudstep Path, and the Coldrun Gym juniors.
5. **League approach:** Crown Landing, Coldrun Pass, Hush Trench, Drowned Gauge Station, Victory Strait, Victory Road, and the League. Farwater Shoals and Gull's Rest Island come after the Hall of Fame.

## Level curve

Sol's read-only estimate: 6 trainers per route and 4 per Gym raise a rotating pair from Lv. 32–33 to about Lv. 37–38 at Petra, and a trio to Lv. 34–35, assuming all fights and eight wild wins per stretch. Keep leader teams for the first retest. If Piloswine and Walrein still force long detours, tune the matchup and the resources available before the Gym, not the stats. Walrein's legal evolution floor is Lv. 44. [Mechanics standards](../AGENTS.md#mandatory-pokémon-mechanics-and-battle-accuracy-standards)

## Dialogue voice

House rules like "short exchanges" and the evidence-trail plot pushed both drafts toward clipped, procedural lines. Generation 3 dialogue is short too, but it has exclamations, trailing ellipses, jokes, odd residents, and villains who enjoy the stage.

- **Write for feeling first, then fit the box.** A line can run over two text boxes when the emotion needs room.
- **Give each speaker a voice.** Vane is warm, persuasive, and theatrical, a man who believes he saves lives. Rusk is gruff and protective of his crews. Pell talks fast and is afraid of getting caught. Finn is competitive and eager to prove a point, and uses they/them.
- **Show reactions.** People interrupt, hesitate, laugh, and get angry. Pokémon cry out and react. Ordinary residents can be strange, funny, or unrelated to the plot.
- **Keep the facts.** Clues, directions, flags, and names stay correct. Feeling is added around them, never in place of them.

## Additional improvements

- Trainer rematches, double battles with paired trainers, and in-game trades.
- Visible and hidden items along the longer routes.
- A bike from Copperhold City's shop.
- Finn battles at Bellmouth City, Copperline, and Crown Landing.
- An unguided first-time playtest of the opening.
- Original portraits and title art.

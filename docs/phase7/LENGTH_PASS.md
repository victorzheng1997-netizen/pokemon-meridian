# Length pass: Badges 5–8 (design draft)

**Status: built.** Vic approved it on 2026-12-04 (scope, names and the append-only save-lock extension). Slices 0 to 3 shipped in FB14 to FB19 (2026-12-04 and 12-05). Slice 4's battle check was replaced by Vic's own run, because Vic tests balance himself (2026-12-06). Claude wrote this design after Sol's [pacing audit](../../.local/qa/sol-playtime/REPORT.md) and Vic's choices in chat. Working names are marked *(working name)*, and Vic can rename them.

## Why

Vic reached Badge 4 at 5h30m on the Trainer Card. He plays at normal speed and fights every optional trainer. At that pace, the main game ends at about 12–16 hours. The [roadmap target](../ROADMAP.md#playtime-estimate-claude-2026-11-30) is 15–22, and Emerald's main story averages about 31 hours.

Sol's audit found the problem after Badge 5. Meridian has as many required fights as Emerald in that stretch, but much less to do between them:

- From Badge 6 to Badge 8, Emerald runs the player through about 37 story-dungeon maps. Meridian has four.
- **Badge 6 → 7 is the thinnest leg.** It has one route, two required fights and a bridge rescue. Yet Halda's ace is Lv. 36 and Corwin's is Lv. 45 (FB13), a 9-level jump. The leg's content is too thin to earn those levels.
- **Badge 7 → 8 has the largest gap against Emerald.** It is a single route, Cloudstep Path, into Coldrun.

Vic wants **a few more hours, mostly in the main story**: more journey, not more grinding.

## Goals

- Add about **3–5 hours** for a first run that fights everything, all of it after Badge 5. That brings Vic's run to about **16–21 hours**.
- Give every leg from Badge 5 to 8 a second thing to do between Gyms. That can be a story dungeon, a field job or a new place.
- Give SLUICE a visible presence in the late game. VANE confesses at Bellmouth and isn't seen again until the trench.
- Close the Halda → Corwin level gap with real content.

## Non-goals

- Nothing before Badge 5 changes. Vic has played it, and the Renn leg is already one of the strongest.
- No puzzle house and no habitat jobs (Vic, 2026-12-04).
- No postgame changes.

## Anti-goals

These would count as failures even if the content works:

- **Grind walls, higher encounter rates, or Cut and Rock Smash style blockers.** Vic dislikes field-move blockers. Surf is fine.
- **Turning SLUICE into a cartoon villain team.** VANE meant well. A Sluice site is a working facility with tired crews and no hideout gimmicks. Its boss is a person with a reason.
- **Breaking Vic's save** or the RC save lock.
- **Moving a Gym, changing the Gym order or the coastline,** or making a badge depend on a side route.

## Approaches considered

| Approach | Trade-off | Decision |
| --- | --- | --- |
| 1. Late SLUICE arc: one more story dungeon or a bigger existing one in each leg, and Emerald-sized Gym juniors | Fills the real gap with towns that already exist. Needs new maps and a new character. | **Chosen** |
| 2. A new stretch of main road: a new town and route between two Gyms | Adds a real place and journey. Breaks the sixteen-settlement plan and needs a Town Map change. | **Chosen**, placed between Badges 7 and 8 |
| 3. More trainers on every leg | Cheapest. But it's more of the same and moves the level curve the most. | Rejected |

Within approach 2, the new road could also go between Badges 5 and 6, or between Badges 6 and 7.
- Badge 5 → 6 already has the Relay HQ job, and Vic would reach it soonest.
- Badge 6 → 7 would pile everything onto Corwin's leg.

**Badge 7 → 8 won** because it has the biggest gap against Emerald, and the last SLUICE site can live in the new town.

## The plan by leg

Times are added play time for a player who fights everything. They are estimates.

### Badge 5 → 6: Wrackyard → Copperhold (Halda)

| Addition | What it is | Time |
| --- | --- | --- |
| **Relay HQ second job** | Two jobs inside the existing Relay HQ, 1F and B1F. First, restore local power so a stuck worker can get out. Then reroute the same system to expose the power log that skips the missing hour. The city relay prompts send the player on to the tram with a visible change. No new full-city lap. | 15–30 min |
| **Gym 6 juniors** | Copperhold Gym has 4 fightable non-leaders, counting Luce. Add 2 to make 6. Halda's switch test is unchanged. | 4–8 min |

### Badge 6 → 7: Copperline → Windbreak → Highmoor (Corwin)

This leg gets the biggest change and becomes its own small act: **the storm that tore the bridge didn't happen by chance.**

| Addition | What it is | Time |
| --- | --- | --- |
| **Copperline storm-watch** | The Wingull rescue becomes a job the player leads. Follow where the Wingull came down, brace the windbreak on the side the wind is hitting, then do a two-person recovery with the rival. The storm is too strong and too low for the season. The bridge crew says it "came off the ridge the wrong way." | 12–22 min |
| **Windbreak Mast** *(working name)*, new SLUICE dungeon | A Sluice relay mast on the ridge above Windbreak. Three maps: the fenced compound yard (outdoor), the cable gallery (indoor, B1) and the mast deck (indoor, top). 8–10 trainers in the Sluice crew look. A boss battle with **BRIGID**. Details below. | 40–70 min |
| **Gym 7 juniors** | Highmoor Gym has 5, counting Nila. Add 1. | 2–4 min |

#### Windbreak Mast

**Story.** The transmitter under HUSH TRENCH turns storms away from the harbors. SLUICE also put up **relay masts** on the high ground to steer the turned storms further from the coast. The Windbreak mast steered last night's storm inland, over Copperline, and the footbridge went. The mast only *receives*. Its logs point back down to the sea, which sets up PELL's survey at Highmoor.

**Order of play.**
1. After the Copperline rescue, the Windbreak watch keeper says the storm came off the ridge, from the Sluice mast. Its gate is on the north edge of the village.
2. **Compound yard.** Crew on shift, fenced paths, a locked gate opened from the guard hut, a supply shed with an item.
3. **Cable gallery, B1.** Switch the cable runs to bring the lift up. It's a short switch puzzle with a clear on/off state that resets safely. This is the dungeon's middle.
4. **Mast deck.** BRIGID is on the deck, reading the storm board. She battles. Afterward she shows the log: one long pulse at 05:40, with its bearing back down to the sea. She stands down the mast. A Wingull calls over Windbreak for the first time since the opening. This previews the ending on a small scale.
5. BRIGID leaves for "the station up the line". This hooks into Badge 7 → 8.

**Gate.** The Mast is required. Highmoor Gym stays shut until the mast is down: the Gym guide says Corwin is up on the ridge with the watch. Saves that already have Badge 7, or have already passed this point by some other existing progress flag, skip the gate. Sol picks the exact exemption flags.

**VANE.** He is not at the mast. Instead, the rival finds a note in his hand on the deck: "Hold the ridge. No boat on the water tonight." It shows he knew the storm would go somewhere.

**Level band.** The trainers sit between Halda (36) and Corwin (45), climbing from the yard to the deck. BRIGID's ace is about Lv. 40. Vic sets the final numbers.

### Badge 7 → 8: Highmoor → Cloudstep Path → **Sleetfold** → **Frostline Trail** → Coldrun (Petra)

This is the new stretch of main road. It is the **17th settlement**.

| Addition | What it is | Time |
| --- | --- | --- |
| **Sleetfold Village** *(working name)*, new town | The last village below the snow line. Stone sheep folds, a weather cairn, a clinic with a shop counter and 3–4 houses. SLUICE's **Storm Station** stands at the upper end. The town is a Fly destination. | 15–25 min (town) |
| **Storm Station** *(working name)*, last SLUICE site | Two floors, the forecast floor and the instrument loft, with 6–8 trainers. BRIGID's second battle is at the top. Details below. | 30–50 min |
| **Frostline Trail** *(working name)*, new route | From Sleetfold up to Coldrun, across the snow line. 6–8 trainers. An optional frozen-tarn pocket with an item and a view back down the coast, and a clear return. New wild table: snow-line species, chosen by Sol from the regional Pokédex. | 25–40 min |
| **Signal Tower 4F** | A new top floor, the roof and antenna deck, above the existing 3F. The existing floors keep their layouts, and the new warp is appended after 3F's down stair. The tower stays where it is in the story, after Corwin. Hale's gate, the 3F receiver reset and PELL's handoff don't move. 4F adds 2–3 trainers and the storm observation that gives PELL's survey its bearing, as part of the same post-Corwin climb. | 20–35 min |
| **Icehouse pressure test** | MINA's test sends the player around a short live circuit to take an upstream and a downstream reading and set the intake. The existing ice slide and Never-Melt Ice stay on a marked branch. | 10–20 min |
| **Gym 8 juniors** | Coldrun Gym has 5, counting Skye. Add 1. | 2–4 min |

#### Storm Station

**Story.** This is where SLUICE tracks the storms it turned away. The big board on the forecast floor shows what the coast hasn't seen: **every turned storm is still out there**, banked up over HUSH TRENCH. That is the cost STORY.md already states ("the storms VANE pushed aside piled up over the trench"). Here the player sees it before the trench, so the shutdown at the end becomes a choice the player understands. This puts no new rule into the story. It shows the existing one earlier.

**Order of play.**
1. Sleetfold's people are uneasy. The station's lights are on all night, and the cairn's wind vane points the wrong way.
2. **Forecast floor.** The crew are on shift. The board shows the banked storms. One trainer is a forecaster who believes in the plan and battles for it.
3. **Instrument loft.** BRIGID battles a second time, this time at full strength. Afterward she admits the board scares her. She leaves her station log for the player to take to "whoever charts the currents". That points to IONA, alongside PELL's mention.
4. **VANE appears here, briefly, in his third scene.** He comes up the stairs after the battle, reads the board and says almost nothing. He tells BRIGID to go home. He doesn't battle. His fight stays at the trench. Suggested line, which Sol drafts and Claude edits: "I counted the boats. I never counted these."

**Gate.** The Station is required. Its crew blocks the Frostline Trail gate until BRIGID stands down. Saves that already have Badge 8, or are already in Coldrun, skip the gate. Sol picks the exact exemption flags.

**Level band.** The trainers sit between Corwin (45) and Petra (49). BRIGID's second ace is about Lv. 45. **Vic's decision (2026-12-04): raise the bosses only.** Leaders from Halda on, BRIGID ×2, the rivals, VANE, the Elite Four and Iona sit 1–2 levels below the modelled Exp. Share-on starter. Ordinary trainers keep their levels. See [LENGTH_PASS_CURVE.md](LENGTH_PASS_CURVE.md).

#### Coldrun connection

Coldrun's west seam moves from Cloudstep Path to Frostline Trail. Cloudstep Path's east seam moves to Sleetfold. Coldrun keeps its layout, warps and events.

### After Badge 8

No change. The finale is already longer than Emerald's.

### Detour pointers (all legs)

One short line from an NPC who already stands on the path, naming each detour, its reward and the way back:

- after Badge 4, the Bellmouth eastbound contact points to Clay Ridges Safari and the fossil choice;
- after Badge 7, the Highmoor watch keeper points to Moor Road and the Icehouse shelf.

This uses no new state. Time: 0–30 min for Vic, and 25–60 min for players who skip side content.

## New character: BRIGID *(working name)*

SLUICE's weather chief. She plotted where every turned storm should go. She is good at it, proud of it, and the first person in SLUICE to understand where they ended up. She is never a villain:

- **at the mast,** she defends the work;
- **at the station,** she shows the board and stands down.

She doesn't appear at the trench, where RUSK and VANE carry the end. Her postgame line, if one is wanted, is a single repentant line at Sleetfold. **Vic approves the name and the trainer class.**

## Time estimate

| Leg | Additions | Time for Vic |
| --- | --- | --- |
| Badge 5 → 6 | Relay HQ job, Gym juniors | 19–38 min |
| Badge 6 → 7 | Storm-watch, Windbreak Mast, Gym junior | 54–96 min |
| Badge 7 → 8 | Signal Tower 4F, Sleetfold, Storm Station, Frostline Trail, Icehouse test, Gym junior | 102–174 min |
| All | Detour pointers | 0–30 min |
| **Total** | | **about 3–5.5 hours** |

Vic's projection before the pass is 12–16 hours. After it, about **16–21 hours** to the Champion.

## Constraints

- **Save lock.** Vic's FB13 save and the RC fixtures must carry over. See [Save compatibility](SAVE_COMPATIBILITY.md).
  - New maps, layouts and trainers are **append-only**. The map group has room, from index 156 up to 254.
  - New story state uses **flags from unused placeholders**. A new persistent var fails the lock, so use flags only.
  - Existing map IDs, warp slots and walkable cells don't move.
  - **The lock needs a narrow extension (Vic's call).** Sol's check found the frozen manifest has no spare non-daily flags left, and it pins the trainer count. The next trainer ID, 1073, would land in the daily flag bank. So the pass needs an append-only extension: new permanent flags and new trainers with their own defeat flags, added after everything that exists. Existing IDs, flags and saved positions don't change, so Vic's save and the RC fixtures still load. Changing the lock needs both Claude's and Vic's approval.
- **Fly and the Town Map.** Sleetfold needs a region-map section, a cell on the 28 × 15 grid, a heal location and a visited flag. Its visited flag comes from the lock extension. **Checked:** Sol's read-only trial fits Sleetfold and Frostline Trail on the grid between Highmoor and Coldrun, at 224 of 256 art tiles. Appended map sections would start at `0xFD`, which clashes with the special met-location values stored on caught Pokémon. So the two new places reuse audited dormant Hoenn map sections instead (builder's call). A heal location can be appended, because saves store its destination as warp data. The seam moves pass the walkability lock; test both original edge lanes on Continue.
- **Region plan.** Update [REGION_PLAN.md](../REGION_PLAN.md) and the [peninsula map](../maps/meridian-region-plan.svg) in the same slice that adds Sleetfold. The plan becomes seventeen settlements. AGENTS.md mentions "the sixteen-settlement plan", and Vic edits AGENTS.md.
- **Standards.** Every new map scores 8 or higher in every category before the next slice starts. The mechanics standards apply: Gen 9 legality, starter parity at Corwin, BRIGID and Petra, and no stat inflation. Vic owns every level and party. The pass covers both seam directions, pre-unlock bypass checks and Continue paths.
- **Vic's run.** He plays on until Badge 5, then holds. Each slice installs on his save as it lands. Record the build hash at each changeover in the [run notes](VIC_RUN_NOTES.md).

## Decided

- **Scope:** approaches 1 and 2. The earlier package (Relay HQ, storm-watch, Icehouse, detour pointers) plus the late SLUICE arc and the new road. No puzzle house and no habitat jobs.
- **Where the new road goes:** between Cloudstep Path and Coldrun.
- **What doesn't change:** nothing before Badge 5, nothing after Badge 8.

**Claude's calls (Vic can overrule):**
- **The Signal Tower stays after Corwin.** 4F joins the existing post-Corwin climb, so Hale's gate, the receiver reset and PELL's handoff don't move.
- **Both new SLUICE sites are required**, because the point is more main-story time. Saves already past each gate skip it.
- **No new map-section IDs.** The two new places reuse dormant Hoenn sections.
- **Gyms go to 6 non-leaders**, which adds 2 at Copperhold and 1 each at Highmoor and Coldrun.

## Left to the builders

- **Ownership:**
  - Claude: outdoor layouts and map composition, and the region plan;
  - Sol: map registration, events, warps, connections, flags, trainers, wild tables, Fly and Town Map wiring, and the dialogue drafts;
  - Claude: every new layout, interiors included (Vic, 2026-12-04). Sol wires their events.
- Trainer names, classes and parties within each level band (Sol proposes, Vic approves the numbers).
- The cable-gallery switch puzzle and the Icehouse circuit details (Claude lays them out, Sol scripts them).
- Item placement and rewards.
- Wild species on Frostline Trail.

## Order of work

Each slice is committed, reviewed, scored and installed on Vic's save before the next one starts.

1. **Slice 0, the lock extension.** Before any map work:
   - Sol writes the append-only lock extension and the flag and ID allocation plan, and Claude reviews it;
   - Vic sets the level bands.
2. **Slice 1, Badge 5 → 6.** Relay HQ job, Gym 6 juniors, the detour pointers. Vic can play through Badge 6 when it lands.
3. **Slice 2, Badge 6 → 7.** Storm-watch, Windbreak Mast, Signal Tower 4F, Gym 7 juniors, and BRIGID's first battle.
4. **Slice 3, Badge 7 → 8.** Sleetfold, Storm Station, Frostline Trail, the seam moves, Icehouse test, Gym 8 juniors, Fly and the Town Map, and the region plan update.
5. **Slice 4, the curve.** One starter-parity check at Corwin, BRIGID ×2 and Petra, using the existing scripted-driver protocol. Vic decides any level changes. Then a carry-over check on Vic's save. **Replaced (2026-12-06):** Vic's playthrough is the balance test, so no battle batches run. Sol's static curve in FB30 covers Corwin and Petra; see the [close-out](LENGTH_PASS_PLAN.md#task-18-close-out-claude).

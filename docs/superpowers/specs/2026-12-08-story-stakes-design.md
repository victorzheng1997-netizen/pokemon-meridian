# The storm wall: giving the Sluice story stakes

Vic, 2026-12-08, near the end of his first full run: "right now i feel like im just walking town to town, looking at gauges, recording notes. my eyes kinda glaze over and only half paid attention. I think the story is the weakest part of the game right now." Earlier: "the storyline has no stakes." He chose this direction ("ok looks good") and set one rule: scenes keep the length they need ("i dont think we need to trim every story scene text box to just 3").

## Why

Nearly every town plays the same beat: find a record, see that it skips 05:40, write it down. That happens about eight times. The danger is abstract (quiet birds, blank gauges), nothing gets worse while you play, nobody the player cares about is at risk, and VANE confesses at Badge 4, so Badges 5 to 8 collect proof of something already known.

The real threat is already in the lore and in a few lines of the ROM, but only as text: in Storm Station, BRIGID says "Every storm we sent out is still there" and VANE says "I counted the boats. I never counted the storms." This design makes those stuck storms, merged into one giant storm, the visible, growing threat, turns the record-reading beats into things the player does, and gives the player a personal stake in it.

## Goals

- **One threat you can see and that grows:** the giant storm over HUSH TRENCH. Every storm VANE pushed away from the harbors got stuck out there, and they have merged into one huge storm.
- **A personal stake:** the player's mother's boat is held at sea by the weather, and late in the story she sails home through it.
- **Action beats instead of record beats** from Badge 4 on: each town has Sluice doing something now, and the player stops it or saves someone.
- **A finale with a real dilemma and a payoff:** VANE's argument has weight, the storm breaks when the switch is pulled, Rayquaza comes down into it and calms it, and the mother comes home.
- **The 05:40 detail is told once or twice**, not eight times. Records become one-line confirmations or go away.
- **A rival worth caring about:** a childhood best friend with a clear personality, their own stake (PIP) and a real job in the finale (see [The rival](#the-rival)).

### Show, don't tell (Vic, 12-08)

Vic: "I think its important to show, not tell." These rules apply to every scene in this design:

1. **Show first, explain after (or never).** Every story beat opens with something the player sees happen. A line that only explains what the player just watched gets cut.
2. **One thread to care about:** the quiet Wingull PIP and its flock. Gauges and records stay in the background.
3. **Danger you can see growing:** worse weather and bigger cutaways town by town.
4. **Short scenes:** most run about 20 to 40 seconds, played once. Gen 3 scenes can't be skipped. The finale is the exception: it plays as two separate beats (the switch in the trench, then the pier reunion after the player walks back).
5. **Plain words** (below).
6. **Reuse Emerald assets first;** new art only where nothing native fits.
7. **Safe:** no softlocks, Continue works mid-story, weather never hides a path.

## Non-goals

- No new storyline, villain team or region order (Vic scrapped that, 12-08).
- No new maps, Gyms, trainers, parties, levels, wild tables or items. Levels Vic tuned stay as they are. The one party change is a nickname: the rival's Wingull line becomes PIP in every rival battle.
- No fixed cap on scene length.
- No postgame restructure. Postgame lines are touched only where they contradict the new main story.
- Badges 1 to 3 keep their mystery shape (it works there); they only gain foreshadowing.

## Anti-goals

- VANE does not become a cartoon villain. He still means well, and the dilemma is real.
- No character dies or is badly hurt. Gen 3 tone: danger, worry and rescue, not tragedy.
- No softlock, no broken Continue, no new forced battle that can strand the player, no new field-move blocker.
- No em or en dashes in game text.
- Weather must never hide a path, an item or an exit, and no weather effect may stay stuck after the story moves on.
- The rival is not a copy of any existing rival. The promise and the boat-counting game are what make them ours.
- No scene runs with the follower Pokémon wandering through it, and no fade leaves the screen dark under weather or the day/night tint (the healer-darkening bug).

## Constraints

- **Save identifiers stay stable:** map IDs, warp slot order, object local IDs and existing flags and vars keep their meaning. New object IDs are appended, and any refresh of `docs/phase7/save_lock.json` needs both owners' approval.
- **Save budget (Sol's review, 12-08):** one free story flag (`0x9DF`) and zero new saved vars. The pier reunion takes that flag. Every other scene hangs off a milestone the game already saves: the opening rival meeting, the Bellmouth confession, the booster stop, the power restore, the bridge rescue, the tower reading, the Station shutdown, IONA's clearance, the trench entry and the shutdown. A scene that can't hang off one of these needs an approved storage design first, not a quiet new flag.
- **Recovery from saved progress:** a scene marking itself as played is only half of Continue safety. Lights, shutters, actors and weather are rebuilt from the saved milestones on every map load. Tests cover both pending-warp forms, whiteout, and two Continues in a row.
- Existing progression gates keep working in the same order, so pacing, levels and the guide's progression stay valid.
- Voice: short, warm and Gen 3 in spirit (see [dialogue voice preference] and `docs/standards/MAP_STANDARDS.md`). The casing rules in `docs/STORY.md` apply.
- One-shot scenes need a repeatable line for saves already past them (STORY.md writing rule).
- Fix builds are `RELEASE=1`; every build gets validate, legality, save lock, smoke, a carry-over check, and a guide rebuild with both sweeps.
- Vic's current save is past every scene changed here. He will only see the new story on a new game, so this ships after his run, as its own build.

## Plain words (Vic, 12-08)

"A 10 year old should understand whats happening." This covers all game text, not only the lines this design changes: the build includes a plain-words sweep of every map script, sign and item description, plus `docs/STORY.md`. For example, "He grew up waiting on the quay for his father's boat" becomes "He grew up waiting on the dock for his dad's boat to come home." Hard words get swapped for plain ones, or explained in the same line the first time:

| Instead of | Say |
|---|---|
| pile (of storms) | the giant storm, the storm wall |
| quay | dock, harbor |
| berth | dock, pier ("dock three") |
| transmitter | storm machine (VANE's machine) |
| relay | signal tower |
| pulse | signal |
| gauge | weather machine |
| drum | paper roll |
| canister | metal box, timer box |
| ledger | record book |
| manifest | list |
| carbon copy | copy |
| substation | power station |
| survey | map, notes |
| diverted | took, cut |
| intake | water pipe, water gate |
| quarrel | fight, chase off |
| migrating | flying home, traveling |
| handset | radio |
| clearance | pass, OK |
| bearing | direction |
| pressure | water flow, storm strength |
| winch, slack | crank, rope |
| landfall | hitting the shore |
| emergency power | backup power |

Place names that use these words (for example CINDER QUAY) are a separate call for Vic, outside this design.

## Approaches considered

- **A. Make the cost visible.** Keep the plot and add consequences: lost flocks, a hurt Wingull, scared town Pokémon, the mother's boat going silent. Cheap, but it stays "things are sad" more than "things are dangerous".
- **B. A ticking storm.** The giant storm becomes the threat, VANE refuses to stop at Bellmouth, the sky worsens, Rayquaza calms the storm at the end. Fixes stakes directly with what the lore already has.
- **C. Bring back the mystery.** VANE stays hidden until HUSH TRENCH. Rewrites most dialogue from Badge 4 on and adds tension but not danger.
- **Chosen: B, extended.** B's storm wall, A's mother's boat, and every Badge 4 to 8 record beat turned into an action beat. Vic approved this direction on 12-08.

## Design

### The story logic (Claude's call)

- **The timeline.** The transmitter has hummed for weeks, since spring, nudging each storm away from the harbors. That is why the boats have come home. At 05:40 on the morning the game starts, one storm was too big to nudge, so the machine ran at full power for an hour. That is the missing hour on every record, and it is the moment the birds went silent. **The player sees it happen:** scene 1 on the Seabell dock at dawn *is* the 05:40 blast (Neon and Sol, 12-08). Every line that says "yesterday" or "last night" about 05:40 changes to "this morning" or "the morning the birds went quiet".
- **Why the switch must still be pulled.** The giant storm can't stay stuck forever. Every storm VANE pushes away joins it, so it grows each day, and the transmitter needs longer full-power runs to hold it. VANE's dilemma is "not today" ("one more week, until the boats are in").
- **Why the switch must be pulled *now*, with the mother at sea (Neon's fix, 12-08).** Otherwise pulling the switch looks like dropping the storm on the *Sea Lark* and getting saved by a surprise dragon. By Storm Station the machine is visibly failing: the red board shows the storm wall already spilling over the coast, and the wall sits between the *Sea Lark* and home. As long as the machine holds the wall up, the *Sea Lark* can never get through, and each extra hour makes the final break worse. Turning it off is the only way home for her, even though the break will be rough. Example line for IONA or the rival: "The wall is already spilling over the coast. If the machine keeps holding it, the Sea Lark can never get home." Rayquaza then turns a rough break into a clean rescue. It does not save the player from a gamble.
- **Why the relays can drop safely.** The relays only carry the pulse along the coast to widen its reach. The core is under HUSH TRENCH. Shutting the Mast or the Station shrinks the reach (some birds come back nearby) but does not let the giant storm loose. The crews believe otherwise, which is why they fight; BRIGID learns the truth on the Mast deck, in one plain line: "The tower is off, and the storm is still out there. The main machine must be under HUSH TRENCH."
- **Rayquaza is a surprise, but foreshadowed.** PELL and an old sailor at Highmoor mention the tale of the sky dragon that comes down to fight great storms. Nobody plans on it. When the wall breaks, Rayquaza comes, as the tale says.

### The through-line

1. **Badges 1 to 3: the mystery (light touch).** The paper trail stays. Add foreshadowing: fishermen say storms keep turning away just before landfall, and the sky far to the south looks dark. AUNT JUNE mentions the mother's boat is running late because of "odd weather out past the trench".
2. **Bellmouth, Badge 4: the turn.** VANE's confession stays, then goes further: he cannot switch the transmitter off now, because it is holding back weeks of storms and they would all break at once over the coast. He orders the crews to keep every relay running. From here, Sluice crews block the player on purpose, and they say why ("If the relays drop, the storm drops on us").
3. **Badges 5 to 8: the race.** Each town has Sluice doing something now. The sky worsens as the player goes. The mother's boat news gets worse.
4. **Hush Trench: the choice and the payoff.** VANE argues to keep it running. The player pulls the switch, the storm wall breaks, Rayquaza dives into it and calms it, the weather clears, and the mother's boat comes in.

### Town by town

Each beat sits on a step the player must already take, so nothing can be skipped (Sol's review, 12-08).

| Place | Today | New beat |
|---|---|---|
| Bellmouth (Badge 4) | VANE confesses; berth three call; RUSK admits he signed for pay | Triggered on entering VANE's room, not by reading a paper. The bell rings on its own and the floor shakes first, then a short cutaway to dark clouds far out at sea, then the confession plus the dilemma: switching off now lets the giant storm loose on the coast. VANE orders the relays kept running. The dock three emergency stays and now reads as the storm's first strike. |
| Wrackford barge (Badge 5) | A canister ticks the same time; the rival matches it to the blank hour | On the barge **deck** (outdoors), a flash, and Wingulls glide down and land in the wrong places, confused. Then down in the hold: the barge carries a booster, and the crew is about to run a second full-power hour to hold the wall back. The player stops it (the existing booster interaction) while the rival gets the crew off. The metal box's time is one line of confirmation. At the Dry Dock, before RENN: the rival's turn ("I wrote they'd moved on. I was so sure."), then they tear the page out, and the mother's first radio call. CAL's rescue stays. |
| Copperhold Relay HQ (Badge 6) | RUSK shows the power log that skips the hour | RUSK has cut the city's power to run the signal towers. The city is on backup power, the tram is down, people are worried. The player restores it (the existing street power and three tram resets, before HALDA). In the dark, the player finds the rival leading scared kids out with a lantern. When the power comes back, the lights return one house at a time (staged tiles). The power log is one line. |
| Copperline footbridge | The player and the rival rescue a Wingull | A young Wingull from the Seabell flock is stuck on the failing bridge. PIP (a Pelipper by now) flies out to it and opens its beak, and no sound comes out. The young one won't come. The player walks out on the planks and brings it in. |
| Windbreak Mast | BRIGID shuts the mast relay | Keeps the action. Add the view: from the deck you see the dark wall far to the south. BRIGID's turn ("We turned that storm inland. I never thought it'd reach the bridge.") lands harder, and she works out that the main machine is under HUSH TRENCH. |
| Highmoor Signal Tower | PELL's survey shows the blank; the watch record names Rayquaza | The rival is at the top with the player (so they don't vanish for four towns). Together they see the storm wall and a long green shape circling it. The mother's second radio call comes through the tower radio. PELL's notes are one line. |
| Storm Station | The board; BRIGID and VANE's lines | The board on **1F** lights up red, town after town (staged tiles, Claude). It shows the wall already spilling over the coast and sitting between the *Sea Lark* and home. VANE's line stays. He goes down to the trench. |
| Coldrun (Badge 8) | MINA's hand log proves water flowed through the missing hour; the player reads two gauges | The cold off the storm wall has frozen the icehouse water gates. The two existing reading spots and the winter intake panel become frozen gates the player thaws (sound, shake, tiles change, water flows), on the same steps and still before PETRA. MINA's hand log is then one line: the one record VANE's machine couldn't touch. |
| Crown Landing | The rival is shaken by the sea and battles; IONA matches MINA's log and clears the way to the trench; the ferry office gives Lapras | Thunderstorm, boats tied up. The mother radios that the *Sea Lark* is sailing home through it. The rival battles the player to check they're ready, then the act cracks ("I promised your mom I'd look after you. I can't do it out there."). The radio handoff is tied to IONA's first clearance, so it plays even for players who skip or lose the battle (with a line for each). The rival takes the harbor radio and answers lost boats by name. IONA clears the player into HUSH TRENCH because there is no time to wait for the patrol. (Surf stays RENN's gift at Wrackford, FB31.) |
| Hush Trench | VANE defends the transmitter, loses, lets the player pull the switch; a Wingull calls | At the trench entry with RUSK, one radio cutaway: the rival at the radio, rain on the window, guiding the *Sea Lark*. At the bottom, VANE's case has weight: the boats came home because of him. The player pulls the switch. The storm wall breaks (overworld lightning, shake, flashes), and Rayquaza comes down into it (`MeridianPlayRayquazaDescent`). Emerald's full storm sequence shows Groudon and Kyogre, so it is not used whole. Then a cutaway to the Crown Landing pier: PIP calls for the first time all game, the flock answers, and boat lights appear on the water one by one. The scene ends back on the player's own map. |
| After the shutdown | AUNT JUNE says the mother's boat came in safe | When the player walks back to Crown Landing, the *Sea Lark* is in. The reunion is staged beside IONA on dry land, with a talk trigger for players who miss the approach tiles. Rival: "One more boat." Mother: "That's the one." The mother then lives at home in Seabell beside AUNT JUNE (JUNE's heal stays), and saves already past IONA's return get a repeatable account at home. |
| Victory Strait | Rayquaza crosses the sky; the weather changes; it lands on the headland | Rayquaza has already come down at HUSH TRENCH, and the arrival flag is set there, as part of the shutdown. The strait gets its own flyover trigger (the old triggers stop once arrival is set): clear skies, and Rayquaza seen heading for the summit. The Cloudbreak Summit encounter (2026-12-07 design) keeps its Lv. 65/70 battle, retry and capture behavior. |

### The weather ramp

**Open for Vic: should the storm change battles?** In this engine rain and snow carry into battles, and a thunderstorm also starts Electric Terrain. Sol and Claude recommend **looks only**: the battles Vic tuned stay the same.

With "looks only", playable maps use **shade** (dark clouds, no battle effect). Heavy rain and thunderstorms appear only inside locked scenes, and each map's existing weather stays as it is today. The main path runs Wrackford, Copperhold, Copperline, Windbreak (Mast), Highmoor, Cloudstep, Sleetfold (Storm Station), Frostline, Coldrun, Crown Landing, Hush Trench:

| Map | Before its story point | From its story point to the shutdown | After the shutdown |
|---|---|---|---|
| Wrackford, Copperhold and the routes between | Normal | Shade (from the Bellmouth turn) | Normal |
| Copperline | Rain (today's weather) | Shade after the rescue (today it turns sunny) | Sunny |
| Windbreak, Highmoor and the road between | Normal | Shade (from the Mast shutdown) | Normal |
| Cloudstep, Frostline, Coldrun Pass | Snow (today's weather) | Snow | Snow |
| Sleetfold, Coldrun | Normal | Shade (from Storm Station) | Normal |
| Crown Landing and the coast to the trench | Normal | Shade, with a thunderstorm only during scene 8 | Normal |
| Hush Trench | Rain (today's weather) | Rain | Clear (as today) |

The weather is set from saved milestones on every map load, so backtracking shows the same sky and no weather sticks. Each map is checked at both seams, cave mouths, Surf spots and docks, at night. In-place Continue can skip the weather transition, and `setweather` writes saved weather, so each map's load script resets it. Bellmouth's fog stays.

### The mother

- She is mentioned from the start (already in the lore) and her boat, the *Sea Lark*, is the personal clock.
- Before she sailed, she asked the rival to look out for the player.
- Her news reaches the player as short radio messages on required steps, so no player misses them: at the Wrackford Dry Dock after the barge, on the Highmoor tower radio, and at Crown Landing. AUNT JUNE also passes news on any visit home. Her voice comes with a radio sound.
- She comes home on the Crown Landing pier after the shutdown (see Town by town), using Emerald's native mom sprite, then lives in the Seabell house from then on.

### The rival

Vic (12-08): the rival is "pretty bland" and should have "a more personal connection" and a "drive to help us". The fixes:

- **Who they are to the player.** Next-door neighbours and best friends since they were small. When the player's mother sailed out on long trips, the two of them sat on the Seabell dock every evening counting boats coming home. The rival made up the game: "One more boat, and then we go home." Their notebook started there, as a kid's way to cheer the player up, not as a work log.
- **Personality (Vic chose A with a bit of C).** Bold, fast, loud, very competitive and fiercely loyal. They run everywhere (off screen at the end of scenes), keep a win tally in the notebook ("You 3, me 0. For now."), and step in front of the player when things get dangerous. They crack jokes when things get scary. The one quiet moment is at Crown Landing, when the joke stops working.
- **Why they keep helping.** Two reasons: the promise to the player's mother, and getting PIP's voice back.
- **Arc.** From "trust the notebook" to "trust what you see and hear". The turn is at Wrackford when they tear out the "moved on" page. The payoff is the radio: the boats they counted as a kid are the boats they talk home, by name.
- **No sibling on the Sluice crew** (Vic said no). RUSK keeps his finale role at the pumps.

| Where | What the rival does |
|---|---|
| Opening | A short gray flashback of the two of them as kids on the dock counting boats, then back to now. The flock scatters, PIP can't call, and the rival catches PIP rather than leave it alone. |
| Seabell battle | "Our first real battle, like we always said. I'm writing this one down." |
| Sedge Flats | Furious that their own station's drum was swapped. The battle is them letting off steam. |
| Wrackford barge | Gets the crew off while the player stops the booster, then tears out the page at the Dry Dock and mentions PIP evolving. |
| Copperhold blackout | Leads scared kids out with a lantern. |
| Copperline | PIP fails to call the young Wingull in; the player brings it in. |
| Highmoor tower | At the top with the player when they see Rayquaza circling the storm. |
| Crown Landing | The battle, the crack, then the radio (the radio part plays even if the battle is skipped or lost). |
| Hush Trench | Heard on the radio in one cutaway; PIP's call on the pier after the switch. |
| Pier reunion | "One more boat." |
| League gate | The promise is kept, so this battle is just for fun. The old "Now I wait to hear it again" becomes something like "PIP's loud now. Hope you're ready." |

Their teams and levels don't change. The Wingull line is already on every rival team from Sedge Flats on (Wingull Lv. 20, Pelipper at the Dry Dock, Crown Landing and the League gate); it just gets the nickname PIP. Every rival line in the game (about 25 maps) is rewritten for the new voice; the battles stay where they are.

### PIP, the quiet Wingull

- The small Wingull the rival fed on the Seabell dock every morning. When the 05:40 hum came, it lost its voice and the flock left it behind.
- **Sprite and cry by scene:** Wingull sprite in scene 1. It evolves before the Dry Dock battle, where the rival says one line about it ("PIP got bigger. Still not a peep, though."). It uses the Pelipper sprite in scenes 5, 8 and 9, and the full Pelipper cry at the payoff in scene 9.
- **Silent, not weak:** in story scenes it opens its beak with a "…" emote and **no sound**. The weak cry is still audible, so it isn't used.
- In battle the engine plays the normal send-out cry. That stays as it is, since muting it would mean changing battle code.
- It stays with the rival. It is not a gift and not a town Pokémon.

### Rayquaza

Rayquaza's arrival moves earlier: it comes down into the storm at the HUSH TRENCH finale and calms it. This uses the standalone descent (`MeridianPlayRayquazaDescent`) with overworld lightning around it, and the existing arrival flag, now set as part of the shutdown. The Victory Strait flyover becomes the aftermath, with its own trigger. The Cloudbreak Summit battle stays as designed on 12-07. The Signal Tower sighting foreshadows it.

## How the threat is shown

**Vic chose option 1 (12-08):** overworld weather plus short cutaways at the key moments, reusing existing maps and the existing Rayquaza flyover. Vic then asked for real cutscenes and allowed new assets. Native Emerald assets come first.

**Tools already in the engine:**
- scripted movement and camera pans;
- `special ShakeCamera`;
- screen flashes;
- weather changes;
- emote bubbles (`FLDEFF_EMOTE`);
- music changes, cries and silence;
- bell and thunder sounds;
- the follower hide and restore pattern (Breakwater), and the healer's safe fade (Hush Trench);
- the standalone Rayquaza descent;
- sprites: `OBJ_EVENT_GFX_WINGULL`, the Pelipper follower sprite, Emerald's mom, and the little boy and girl NPCs.

Cutaways leave the player on their own map wherever possible.

**The scenes (capped at these; add more only if one is clearly missing):**

| # | Where (trigger) | What the player sees | New work |
|---|---|---|---|
| 1 | Seabell dock at dawn (the opening rival meeting) | Gray flashback of the two kids counting boats. Back to now: a flock overhead, the 05:40 hum and a shake, the flock scatters, PIP drops onto the dock and can't call. The rival catches it. | Gray tint helper, or a plain fade if it misbehaves; no follower exists yet |
| 2 | Bellmouth, VANE's room (on entry) | The bell rings on its own and the floor shakes, a cutaway to dark clouds at sea, the dock three alarm | Native only |
| 3 | Wrackford barge deck (booster stop) | A flash; Wingulls glide down and land in the wrong places, confused | Native only |
| 4 | Copperhold (power restore) | Lights out across town, the rival's lantern, the lights coming back one house at a time | Staged lit and unlit tiles |
| 5 | Copperline (bridge rescue) | PIP flies out and opens its beak; nothing comes out | A separate Pelipper actor |
| 6 | Highmoor tower top (tower reading) | With the rival: the storm wall and Rayquaza circling it; the mother's second call | Flyover reuse plus extra moves for a visible circle |
| 7 | Storm Station 1F (Station shutdown) | The board lights up red, town after town | Staged red-board tiles |
| 8 | Crown Landing (IONA's first clearance) | Thunderstorm, the mother on the radio, the rival takes the radio | Radio sound |
| 9 | Hush Trench entry, then the switch (trench entry, shutdown) | Radio cutaway with RUSK at the entry. The switch, lightning, Rayquaza's descent, then the pier cutaway: PIP's first call, the flock answering, boat lights | Descent reuse, pier staging |
| 9b | Crown Landing on return (the one new flag) | The pier reunion | Mom sprite placement |

**Prototype first (slice 1):** the gray flashback, follower hiding, fades under weather and night tint, the lights and the red board, and one full Continue and recovery test. Then the scenes get staged map by map.

## QA (from Neon's review, 12-08)

Every scene is checked in mGBA for:
1. day and night;
2. its weather, with no stuck dark or pale palette after fades;
3. the follower hidden before and restored after (scene 1 has no follower yet, so check it doesn't crash);
4. Continue before the trigger and right after it, plus two Continues in a row and both pending-warp forms;
5. re-entering the map: no replay, and repeatable lines are present;
6. backtracking, whiteout, and Fly or Escape Rope out of the scene's map where it applies.

Highest risk:
1. **Scene 9:** underground, the full-screen return, the pier cutaway, music, the weather reset across about ten maps, and the Victory Strait and Summit flag handoff.
2. **Scene 1:** the gray tint and day/night, plus the first save.
3. **Scene 4:** the town-wide lights, plus Fly or whiteout from the Relay HQ.
4. **Scenes 2 and 6:** indoor to outdoor and back.

After the shutdown, walk or Fly across every ramp map to confirm each one returns to normal weather. Visit Seabell for the mother and JUNE. Cross Victory Strait to confirm there is only the flyover, with no second descent.

## Also in the build (Sol's review, 12-08)

- **PIP nickname on all 18 slots:** 16 in `trainers.party` (both rival versions, three VS Seeker tiers each, both Hall rematches) and 2 Farwater tag partners in `battle_partners.party`, in the form `PIP (Pelipper) @ Sharp Beak`. The opening and Arena entries have no Wingull slot. `scripts/qa/check-trainer-legality.py` and the level-curve parser must read the species in brackets, not `PIP`.
- **Doc and text sweep:**
  - `docs/WALKTHROUGH.md` still puts Rayquaza on Headland Ledge.
  - `docs/STORY.md` still credits IONA with Surf.
  - Update the Chart House, NELL and League Gate reactions.
  - Explain the postgame signal as coming from spare gear after the main machine goes quiet (`MeridianLab` briefing).
- **Size (Sol's estimate):** six slices and about 8 to 12 private builds, including the rendering prototype and a final campaign walk with a carry-over pass.

## Claude's calls (Vic can overrule)

- The story logic above: the weeks-long timeline, why the switch must be pulled, why relays can drop safely, and Rayquaza as a foreshadowed surprise.
- The action beats add no new required steps and no new gates. They are new dialogue and staging around the existing battles and interactions, plus optional interactables placed in existing layouts. Small layout touches, if any, are Claude's and get the usual 8 out of 10 review.

- The mother's news comes as radio messages, not a new phone system.
- The mother appears in person after the shutdown, on the Crown Landing pier, then at home in Seabell (Vic approved 12-08).
- The rival stays on the Crown Landing radio during the finale instead of entering the trench (Vic approved 12-08).
- Names: PIP for the Wingull and *Sea Lark* for the mother's boat (Vic approved 12-08).
- Rayquaza's descent moves to HUSH TRENCH; Victory Strait becomes the aftermath with its own flyover trigger.
- The machine is visibly failing by Storm Station, so pulling the switch is the only way the *Sea Lark* gets home (Neon's fix).
- The opening scene is the 05:40 blast.
- Coldrun's readings become frozen gates to thaw, on the same steps.
- Badges 1 to 3 only gain foreshadowing.
- Weather uses existing weather types only; no new effects.
- PIP's battle cry stays the engine's normal cry.

## Left to the builder

- Exact dialogue, within the voice and casing rules and with no dashes.
- Scene staging: who walks where, camera, sound and timing.
- Which NPCs carry the weather and blackout talk, and their repeatable lines.
- Which existing milestone each scene hangs off (within the one-flag budget above).
- Postgame lines that need a touch for consistency.
- Guide updates: walkthrough text, "Stuck?" steps and the New in Meridian page.

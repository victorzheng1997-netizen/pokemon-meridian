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
4. **Short scenes:** about 20 to 40 seconds each, played once. Gen 3 scenes can't be skipped.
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

- **Save identifiers stay stable:** map IDs, warp slot order, object local IDs and existing flags and vars keep their meaning. New flags or vars are appended in free slots, and `docs/phase7/save_lock.json` is refreshed on purpose.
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
| gauge, drum, canister, ledger, manifest, carbon copy | weather machine, weather paper, record, notebook, list, copy |
| substation | power station |
| survey | map, notes |

Place names that use these words (for example CINDER QUAY) are a separate call for Vic, outside this design.

## Approaches considered

- **A. Make the cost visible.** Keep the plot and add consequences: lost flocks, a hurt Wingull, scared town Pokémon, the mother's boat going silent. Cheap, but it stays "things are sad" more than "things are dangerous".
- **B. A ticking storm.** The giant storm becomes the threat, VANE refuses to stop at Bellmouth, the sky worsens, Rayquaza calms the storm at the end. Fixes stakes directly with what the lore already has.
- **C. Bring back the mystery.** VANE stays hidden until HUSH TRENCH. Rewrites most dialogue from Badge 4 on and adds tension but not danger.
- **Chosen: B, extended.** B's storm wall, A's mother's boat, and every Badge 4 to 8 record beat turned into an action beat. Vic approved this direction on 12-08.

## Design

### The story logic (Claude's call)

- **The timeline.** The transmitter has hummed for weeks, since spring, nudging each storm away from the harbors. That is why the boats have come home. At 05:40 yesterday one storm was too big to nudge, so it ran at full power for an hour: that is the missing hour on every record, and the night the birds went silent. Lines that say the giant storm formed only yesterday get adjusted.
- **Why the switch must still be pulled.** The giant storm can't stay stuck forever. Every storm VANE pushes away joins it, so it grows each day, and the transmitter needs longer full-power runs to hold it. Waiting only makes the eventual break bigger, and the pulse keeps the migrating Pokémon lost. VANE's dilemma is "not today" ("one more week, until the boats are in"); the player's answer, voiced by IONA and the rival, is "it only gets worse". That keeps VANE sympathetic and makes the player's choice the responsible one, not a gamble.
- **Why the relays can drop safely.** The relays only carry the pulse along the coast to widen its reach. The core is under HUSH TRENCH. Shutting the Mast or the Station shrinks the reach (some birds come back nearby) but does not let the giant storm loose. The crews believe otherwise, which is why they fight; BRIGID learns the truth on the Mast deck.
- **Rayquaza is a surprise, but foreshadowed.** PELL and an old sailor at Highmoor mention the tale of the sky dragon that comes down to quarrel with great storms. Nobody plans on it. When the wall breaks, Rayquaza comes, as the tale says.

### The through-line

1. **Badges 1 to 3: the mystery (light touch).** The paper trail stays. Add foreshadowing: fishermen say storms keep turning away just before landfall, and the sky far to the south looks dark. AUNT JUNE mentions the mother's boat is running late because of "odd weather out past the trench".
2. **Bellmouth, Badge 4: the turn.** VANE's confession stays, then goes further: he cannot switch the transmitter off now, because it is holding back weeks of storms and they would all break at once over the coast. He orders the crews to keep every relay running. From here, Sluice crews block the player on purpose, and they say why ("If the relays drop, the storm drops on us").
3. **Badges 5 to 8: the race.** Each town has Sluice doing something now. The sky worsens as the player goes. The mother's boat news gets worse.
4. **Hush Trench: the choice and the payoff.** VANE argues to keep it running. The player pulls the switch, the storm wall breaks, Rayquaza dives into it and calms it, the weather clears, and the mother's boat comes in.

### Town by town

| Place | Today | New beat |
|---|---|---|
| Bellmouth (Badge 4) | VANE confesses; berth three call; RUSK admits he signed for pay | Confession plus the dilemma: switching off now lets the giant storm loose on the coast. VANE orders the relays kept running. The berth three emergency stays and now reads as the storm's first strike. |
| Wrackford barge (Badge 5) | A canister ticks the same time; the rival matches it to the blank hour | The barge carries a booster. The crew is about to run a second full-power hour to hold the wall back. The player stops it while the rival gets the crew off the barge. The canister's time is one line of confirmation. The rival's turn: "I wrote they'd moved on. I was so sure." Then they tear the page out. CAL's rescue stays. |
| Copperhold Relay HQ (Badge 6) | RUSK shows the power log that skips the hour | RUSK has diverted the city's power to the relays. The city is on emergency power, the tram is down, people are worried. The player restores it (this flow is mostly built: "Room power first, for my crew... Your tram will run."). The power log is one line. In the dark, the player finds the rival leading scared kids out with a lantern. When the power comes back, the lights return one house at a time. |
| Copperline footbridge | The player and the rival rescue a Wingull | A young Wingull from the Seabell flock is stuck on the failing bridge. PIP flies out to it and tries to call it in, but no sound comes and the young one won't come. The player walks out on the planks and brings it in. |
| Windbreak Mast | BRIGID shuts the mast relay | Keeps the action. Add the view: from the deck you see the dark wall far to the south. BRIGID's turn ("We turned that storm inland. I never thought it'd reach the bridge.") lands harder. |
| Highmoor Signal Tower | PELL's survey shows the blank; the watch record names Rayquaza | From the top you see the storm wall, and a long green shape circling it. Rayquaza is drawn to the storm. PELL's survey is one line. |
| Storm Station | The board; BRIGID and VANE's lines | The emotional peak before the finale. The board shows the giant storm still growing. VANE's line stays. He goes down to the trench. |
| Coldrun (Badge 8) | MINA's hand log proves water flowed through the missing hour | The cold off the storm wall has frozen the icehouse intake. The player helps MINA and PETRA. MINA's log becomes the one record VANE's gear couldn't touch, told in a line or two. |
| Crown Landing | The rival is shaken by the sea and battles; IONA matches MINA's log and clears the way to the trench; the ferry office gives Lapras | Boats tied up in the storm. The mother radios that the *Sea Lark* is sailing home through it. The rival battles the player to check they're ready, then the act cracks ("I promised your mom I'd look after you. I can't do it out there.") and they take the harbor radio, answering lost boats by name. IONA clears the player into HUSH TRENCH because there is no time to wait for the patrol. (Surf stays RENN's gift at Wrackford, FB31.) |
| Hush Trench | VANE defends the transmitter, loses, lets the player pull the switch; a Wingull calls | One cutaway halfway down: the rival at the radio, rain on the window, guiding the *Sea Lark*. At the bottom, VANE's case has weight: the boats came home because of him. The player pulls the switch. The storm wall breaks (thunder, screen flashes). Rayquaza descends into it and calms it. Cutaway to the Crown Landing pier: PIP calls for the first time all game, the flock answers, and boat lights appear on the water one by one. |
| After the shutdown | AUNT JUNE says the mother's boat came in safe | The *Sea Lark* comes into Crown Landing. The player, the rival and the mother meet on the pier. Rival: "One more boat." Mother: "That's the one." The mother then lives at home in Seabell, and AUNT JUNE's line changes to send the player to see her. |
| Victory Strait | Rayquaza crosses the sky; the weather changes; it lands on the headland | Rayquaza has already come down at HUSH TRENCH. The strait scene becomes the aftermath: clear skies, and Rayquaza seen heading for the summit. The Cloudbreak Summit encounter (2026-12-07 design) is unchanged. |

### The weather ramp

Weather is set by map scripts from story flags, so it always matches the player's progress and clears after the shutdown. The main path runs Wrackford, Copperhold, Copperline, Windbreak (Mast), Highmoor, Cloudstep, Sleetfold (Storm Station), Frostline, Coldrun, Crown Landing, Hush Trench, so the sky worsens in that order:

| Story point | Maps | Weather |
|---|---|---|
| After the Bellmouth turn | Wrackford, Copperhold and the routes between | Overcast (shade) |
| Already in the ROM | Copperline | Rain |
| After the Mast shutdown | Windbreak, Highmoor and the road between | Rain |
| Already in the ROM | Cloudstep, Frostline, Coldrun Pass | Snow |
| After Storm Station | Sleetfold and Coldrun | Snow |
| After Badge 8 | Crown Landing and the coast to the trench | Heavy rain or thunderstorm |
| Before the shutdown | Hush Trench | Thunderstorm |
| After the shutdown | All of the above | Back to each map's normal weather |

Maps passed earlier keep their worse weather until the shutdown, so backtracking shows the same sky. Bellmouth's fog stays.

### The mother

- She is mentioned from the start (already in the lore) and her boat, the *Sea Lark*, is the personal clock.
- Before she sailed, she asked the rival to look out for the player.
- Her news reaches the player as short radio messages at key points: when the player reaches Wrackford, Highmoor and Crown Landing, and through AUNT JUNE on any visit home. Her voice comes with a radio sound.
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
| Wrackford barge | Gets the crew off while the player stops the booster, then tears out the page. |
| Copperhold blackout | Leads scared kids out with a lantern. |
| Copperline | PIP fails to call the young Wingull in; the player brings it in. |
| Crown Landing | The battle, the crack, then the radio. |
| Hush Trench | Heard on the radio in one cutaway; PIP's call on the pier after the switch. |
| Pier reunion | "One more boat." |
| League gate | The promise is kept, so this battle is just for fun. The old "Now I wait to hear it again" becomes something like "PIP's loud now. Hope you're ready." |

Their teams and levels don't change. The Wingull line is already on every rival team from Sedge Flats on (Wingull Lv. 20, Pelipper at the Dry Dock, Crown Landing and the League gate); it just gets the nickname PIP. Every rival line in the game (about 25 maps) is rewritten for the new voice; the battles stay where they are.

### PIP, the quiet Wingull

- The small Wingull the rival fed on the Seabell dock every morning. When the hum came, it lost its voice and the flock left it behind.
- In story scenes it opens its beak and nothing comes out: a "…" emote and either no sound or the weak cry. When the switch is pulled, it plays the full cry.
- It stays quiet after evolving into Pelipper. In battle the engine plays the normal send-out cry; that stays as it is (muting it means changing battle code).
- It stays with the rival. It is not a gift and not a town Pokémon.

### Rayquaza

Rayquaza's arrival moves earlier: it comes down into the storm at the HUSH TRENCH finale and calms it, using the existing descent animation and arrival flag. The Victory Strait flyover becomes the aftermath, and the Cloudbreak Summit battle stays as designed on 12-07. The Signal Tower sighting foreshadows it.

## How the threat is shown

**Vic chose option 1 (12-08):** overworld weather plus short cutaways at the key moments, reusing existing maps and the existing Rayquaza flyover. The cutaways show HUSH TRENCH under a thunderstorm and, from the Signal Tower on, Rayquaza circling it. Vic then asked for real cutscenes and allowed new assets; native Emerald assets come first.

**Tools already in the engine:** scripted movement and camera pans, `special ShakeCamera`, screen flashes, weather changes, emote bubbles (`FLDEFF_EMOTE`), music changes and cries (including the weak cry). Emerald's full-screen storm, lightning and Rayquaza scenes in `src/rayquaza_scene.c`, already reused by `MeridianPlayRayquazaDescent`. Sprites: `OBJ_EVENT_GFX_WINGULL`, the Pelipper follower sprite, Emerald's mom and the little boy and girl NPCs.

**The scenes (capped at these; add more only if one is clearly missing):**

| # | Where | What the player sees |
|---|---|---|
| 1 | Seabell opening | Gray flashback of the two kids counting boats. Back to now: a flock overhead, a deep hum and a shake, the flock scatters, PIP drops onto the dock and can't call. The rival catches it. |
| 2 | Bellmouth | The town bell rings on its own; cutaway to dark clouds far out at sea. The dock three alarm. |
| 3 | Wrackford booster | A flash; Wingulls glide down and land in the wrong places, confused. |
| 4 | Copperhold blackout | Lights out across town, the rival's lantern, then the lights coming back one house at a time. |
| 5 | Copperline | PIP tries to call the young Wingull in, and nothing comes out. |
| 6 | Highmoor tower | Cutaway to the giant storm with Rayquaza circling it. |
| 7 | Storm Station | The big board lights up red, town after town. |
| 8 | Crown Landing | Thunderstorm; the mother on the radio; the rival takes the handset. |
| 9 | Hush Trench and the pier | Radio cutaway halfway down. The switch, the storm breaking (Emerald's full-screen storm scene), Rayquaza calming it, PIP's first call, the flock answering, boat lights. Then the pier reunion. |

**Risks to prove first:** the gray flashback tint (if palette tinting misbehaves, it becomes a plain fade with the same scene), the follower hiding cleanly, fades under weather and night tint, and Continue at every step (each scene sets its flag before it starts).

## Claude's calls (Vic can overrule)

- The story logic above: the weeks-long timeline, why the switch must be pulled, why relays can drop safely, and Rayquaza as a foreshadowed surprise.
- The action beats add no new required steps and no new gates. They are new dialogue and staging around the existing battles and interactions, plus optional interactables placed in existing layouts. Small layout touches, if any, are Claude's and get the usual 8 out of 10 review.

- The mother's news comes as radio messages, not a new phone system.
- The mother appears in person after the shutdown, on the Crown Landing pier, then at home in Seabell (Vic approved 12-08).
- The rival stays on the Crown Landing radio during the finale instead of entering the trench (Vic approved 12-08).
- Names: PIP for the Wingull and *Sea Lark* for the mother's boat (Vic approved 12-08).
- Rayquaza's descent moves to HUSH TRENCH; Victory Strait becomes the aftermath.
- Badges 1 to 3 only gain foreshadowing.
- Weather uses existing weather types only; no new effects.
- PIP's battle cry stays the engine's normal cry.

## Left to the builder

- Exact dialogue, within the voice and casing rules and with no dashes.
- Scene staging: who walks where, camera, sound and timing.
- Which NPCs carry the weather and blackout talk, and their repeatable lines.
- New flag and var names and slots, and how they hook into the existing story flags.
- Postgame lines that need a touch for consistency.
- Guide updates: walkthrough text, "Stuck?" steps and the New in Meridian page.

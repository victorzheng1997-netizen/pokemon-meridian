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

## Non-goals

- No new storyline, villain team or region order (Vic scrapped that, 12-08).
- No new maps, Gyms, trainers, parties, levels, wild tables or items. Levels Vic tuned stay as they are.
- No fixed cap on scene length.
- No postgame restructure. Postgame lines are touched only where they contradict the new main story.
- Badges 1 to 3 keep their mystery shape (it works there); they only gain foreshadowing.

## Anti-goals

- VANE does not become a cartoon villain. He still means well, and the dilemma is real.
- No character dies or is badly hurt. Gen 3 tone: danger, worry and rescue, not tragedy.
- No softlock, no broken Continue, no new forced battle that can strand the player, no new field-move blocker.
- No em or en dashes in game text.
- Weather must never hide a path, an item or an exit, and no weather effect may stay stuck after the story moves on.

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
| Wrackford barge (Badge 5) | A canister ticks the same time; the rival matches it to the blank hour | The barge carries a booster. The crew is about to run a second full-power hour to hold the wall back. The player stops it. The canister's time is one line of confirmation. CAL's rescue stays. |
| Copperhold Relay HQ (Badge 6) | RUSK shows the power log that skips the hour | RUSK has diverted the city's power to the relays. The city is on emergency power, the tram is down, people are worried. The player restores it (this flow is mostly built: "Room power first, for my crew... Your tram will run."). The power log is one line. |
| Copperline footbridge | The player and the rival rescue a Wingull | Same rescue, framed as a lost flock that can't hear its way home. |
| Windbreak Mast | BRIGID shuts the mast relay | Keeps the action. Add the view: from the deck you see the dark wall far to the south. BRIGID's turn ("We turned that storm inland. I never thought it'd reach the bridge.") lands harder. |
| Highmoor Signal Tower | PELL's survey shows the blank; the watch record names Rayquaza | From the top you see the storm wall, and a long green shape circling it. Rayquaza is drawn to the storm. PELL's survey is one line. |
| Storm Station | The board; BRIGID and VANE's lines | The emotional peak before the finale. The board shows the giant storm still growing. VANE's line stays. He goes down to the trench. |
| Coldrun (Badge 8) | MINA's hand log proves water flowed through the missing hour | The cold off the storm wall has frozen the icehouse intake. The player helps MINA and PETRA. MINA's log becomes the one record VANE's gear couldn't touch, told in a line or two. |
| Crown Landing | IONA matches MINA's log and clears the way to the trench; the ferry office gives Lapras | Boats tied up in the storm. The mother radios that she is sailing home through it. IONA clears the player into HUSH TRENCH because there is no time to wait for the patrol. (Surf stays RENN's gift at Wrackford, FB31.) |
| Hush Trench | VANE defends the transmitter, loses, lets the player pull the switch; a Wingull calls | VANE's case has weight: the boats came home because of him. The player pulls the switch. The storm wall breaks (thunder, screen flashes). Rayquaza descends into it and calms it. The weather clears and a Wingull calls. |
| After the shutdown | AUNT JUNE says the mother's boat came in safe | The mother is there in person when the player next reaches the harbor. |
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

- She is mentioned from the start (already in the lore) and her boat is the personal clock.
- Her news reaches the player as short radio messages at key points: when the player reaches Wrackford, Highmoor and Crown Landing, and through AUNT JUNE on any visit home.
- She appears in person after the shutdown at the harbor the player next reaches, using Emerald's native mom sprite.

### Rayquaza

Rayquaza's arrival moves earlier: it comes down into the storm at the HUSH TRENCH finale and calms it, using the existing descent animation and arrival flag. The Victory Strait flyover becomes the aftermath, and the Cloudbreak Summit battle stays as designed on 12-07. The Signal Tower sighting foreshadows it.

## How the threat is shown

**Vic chose option 1 (12-08):** overworld weather plus short cutaways at the key moments, reusing existing maps and the existing Rayquaza flyover. The cutaways show HUSH TRENCH under a thunderstorm and, from the Signal Tower on, Rayquaza circling it. No new art or tiles.

## Claude's calls (Vic can overrule)

- The story logic above: the weeks-long timeline, why the switch must be pulled, why relays can drop safely, and Rayquaza as a foreshadowed surprise.
- The action beats add no new required steps and no new gates. They are new dialogue and staging around the existing battles and interactions, plus optional interactables placed in existing layouts. Small layout touches, if any, are Claude's and get the usual 8 out of 10 review.

- The mother's news comes as radio messages, not a new phone system.
- The mother appears in person after the shutdown. Placement is the builder's: the harbor the player most likely reaches next.
- Rayquaza's descent moves to HUSH TRENCH; Victory Strait becomes the aftermath.
- Badges 1 to 3 only gain foreshadowing.
- Weather uses existing weather types only; no new effects.

## Left to the builder

- Exact dialogue, within the voice and casing rules and with no dashes.
- Scene staging: who walks where, camera, sound and timing.
- Which NPCs carry the weather and blackout talk, and their repeatable lines.
- New flag and var names and slots, and how they hook into the existing story flags.
- Postgame lines that need a touch for consistency.
- Guide updates: walkthrough text, "Stuck?" steps and the New in Meridian page.

# Story stakes: lines

Claude writes every new or changed line here before anyone installs it. Spec: `docs/superpowers/specs/2026-12-08-story-stakes-design.md`. Plan: `docs/superpowers/plans/2026-12-08-story-stakes.md`.

## How to install these

- Copy each line **word for word** into `format("...")`. `\p` is a page break; `\n` appears only in non-`format` strings (the intro).
- Speaker labels, people, places and boats are in caps (`LARCH:`, `SEA LARK`). Pokémon, moves and items are written as the engine prints them.
- `[Stage: ...]` notes say what happens on screen. The builder chooses exact movement, timing and sound IDs, and may adjust staging to fit the map. The builder never changes the words; ask Claude if a line doesn't fit.
- `{RIVAL}` and `{PLAYER}` are the normal placeholders. These lines avoid he/she for the rival on purpose, so one line works for ROWAN and MARIN.
- No em or en dashes. "…" is fine.

## Word choices for this build

These hold for every section below and for the Task 8 sweep.

| Thing | Say | Not |
|---|---|---|
| the tide gauges in Act 1 | tide machine (LARCH explains it once: it draws the tide on a paper roll) | gauge |
| a weather gauge later on | weather machine | gauge |
| the paper in it | paper roll | drum |
| VANE's main machine | storm machine | transmitter |
| the relays | signal tower(s) | relay |
| what the machine sends | signal | pulse |
| the stuck storms | the giant storm, the storm wall | pile |
| berth three | dock three | berth |
| the carbon copy | copy | carbon copy |
| the mother's boat | the SEA LARK | |
| the time | 05:40, "this morning" in Act 1, "the morning the birds went quiet" later | yesterday, last night |

Sign names that still say GAUGE (WEST GAUGE and so on) wait for the Task 8 sweep.

## Contents

- [Task 4: Act 1](#task-4-act-1): intro, Seabell (scene 1), rival house, home, Lab, Lantern Town, Lantern Center, Reedbud, Bellmouth Sluice 2F (scene 2)
- [Task 5: Badges 5 and 6](#task-5-badges-5-and-6): barge deck and hold (scene 3), Dry Dock, Copperhold and Relay HQ (scene 4), Copperline (scene 5)
- [Task 6: Badges 7 and 8](#task-6-badges-7-and-8): Mast deck, Highmoor, Signal Tower 3F and 4F (scene 6), Storm Station 1F and 2F (scene 7), Coldrun Icehouse
- [Task 7: finale](#task-7-finale): Crown Landing and the Chart House (scene 8), Drowned Gauge 1F and B2F (scene 9), the reunion (9b), home, Victory Strait
- [Task 8: rival voice](#task-8-rival-voice-maps-not-covered-above): Sedge Flats, Wrackford and its Gym, Coldrun, League Gate. The wider plain-words sweep is Neon's draft.

---

## Task 4: Act 1

### Timeline in Act 1

The game opens just before the blast. LARCH and AUNT JUNE talk about storms turning away all spring and the SEA LARK running late, but the Wingull still call. Scene 1, after the player gets a partner, **is** the 05:40 blast. Every "the birds have gone quiet" line moves after scene 1 (`FLAG_MERIDIAN_RIVAL_RESOLVED`).

### Intro (`game/data/meridian/intro.inc`)

Replace `gText_Birch_MainSpeech` only:

```
gText_Birch_MainSpeech::
	.string "Most mornings I can hear Wingull\n"
	.string "from the lab at first light.\p"
	.string "But all spring, the storms on our\n"
	.string "coast have been acting strange.\p"
	.string "$"
```

### Seabell: `MeridianBreakwater`

#### Rival, first meeting (no partner yet)

Unchanged words, one small change in the opening:

> {RIVAL}: Hey, {PLAYER}! You're up! Wait… where's your partner?\pRockruff, stop wagging! It's not polite to show off.\pGo see PROF. LARCH already! We'll wait right here. …Won't we, Rockruff?

#### Scene 1: the opening (rival, after the player has a partner)

Milestone: `FLAG_MERIDIAN_RIVAL_RESOLVED` (set after the battle, as today). Replaces the line before `trainerbattle_earlyrival` and the line after it. Hide the follower before the first stage beat and restore it at the end (Breakwater pattern).

[Stage: the rival faces the player. No rival music yet.]

> {RIVAL}: There you are! And look at that, you've got a partner!\pHey, look out at the harbor. Remember when we were little? Every evening, right on the pier…

[Stage: flashback. Gray tint on (or a plain fade if the tint fallback was taken). If the builder can, two small kid NPCs (little boy and little girl) sit at the end of the pier. A boat horn (the Bellmouth `SE_SHIP`) sounds once.]

> {RIVAL}: That's boat number eleven! Don't go home yet.\pOne more boat, and then we go home. Okay?

> MOM: {RIVAL}, I'm off to sea again tomorrow. Will you look after {PLAYER} for me while I'm gone?

> {RIVAL}: Promise! Cross my heart and hope to fly!

[Stage: tint off, kid NPCs removed. Back to now.]

> {RIVAL}: Ha! I still keep count, you know. Boats, Wingull, battles… It's all in my notebook.\pOh! Here they come, right on time. Watch the little one. That's PIP. It always lands closest to me!

[Stage: a flock of Wingull objects crosses the screen from the sea, with one normal Wingull cry. PIP (a Wingull object) lands near the rival.]

> {RIVAL}: I've fed PIP every morning since spring. Loudest bird on the whole coast. Go on, PIP, say hi!

[Stage: a low hum (a deep, long sound effect), then `ShakeCamera`. The flock bursts away off screen in silence. No cries from here on. PIP stays, flapping, then turns to the rival and gets a "…" emote. No cry.]

> {RIVAL}: Whoa! What was THAT?!\p…The whole flock just took off. And not one of them made a sound.

> {RIVAL}: PIP? Hey, PIP. Say something.

[Stage: PIP gets a second "…" emote. No cry.]

> {RIVAL}: It's trying. It's really trying! But nothing's coming out.\pAnd the flock left it behind…\pWell, I'm not leaving it! PIP, you're coming with me.

[Stage: the rival steps to PIP. PIP object removed.]

> {RIVAL} gently scooped up PIP.

> {RIVAL}: Don't worry, buddy. We'll find out what happened. Right, {PLAYER}?\p…Okay. Okay! Shaking it off!\pYour partner looks ready, and I need something else to think about. Our first real battle, like we always said!

[Stage: rival encounter music (`Meridian_PlayRivalEncounterMusic`), then the existing battle.]

Battle texts (unchanged IDs):
- Lost (rival loses): `Whoa! You two are quick learners!` (unchanged)
- Won (rival wins): `Yes! Rockruff, that practice paid off!` (unchanged)

After the battle (win or lose; replaces the old "gauge shift" line):

> {RIVAL}: That one's going in the notebook. Page one!\p…That hum came from out at sea. PROF. LARCH has a tide machine by the pier. I bet it caught something.\pAnd the lamp keeper in LANTERN TOWN hears every Wingull on the coast. Let's ask what they heard!\pLANTERN TOWN is east along ROUTE 1. Last one to the Pokémon Center buys the Oran Berries!

[Stage: the rival runs off east as today. Restore the follower.]

Repeatable: the rival object is gone after the scene, so no repeat line is needed. A save past the scene sees the dockhand's and Wingull's "after" lines below.

#### Dockhand (`MeridianBreakwater_Dockhand`)

Three states:
- Before scene 1:
  > Look at them all! I count the Wingull on this pier every morning. I need both hands just for the first flock!
- After scene 1, before the shutdown:
  > This morning the whole flock took off at once. Not one cry!\pA few came back. Used to need both hands to count them. Now? One hand.\p…And I'm not even using my thumb.
- After the shutdown (unchanged):
  > So many Wingull! I need both hands and a few toes to count them.

#### Town Wingull (`_OwWingullPier`, `_OwWingullQuay`)

After scene 1 and before `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`, no cry plays. Show this instead:

> WINGULL opens its beak wide.\p…\pNo sound comes out.

Before scene 1 and after the shutdown, keep today's cry and text.

#### Tide machine by the pier (`MeridianBreakwater_Gauge`)

The postgame branch is unchanged. Story branches:
- Before scene 1:
  > A tide machine stands by the pier. Its pen draws the rise and fall of the sea on a paper roll.\pA tag in LARCH's handwriting hangs from it:\pLeave this running, please. I'll be here at first light, even if the machine is the only thing awake.\p- LARCH
- After scene 1:
  > The tide machine's pen stopped at 05:40 this morning.\pAfter that, the paper roll is blank.

### Rival's house: `MeridianBreakwaterRivalHouse`

- Before scene 1:
  > Morning, {PLAYER}! {RIVAL}'s already out on the east road, waiting for that little Wingull to fly in. Rockruff's sulking about it.
- After scene 1:
  > {RIVAL} came flying in with a Wingull tucked under one arm, grabbed some bread and flew right back out!\pIt can't make a peep, poor thing. {RIVAL} says it's called PIP.

### Home: `MeridianHome` (AUNT JUNE)

Her heal stays exactly as it is. Lines by stage, first match wins:

1. After `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`: Task 7 (the mother is home). Keep today's line until Task 7 replaces it.
2. After `FLAG_MERIDIAN_LENGTH_STATION_DONE`:
   > AUNT JUNE: There, all rested.\pI keep the radio on all night now, in case your mom calls.\pGo do what you need to do, sweetie. I'll keep the porch light on for both of you.
3. After `FLAG_MERIDIAN_SLUICE_VAULT_SCENE`:
   > AUNT JUNE: There, all rested.\pYour mom's last radio call was mostly crackles. She says there's a wall of storm clouds between her and home, and it keeps getting bigger.\pShe's safe where she is. …I just wish she were here.
4. After `FLAG_BADGE01_GET`:
   > AUNT JUNE: Look at you, with BADGES and everything! Your team looks proud enough to burst.\pThere, all rested up. Oh, your mom radioed! She's still waiting out that odd weather. She says hi to you and {RIVAL}.
5. After `FLAG_SYS_POKEMON_GET`:
   > AUNT JUNE: There, all better! Come home whenever you need a rest.
6. Before the player has a partner (replaces "Morning, sleepyhead!"):
   > AUNT JUNE: Up already? Good morning, sweetie!\pYour mom's boat, the SEA LARK, was due home yesterday. She radioed to say there's odd weather out past HUSH TRENCH, so she's waiting it out.\pDon't you worry. Your mom's been sailing since before you were born.\pPROF. LARCH came knocking before I'd even put the kettle on. His lab's the big building just north of the beacon. Go see what he needs!

### Lab: `MeridianLab` (LARCH)

#### Opening brief (`MeridianLab_OpeningBrief`)

Replaces the whole first-visit line. LARCH no longer says the Wingull are quiet, because they aren't yet.

> LARCH: Ah, {PLAYER}! You're up early. Good! Listen… Hear them? The Wingull out on the harbor, right on time.\pBut something on this coast is odd. All spring, every storm has turned back out to sea just before it hit the shore.\pGood news for the boats, of course! But storms don't turn around all by themselves.\pAnd now your mom's boat is running late. I don't like it one bit.\pI have to stay by my radio, so I need a pair of eyes out there. And you'll want a partner for the road. Go on, meet all three!

#### After the starter (`FinishChoice`, the Pokédex line)

Unchanged.

#### After scene 1 (`FLAG_MERIDIAN_RIVAL_RESOLVED` branch, replaces "Ask what they heard last night!")

> LARCH: {PLAYER}! Did you feel that shake? The Wingull outside my window all went silent at once!\pAnd my tide machine by the pier stopped drawing at 05:40. The paper's been blank ever since.\pThe lamp keeper at LANTERN CENTER hears every cry on that road. Ask what they heard this morning!\pJust follow ROUTE 1 east.

#### Lab log (`MeridianLab_Log`)

- Before scene 1:
  > TIDE MACHINE 03. Neat tide marks all night long.\pThe pen is still drawing.
- After scene 1:
  > TIDE MACHINE 03. 05:40, this morning.\pThe last mark before the paper went blank.

#### Badge 4 branch (`FLAG_BADGE04_GET` and not the shutdown)

Replaces "So VANE swapped those drums…":

> LARCH: So VANE has a storm machine under HUSH TRENCH, and he won't switch it off. Goodness.\pAnd that dark sky to the south is getting closer, isn't it? I can see it from my window now.\pBe careful out there, {PLAYER}. I'll keep my radio on.

### Lantern Town: `MeridianLanternTown`

#### Angler, after the Old Rod (replaces "I tried fishing from the beach once…")

> Dark clouds rolled in again last night. Then, right before they hit the beach, they turned around and went back out to sea!\pFourth time this month. My granddad says storms don't do that.\p…Not that I'm complaining!

#### Town Wingull (`_OwWingullKid`, `_OwWingullLamp`)

Same rule as Seabell: after scene 1 and before the shutdown, no cry, and:

> WINGULL opens its beak wide.\p…\pNo sound comes out.

### Lantern Center: `MeridianCenter` (the lamp keeper)

First talk (the `else` branch, replaces "All night I thought I heard one…"):

> I keep LANTERN TOWN's signal lamp for the sailors. Usually I know who's coming home just by the Wingull cries.\pThis morning, the whole flock went silent at once. Then the lamp glass rattled, all by itself!\pThere's a tide machine at each end of LANTERN BRIDGE, on ROUTE 2 just east of town. Each one draws the tide on a paper roll. Could you read them both?\pThen take the readings east to NORA in SALTBLOOM TOWN. She'll know what the numbers mean.

The `KEEPER_HEARD` reminder (replaces "there's a tide gauge at each end"):

> Don't forget, there's a tide machine at each end of LANTERN BRIDGE, east on ROUTE 2. They're easy to miss when you're watching the water!\pNORA in SALTBLOOM TOWN needs both readings.

Other keeper branches are unchanged.

### Reedbud: `MeridianReedbud`

#### Nursery keeper, the repeat line (replaces "The reeds slow the current…")

> The reeds slow the current. Without them, last spring's sprouts would've washed out to sea.\pSee that dark sky, way off to the south? It's sat out there for weeks, and it never comes any closer. Funny old weather.\pCome back tomorrow. I'll see what's ripe.

### Bellmouth: `MeridianBellmouthSluice2F` (scene 2)

Milestone: `FLAG_MERIDIAN_SLUICE_VAULT_SCENE` (with `FLAG_MERIDIAN_PELL_RECORD_READ`, both set at the end as today). The scene now triggers on entering VANE's room past ARDEN's latch, not on the copy. Hide the follower first and restore it at the end. The NPC lines for VANE and RUSK before the scene are unchanged.

[Stage: the player steps into the room. A bell rings once, on its own (a bell sound). `ShakeCamera`. VANE and RUSK turn to the window.]

> VANE: The bell… It's ringing by itself again.

[Stage: fade to the cutaway (camera pan out to sea, per plan). Dark clouds far out on the water. Hold a moment. Fade back.]

> Far out past the harbor, a dark wall of cloud sits on the sea. It doesn't move. Lightning flickers deep inside it.

[Stage: back in the room. VANE faces the player.]

> VANE: Ah. You must be the one following my paper trail. Come in.\pYou've earned the truth. I won't pretend anymore.

> VANE: Under HUSH TRENCH, there's a machine my crew built. A storm machine.\pIt sends out a signal that pushes storms away from the coast. All spring, every storm that came at us, I pushed back out to sea.\pThat's why the boats came home safe.

> VANE: Then, the morning the birds went quiet, a storm came that was too big to push. So I ran the machine at full power. One whole hour, from 05:40.\pThat's the blank hour on every paper roll.\pAnd the birds… My signal is louder than whatever they listen to. It drowns them out.

[Stage: VANE lays the copy beside the receipt.]

> VANE lays a copy beside the CINDER QUAY receipt. The crate numbers match.\pThe record book says SCRAP. The copy says WRACKFORD PORT, DOCK THREE.

> VANE: I had the old tide machines swapped so nobody would see it. RUSK signed the papers. That's on me, not him.\pWhen I was little, we kept the kettle on till we heard my father's horn. Some nights, it never came.\pI swore no family on this coast would ever wait like that again.

> VANE: You want me to switch it off. I can see it on your face.\pBut every storm I pushed away is still out there. They've all crashed together into one giant storm, past HUSH TRENCH.\pIf I switch it off now, that whole storm falls on the coast at once. Every harbor. Every boat.\pNot today. One more week, until the boats are in. Then I'll find another way.

> VANE: RUSK, tell the crews. Every signal tower stays on, no matter who comes knocking.

> RUSK: …Yes, boss.

[Stage: the phone rings (the phone or a ring sound). VANE picks it up.]

> VANE: Hello? CAL? Slow down…\pDock three, at WRACKFORD PORT? The water's gone flat and strange?\pGet everyone up on deck. Now!

> VANE: That's the storm reaching for the shore. I have to go.\pDown there, keep off the lower steps. Please.

[Stage: VANE leaves by the existing exit movement and is removed.]

> RUSK: Dock three… I put CAL on that shift. His kid's waiting for him at the ferry.\pThose old tide machines worked. I knew they worked.\pI signed anyway. We hadn't had a full week's pay since March.

[Stage: RUSK leaves as today and is removed. Set both flags. Restore the follower.]

#### The copy, repeatable (`MeridianBellmouthSluice2F_CarbonCopy`, after the scene)

> The copy reads WRACKFORD PORT, DOCK THREE.\pThe record book above it still says SCRAP.

Before the scene, the copy is just a sign (the trigger plays the scene first):

> A copy of a shipping list, tucked under the record book.

#### Window (`MeridianBellmouthSluice2F_Window`)

- Before the scene: unchanged.
- After the scene:
  > Boats slide out of the harbor one at a time.\pFar beyond them, the dark wall of cloud hasn't moved.

---

## Task 5: Badges 5 and 6

### Wrackford barge deck: `MeridianSalvageBargeDeck` (scene 3, first half)

The deck beat plays when the player first steps onto the deck from the gangplank, while `FLAG_MERIDIAN_BARGE_DEVICE_READ` is clear. It has no saved milestone of its own, so it may replay on a later visit before the booster is stopped. That's fine: it is short and never blocks. Guard it with a temp var so it plays once per visit. Hide the follower first and restore it after.

[Stage: a white flash (screen flash). A short low hum. Three Wingull objects glide down from the top of the screen and land in odd spots: one on a crate, one on the railing, one in the middle of the deck. Each gets a "?" emote. No cries.]

> A flash from out at sea! A few Wingull glide down onto the deck and land in all the wrong places.\pThey look around like they've forgotten which way is home.

[Stage: the three Wingull stay on the deck until `FLAG_MERIDIAN_DOCK_LOGS`, then are gone. They can be talked to.]

Deck Wingull, talked to (any of the three):

> WINGULL is staring the wrong way, out to sea. It opens its beak.\p…\pNo sound comes out.

#### Deck crew

- HOB, after battle (replaces "Today I carried the same locked box three times."):
  > I joined to haul scrap. Today I carried the same humming box three times. It's down in the hold now.\pI don't like that hum. My Magnemite doesn't either.
- HOB intro (replaces "since breakfast", keeps the joke):
  > We've been told to stand by this crate since breakfast. How about we do something while we're still awake?
- Deck sign (`ReturnSign`) is unchanged.

### Wrackford barge hold: `MeridianSalvageBargeHold` (scene 3, second half)

Milestone: `FLAG_MERIDIAN_BARGE_DEVICE_READ`. The interaction stays where it is (`MeridianSalvageBargeHold_Device`), so nothing can be skipped.

#### BRECK

- Intro (unchanged words except the night, which is fine): `That sound went right through my bunk last night. They told me to keep people out till the shift changed.\pThat's you, I'm afraid.`
- Lost: unchanged.
- Won (replaces the depth gauge line):
  > BRECK shoves the crates aside.\pBRECK: They told us it was for measuring the water. I grew up on boats.\pThat thing's no measuring tool. Listen to it!

#### The booster (`MeridianSalvageBargeHold_Device`)

- Before BRECK is beaten:
  > The crew still has the machine under guard.
- After BRECK, before the milestone (the scene):

[Stage: a rising hum loop or repeated low sound. Small `ShakeCamera`.]

  > A metal box is bolted to the hull, humming louder and louder. A sign on the lid reads:\pBOOSTER. FULL POWER AT THE BELL.\pIt's about to run another full-power hour, like the morning the birds went quiet!

  > You yank the thick cable out of the box!

[Stage: a hard switch sound, then the hum winds down to silence.]

  > The hum winds down and stops.

[Stage: muffled, from above.]

  > Up on deck, you can hear {RIVAL} shouting.\p{RIVAL}: Everybody off the barge! Single file! Yes, you too, Mister Magnemite!

  > A paper strip hangs out of the box. One time is printed over and over: 05:40.\pThen nothing for a whole hour.\pYou tear off the strip and head for DRY DOCK, where {RIVAL} took the crew.

  Then set the milestone as today.
- After the milestone, before `FLAG_MERIDIAN_DOCK_LOGS`:
  > The booster sits cold and silent. {RIVAL} is waiting at DRY DOCK with the crew.
- After `FLAG_MERIDIAN_DOCK_LOGS`:
  > The booster sits cold and silent. Nobody's turning that back on.

#### GANN

Unchanged.

### Wrackford Dry Dock: `MeridianDryDock`

#### Signs

- `MeridianDryDock_Berth`:
  > DRY DOCK\pDock three is below the crane. Board by the gangplank.
- `MeridianDryDock_Device`, before `FLAG_MERIDIAN_DOCK_LOGS`:
  > A new cable runs under the dock and disappears into the barge.\pThe gangplank is just past the end of the pier.
- After `FLAG_MERIDIAN_DOCK_LOGS`:
  > The cable leads into the barge. The booster on the other end has gone cold.
- Crane (`Hoist`) and warehouse door: unchanged.

#### The rival (`MeridianDryDock_Finn`)

Before `FLAG_MERIDIAN_BARGE_DEVICE_READ`:

> {RIVAL}: You made it to dock three! I brought all my old tide records. Rockruff carried one. It's a little damp.\pSee that cable running into the barge? It's been humming since I got here, and the crew won't let me near it.\pYou go find out what it's hooked to. I'll keep watch. If anything goes wrong, I'm coming in!

After the milestone, before the battle (the page tear; replaces the canister line):

> {RIVAL}: You did it! I got the whole crew off. Even the Magnemite.\pIs that the strip off the booster? Let me see…\p05:40. Then nothing for a whole hour.

> {RIVAL}: That's the same hole as in my notebook. Look, right here. I wrote: The Wingull have moved on. Nothing to worry about.\pI was so sure. I wrote it down, so it had to be true…

[Stage: the rival faces away for a moment. A paper sound if one fits.]

> {RIVAL} tears the page out of the notebook.

> {RIVAL}: There. No more trusting the notebook over my own eyes and ears.\pOh! Speaking of eyes. Look who got bigger while you were down there!\pPIP evolved! Still not a peep, though.\pBattle me, {PLAYER}? I need to clear my head.

Battle (`TRAINER_MERIDIAN_FINN_DRYDOCK`, no intro). Rival-loses text (`MeridianDryDock_FinnLost`):

> Ha! Head's clear. PIP, you saw that, right?

After the battle (the mother's first radio call; replaces "I'll leave a copy for RENN before anyone comes for that canister."). Set `FLAG_MERIDIAN_DOCK_LOGS` at the end, as today.

[Stage: a radio crackle. If there's no radio sound, use a short static-like sound effect twice.]

> The radio in the crane cab crackles.

> MOM: …this is the SEA LARK, calling SEABELL… Can anyone hear me?

> {RIVAL}: That's your mom! {PLAYER}, quick, over here!

> MOM: The weather out past HUSH TRENCH has gone strange. Storm clouds everywhere, all bunched up into one big wall. We can't get around it.\pWe're safe. We'll wait for a gap. Tell JUNE not to worry, and tell {PLAYER}…

[Stage: static. Silence.]

> {RIVAL}: She's gone. Just static.\p…Hey. She said she's safe. And I made her a promise, remember? I'm looking after you. That's not changing.\pI'll leave a copy of the strip for RENN. Head west back to WRACKFORD PORT. RENN's GYM is uphill from the dock.\pThe GYM crank should be unlocked once I send word.

After `FLAG_MERIDIAN_DOCK_LOGS` (repeatable):

> {RIVAL}: I'm keeping that radio on, in case your mom calls back.\pHead west back to WRACKFORD PORT. RENN's GYM is uphill from the dock.

### Copperhold: `MeridianCopperhold` (scene 4, outside)

Milestone: `FLAG_MERIDIAN_COPPERHOLD_FEED_RESTORED`. Windows are dark until it is set (tiles in commit 7e7e6363; Sol rebuilds them on load).

#### The rival (`MeridianCopperhold_Finn`), with a lantern

Before the power is back. If the builder adds two kid NPCs beside the rival (little boy and little girl, new appended IDs, shown only until the milestone), these are their lines.

> {RIVAL}: {PLAYER}! Over here! Mind the step, it's really dark.\pThe SLUICE crew cut the whole city's power to keep their signal towers running. Everything's on backup power!\pThese two got stuck on the tram when it stopped. I'm walking them home. Hold the lantern up high, you two!\pThe power station is at the east end of the street. If anybody can get those lights back on, it's you. Go!

- Kid 1 (little girl):
  > {RIVAL} says the dark is just the day with its eyes shut.\p…I don't think that's true.
- Kid 2 (little boy):
  > Is the tram going to fall down? {RIVAL} says trams can't fall down.\p{RIVAL} also tells a lot of jokes, though.

After the power is back, before `FLAG_BADGE06_GET` (kids gone home):

> {RIVAL}: Did you see the lights come on? One house at a time! The kids cheered so loud.\pThey're home safe. Now go win that BADGE. I'll cheer even louder than they did!

After `FLAG_BADGE06_GET`:

> {RIVAL}: The kids made me a medal out of a bottle cap. Best one I've ever won.\p…Don't tell HALDA.

#### Townsfolk in the dark (before the milestone only; after it, today's lines)

- `MeridianCopperhold_RelayCrew`:
  > They told us to cut the city's power and keep quiet about it.\pMy own house is dark, kid. My tea's gone cold, too.
- `MeridianCopperhold_LaneWoman`:
  > The whole city's on backup power. Just the Pokémon Center and a few street lamps.\pMy kids are scared of the dark. …So am I, a little.
- `MeridianCopperhold_TramFan`:
  > The tram stopped halfway up the hill! With people on it!\p…Okay, they all climbed down. But still!

#### Tram switches (plain words; replace "relay" and "substation")

- `MeridianCopperhold_Tramkeeper`, before the milestone:
  > The tram's dead. The whole city is. Check the power station at the east end of the street.\pTurn their room power back on first. Then they can send power to the city.
- Tramkeeper, power back, switches not all set:
  > Hear that hum? The power's back!\pNow reset all three tram switches.\pThey're by the Pokémon Center, by the tram, and east past the station.\pThen step through the red door.
- Tramkeeper, switches all set and after the Badge: unchanged.
- `RelayOne/Two/Three`, no power:
  > The switch won't click in. No power is coming from the power station.
- Set already: `WEST SWITCH\pPower is steady.` / `STATION SWITCH\pPower is steady.` / `EAST SWITCH\pPower is steady.`
- Setting it: `The west switch clicks into place.` / `The station switch clicks into place.` / `The east switch clicks into place.`
- `LowerStation`, out of service:
  > HILL TRAM\pOut of service. Reset all three tram switches to restore power.
- `HqGateSign`:
  > SLUICE SIGNAL STATION\pCrews only.\pCrews go home once the city's power is back.

### Copperhold Relay HQ: `MeridianCopperholdRelayHq1F` and `B1F` (scene 4, inside)

#### 1F

- DREW, before the milestone (replaces "There's a worker waiting on room power. The same panel runs the street feed."):
  > Take the stairs. There's a worker stuck down there with no lights. The same panel runs the city's power.

#### B1F, RUSK

Before the battle (`RuskBattle`, replaces the "inspectors" line):

> RUSK: {PLAYER}. I should've known it'd be you.\pVANE says every signal tower stays on. The towers need more power than we've got, so I took the city's.\pThe whole city's sitting in the dark because of me. I don't like it. But if the towers drop, that storm drops on all of us.\pSo let's get this over with.

After the battle:

> RUSK: All right. The console runs the room and the city's power. Put the room back on first.\pI want my crew out before you touch anything else.

Talked to before the panel: unchanged (`Use the console by the generator. Room power first, for my crew.`).

#### Power panel

- Room power: unchanged (`POWER PANEL\pROOM POWER: OFF.\pYou switched the room power back on.`). The worker lines are unchanged.
- RUSK after the worker leaves:
  > RUSK: He's clear. Now send the power back out to the city.
- City power (`RestoreStreetFeed`, the scene):
  > POWER PANEL\pROOM POWER: ON.\pYou sent the power back out to the city!

[Stage: cutaway to Copperhold at the tram station. The dark windows light up one house at a time, in the order in Sol's tile note, with a small click sound for each. The rival and the kids, if present, are seen cheering. Then back to B1F. If a cutaway isn't safe here, play the lights on the next load of Copperhold instead, once, with the same text.]

  > Up in the city, one window flickers on. Then another.\pThen the whole street lights up, one house at a time.

- The record, now one line (replaces the "SUBSTATION POWER LOG" box):
  > POWER STATION RECORD\pOne line is blank. The next entry is an hour later.
- RUSK, closing:
  > RUSK: Same blank hour as everywhere else.\pGo on. Get your tram running. And {PLAYER}… tell them I'm sorry about the dark.
- RUSK, repeatable after the milestone:
  > RUSK: The city's lit up again. The towers will have to make do.\pI've got a call to make about CAL's shift. Go on, now.
- The record sign after the milestone (`PowerLog`):
  > POWER STATION RECORD\pOne line is blank. The next entry is an hour later.
- KENT, after battle (replaces "Nobody tells us why the feed's off."):
  > Nobody tells us why the power's off. They just say keep quiet and wait.

### Copperline footbridge: `MeridianCopperline` (scene 5)

Milestone: `FLAG_MERIDIAN_COPPERLINE_RESCUE`. The feather, net, brace and crank steps stay. PIP is a separate Pelipper actor (new appended ID), shown only during the rescue scene. Hide the follower first and restore it after.

#### The rival (`MeridianCopperline_Finn`)

- Step 0:
  > {RIVAL}: {PLAYER}! A young Wingull came down in the storm, out by the bridge! I think it's from SEABELL. One of PIP's flock!\pHelp me look for feathers in the grass?
- Step 1:
  > {RIVAL}: A feather? Try the bank by the crank. Something's caught down there!
- Step 2 question:
  > {RIVAL}: The wind's coming hard off the ridge. Which side should we brace?
- Right choice:
  > {RIVAL}: That's holding! I've got the crank.\pWalk out as far as the good planks go. PIP and I are right behind you!
- Wrong choice: unchanged (`Whoa! Feel that? The gust's hitting the other side!`).
- After the brace, before the rescue:
  > {RIVAL}: I've got the crank! Get as close as the good planks let you.

#### Crank sign (`MeridianCopperline_Winch`)

- After the rescue: `FOOTBRIDGE CRANK\pThe rope is holding tight.`
- After the brace: `{RIVAL} has the handle. The last good plank is just ahead.`
- Before: `FOOTBRIDGE CRANK\pThe handle rattles in the wind.`

#### The rescue (`MeridianCopperline_Recovery`)

> {RIVAL}: Ready? I'm pulling the rope tight!

[Stage: as today: switch sound, the planks redraw, and the Wingull hops to the firm planks. Then the Pelipper actor (PIP) appears by the rival and flies out over the river to land beside the young Wingull.]

> {RIVAL}: Go on, PIP! Call it in!

[Stage: PIP faces the Wingull and gets a "…" emote. No cry. A pause, then a second "…" emote.]

> PIP opens its beak wide.\p…\pNothing comes out. The young Wingull doesn't move.

> {RIVAL}: Come on, PIP… You can do it…

[Stage: PIP turns and flies back beside the rival, head low.]

> {RIVAL}: Hey. Hey, it's okay, buddy. It's not your fault.\p{PLAYER}, it's scared of the wind. Maybe it'll come to you. Go slow.

[Stage: the player steps one tile toward the Wingull. The Wingull hops along the planks to the player.]

> You hold out your hand. The young Wingull wobbles over the planks and tucks itself in against your feet.

> {RIVAL}: You did it! Easy, little one. We've got you.\pI'll run it to the Pokémon Center. PIP, you're on babysitting duty!\pSee you in HIGHMOOR TOWN, {PLAYER}!

[Stage: as today, set the flag and remove the Wingull, the rival and PIP. The weather goes to `WEATHER_SHADE` here instead of sunny (Task 3 table), through `Meridian_StormSky`.]

---

## Task 6: Badges 7 and 8

### Windbreak Mast deck: `MeridianWindbreakMastDeck` (the Mast line)

Milestone: `FLAG_MERIDIAN_LENGTH_MAST_DONE`. The battle and the shutoff stay where they are.

#### BRIGID

Before the battle (replaces "I keep the ridge relays running"):

> I'm BRIGID. I keep the signal towers on this ridge running.\pVANE says if they drop, the storm drops on all of us.\pSo who sent you up here?

Lost text: unchanged.

After the battle, before the milestone (the scene):

> BRIGID: …Fine. Look at this board. One long signal at 05:40, the morning the birds went quiet.\pIt came in from the sea, and we passed it along the ridge. We pushed that storm away from the harbors.\pWe turned that storm inland. I never thought it'd reach the bridge.

[Stage: switch sound, as today.]

> BRIGID pulled the shutoff switch. The mast's hum died away.

[Stage: a Wingull cry, as today.]

> BRIGID: Hear that? A Wingull! I haven't heard one up here in days.

[Stage: BRIGID turns to face south. If it's safe, pan the camera a few tiles south and back. No weather change.]

> BRIGID: …But look. Out there, to the south.

> Far past the ridge, a dark wall of storm clouds stands on the sea. It hasn't moved an inch.

> BRIGID: The mast is off, and the storm is still out there. So we were never the ones holding it back.\pThe main machine must be under HUSH TRENCH.\pHere, take this. I won't need it where I'm going.

(Heat Rock as today, with today's full-Bag line.)

> BRIGID: I'm going up the line to the STORM STATION to see how bad it really is.\pHead east to HIGHMOOR TOWN. CORWIN should be back at the GYM now.

#### Storm board (`MeridianWindbreakMastDeck_Board`)

- Before the milestone:
  > STORM BOARD\pThe line from the sea is still sending its signal.
- After:
  > STORM BOARD\p05:40, one long signal. Direction: out to sea. Mast switched off.

#### VANE's note (`MeridianWindbreakMastDeck_Note`)

Unchanged words.

### Highmoor: `MeridianHighmoor`

#### The rival (`MeridianHighmoor_Finn`)

- Before `FLAG_MERIDIAN_LENGTH_MAST_DONE`:
  > {RIVAL}: The little one's foot is better, but it still can't make a sound. Neither can PIP.\pThere's a signal tower up on WINDBREAK MAST, north of WINDBREAK VILLAGE. I bet it's part of this!
- After the Mast, before `FLAG_MERIDIAN_HIGHMOOR_SURVEY`:
  > {RIVAL}: Listen! Ever since the mast went quiet, the little one can call again! Isn't that great?!\p…PIP still can't, though. Maybe PIP's too close to the big machine. Or maybe it's just shy. Ha…\pPELL's up in the SIGNAL TOWER. See you at the top!
- After `FLAG_MERIDIAN_HIGHMOOR_SURVEY`:
  > {RIVAL}: That green shape… I can't stop thinking about it.\pCOLDRUN next, then the coast. Your mom's out there, {PLAYER}. We're getting close. I can feel it.

#### The young Wingull (`MeridianHighmoor_Wingull`)

- Before the Mast: no cry, and:
  > WINGULL opens its beak wide.\p…\pNo sound comes out.
- After the Mast: play the Wingull cry, then:
  > WINGULL: Kree! Kree-kree!

#### Old sailor (new NPC, appended ID; builder places it near the SIGNAL TOWER path)

- Before `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`:
  > When I was a boy, my granddad told me about the sky dragon.\pWhen a storm grows too big for the sea to hold, it comes down out of the clouds and fights it. Around and around, till the storm gives up.\pJust a tale, of course. …But I keep looking up, all the same.
- After:
  > I saw it! The sky dragon, right over HUSH TRENCH! My granddad was right all along. Ha!

### Signal Tower 3F: `MeridianSignalTower3F` (PELL)

After the tower reading, the survey hand-off (replaces the "raw survey" lines; same flag, same order):

> PELL: I walked out of that shipping office in BELLMOUTH and went back to my notes. Nothing gets erased here.\pYou saw it too, didn't you? A long green shape, circling the storm. My notes caught it the morning the birds went quiet.\pMy grandmother had a tale about that. A sky dragon that comes down to fight the greatest storms. I always thought it was just a bedtime story…

> {PLAYER} took a copy of PELL's notes.

> PELL: The east gate is open. Take CLOUDSTEP PATH east.\pThe ICEHOUSE in COLDRUN VILLAGE writes everything down by hand.\pAnd if anyone can make sense of that storm, it's IONA, the CHAMPION. She charts the sea currents.

After `FLAG_MERIDIAN_HIGHMOOR_SURVEY` (replaces "Ask at the ICEHOUSE if their logs are missing that same hour."):

> PELL: Take CLOUDSTEP PATH east to COLDRUN VILLAGE.\pThe ICEHOUSE keeps its records by hand. See if their water kept flowing through that hour.

Other PELL branches: change "ridge relay" to "ridge signal tower" only.

### Signal Tower 4F: `MeridianSignalTower4F` (scene 6)

Milestone: `FLAG_MERIDIAN_LENGTH_TOWER_OBSERVATION`. The rival is here (new appended object), visible while `FLAG_MERIDIAN_HIGHMOOR_SIGNAL` is set and the milestone is not. Hide the follower first and restore it after. Rain or thunder only inside the cutaway, then back.

#### The rival, talked to before the reading

> {RIVAL}: Made it! I took the stairs two at a time. Don't tell my legs.\pPELL says the storm needle's on that computer. Go on, you read it. I'll hold my breath.

#### The reading (`MeridianSignalTower4F_Bearing`, the scene)

> The needle swings past the harbor and stops. It's pointing straight at HUSH TRENCH.

> {RIVAL}: HUSH TRENCH… That's where the storm wall is. Quick, look out the window!

[Stage: cutaway outdoors, looking south. The storm wall; then the Rayquaza flyover reused, with extra moves so it visibly circles. Wind sound, no battle. Fade back to 4F.]

> Far to the south, the storm wall fills the sky. It's bigger than before.\pHigh above it, something long and green is circling, around and around.

> {RIVAL}: Whoa… What IS that? It's huge!\pIt's going around and around the storm, like it's keeping watch.\p…Okay. That's going in the notebook. Under: things nobody will believe.

[Stage: radio crackle.]

> The tower radio crackles.

> MOM: …SEA LARK, calling anyone on the coast…\pThe wall keeps creeping closer. The sea's so rough now. We can't go forward, and we can't go back.\p{PLAYER}, if you can hear me… I'm all right. I'm coming home. I promise.

[Stage: static, then silence.]

> {RIVAL}: …She promised. So she's coming home. That's how promises work.\pRight! Go show PELL where the needle points. Race you down!

[Stage: the rival runs to the stairs and is removed. Set the milestone. Restore the follower.]

#### Repeatable

- Bearing, after the milestone:
  > STORM BEARING\pThe needle still points at HUSH TRENCH.
- Window (`MeridianSignalTower4F_Windows`), after the milestone:
  > Far to the south, the storm wall fills the sky.
- Window before: unchanged.

### Storm Station 1F: `MeridianStormStation1F` (scene 7, the board)

The three forecast monitors turn red from `FLAG_MERIDIAN_LENGTH_STATION_DONE` on (tiles in 7e7e6363, rebuilt on load). The light-up plays once per visit when the player first steps off the stairs from 2F after the milestone: left monitor, middle, right, each with an alarm-like beep.

> Downstairs, the forecast screens flash red, one after another.

#### Forecast signs

- West, before:
  > COASTAL FORECAST\pHarbor stations all report clear water.
- West, after:
  > COASTAL FORECAST\pRED: SEABELL. RED: WRACKFORD PORT. RED: BELLMOUTH.\pThe storm wall is spilling over the coast.
- Center, before:
  > STORM TRACKS\pEvery storm bends out to sea before it reaches land.\pEvery track stops over HUSH TRENCH.
- Center, after:
  > STORM TRACKS\pAll the tracks have joined into one red wall, between HUSH TRENCH and the coast.\pA tiny boat mark sits on the far side of it: SEA LARK.
- East, before (replaces "PRESSURE HISTORY"):
  > STORM STRENGTH\pThe storm over HUSH TRENCH keeps growing. The oldest storm on the board is still there.
- East, after:
  > STORM STRENGTH\pOff the chart.

The four crew trainers are unchanged.

### Storm Station 2F: `MeridianStormStation2F` (scene 7, VANE)

Milestone: `FLAG_MERIDIAN_LENGTH_STATION_DONE`. Before-battle and battle texts are unchanged.

After the battle, before the milestone:

> BRIGID: We kept each harbor clear. I thought that was the whole job.\pThat board scares me. Every storm we sent out is still there.

(VANE arrives, as today, when `FLAG_MERIDIAN_LENGTH_VANE_STATION_SEEN` is clear.)

> VANE: BRIGID.\pI counted the boats. I never counted the storms.

> VANE: The machine can't hold it much longer. The wall's already spilling over the coast.

> BRIGID: And it's sitting right between the boats at sea and home. As long as that machine holds it up, nobody gets through!

> VANE: …I know.\pGo home, BRIGID. I'll go down to the trench.

(VANE leaves as today.)

> BRIGID: I'll have the crew open FROSTLINE TRAIL.\pIt runs east to COLDRUN VILLAGE.\pTake my storm log. Whoever charts the sea currents will know where to look.

The received line and the rest are unchanged.

#### Instruments

- West (replaces "RELAY RETURN"):
  > SIGNAL RETURN\pHUSH TRENCH. Same direction on every channel.
- East (replaces "Every relay is down. The pressure…"):
  > INSTRUMENT LOG\pEvery signal tower on the ridge is off. The storm over HUSH TRENCH is still growing.

### Coldrun Icehouse: `MeridianColdrunIcehouse` (the thaw)

Milestone: `FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG`, still before PETRA. The two reading spots become frozen water gates, same order, same `VAR_TEMP_1` steps. On each thaw: a crank or crack sound and a small `ShakeCamera`. If Claude later adds a staged ice and water tile pair, swap it there too; until then, sound and shake only.

#### MINA

- First talk (step 0 → 1):
  > MINA: Oh, thank goodness, a helper! The cold off that storm wall froze both of my water gates solid.\pNothing's flowing, and the ice is piling up on the GYM stairs.\pThe upstream gate is on the north wall. Crank it hard and the ice should crack. Then do the downstream gate by the exit.
- Step 2 (one gate done):
  > MINA: One down! Now the downstream gate by the exit.
- Step 3 (both done; sets the milestone):
  > MINA: Listen to that water! You did it!\pHere, take a copy of my hand log, too. I write the water flow down every hour, by pencil. VANE's machine can't touch a pencil.\pIt says the water kept flowing right through that missing hour. Show PETRA.\pAnd set the WINTER INTAKE panel by the GYM stairs, and the ice on them will melt.
  > {PLAYER} took a copy of MINA's hand log.
- After the milestone: unchanged (`Set the WINTER INTAKE panel by the GYM stairs. And don't lose the log. Paper doesn't grow back like ice does.`).

#### Upstream gate (`MeridianColdrunIcehouse_Upstream`)

- Before MINA:
  > UPSTREAM GATE\pFrozen solid. Ask MINA about it.
- Step 1 (the thaw):
  > You lean on the frozen crank. Creak… creak… CRACK!\pThe ice splits, and water rushes through the upstream gate!
- Done:
  > UPSTREAM GATE\pWater is flowing freely.

#### Downstream gate (`MeridianColdrunIcehouse_Downstream`)

- Before the upstream gate:
  > DOWNSTREAM GATE\pFrozen solid. Start with the upstream gate on the north wall.
- Step 2 (the thaw):
  > You heave on the second crank. CRACK!\pWater pours through the downstream gate. You can hear it running all through the icehouse.
- Done:
  > DOWNSTREAM GATE\pWater is flowing freely.

---

## Task 7: finale

### Crown Landing: `MeridianCrownLanding`

#### The rival battle (optional, sight trainer `TRAINER_MERIDIAN_FINN_CROWN`)

Intro (`MeridianCrownLanding_FinnIntro`):

> {RIVAL}: There you are! PETRA said you'd be right behind me.\pSee those boats? All tied up. Nobody's going out in this.\pBut you are, aren't you? Then I need to know you're ready. Battle me, for real this time!

Rival-loses text (`MeridianCrownLanding_FinnLost`):

> Ha… Okay. You're ready. You're really ready.

After the battle, before `FLAG_MERIDIAN_TRENCH_CLEARANCE`:

> {RIVAL}: Take MINA's log to IONA. Her CHART HOUSE is down by the dock.\pI'll be right behind you. …Probably.

From `FLAG_MERIDIAN_TRENCH_CLEARANCE` until the reunion, the outside rival is hidden (the rival is at the CHART HOUSE radio).

After `FLAG_MERIDIAN_PIER_REUNION_SEEN` (replaces the Pelipper line; the KYOGRE and GROUDON branch stays first, with "gauge" changed to "tide machine"):

> {RIVAL}: Listen to PIP! It won't stop calling. Loudest bird on the whole coast. Told you!\pSee you at the LEAGUE gate, {PLAYER}. Our battle's just for fun now. Promise kept.

#### Other Crown Landing lines

- Patrol (`TrenchPatrol`):
  > PATROL: Hold up! Nobody heads out to HUSH TRENCH without a pass.\pIONA can give you one. She's in the CHART HOUSE.
- Avenue sign: `MARKET AVENUE\pPOKéMON CENTER and LATE MARKET on the high road.\pCHART HOUSE down by the dock.`
- Dockhand, after the pass: `IONA gave you a pass for the trench? Then you'll need to swim it. Nothing that floats is going out there.`
- Ferry notice, Fisher, Deckhand, Walker and the rest: unchanged.
- Town Wingull (`_OwWingull`): same silent rule as Seabell until the shutdown.

### Crown Landing Chart House: `MeridianCrownLandingChartHouse` (scene 8)

Milestone: `FLAG_MERIDIAN_TRENCH_CLEARANCE`. This plays whether the player beat the rival, lost, or skipped the battle. Indoors, the storm is thunder sound and screen flashes only; no weather change. Hide the follower first and restore it after. The rival is a new appended object in the CHART HOUSE, visible from the milestone until `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`.

#### IONA, the pass (replaces both first-visit boxes)

> IONA: {PLAYER}? PETRA wrote to say you were coming.\pCome closer. Let's see MINA's log in the lamplight.

> IONA: Here's the hour every other machine lost… But MINA's water kept running.\pAnd on my chart, that's the hour the storm wall started growing over HUSH TRENCH.\pThe old weather station still stands over the trench. VANE's machine must be under it.

> IONA: The patrol wants to wait for calm water. There's no time for that. I'm giving you a pass for HUSH TRENCH myself.

(Set the milestone.)

> {PLAYER} received IONA's pass for HUSH TRENCH.

[Stage: thunder sound, a white flash, a small `ShakeCamera`. Then a radio crackle.]

> Thunder rolls over the harbor. The CHART HOUSE radio crackles.

> MOM: …SEA LARK to CROWN LANDING… Can anyone hear me?\pThe storm wall's right on top of us. We can't wait any longer. We're coming home through it.\pWe can't see the rocks. Is anyone there to guide us in?

[Stage: the door opens and the rival runs in, to the player's side.]

> {RIVAL}: That's her! That's the SEA LARK!

> IONA: The wall's already spilling over the coast. As long as that machine holds it up, the SEA LARK can never get through.\pIt has to be switched off, {PLAYER}. Today.\pAnd someone has to talk her in, rock by rock.

If `TRAINER_MERIDIAN_FINN_CROWN` is defeated:

> {RIVAL}: You beat me fair and square out there. You're ready. I'm…\p…I'm not.

Otherwise (lost or skipped):

> {RIVAL}: We never got our battle. …Maybe that's good. Because I'm…\p…I'm not ready.

Then, for everyone:

> {RIVAL}: I promised your mom I'd look after you. But out there? In that? I can't, {PLAYER}. My knees won't even stop shaking.\p…But I CAN do this. I've counted every boat on this coast since we were little. I know them all by name.\pIONA, give me that radio. I'll talk her in.

> IONA: …All right. It's yours.

[Stage: the rival steps to the radio and faces it.]

> {RIVAL}: SEA LARK, this is CROWN LANDING. It's {RIVAL}. Yes, THAT {RIVAL}! Keep the lamp on your left and listen to me…

[Stage: the rival half turns to the player.]

> {RIVAL}: Go, {PLAYER}. Switch that machine off. I've got your mom. That's a promise.

Then IONA's direction line (today's, plain words):

> IONA: HUSH TRENCH is out past the lamp.\pSee how its beam lays a line across the water?\pFollow it out to the stones in a line. Keep close to the stones. They mark calm water.

#### Repeatable, until the shutdown

- The rival at the radio:
  > {RIVAL}: …steady, SEA LARK, steady… Go on, {PLAYER}! I've got this!
- IONA: the direction line above.

#### BRIGID's log (`MeridianCrownLandingChartHouse_BrigidLog`)

- Before the shutdown:
  > IONA: Let me see BRIGID's log.\pLook here. Those storms never blew out. Every one turned toward HUSH TRENCH.\pFollow the lamp past the dock. Keep close to the stones.\pHere, for the swim out.
- After the shutdown: unchanged.

#### Clerk

- After the shutdown, before `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN`: not reachable any more (the arrival is set at the switch). Leave it.
- After `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN`:
  > Did you see it? A green dragon came down right through the storm! IONA's out by the lamp. She'll want to hear all about it.

### Drowned Gauge 1F: `MeridianDrownedGauge1F` (scene 9, entry cutaway)

Milestone: `FLAG_MERIDIAN_DROWNED_GAUGE_ENTRY`. Hide the follower first and restore it after.

> RUSK: {PLAYER}! I sent the crew home. Well, most of them. A few won't leave until the pumps stop.\pI'm through fighting. And listen. Hear that?

[Stage: radio crackle.]

> RUSK's radio crackles. It's tuned to the harbor.

[Stage: cutaway to the CROWN LANDING CHART HOUSE: the rival at the radio, rain on the window (flash and thunder only, indoors). Fade back.]

> {RIVAL}: …SEA LARK, rock on your right, about a boat's length. Ease left. Easy… Good! You're doing great!\pFour more rocks, then the reef gap. I've counted them since I was six. Trust me.

> RUSK: Your friend's good at that.\pThe high water will carry you to the far stairs. Once you're across, drain the wells from the other pump.\pThere's a door down there you'll never see with the water up.

Repeatable RUSK line: unchanged.

### Drowned Gauge B2F: `MeridianDrownedGaugeB2F` (scene 9, the switch)

Milestone: `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`, which now also sets `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN`. Hide the follower first and restore it after. Rain and thunder only inside the scene.

#### VANE

First meeting (`FLAG_MERIDIAN_VANE_INTRO_SEEN` clear; replaces the "05:40 yesterday" speech):

> VANE: Ah, {PLAYER}! Come in, come in. Listen…\pHear that hum? That's the storm machine, holding the whole wall back. Every storm I ever pushed away is in it.\pI know it's spilling over. I know. But every day it holds, more deckhands get home for breakfast.\pWhen I was small, I'd wait on the dock for my father's boat. Hours and hours, I waited…\pAnd you want me to switch it off, with boats still out there? Then show me you know what you're asking!

Rematch line and lost text: unchanged.

After the battle:

> VANE: Ha… My father used to listen for Wingull. Their calls told him how close he was to shore.\pThe SEA LARK can't get through that wall, can she? Not while I hold it.\p…Go on, then. You pull it.

After the battle, talked to again: unchanged (`Go on. The switch is right there. I won't stop you.`).

#### The switch (`ShutdownConsole`)

- Locked: unchanged.
- Ready:
  > The switch is marked STORM MACHINE.\pCut the power?
- After:
  > The storm machine is silent.

#### The shutdown scene (`CutPower`)

[Stage: switch sound. Set the milestone. Open the shutter as today. The music stops.]

> The hum stops.

[Stage: a beat of silence. Then thunder, a hard `ShakeCamera`, three white flashes.]

> Far above, the storm wall cracks open with a roar!

> VANE: It's breaking… all at once. Just like I feared.

[Stage: `special MeridianPlayRayquazaDescent`, with lightning around it. Set `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN`.]

> A huge green dragon dives into the heart of the storm. Around and around it goes, and the storm comes apart in its coils.

> VANE: …The sky dragon. My father's old tale.\pIt's real.

[Stage: cutaway to the CROWN LANDING pier. The sky is clearing. The rival stands at the edge with PIP (the Pelipper actor). PIP opens its beak, and the full Pelipper cry plays.]

> On the pier at CROWN LANDING, PIP opens its beak…

> PIP: Peli-PEEEER!

> {RIVAL}: PIP! PIP, you did it! Listen to you!

[Stage: several Wingull cries from off screen. Boat lights appear on the water one at a time (small sparkle or light objects, or flashes on the sea).]

> Out over the water, the flock calls back. One by one, boat lights appear on the sea, heading home.

> {RIVAL}: That's eight… nine… ten… and…\pThe SEA LARK! She's through!

[Stage: fade back to B2F.]

> VANE: …Listen. I'd forgotten how far that sound carries.\pI held that storm for weeks. It took you one pull, and a dragon from a bedtime story.\pIONA will be waiting by the lamp in CROWN LANDING. Go on. Somebody there is waiting for you.\pI think I'll take the stairs. I could use the walk.

[Stage: VANE leaves with today's camera move. Restore the follower.]

### Crown Landing, on return: `MeridianCrownLanding` (scene 9b, the reunion)

New flag `FLAG_MERIDIAN_PIER_REUNION_SEEN` (0x9DF), set at the end. It plays after IONA's return lines, from the approach tiles or by talking to IONA. MOM uses Emerald's mom sprite; she and the rival are new appended objects, visible from `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN` until the reunion flag. Hide the follower first and restore it after.

#### IONA's return (replaces today's first box; same flag)

> IONA: {PLAYER}, there you are!\pI watched the storm wall break apart, and something green came down right through the middle of it.\pThen I heard them. Wingull, all the way from the strait!

> IONA: And look who just tied up at the dock.

[Stage: the rival runs up from the pier, MOM walking behind.]

> {RIVAL}: {PLAYER}! You did it! The whole sky just… opened up!\pAnd guess who talked the SEA LARK in, rock by rock?

[Stage: MOM steps up to the player.]

> MOM: {PLAYER}!\p…Look at you. So grown up. And a whole team of Pokémon, too!

> MOM: I heard every word on that radio. {RIVAL} counted the rocks for us all the way in. Didn't miss a single one.

> {RIVAL}: Ha! I've had practice. Remember?

[Stage: the rival turns to face the sea.]

> {RIVAL}: One more boat.

> MOM: That's the one.

> {RIVAL}: See? Promise kept. Cross my heart and hope to fly!

> MOM: I'm going home to SEABELL to see JUNE. Come home soon, sweetie. I want to hear everything.

[Stage: MOM and the rival walk off together and are removed. Set the flag.]

> IONA: The patrol's brought its boat in. Head west through the reef gap.\pVICTORY STRAIT is open. The POKéMON LEAGUE is on the far side.

Repeatable IONA line after the reunion: unchanged (`I think I'll leave the lamp lit a while longer. There are still boats to bring in.`).

### Home: `MeridianHome` (the mother at home)

MOM stands beside AUNT JUNE from `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN` and `FLAG_MERIDIAN_IONA_RETURN_SEEN` on. This uses IONA's return, not the reunion flag, so saves already past IONA's return also get her and her account.

- MOM (repeatable account):
  > MOM: Welcome home, sweetie! Sit, sit. Tell me everything.\p…A storm machine? A sky dragon? And you switched it off yourself?\pOh, my goodness. I'm so proud of you.\pNow go on. The POKéMON LEAGUE won't wait forever!
- AUNT JUNE, after the shutdown and IONA's return (heal unchanged):
  > AUNT JUNE: There, all rested. Your mom hasn't stopped smiling since she got in.\pShe made enough soup for ten people. Don't tell her I said so.
- AUNT JUNE, after the shutdown but before IONA's return:
  > AUNT JUNE: There, all rested. Your mom radioed! The SEA LARK made it to CROWN LANDING.\pGo meet her at the dock, sweetie!

### Victory Strait: `MeridianVictoryStrait` (the flyover, aftermath)

The flyover trigger keys on `FLAG_MERIDIAN_TRANSMITTER_SHUTDOWN`, plays once per visit at most, and never plays the descent. Clear sky. Replaces "Something huge came down on the headland…":

> High above the strait, the green dragon glides toward the mountain peak.

### Cloudbreak Summit

No behavior change, no line change.

---

## Task 8: rival voice (maps not covered above)

The rival's lines in Tasks 4 to 7 already use the new voice. These are the rest of the main story. Postgame rival lines (GULL'S REST, SALVAGE RIG, NEWMOON ISLET, the Rematch Hall) stay as they are, except that "gauge" becomes "tide machine". The wider plain-words sweep of every other map is Neon's draft (plan Task 8), in its own file, for Claude to edit.

### Sedge Flats: `MeridianSedgeFlats`

- Intro (`MeridianSedgeFlats_FinnIntro`):
  > {RIVAL}: {PLAYER}! You beat ISLA? Of course you did. That's going in the notebook too.\pBut forget that. Somebody swapped the paper roll in MY tide machine. My station! I check it every single morning!\pI'm so mad I could chew a rock. Rockruff, don't chew a rock.\pBattle me. I need to let off some steam!
- Rematch intro:
  > {RIVAL}: Another round? I was hoping you'd ask!
- Lost text:
  > Okay… okay. Steam: let off.
- Won (`MeridianSedgeFlats_FinnWon`):
  > {RIVAL}: All right, you win. Fair and square. You get first look at the KILN SHED records. Head east to CINDER QUAY.\pI'm staying right here till that pen moves again. Nobody's touching my station twice!
- After, before `FLAG_MERIDIAN_CINDER_MANIFEST_READ`:
  > {RIVAL}: Take the receipt east to the KILN SHED in CINDER QUAY.\pShh… the pen's about to move. If anyone comes near this machine, PIP and I will… well, PIP will stare at them. Hard.
- After `FLAG_MERIDIAN_CINDER_MANIFEST_READ`:
  > {RIVAL}: They took a working paper roll from here, too? I put my name on this station. I was proud of it.\pI'm going back through my whole notebook. I need to see what I missed.
- Postgame branches: "tide gauge" becomes "tide machine"; otherwise unchanged.
- Sign: `OLD TIDE MACHINE\nUp the short track`

### Wrackford: `MeridianWrackford` (the Fly gift)

- The gift (replaces "I've been running up and down the coast with my gauge records…"):
  > {RIVAL}: {PLAYER}, you beat RENN?\pLycanroc saw you come out and nearly pulled my arm off!\pI've been running up and down the coast so much, a pilot at the dock gave me this so I'd stop wearing out my shoes.\pBut you've got farther to go than me. Here! Don't argue. I promised your mom, remember?
- After giving (replaces "something fly that isn't a Wingull"):
  > {RIVAL}: Try it! Lycanroc wants to see something fly that isn't PIP.
- The how-to-Fly line, the LARCH line, the full-Bag lines: unchanged.

### Wrackford Gym: `MeridianWrackfordGym`

- Replaces "RENN's waiting on a report from berth three.":
  > RENN's waiting on a report from dock three.\pHead east along the dock to DRY DOCK and look for {RIVAL}.

### Coldrun: `MeridianColdrun`

- Before `FLAG_MERIDIAN_COLDRUN_PRESSURE_LOG`:
  > {RIVAL}: I asked around. MINA keeps the ICEHOUSE records by hand, up the terraces.\pBet hers doesn't have any missing pages. …Bet it's frozen, though. Everything here is!
- After it:
  > {RIVAL}: MINA's water kept flowing right through the missing hour. A pencil beat VANE's whole machine! Ha!\pI'm writing that down. With a pencil.
- After `FLAG_BADGE08_GET`:
  > {RIVAL}: Eight BADGES! COLDRUN PASS is open. I'm heading east to CROWN LANDING, and I bet I beat you there.\pLoser buys the Oran Berries!

### League Gate: `MeridianLeagueGate`

The Wingull flyby before the battle stays.

- Before the battle (replaces "Now I wait to hear it again."):
  > {RIVAL}: Hear that? That's PIP! It hasn't stopped since the pier. PIP's loud now.\pPromise kept, so this one's just for fun. One more battle before the LEAGUE?\pHope you're ready!
- Lost text:
  > Hear that, PIP? We came a long way.
- After the battle:
  > {RIVAL}: I still want to win. I think I always will.\pBut I'm glad it was you on the other side. Go on. PIP and I will be cheering. Loudly.
- Repeatable, after `FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN`:
  > {RIVAL}: That green dragon is in my notebook now. Page one hundred and something.\pGo on, {PLAYER}. Go be CHAMPION.
- Repeatable otherwise:
  > {RIVAL}: PIP calls to every Wingull that flies over. I'll be here a while.

### Everything else with the rival's name

Unchanged: Reedbud's gate lines, PELL's Bellmouth lines, the Copperhold Gym lines, the Windbreak bridge-crew line, and IONA's Hall of Fame line. They already fit.

## Task 9: postgame signal (`MeridianLab`)

The main machine is off after the shutdown, so the postgame signal has to come from somewhere else: RUSK's spare parts. Two lines change. Everything else in the postgame stays.

#### VANE's first briefing (`MeridianLab_Vane`, the `else` branch)

Replaces the whole first-visit line:

> VANE: …CHAMPION. I don't blame you for staring.\pI used to tell my crew the sea owed us a living. Some of them believed me. RUSK most of all.\pMy storm machine is quiet now. But RUSK kept the spare parts, and they still send out a little signal.\pHe's sent crews after it, to the DROWNED GAUGE STATION, the COLDRUN ICEHOUSE and the old WRACKYARD works.\pAll three are sealed rooms. …I'm the one who taught them how to open them. That's why I came.

The repeat line (`FLAG_MERIDIAN_VANE_BRIEFING_SEEN`) is unchanged.

#### LARCH, all eight readings (`MeridianLab_Survey`)

Replaces "Now, let me lay them side by side… Hm! I've seen this signal before. There's someone we ought to ask about it.":

> LARCH: All eight readings! You've got a sharp eye, you know.\pNow, let me lay them side by side… Hm! A little signal, on and off. But the storm machine is switched off!\pThere's someone we ought to ask about it.

Chart House clerk, Crown Landing walker, NELL and the League Gate: already right for the new story (Task 7 and 8 lines), no change.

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
- Task 5: Badges 5 and 6 (scenes 3, 4, 5): to come
- Task 6: Badges 7 and 8: to come
- Task 7: finale: to come
- Task 8: rival voice and plain words: to come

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

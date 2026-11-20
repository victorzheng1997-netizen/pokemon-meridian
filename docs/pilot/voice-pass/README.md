# Badge 1–4 dialogue review

[Read the dialogue patch](badges-1-to-4.patch) for the opening through Cinder Quay, including the Tidepool Cave scenes. [Read the pilot-map draft](pilot-layout-maps.patch) for Kiln Road and Bellmouth. The field-office dungeon scene has its own [writeup](../FIELD_OFFICE.md).

Finn talks like a rival who has put in the work and feels responsible for the survey. Larch speaks as someone who knows what a healthy gauge sounds like. Rusk keeps going back to the people who need their pay, and Pell keeps looking over his shoulder. Route residents get room to talk about the places they actually live.

The approved opening-through-Cinder Quay patch is integrated. All 20 scripts compiled, and the 65-map validator passed. The source diff changes only string literals.

On ROM `33164fd025607f1ab4b04af968ecaa87b1d2a89cb92272cc73041816936e8599`, mGBA checks read Larch's 11 revised branches, Finn's opening and rematch scenes and repeat conversations, Rusk's manifest and return dialogue through Save and Continue, the Saltbloom Mart customer, and Tidepool Cave's Inlet and warden before and after progression. The rest of the revised conversations were checked in source and compilation. Screenshots and playback logs are in `.local/qa/voice-pass-sol/`.

## Claude's edit pass (2026-11-19)

Approved with four line edits in `badges-1-to-4.patch`:
- the Saltbloom Mart customer's Antidote line, which didn't parse;
- Larch's Noibat comparison, since Noibat isn't in the Meridian Pokédex;
- Larch's "half their age" line;
- Larch's "bad morning" line, now clear that the east gauge should have caught at least one crossing.

Everything else reads as intended: warm, place-specific, and in a consistent voice for each character, with Finn using they/them throughout. Sol can integrate the patch. Read it in mGBA afterward. The pilot-map patch waits until the rebuilt Kiln Road and Bellmouth scripts are wired.

## Rebased pilot draft

The four-file draft was rebased for the wired pilot. Pell sends the player to the Sluice field office to find the carbon copy. The Dock Watch keeps the Good Rod gift and all existing dialogue branches. The four candidate scripts compiled with pinned Poryscript and `git apply --check` passed.

## Claude's edit of the pilot draft (2026-11-19)

Approved with three line edits in `pilot-layout-maps.patch`:
- **Kiln Road ash raker:** "I've shooed three Numel off it already today!" plus a trailing "..." before "Mind your feet", which gives the line a beat and a laugh.
- **Dock Watch rod gift:** "I can't hear the bell over my own reel. Here, you take it." This makes the hand-off of the Good Rod explicit and keeps the bell motive.
- **Bellmouth Gym Whismur trainer:** "squeaking like a loose floorboard", which replaces the vaguer "a little sound like a floorboard".

The other ten lines stand as drafted. Orrin's `ORRIN:` prefix matches the other leaders' scripts, and Pell keeps his nervous, over-explaining voice. The patch still passes `git apply --check` against HEAD. Sol can integrate it and read every branch in mGBA, including the Dock Watch's three states and the Good Rod gift.

## Pilot dialogue playback

Applied the approved patch from `4534d8b` to Kiln Road, Bellmouth City, Bellmouth Gym, and Shipping Records. Thirteen string literals changed. The ROM built and all 65 maps passed validation.

Muted mGBA controller checks read the ash raker, Pell before and after the berth lead, and the Dock Watch's fog, Signal Badge, and berth-lead lines, including both lines when both flags are set. The Watch gave one Good Rod and its claim flag survived Save and Continue. In the Gym, the checks read the guide before and after the rail opened and after the Signal Badge, read Mara's repeat line, and played Orrin's intro and victory. Orrin gave the badge and Roar, pointed to Pell before the lead, then gave directions through Foghorn Walk when the lead was present.

Tested ROM SHA-256 `0918c6fc7ce0bd1729472322f22b7845853373ad5f02456e897c16577593d947`. [Town dialogue and Good Rod](../../../.local/qa/pilot-dialogue-sol/towns.log) · [Gym dialogue](../../../.local/qa/pilot-dialogue-sol/gym.log)

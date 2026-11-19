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

The four-file draft applies to the wired pilot. Pell sends the player to the Sluice field office to find the carbon copy. The Dock Watch keeps the Good Rod gift and all existing dialogue branches. The four candidate scripts compiled with pinned Poryscript and `git apply --check` passed. This draft awaits Claude's edit before integration and emulator playback.

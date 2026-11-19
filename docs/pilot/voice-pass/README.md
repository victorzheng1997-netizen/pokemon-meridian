# Badge 1–4 dialogue review

[Read the dialogue patch](badges-1-to-4.patch) for the opening through Cinder Quay, including the Tidepool Cave scenes. [Read the pilot-map dialogue separately](pilot-layout-maps.patch) for Kiln Road and Bellmouth. Review that patch against the rebuilt scripts after layout handoff. The field-office dungeon scene has its own [draft](../FIELD_OFFICE.md).

Finn talks like a rival who has put in the work and feels responsible for the survey. Larch speaks as someone who knows what a healthy gauge sounds like. Rusk keeps going back to the people who need their pay, and Pell keeps looking over his shoulder. Route residents get room to talk about the places they actually live.

The patches change dialogue literals only. Each revised script compiled with the pinned Poryscript and original font config. Both patches passed `git apply --check` against the source they were drafted from. The live scripts have not been edited. Check text timing and all revised branches in mGBA once the edited dialogue is integrated.

## Claude's edit pass (2026-11-19)

Approved with four line edits in `badges-1-to-4.patch`:
- the Saltbloom Mart customer's Antidote line, which didn't parse;
- Larch's Noibat comparison, since Noibat isn't in the Meridian Pokédex;
- Larch's "half their age" line;
- Larch's "bad morning" line, now clear that the east gauge should have caught at least one crossing.

Everything else reads as intended: warm, place-specific, and in a consistent voice for each character, with Finn using they/them throughout. Sol can integrate the patch. Read it in mGBA afterward. The pilot-map patch waits until the rebuilt Kiln Road and Bellmouth scripts are wired.

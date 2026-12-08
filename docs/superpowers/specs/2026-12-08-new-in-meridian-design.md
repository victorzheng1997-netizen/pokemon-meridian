# Guide: "New in Meridian" tab, skimmable redesign

**Why (Vic, 2026-12-08):** "the 'New in Meridian' tab in the guide can still be better. Right now its just blocks with a whole paragraph of text." The page should be easy to take in at a glance, for Vic and for the friend who gets the release, most of whom know Emerald.

## Approaches

- **A. Short cards with a picture, tap for more.** One headline and one line per card; the full detail opens on tap.
- **B. "In Emerald → In Meridian" rows.** Clear for Emerald players, but it doesn't fit brand-new things (DexNav, gifts, postgame), so half the page would need another format.
- **C. A plus an "At a glance" strip on top.** Vic picked this (Claude's pick): the headlines take about 10 seconds to read, and every detail is still one tap away.

## Design

**Page, top to bottom:**
1. **Header.** Unchanged.
2. **At a glance.** Eight big tiles, each with a picture, a 2–4 word title and one short line. Tapping a tile scrolls to its card. The strip shows 4 tiles per row on desktop and 2 per row at phone width.
3. **Sections.** Same as today, with the jump bar and numbered headings.
4. **Cards inside each section.** Each card has:
   - a small picture;
   - the headline;
   - one line, about 90 characters at most;
   - a "More" toggle that opens a short list, with one fact per line.

```
AT A GLANCE
[map]  New region     [Pelipper] Storm story  [Fairy] Gen 9 battles  [Exp.Share] Exp. Share
17 towns, 8 Gyms      Get Mom's boat home     Modern rules           On for the whole party
...
1  A new region and story
┌──────────────────────────────────────────┐
│ [icon]  Original peninsula                │
│ 17 towns, 8 new Gyms, a new League.       │
│ ▸ More                                    │
│   • Gyms: Rock, Grass, Fire, ...          │
│   • Each Gym uses an Emerald puzzle: ...  │
└──────────────────────────────────────────┘
```

**Source.** `docs/EMERALD_DIFFERENCES.md` stays the only source. The guide parses it the same way it does today.
- Card: `- **Title:** One short line. <!-- art: KIND NAME -->`
- Detail lines: indented sub-bullets under the card, `  - one fact`. They become the "More" list.
- At-a-glance pick: add `glance` to the art tag, `<!-- art: item exp_share; glance -->`.
- Art kinds:
  - `item` uses `assets/items/<name>.png`;
  - `mon` uses a species sprite;
  - `trainer` uses a trainer pic;
  - `map` uses the town map.

  A build fails if an art tag doesn't resolve. Cards without a tag show no picture.

**Copy.** Rewrite every card into the short form. Keep every fact that's there today, but move the detail into the "More" lines. Use plain words, keep the lines short, and use no em or en dashes.

**Spoilers.** The postgame section stays hidden while spoilers are off, and so do its glance tiles. Glance art and lines must not spoil the story. For example, use PIP or Pelipper for the storm tile, not Rayquaza.

**Glance picks (Claude's call):**
1. New region and 8 Gyms
2. Storm story
3. Gen 9 battles
4. Whole-party Exp. Share
5. Following Pokémon
6. DexNav
7. No HM blockers (Surf and Fly at Badge 5)
8. Every Pokémon on one save (gifts and trades)

## Non-goals

- No new facts.
- No changes to other tabs.
- No change to how the guide is built or installed.

## Checks

- Rebuild the guide.
- Run `browser-sweep.js` in both spoiler modes, with 0 problems.
- Screenshot the tab on desktop and at phone width (375 px).
- Spot-check that every glance tile scrolls to its card, and that "More" opens and closes.
- Install only the guide on the Desktop. No ROM change, so the game doesn't need to close.

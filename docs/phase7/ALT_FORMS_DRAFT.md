# Alternate forms (draft, 2026-12-07)

Status: built in FB58 (2026-12-07), every decision below; what was placed where is in `docs/phase7/VIC_RUN_NOTES.md` under FB58. Vic asked on 12-07 which alternate forms we could add, and said he may want Megas for the postgame.

The engine (pokeemerald-expansion 1.17.2) already has the data, sprites and items for everything below. Using a form costs no new art and almost no ROM space. The work is placing it, wiring how you get it, and checking its evolution.

A form shares its species' Pokédex entry, so the 254-entry regional dex only grows if a form evolves into a species we don't have yet. Those cases are marked **+dex**.

## 1. Regional forms in the wild (main game)

Every species here is already in our dex. The regional form would be a rarer variant beside the normal one, or the only form in its area. Areas are suggestions.

| Form | Type | Where (suggested) | Why it fits | How it evolves |
|---|---|---|---|---|
| Alolan Geodude, Graveler, Golem | Rock/Electric | Copperhold, Wrackyard (rare) | the wired, electric mining town | same as normal (level, then trade) |
| Alolan Grimer, Muk | Poison/Dark | Wrackyard (rare, with Trubbish) | the junkyard | level 38 |
| Hisuian Growlithe, Arcanine | Fire/Rock | Highmoor or Frostline Trail (rare) | rocky, cold highlands | Fire Stone |
| Hisuian Voltorb, Electrode | Electric/Grass | Moor Road or Copperline (rare) | the overgrown relay lines | Leaf Stone |
| Paldean Wooper | Poison/Ground | Sedge Flats (rare, beside normal Wooper) | the marsh | level 20 into **Clodsire (+dex)** |
| Galarian Zigzagoon, Linoone | Dark/Normal | Fogwatch or Foghorn Walk at night | the foggy coast at night | level 20, then level 35 at night into **Obstagoon (+dex)** |
| Alolan Raichu | Electric/Psychic | a Thunder Stone event at Gull's Rest (postgame) | an "island" variant | Pikachu + Thunder Stone in one place only |

Already used on trainers (no change): Alolan Ninetales, Alolan Sandslash, Galarian Darmanitan, Galarian Mr. Mime into Mr. Rime.

Possible extras that would be **+dex** (new species, not just a form): Alolan Vulpix and Sandshrew (Frostline, Coldrun), Galarian Darumaka (Coldrun Pass), Hisuian Sneasel. The trainers above already use their evolved forms, so these would give players their own.

Checks for each one: that evolution keeps the form, that DexNav and the guide show the right form, the trainer legality check, and the availability report.

## 2. Cosmetic forms

| Form | Today | Suggestion |
|---|---|---|
| Lycanroc Midday, Midnight, Dusk | Rockruff already evolves into Midday by day and Midnight at night. Dusk needs the separate Own Tempo Rockruff, which nothing gives yet | add a guide note for Midday and Midnight; Dusk would need an Own Tempo Rockruff gift (for example, postgame) |
| Shellos and Gastrodon, East and West | only the West form appears | East Sea form on the east coast (Fogwatch, Crown Landing), West Sea in the west |
| Flabébé line colors | only the red flower appears | blue, yellow, orange and white flowers at the Clay Ridges Safari or Moor Road |

Low risk: these are presentation only, and none adds a dex entry.

## 3. Megas (postgame)

Megas aren't in Gen 9 battles, so like Battle Bond they'd be a documented exception in `docs/standards/MECHANICS.md`. Postgame only keeps the main game's balance as it is.

### How you'd get them (draft)

- **Mega Ring:** given after the Hall of Fame, for example by Prof. Larch, or by IONA at Crown Landing as thanks for the survey.
- **Mega Stones:** placed around the postgame areas (Gull's Rest, Farwater Shoals, the Ferry Run, the Regi chambers, Newmoon Islet, the Salvage Rig). Some are sold, and some are rewards for rematches.
- **Trainers with Megas:** the Gull's Rest Rematch Hall, the Elite Four and Champion rematches, the rival's Champion-tier rematch (Mega Gardevoir) and the Frontier Brains.

### Megas for species in our dex (all have stones in the engine)

- **Starters:**
  - Mega Greninja and Mega Delphox exist.
  - **Torterra has no Mega.** A Turtwig player would have no starter Mega. Options: accept it, or give Turtwig players an early Mega Stone for another Pokémon in its place.
- **Hoenn and Kanto gift starters:** Sceptile, Blaziken, Swampert, and Charizard (X and Y).
- **Others in our dex:** Abomasnow, Absol (plus Absol Z), Aggron, Altaria, Barbaracle, Camerupt, Chandelure, Dragonite, Excadrill, Froslass, Gallade, Garchomp (plus Garchomp Z), Gardevoir, Glalie, Gyarados, Lucario (plus Lucario Z), Manectric, Mawile, Metagross, Raichu (X and Y), Sableye, Salamence, Scolipede, Sharpedo, Staraptor, Starmie and Tyranitar.
- **To check before promising:**
  - Mega Floette may only work for the Eternal Flower Floette.
  - Mega Rayquaza needs Dragon Ascent instead of a stone.
  - Ash-Greninja (Battle Bond) and Mega Greninja need a test together, since one Greninja can't use both.

### Suggested shape

Not all 35. Pick about 12 to 15 that match the region's themes (coast, cold, industry, ghosts), plus the three starter options. Spread them so each postgame area has one or two.

## Decisions for Vic

1. Which regional forms to add, and whether the **+dex** ones (Clodsire, Obstagoon, Alolan Vulpix and Sandshrew) are welcome.
2. Whether to add the cosmetic forms.
3. Megas: yes or no for the postgame, how many, and what to do about Torterra.
4. Who gives the Mega Ring.

## Vic's decisions (2026-12-07)

1. **Regional forms: yes.** The core set: Paldean Wooper into Clodsire, Galarian Zigzagoon and Linoone into Obstagoon, the Alolan Geodude line, and Alolan Grimer and Muk. That is 8 forms and 2 new dex entries, so the dex goes from 254 to 256. Still open: the optional forms (Hisuian Growlithe and Arcanine, Hisuian Voltorb and Electrode, and Alolan Raichu: 5 forms, no dex change) and the extras that would add dex entries (Alolan Vulpix and Sandshrew, Galarian Darumaka, Hisuian Sneasel into Sneasler: 5 entries).
2. **Cosmetic forms: yes.** East Sea Shellos and Gastrodon, Flabébé line colors, and a Dusk Lycanroc route through an Own Tempo Rockruff.
3. **Megas: all 35 species, postgame only.** About 40 Mega forms in all, because Charizard and Raichu have X and Y and Absol, Garchomp and Lucario have Z forms. Rayquaza Mega Evolves through Dragon Ascent and needs no stone. Mega Floette needs an Eternal Flower Floette, which would have to be a gift. Torterra has no Mega, so Turtwig players pick one stone for another Pokémon when they get the Mega Ring. Ash-Greninja and Mega Greninja need a test together.
4. **Mega Ring: Prof. Larch, after the Hall of Fame.**

Vic added on 12-07: "lets do everything", so the optional forms (Hisuian Growlithe and Voltorb lines, Alolan Raichu) and the extra dex entries (Alolan Vulpix and Sandshrew, Galarian Darumaka, Hisuian Sneasel into Sneasler) are in too. The dex is now 264.

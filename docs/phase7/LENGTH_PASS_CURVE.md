# Length pass curve through Iona

**Vic's chosen option · bosses only · December 4, 2026.** Proposed numbers for approval. This supersedes the full-trainer raise in commit `f596fbb5`. Ordinary trainers keep their FB13 levels, and the new crews, route trainers and juniors keep the Task 2 bands. Renn stays at ace Lv. 34. Only the 13 listed boss parties receive a uniform increase across their existing slots.

## Ace levels and starter forecast

The starter columns are medians at turn one after applying this table to all preceding boss fights. The Share-on median is 1–2 levels above every changed ace. Mira is two levels above the summit rival.

| Boss | Ace before → proposed | Starter, Share on | Starter, Share off |
| --- | ---: | ---: | ---: |
| Renn | 34 → 34 | 36 | 35 |
| Halda | 36 → 38 | 40 | 39 |
| Brigid, Mast | 40 → 45 | 47 | 44 |
| Corwin | 45 → 47 | 49 | 45 |
| Brigid, Station | 45 → 53 | 55 | 51 |
| Petra | 49 → 56 | 58 | 53 |
| Rival, Crown | 50 → 58 | 60 | 56 |
| Vane | 51 → 61 | 63 | 58 |
| Rival, summit | 53 → 64 | 66 | 61 |
| Mira | 54 → 66 | 67 | 61 |
| Anvil | 56 → 66 | 67 | 62 |
| Sable | 58 → 66 | 68 | 62 |
| Liss | 60 → 67 | 69 | 63 |
| Iona | 62 → 68 | 69 | 64 |

## Full party levels in slot order

Brigid's rows use the same provisional species and EXP values as Task 2. The final party and moves are still to be authored. The existing Gen 9 trainer legality checker found **zero problems** for all installed boss parties with the proposed levels substituted in memory. No boss needs a different member for legality because of the level increase. Vanillish crosses Lv. 47 in two parties and remains legal in its authored form. Evolution does not happen automatically in a Trainer party.

| Boss | Pokémon and level changes | Evolution threshold crossed |
| --- | --- | --- |
| Renn | Pelipper 30→30, Lombre 30→30, Palpitoad 32→32, Drednaw 34→34 | None |
| Halda | Flaaffy 32→34, Chinchou 32→34, Magneton 33→35, Dedenne 34→36, Manectric 36→38 | None |
| Brigid, Mast | Castform 38→43, Lanturn 39→44, Pelipper 40→45 | None |
| Corwin | Pelipper 44→46, Corvisquire 44→46, Swellow 45→47, Staraptor 45→47 | None |
| Brigid, Station | Vanillish 43→51, Magneton 44→52, Abomasnow 44→52, Pelipper 45→53 | Vanillish can evolve into Vanilluxe at Lv. 47 |
| Petra | Abomasnow 44→51, Piloswine 44→51, Vanillish 46→53, Froslass 46→53, Walrein 49→56 | Vanillish can evolve into Vanilluxe at Lv. 47 |
| Rival, Crown | Pelipper 47→55, Magnezone 48→56, Roserade 48→56, Gardevoir 47→55, Lycanroc 50→58 | None |
| Vane | Pelipper 49→59, Floatzel 50→60, Ludicolo 50→60, Kingdra 51→61 | None |
| Rival, summit | Pelipper 50→61, Magnezone 51→62, Roserade 52→63, Gardevoir 50→61, Lycanroc 53→64 | None |
| Mira | Sableye 52→64, Banette 52→64, Dusclops 53→65, Mismagius 53→65, Dusknoir 54→66 | None |
| Anvil | Magneton 54→64, Skarmory 53→63, Aggron 55→65, Bronzong 55→65, Excadrill 56→66 | None |
| Sable | Altaria 55→63, Flygon 56→64, Haxorus 57→65, Dragonite 58→66, Salamence 58→66 | None |
| Liss | Mawile 57→64, Azumarill 58→65, Clefable 58→65, Gardevoir 59→66, Sylveon 60→67 | None |
| Iona | Pelipper 58→64, Lanturn 58→64, Drednaw 59→65, Kingdra 59→65, Lapras 60→66, Metagross 62→68 | None |

## Model and checks

- Same FB13 starting point as Task 2b, with Vic's Lv. 33 Frogadier and five teammates after Orrin. It models the remaining full Trainer path, including Moor Road, and eight wild wins per badge leg plus eight across the finale. It uses linked Gen 9 yields, the party's saved EXP and compiled growth tables. The starter takes about half the knockouts and can take more of the available preparation fights to hold parity.
- The starter was highest or tied at every modeled target in all 2,000 draws per Share setting. The central 80% of Share-on arrivals all met the ace gap. Across the full sample, 126 Halda draws and 71 Crown draws put the starter three levels above the ace. In 21 Mira draws the starter tied her ace. These are modeled arrivals. Native pacing and battle results remain untested.
- Rayquaza, rematches and postgame parties retain their existing data. The proposal changes no game files. [ID and initial level reservations](LENGTH_PASS_IDS.md) · [Bosses-only model](../../.local/qa/length/curve-2c.py) · [Results](../../.local/qa/length/curve-2c.log) · [Gen 9 legality log](../../.local/qa/length/curve-2c-legality.log)

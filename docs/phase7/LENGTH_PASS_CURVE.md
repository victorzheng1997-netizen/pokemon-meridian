# Length pass curve through Iona

**Approved by Vic on December 4, 2026 · bosses only.** The League aces step from Lv. 65 to Lv. 69. This supersedes the full-trainer raise in commit `f596fbb5`. Ordinary trainers keep their FB13 levels, and the new crews and route trainers keep the Task 2 bands. The two new Copperhold juniors use the approved Lv. 36–37 band. Renn stays at ace Lv. 34. Each approved increase applies uniformly across the existing party slots. Rowan and Marin use the same level changes at Crown and the summit.

## Ace levels and starter forecast

The starter columns give medians at turn one after applying the approved table, including the two new Copperhold juniors. The Share-on median leads Halda by 3, leads the changed aces from Brigid’s Mast fight through Liss by 1–2, and ties Iona. Mira opens one level above the summit rival.

| Boss | Ace before → approved | Starter, Share on | Starter, Share off |
| --- | ---: | ---: | ---: |
| Renn | 34 → 34 | 36 | 35 |
| Halda | 36 → 38 | 41 | 39 |
| Brigid, Mast | 40 → 45 | 47 | 44 |
| Corwin | 45 → 47 | 49 | 46 |
| Brigid, Station | 45 → 53 | 55 | 51 |
| Petra | 49 → 56 | 58 | 53 |
| Rival, Crown | 50 → 58 | 60 | 56 |
| Vane | 51 → 61 | 63 | 58 |
| Rival, summit | 53 → 64 | 66 | 61 |
| Mira | 54 → 65 | 67 | 61 |
| Anvil | 56 → 66 | 67 | 62 |
| Sable | 58 → 67 | 68 | 62 |
| Liss | 60 → 68 | 69 | 63 |
| Iona | 62 → 69 | 69 | 64 |


## Full party levels in slot order

Brigid's rows use the provisional species and EXP values from Task 2. Her final parties and moves land in later slices. The Gen 9 trainer legality check passed for all 13 changed existing parties, including both rival variants. Vanillish crosses Lv. 47 in two parties and remains legal in its authored form. Evolution does not happen automatically in a Trainer party.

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
| Mira | Sableye 52→63, Banette 52→63, Dusclops 53→64, Mismagius 53→64, Dusknoir 54→65 | None |
| Anvil | Magneton 54→64, Skarmory 53→63, Aggron 55→65, Bronzong 55→65, Excadrill 56→66 | None |
| Sable | Altaria 55→64, Flygon 56→65, Haxorus 57→66, Dragonite 58→67, Salamence 58→67 | None |
| Liss | Mawile 57→65, Azumarill 58→66, Clefable 58→66, Gardevoir 59→67, Sylveon 60→68 | None |
| Iona | Pelipper 58→65, Lanturn 58→65, Drednaw 59→66, Kingdra 59→66, Lapras 60→67, Metagross 62→69 | None |

## Model and checks

- Same FB13 starting point as Task 2b, with Vic's Lv. 33 Frogadier and five teammates after Orrin. It models the remaining full Trainer path, including Moor Road, and eight wild wins per badge leg plus eight across the finale. It uses linked Gen 9 yields, the party's saved EXP and compiled growth tables. The starter takes about half the knockouts and can take more of the available preparation fights to hold parity.
- The starter was highest or tied at every modeled target in all 2,000 draws per Share setting. The approved League step takes priority over the earlier ace-gap target at Iona. The forecast is for full-path play. See the slice handoff for the separate native checks.
- Rayquaza, rematches and postgame parties retain their existing data. Slice 1 installs the approved levels for existing bosses. Brigid's two fights will be wired in their own slices. [ID and initial level reservations](LENGTH_PASS_IDS.md) · [Approved-level replay](../../.local/qa/length/s1/replay-approved-curve.py) · [Results](../../.local/qa/length/s1/approved-curve.log) · [Gen 9 legality log](../../.local/qa/length/s1/legality.log)

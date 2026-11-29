# Eight-Gym expansion curve

Run the model against the prepared engine.

```sh
python3 scripts/level-curve.py --expansion --exp-share off
python3 scripts/level-curve.py --expansion --exp-share on
```

The [route and dungeon inputs](expansion-curve.json) reuse existing and pilot parties where available. Other route and dungeon parties supply species and levels for experience estimates. The [junior parties](expansion-juniors.party) specify abilities and moves for all proposed juniors outside Bellmouth. Bellmouth uses the registered Mara, Rue and Nico teams. The draft teams use the pinned Gen 9 data without custom stats or held items.

## Density and order

| Before | Main routes and trainers | Dungeon and other trainer fights | Gym juniors |
| --- | --- | --- | --- |
| Gemma | Route 1: 5. Route 2: 5. | Tidepool Cave: 2 existing fights | Cole, Ash, Bramble |
| Isla | Tidetop Trail: 5 | Reedbud Pump House: 4 | Taiga, Sorrel, Mallow |
| Tilda | Sedge Flats: 6 | Rival story rematch: 1 | Kit, Pyra, Clay |
| Orrin | Kiln Road: 5 | | Mara, Rue, Nico |
| Renn | Foghorn Walk: 5 | Bellmouth field office: 5. Dry Dock salvage barge: 5. | Leda, Jett, Neri, Cove |
| Halda | Wrackyard: 6 | Copperhold relay headquarters: 5 | Luce, Coil, Mica, Ohm |
| Corwin | Copperline: 6 | | Nila, Finch, Shear, Kite, Eider |
| Petra | Cloudstep Path: 6 | Signal Tower: 6. Coldrun Icehouse contributes wild encounters. | Skye, Elsie, Neve, Ross, Vail |

The route counts target five early trainers and five or six thereafter. The forecast follows the main journey and excludes side routes and destinations after the Glacier Badge. Foghorn Walk's five trainers are optional. The Signal Tower is after Corwin, consistent with his receiver reset and Pell's survey opening Cloudstep Path. This model assumes the expanded Dry Dock report still precedes Renn and the relay headquarters precedes Halda.

## Projected median arrival levels

The pair starts at Lv. 5 after the opening battle with Rowan or Marin. Both variants use the same parties, so the model counts one rival battle at Sedge Flats. The model rotates one participant per knockout and carries experience from each leader into the next stretch. The wild scenario splits eight wins per badge stretch across its default land tables and runs 2,000 samples. Both modeled Pokémon use Medium Slow growth and are eligible to gain experience. The projection omits team changes, catching experience, faints, repeated losses, and bonus experience effects such as traded Pokémon or Lucky Egg. It measures level and experience, with matchup difficulty left to playtests.

| Leader | Ace | Main stretch fights, no wild wins, off | Main stretch fights and eight wild wins, off | Main stretch fights and eight wild wins, on |
| --- | ---: | --- | --- | --- |
| Gemma | 11 | 12/12 | 12/12 | 13/13 |
| Isla | 16 | 15/15 | 16/16 | 18/18 |
| Tilda | 20 | 18/19 | 20/20 | 22/22 |
| Orrin | 23 | 21/21 | 22/22 | 24/24 |
| Renn | 27 | 25/26 | 27/27 | 29/29 |
| Halda | 32 | 29/29 | 31/31 | 34/34 |
| Corwin | 37 | 33/33 | 35/35 | 38/38 |
| Petra | 44 | 37/38 | 39/39 | 43/43 |

- **All main stretch fights, eight wild wins, sharing off** leaves Petra's Walrein five levels above the pair. Keep its Lv. 44 evolution floor. Test the spread first with the expanded trainer route and existing counter options.
- **All main stretch fights, zero wild wins, sharing off** flags Corwin (+4) and Petra (+6) against the better-trained party member. Sharing on brings every leader inside the three-level threshold in this scenario.
- **Required fights only, zero wild wins** flags all eight leaders in both sharing modes. Use the required-only output as a lower bound for a player who skips most battles.
- **All main stretch fights and eight wild wins, sharing on** puts the pair one or two levels above the ace at Gyms 1–7. Test those matchups before adding higher-level trainer parties to the mandatory path.

The expansion-only parties and density inputs are planning data. The model also includes the pilot teams registered on Kiln Road, in Bellmouth Gym and the Sluice field office, and on Foghorn Walk.

# Slice 5B wiring: Crown Landing's hub

Claude wired batch 5B on 2026-11-24 under the extended arrangement, for Sol's audit ([zoning](ZONING.md), [5A](WIRING_5A.md)). All six interiors are native Emerald rooms, copied word for word. The changes are listed per room.

| Map | Index | Layout | Native room | Door in Crown Landing | Contents |
| --- | --: | --: | --- | --- | --- |
| Late market | 101 | 887 | Lilycove Department Store 1F, with the elevator and escalator walled over | (32, 7), warp 4 | Two counters. The first has late-game medicine and balls. The second has X items and a Dusk Stone (Litwick's evolution item). Both are **Sol** placeholders. |
| Tutor house | 102 | 888 | Lilycove Move Deleter's house | (11, 17), warp 5 | The working **Move Deleter**, on Emerald's own script. It's object 1, as the script expects. A resident explains that Meridian's moves are relearned from the Summary screen. |
| Ferry office | 103 | 889 | Lilycove Harbor | (41, 37), warp 6 | The clerk says there are no sailings until the weather settles. The line changes after Iona's clearance. |
| Battle hall preview | 104 | 890 | Battle Tower lobby, with its battle-room warp removed | (47, 27), warp 7 | The receptionist points to the Gauntlet on Gull's Rest after the League. The records board is blank. |
| House A | 105 | 891 | Lilycove House1 | (37, 17), warp 8 | The old lamp keeper. His line changes after the clearance. |
| House B | 106 | 892 | Lilycove House3 | (47, 17), warp 9 | A family waiting on the ferry, and a child who wants to be Champion like Iona |

## Deviation from the zoning

The zoning planned a Move Reminder **and** a Move Deleter in the tutor house. Emerald's Move Reminder charges Heart Scales, which Meridian doesn't have, and Meridian already relearns moves from the Summary screen ([design](../GAME_DESIGN.md)). So the house has the working Move Deleter plus a resident who points to the Summary screen. **Sol** can add a real relearner if the move-relearner config changes.

## Residents

The town gained eight outdoor residents: a shopper on the high road, a lamplighter (who mentions Litwick), a boy outside the battle hall, a fisher on the quay, a deckhand, a girl in the west garden, a hiker by the clinic, and a gentleman who gives directions to Iona. Two of them change their lines after the clearance. With the 5A residents and the 11 interior residents, that's about 22.

## Engine and validator

- **Engine:** layouts 887–892, maps 101–106, their script includes and Continue cells.
- **Validator:** three native quirks are listed as intentional areas: the harbor's upper wall band, House1's back corner, and the space behind the market counter.
- **Result:** pass, 107 maps.

# NPC trades (Phase 7 piece 2, as built 2026-11-30)

Victor asked for eight NPC trades spread across the journey, some of them a route to trade evolutions ([ROADMAP decisions 2 and 6](../ROADMAP.md#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor)). Claude built them on 2026-11-30, taking over Sol's piece. ROM `b7a9edb8d1a526c9`.

## The trades

| # | Trader and place | Wants | Gives | Why this one |
| --- | --- | --- | --- | --- |
| 1 | WREN, the grandparent, LANTERN TOWN east house | Zigzagoon (Route 1) | Machop "BUTTONS" | The only source of Machop (regional #139) |
| 2 | MAREN, REEDCROSS VILLAGE east house | Lotad (Reedcross) | East Sea Shellos "BLUEBELL" | The blue form. Every wild Shellos is West Sea. |
| 3 | MILO, CINDER QUAY crew house, after his Burn Heals | Rolycoly (Lantern Tunnel) | Chinchou "BEACON" | A Surf-locked species arrives early |
| 4 | MERRIT, BELLMOUTH CITY house C, after Badge 4 | Whismur (Kiln Road) | Male Kirlia "SIR WICK", holding a Dawn Stone | The route to Gallade |
| 5 | ODILE, the keeper, FOGWATCH VILLAGE cottage | Electrike (Foghorn Walk) | Duskull "FOGHORN", holding a Reaper Cloth | The route to Dusknoir |
| 6 | TESS, the cable fixer, COPPERHOLD CITY house | Magnemite (Wrackyard) | Horsea "CURLY", holding a Dragon Scale | Early Horsea and the route to Kingdra |
| 7 | BRAM, the foreman, WINDBREAK VILLAGE bunkhouse | Corvisquire (Copperline, 19%) | Machoke "GIRDER" | Evolves into Machamp when it arrives |
| 8 | ANSEL, the keeper, CROWN LANDING house A | Spheal (Coldrun Icehouse) | Graveler "PEBBLES" | Evolves into Golem when it arrives |

- **Requested Pokémon.** Each one is common on the route just before the trader, and its location is named if the player offers the wrong Pokémon. Corvisquire replaced Rookidee, which appears on Copperline only 4% of the time.
- **Levels.** As in Emerald, the Pokémon you receive is the same level as the one you gave. IVs sit around 12–22, which is ordinary wild range, so there is no stat inflation.
- **Natures** suit each Pokémon: Adamant for Machop, Machoke, Graveler and Kirlia, Calm for Shellos, Modest for Chinchou and Horsea, Impish for Duskull. Kirlia's personality value makes it male, so the Dawn Stone works. No trade Pokémon can be shiny.
- **Evolution items.** The traded Pokémon hold the Dawn Stone, Reaper Cloth and Dragon Scale. They aren't hidden, so they meet decision 6. All three are used from the Bag, in line with the item-use evolution rule. That needed `I_USE_EVO_HELD_ITEMS_FROM_BAG` set to `TRUE` in `include/config/item.h`, which Sol caught on 2026-11-30. Before then, Dusknoir and Kingdra stayed unobtainable.
- **Trade evolutions.** The engine runs the trade evolution after an in-game trade, so Machoke and Graveler arrive as Machamp and Golem. The Linking Cord in the Quay Supply still covers the wild ones.

## How it works

- **The trade itself** uses the engine's `ingame_trade` macro. The player picks the Pokémon in the PC storage screen, from the party or a box, then the usual trade scene plays.
- **Before and after.** Until the trade is done, talking to the trader offers it. Afterwards, the trader goes back to their old lines, so story hints stay where they were. Saying NO, or picking the wrong Pokémon, leaves the offer open.
- **Engine data.** There are eight new `INGAME_TRADE_MERIDIAN_*` IDs in `include/constants/trade.h` and their entries in `src/data/trade.h`, both in the patch.
- **Flags** are aliases of Emerald flags that only Hoenn maps Meridian can't reach ever set:
  - the Rustboro, Pacifidlog and Fortree trade flags (`0x99`–`0x9B`);
  - five Hoenn Gym TM receipt flags (`0xA5`–`0xA9`).

  A scan confirmed nothing in `src/`, `data/scripts/` or any reachable map touches them. The Battle Frontier trade flag (`0x9C`) was skipped, because some Frontier maps are reachable.

## Tested in mGBA

Tests are in `.local/qa/claude-p7-trades/trades_check.py` (log `run1.log`), run on the postgame save `rig-nooks.sav`.

**Test inputs:**
- The player is placed in front of each trader by writing the save-block location, saving in-game and Continuing. In the Fogwatch cottage the player then walks up from the door.
- The party is cut to two, and the second Pokémon's species is rewritten to the requested one.

**Results:**
- All eight flags are clear on the old save.
- Every trade completes through the storage screen and the trade scene.
- The Pokémon received is the right species with the right held item: Machop, East Sea Shellos, Chinchou, Kirlia with the Dawn Stone, Duskull with the Reaper Cloth, Horsea with the Dragon Scale, Machamp and Golem.
- Talking to each trader again trades nothing.
- **Duskull level.** Duskull came in at level 54, not 59. Rewriting the species kept the old experience points, and Electrike's growth curve reads them as level 54. The trade used the offered Pokémon's real level, so this comes from the test input, not the game.

**Not tested:**
- offering the wrong species;
- declining;
- picking a Pokémon from a PC box;
- trading away the last party Pokémon, which the engine blocks;
- using the three held items from the Bag;
- a fresh-save run past each trader.

## Left for piece 8

The availability report (`scripts/validate-content.py --availability`) doesn't know about trades yet. Piece 8 should add them, which closes the Machop, Gallade, Dusknoir and Kingdra gaps in `AVAILABILITY.md`.

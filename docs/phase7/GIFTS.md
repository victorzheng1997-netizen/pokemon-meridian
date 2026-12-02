# Gift Pokémon (Phase 7 pieces 7 and 8)

Victor picked the eight gifts in [ROADMAP decision 3](../ROADMAP.md#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor). Lapras was already in the game at the Crown Landing ferry office. Claude built the other seven on 2026-11-30, taking over Sol's piece. ROM `05ba0a82450e24c5` (Beldum at level 5; the other gifts were tested on `0b6d2c6c`).

## The gifts

| Gift | Giver and place | When | Level | Flag |
| --- | --- | --- | --- | --- |
| Treecko, Torchic or Mudkip (choice) | The float maker, Mender's house, REEDCROSS VILLAGE | On reaching Reedcross (about Badge 2) | 10 | `FLAG_MERIDIAN_GIFT_HOENN_STARTER` (`0x863`) |
| Eevee | PETA, drivers' rest, CLAYTURN TOWN | On reaching Clayturn (Badges 3–4) | 15 | `FLAG_MERIDIAN_GIFT_EEVEE` (`0x886`) |
| Larvitar Egg | The foreman, OLD QUARRY ROAD | After the Super Repel, which needs Badge 3 | Egg | `FLAG_MERIDIAN_GIFT_LARVITAR_EGG` (`0x88E`) |
| Lileep or Anorith (Root or Claw Fossil) | UMI, BELLMOUTH MUSEUM | After Badge 4 | 20 | `FLAG_MERIDIAN_GIFT_FOSSIL` (`0x887`) |
| The two unpicked starters | LARCH, SEABELL TOWN lab | After Badge 4 | 15 each | `FLAG_MERIDIAN_GIFT_STARTER_A`/`_B` (`0x884`, `0x885`) |
| Riolu Egg | The host, Hearth House, WINDBREAK VILLAGE | On reaching Windbreak (Badges 6–7) | Egg | `FLAG_MERIDIAN_GIFT_RIOLU_EGG` (`0x88F`) |
| Beldum | IONA, GULL'S REST HEIGHTS | After the League, at her debrief | 5 | `FLAG_MERIDIAN_GIFT_BELDUM` (alias of `0x71`) |
| Lapras | Ferry office, CROWN LANDING | Unchanged | 35 | `FLAG_MERIDIAN_CROWN_LAPRAS_RECEIVED` |
| The two unpicked Hoenn starters | The float maker, Mender's house, REEDCROSS VILLAGE | After the Hall of Fame and the first Hoenn starter gift | 10 each | `FLAG_MERIDIAN_GIFT_TREECKO` / `_TORCHIC` / `_MUDKIP` (`0x13E`–`0x140`) |
| The unpicked fossil | UMI, BELLMOUTH MUSEUM | After the Hall of Fame and the first revival | 20 | `FLAG_MERIDIAN_GIFT_LILEEP` / `_ANORITH` (`0x141`–`0x142`) |
| Ditto | Outside keeper, CLAYTURN DAY CARE | After the Hall of Fame. A waiting Egg takes priority. | 25 | `FLAG_MERIDIAN_GIFT_DITTO` (`0x143`) |

**Curve.** Every gift before the League sits below the next Gym's juniors and well below the starter, so the [starter parity rule](../standards/MECHANICS.md) holds. The base-form starters at 15 are one level short of Fennekin's and Froakie's evolution. Beldum is level 5, as Steven's is in Emerald (Victor, 2026-11-30). Gifts use the engine's default level-up moves. The starter abilities follow the rules below.

**Hints.** After handing over HM02, the rival at WRACKFORD mentions that LARCH asked after the player, until both starters are collected. Eevee's giver points to the stone shops at CINDER QUAY and REEDBUD.

## How the gifts work

- **One flag per gift**, set only after the Pokémon is actually given. Declining, or having no room, leaves the offer open for the next talk. A repeat talk gives the giver's old line.
- **Receiving works as in Emerald:** a fanfare, then "received", then the nickname prompt, then "sent to the PC" when the party is full. The shared scripts are `MeridianGift_Received` and `MeridianGift_GiveEgg` in `MeridianLab/scripts.pory`.
- **Pokémon** go to the party, or to the PC when the party is full. If both are full, the giver keeps the offer open.
- **Eggs** need a party slot, as with Emerald's Lavaridge Egg. If the party is full, the giver asks the player to make room.
- **LARCH's two starters** use one flag each, so a full PC between them can't duplicate the first. Saves made before `VAR_MERIDIAN_STARTER_CHOICE` existed get it settled by the new special `MeridianResolveStarterChoice` (in `credits.c`), using the same Pokédex and party test as the credits.
- **Reedcross and Museum choices** record each individual claim, including the original choice. Continue recovers receipts from the caught record for Treecko, Torchic, Lileep and Anorith, which were exclusive to their gifts. The Mudkip line needs Reedcross origin because Meridian also offered Mudkip from other sources.
- **Peta's Eevee** remains a one-time gift. Bring it or an Eeveelution to the Clayturn Day Care with Ditto to hatch more Eevee for the other evolutions.
- **Flags.** These were unused Emerald system flags outside every range define. The trainer-flag bank starts at `0x8E5` and the Match Call registrations at `0x15C`, so both were avoided. `0x71` is Ruby and Sapphire's Cave of Origin flag: Emerald never sets it, and only unreachable Hoenn maps read it.

## Legacy gift receipts

Continue runs the original flag migration under stamp `0x149`. For Tarn, Pella, Carys and Iven, an old shared bit can represent a gift alone or both the gift and a trainer win. When gift evidence explains that bit, the original migration reopens the optional trainer battle. A save with plausible trainer progress and no gift evidence keeps its recorded win.

The separate receipt repair uses stamp `0x14C`. It checks the Coldrun Ice Stone in the Bag, item PC and on Pokémon in the party, boxes or Day Care. Glaceon's caught record also counts. A Clayturn Ditto or a Reedcross Mudkip, Marshtomp or Swampert in any of those Pokémon storage locations counts for its gift. The repair only sets gift receipt flags and its own stamp. Previously migrated saves keep all trainer defeats and item history. New games start with both stamps set.

## Starter abilities in piece 13

The Seabell choice and Larch's two unpicked gifts always use the hidden ability. Turtwig gets Shell Armor, Fennekin gets Magician and Froakie gets Protean. Only the original Breakwater Froakie gets Battle Bond when it evolves into Greninja. The gift changes apply to newly received Pokémon. Existing Seabell starters retain their saved ability slots.

The Reedcross float maker offers the ability choice on the first gift and on each remaining gift after the Hall of Fame. Treecko can have Overgrow or Unburden, Torchic can have Blaze or Speed Boost, and Mudkip can have Torrent or Swift Swim. Canceling the ability menu leaves the gift available. A full party sends the gift to the PC, with the chosen ability.

Swift Swim replaces Damp in the hidden slot for Mudkip, Marshtomp and base Swampert, bringing Mega Swampert's official rain ability to the whole line. No trainer party requests that slot. Ordinary wild encounters use Torrent, including Super Rod Marshtomp on Route 1. A Tidepool Cave Mudkip can roll slot 2 through DexNav after the species has been caught. Any Mudkip-line Pokémon already in slot 2 now resolves to Swift Swim. [Mechanics and trainer item handling](../standards/MECHANICS.md#approved-starter-ability-exceptions)

The piece 13 mGBA checks exercised all three Lab choices and all unpicked gifts, all 12 Reedcross species and ability combinations across first and postgame gifts, decline and retry, full party and PC, and ordinary and pending-warp legacy Continues on both maps. Old Seabell Turtwig and Fennekin kept Overgrow and Blaze. Mudkip kept Swift Swim through both evolutions, and the evolved Swampert's Speed went from 51 to 102 in Pelipper's rain in a scripted battle. The scripted Magician check confirmed that Leftovers stolen from a trainer was usable during the battle and cleared afterward. [Final ROM and League recheck](BALANCE_PLAN.md#piece-13-recheck-with-final-abilities)

## Piece 7 mGBA checks

`.local/qa/claude-p7-gifts/gifts_check.py` (log `run1.log`) and `egg_full.py`, run on the postgame save `rig-nooks.sav`.

**Test inputs:**
- The player is placed in front of each giver by writing the save-block location, saving in-game, resetting and Continuing.
- The party is cut to its lead so each gift's slot can be read.
- For Beldum, the rig tag flag is set so that IONA stands on the Heights.

**Results:**
- All eight gift flags are clear on the old save.
- Each gift arrives as the right species: Treecko (the first choice), Eevee, Lileep (the first choice), the Larvitar Egg, the Riolu Egg, Turtwig and Froakie (the save started with Fennekin), and Beldum.
- Talking to each giver again gives nothing more.
- With a full party, the Larvitar Egg is refused and its flag stays clear.
- The choice menu, the nickname prompt and the naming screen all render.

**Not tested:**
- the Pokémon gift with both party and PC full;
- declining each offer and coming back;
- the Wrackford rival's LARCH hint;
- an Egg hatching;
- a fresh New Game playthrough of the timing.

## Regional Pokédex in piece 8

The Pokédex grows from 154 to 181 with 27 appended entries. Existing numbers stay the same, including Mudkip, Marshtomp and Swampert at #050–052. The additions appear in this order, with each evolutionary line grouped together.

| Numbers | Evolutionary line |
| --- | --- |
| 155–157 | Treecko, Grovyle, Sceptile |
| 158–160 | Torchic, Combusken, Blaziken |
| 161–169 | Eevee, Vaporeon, Jolteon, Flareon, Espeon, Umbreon, Leafeon, Glaceon, Sylveon |
| 170–172 | Larvitar, Pupitar, Tyranitar |
| 173–174 | Riolu, Lucario |
| 175–176 | Lileep, Cradily |
| 177–178 | Anorith, Armaldo |
| 179–181 | Beldum, Metang, Metagross |

Ditto, Manaphy and Phione are outside the regional Pokédex. See [regional availability](../AVAILABILITY.md) for the paths to all 181 entries.

In mGBA, all three first Hoenn starter choices and both first fossil choices gave the correct remaining gifts after the Hall of Fame. The same checks passed with legacy saves carrying only the original choice flags. With a full party, the remaining starters, fossil and Ditto went to the PC and could only be claimed once. Peta's Eevee remained a one-time gift. The Day Care hatched Zigzagoon from a normal pair, Eevee from Eevee and Ditto, and Phione from Manaphy and Ditto. The Manaphy hatched from the Farwater Shoals gift Egg.

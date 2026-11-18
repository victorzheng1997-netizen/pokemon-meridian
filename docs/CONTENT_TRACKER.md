# Content tracker

## Opening

| Content | Source | State |
| --- | --- | --- |
| Seabell Town | `MeridianBreakwater` | Original town, dock, gauge, signs, and east gate |
| Starting home | `MeridianHome` | Original interior, spawn, and Aunt June healing |
| Larch's field lab | `MeridianLab` | Original interior, Larch, logbook, and three starter grants |
| Route 1 | `MeridianBrackish` | Original route, two trainers, encounter table, and cove cache |
| Lantern Center | `MeridianCenter` | Original Center layout with healing, storage access, and keeper dialogue |
| Starter choices | Lab scripts | Turtwig, Fennekin, and Mudkip, all Lv. 5 |
| Finn | Trainer 855 | Rockruff Lv. 4 and a loss-tolerant gate battle |
| Pip and Molly | Trainers 856–857 | Surskit Lv. 4, Dewpider Lv. 4, and Wingull Lv. 5 across two battles |
| Route table | `gMeridianBrackish` | Wingull, Zigzagoon, Dewpider, Surskit, Wooper, and Lotad at Lv. 2–4 |
| Save and whiteout | Expansion save and map APIs | Original home and Center respawn points |
| Visual assets | Expansion tiles and NPC sprites | Temporary reused palette components and sprites composed into original maps |
| Music | Expansion audio cues | Silent overworld, existing battle and heal cues |
| Regional map and title art | Engine assets | Planned Meridian replacements |

## Saltbloom extension

| Content | Source | State |
| --- | --- | --- |
| Route 2 | `MeridianCauseway` | Original boardwalk route with two gauges and two trainers |
| Saltbloom | `MeridianSaltwick` | Original town and salt beds with Nora, the survey lead |
| Saltbloom Supply | `MeridianSaltwickMart` | Buy and sell through the native shop. Stock includes reusable TM17 Protect. |
| Saltbloom Clinic | `MeridianSaltwickClinic` | Heal, use storage, and set the local whiteout checkpoint |
| Causeway survey | West and east gauge flags and a turn-in flag | Read both gauges in either order, report to Nora, and earn three Great Balls once |
| Ollie and Lena | Trainers 858–859 | Shroomish Lv. 6, Tympole Lv. 7, and Marill Lv. 7 |
| Route table | `gMeridianCauseway` | Marill, Tympole, Shroomish, Taillow, Wooper, and Wingull at Lv. 4–6 |
| Meridian Pokédex | `game/include/constants/meridian_dex.h` | 34 entries. Both routes' encounter coverage is validated. |

## First badge

| Content | Source | State |
| --- | --- | --- |
| Saltbloom Gym | `MeridianSaltwickGym` | Optional warm-up battle, a side approach to Gemma, and a native first badge flag |
| Gemma | Trainer 863 | Roggenrola Lv. 10, Binacle Lv. 11, and Rockruff Lv. 12 with Rock Tomb and an Oran Berry |
| Shoal Badge and Rock Tomb | Gym event scripts | Badge opens the inspection shelf. Reusable TM39 can be collected later if the Bag is full. |
| Tidepool Cave | `MeridianTideCaves` | Two chambers, two optional trainers, a one-time Oran Berry cache, and the Reedbud Town survey ledger |
| Cave encounter table | `gMeridianTideCaves` | Makuhita, Shellos, Geodude, Roggenrola, Zubat, and Binacle at Lv. 7–9 |
| Pre-badge availability | `scripts/validate-content.py` | 49 regional entries, 16 unique wild species before badge 1, and one of three starters |

## Planned campaign

| Area | Planned scope |
| --- | --- |
| Settlements and routes | About 12 settlements and 15–20 routes. See the region plan. |
| Regional Pokédex | About 250 existing species with habitat, level, evolution, and availability verified. |
| Gyms and League | Eight leaders, Victory Road, Elite Four, Champion, and credits. |
| Exploration | Dungeons, optional field loops, hidden items, and late-game revisits. |
| Postgame | Rematches, optional legends, extra exploration, and a Battle Tower-style challenge. |

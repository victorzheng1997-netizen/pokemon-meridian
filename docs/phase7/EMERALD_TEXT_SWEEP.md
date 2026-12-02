# Hoenn and Emerald text sweep

Counts are distinct player-facing strings or dialogue blocks. The sweep followed the Meridian progression inventory, native Gauntlet entry scripts and room paths, and references from menus and text printers. It checked Meridian scripts, reachable inherited events, the engine's text tables, trainer card, Options, Pokédex and map labels.

| Area | Found | Fixed | For Claude |
| --- | ---: | ---: | ---: |
| Intro and field item messages | 2 | 2 | 0 |
| Meridian home TV | 1 | 1 | 0 |
| Frontier Pass and Pike menus | 2 | 2 | 0 |
| Pike rules and Ranking Hall | 2 | 2 | 0 |
| Gull's Rest symbol-reward house | 12 | 0 | 12 |
| Battle Tower apprentice first meetings | 2 | 0 | 2 |
| Pokédex, map labels, trainer card, Options and other Meridian scripts | 0 | 0 | 0 |
| **Total** | **21** | **7** | **14** |

The intro now calls Lotad a good survey partner. Unusable field items quote Aunt June, and checking the idle TV in the player's house names Aunt June. Pike's rules heading and body now refer to the Bag. The Pass describes its Gull's Rest map, and the Ranking Hall attendant uses Gauntlet. Frontier Pass remains the approved item name. The Emerald credit refers to the original game.

The normal Start menu's PokéNav entry requires `FLAG_SYS_POKENAV_GET`. The inherited Devon grant and Match Call events have no Meridian route to that flag. The Clay Ridges reserve uses its own scripts. The inherited Hoenn Safari and contest text, the dormant native Birch rating scripts, and the old Dome exterior NPC are outside the playable paths reviewed here. The Dome corridor's entry script moves the player directly to the pre-battle room, where its menu handles retirement or return. The Tower apprentice event is reachable and selects its first-meeting strings from the native apprentice table. In Meridian, the regional map translates native facility headers to Gull's Rest.

Rayquaza's reachable story record names Hush Trench, and the default Pokédex text describes the ozone layer and the Kyogre/Groudon legend. The two stock Pokédex Hoenn mentions found in the search belong to Hoenn Cap Pikachu and Roaring Moon, outside Meridian's obtainable regional roster.

## Dialogue for Claude

The symbol-reward object's installed map still uses Scott's sprite and `BattleFrontier_ScottsHouse_EventScript_Scott`. The first visit displayed Scott in mGBA. Use `{RIVAL}` for the approved Rowan/Marin host, with the existing choice of opposite pairing. Preserve the reward branches, flags, and thresholds. The paths and line numbers below are relative to the prepared engine.

| Source | Suggested wording |
| --- | --- |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:212` | “{RIVAL}: You made it up here! Welcome to the GAUNTLET. I was hoping I'd see you.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:221` | “It feels different looking down from here. Remember how far the first route felt?” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:229` | “Here. A few Battle Points to get you started. We'll see which of us spends them first.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:242` | “{RIVAL}: Your FRONTIER PASS keeps count of your Battle Points. The better you do in the GAUNTLET, the more you'll earn. The Exchange Corner takes them for items.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:254` | “{RIVAL}: I like coming here to watch. Trainers who'd never meet on a route can end up across from each other.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:266` | “{RIVAL}: Have you faced any of the facility leaders yet? Let me know if you earn a symbol. I want to hear how it went.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:276` | “{RIVAL}: Still filling out your POKéDEX? I heard there are wild Pokémon inside the GAUNTLET, too.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:286` | “{RIVAL}: Wait, let me see your FRONTIER PASS. All seven silver symbols? Here. I saved this berry for you.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:301` | “{RIVAL}: Every one of them gold. I knew you were good. I still wanted to see it for myself. Take this.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:316` | “I'm glad you came out to GULL'S REST. Who'd have guessed we'd make it this far?” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:326` | “{RIVAL}: Fifty wins in a row at the BATTLE TOWER? I came to see for myself. This is yours.” |
| `data/maps/BattleFrontier_ScottsHouse/scripts.inc:333` | “{RIVAL}: A hundred straight at the BATTLE TOWER. Next time I see you go in, I'm bringing a chair. You've earned this.” |
| `data/text/apprentice.inc:221` | “You can't win at the GAUNTLET if all you know is what they teach at the TRAINER'S SCHOOL.” |
| `data/text/apprentice.inc:596` | “I'm interested in the GAUNTLET.” |

## Reproduction

The checked build starts from `2eac1f0d` and includes this text patch. The Porymap and art assets came from that committed source. The checks used disposable copies of earned saves and a blank flash image for the introduction.

```sh
qa=.local/qa/sol-p7-leftovers
python3 scripts/qa/save_lock.py check --elf "$qa/build-a/pokeemerald.elf"
.local/venv/bin/python "$qa/verify-text.py"
```

The save lock passed. The mGBA checks confirmed the Pike menu and rules text, the Ranking Hall attendant, the Frontier Pass map label, the Lotad intro, the idle home TV and Aunt June's unusable-item message. The Scott greeting also reproduced. Later symbol rewards and both apprentice meetings were traced in the scripts.

- ROM SHA-256 `9318223bcd76d3641281111043db5f2ace4b50c4e7f892810932fe7a46233243`
- ELF SHA-256 `eaa8e3da85a60383d666fa63d2b288cdbceda9da81178b2c9d8a0777748d1754`

# Pokédex diploma and daily events

## Clock

New Game and Continue use the native time-event initialization from `7ed5ace1`. Continue initializes the clock only if the save predates clock setup. With the cartridge RTC and its default zero offset, local game time follows the RTC date and time. No clock-setting scene plays. The native overworld task and map loads refresh the clock, and the daily NPCs also check it on interaction. The last berry update and the last processed day persist in the save.

## Pokédex diploma

Professor Larch awards the diploma in the Seabell lab when the regional Pokédex has all 181 qualifying species caught. The native regional completion check excludes Mythicals. Ditto, Manaphy and Phione are outside the roster. Larch's unpicked-starter gifts retain priority. After the award he acknowledges it and resumes his usual story or survey dialogue. [Regional roster](GIFTS.md#regional-pokédex-in-piece-8)

The existing diploma screen reads **MERIDIAN POKéDEX** and carries Larch's signature. The region name is rendered as text. The screen always uses the regional presentation, so the National diploma variant cannot appear.

## South Bank Nursery berry

The existing keeper at `(26, 24)` in Reedbud Town still gives two Pecha Berries on the first successful visit. That gift uses the day's visit. On later RTC days the keeper offers one berry. A full Berry pocket leaves the gift available, with the same selection on retry that day. The draw uses the engine's saved daily seed.

| Berry | Entries in the eight-slot draw |
| --- | ---: |
| Oran | 3 |
| Pecha | 2 |
| Cheri | 1 |
| Chesto | 1 |
| Sitrus | 1 |

## Crown Landing Market Loto-ID

The shopper who starts at `(14, 5)` runs one free draw per RTC day. The native Emerald lottery checks trailing digits of the five-digit ticket against the visible portion of each Pokémon's OT ID. It takes the best match in the party and PC, skipping Eggs. The prize table is specific to Meridian. A full Bag queues a winning item for a later visit, even after the day changes.

| Matching digits | Prize |
| ---: | --- |
| 0–1 | None |
| 2 | PP Up |
| 3 | Max Revive |
| 4 | Rare Candy |
| 5 | PP Max |

## Bellmouth Clinic trail report

The nurse at `(7, 2)` gives the trail report in her greeting after Badge 3, before the usual healing question, so healing and the report never compete. Later visits on the same day mention the same species and route in one line. Before Badge 3 she keeps her original greeting. The outbreak starts independently of the report and rotates by RTC day. The trainer ID offsets the cycle by save.

Every route in the rotation is open by Badge 3. Each species is already regional and appears in that route's usual land encounter table. The native Emerald outbreak check replaces 50% of eligible land encounter rolls on the day's route, with the usual Repel check and the species' normal level-up moves. Battles and regular encounters use the existing Generation 9 configuration.

| Cycle order | Route | Species | Level |
| ---: | --- | --- | ---: |
| 1 | Route 2 | Shroomish | 5 |
| 2 | Tidetop Trail | Ralts | 11 |
| 3 | Sedge Flats | Mudbray | 16 |
| 4 | Kiln Road | Growlithe | 19 |
| 5 | Route 2 | Taillow | 6 |
| 6 | Tidetop Trail | Fletchling | 12 |
| 7 | Sedge Flats | Chewtle | 14 |
| 8 | Kiln Road | Torkoal | 18 |

## Save fields

| Flag, variable or native field | Use |
| --- | --- |
| `0x4E7` `FLAG_MERIDIAN_DIPLOMA_RECEIVED` | Permanent, one diploma per save |
| `0x37` `FLAG_MERIDIAN_REEDBUD_NURSERY_BERRIES` | Existing one-time Pecha gift |
| `0x920` `FLAG_MERIDIAN_DAILY_NURSERY_BERRY` | Successful berry claim today |
| `0x923` `FLAG_MERIDIAN_DAILY_OUTBREAK_REPORTED` | First trail report already heard today |
| `0x92A` `FLAG_DAILY_PICKED_LOTO_TICKET` | Native daily draw consumed |
| `0x895` `FLAG_SYS_CLOCK_SET`, `0x4040` `VAR_DAYS` | Native clock initialization and last processed day |
| `0x404B` / `0x404C` `VAR_POKELOT_RND1` / `VAR_POKELOT_RND2` | Native lottery ticket value |
| `0x4045` `VAR_POKELOT_PRIZE_ITEM` | Native pending lottery prize |
| `dailySeed`, `localTimeOffset`, `lastBerryTreeUpdate`, `berryTrees` | Existing seed, clock and tree state |
| `outbreakPokemonSpecies`, `outbreakLocationMapGroup`, `outbreakLocationMapNum`, `outbreakPokemonLevel`, `outbreakPokemonMoves`, `outbreakPokemonProbability`, `outbreakDaysLeft` | Existing outbreak state |

The scripts also use the native scratch variables `VAR_RESULT` and `VAR_0x8000` through `VAR_0x8008` for input, item handoff and lottery results. The save layout and map and warp IDs stay stable.

## mGBA checks

ROM SHA-256 `556b4bcde843de5e45c66c2050805eb714519cd1884c3c18f5bf15df7e36a126`. The local evidence index at `.local/qa/sol-p7-daily/REPORT.md` records the fixed RTC dates, older-save fixtures and report frames. The clock and both ends of the daily flag bank passed same-day and next-day Save + Continue checks. The Professor declined at 180 regional entries plus Ditto and awarded at 181 without any Mythicals. All three events passed on two RTC days and on repeat interaction. The validator passed for 144 maps.

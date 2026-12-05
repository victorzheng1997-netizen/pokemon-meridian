# Length pass ID reservations

Approved by Claude for Slice 0. Baseline is FB13 at `ce7e684c` and source `71a87fd0`. [Approved design](LENGTH_PASS.md) · [Build plan](LENGTH_PASS_PLAN.md)

## Save allocation

- The FB13 SaveBlock1 flag array is full at 300 bytes. The new permanent bank uses numeric IDs `0x960–0x99F` and an eight-byte array appended at SaveBlock3 offset `0x170`. FB13 SaveBlock3 grows from 368 to 376 bytes within its 1,624-byte budget. The same four FB13 sector chunks are used and all existing fields, chunk positions, flag bytes and vars stay fixed. Both native FB13 save writers clear their sector buffer before copying the old payload, so the appended bytes load as zero. Verify the actual fixtures and a new save with bank bits set.
- Route the new bank through `GetFlagPointer`, before temporary special flags. Keep `FLAGS_COUNT`, the daily bounds and the existing defeat banks unchanged. The new arithmetic trainer range maps IDs 1073–1107 onto `0x960–0x982`. The current fallback for ID 1073 is `0x931` inside the daily bank. The runtime count becomes 1108. The lock accepts the bounded append, pins the new bank contract and preserves all old defeat mappings.
- Slice 0 activates the flag storage and reserves named Trainer IDs and their defeat bits once. Trainer parties and NPCs arrive with their owning slices. Map/layout pairs, the heal slot and the met-location replacements are reserved numerically here and register with their real maps during wiring. Placeholder maps would prematurely lock their walkable cells, layouts and warp records. Register in ascending order and preserve all existing slots.
- Permanent completion bits are listed below. Relay HQ, storm-watch, Icehouse, and the lift use map-local temporary state for their intermediate steps. Preserve already earned Relay HQ, rescue, and pressure-log flags. The two Brigid battle results already have independent saved defeat bits. Use a separate site-completion bit so winning and collecting the log can safely resume across Continue.

## Maps and layouts

Map group 75 has existing indexes 0–156. The layout table ends at 925. Keep map and layout constants paired in this order.

| Map directory | Map index | Layout constant | Layout ID | Plan task | Purpose |
| --- | ---: | --- | ---: | --- | --- |
| `MeridianWindbreakMastYard` | 157 | `LAYOUT_MERIDIAN_WINDBREAK_MAST_YARD` | 926 | 8–9 | Compound yard |
| `MeridianWindbreakMastGallery` | 158 | `LAYOUT_MERIDIAN_WINDBREAK_MAST_GALLERY` | 927 | 8–9 | Cable gallery B1 |
| `MeridianWindbreakMastDeck` | 159 | `LAYOUT_MERIDIAN_WINDBREAK_MAST_DECK` | 928 | 8–9 | Mast deck and first Brigid battle |
| `MeridianSignalTower4F` | 160 | `LAYOUT_MERIDIAN_SIGNAL_TOWER_4F` | 929 | 13–14 | Roof and antenna deck |
| `MeridianSleetfold` | 161 | `LAYOUT_MERIDIAN_SLEETFOLD` | 930 | 13–14 | Main-road village and Fly destination |
| `MeridianSleetfoldClinic` | 162 | `LAYOUT_MERIDIAN_SLEETFOLD_CLINIC` | 931 | 13–14 | Clinic with shop counter |
| `MeridianSleetfoldHouse1` | 163 | `LAYOUT_MERIDIAN_SLEETFOLD_HOUSE1` | 932 | 13–14 | First house |
| `MeridianSleetfoldHouse2` | 164 | `LAYOUT_MERIDIAN_SLEETFOLD_HOUSE2` | 933 | 13–14 | Second house |
| `MeridianSleetfoldHouse3` | 165 | `LAYOUT_MERIDIAN_SLEETFOLD_HOUSE3` | 934 | 13–14 | Third house |
| `MeridianStormStation1F` | 166 | `LAYOUT_MERIDIAN_STORM_STATION_1F` | 935 | 13–14 | Forecast floor |
| `MeridianStormStation2F` | 167 | `LAYOUT_MERIDIAN_STORM_STATION_2F` | 936 | 13–14 | Instrument loft and second Brigid battle |
| `MeridianFrostlineTrail` | 168 | `LAYOUT_MERIDIAN_FROSTLINE_TRAIL` | 937 | 13–14 | Main snow-line route and optional tarn |

## Trainers

Prefixed names below use `TRAINER_MERIDIAN_`. Site counts reserve ten Mast, three tower, eight Station and eight Frostline trainers, in addition to the four juniors and both Brigid fights. Crew and junior display names are assigned in their later slice.

| Constant suffix | Trainer ID | Defeat flag | Plan task | Purpose |
| --- | ---: | --- | ---: | --- |
| `LENGTH_COPPERHOLD_JUNIOR_1` | 1073 | `0x960` | 5 | Copperhold junior 1 |
| `LENGTH_COPPERHOLD_JUNIOR_2` | 1074 | `0x961` | 5 | Copperhold junior 2 |
| `LENGTH_MAST_CREW_01` | 1075 | `0x962` | 9 | Mast crew 1 |
| `LENGTH_MAST_CREW_02` | 1076 | `0x963` | 9 | Mast crew 2 |
| `LENGTH_MAST_CREW_03` | 1077 | `0x964` | 9 | Mast crew 3 |
| `LENGTH_MAST_CREW_04` | 1078 | `0x965` | 9 | Mast crew 4 |
| `LENGTH_MAST_CREW_05` | 1079 | `0x966` | 9 | Mast crew 5 |
| `LENGTH_MAST_CREW_06` | 1080 | `0x967` | 9 | Mast crew 6 |
| `LENGTH_MAST_CREW_07` | 1081 | `0x968` | 9 | Mast crew 7 |
| `LENGTH_MAST_CREW_08` | 1082 | `0x969` | 9 | Mast crew 8 |
| `LENGTH_MAST_CREW_09` | 1083 | `0x96A` | 9 | Mast crew 9 |
| `LENGTH_MAST_CREW_10` | 1084 | `0x96B` | 9 | Mast crew 10 |
| `BRIGID_MAST` | 1085 | `0x96C` | 9 | Brigid at the mast |
| `LENGTH_HIGHMOOR_JUNIOR_1` | 1086 | `0x96D` | 11 | Highmoor junior |
| `LENGTH_TOWER_4F_WATCH_01` | 1087 | `0x96E` | 14 | Tower 4F watch 1 |
| `LENGTH_TOWER_4F_WATCH_02` | 1088 | `0x96F` | 14 | Tower 4F watch 2 |
| `LENGTH_TOWER_4F_WATCH_03` | 1089 | `0x970` | 14 | Tower 4F watch 3 |
| `LENGTH_STATION_CREW_01` | 1090 | `0x971` | 14 | Storm Station crew 1 |
| `LENGTH_STATION_CREW_02` | 1091 | `0x972` | 14 | Storm Station crew 2 |
| `LENGTH_STATION_CREW_03` | 1092 | `0x973` | 14 | Storm Station crew 3 |
| `LENGTH_STATION_CREW_04` | 1093 | `0x974` | 14 | Storm Station crew 4 |
| `LENGTH_STATION_CREW_05` | 1094 | `0x975` | 14 | Storm Station crew 5 |
| `LENGTH_STATION_CREW_06` | 1095 | `0x976` | 14 | Storm Station crew 6 |
| `LENGTH_STATION_CREW_07` | 1096 | `0x977` | 14 | Storm Station crew 7 |
| `LENGTH_STATION_CREW_08` | 1097 | `0x978` | 14 | Storm Station crew 8 |
| `BRIGID_STATION` | 1098 | `0x979` | 14 | Brigid at the station |
| `LENGTH_FROSTLINE_01` | 1099 | `0x97A` | 14 | Frostline trainer 1 |
| `LENGTH_FROSTLINE_02` | 1100 | `0x97B` | 14 | Frostline trainer 2 |
| `LENGTH_FROSTLINE_03` | 1101 | `0x97C` | 14 | Frostline trainer 3 |
| `LENGTH_FROSTLINE_04` | 1102 | `0x97D` | 14 | Frostline trainer 4 |
| `LENGTH_FROSTLINE_05` | 1103 | `0x97E` | 14 | Frostline trainer 5 |
| `LENGTH_FROSTLINE_06` | 1104 | `0x97F` | 14 | Frostline trainer 6 |
| `LENGTH_FROSTLINE_07` | 1105 | `0x980` | 14 | Frostline trainer 7 |
| `LENGTH_FROSTLINE_08` | 1106 | `0x981` | 14 | Frostline trainer 8 |
| `LENGTH_COLDRUN_JUNIOR_1` | 1107 | `0x982` | 14 | Coldrun junior |

The live partner IDs now start at `MAX_TRAINERS_COUNT` (1108), which gives the length-pass trainer IDs their own range. The recorded-battle `partnerId` field still stores 1072–1075. The engine converts that field when writing or playing a recording.

## Story, travel and items

| Reservation | Value | Plan task | Purpose |
| --- | --- | --- | --- |
| `FLAG_MERIDIAN_LENGTH_MAST_DONE` | `0x983` | 9 | Mast shut down and log delivered. Opens Highmoor Gym for new runs. |
| `FLAG_MERIDIAN_LENGTH_STATION_DONE` | `0x984` | 14 | Station stood down and BRIGID's log received. Opens the Frostline gate for new runs. |
| `FLAG_MERIDIAN_LENGTH_VANE_STATION_SEEN` | `0x985` | 14 | Vane's scene completed. |
| `FLAG_MERIDIAN_LENGTH_TOWER_OBSERVATION` | `0x986` | 14 | Records the roof observation during the post-Corwin climb. |
| `FLAG_VISITED_MERIDIAN_SLEETFOLD` | `0x987` | 14 | Unlocks Sleetfold Fly. |
| `FLAG_ITEM_MERIDIAN_LENGTH_MAST_SHED` | `0x988` | 9 | One-time supply reward. |
| `FLAG_ITEM_MERIDIAN_LENGTH_FROSTLINE_TARN` | `0x989` | 14 | One-time tarn reward. |
| `FLAG_ITEM_MERIDIAN_LENGTH_RELAY_WORKER` | `0x98A` | 4 | Super Potion from the rescued Relay HQ worker. |
| `FLAG_MERIDIAN_LENGTH_MAST_GATE_OPEN` | `0x98B` | 9 | The yard release has opened the compound gate. |
| `FLAG_ITEM_MERIDIAN_LENGTH_MAST_HEAT_ROCK` | `0x98C` | 9 | Brigid's Heat Rock, also claimable at the storm board if the Bag was full. |
| `FLAG_HIDDEN_ITEM_MERIDIAN_LENGTH_GALLERY_ETHER` | `0x98D` | 9 | Hidden Ether by the gallery crates. |
| `FLAG_MERIDIAN_LENGTH_MAST_NOTE_READ` | `0x98E` | 9 | The rival has read Vane's note. |
| `FLAG_ITEM_MERIDIAN_LENGTH_STATION_ICY_ROCK` | `0x98F` | 14 | Brigid's one-time Icy Rock. |
| `FLAG_ITEM_MERIDIAN_LENGTH_STATION_SMOOTH_ROCK` | `0x990` | 14 | Brigid's one-time Smooth Rock. |
| `FLAG_ITEM_MERIDIAN_LENGTH_TOWER_ELIXIR` | `0x991` | 14 | Max Elixir on the antenna deck. |
| `FLAG_ITEM_MERIDIAN_LENGTH_FROSTLINE_MEADOW` | `0x992` | 14 | Max Repel in the southeast meadow. |
| `FLAG_ITEM_MERIDIAN_LENGTH_FROSTLINE_WOOD` | `0x993` | 14 | Full Heal in the east wood pocket. |
| `FLAG_ITEM_MERIDIAN_SALVAGE_BARGE_CABIN_ETHER` | `0x994` | FB18 | One-time Ether in the Salvage Barge cabin. |
| `FLAG_MERIDIAN_BRIGID_LOG_DELIVERED` | `0x995` | FB19 | BRIGID's log turned in at the Chart House and one Max Repel received. |
| Remaining bank tail | `0x996–0x99F` | 14 | 10 unassigned bits. Assign by appending named flags. |
| `HEAL_LOCATION_MERIDIAN_SLEETFOLD_CLINIC` | 56 | 14 | Append after Gull's Rest (55). Saves retain heal destinations as warp data. |
| `MAPSEC_MERIDIAN_SLEETFOLD` | `0x4B` | 14 | Reuse the dormant `MAPSEC_FIERY_PATH2` entry and assign Town Map cell (13, 2). |
| `MAPSEC_MERIDIAN_FROSTLINE_TRAIL` | `0x4D` | 14 | Reuse the dormant `MAPSEC_JAGGED_PASS2` entry and assign cell (12, 2). |

Town Map path is Highmoor (14, 4) → Cloudstep (13, 3) → Sleetfold (13, 2) → Frostline (12, 2) → Coldrun (12, 1). Cloudstep keeps the existing (13, 3) cell and gives its second cell (13, 2) to Sleetfold.

The two replacement sections appear only in the pinned section table and map-popup theme arrays. No current map header uses either. This preserves the active region and the reserved met-location codes `0xFD–0xFF`. Share the neighboring settlement sections for the Mast, the Tower and the Station where appropriate. Teach the Town Map generator and the Pokédex area filter the two reused values, and check a caught Frostline Pokémon's Summary. [Save compatibility rules](SAVE_COMPATIBILITY.md)

## Task 2 initial level bands

The [bosses-only proposal](LENGTH_PASS_CURVE.md) gives the level table through Iona for Victor's decision.

These are trainer level bands. Use the low end for single-purpose through fights and the upper end for boss teams or optional lieutenants. Gym leader parties stay at their current values pending Victor's call and a native pacing run.

| Site | Proposed levels | Roster modeled |
| --- | --- | --- |
| Copperhold Gym juniors | 31–32 | Two two-Pokémon practices. Existing junior range. |
| Windbreak Mast | 34–39, Brigid ace 40 | Ten crew with two or three Pokémon, and Brigid with three. |
| Highmoor Gym junior | 38 | One practice team matching the existing watch trainers. |
| Signal Tower 4F | 42–43 | Up to three watch trainers during the post-Corwin climb. |
| Storm Station | 42–45, Brigid ace 45 | Seven crew on the current zoning packet, with one spare reservation. Brigid has four Pokémon in the model. |
| Frostline Trail | 43–45 | Eight teams. Keep most of the through fights toward 43–44. |
| Coldrun Gym junior | 41–42 | One practice team at the existing junior band. |

| Exp. Share | Modeled play | Brigid at Mast | Corwin | Brigid at Station | Petra |
| --- | --- | ---: | ---: | ---: | ---: |
| Off | New required path, no wild wins | 29 | 30 | 35 | 37 |
| Off | New full trainer path, no wild wins | 40 | 41 | 46 | 49 |
| Off | New full trainer path + 8 wild wins per leg | 41 | 42 | 48 | 50 |
| On | New required path, no wild wins | 32 | 33 | 38 | 41 |
| On | New full trainer path, no wild wins | 44 | 45 | 51 | 54 |
| On | New full trainer path + 8 wild wins per leg | 45 | 46 | 52 | 55 |

I ran the existing `--expansion` command with Share off and on. Its original density draft has no Brigid checkpoints. With eight wild wins per leg it projects two-member levels 38/39 and 42/42 at Corwin and Petra with Share off, and 42/42 and 46/46 with Share on. The new estimate reuses its Gen 9 EXP formula and early itinerary through Renn, then substitutes the actual installed late-route parties, the proposed new legs, and a Cloudstep encounter proxy for Frostline. It tracks the starter separately for 2,000 seeded runs, with two retained Medium Slow teammates, alternating active knockouts, and using the starter to catch up when behind. The model assumes provisional sight-line fights, no catches or team replacements, no boosted EXP and no rematches. This is a sensitivity estimate, not a native battle or win-rate test. Starter parity was 100% at the four targets in the full-trainer-plus-wild cases. Share-off Station with zero wild wins was a level short of parity before corrective play.

The new model's installed-route comparison from the same assumptions gives Corwin/Petra **39/44 off** and **43/48 on**. The full new itinerary adds about **3/6 levels off** and **3/7 on**. In the Share-on full-trainer path, Petra's current ace could trail the starter substantially. Share-off and required-only approaches still span a much lower range. Keep the leader values pending the native parity run. If the upper path is too far above the curve, test one fewer Pokémon per non-boss late party or adjust how many optional fights sit on the direct path before considering any Gym level changes.

[Stock off log](../../.local/qa/length/expansion-off.log) · [Stock on log](../../.local/qa/length/expansion-on.log) · [New model and assumptions](../../.local/qa/length/model.py) · [Model results](../../.local/qa/length/model.log)

### Slice 0 lock verification

Claude approved the [candidate lock diff](../../.local/qa/length/save-lock-review.diff). The private test ROM SHA-256 is `a276fa243529b1c2860242704424841e514c06160ac948b810779f8b85f2e31b`. The lock checker passed the unchanged FB13 ELF and the candidate. Six regression checks covered the bank append, old flag assignments, Trainer bounds, existing save fields and flash geometry. The linked defeat routine maps 1073–1107 to `0x960–0x982`.

Vic's FB13 copy and all four RC1 fixtures passed native carry-over, including the two pending destinations, Save and two repeat Continues. All five original active flash slots had zero bytes in the new bank. A separate disposable save seeded defeat and story bits, preserved them across native Save and two Continues, and cleared them when New Game was selected on the same cartridge. No Trainer parties, new maps, installed ROM or original save changed. [Hashes](../../.local/qa/length/SHA256SUMS) · [Carry-over](../../.local/qa/length/carryover.log) · [Bank persistence and New Game](../../.local/qa/length/native-bank.log) · [Linked defeat routine](../../.local/qa/length/defeat-flag-disassembly.log)

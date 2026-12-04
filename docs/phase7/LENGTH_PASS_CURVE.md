# Length pass level proposal from Halda through Iona

**Awaiting Vic's numbers · December 4, 2026.** This is one level-only table calibrated for the remaining full Trainer path with Exp. Share on. **It lands much higher than Petra +5.** Keeping the full roster, holding each ordinary party's level spacing, and retuning the early fights increases the EXP carried into every later leg. Use the table as a package. Its estimates depend on the level increases shown in the preceding legs.

I corrected the baseline using the FB13 producer's actual trainer data, which matches the private Slice 0 build. FB13's current aces are Renn 34, Halda 36, Corwin 45, Petra 49, Crown rival 50, Vane 51 and summit rival 53. The earlier planning forecast used the shared engine's older parties. This forecast starts from Vic's copied FB13 save after Orrin, with a Lv. 33 Frogadier leading six Pokémon. Renn and the Badge 5 approach stay as shipped.

## Boss aces and starter forecast

The baseline forecast already includes the new encounters at their previous draft levels. The right columns rerun the **proposed** levels in both Share settings. Parentheses give the 10th–90th percentile when it spans two levels. Every Share-on median reaches turn one within 0–2 levels below the proposed ace. Mira's ace is two levels above the summit rival, and Drowned Gauge crew aces are Lv. 68–69 after Petra's Lv. 64.

| Target | FB13 or draft ace | Proposed ace | Starter before, Share on | Starter after, Share on | Starter after, Share off |
| --- | ---: | ---: | ---: | ---: | ---: |
| Renn | 34 | 34 | 36 | 36 | 35 |
| Halda | 36 | 41 | 40 | 41 (41–42) | 39 (39–40) |
| Brigid, Mast | 40 | 50 | 47 | 50 | 47 |
| Corwin | 45 | 52 | 49 | 52 | 48 (48–49) |
| Brigid, Station | 45 | 61 | 55 | 61 (61–62) | 57 (56–57) |
| Petra | 49 | 64 | 57 | 64 (64–65) | 59 |
| Rival, Crown | 50 | 68 | 60 | 68 | 62 |
| Vane | 51 | 72 | 63 | 72 | 66 |
| Rival, summit | 53 | 75 | 65 | 75 | 69 |
| Mira | 54 | 77 | 66 | 76 | 70 |
| Anvil | 56 | 77 | 66 | 77 | 70 |
| Sable | 58 | 77 | 67 | 77 | 71 (70–71) |
| Liss | 60 | 78 | 67 | 78 | 71 |
| Iona | 62 | 79 | 68 | 78 | 72 |

The party's predicted Share-off starter falls 2–7 levels behind the proposed aces. The high full-path curve is conditional on Vic's chosen mode and battle coverage. A player who skips trainers or spreads starter participation more widely has a different EXP budget. The optional Rayquaza battle is excluded from the EXP sequence and its existing Lv. 49/70 encounter stays outside this Trainer-table proposal.

## Trainer-by-trainer proposal

Levels follow current party slot order. All first-clear Trainers on the modeled legs are listed, including Moor Road's optional trainers. Match Call or Vs. Seeker repeats, postgame remnant fights and wild encounter levels stay out of this proposal. New parties use EXP proxies. Station crew slots 01–07 are in the zoning packet. Slot 08 is spare capacity and has no party or level proposal. A row's evolution column flags level thresholds crossed by the whole level move. Trainer species do not change automatically. Retain the authored species in this proposal and review any desired evolution separately with its legal moves and revised EXP yield.

Trainer IDs in the detail tables omit the `TRAINER_MERIDIAN_` prefix. The five League entries use their existing engine IDs without that prefix. A uniform increase for all members in the relevant wave keeps their current spacing from its boss. Copperline and the Mast follow Brigid I, Highmoor follows Corwin, Tower/Cloudstep/Moor/Station follow Brigid II, and Frostline and Coldrun follow Petra. The finale's waves follow the Crown rival, Vane, and the summit rival in order.

### Halda · +5 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Wrackyard | `DAX` | 27/28/29 | 32/33/34 | Mudbray → Mudsdale (Lv. 30) |
| Wrackyard | `MACK` | 27/27/29 | 32/32/34 | Magnemite → Magneton (Lv. 30) |
| Wrackyard | `WRACKYARD_VENN` | 27/27/27 | 32/32/32 | Aron → Lairon (Lv. 32) |
| Wrackyard | `WRACKYARD_BRYN` | 28/28 | 33/33 | Magnemite → Magneton (Lv. 30) |
| Wrackyard | `WRACKYARD_NED` | 28/28 | 33/33 | — |
| Wrackyard | `WRACKYARD_GUS` | 29/29 | 34/34 | Magnemite → Magneton (Lv. 30) |
| Relay HQ 1F | `RELAY_HQ_WORKER_1` | 29/29 | 34/34 | Voltorb → Electrode (Lv. 30) |
| Relay HQ B1F | `RELAY_HQ_GUARD` | 31/31/31 | 36/36/36 | — |
| Relay HQ B1F | `RELAY_HQ_RUSK` | 32/32/33 | 37/37/38 | Numel → Camerupt (Lv. 33) |
| Relay HQ B1F | `RELAY_HQ_WORKER_2` | 30/30 | 35/35 | — |
| Relay HQ B1F | `RELAY_HQ_WORKER_3` | 30/30 | 35/35 | Drilbur → Excadrill (Lv. 31)<br>Carkol → Coalossal (Lv. 34) |
| Copperhold Gym | `LUCE` | 29/29/29 | 34/34/34 | Voltorb → Electrode (Lv. 30) |
| Copperhold Gym | `JUNIOR_HALDA_COIL` | 31/31 | 36/36 | — |
| Copperhold Gym | `JUNIOR_HALDA_MICA` | 31/31 | 36/36 | — |
| Copperhold Gym | `JUNIOR_HALDA_OHM` | 32/32 | 37/37 | — |
| Copperhold new juniors | `LENGTH_COPPERHOLD_JUNIOR_1` | 31/32 | 36/37 | — |
| Copperhold new juniors | `LENGTH_COPPERHOLD_JUNIOR_2` | 31/32 | 36/37 | — |
| Halda | `HALDA` | 32/32/33/34/36 | 37/37/38/39/41 | — |

### Brigid, Mast · +10 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Copperline | `BRAM` | 38/38/38 | 48/48/48 | Lileep → Cradily (Lv. 40)<br>Krokorok → Krookodile (Lv. 40) |
| Copperline | `COPPERLINE_LIS` | 36/37/37 | 46/47/47 | — |
| Copperline | `COPPERLINE_RHO` | 38/39/38 | 48/49/48 | Anorith → Armaldo (Lv. 40)<br>Klang → Klinklang (Lv. 49)<br>Lileep → Cradily (Lv. 40) |
| Copperline | `COPPERLINE_THANE` | 35/35/36 | 45/45/46 | Lileep → Cradily (Lv. 40)<br>Klink → Klang (Lv. 38) |
| Copperline | `COPPERLINE_WREN` | 36/37/37 | 46/47/47 | Corvisquire → Corviknight (Lv. 38) |
| Copperline | `COPPERLINE_AVERY` | 37/37/38 | 47/47/48 | — |
| Copperline | `COPPERLINE_ROWAN` | 37/37/37 | 47/47/47 | Corvisquire → Corviknight (Lv. 38)<br>Litwick → Lampent (Lv. 41) |
| Copperline | `COPPERLINE_PERRIN` | 38/39/39 | 48/49/49 | — |
| Copperline | `DOUBLE_COPPERLINE` | 36/37/37/36 | 46/47/47/46 | — |
| Windbreak Mast crew | `LENGTH_MAST_CREW_01` | 34/35 | 44/45 | Lairon → Aggron (Lv. 42) |
| Windbreak Mast crew | `LENGTH_MAST_CREW_02` | 34/35 | 44/45 | Lairon → Aggron (Lv. 42) |
| Windbreak Mast crew | `LENGTH_MAST_CREW_03` | 35/36/36 | 45/46/46 | — |
| Windbreak Mast crew | `LENGTH_MAST_CREW_04` | 35/36 | 45/46 | — |
| Windbreak Mast crew | `LENGTH_MAST_CREW_05` | 36/37 | 46/47 | — |
| Windbreak Mast crew | `LENGTH_MAST_CREW_06` | 36/37/37 | 46/47/47 | Lairon → Aggron (Lv. 42) |
| Windbreak Mast crew | `LENGTH_MAST_CREW_07` | 37/38 | 47/48 | Lairon → Aggron (Lv. 42) |
| Windbreak Mast crew | `LENGTH_MAST_CREW_08` | 37/38 | 47/48 | Lairon → Aggron (Lv. 42) |
| Windbreak Mast crew | `LENGTH_MAST_CREW_09` | 38/39/39 | 48/49/49 | — |
| Windbreak Mast crew | `LENGTH_MAST_CREW_10` | 38/39 | 48/49 | — |
| Brigid, Mast | `BRIGID_MAST` | 38/39/40 | 48/49/50 | — |

### Corwin · +7 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Signal Tower 1F | `SIGNAL_TOWER_VERA` | 39/39 | 46/46 | — |
| Highmoor Gym | `NILA` | 38/38 | 45/45 | — |
| Highmoor Gym | `JUNIOR_CORWIN_FINCH` | 38/38 | 45/45 | — |
| Highmoor Gym | `JUNIOR_CORWIN_SHEAR` | 38/38 | 45/45 | — |
| Highmoor Gym | `JUNIOR_CORWIN_KITE` | 38/38 | 45/45 | — |
| Highmoor Gym | `JUNIOR_CORWIN_EIDER` | 38/38 | 45/45 | — |
| Highmoor new junior | `LENGTH_HIGHMOOR_JUNIOR_1` | 37/38 | 44/45 | Corvisquire → Corviknight (Lv. 38) |
| Corwin | `CORWIN` | 44/44/45/45 | 51/51/52/52 | — |

### Brigid, Station · +16 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Signal Tower 1F | `SIGNAL_TOWER_HALE` | 39/39/40 | 55/55/56 | — |
| Signal Tower 2F | `SIGNAL_TOWER_LARK` | 40/40/41 | 56/56/57 | — |
| Signal Tower 2F | `SIGNAL_TOWER_OTTO` | 41/41 | 57/57 | — |
| Signal Tower 3F | `SIGNAL_TOWER_BRANT` | 42/42 | 58/58 | — |
| Signal Tower 3F | `SIGNAL_TOWER_ASTRID` | 42/42 | 58/58 | — |
| Signal Tower 4F watch | `LENGTH_TOWER_4F_WATCH_01` | 42/43 | 58/59 | — |
| Signal Tower 4F watch | `LENGTH_TOWER_4F_WATCH_02` | 42/43 | 58/59 | Klang → Klinklang (Lv. 49) |
| Signal Tower 4F watch | `LENGTH_TOWER_4F_WATCH_03` | 42/43/43 | 58/59/59 | Klang → Klinklang (Lv. 49) |
| Moor Road | `MOOR_GARTH` | 37/37 | 53/53 | — |
| Moor Road | `MOOR_DUNCAN` | 39/39 | 55/55 | — |
| Moor Road | `MOOR_MORAG` | 39/39 | 55/55 | — |
| Moor Road | `MOOR_ROAN` | 38/38 | 54/54 | — |
| Moor Road | `MOOR_CALLUM` | 38/38 | 54/54 | Anorith → Armaldo (Lv. 40)<br>Vibrava → Flygon (Lv. 45) |
| Moor Road | `MOOR_FIONA` | 39/39/40 | 55/55/56 | Gabite → Garchomp (Lv. 48) |
| Moor Road | `DOUBLE_MOOR` | 38/38/39/38 | 54/54/55/54 | Loudred → Exploud (Lv. 40) |
| Cloudstep Path | `RUNA` | 41/42/42 | 57/58/58 | — |
| Cloudstep Path | `TESS` | 42/42/43 | 58/58/59 | — |
| Cloudstep Path | `CLOUDSTEP_SIV` | 41/41/41 | 57/57/57 | — |
| Cloudstep Path | `CLOUDSTEP_YARA` | 44/42 | 60/58 | Sealeo → Walrein (Lv. 44) |
| Cloudstep Path | `CLOUDSTEP_TORIN` | 40/40 | 56/56 | — |
| Cloudstep Path | `CLOUDSTEP_MAEVE` | 41/41 | 57/57 | — |
| Cloudstep Path | `CLOUDSTEP_LEIF` | 42/42 | 58/58 | Gabite → Garchomp (Lv. 48)<br>Vanillish → Vanilluxe (Lv. 47) |
| Cloudstep Path | `CLOUDSTEP_SONJA` | 43/44 | 59/60 | — |
| Cloudstep Path | `DOUBLE_CLOUDSTEP` | 41/42/42/42 | 57/58/58/58 | Vanillish → Vanilluxe (Lv. 47) |
| Storm Station crew | `LENGTH_STATION_CREW_01` | 42/43 | 58/59 | Vanillish → Vanilluxe (Lv. 47) |
| Storm Station crew | `LENGTH_STATION_CREW_02` | 42/43 | 58/59 | Vanillish → Vanilluxe (Lv. 47) |
| Storm Station crew | `LENGTH_STATION_CREW_03` | 43/44/44 | 59/60/60 | — |
| Storm Station crew | `LENGTH_STATION_CREW_04` | 43/44 | 59/60 | — |
| Storm Station crew | `LENGTH_STATION_CREW_05` | 43/44 | 59/60 | Sealeo → Walrein (Lv. 44) |
| Storm Station crew | `LENGTH_STATION_CREW_06` | 44/45/45 | 60/61/61 | Vanillish → Vanilluxe (Lv. 47) |
| Storm Station crew | `LENGTH_STATION_CREW_07` | 44/45 | 60/61 | Vanillish → Vanilluxe (Lv. 47) |
| Brigid, Station | `BRIGID_STATION` | 43/44/44/45 | 59/60/60/61 | Vanillish → Vanilluxe (Lv. 47) |

### Petra · +15 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Frostline Trail | `LENGTH_FROSTLINE_01` | 43/44 | 58/59 | — |
| Frostline Trail | `LENGTH_FROSTLINE_02` | 43/44 | 58/59 | — |
| Frostline Trail | `LENGTH_FROSTLINE_03` | 43/44/44 | 58/59/59 | Vanillish → Vanilluxe (Lv. 47) |
| Frostline Trail | `LENGTH_FROSTLINE_04` | 44/45 | 59/60 | Vanillish → Vanilluxe (Lv. 47) |
| Frostline Trail | `LENGTH_FROSTLINE_05` | 44/45 | 59/60 | Vanillish → Vanilluxe (Lv. 47) |
| Frostline Trail | `LENGTH_FROSTLINE_06` | 44/45/45 | 59/60/60 | — |
| Frostline Trail | `LENGTH_FROSTLINE_07` | 44/45 | 59/60 | — |
| Frostline Trail | `LENGTH_FROSTLINE_08` | 44/45 | 59/60 | — |
| Coldrun Gym | `SKYE` | 37/39/41 | 52/54/56 | Snover → Abomasnow (Lv. 40)<br>Sealeo → Walrein (Lv. 44)<br>Snorunt → Glalie (Lv. 42) |
| Coldrun Gym | `JUNIOR_PETRA_ELSIE` | 41/41 | 56/56 | — |
| Coldrun Gym | `JUNIOR_PETRA_NEVE` | 41/41 | 56/56 | Sealeo → Walrein (Lv. 44) |
| Coldrun Gym | `JUNIOR_PETRA_ROSS` | 41/41 | 56/56 | Snorunt → Glalie (Lv. 42) |
| Coldrun Gym | `JUNIOR_PETRA_VAIL` | 42/42 | 57/57 | — |
| Coldrun new junior | `LENGTH_COLDRUN_JUNIOR_1` | 41/42 | 56/57 | Vanillish → Vanilluxe (Lv. 47)<br>Sealeo → Walrein (Lv. 44) |
| Petra | `PETRA` | 44/44/46/46/49 | 59/59/61/61/64 | Vanillish → Vanilluxe (Lv. 47) |

### Rival, Crown · +18 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Coldrun Pass | `COLDRUN_PASS_SANDER` | 44/44/45 | 62/62/63 | — |
| Coldrun Pass | `COLDRUN_PASS_BJORN` | 45/45 | 63/63 | — |
| Coldrun Pass | `COLDRUN_PASS_SIGRID` | 45/46 | 63/64 | — |
| Coldrun Pass | `COLDRUN_PASS_MAGNUS` | 46/46/47 | 64/64/65 | — |
| Coldrun Pass | `COLDRUN_PASS_FREYA` | 47/47 | 65/65 | — |
| Coldrun Pass | `COLDRUN_PASS_INGRID` | 47/47/48 | 65/65/66 | — |
| Coldrun Pass | `DOUBLE_COLDRUN` | 45/45/46/46 | 63/63/64/64 | Vanillish → Vanilluxe (Lv. 47) |
| Pass Tunnel | `PASS_TUNNEL_CASPER` | 46/46/47 | 64/64/65 | — |
| Pass Tunnel | `PASS_TUNNEL_KIRSTY` | 47/47/48 | 65/65/66 | — |
| Rival, Crown | `FINN_CROWN` | 47/48/48/47/50 | 65/66/66/65/68 | — |

### Vane · +21 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Hush Trench | `HUSH_EBB` | 44/45 | 65/66 | — |
| Hush Trench | `HUSH_DANE` | 45/45 | 66/66 | — |
| Hush Trench | `HUSH_MIRA` | 45/46 | 66/67 | — |
| Hush Trench | `HUSH_BREA` | 46/46 | 67/67 | — |
| Hush Trench | `HUSH_NOAM` | 46/46 | 67/67 | — |
| Hush Trench | `HUSH_KERR` | 46/46/47 | 67/67/68 | — |
| Hush Trench | `HUSH_MARRIS` | 46/46/47 | 67/67/68 | — |
| Hush Trench | `DOUBLE_HUSH` | 45/46/46/46 | 66/67/67/67 | — |
| Drowned Gauge 1F | `DROWNED_GAUGE_LENN` | 47/47/48 | 68/68/69 | — |
| Drowned Gauge 1F | `DROWNED_GAUGE_NERA` | 47/47 | 68/68 | — |
| Drowned Gauge B1F | `DROWNED_GAUGE_TARN` | 48/48/48 | 69/69/69 | — |
| Drowned Gauge B1F | `DROWNED_GAUGE_PELLA` | 47/47 | 68/68 | — |
| Drowned Gauge B1F | `DROWNED_GAUGE_CARYS` | 48/48 | 69/69 | — |
| Drowned Gauge B2F | `DROWNED_GAUGE_IVEN` | 48/48 | 69/69 | — |
| Vane | `VANE` | 49/50/50/51 | 70/71/71/72 | — |

### Rival, summit · +22 levels

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Victory Strait | `STRAIT_EDA` | 48/48/49 | 70/70/71 | — |
| Victory Strait | `STRAIT_TAVIS` | 47/49 | 69/71 | — |
| Victory Strait | `STRAIT_MERRIT` | 50/51 | 72/73 | — |
| Victory Strait | `STRAIT_NAIA` | 50/50 | 72/72 | — |
| Victory Road 1F | `VR_BRAM` | 50/50/51 | 72/72/73 | — |
| Victory Road 1F | `VR_IRIS` | 51/51/52 | 73/73/74 | — |
| Victory Road 1F | `VR_MARL` | 50/50 | 72/72 | — |
| Headland Ledge | `VR_NELL` | 50/51 | 72/73 | — |
| Victory Road Upper | `VR_GARRAN` | 52/53/53 | 74/75/75 | — |
| Victory Road Upper | `VR_VERA` | 51/52 | 73/74 | — |
| Rival, summit | `FINN_SUMMIT` | 50/51/52/50/53 | 72/73/74/72/75 | — |

### League

| Site | Trainer ID | Before | Proposed | Evolution thresholds crossed |
| --- | --- | ---: | ---: | --- |
| Mira | `PHOEBE` | 52/52/53/53/54 | 75/75/76/76/77 | — |
| Anvil | `SIDNEY` | 54/53/55/55/56 | 75/74/76/76/77 | — |
| Sable | `DRAKE` | 55/56/57/58/58 | 74/75/76/77/77 | — |
| Liss | `GLACIA` | 57/58/58/59/60 | 75/76/76/77/78 | — |
| Iona | `WALLACE` | 58/58/59/59/60/62 | 75/75/76/76/77/79 | — |

## How it was modeled

- Two thousand seeded traces use the copied FB13 party's exact saved EXP and each slot's compiled growth table. Enemy levels and party slots came from the paired producer. EXP yields came from the linked species table. The award uses Meridian's Gen 9 integer scale table and half-share rule. The starter handles about every other knockout and catches up with available final preparation KOs if needed. The other half rotates among the side slots. All modeled target arrivals assert starter parity. This tests level budgets and parity in the model. Native battles, moveset changes and win rates still need live checks.
- Each complete badge leg includes eight ordinary wild wins distributed across its habitats. The finale includes eight total across the pass, trench, Strait and caves. Surf wins use the linked encounter source lists. Frostline uses the existing Cloudstep encounter table as a proxy. No grinding laps, rematches, trades, Rare Candy, party substitution, or bonus EXP were added.
- Each target is fitted in order and its full party is fed through the model before fitting the next wave. The fit takes the low end of the allowed boss gap where possible to limit EXP feedback. The identical proposed table was run Share off as a sensitivity reference. At a few checkpoints the 90th-percentile starter is a level above the ace even though the median meets the requirement.
- The private Slice 0 ROM compiled for the save-lock checks uses FB13's original trainer parties. No proposed levels or species were installed, and no ROM was built for this curve. [Model](../../.local/qa/length/curve-2b.py) · [Output](../../.local/qa/length/curve-2b.log) · [Per-Trainer data](../../.local/qa/length/curve-2b.json)

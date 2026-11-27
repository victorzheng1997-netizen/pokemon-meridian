# Surf S3 encounter pilot

Draft two maps against `73ff8f26cbc5024304fa4d82975ec168084fcfe2`. Use the reviewed S1 ROM and sibling ELF in `.local/qa/claude-surf-s1/` for access evidence. The ROM SHA-256 is `8ec9b833463e14ad82e515b7e56f45c7ee49eb16e8bc081d248b8d53347c6363`. S2 can change the banks and seams, so every access point needs rechecking against the integration build.

Use the [regional roster](../POKEDEX_ROSTER_PLAN.md) and the pinned Gen 9 species data. Use ordinary forms. Shellos and Gastrodon are West Sea (`SPECIES_SHELLOS` and `SPECIES_GASTRODON`). Wooper is Johtonian (`SPECIES_WOOPER`). The whitelist preserves future habitats and keeps Lapras exclusive to the ferry clerk. Use native species data and encounter logic throughout, following the [mechanics standards](../standards/MECHANICS.md#implementation-rules).

| Map and method | First access | Levels | Allowed species |
| --- | --- | --- | --- |
| Lantern Town coast, Surf (`MAP_MERIDIAN_LANTERN_TOWN`, `gMeridianLanternTown`) | 8 badges and Iona's HM03 (`0x288`), with Surf in the party | 24–30 | Wingull, Pelipper (25+), West Sea Shellos, West Sea Gastrodon (30+), Binacle |
| Lantern Town coast, Old / Good / Super Rod | 0 badges at the Lantern jetty / 3 badges from the Bellmouth Dock Watch / 5 badges from the Wrackford Salvager | Existing bands | Keep the existing ten fishing rows and rate verbatim. Document the three bank-access stages. |
| Moor Road tarn, Old Rod (`MAP_MERIDIAN_MOOR_ROAD`, `gMeridianMoorRoad`) | 7 badges, enter from Highmoor after the Summit Badge. From Bellmouth, reach the gate from the moor side and unlatch it first. | 27–30 | Johtonian Wooper, Tympole, Marill, Chewtle, Buizel |
| Moor Road tarn, Good Rod | Same bank access at 7 badges and the Good Rod from Bellmouth | 32–35 | Johtonian Wooper, Tympole, Marill, Chewtle, Buizel |
| Moor Road tarn, Super Rod | Same bank access at 7 badges and the Super Rod from Wrackford | 38–41 | Quagsire, Palpitoad, Azumarill, Drednaw, Floatzel |
| Moor Road tarn, Surf | 8 badges and Iona's HM03 (`0x288`), with Surf in the party | 34–38 | Johtonian Wooper, Quagsire, Tympole, Palpitoad, Marill, Azumarill, Buizel, Floatzel |

Keep the surrounding land tables. Use a single all-day table at each map. Use the native Surf encounter rate field `4` with five slots in engine order (`60, 30, 5, 4, 1`). Use the existing Meridian fishing rate field `30` with ten slots grouped consecutively by Old (`70, 30`), Good (`60, 20, 20`), and Super (`40, 40, 15, 4, 1`). These are native selection weights after an encounter starts. Fill every slot, keep duplicate species explicit, and report their aggregated weights by method. A level interval must fit its method's band and respect the listed level-up evolution minimums. Keep the two most common Surf slots distinct. Put at least one different species in the Good pool and keep the Super pool evolved. Preserve native environmental, level-selection, and rod bite behavior.

Put one paste-ready JSON draft and a row-by-row evidence table in `.local/qa/neon-surf-s3-pilot/`. For each drafted row give the map, method, slot index and weight, species constant and form, min and max level, registered roster number, habitat rationale, Gen 9 species and evolution reference where applicable, and the earliest access prerequisites. Cite a map-level access check for each row, with a reachable bank coordinate, the direction and water coordinate it faces, and the stage. Exercise real inputs on the S1 ROM for a legal cast where a table exists, launch and dismount after HM03, and the relevant pre-access block. Record tested steps, assumed fixture state, commands, ROM and ELF hashes, and any failed or skipped checks. S1 provides access evidence for the new tables. A sandbox build can additionally sample one Surf encounter per map and one Moor Road catch per rod tier. Sol will perform the integration checks and update the availability report.

## S3 integration decisions

Route 1 uses one native Surf table for the coast and inland pond, with Marill and Johtonian Wooper in the common slots. Buizel, Chewtle and Dewpider suit the freshwater and brackish shallows. The existing rod table already gives the pond a freshwater emphasis. Reedwater Loop's north pond shares the loop's freshwater tables. Both ponds require Iona's HM03 for Surf, and each can be fished earlier from its bank as rods become available.

The regional draft covers the 20 maps in the Group A and Group B water survey. It preserves the existing rod tables, including the night variants at Breakwater and Bellmouth, and adds rod tables at Moor Road, Foghorn Walk, Dry Dock, Fogwatch Village, Coldrun Pass and Crown Landing. Each map uses one Surf table all day. Keep the scenery water exclusions in the [Surf zoning](SURF_ZONING.md#what-the-survey-found) and keep Lapras with the ferry clerk.

## Installed on the final S2 layouts

The build uses Claude's approved weirs from `fc38f65`. The pilot's Lantern and Moor tables passed roster, evolution, level, rate and reachable-bank checks. The integration adds 20 Surf tables and 6 fishing tables. It preserves all existing land and rod rows and time-of-day settings. [Availability](../AVAILABILITY.md) · [Preservation check](../../.local/qa/sol-surf-s3-pilot/s3-preservation.log)

The weirs made 70 previously reachable water cells solid and cut off 36 more passable water cells. Continue now places older saves from those pockets onto the existing safe tile on the same map. Two native saves in cut-off pockets and one control save in reachable water passed repeat Continue. The 212 pending-coordinate checks covered every affected cell with and without HM03. [Native saves](../../.local/qa/sol-surf-s3-pilot/weir-native.log) · [Pending coordinates](../../.local/qa/sol-surf-s3-pilot/weir-pending.log)

Muted mGBA sampled all 20 Surf tables, with separate samples on the Route 1 coast and pond. It also sampled every rod tier at the six new fishing locations and at both reopened ponds. The rod samples used disposable fixtures with the rod equipped and the Surf unlock clear. The validator checked when each rod gift and fishable bank first becomes reachable. Both ponds blocked Surf before HM03 and supported launch and dismount after it. The Breakwater–Route 1 Surf seam and Causeway–Saltbloom foot seam passed in both directions. The validator passed 107 maps, trainer legality reported zero problems, and the assembly scan reported 74 existing candidates. Slot odds were checked against the pinned engine's tables. [Surf](../../.local/qa/sol-surf-s3-pilot/s3-surf.log) · [Rods](../../.local/qa/sol-surf-s3-pilot/s3-fishing.log) · [Ponds and seams](../../.local/qa/sol-surf-s3-pilot/ponds-and-seams.log) · [Validator](../../.local/qa/sol-surf-s3-pilot/s3-validator.log)

ROM SHA-256 `5e69eb151fb9d1e0fed77a38912d53004d154111f59cabc0d8896856fee81ce9`. ELF SHA-256 `43f03f43721d32728828068bb27854c3d4c6e600a3ce9d20c2ea90eb8626889f`. [ROM](../../.local/qa/sol-surf-s3-pilot/integrated/pokeemerald.gba) · [ELF](../../.local/qa/sol-surf-s3-pilot/integrated/pokeemerald.elf)

## Nearest-bank Continue

The follow-up routes each affected save to the nearest reachable bank on the open side of its own weir, measured by tile distance. The survey compared the layouts immediately before and after `fc38f65`. It counted 4,747 reachable water tiles before and 4,641 after, a loss of 106. The earlier 4,633 count came from the weir draft. Each bank is on foot-reachable elevation-3 land adjacent to the retained water. The cases cover both river mouths on each map and the Sedge Flats cove. [Survey](../../.local/qa/sol-surf-weir-banks/survey-delta.py) · [Cell-to-bank results](../../.local/qa/sol-surf-weir-banks/weir-recovery.json)

The updated build passed all 212 pending-coordinate Continue checks, covering all 106 cells with and without HM03. Native saves from all five affected pockets and a reachable water control passed two Save and Continue cycles. [Native saves](../../.local/qa/sol-surf-weir-banks/native.log) · [Pending coordinates](../../.local/qa/sol-surf-weir-banks/pending.log)

ROM SHA-256 `c8753dbbc58c81bbe8263ef1f5b82028b2c76ec6723e2eeda472eb1cdbb7d084`. ELF SHA-256 `406675662385bf470c66a06a1481d1105168d6feeacb981131f00904acad2a08`. [ROM](../../.local/qa/sol-surf-weir-banks/pokeemerald.gba) · [ELF](../../.local/qa/sol-surf-weir-banks/pokeemerald.elf)

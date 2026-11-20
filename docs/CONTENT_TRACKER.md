# Content tracker

## Opening

| Content | Source | State |
| --- | --- | --- |
| Seabell Town | `MeridianBreakwater` | Original town, dock, gauge, signs, and east gate |
| Starting home | `MeridianHome` | Original interior, spawn, and Aunt June healing |
| Larch's field lab | `MeridianLab` | Original interior, Larch, logbook, and three starter grants |
| Route 1 | `MeridianBrackish` | Original route, two trainers, encounter table, and cove cache |
| Lantern Center | `MeridianCenter` | Original Center layout with healing, storage access, and keeper dialogue |
| Starter choices | Lab scripts | Turtwig, Fennekin, and Froakie, all Lv. 5. Froakie has Protean and a Naive nature. |
| Finn | Trainer 855 | Rockruff Lv. 4 and a loss-tolerant gate battle |
| Pip and Molly | Trainers 856–857 | Surskit Lv. 4, Dewpider Lv. 4, and Wingull Lv. 5 across two battles |
| Route table | `gMeridianBrackish` | Wingull, Zigzagoon, Dewpider, Surskit, Wooper, and Lotad at Lv. 2–4 |
| Save and whiteout | Expansion save and map APIs | Original home and Center respawn points |
| Visual assets | Expansion tiles and NPC sprites | Temporary reused palette components and sprites composed into original maps |
| Music | Emerald cues in the pinned engine | All 65 registered maps have a theme, with native battle and healing cues |
| Regional map and title art | Engine assets | Planned Meridian replacements |

## Saltbloom Town extension

| Content | Source | State |
| --- | --- | --- |
| Route 2 | `MeridianCauseway` | Original boardwalk route with two gauges and two trainers |
| Saltbloom Town | `MeridianSaltwick` | Original town and salt beds with Nora, the survey lead |
| Saltbloom Supply | `MeridianSaltwickMart` | Buy and sell through the native shop. Stock includes reusable TM17 Protect. |
| Saltbloom Clinic | `MeridianSaltwickClinic` | Heal, use storage, and set the local whiteout checkpoint |
| Brine House | `MeridianSaltwickBrineHouse` | Etta's cottage off the market lane. Read her salt tally and receive two Oran Berries once. |
| Causeway survey | West and east gauge flags and a turn-in flag | Read both gauges in either order, report to Nora, and earn three Great Balls once |
| Ollie and Lena | Trainers 858–859 | Shroomish Lv. 6, Tympole Lv. 7, and Marill Lv. 7 |
| Route table | `gMeridianCauseway` | Marill, Tympole, Shroomish, Taillow, Wooper, and Wingull at Lv. 4–6 |
| Meridian Pokédex | `game/include/constants/meridian_dex.h` | Early entries include the Mudkip line for existing saves. See the current [availability report](AVAILABILITY.md). |

## First badge

| Content | Source | State |
| --- | --- | --- |
| Saltbloom Gym | `MeridianSaltwickGym` | Optional warm-ups with Cole in the middle lane, Ellis on the west and Nava on the east |
| Gemma | Trainer 863 | Roggenrola Lv. 10, Binacle Lv. 11, and Rockruff Lv. 11 with Rock Tomb and an Oran Berry |
| Shoal Badge and Rock Tomb | Gym event scripts | Badge opens the inspection shelf. Reusable TM39 can be collected later if the Bag is full. |
| Tidepool Cave | `MeridianTideCaves` | Two chambers, two optional trainers, a one-time Oran Berry cache, and the Reedbud Town survey ledger |
| Cave encounter table | `gMeridianTideCaves` | Makuhita, Shellos, Geodude, Roggenrola, Zubat, Binacle, and Rockruff at Lv. 7–9 |
| Regional availability | [Generated report](AVAILABILITY.md) | 110 indexed entries through Badge 8. One fresh save can obtain 100. |

## Second badge

| Content | Source | State |
| --- | --- | --- |
| Tidetop Trail | `MeridianTidetop` | Cave ladder and marsh crossing, two optional trainers, and a two-way connection to Reedbud Town |
| Trail encounters | `gMeridianTidetop` | Starly, Fletchling, Budew, Venipede, Taillow, and Lotad at Lv. 9–14. Starly and Fletchling are Lv. 13–14. |
| Reedbud Town | `MeridianReedbud` | Clinic, shop, Sluice Works, and the South Bank Nursery. Bess's wheel opens the boardwalk to the old drum and the nursery keeper's two Pecha Berries. |
| Clinic and shop | `MeridianReedbudClinic`, `MeridianReedbudMart` | Healing, storage, a local whiteout checkpoint, Great Balls, Super Potions, and field supplies |
| Field House | `MeridianReedbudFieldHouse` | A field station with bird sightings, training advice, and two Super Potions from Wren. |
| Reedbud Gym | `MeridianReedbudGym` | Opens after the old drum is inspected. Mallow watches the entrance, Taiga the center, and Sorrel the approach to Isla. Isla uses Shroomish Lv. 14, Lombre Lv. 15, and Roselia Lv. 16. |
| Reed Badge and Bullet Seed | Gym events | The native second badge flag and one reusable TM09. The receipt points to Cinder Quay. |

## Third badge

| Content | Source | State |
| --- | --- | --- |
| Sedge Flats | `MeridianSedgeFlats` | Reed Badge gate, the tide-gauge turnout, a shallow wooded backwater, and a dry approach to Linn's optional battle |
| Finn's rematch | Trainer 868 | Wingull Lv. 15 and Rockruff Lv. 16. Finn clears the bridge after a win. |
| Flats encounters | `gMeridianSedgeFlats` | Buizel, Mudbray, Sandile, Rolycoly, Numel, Growlithe, Tympole, and Pineco at Lv. 13–17. Buizel and Mudbray are Lv. 16–17. |
| Cinder Quay | `MeridianCinderQuay` | Clinic, supply shop, pier reward, kiln shed, and a north freight gate that opens with the Kiln Badge |
| Crew House and yard | `MeridianCinderCrewHouse`, `MeridianCinderQuay` | Working quarters by the quay. Milo offers two Burn Heals and advice for Tilda's team. |
| First Sluice scene | `MeridianCinderShed` | Rusk and the return manifest establish that the old drums worked. Inspecting the manifest opens the gym. |
| Cinder Quay Gym | `MeridianCinderGym` | Two ventilation valves. Kit waits below the shutters, Pyra between them, and Clay in the upper hall. Tilda uses Growlithe Lv. 18, Numel Lv. 19, and Torkoal Lv. 20. |
| Kiln Badge and Overheat | Gym events | Third badge, reusable TM50, and a shipping-record lead to Bellmouth City |

## Beyond the Kiln Badge

| Content | Source | State |
| --- | --- | --- |
| Kiln Road | `MeridianKilnRoad` | Two-way brickworks road with a covered yard and Lv. 17–20 wild Numel, Rolycoly, Sandile, Mudbray, Whismur, Growlithe, and Torkoal |
| Bellmouth City | `MeridianBellmouth` | Fog harbor, walkable viewing pier, clinic and shipping office. The east gate requires the Signal Badge and Pell's lead. |
| Bellmouth Clinic | `MeridianBellmouthClinic` | Healing, storage, and a whiteout checkpoint |
| Shipping Records | `MeridianBellmouthOffice` | Pell reveals the altered shipment and the carbon copy. A persistent flag changes the desk and NPC dialogue. |
| Bellmouth Gym | `MeridianBellmouthGym` | The short and long bells open the signal rail. Mara offers an optional Lv. 21 Whismur battle. |
| Orrin Bell and Badge 4 | Trainer 873 and Gym events | Staravia Lv. 21, Linoone Lv. 22, Loudred Lv. 23. Victory awards the Signal Badge and reusable TM05 Roar. |

## Foghorn Walk and Wrackford Port

| Content | Source | State |
| --- | --- | --- |
| Foghorn Walk | `MeridianFoghornWalk` | Cliff road, fog signal with a Magnet, Fisherman Olin, and Lv. 21–24 Electrike, Wingull, Chewtle, Lombre, Shroomish, and Gligar |
| Wrackford Port and Dry Dock | `MeridianWrackford`, `MeridianDryDock` | Quay, service pier, submerged device, and Finn's signal-log comparison. The north work gate opens with the Dock Badge. |
| Wrackford Clinic | `MeridianWrackfordClinic` | Healing, storage, and a whiteout checkpoint |
| Wrackford Gym | `MeridianWrackfordGym` | The berth report enables the west winch. An optional battle with Leda is available beside the gangway. |
| Renn Marlow and Badge 5 | Trainer 876 and Gym events | Pelipper and Lombre Lv. 25, Drednaw Lv. 27. Victory awards the Dock Badge and reusable TM03 Water Pulse. |

## Evolution in the playable build

The regional roster uses the pinned engine's species evolution tables. Turtwig evolves at Lv. 18 and 32. Fennekin and Froakie evolve at Lv. 16 and 36. Larch's Froakie retains Protean as Frogadier, then gains Gen 7 Battle Bond as Greninja. A qualifying knockout transforms it into Ash-Greninja for the battle.

| Line | Condition in the pinned ruleset |
| --- | --- |
| Azurill → Marill and Golbat → Crobat | Level up with high friendship. |
| Rockruff → Lycanroc | From Lv. 25, normal Rockruff becomes Midday outside of night or Midnight at night. Own Tempo Rockruff becomes Dusk in the evening. |
| Lombre → Ludicolo | Use a Water Stone. |
| Budew → Roselia → Roserade | Level up Budew with high friendship outside night, then use a Shiny Stone on Roselia. |
| Graveler → Golem and Boldore → Gigalith | Use a Linking Cord, the engine's single-player alternative to ordinary trade. |
| Growlithe → Arcanine and Magneton → Magnezone | Use a Fire Stone or Thunder Stone, respectively. |
| Gligar → Gliscor | Level up at night while holding a Razor Fang. |
| Pineco → Forretress | Level up to Lv. 31. |

Reedbud Supply stocks Water Stones and Shiny Stones. Quay Supply stocks Fire Stones, Thunder Stones, Linking Cords, and Razor Fangs. The [availability report](AVAILABILITY.md) tracks which families also need friendship, time, or new access.

## Wrackyard and Copperhold City

| Content | Source | Details |
| --- | --- | --- |
| Wrackyard | `MeridianWrackyard` | Two-way road between Wrackford Port and Copperhold City. Mack challenges first-time players at the eastern road with Lv. 25 Magnemite and Lv. 27 Mudbray. Dax and Soft Sand are in the optional lift turnout. |
| Wrackyard encounters | Land table | Mudbray, Sandile, and Drilbur at Lv. 26–29. Magnemite and Dedenne at Lv. 25–28. Dax's optional team adds Lv. 27 Mudbray. |
| Copperhold City tram | `MeridianCopperhold` | Three persistent relay repairs enable the two-way ride. Finn compares the berth and power logs. |
| Copperhold Clinic | `MeridianCopperholdClinic` | Healing, storage, and a whiteout checkpoint on the lower street. |
| Copperhold Gym | `MeridianCopperholdGym` | The test switch opens the center beam. Luce runs an optional battle in the lower bay. |
| Halda Finch and Badge 6 | Trainer 879 | Magneton and Dedenne Lv. 30, Manectric Lv. 32. Halda awards the Copper Badge and reusable TM34 Shock Wave on the follow-up conversation. |

## Copperline and Highmoor Town

| Content | Source | Details |
| --- | --- | --- |
| Copperline | `MeridianCopperline` | Copper Badge cut, rain, Finn's bridge rescue, Hard Stone, and Bram's optional battle. |
| Copperline encounters | Land table | Lv. 28–34 Manectric, Boldore, Corvisquire, Swellow, Rookidee, and Magnemite. |
| Highmoor Town | `MeridianHighmoor`, `MeridianHighmoorClinic` | Clinic healing, storage, and whiteout checkpoint. Finn and Wingull wait near the clinic. The east gate opens after the Summit Badge and Pell's survey. |
| Flying Gym | `MeridianHighmoorGym` | West and east deck levers, Nila's optional battle, and Corwin Gale's Pelipper Lv. 34, Corvisquire Lv. 35 and Staraptor Lv. 37. |
| Summit Badge | Trainer 882 | Speak to Corwin after the win for the badge and reusable TM40 Aerial Ace. |
| Signal Tower | `MeridianSignalTower` | Corwin's badge permits the receiver reset. Pell shares the raw survey and recalls a green shape over Hush Trench. The watch record names Rayquaza after the handoff. |

## Cloudstep Path and Coldrun Village

| Content | Source | Details |
| --- | --- | --- |
| Cloudstep Path | `MeridianCloudstep` | Tess challenges first-time players at the base of the west stairs with Lv. 34 Swellow and Lv. 36 Piloswine. The wind shelter is west of the stairs. Runa's optional ridge battle includes Lv. 37 Corvisquire. Land encounters span Lv. 32–38, including Vanillish with a 10% chance. |
| Coldrun Village | `MeridianColdrun`, `MeridianColdrunClinic` | Reservoir and spillway, healing, storage, and whiteout checkpoint. Coldrun Pass is signed closed. |
| Coldrun Icehouse | `MeridianColdrunIcehouse` | Mina's pressure log, Lv. 33–39 cold-adapted encounters including Lv. 35–39 Sealeo with a 16% chance, a native sliding-ice detour, and one Never-Melt Ice. |
| Ice Gym | `MeridianColdrunGym` | The winter intake lowers the crossing after Mina's log. Skye's optional practice team includes Lv. 39 Vanillish. |
| Glacier Badge | Trainer 885 | Petra Rime fields Abomasnow Lv. 40, Piloswine Lv. 41, and Walrein Lv. 44. The badge and reusable TM13 Ice Beam are awarded through follow-up dialogue. |

## Planned campaign

| Area | Planned scope |
| --- | --- |
| Settlements and routes | Sixteen settlements, including eight without Gyms, and thirteen named routes in current scope. [World map north star](REGION_PLAN.md#world-map-north-star) |
| Regional Pokédex | About 250 existing species with habitat, level, evolution, and availability verified. |
| Gyms and League | Eight leaders, Victory Road, Elite Four, Champion, and credits. Rayquaza descends at the Victory Road headland after the Hush Trench shutdown. |
| Exploration | Dungeons, short local detours, hidden items, and late-game revisits. [Side routes](REGION_PLAN.md#side-routes) |
| Postgame | Rematches, optional legends, extra exploration, and a Battle Tower-style challenge. |

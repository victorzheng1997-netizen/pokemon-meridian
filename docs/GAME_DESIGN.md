# Pokémon Meridian game design

Meridian is a classic GBA Pokémon adventure along a coast of tidal flats, working harbors, inland marshes, and wind-exposed uplands. The player starts as a volunteer on a small migration survey. Following the survey north leads to the Gym circuit and a conflict over the equipment that guides migrating Pokémon.

The playable build reaches the Glacier Badge at Coldrun Village.

## Player experience

- Explore a compact peninsula with sixteen planned settlements, split evenly between Gym and Gym-free towns. The current scope has thirteen named routes. Give each main-route town a landmark the player can recognize from the street. [World map north star](REGION_PLAN.md#world-map-north-star)
- Form a team from about 250 existing Pokémon, with encounter tables tied to habitat and a full availability audit before content lock.
- Follow eight gyms with short mechanical lessons. Major story scenes occur between stretches of uninterrupted exploration.
- Return to earlier areas along the main roads and the planned ferry. Give field discoveries, optional encounters, and items readable local approaches with an easy return. [Deferred shortcuts](REGION_PLAN.md#deferred-shortcuts)
- Run at 240 × 160 using native GBA palettes, tiles, and sprites. Check art in an emulator with scrolling, cutscenes, and characters present.

## Opening

Aunt June sends the player to Professor Larch's field lab at Seabell Town. The three starters are **Turtwig**, **Fennekin**, and **Froakie**, all level 5. Froakie has its hidden ability, Protean, and a Naive nature that raises Speed and lowers Special Defense. At Lv. 16 it becomes Frogadier and keeps Protean. At Lv. 36 it becomes Greninja with Gen 7 Battle Bond, allowing it to transform into Ash-Greninja in battle. Larch equips the player with a Pokédex, 10 Poké Balls, and 3 Potions. At the east gate, Finn tests their level 4 Rockruff against the starter. Both outcomes open Route 1. The path has optional cove supplies, two trainers, and a Center at Lantern Center. The keeper confirms that the route's gauge is sound and the Pokémon went quiet first.

Route 2 adds two survey gauges and a mixed Grass and Water encounter pool. Nora in Saltbloom Town compares the readings and grants three Great Balls. Saltbloom Town adds the first shop and a second clinic. Guided fresh-save runs reached Nora's survey turn-in with all three starters. The opening's 20–40-minute target still needs a first-time human playtest. Keep teaching through encounters and the environment. Someone who already knows how to catch a Pokémon should be able to start doing so immediately.

## Battle and progression

| Milestone | Target level band | Planning focus |
| --- | --- | --- |
| Starter and Route 1 | 2–5 | Capture practice and reading type matchups |
| Route 2 and Saltbloom Town | 4–7 | Raising a second team member and stocking supplies |
| Saltbloom Gym | 10–11 | Rock matchups, speed control, a reward for building a second partner |
| Gyms 2–3 | 13–25 | Status, type coverage, and Fire pressure |
| Gyms 4–6 | 29–39 | Coverage, mixed offense, paralysis |
| Highmoor Gym | 34–37 | Flying pivots, Tailwind, and mixed coverage |
| Coldrun Gym | 40–44 | Snow Warning, bulky Ice types, and Ground and Water coverage |
| Gym 8 | 41–47 | Bulky Ice teams and status recovery |
| Victory Road and League | 48–57 | Team depth, resource use, and coverage |
| Postgame | 60–75 | Rematches and varied opposing teams |

Use the expansion's capturing, bag, moves, statuses, abilities, evolution, trainer AI, storage, saving, and physical/special split. Reusable TMs are enabled. The summary screen's move-relearning capability is available in the engine and needs an acceptance test with the first evolved teams. Keep field abilities gated by progression and usable without permanently occupying a move slot where engine support permits it.

Finn keeps Rockruff as their recognizable partner. Later encounters expand the team with coastal and upland catches. Each rematch should reflect where Finn has been working and what they have learned.

## Availability and balance

Maintain the Pokédex roster with each species' earliest legal source, form, evolution, and version or time restrictions. Reserve at least two practical answers to each gym before its badge, including a catch possible without beating the preceding optional dungeon. Keep training and healing reachable between attempts. Losing to a Gym Leader on the first visit is expected for some parties. Evaluate the prepared rematch before changing a leader's team. Give ordinary trainers room to teach type matchups and give leaders stronger teams, held items, and smarter decisions.

The first two routes offer ten distinct wild species. Wingull and Zigzagoon are common on Route 1, while Marill and Tympole are common on Route 2. Tidepool Cave adds seven Lv. 7–9 catches, including Rockruff. Makuhita and Shellos can be caught before Gemma, with Wooper and Shroomish available on Route 2. After the Shoal Badge, Tidetop Trail adds Starly, Fletchling, Budew, and Venipede. Starly and Fletchling give each starter a way to prepare for Isla. Sedge Flats opens after the Reed Badge and offers Buizel and Mudbray before Tilda, with Pineco as an uncommon woodland catch. Kiln Road adds Whismur and Torkoal and gives players another chance to catch Rolycoly before Orrin. Foghorn Walk's Electrike and Shroomish prepare for Renn's Pelipper and Drednaw. Gligar offers a later Ground/Flying option. Wrackyard brings back Mudbray and Sandile near Halda's Gym and adds Drilbur, Magnemite, and Dedenne. Copperline adds the Rookidee line and brings Manectric and Boldore closer to Highmoor Town for electric and rock answers. Cloudstep Path and the Coldrun Icehouse add Snover, Swinub, Vanillite, and Spheal and their evolutions. The 110-entry Meridian Pokédex includes these habitats, starter families, trainer sightings, and the Mudkip family from earlier saves. Later areas add more water, ruins, and woodland habitats. Add fishing and Surf tables when those field actions are obtainable. [Regional availability](AVAILABILITY.md) · [250-species roster plan](POKEDEX_ROSTER_PLAN.md)

## Visual direction

Seabell Town uses pale stone paving and dock timber against muted grass and coastal water. Route 1's grass breaks around gravel paths and a shallow pool. Lantern Center's red roof is visible from the approach. Preserve recognizability at 1×. Give important interiors a clear entrance, an uninterrupted line of sight to the service or person, and room for interaction from more than one angle.

The opening uses native tiles and temporary inherited character assets. Larch, Finn, the Gym and League cast, the title, the region map, and key landmarks need bespoke presentation and in-game review. Track asset provenance alongside source changes.

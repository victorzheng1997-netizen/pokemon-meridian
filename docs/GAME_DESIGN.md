# Pokémon Meridian game design

Meridian is a classic GBA Pokémon adventure along a coast of tidal flats, working harbors, inland marshes, and wind-exposed uplands. The player starts as a volunteer on a small migration survey. Following the survey north leads to the Gym circuit and a conflict over the equipment that guides migrating Pokémon.

The playable build reaches Saltwick's first gym and the inspection shelf in Tide Caves.

## Player experience

- Explore a compact region with roughly 12 settlements, 18 routes, and landmarks that are identifiable from a single screen.
- Form a team from about 250 existing Pokémon, with encounter tables tied to habitat and a full availability audit before content lock.
- Follow eight gyms with short mechanical lessons. Major story scenes occur between stretches of uninterrupted exploration.
- Revisit earlier areas via field abilities, back roads, and ferries. Place optional items and species in small loops with clearly readable exits.
- Run at 240 × 160 using native GBA palettes, tiles, and sprites. Check art in an emulator with scrolling, cutscenes, and characters present.

## Opening

Mara sends the player to Professor Sedge's field lab at Breakwater Reach. The three starters are **Turtwig**, **Fennekin**, and **Mudkip**, all level 5. Sedge equips the player with a Pokédex, 10 Poké Balls, and 3 Potions. At the east gate, Tern tests their level 4 Rockruff against the starter. Both outcomes open Brackish Path. The path has optional cove supplies, two trainers, and a Center at Lantern Station. The keeper confirms that the route's gauge is sound and the Pokémon went quiet first.

Lantern Causeway adds two survey gauges and a mixed Grass and Water encounter pool. Neri in Saltwick compares the readings and grants three Great Balls. Saltwick adds the first shop and a second clinic. A guided fresh-save run reached Neri's survey turn-in in 11:23 of game time. The opening's 20–40-minute target still needs tuning and a first-time human playtest. Keep teaching through encounters and the environment. Someone who already knows how to catch a Pokémon should be able to start doing so immediately.

## Battle and progression

| Milestone | Target level band | Planning focus |
| --- | --- | --- |
| Starter and Brackish Path | 2–5 | Capture practice and reading type matchups |
| Lantern Causeway and Saltwick | 4–7 | Raising a second team member and stocking supplies |
| Saltwick Gym | 10–12 | Rock matchups, speed control, a reward for building a second partner |
| Gyms 2–3 | 13–25 | Status and weatherless Fire pressure |
| Gyms 4–6 | 29–39 | Coverage, mixed offense, paralysis |
| Gyms 7–8 | 41–47 | Flying pivots, bulky Ice teams, status recovery |
| Victory Road and League | 48–57 | Team depth, resource use, and coverage |
| Postgame | 60–75 | Rematches and varied opposing teams |

Use the expansion's capturing, bag, moves, statuses, abilities, evolution, trainer AI, storage, saving, and physical/special split. Reusable TMs are enabled. The summary screen's move-relearning capability is available in the engine and needs an acceptance test with the first evolved teams. Keep field abilities gated by progression and usable without permanently occupying a move slot where engine support permits it.

Tern keeps Rockruff as their recognizable partner. Later encounters expand the team with coastal and upland catches. Each rematch should reflect where Tern has been working and what they have learned.

## Availability and balance

Maintain the Pokédex roster with each species' earliest legal source, form, evolution, and version or time restrictions. Reserve at least two practical answers to each gym before its badge, including a catch possible without beating the preceding optional dungeon. Design first for players with an underleveled starter and a few route catches. Use held items and smarter AI for challenge without making every normal trainer a boss fight.

The first two routes offer ten distinct wild species. Wingull and Zigzagoon are common on Brackish Path, while Marill and Tympole are common on Lantern Causeway. Tide Caves adds six Lv. 7–9 catches. Makuhita and Shellos can be caught before Mica, with Wooper and Shroomish available on the Causeway. The 49-entry Meridian Pokédex includes these habitats, starter families, and trainer sightings. Some dex entries require later sources. Later areas add water, caves, ruins, woodland, ridge, industrial, and cold habitats. Add fishing and Surf tables when those field actions are obtainable. Review species availability before promising a finished regional Pokédex.

## Visual direction

Breakwater uses pale stone paving and dock timber against muted grass and coastal water. Brackish Path's grass breaks around gravel paths and a shallow pool. Lantern Station's red roof is visible from the approach. Preserve recognizability at 1×. Give important interiors a clear entrance, an uninterrupted line of sight to the service or person, and room for interaction from more than one angle.

The opening uses native tiles and temporary inherited character assets. Sedge, Tern, the Gym and League cast, the title, the region map, and key landmarks need bespoke presentation and in-game review. Track asset provenance alongside source changes.

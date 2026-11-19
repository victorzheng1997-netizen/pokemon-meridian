# Pokémon Meridian

An original GBA fan adventure set on the Meridian Coast. The playable build follows a new trainer from Seabell Town through Coldrun Village's Glacier Badge, the eighth Gym Badge.

## Build on Apple Silicon

From the repository root, with Xcode Command Line Tools, Homebrew, and Python 3 available:

```sh
./scripts/setup-macos
./scripts/build-rom
open -a "$PWD/.local/tools/mGBA.app" "$PWD/.local/engine/pokeemerald.gba"
```

The setup script places the compiler, editor, and emulator in `.local/tools/`. The build pins [pokeemerald-expansion 1.17.2](https://github.com/rh-hideout/pokeemerald-expansion/releases/tag/expansion/1.17.2), builds from its source and data, and generates the ROM locally. Expansion's documented devkitARM installation can also be used by setting `DEVKITARM`. The local Apple Silicon setup uses the upstream-documented `TOOLCHAIN` override with Arm GNU 14.2.Rel1.

Pick Turtwig, Fennekin, or Froakie in Larch's lab and meet Finn at the east gate. Froakie starts with Protean and a Naive nature, then gains Battle Bond when it evolves into Greninja at Lv. 36. Follow Route 1 past Lantern Center, check both gauges on Route 2, and bring the readings to Nora in Saltbloom Town. Heal and resupply in Saltbloom Town, then train in Tidepool Cave and challenge Gemma in the gym. The Shoal Badge opens the cave's inspection shelf. Save from the Start menu. Keep a copy of your .sav before trying a development build.

Take the ladder beside the cave ledger to Tidetop Trail. The trail leads to Reedbud Town, where the old drum at the Sluice Works opens the way to Isla's gym.

Use the Reed Badge to leave Reedbud Town's east gate for Sedge Flats. Rematch Finn at the crossing, then follow the shipping records to Cinder Quay's kiln shed. Two valves open the practice floor at Tilda's gym.

The Kiln Badge opens the freight gate beside Cinder Gym. Follow Kiln Road past the brickworks to Bellmouth City. Heal at the west turn and visit Pell at the shipping office. Next door, match the training call at Bellmouth Gym to challenge Orrin for the Signal Badge.

With the Signal Badge and Pell's berth number, leave Bellmouth City east along Foghorn Walk. In Wrackford Port, follow the quay to Finn at Dry Dock's berth three. Check the water beside the hull, then use the west winch at Wrackford Gym to reach Renn. Speak to Renn after defeating him to collect the Dock Badge and Water Pulse.

After claiming the Dock Badge, take Wrackford Port’s north road through Wrackyard. Heal at Copperhold Clinic and reset the three relays beside the clinic, the tram station, and the east yard. Step through the red door at the lower depot to ride up. Step through the upper station's red door under the green roof to ride down. On the terrace, use the Gym's test switch to reach Halda Finch. Speak to her after the win for the Copper Badge and TM34 Shock Wave.

With the Copper Badge, follow the trail north from the upper terrace into Copperline. Speak to Finn at the damaged footbridge, then turn the hand winch behind you. Cross to Highmoor Town, heal at the clinic, and open the Gym gates with the west lever followed by the east lever. Speak to Corwin after winning for the Summit Badge and TM40 Aerial Ace. Reset the receiver in the signal tower east of the Gym, then talk to Pell for the raw survey.

With the Summit Badge and survey, take Cloudstep Path east from Highmoor Town. Heal at Coldrun Village's clinic, ask Mina for the pressure log at the Icehouse, then use the winter intake inside the Gym. Speak to Petra after the battle for the Glacier Badge and reusable TM13 Ice Beam. Coldrun Pass remains closed while the crews clear the upper road.

Take the lane beside Saltbloom Town's market stall to visit Etta at Brine House. Reedbud Town's Field House has local bird sightings and trail supplies. Once the sluice plank is down, it leads past the old drum to the South Bank Nursery. The Crew House sits beside Cinder's loading quay.

Look for Rockruff in Tidepool Cave, Pineco in Sedge Flats, Torkoal on Kiln Road, and Gligar on Foghorn Walk. Reedbud Supply sells Water and Shiny Stones. Quay Supply sells Fire and Thunder Stones, Linking Cords, and Razor Fangs. [Pokédex availability](docs/AVAILABILITY.md)

## Project references

- [World map north star](docs/REGION_PLAN.md#world-map-north-star), [game design](docs/GAME_DESIGN.md), and [story](docs/STORY.md)
- [Architecture and editing workflow](docs/TECHNICAL_ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md) and [content tracker](docs/CONTENT_TRACKER.md)
- [250-species Pokédex roster plan](docs/POKEDEX_ROSTER_PLAN.md)
- [Test plan](docs/TEST_PLAN.md) and [development log](docs/DEV_LOG.md)

Based off [RHH's pokeemerald-expansion 1.17.2](https://github.com/rh-hideout/pokeemerald-expansion/) and the pret contributors. Pokémon and the inherited assets belong to their respective rights holders. This repository tracks Meridian's source changes. Local ROMs and saves stay in the ignored build directory.

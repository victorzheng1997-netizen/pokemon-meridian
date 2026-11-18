# Pokémon Meridian

An original GBA fan adventure set on the Meridian Coast. The playable build takes a new trainer from Breakwater Reach to Saltwick and its first gym.

## Build on Apple Silicon

From the repository root, with Xcode Command Line Tools, Homebrew, and Python 3 available:

```sh
./scripts/setup-macos
./scripts/build-rom
open -a "$PWD/.local/tools/mGBA.app" "$PWD/.local/engine/pokeemerald.gba"
```

The setup script places the compiler, editor, and emulator in `.local/tools/`. The build pins [pokeemerald-expansion 1.17.2](https://github.com/rh-hideout/pokeemerald-expansion/releases/tag/expansion/1.17.2), builds from its source and data, and generates the ROM locally. Expansion's documented devkitARM installation can also be used by setting `DEVKITARM`. The local Apple Silicon setup uses the upstream-documented `TOOLCHAIN` override with Arm GNU 14.2.Rel1.

Pick Turtwig, Fennekin, or Mudkip in Sedge's lab and meet Tern at the east gate. Follow Brackish Path past Lantern Station, check both gauges on Lantern Causeway, and bring the readings to Neri in Saltwick. Heal and resupply in Saltwick, then train in Tide Caves and challenge Mica Voss in the gym. The Shoal Badge opens the caves' inspection shelf. Save from the Start menu. Keep a copy of your .sav before trying a development build.

## Project references

- [Game design](docs/GAME_DESIGN.md), [region plan](docs/REGION_PLAN.md), and [story](docs/STORY.md)
- [Architecture and editing workflow](docs/TECHNICAL_ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md) and [content tracker](docs/CONTENT_TRACKER.md)
- [Test plan](docs/TEST_PLAN.md) and [development log](docs/DEV_LOG.md)

Based off [RHH's pokeemerald-expansion 1.17.2](https://github.com/rh-hideout/pokeemerald-expansion/) and the pret contributors. Pokémon and the inherited assets belong to their respective rights holders. This repository tracks Meridian's source changes. Local ROMs and saves stay in the ignored build directory.

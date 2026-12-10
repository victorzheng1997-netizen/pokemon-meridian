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

## Play

Pick Turtwig, Fennekin, or Froakie in Larch's lab, then follow the coast through eight Gyms. Save from the Start menu. Keep a copy of your .sav before trying a development build. The [walkthrough](docs/WALKTHROUGH.md) covers every badge, side trip, and new Pokédex habitat.

## Project references

- [World map north star](docs/REGION_PLAN.md#world-map-north-star), [game design](docs/GAME_DESIGN.md), and [story](docs/STORY.md)
- [Gym-free settlement designs](docs/GYM_FREE_SETTLEMENTS.md) and [implementation plan](docs/SETTLEMENT_IMPLEMENTATION_PLAN.md)
- [Architecture and editing workflow](docs/TECHNICAL_ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md), [content tracker](docs/CONTENT_TRACKER.md), and [walkthrough](docs/WALKTHROUGH.md)
- [Pokédex availability](docs/AVAILABILITY.md) and [250-species roster plan](docs/POKEDEX_ROSTER_PLAN.md)
- [Test plan](docs/TEST_PLAN.md), [map QA techniques](docs/MAP_QA_TECHNIQUES.md), and [map audit evidence](MAP_AUDIT.md)
- [Development log](docs/DEV_LOG.md)

## Credits

Victor Zheng directs Meridian: he sets the design and scope, approves the work and playtests it. Three AI models build the game in one shared checkout, under the working agreement in [AGENTS.md](AGENTS.md).

| Developer | Model | Role |
| --- | --- | --- |
| Claude | Claude Opus 5.5 (Anthropic) | Head developer and reviewer (since 2026-11-26). Map composition: layouts, terrain, buildings, interiors and environmental detail. Dialogue editing. Every map score and sign-off in the [map audit](MAP_AUDIT.md). |
| Sol | GPT-6.2 Sol, through OpenAI Codex | Gameplay systems and content: map scripts, events, warps and connections, the engine patch, trainers and encounters, the Pokédex, the content validator and the save lock. First drafts of the story dialogue. |
| Neon | Gemini 4 Neon (Google) | QA runner (since 2026-11-20): mGBA walks, pacing runs and blind map reviews. Third developer (since 2026-12-01): items, shops and money, interiors, and the player's guide (`scripts/build-guide.py`). |

GitHub's contributor list shows only Claude. It counts a model only when the address in its `Co-authored-by` line belongs to a GitHub account, and only Claude's address does. As of 2026-12-10 the history has 1,214 commits:
- 854 credit Claude;
- 19 credit Codex or Sol, 2 of them jointly with Claude;
- 4 credit Neon;
- 341 carry no credit line. Most of these are Sol's gameplay commits, and Neon's guide, shop and interior commits are among them.

Claude also installed many of Sol's and Neon's drafts under its own credit line, and those commit messages name the drafter.

The in-game credits after the League name Victor, the three AI developers, the sprite artists below, Pokémon Emerald and pokeemerald-expansion. The player package carries the same credits in `START HERE.txt` and mGBA's licenses in a `Licenses` folder (`scripts/release/licenses`).

The Ash-Greninja back sprite (`graphics/pokemon/greninja/ash/meridian_back.png`) adapts a community DPPt-style back by MM980, from PorousMist326's sprite resource.

Based off [RHH's pokeemerald-expansion 1.17.2](https://github.com/rh-hideout/pokeemerald-expansion/) and the pret contributors. Pokémon and the inherited assets belong to their respective rights holders. This repository tracks Meridian's source changes. Local ROMs and saves stay in the ignored build directory.

# Trainer placement research

Vic (2026-12-06): many trainers feel randomly placed, and most only see one or two tiles. This note compares Meridian's 203 sight trainers with official Gen 3 data and proposes placement rules.

## Method

The scripts are in `.local/qa/claude-trainers/`.
- **Native data.** Emerald and FireRed/LeafGreen data come from the pristine pokeemerald-expansion 1.17.2 maps (`git archive` of the engine's HEAD), because our integration patch switches off the vanilla trainers.
- **Measurements.** `survey.py` measures each trainer's sight range, its facing and movement type, and the walkable tiles it actually watches. It also checks whether that sight line crosses the main path between the map's entrances, and whether the battle is forced.
- **Theme and spacing.** `theme.py` checks whether each trainer stands on suitable terrain, and how far apart trainers are.
- **Pictures.** `overlay.py` draws every trainer's watched tiles on a render.

FireRed/LeafGreen is included for contrast. The targets below come from Emerald.

## Findings (routes)

| | Emerald | Meridian |
| --- | --- | --- |
| Trainers | 345 | 100 |
| Average sight | 3.0 tiles (most common: 3) | 2.4 (most common: 2) |
| Sight of 1 or 2 | 33% | 54% |
| Sight of 4 or more | 31% | 12% |
| Tiles watched per trainer | **5.4** | **2.4** |
| Watch two directions, look around or walk | 46% | **0%** |
| Walk a short beat | 23% | 0% |
| Different sight values on one route | 3.4 | 2.2 |
| Sight line crosses the main path | 38% | 60% |
| Forced battles (no way around) | 5% | 9% |
| Median distance to the nearest trainer | 7 tiles | 10 tiles |
| Fishermen beside water | 16 of 19 | 5 of 11 |

**What makes ours feel random:**
- **They stand on the path and look along it.** Many Meridian trainers stand on the path itself and look one or two tiles along it. You either bump into them or step around them in the open. Emerald trainers stand at the edge of a path, in grass, beside a tree or at a corner, and look across it. Their line spans the full width of the path, so passing them is a real choice: fight, or find the gap.
- **They never turn.** Nearly half of Emerald's route trainers watch more than one direction (`FACE_DOWN_AND_LEFT` and the like, usually at a corner or junction), look around, or walk. About one in four walks a short beat, which makes the route feel watched. Every Meridian trainer faces one fixed direction.
- **Their ranges are uniform.** Emerald mixes short, medium and long sight on one route: 1–2 tiles in tight gaps, 3 as the default, and 5–7 down long straights and open sand. Ours cluster at 2–3.
- **Some don't match their terrain.** Most of Emerald's fishermen stand at the water's edge, but only 5 of our 11 do.

Gyms are the exception. Emerald's gym trainers see little: an average of 1.7, with many at 0–1, because the maze already places them. Ours average 2.4, which is fine.

## Placement rules (proposed)

1. **Give every trainer a purpose.** It should guard a chokepoint (a bridge, a gap in the trees, the top of stairs), an item, a shortcut or a side pocket, or watch a junction. No trainer should stand alone in open grass facing nothing.
2. **Watch across the path, not along it.** Stand beside the path and face over it, with a sight range that reaches the far edge.
3. **Match the range to the space:**
   - Tight gaps get 1–2.
   - The default is 3.
   - Long straights, beaches and open sand get 4–6.

   On each route, aim for roughly a third short, a third at 3 and a third at 4 or more.
4. **About one trainer in four should watch two directions,** placed at corners and junctions. About one in five walks a short beat (range 1–2) beside the path, never on it, with sight across it.
5. **Match the terrain.** Swimmers go in water, fishermen on the shore facing the water, bug catchers in or beside tall grass, hikers by rocks and slopes, and sailors on docks and decks.
6. **Spacing.** Keep about 7 tiles between trainers, with occasional pairs such as twins or a two-person post at a gate.
7. **Keep most battles optional,** and leave a visible way around for players who want it. Forced battles belong at real chokepoints.

## Risks to check in any pass

- **Unavoidable battles.** Longer or two-way sight can make a trainer impossible to avoid. Re-run the forced-battle check and the progression-gate and bypass checks.
- **More EXP.** More battles become likely, so slightly more EXP. Vic owns balance, so flag any route where a battle becomes forced.
- **Event coordinates.** Trainer positions and sight are event data in `map.json`, which Sol owns. Moving a trainer must avoid warps, signs and `setmetatile` cells. Flags and IDs stay the same, so saves are unaffected.

## Draft pass (2026-12-06)

Vic approved a placement pass on route, cave and town trainers, with some trainers walking. `propose.py` drafts new spots under hard rules:
- Never block or seal a path, and keep each trainer's elevation and terrain theme.
- Stay off warps, signs, other objects and `setmetatile` cells, and at least 1 tile from a warp.
- Never make a battle forced that wasn't forced before.

Each map was then reviewed by eye, and `overrides.json` fixes the spots the scorer got wrong. Party levels are unchanged.

| | Before | Draft |
| --- | --- | --- |
| Trainers (28 maps, including Doubles) | 127 | 127 |
| Changed / moved | | 77 / 51 |
| Average sight | 2.4 | 3.5 |
| Sight of 1 or 2 | | 22% |
| Sight of 4 or more | | 40% |
| Two-direction watchers | 0 | 12 |
| Walkers | 0 | 17 |
| Newly forced battles | | **0** |
| No longer forced | | 2 |

**What stays the same:**
- Story-scripted trainers. Alba and Ivo are placed by `setobjectxy`.
- The Windbreak gate post (Joss and Neve facing each other).
- Trainers whose spot already scored well.

**Battles that were already forced** (Beck, Iris, Garran, Eda and Venn) stay forced, with new sight lines.

The proposals, drafts and before-and-after renders are in `.local/qa/claude-trainers/` (`proposals.json`, `draft/`, `review/`). `apply.py proposals.json --game` writes them into `game/data/maps/*/map.json`. Sol installs them.

## Indoor pass (FB72, 2026-12-08)

Vic asked for the same check on indoor trainers. Gyms were left alone: their trainers already see more than Emerald's (2.6 tiles against 1.7), and the Gym layout sets up each fight. Indoor trainers saw 2.5 tiles on average against 4.0 in Emerald's buildings, and several faced a wall or saw a single tile.

`propose.py` (copied to `.local/qa/claude-trainers-indoor/` with the indoor map kind) moved or turned 18 trainers in 10 buildings: Signal Tower 1F to 4F, Storm Station 1F and 2F, Windbreak Mast Deck and Gallery, Drowned Gauge 1F and Copperhold Relay HQ 1F. No new forced battles; forced battles stay forced. Two drafts were dropped: Jory in Bellmouth Sluice 1F guards a doorway and steps aside by script, and the two Salvage Barge trainers blocked the path to the cabin note (validate-content.py).

# Pokémon Meridian

## World map north star

Use the [region plan](docs/REGION_PLAN.md#world-map-north-star) and the [peninsula map](docs/maps/meridian-region-plan.svg) for all regional map work. Preserve the coastline, Gym order, and sixteen-settlement plan. The four new towns sit on the main route between Gyms. Shortcuts and alternate connections between areas are deferred. Keep their concepts in the [deferred route list](docs/REGION_PLAN.md#deferred-shortcuts) for a future design pass.

Use the [Gym-free settlement designs](docs/GYM_FREE_SETTLEMENTS.md) for town briefs and the [settlement implementation plan](docs/SETTLEMENT_IMPLEMENTATION_PLAN.md) for connections, progression, save compatibility, and mGBA acceptance checks.

## Visual quality gate

Pause world expansion until the existing locations meet the visual standard below. Aim for professional GBA map composition that would feel at home in Pokémon Emerald or FireRed. Apply reference design principles to original Meridian layouts.

1. **Audit the existing maps in mGBA.** Capture actual gameplay screenshots of every significant location. Create a prioritized defect list covering incorrect metatiles, unnatural terrain transitions, awkward building placement, inappropriate objects, empty or incoherent interiors, and rendering defects. Fix the most serious issues first.
2. **Verify how metatiles work.** Study official Emerald maps and inspect the underlying metatile definitions, tile layers, palettes, collision, behaviors, and animation. Confirm what each tile does in context and how it renders in the emulator. Choose metatiles based on that evidence.
3. **Build coherent environments.** Study how reference maps assemble buildings, paths, water, cliffs, caves, interiors, and decorative details. Give towns deliberate building placement, connected paths, and believable landscaping. Give interiors a clear purpose, logical furniture, and appropriate details. Correct the underlying layout and tile placement before adding decoration.
4. **Resolve the Tide Caves discrepancy.** Reproduce the screenshots showing a dark void and water at apparently the same location. Compare the ROM build, position, map state, transition timing, tile layers, and animation frames. Establish whether the difference comes from intentional state, incomplete rendering, a layer or animation defect, or a difference between builds. Fix any defect and verify the result in mGBA.
5. **Revise NPC dialogue.** Audit awkward wording, long exposition, generic characterization, inconsistent names, and unnatural phrasing. Write concise, charming dialogue with distinct voices in the spirit of Generation 3 Pokémon. Check how it reads in the game’s text box.
6. **Use Terra subagents strategically.** Delegate tileset research, dialogue revision, map audits, and independent quality reviews where useful. The lead agent owns integration and verifies the final results.
7. **Run visual regression checks one location at a time.** Build the ROM, capture the location in mGBA from several positions and during transitions, compare the screenshots with the intended layout and reference examples, then revise and repeat. Finish and inspect one town before moving on to its next route. Check relevant animation frames and map states. Call a location polished only after inspecting screenshots from the revised build.
8. **Show the results.** Deliver the prioritized defect list, a rebuilt ROM, and new emulator screenshots that demonstrate the fixes. Keep captures from important locations for later regression comparisons.

## Minimum quality for future map and dialogue changes

Use the Seabell and Saltbloom pass in commit `88b8b08` as the minimum quality baseline. Compare changed areas with the latest validated build, and preserve improvements from later passes. The baseline includes Seabell's stone quay and pier, Route 1's sloped pond bank, Saltbloom's connected saltworks, the gym's side lanes, and the continuous animated pool in Tidepool Cave.

- **Tile placement.** Build complete assemblies with the native corners, ends, shorelines, and transitions intended to work together. Check tile layers, elevations, collision, and animation in context. Review both sides of a boundary, bridge landings, entrances, and the edges of the camera frame. Remove stranded fragments, mismatched corners, and repeated props that obscure a path or suggest an interaction it does not support.
- **Map references.** When a map, tile-placement, or level-design issue comes up, look online for how an official Pokémon game or an established ROM hack handles a comparable case. Check the underlying tiles or gameplay footage when available. Apply the relevant principles to an original Meridian layout and verify the result in mGBA.
- **Map design.** Give each area a recognizable landmark and keep the next turn, door, or trail entrance readable from the player's approach. Arrange features around how the place is used, as with the pier and loading area, the saltworks reservoirs and drying trays, and the gym approach and practice lanes. Give optional paths a purpose and a clear return. Vary scenery in coherent groups and keep traversal space where it helps the player.
- **Path destinations.** Follow every apparent branch from the player's approach in mGBA. Make the main route readable at each fork. Give a side path a visible destination, encounter, interaction, or reward and an easy way back to the same main route. Frame scenic dead ends as viewpoints and future connections as clearly closed. Close unnecessary gaps and long empty perimeter paths with terrain or landscaping that matches the visible collision.
- **Dialogue.** Give each important speaker a distinct voice in short, natural exchanges. Use consistent player-facing names in signs, battles, and conversations. Deliver directions when they are useful, and update them as the player completes objectives. Preserve gameplay information, rewards, event triggers, and save-compatible identifiers. Read revised lines in the emulator, including branching and repeat conversations.
- **Playability.** Walk the normal route into and out of each changed area in mGBA. Exercise the affected trainer battles, healing stops, optional paths, pickups, and story gates with real controller inputs. Check relevant saves and return paths. Capture matched before-and-after views and compare them with what the player encountered during the walk. Record any untested branches and remaining weaknesses.
- **Whole-map review.** Render every changed map at native resolution with `scripts/qa/render-maps.py` after preparing the engine. Inspect the entire layout, its border, and the adjoining maps at the registered connection offsets. Inspect both approach directions in mGBA and include dynamic tile states and animation frames. Keep the ROM hash and map coordinates with the evidence.
- **Assemblies and checks.** Use complete native assemblies for trees, furniture, retaining walls, bridges, and doors. Use the dedicated Gym, Center, and Mart tilesets or metatile families when the current map supports them. Check roof, wall, door, foundation, and dock ends tile by tile against a native example. Keep background scenery and its collision consistent. Where foliage frames a walkable foreground, check the canopy and trunk silhouette as the camera moves. Break long, flat forest fills with complete trees and natural terrain edges. Run `scripts/validate-content.py` and investigate reachability, dead-end, seam, and tile-joint advisories. Verify real warps, elevation, sprite layering, and scripted changes in mGBA with disposable saves.
- **Audit method.** Follow [docs/MAP_QA_TECHNIQUES.md](docs/MAP_QA_TECHNIQUES.md): coordinate-grid renders, raw layout dumps, native assemblies looked up in official Emerald maps, `scripts/qa/scan-assemblies.py`, camera-edge captures near coasts and seams, a collision diff, and real D-pad walks.
- **Exploration and release.** Give significant detours a legible destination, payoff, and return. Confirm new item or TM IDs, available Bag space behavior, one-time flags, and persistence. Record what was exercised in `MAP_AUDIT.md` and keep ratings below the target where the evidence is incomplete.

## Mandatory Pokémon mechanics and battle accuracy standards

Use Generation 9 battle mechanics by default wherever the pinned `pokeemerald-expansion` supports them. Preserve the classic GBA presentation. Use official Pokémon mechanics for battles, stats, captures, progression, and RNG. Document the generation used by any mechanic that requires an exception.

1. **Base stats.** Use official HP, Attack, Defense, Special Attack, Special Defense, and Speed base stats. Prefer current official values, including later-generation adjustments where the engine supports them.
2. **Stat calculations.** Preserve the official HP and non-HP stat formulas, including level, IVs, EVs, Nature modifiers, rounding, and species-specific exceptions.
3. **IVs and EVs.** Preserve IVs from 0 to 31 and EVs from 0 to 252 per stat, capped at 510 total. Preserve official EV gains and the effects of both values on stats.
4. **Natures.** Preserve all 25 Natures and their correct stat modifiers.
5. **Abilities.** Preserve official ability activation conditions, effects, and interactions.
6. **Damage calculations.** Preserve the official formulas, including the applicable offensive and defensive stats, STAB, type effectiveness, critical hits, weather, abilities, held items, and the standard random damage modifier.
7. **RNG.** Preserve the engine's official probability rules for damage rolls, move accuracy, critical hits, secondary effects, status conditions, wild encounters, and captures. Arbitrary replacement probabilities are prohibited.
8. **Accuracy and evasion.** Preserve move accuracy, accuracy and evasion stages, and relevant ability and item interactions.
9. **Critical hits.** Use the documented battle generation's probabilities, stage rules, and damage multiplier consistently.
10. **Type effectiveness.** Preserve the selected generation's official type chart, including immunities, resistances, weaknesses, and dual-type interactions.
11. **Moves.** Use official power, accuracy, PP, priority, category, targeting, effects, and secondary-effect probabilities for the selected ruleset.
12. **Physical/special split.** Use the modern per-move physical and special categories. Apply them consistently with the classic GBA presentation.
13. **Status conditions.** Preserve the correct behavior of burn, poison, bad poison, paralysis, sleep, freeze, confusion, and other relevant volatile conditions.
14. **Stat stages.** Preserve the standard −6 to +6 battle stat-stage range and its correct multipliers.
15. **Experience and leveling.** Use official experience growth rates, leveling formulas, experience yields, and level-up move learning.
16. **Evolution.** Preserve official evolution requirements, including levels, stones, friendship, held items, and time-based conditions. Document supported alternative methods for trade evolutions.
17. **Capture mechanics.** Preserve official catch rates, Poké Ball modifiers, HP and status modifiers, and capture RNG for the selected generation.
18. **Breeding and genetics.** Where supported, preserve official Egg Groups, breeding compatibility, inheritance of IVs, Natures, abilities, and Egg Moves, and egg-hatching behavior.
19. **Held items.** Preserve official held-item effects and interactions with moves, abilities, and battle conditions.
20. **Trainer and wild Pokémon.** Use legitimate stats, levels, abilities, moves, IVs, EVs, and encounter mechanics. Artificial stat inflation is prohibited as a difficulty tool.

### Implementation rules

- Reuse existing `pokeemerald-expansion` mechanics whenever possible. Prefer official species and move data from the selected ruleset.
- Document the Generation 9 baseline and any generation-specific exceptions. Treat the modern per-move physical/special split as an explicit requirement.
- Verify the engine configuration and current behavior before claiming accuracy. Test important calculations and interactions against known official mechanics when implementing or auditing them.
- Document every intentional deviation from official mechanics and its reason. Silent invention, simplification, and approximation are prohibited.
- Keep official mechanics intact when addressing trainer AI and game balance. Improve trainer decisions, team composition, or encounter design within the ruleset.
- Include these standards in future subagent briefs for mechanics-related work. Verify compliance when integrating delegated changes.

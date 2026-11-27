# Mechanics and battle accuracy standards

Moved verbatim from `AGENTS.md` on 2026-11-26 to keep the always-loaded file short. Read this before any mechanics, trainer, encounter, balance or pacing work, and include it in subagent briefs for that work.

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
- For pacing and battle balance tests, the player's starter or its evolution must be the highest-level party member or tied for highest at the first turn of each target battle. Record the starter's level and the party maximum at that turn. Use normal gameplay to reach parity and record any additional training. Tests of an unprepared party can provide diagnostic evidence alongside the parity results.
- **The fair player for automated pacing runs (Victor, 2026-11-27).** Every driver follows `docs/phase5/FAIR_PLAYER.md` once Sol has written it. Until then, the rules are:
  - fight the wild battles met while walking the route, without seeking them out or pacing the grass, and log how many;
  - choose moves by expected damage, saving coverage for the matchups that need it;
  - heal only when the heal outlasts the next hit, and confirm the item actually left the bag;
  - switch to a partner that resists or hits super-effectively when the lead is losing the exchange.

  Runs that flee every battle or ignore damage are stress tests, not parity evidence. Gemma and Tilda both looked like balance failures that were really driver play.
- Include these standards in future subagent briefs for mechanics-related work. Verify compliance when integrating delegated changes.

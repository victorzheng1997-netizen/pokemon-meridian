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
- **TM compatibility (Victor, 2026-12-01).** A TM can be taught to any Pokémon that could learn its move in an official game by any method. This is the engine's built-in rule, and it applies to every TM, including TM51–70. It's wider than Scarlet and Violet's TM lists: Toxic is the big case, with 491 extra species. The reason is that many Meridian species aren't in Scarlet and Violet, and a strict list would leave them with few TMs or none. Evidence: `.local/qa/sol-p7-tms/compatibility.csv`.
- Keep official mechanics intact when addressing trainer AI and game balance. Improve trainer decisions, team composition, or encounter design within the ruleset.
- For pacing and battle balance tests, the player's starter or its evolution must be the highest-level party member or tied for highest at the first turn of each target battle. Record the starter's level and the party maximum at that turn. Use normal gameplay to reach parity and record any additional training. Tests of an unprepared party can provide diagnostic evidence alongside the parity results.
- **The fair player for automated pacing runs (Victor, 2026-11-27).** Every driver follows the [fair-player protocol](../phase5/FAIR_PLAYER.md) for route traversal, wild encounters, catches, battle decisions and evidence.
- Include these standards in future subagent briefs for mechanics-related work. Verify compliance when integrating delegated changes.

### Approved starter ability exceptions

- **Battle Bond.** The original Lv. 5 Froakie met at the Breakwater can evolve into Battle Bond Greninja if it has Protean as Frogadier. The form uses the Gen 7 Ash-Greninja transformation. A Torrent starter keeps Torrent as Greninja. Larch's later Froakie gift keeps its chosen ability through Greninja.
- **Mudkip line.** The hidden ability in slot 2 of Mudkip, Marshtomp and base Swampert is Swift Swim in place of Damp. Victor chose it to make the line's hidden ability a direct option on rain teams, using Mega Swampert's official ability and the engine's ordinary rain effect. Torrent remains the normal ability. The change applies wherever those species use slot 2, including gifts, evolution and DexNav. Saved Pokémon retain their slot, so an existing slot-2 Pokémon in this line resolves to Swift Swim.

### Postgame Mega Evolution and form evolutions (Victor, 2026-12-07)

- **Mega Evolution.** Gen 9 has no Mega Evolution. Victor approved it for the postgame only. Larch gives the Mega Ring after the Hall of Fame, so no main-game battle can use it, and only Rematch Hall trainers hold Mega Stones. The engine's Gen 9 rules otherwise apply: one Mega per trainer per battle, and Mega Evolution can't combine with another gimmick. Battle Bond Greninja keeps its own transformation and can't Mega Evolve. Rayquaza Mega Evolves through Dragon Ascent, taught at Gull's Rest Heights.
- **Primal Reversion.** Gen 9 has no Primal Reversion. Victor approved it for the postgame only alongside Mega Evolution. After Groudon is caught in Quarry Deep, a Red Orb appears on the ledge beside the player; after Kyogre is caught in Trench Hollow, a Blue Orb appears the same way. Holding its Orb triggers Primal Reversion automatically on switch-in without needing the Mega Ring or consuming the battle's Mega Evolution.
- **Alolan Raichu.** The engine evolves Pikachu into Alolan Raichu only in Alola. Meridian treats Gull's Rest as Alola for evolution checks, so a Thunder Stone used there gives Alolan Raichu. The same check affects no other species in the regional Pokédex.

### Trainer held-item theft

The pinned engine sets `B_RETURN_STOLEN_NPC_ITEMS` to `GEN_LATEST` (Gen 9). Meridian tracks each original player item and the NPC origin of borrowed items through exchanges, theft, consumption and Recycle in trainer battles. Borrowed items work during battle and leave the player's party at battle end. The original holders recover their non-Berry items and any intact original Berries. A Berry still consumed when the battle ends stays consumed. Wild item handling follows the engine's existing rules.

### Leader bag items

From FB47, Gym Leaders, Elite Four members, and Champions consider a bag item only when their active Pokémon occupies the final original party slot or they have at most two usable Pokémon left. Victor approved this Meridian rule so bosses save their items for the end of the battle. The engine still decides whether the item helps in that turn.

### Trainer prize money

Meridian bases prize money on the highest level in each opposing trainer's party. Vic's party add-ons must not lower prize money. A two-opponent battle uses each trainer's maximum and adds their payouts before applying Meridian's existing 20% increase. Trainer class and battle multipliers still apply.

### Cinder Gym vent landings

FB28 gives the Cinder Gym 1F vent arrival a stationary ash-puff jump. This keeps the player on the mapped pit tile at the two flue exits where the standard Lavaridge eastward landing would cross the lane wall. The launch and drop still use the Generation 3 field effects. [Cinder Gym anchors](../phase7/GYM_CINDER_ANCHORS.md#mechanic-lavaridge-holes-and-vents)

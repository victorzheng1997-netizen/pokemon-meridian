# Fair-player pacing runs

Use this protocol for automated campaign pacing and battle-balance runs. Start from the nearest earned checkpoint before the leg under test. Copy the save for each branch and preserve its earned party, bag, badges and Exp. Share setting. Record any limitations inherited from earlier legs.

## Routes and catches

- Walk the natural route between objectives, through the grass a player would normally cross. On Sedge Flats and Kiln Road, include a natural grass crossing even where the shortest available path avoids grass. Take that crossing once per normal traversal. No grinding, repeated grass laps or pacing to force encounters.
- Fight wild encounters met along the route. If the party has fewer than four members, try to catch the first new species encountered on each route using the earned bag and ordinary battle actions. A qualifying catch takes the place of defeating that encounter. Log failed catches, knockouts and unavailable Poké Balls. Keep walking the route after the encounter.

## Preparation and restocking

- Before a Gym Leader, check whether any party member knows a damaging move that gets STAB and is super effective against the Leader's type. If none does and a route reachable since the last badge offers a Pokémon that can use such a move by the Gym attempt, catch one with the earned bag. This allows one type-answer catch per Gym across all attempts, even with a full party. If the party is full, bench its weakest member. Train the new teammate in the next available one-time battles under the starter parity rule. Log the catch, move, any benched teammate, and preparation battles.
- Keep the type answer for the Leader's ace. Switch it out against an opponent it can't damage or that hits it super-effectively, and bring it back on a free switch (after a faint) for the ace.
- Before each Gym Leader attempt, including every retry, visit the nearest Mart reachable with the progress already earned. Buy the strongest HP medicine it sells with earned money, topping up that item to five in the bag. Keep medicine already carried. If clear circumstances warrant buying more, record the reason and quantity. Record the Mart, money and bag before and after, including visits without a purchase.
- Lead preparation battles with the starter or its evolution. If a teammate is likely to pass the starter, give the starter the next available one-time preparation battles or bench the teammate through the PC. Check party levels after preparation and maintain starter parity at turn one of the target battle. Record the preparation battles and any change in party.

## Healing and rematches between battles (Claude, 2026-12-01, after piece 16 stage 1)

- Before each trainer on the route, if the starter or the planned lead is below half HP, or any party member has fainted, heal. Use a Potion from the bag outside battle when one fully covers the gap and the bag has one. Otherwise walk back to the nearest clinic, which is what a player would do, and then return. Log every out-of-battle heal and clinic visit. Don't use the clinic as an extra grass lap: take the direct path both ways.
- After a whiteout or loss to an ordinary trainer on the natural route, heal at the clinic and rechallenge that trainer on the way back, up to two retries. Log the first-attempt loss and each retry separately; first-attempt losses to route trainers are a difficulty signal for the report. A trainer still unbeaten after two retries is skipped and logged, and the run continues.
- Stage 1 of piece 16 ran without these rules: it entered route battles at low HP and never rematched a lost trainer. Its Gym arrival levels understate an ordinary player's and are diagnostic only.

## TMs (Claude, 2026-12-01, after the TM expansion)

- Pick up every free TM that is reachable with the progress already earned and that sits on a map the natural route crosses. This includes NPC gifts in buildings in the towns the route passes through. Skip optional side routes (Reedwater Loop, Old Quarry Road, the Lantern Tunnel quarry alcove and similar), and log each TM skipped. Runs that include the side-route TMs are a separate variant, reported apart from the main evidence.
- Don't buy TMs from the counters. Earned money goes to the medicine rule above.
- Teach a TM when the expected-damage rule shows the new move is strictly better than the move it replaces against the next target. Also teach one when it gives the party STAB or super-effective coverage that the party lacks against the next Gym Leader. Never replace the party's only answer to that Leader. Log each TM taught, the move forgotten and the reason.

## Battle decisions

- Choose attacks by expected damage using the known matchup, power, accuracy, STAB, type effectiveness and relevant battle effects. Keep viable coverage in reserve for opponents who need it. Use stronger alternatives where they preserve that coverage.
- Switch when the lead is losing the exchange and a partner can take the hit better or hit super-effectively. Account for the incoming hit on the switch.
- A heal is eligible when the Pokémon's expected HP after the opponent's next hit is strictly higher with the item than without it. Compare the two post-hit values using the HP cap and incoming damage. This applies at every Speed matchup and can allow a heal even if the expected result is below the Pokémon's pre-turn HP. Use the same comparison on successive turns. Let the earned bag supply determine how many items are available. Count a heal after confirming the bag quantity decreased. Log both expected values, the bag change and the actual HP after the exchange.

## Run log and evidence

Record the ROM and ELF hashes, source revision, earned checkpoint, starter and Exp. Share setting. For each leg, log the route and grass crossings, wild encounters fought and their outcomes, catch attempts and results, trainer wins, supplies consumed and whiteouts. For each target attempt, record each party member's level at turn one, the starter's level and the party maximum, whether starter parity held, the battle result, and any preparation since the previous attempt. Include the decisive move, switch and heal exchanges on a stall or loss.

Fair-player parity evidence requires the starter or its evolution to be tied for highest level or higher at turn one and a run that followed this protocol. Record first attempts and retries separately. Flee-all runs, grass-free shortcuts, drivers that ignore damage or item outcomes, and runs below parity are diagnostic stress tests. Report their results separately from fair-player parity evidence.

List any extra driver rule that constrains play as a deviation in the report. A pre-turn HP threshold, a minimum healing margin above the post-hit comparison, a ban on consecutive heals or a per-route heal cap each makes the affected run diagnostic.

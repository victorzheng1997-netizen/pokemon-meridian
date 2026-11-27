# Neon brief for Gym and route pacing

Draft for Victor's approval after the route trainer and wild-level candidate is ready. Use Gemini 4 Neon with high reasoning. Sol owns the candidate build and pacing decisions. Neon runs the checks and reports results to Sol.

## ROMs and saves

- Compare against the piece 1 build at `.local/qa/sol-phase5-gym-curve/pokeemerald.gba` with its sibling ELF. It includes the Surf S1 layouts from `dfebd47`. Baseline ROM SHA-256 `b6ca11fac8adab6505597bcaab302b226239661b48d1fb8495dccd6896f4feda`. ELF SHA-256 `13936650060ab36431ae4286c08d5e566f60915df87f6aa1a9a6604e1d70b40d`.
- Before launch, Sol supplies the piece 2 source commit, the candidate ROM and matching ELF paths, and both SHA-256 hashes. Confirm both hashes before opening a save. The matrix runs on that candidate, with the piece 1 ROM available for targeted comparisons if a regression needs isolating.
- Make six disposable native saves in `.local/qa/neon-gym-curve-pacing/`, one New Game for each combination of Turtwig, Fennekin and Froakie with Exp. Share off and on. Set Exp. Share through Options after taking the starter. Verify flag `0x68` and keep that setting through the run. Save a copy immediately after selecting the starter and at each badge. Run the walkers with `.local/venv/bin/python3`.
- The older opening runs in `.local/qa/reed-pacing-sol/` and late checkpoints in `.local/qa/sol-phase4-audit/` are comparison evidence. Use native progress earned on the test build for every scored arrival.

## Routes and checkpoints

For each of the six configurations, take the shortest required story path. Heal, shop, catch partners and train through ordinary play as needed. Mark intentional training and its results. Run each Gym's gate, earn its badge and TM, then Save and Continue. At the earned Summit Badge save, copy that run and take the optional-fight path through the end of the Coldrun and Crown Landing stretch as a paired comparison. Both branches should finish at Iona's clearance scene. Record the trainer fights and wild wins on each branch.

| Checkpoint | Expected result |
| --- | --- |
| Gemma, Isla, Tilda, Orrin | Team sizes 3/3/4/4 and aces 15/19/24/29. Record first-turn levels at each Gym and at the Pump House's Noll, Etta and Nibs. Native badge and TM rewards persist on Continue. |
| Renn, Halda, Corwin | Team sizes 4/5/4 and aces 31/33/42. Record required route fight results and Gym arrivals. Continue preserves the badge, TM and required-trainer progress. |
| Signal Tower, Cloudstep, Coldrun Gym | Log Hale, Lark, Siv and Tess at turn one. Take the pressure log and winter intake route. Petra brings five Pokémon with Walrein at Lv. 46. Glacier Badge and Ice Beam persist after Save and Continue. |
| Coldrun Pass and Crown Landing | Log Sander and Finn at turn one. Save and Continue after Finn. Iona sets clearance `0x287` once and gives her repeat scene on a second interaction. |

On every scored target, the starter or its evolution is highest-level or tied for highest at turn one. Record starter level, party maximum, team and lead, route and encounter counts, heals and items used, whiteouts, win or loss, and any normal training needed to regain parity. Log first arrivals as well as winning attempts. Compare where the paired branches differ in first-turn level, retries and training. Use the historical eight-wild-win scenario as a reporting comparison and record any training beyond it. If a branch stalls, report the last earned checkpoint and the obstacle. Preserve saves and report skipped cases explicitly.

## Mechanics and evidence

Apply all 20 [mechanics standards](../standards/MECHANICS.md#mandatory-pokémon-mechanics-and-battle-accuracy-standards). Use the pinned engine's Gen 9 base stats, stat formulas, IVs and EVs, Natures, abilities, damage, RNG, accuracy and evasion, critical hits, type chart, moves, physical/special split, status effects, stat stages, EXP and leveling, evolution, capture, breeding, held items and legitimate trainer and wild Pokémon. Preserve the documented exceptions and record any apparent mismatch. Use controller input and read-only emulator inspection for scored play. Log the commands and hashes, include one line per configuration and checkpoint, and keep frames for key outcomes and failures. Write only to Neon's QA folder. Hand the report to Sol for the balance decision.

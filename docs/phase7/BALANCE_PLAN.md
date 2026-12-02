# Phase 7 balance proposal

For Claude's review. Pieces 13–15 prepare the candidate for piece 16's full pacing matrix. The starting reference is the gifts and trades ROM `b7a9edb8d1a526c9…`. Use the approved feature-complete ROM as the implementation baseline, with its full ROM and ELF hashes recorded. [Phase 7 roadmap](../ROADMAP.md)

## 13. League and Rayquaza

Start from the Phase 5-approved levels already in the engine. They give the League the two-level ace steps used as an Emerald reference and put the optional Rayquaza catch near projected starter parity. Reassess the bands on earned late-game parties once the Phase 7 encounters, gifts and trades are in the candidate. [League levels and rationale](../phase5/LEAGUE_ZONING.md#11-balance-pass-victors-option-3-2026-11-28)

| Battle | Entry in `src/data/trainers.party` | Ace | What to review |
| --- | --- | ---: | --- |
| Summit Finn | `TRAINER_MERIDIAN_FINN_SUMMIT` | 50 | Benchmark the approach and the cost of preparing for the lobby. |
| Mira | `TRAINER_PHOEBE` | 51 | Check that her opening Ghost team rewards planning for priority and recovery. |
| Anvil | `TRAINER_SIDNEY` | 53 | Check whether Spikes, paralysis and Steel resistances make a distinct fight at earned levels. |
| Sable | `TRAINER_DRAKE` | 55 | Keep Dragonite at its legal evolution floor. Check late-game access to Ice and Fairy answers. |
| Liss | `TRAINER_GLACIA` | 57 | Check that Steel and Poison options can answer the Fairy team after the previous three seats. |
| Iona | `TRAINER_WALLACE` | 59 | Keep Pelipper leading and Metagross as the ace. Test rain tempo, Electric immunities and available answers to Kingdra before changing coverage or held items. |

Use lead order, legal moves and held items as the first tuning levers. Review duplicate team roles or abrupt jumps in healing and damage before adjusting an individual level. Submit the resulting parties together against the approved 51/53/55/57/59 curve. Edit party data through `patches/meridian.patch`. Rayquaza's source is [`MeridianHeadlandLedge/scripts.pory`](../../game/data/maps/MeridianHeadlandLedge/scripts.pory). Start with Lv. 49 before the League and Lv. 70 after the Hall of Fame. Keep the terrace optional and use earned starter levels at the terrace and at Mira to decide whether the first band needs revisiting.

**Verification.** Start with earned summit and lobby saves in both Exp. Share modes. Record all five seats in one locked run, with finite between-seat healing, turn-one parity, supplies and whiteouts. Use the approved seeded target-battle protocol from the campaign walk for comparisons, alongside the earned-run record. Exercise the Hall of Fame, credits and Continue, a whiteout and restarted League run, and a repeat clear. Check Rayquaza catch, KO/flee and post-Hall of Fame return with a save from each relevant branch. Log a caught Rayquaza's level and bench it through the PC if it would break parity. [Campaign walk protocol](../phase5/CAMPAIGN_WALK.md#7-automated-target-battles-victor-2026-11-28)

**Size.** Medium. Five party records, with a sixth battle as an approach benchmark and one optional encounter script if the level changes. The source audit is read-only. Any party or script change needs a shared-engine candidate for mGBA and sign-off.

### Approved League parties

Claude approved the five parties together on 2026-12-01. The ace curve remains Lv. 51, 53, 55, 57 and 59. Mira and Liss keep their current sets. Anvil leads Magneton and brings Skarmory second. Sable's Haxorus uses Scary Face in place of Swords Dance, and Salamence uses Headbutt in place of Crunch. Dragonite remains Lv. 55. Iona keeps Pelipper on lead and Metagross as her ace. Lapras uses Ice Beam in place of Freeze-Dry, giving Water types a safer pivot.

The paired Share-off starter at Lv. 57 won 4/20 against Sable. At Lv. 59 with teammates at least Lv. 55, the revised party passed 19/20, up from 14/20. Iona passed the Lv. 61 band at 7/20, one win over the campaign threshold and up from 2/20. Piece 16 should track both margins. Anvil passed 19/20 at Lv. 55. The connected Share-on run passed Mira at Lv. 53, Anvil at Lv. 55 and Sable at Lv. 57.

Summit Finn keeps his Lv. 50 ace. Both earned parties won 20/20 with starter parity. The starter was Lv. 50 with Share on and Lv. 53 with Share off at the terrace, then Lv. 52 and Lv. 55 at the lobby. Rayquaza stays Lv. 49 before the League and returns at Lv. 70 after the Hall of Fame on the uncaught branch.

#### Piece 13 recheck with final abilities

The linked ROM is `6d32c56f9cc6522aad5f3921d9827b30ed60609d08e06aba5970c293cf1402c7`. The scripted mGBA batches reused the earned Share-off checkpoints with only Delphox's ability slot set to Magician, plus the existing leads, bag contents and 20-attempt frame-delay schedule. Delays start at 17 frames for ace+2 and 28 frames for ace+4, with a 29-frame step. The driver records each build's resulting RNG state. The earlier Magician comparator used the pre-tuning parties and preceded the trainer item cleanup fix.

| Seat and band | Approved party, original ability | Pre-tuning party, Magician | Final ROM, Magician | Final turn-one starter / party max |
| --- | ---: | ---: | ---: | --- |
| Sable ace+2 | 4/20 | 2/20 | 4/20 | 57 / 57 |
| Sable ace+4 | 19/20 | 18/20 | 19/20 | 59 / 59, all teammates Lv. 55 |
| Iona ace+2 | 7/20 | 3/20 | 8/20 | 61 / 61 |
| Iona ace+4 |  | 7/20 |  |  |

Piece 16 should watch Sable's two-win shortfall at ace+2 and her reliance on the fallback in this Share-off party. Iona's original result was one win above the six-win threshold. The final Magician party was two wins above it. Piece 13 covers this paired Fennekin checkpoint recheck. Piece 16 covers every starter and both Exp. Share settings from New Game. Local evidence is under `.local/qa/sol-p7-league/piece13-final/`, including ROM and ELF hashes, per-run CSVs and the ability checks.

The native delay schedule reproduced all 20 comparator RNG states for both ace+2 batches. Sable's ace+4 preparation gave a different starting RNG state at each delay. A supplemental ace+4 run loaded the comparator's exact 20 pre-battle RNG states after the same preparation and passed 20/20 with starter parity at 59 / 59.

## 14. Trainer AI and difficulty

Audit all eight Gym Leaders, the opening rival variants and Finn's Sedge Flats, Crown and summit fights. Follow the battle IDs from the map scripts to `src/data/trainers.party`. Compare the current move and replacement decisions on earned saves. Preserve the approved curve and the progression of early-game teaching fights. For a late Leader or rival with poor replacements, try `AI_FLAG_SMART_MON_CHOICES` first. Test `AI_FLAG_SMART_SWITCHING` separately where a team has a legitimate defensive pivot. Use the pinned engine's flags in `include/constants/battle_ai.h` and inspect the conditions in `src/battle_ai_main.c`, `src/battle_ai_switch.c` and `src/battle_ai_items.c`. Apply approved changes per trainer through `patches/meridian.patch`. Keep the existing battle information available to the AI and keep engine-wide behavior unchanged. Tune redundant or ineffective moves with official learnsets where a party edit gives clearer counterplay. Preserve trainer IDs, levels, legitimate stats and Gen 9 battle rules.

Give Renn a dedicated regression from the pre-Gym checkpoint for each starter. Use the existing salvager's clue in [`MeridianWrackford/scripts.pory`](../../game/data/maps/MeridianWrackford/scripts.pory) to check that the player can find and train the Foghorn Walk Electric and Grass answers before the fight. Compare the current Pelipper and Drednaw sets before revisiting their coverage. Exercise the Froakie path from New Game, including its starter-only Battle Bond behavior if it reaches Greninja. [Renn balance history](../phase5/GYM_CURVE_PIECE_2.md#pacing-close-out-decision-victor-2026-11-28) · [Approved hint](../pilot/README.md#approved-renn-hint)

**Verification.** Replay baseline and candidate from copied earned saves, using paired frame-delay seeds and the same party, bag and Exp. Share setting. Record the first bad switch or move and the decisive exchange when outcomes diverge. Test plausible switches, immunities, closing KOs and legal trainer item use, with particular attention to switch loops and newly unavoidable early losses. Run [`scripts/qa/check-trainer-legality.py`](../../scripts/qa/check-trainer-legality.py) on altered parties and reuse [`game/test/meridian_trainers.c`](../../game/test/meridian_trainers.c) and the pinned engine's AI fixtures where they cover the change. Preserve `validate-content.py` and the normal loss, retry, badge and Continue paths.

**Size.** Medium to large. Eight Leaders and the rival encounters to audit, with data edits only where the comparison justifies them. Source review and legality checks use prepared data. A shared build is required for candidate AI behavior and the affected mGBA legs.

### Petra's approved replacement AI

Petra alone gains `AI_FLAG_SMART_MON_CHOICES`. The matched Fennekin Exp. Share-off probes at ace+2 gave 18/20 wins with the original flags, 15/20 with Smart Mon Choices, and 18/20 with both experimental flags. The shared release candidate `39215e765c09f51854b633bfb8cb03771020bb42c481a8915d4ff29cad1b0f38` returned 16/20 with Smart Mon Choices and turn-one parity at 48 / 48. The compiled trainer flag comparison found one difference across all difficulty records, bit 17 on normal-difficulty Petra.

### Orrin's reserve damage forecast

Orrin's main Gym party matches the Phase 5 and Phase 6 completion revisions. The Phase 5 Fennekin line beat all four Pokémon at 24 / 24 with Overheat, Rock Tomb and four Super Potions. That guided win preceded the seeded campaign walk, which began at Renn. Piece 13 sets hidden abilities on newly received starters. These copied checkpoints retain their saved ability slots. Frogadier stays below its Battle Bond evolution at both tested bands.

In the original Froakie ace+2 run 2, the driver healed Mudbray as Noctowl set Reflect, then switched three times without damaging it. The active native forecast tracked Echoed Voice rising from 19–24 to 58–69 damage as the reserve forecast continued to estimate incoming hits at base power. It also valued physical attacks from reserves at their unscreened damage. Correcting both estimates in the local scripted player let Frogadier stay in for Water Pulse and stopped the repeated switches. Recommend retaining the Gym party and adopting the reserve forecast correction for the piece 16 driver.

| Exp. Share off | Turn-one starter / party max | Original driver | Corrected reserve forecast |
| --- | --- | ---: | ---: |
| Fennekin ace+2 | 31 / 31 | 17/20 | 20/20 |
| Turtwig ace+2 | 31 / 31 | 4/20 | 20/20 |
| Froakie ace+2 | 31 / 31 | 0/20 | 10/20 |
| Froakie ace+4, teammates at least Lv. 29 | 33 / 33 | 2/20 | 20/20 |

Each pair used the same 20 pre-battle RNG states, inherited parties and bags, on ROM `9aafc4c2e6c26b4577214d19a88bf257bc21c2589555058451c7e37800efd0a5`. The ace+4 control that raised each party member by the same amount without the Lv. 29 floor won 1/20 on the original driver. These are guide-band diagnostic comparisons. Piece 16 owns the fresh earned parties, restocking and both Exp. Share settings. Local traces and the forecast probe are in `.local/qa/sol-p7-trainer-ai/orrin-followup/`.

## 15. Items, shops and money

Compare by badge and route leg. Check Saltwick, Reedbud and Quay Supply against Emerald's early marts, Bellmouth's two floors and Fogwatch against midgame marts and Lilycove, and Crown and the League Lobby against the Ever Grande shop. Use the existing `mart` declarations in `game/data/maps/Meridian*/scripts.pory`, item prices from `src/data/items.h`, and `GetTrainerMoneyToGive` in `src/battle_script_commands.c`. Inventory visible pickups and NPC rewards alongside the `hidden_item` events in `map.json`. Compare TM sources and hidden pickups per traversed route, including side branches, before changing placements. Check that existing Gym reward TMs and key type answers arrive before the fights that expect them. Keep important TMs and progression supplies visible or discoverable through a shop or NPC. Preserve ordinary hidden treasure as optional exploration rewards.

Re-run the [Phase 5 money ledger](../phase5/GYM_CURVE_PIECE_2.md#money-economy-check) with the current parties and route doubles. Include required and complete one-time paths, early restocks, whiteout losses, a local rematch branch, and the tally at Crown and the lobby. The historical no-whiteout estimate was ₽33,336 after required-route restocks versus a ₽92,000 full battle-test kit. Propose a smaller baseline basket of 10 Hyper Potions, 5 Revives, 2 Full Restores and 5 Full Heals for ₽33,000 at those prices. Verify how far that basket actually goes on earned runs. Keep the full kit in the controlled League battle comparison. If the earned runs show a recurring shortfall, propose an incremental supply reward at [`MeridianLeagueGate`](../../game/data/maps/MeridianLeagueGate/scripts.pory) after Summit Finn, sized against the measured gap. Agree on the minimum basket with Claude before committing reward changes. Keep ordinary class payout formulas and use the measured impact of any payout, stock or price change in the proposal.

### Evolution items

Every evolution item needed by the regional roster, including the piece 8 additions, has a shop, reward or visible pickup. Badge counts give the first expected access during ordinary progression.

| Item | Easy source | Earliest |
| --- | --- | --- |
| Leaf Stone and Sun Stone | Reedbud Mart, with the Water and Shiny Stones. | 1 badge |
| King's Rock | Bellmouth Store 2F. | 3 badges |
| Dawn Stone | Keep the one held by Merrit's male Kirlia when trading Whismur in [`MeridianBellmouthHouseC`](../../game/data/maps/MeridianBellmouthHouseC/scripts.pory). | 4 badges |
| Reaper Cloth | Keep the one held by Odile's Duskull when trading Electrike in [`MeridianFogwatchCottage`](../../game/data/maps/MeridianFogwatchCottage/scripts.pory). | 4 badges |
| Dragon Scale | Keep the one held by Tess's Horsea when trading Magnemite in [`MeridianCopperholdHouse`](../../game/data/maps/MeridianCopperholdHouse/scripts.pory). | 5 badges |
| Ice Stone | Visible pickup on the Coldrun Village clinic approach at (11, 16), for Glaceon. | 7 badges |
| Deep Sea Tooth, Deep Sea Scale and Razor Claw | Crown Landing Late Market, second counter. | 8 badges |

The engine enables `I_USE_EVO_HELD_ITEMS_FROM_BAG` as the local alternative to trading, in line with decision 6(b). The Linking Cord remains at Quay Supply for Machoke, Graveler and Boldore. King's Rock, Razor Claw and both Deep Sea items have their normal evolution targets outside the regional roster. Leafeon and Glaceon use their Gen 9 stone methods. [Decision 6](../ROADMAP.md) · [Trade sources](TRADES.md)

**Verification.** Trace each item to a reachable shop, reward or visible pickup and check the preceding gate. Test actual checkout prices, class payouts including route doubles, and the supply basket with earned money. In mGBA, remove the traded items, use them from the Bag on male Kirlia, Dusclops and Seadra, and verify the intended species and item consumption. Test ineligible recipients, linking and time conditions as applicable. Verify one-time rewards persist and can be retried with space after a full Bag. Walk any changed area in both directions, test prior saves and repeat Continue around changed pickups or reward events, and obtain Claude's map score and review. Update the shop and pickup source model in [`scripts/availability.py`](../../scripts/availability.py) and check the regenerated report against the candidate. Piece 8 owns the full one-save Pokédex check.

**Size.** Medium to large. Three stock additions, one visible pickup with a persistent flag, one engine config change, and an optional supply reward if approved. Ledger and reachability planning can start from source. Shop, item, TM, price and reward edits need a shared build for mGBA and sign-off.

## 16. Final pacing evidence

Finish and review pieces 13–15 one slice at a time, with a single shared-engine builder. Use the frozen balance candidate for the six New Game through Hall of Fame combinations of starter and Exp. Share. Capture the opening rival, eight Leaders, route and story bosses, Finn's rematches and every League seat. At turn one of every target, log the player's own starter or evolution, its level and the party maximum. A parity pass requires the starter to be tied for highest or above the rest. Record any extra battles or PC swaps used to reach parity, with first attempts and retries counted separately. Keep guide-level seeded comparisons distinct from earned pacing and earned-money evidence. Carry representative earned League parties into the postgame to check ordinary Lv. 60–75 content, the Lv. 60 trios and Regis, and the Lv. 65 Survey encounters where applicable. Check native Save and Continue at progression stops, and rerun from the nearest earned checkpoint after a localized fix. [Mechanics standards](../standards/MECHANICS.md) · [Fair-player protocol](../phase5/FAIR_PLAYER.md) · [Postgame levels](../phase6/POSTGAME_ZONING.md)

**Size.** Large QA pass on the frozen shared ROM. Use its matching ELF for logging. Rebuild only for fixes that change the candidate.

**Piece 14 follow-ups for Neon.** Run Petra's ace+2 comparison with Froakie and Turtwig, falling back to ace+4 if required. The existing Petra checkpoint covers Fennekin only. The inherited Fennekin earned bands gave 0/20 at both Gemma (starter / party max 12 / 12) and Orrin (21 / 21). Record those as early pacing observations and apply the ace+2 and ace+4 guide gates separately. Produce earned pre-Renn checkpoints for Froakie and Turtwig as part of the New Game progression, then test Renn on those parties.

### Act 1 tuning after Stage 1b

- Lio's Lv. 5 Dewpider replaces Bug Bite with Infestation and Sticky Web. Infestation reduces the direct damage against Turtwig, and Sticky Web gives Dewpider a turn it can spend setting a hazard. Infestation alone won only 3 of 20 trials for Turtwig. Pairing it with Water Gun made the same fight unwinnable for Fennekin in the sample. The final moves are legal by Gen 9 level-up and breeding, respectively.
- Gemma's Rockruff drops its Oran Berry and uses Rock Throw. The Lv. 15 candidates won 2 of 20 for Fennekin with the item change alone and 9 of 20 after the move change, both below the 10-win target. Moving Rockruff to Lv. 14 brought Fennekin to 14 wins and Froakie to 20 at their earned Lv. 13 checkpoints. Rock Throw is legal from Lv. 12, and Gemma still awards the Rock Tomb TM.

The comparisons used 20 paired frame delays and checked the actual RNG values, with turn-one starter parity in every trial. The targeted checks use earned parties and do not replace the campaign reruns. [Paired results and ROM hashes](../../.local/qa/sol-p7-stage1-balance/REPORT.md)

### Early route trainers after Stage 1c (Claude, 2026-12-02)

Sol started this job and ran out of usage partway through. Claude finished it with Sol's scripts, which are in `.local/qa/sol-p7-early-trainers/` (`candidate.py`, `trials.py` and the `claude-*` logs).
- **Pip's Lv. 5 Surskit replaces Water Gun with Thief.** On seeds where Fennekin has low Sp. Def, Water Gun did 12 damage without a crit, a sure 2HKO, and Pip won 13 of 20. With Thief, Fennekin wins 19 of 20 from full HP at Lv. 5. Froakie and both Turtwig lines win 20 of 20. Swift gave Fennekin the same result but cost Turtwig a win. Thief is legal as a Gen 9 TM move. Trainer Thief can take a held Berry permanently (`B_TRAINERS_KNOCK_OFF_ITEMS`), but players rarely hold one this early.
- **Walt's Binacle is Lv. 7 with Pickpocket instead of Lv. 8 with Tough Claws.** Walt never spots the player, and he stands at the end of the sandbar spur on Route 2, at (42, 6), off the main path. That makes him optional, so the target is 10 of 20. From the earned checkpoint (Fennekin Lv. 10), the arms scored:
  - Tough Claws at Lv. 8: 7/20 (baseline);
  - Sniper: 5/20;
  - Pickpocket at Lv. 8: 6/20;
  - Mud-Slap: 0/20;
  - Lv. 7: 9/20;
  - **Lv. 7 with Pickpocket: 12/20**;
  - Lv. 6: 20/20, which made the fight trivial for every starter.
  The other three lines win 20 of 20 in every arm.
- **Rill is unchanged.** Fennekin with the share on wins 19 of 20 and Froakie with it off wins 20 of 20.

Final candidate ROM `9ce22a99fdcd31ea1b7838ecbc6f960227db1d0337ac54b4db71df72bce2f1c8` (`claude-ppl7-rom/`). It passed the validator on 144 maps and the Gen 9 trainer legality check with 0 problems. The rematch copies are unchanged.

### Sedge Flats rival and pre-Gym supplies

- Rowan and Marin both send out a Lv. 16 Staravia in the Sedge Flats story battle (ID 868). The Lv. 18 setup gave Turtwig 12/20 wins with Exp. Share on and 5/20 with it off. The Lv. 16 arm gave 18/20 and 12/20, respectively. The prize calculation uses the last party member's level, so both rivals now pay ₽960, down ₽120 from ₽1,080.
- Quay Supply's clerk gives two Super Potions before Tilda. Mae at Bellmouth Department Store 1F gives three before Orrin. Each gift is available on the first successful claim, with another chance if the Bag was full. Super Potions still sell for ₽700.
- The Fennekin-off mGBA replay from the earned Reed Badge save bought three Super Potions and took the two gifts before Tilda's first attempt, leaving ₽1,648. It entered the retry with five Super Potions and ₽1,144. It lost both battles and ended with four Super Potions and ₽640.
- The separate Fennekin-off replay from the earned Kiln Badge save took the three gifts and bought two Super Potions before Orrin, leaving ₽3,324. It bought one on the retry, leaving ₽1,724. It entered each attempt with five Super Potions and ended after two losses with five Super Potions and ₽824. Braixen met turn-one parity at Lv. 24 and 25. The party benched its overleveled Makuhita before the first attempt, and an earlier route battle did not meet parity. Treat the run as economy evidence.
- Repricing the recorded Stage 1b and Stage 2 itinerary with the new gifts and rival payout leaves ₽1,076 after the Tilda retry's shopping and ₽1,692 after buying five Super Potions on the Orrin retry. The projected balance after the second Orrin whiteout is ₽828. This calculation holds the recorded battles and item consumption fixed.

### Isla's Roselia

Victor approved removing Roselia's Oran Berry and lowering her from Lv. 19 to Lv. 18 on 2026-12-02. The level change reduces Isla's prize from ₽1,900 to ₽1,800. The table shows pooled first-attempt wins from 20 paired seeds per party across 34 earned parties. All replays met turn-one starter parity. [Earned-party trials](../../.local/qa/sol-p7-isla/REPORT.md#follow-up-on-roselia-at-lv-18-with-no-berry)

| Starter and Exp. Share | Baseline | No berry, Lv. 19 | No berry, Lv. 18 |
| --- | ---: | ---: | ---: |
| Turtwig on | 59/120 (9.8/20) | 87/120 (14.5/20) | 102/120 (17.0/20) |
| Turtwig off | 20/120 (3.3/20) | 29/120 (4.8/20) | 52/120 (8.7/20) |
| Fennekin on | 64/120 (10.7/20) | 61/120 (10.2/20) | 70/120 (11.7/20) |
| Fennekin off | 14/80 (3.5/20) | 16/80 (4.0/20) | 18/80 (4.5/20) |
| Froakie on | 67/120 (11.2/20) | 80/120 (13.3/20) | 81/120 (13.5/20) |
| Froakie off | 23/120 (3.8/20) | 54/120 (9.0/20) | 62/120 (10.3/20) |

Turtwig with Exp. Share on and Froakie with it off reach their target bands. Victor accepted the Fennekin matchup against Lombre as part of Isla's difficulty. Lombre was the last active opponent in 39 of 50 Fennekin-on losses and 42 of 62 Fennekin-off losses at Lv. 18.

### Petra team composition (2026-12-02)

Twenty scripted first attempts per cell on ROM `2a6276d4760f548dac25f66a56519f8ff8f275b83dbf8363d04130dce3a5bbbf` (ELF `fc9d4f8f30cef60cd156edd2661b70023422649a407df729d3f6437be789a0c3`). The teams are four-Pokémon fixtures built from pre-Petra campaign saves, using species and moves obtainable before Coldrun Gym. They preserve the saved stats for returning party members and use Hardy, 15 IVs per stat and zero EVs for additions. Each starts at full HP, has no held items and gets five Super Potions at ₽700 each (₽3,500 total, affordable from every source wallet). The starter led and held turn-one level parity in all 300 battles.

| Starter and Exp. Share | Party order | Route level · wins | Ace +2 · wins | Ace +4 · wins |
| --- | --- | --- | --- | --- |
| Turtwig on | Torterra, Hariyama, Magneton, Pelipper | 46/42/43/42 · 0/20 | 48/44/45/44 · 7/20 | — |
| Turtwig off | Torterra, Hariyama, Magneton, Pelipper | 44/40/41/39 · 0/20 | 48/44/45/43 · 1/20 | 50/46/47/45 · 7/20 |
| Fennekin on | Delphox, Pelipper, Seismitoad, Hariyama | 46/41/42/40 · 20/20 | 48/43/44/42 · 19/20 | — |
| Fennekin off | Delphox, Pelipper, Seismitoad, Hariyama | 41/37/38/38 · 0/20 | 48/44/45/45 · 20/20 | 50/46/47/47 · 20/20 |
| Froakie on | Greninja, Hariyama, Manectric, Arcanine | 45/41/39/41 · 15/20 | 48/44/42/44 · 20/20 | — |
| Froakie off | Greninja, Hariyama, Manectric, Arcanine | 45/40/39/40 · 18/20 | 48/43/42/43 · 20/20 | 50/45/44/45 · 20/20 |

The Fennekin-on and Froakie-on starter levels came directly from pre-Petra checkpoints. The other four route-level bands subtract diagnostic levels applied at earlier stalls from the later checkpoint. That is a level estimate. Carryover in EXP and EVs can differ from an uninterrupted route. At ace +2 and +4 the whole party moves up together, preserving its level spread. Each line has one roster, so these are composition checks and do not estimate win rates over all obtainable parties.

**Candidate for review.** Test removing Walrein's Sitrus Berry while keeping its level and moves. Walrein was last active in 19 of the 32 Turtwig losses at ace +2. In 10 of those 19, it ended on 42 HP or less, the amount its Sitrus Berry can restore from a 171 HP bar. At ace +4 it was last active in 12 of 13 Turtwig-off losses. These are reasons to measure the item change, not projected wins. Repeat the Turtwig lines and check the strong Fennekin and Froakie lines before any installation. Petra's party was unchanged in this test. [Fixture provenance, moves, and turn logs](../../.local/qa/sol-p7-balance-1202/petra/parties/)

#### Petra paired Sitrus Berry trial

The only changed field in the disposable ROM was trainer 885's Walrein held item. Walrein stayed at Lv. 46 with the same moves, stats and AI. ROM SHA-256 `9851de438384cd67d8bdb739b97b1d5a7e065838cd0d1a1135281eb972ff7ea2`. The 260 first attempts match the previous table's saved parties, starting medicine and RNG states. Entries below show wins out of 20 as Sitrus → no berry.

| Starter and Exp. Share | Route level | Ace +2 | Ace +4 | Last active opponent in no-berry ace +2 losses |
| --- | ---: | ---: | ---: | --- |
| Turtwig on | 0 → 1 | 7 → 10 | — | Walrein 7, Froslass 1, Vanillish 1, Piloswine 1 |
| Turtwig off | 0 → 0 | 1 → 8 | 7 → 12 | Walrein 8, Froslass 2, Vanillish 2 |
| Fennekin on | 20 → 19 | 19 → 20 | — | — |
| Fennekin off | 0 → 0 | 20 → 18 | — | Piloswine 1, Froslass 1 |
| Froakie on | 15 → 16 | 20 → 20 | — | — |
| Froakie off | 18 → 18 | 20 → 20 | — | — |

Turtwig on still falls below 12/20 at ace +2. The driver's opening spends Magneton's HP on Abomasnow. In the seven ace +2 losses that ended on Walrein, Magneton then switched directly to Hariyama on Walrein's first turn in all seven. Hariyama entered on Surf, and a slower, weakened Magneton later fainted before it could fire Thunderbolt. The driver recognizes the type answers, but its opening and hard switch leave both vulnerable to the same sequence. In seed 18, Hariyama switched out at 49 HP with Walrein at 19 HP. Pelipper took the entry hit and fainted before using Shock Wave, then Magneton, Torterra and Hariyama also fell before delivering a hit. In the other three losses Walrein fell and the rest of Petra's team finished the fight.

Removing the berry materially helps Turtwig off at ace +4 and improves both Turtwig lines at ace +2. It leaves the two type-favored lines strong at ace +2. This trial prompted [a replay with a different opening](#queue-d-accepted-results) that preserved Magneton for Walrein. [Paired battle and decision logs](../../.local/qa/sol-p7-balance-1202/petra/parties/)

### Route experience before Tilda, Orrin and Corwin

- Sedge Flats' Linn now has two Lv. 20 Pokémon. Oda and Ella's pair is Lv. 20 and Lv. 19. A visible Exp. Candy S sits just off the main bridge approach at (28, 13). Cinder's Gym juniors keep their existing levels.
- Bellmouth's Mara (Whismur 22, Loudred 23, Hoothoot 22), Rue (Taillow 22, Zigzagoon 22, Pidgeotto 23) and Nico (Rookidee 22, Zigzagoon 23, Furret 24) each have three legal Pokémon. Kiln Road has an Exp. Candy S at (27, 30) and a 10% grass slot for Lv. 21–23 Makuhita, mentioned on the south route sign. Rolycoly retains its other 4% slot. Both candies award 800 EXP.
- Wren moves from (56, 17) facing west to (62, 18) facing north. The three-tile sight line catches the eastbound player at (62, 17) before Lis. Her team and levels are unchanged. Both approach directions were checked in scripted mGBA, and Claude approved the position. [West and east approach frames](../../.local/qa/sol-p7-balance-1202/copperline/proposed/froakie-on/frames/)

| Target and ace | All main-route fights, Share on | All main-route fights, Share off | Direct route, Share on | Direct route, Share off |
| --- | ---: | ---: | ---: | ---: |
| Tilda 24 | 22 → 23 | 22 → 22 | 18 → 19 | 17 → 18 |
| Orrin 29 | 27 → 29 | 27 → 28 | 23 → 24 | 22 → 23 |
| Corwin 42 | 43 → 43 | 42 → 42 | 33 → 34 | 32 → 33 |

The paired projection uses 600 draws per scenario and the scaled EXP formula from the tracked model. It uses the route audit's encounter counts and 80% starter participation, with a second participant in doubles. It carries forward EXP from earlier legs. Holding the post-Halda saves fixed, Wren adds about 2,650–3,200 starter EXP on the direct route. This is a level for each of the three Share-on starters in the model. Her move adds zero EXP to the full-route schedule, which already counted her. The direct and full routes assume earlier battle wins. [Projection and model code](../../.local/qa/sol-p7-balance-1202/route/projection.json)

### Wrackyard pond

The fishable pond at (22–26, 30–32) uses the same rod tables by day and night. The Old Rod rolls Wooper or Marill at Lv. 24–26. The Good Rod rolls Barboach, Buizel or Tympole at Lv. 25–28. The Super Rod rolls Quagsire, Floatzel, Palpitoad, Whiscash or Azumarill at Lv. 30–32. The pond uses native per-rod encounter rates, keeps each species' existing earliest availability, and does not alter the land tables. Fishing is an optional source of EXP and Water coverage before Halda.

### Optional treasure and Amulet Coin

Neon's approved placements add 20 one-time pickups, 15 hidden and five visible. The treasure has a total sale value of ₽61,250 at current Mart prices. The total outside the optional Clay Ridges Reserve is ₽58,750. The reserve visit costs ₽500. All locations use distinct saved bits, reusing dormant Emerald item flags without changing the save layout, map IDs or warp slots. [Placements, sale values and flag IDs](../../.local/qa/sol-p7-balance-1202/treasure/install-map.json)

| Act | New pickups | Added sale value |
| --- | ---: | ---: |
| 1 | 5 | ₽5,250 |
| 2 | 7 | ₽23,500 |
| 3 | 8 | ₽32,500 |

The piece 2 required-route budget was ₽58,664 short of the ₽92,000 League kit. Selling every new pickup outside the reserve can cover that modeled shortfall, before extra spending. Actual income depends on which finds the player makes. Len in Bellmouth gives the Amulet Coin after the Signal Badge. Its holder must participate in a prize-paying battle to double the payout. The gift can be retried if the Bag is full and can be claimed once.

### Route battle replay results

Each cell shows first-attempt wins out of 20 followed by the party's turn-one levels in slot order. All 360 trials met starter parity. The Corwin replay crossed Wren's sight line, healed on the Copperline leg when necessary, and used the new Highmoor clinic counter. The Tilda and Orrin trials used a private build with their route changes. [Parties, money, supplies, losses and build hashes](../../.local/qa/sol-p7-balance-1202/REPORT.md#b-route-exp-and-scripted-first-attempts)

| Starter and Exp. Share | Tilda | Orrin | Corwin |
| --- | --- | --- | --- |
| turtwig-on | 4/20 · 23/19/18/19 | 6/20 · 27/24/24/24 | 1/20 · 38/33/32/34 |
| turtwig-off | 0/20 · 22/8/16/16 | 0/20 · 27/8/23/10 | 1/20 · 39/8/29/10 |
| fennekin-on | 6/20 · 22/16/18/20 | 12/20 · 25/22/23/24 | 0/20 · 37/33/35/35 |
| fennekin-off | 6/20 · 22/11/7/19 | 16/20 · 29/17/11/25 | 12/20 · 39/22/35/29 |
| froakie-on | 20/20 · 22/17/18/19 | 1/20 · 27/21/22/23 | 20/20 · 36/33/34/33/33/34 |
| froakie-off | 20/20 · 23/4/5/11/13 | 0/20 · 27/4/5/11/13 | 6/20 · 40/7/15/18/16 |

In the targeted replays, the Share-on median arrived at Lv. 22 for Tilda, 27 for Orrin and 37 for Corwin. These replays took the direct route with selected preparation fights. The all-fights numbers above are projections, with some optional fights absent from the native run. The single-battle driver skipped Oda and Ella's double, some optional Kiln fights and several full-protocol TM and coverage checks. The Fennekin-off Orrin and Corwin fixtures and the Froakie-off Corwin fixture carry earlier diagnostic levels into the measured legs. The earned-level Share-off columns record route pacing. Victor's Share-off difficulty bands are ace +2 and ace +4. No Leader was adjusted in this slice.

On the shared build, all 20 treasure flags and both candy flags persisted across native Continue. Len's badge gate, full-Bag retry and one-gift limit passed. Native Old, Good and Super Rod casts at Wrackyard and all 20 compiled day and night slots passed. Content validation covered 144 maps and trainer legality had zero problems. The shared ROM SHA-256 is `eedacce0363b7dab1e9ddcec8a3b3f5c2b0e7b3a66296121a0a682eb4eb3673e`. The ELF SHA-256 is `92f49b2af77b691fdfe29479b6ecde73c26a342dc39421d68deab1cd06c68945`.

### Queue D accepted results

Claude accepted keeping the existing Leader parties. All six flagged Share-on lines reached at least 10/20 at the same starter level with legal player preparation. The five private trainer drafts remain unused.

The table shows scripted first-attempt wins and turn-one starter levels. Arrows show original → prepared results on the same 20 seeds and from the same target fixture. The Share-off ace +2 and ace +4 replays raised only the starter, preserving reserve levels, money and medicine. In the Petra rows, S denotes the Sitrus Berry arm.

| Target | Line | Earned | Ace +2 | Ace +4 | ROM |
| --- | --- | --- | --- | --- | --- |
| Tilda | turtwig-on | 4/20 → 11/20 (Lv. 23) | — | — | T |
| Tilda | turtwig-off | 0/20 (Lv. 22) | 4/20 (Lv. 26) | 8/20 (Lv. 28) | T |
| Tilda | fennekin-on | 6/20 → 18/20 (Lv. 22) | — | — | T |
| Tilda | fennekin-off | 6/20 (Lv. 22) | 0/20 (Lv. 26) | 6/20 (Lv. 28) | T |
| Tilda | froakie-on | 20/20 (Lv. 22) | — | — | T |
| Tilda | froakie-off | 20/20 (Lv. 23) | 20/20 (Lv. 26) | 20/20 (Lv. 28) | T |
| Orrin | turtwig-on | 6/20 → 17/20 (Lv. 27) | — | — | T |
| Orrin | turtwig-off | 0/20 (Lv. 27) | 6/20 (Lv. 31) | 20/20 (Lv. 33) | T |
| Orrin | fennekin-on | 12/20 (Lv. 25) | — | — | T |
| Orrin | fennekin-off | 16/20 (Lv. 29) | 12/20 (Lv. 31) | 13/20 (Lv. 33) | T |
| Orrin | froakie-on | 1/20 → 10/20 (Lv. 27) | — | — | T |
| Orrin | froakie-off | 0/20 (Lv. 27) | 1/20 (Lv. 31) | 9/20 (Lv. 33) | T |
| Corwin | turtwig-on | 1/20 → 12/20 (Lv. 38) | — | — | C |
| Corwin | turtwig-off | 1/20 (Lv. 39) | 17/20 (Lv. 44) | 19/20 (Lv. 46) | C |
| Corwin | fennekin-on | 0/20 → 19/20 (Lv. 37) | — | — | C |
| Corwin | fennekin-off | 12/20 (Lv. 39) | 20/20 (Lv. 44) | 19/20 (Lv. 46) | C |
| Corwin | froakie-on | 20/20 (Lv. 36) | — | — | C |
| Corwin | froakie-off | 6/20 (Lv. 40) | 5/20 (Lv. 44) | 8/20 (Lv. 46) | C |
| Petra | turtwig-on | — | S 7 → 14/20, no berry 10 → 14/20 (Lv. 48) | — | P / PN |
| Petra | turtwig-off | — | S 1 → 17/20, no berry 8 → 19/20 (Lv. 48) | S 7 → 15/20, no berry 12 → 18/20 (Lv. 50) | P / PN |

ROM SHA-256 for each snapshot.

- **T** Tilda and Orrin route build `0a2d944cbb33a5ac1850487df100c3d426e99331b8ed93df7a3ef3dbf236c75c`.
- **C** Corwin route build `eedacce0363b7dab1e9ddcec8a3b3f5c2b0e7b3a66296121a0a682eb4eb3673e`.
- **P** Petra with Sitrus Berry `2a6276d4760f548dac25f66a56519f8ff8f275b83dbf8363d04130dce3a5bbbf`.
- **PN** Petra without Sitrus Berry `9851de438384cd67d8bdb739b97b1d5a7e065838cd0d1a1135281eb972ff7ea2`.

**Petra keeps Walrein's Sitrus Berry.** Leading Hariyama into Abomasnow saved Magneton for Walrein. The replay also avoided switching Hariyama directly into Walrein's Surf. Turtwig-on reached 14/20 at ace +2 with either item arm, clearing the 12/20 bar. The Sitrus arm reached 17/20 and 15/20 for Turtwig-off at ace +2 and +4.

#### Share-on preparation that cleared 10/20

| Leader | Starter | Preparation |
| --- | --- | --- |
| Tilda | Turtwig | Lead Shellos with an Oran Berry. Teach Rock Tomb over Water Gun so it can hit Carkol without activating Steam Engine. Keep Water Pulse and Recover. |
| Tilda | Fennekin | Lead Tympole with an Oran Berry. Teach Makuhita Dig over Arm Thrust and keep Force Palm. |
| Orrin | Turtwig | Lead Lv. 24 Geodude in place of Staravia, with Rock Tomb, Bulldoze, Smack Down and Defense Curl. Save Shellos and its Ancient Power for Noctowl through Reflect. The tested team also used the optional Hard Stone on Shellos and Rock Tomb on Breloom. |
| Orrin | Froakie | Lead Lv. 22 Geodude in place of Golbat with the same Rock and Ground moves. Replace Wingull with Lv. 22 Kiln Road Makuhita, with Force Palm, Fake Out, Rock Tomb and Knock Off. Geodude answers Staravia and Makuhita covers the Normal matchup. Linoone finished 15 of 19 original losses. |
| Corwin | Turtwig | Lead Lv. 33 Copperline Manectric in place of Breloom, with Thunderbolt and Magnet. Teach Torterra and Gastrodon Rock Tomb over Bite and Mud-Slap, respectively. |
| Corwin | Fennekin | Lead Lv. 35 Copperline Manectric in place of Palpitoad, with Thunderbolt and Magnet. Teach Delphox Shock Wave over Ember. |

The Bellmouth Gym Guide already points players to Makuhita and Force Palm. All 1,160 valid new scripted battles met starter parity. The preparation was selected on the same seeds used to measure it. Captures and training for the prepared reserves were modeled. [Trial report](../../.local/qa/sol-p7-balance-d/REPORT.md) · [Exact preparations and private trainer drafts](../../.local/qa/sol-p7-balance-d/DRAFT.md) · [Arm ledger](../../.local/qa/sol-p7-balance-d/ledger.json)

#### Piece 16 whole-party ace +4

On frozen candidate `95e57a3e`, Neon replayed the four Share-off comparisons with the entire party at ace +4. Each row used the same source save, roster, medicine and 20 recorded RNG states as the starter-only comparison. All 80 trials held starter parity. [Paired trial records](../../.local/qa/sol-p16/reused/neon-ace4/)

| Leader | Starter | Starter only | Whole party | Whole-party turn-one levels |
| --- | --- | ---: | ---: | --- |
| Tilda | Turtwig | 8/20 | 20/20 | Grotle, Breloom, Graveler and Staravia all Lv. 28 |
| Tilda | Fennekin | 6/20 | 20/20 | Braixen, Pelipper, Quagsire and Graveler all Lv. 28 |
| Orrin | Froakie | 9/20 | 20/20 | Frogadier, Pelipper, Breloom, Graveler and Staravia all Lv. 33 |
| Corwin | Froakie | 8/20 | 20/20 | Greninja, Pelipper, Breloom, Graveler and Staraptor all Lv. 46 |

These are level-band diagnostics. On the earned routes, reserves can reach a Leader several levels behind the starter with Exp. Share off. The comparison measures how much full-team preparation changes the result with the same opponent.

### Piece 16 frozen-ROM continuation

The pacing takeover reused candidate `95e57a3e` with ROM SHA-256 `0bb58d53c21180b1b5948902cae9b2fbefe0fcdad3302110fe999bd66701c750` and matching ELF. The accepted Act 1 evidence predates the final Gym-layout pass. The late-game runs used native saves at the recorded checkpoints. [Pacing report](../../.local/qa/sol-p16/REPORT.md) · [Six starter and Share tables](../../.local/qa/sol-p16/MATRIX.md) · [Postgame matrix](../../.local/qa/sol-p16/POSTGAME.md)

- Turtwig with Share on beat Renn 20/20 at earned Lv. 32 and again at guide Lv. 33. Both batches held starter parity.
- Turtwig with Share on beat Orrin 0/20 without Makuhita and 1/20 with it at earned levels. Those parties won 9/20 and 18/20 at ace +2. The earlier Lv. 27 Rock and Fighting preparation went 17/20. The natural route supplies the preparation below. Keep earned-level Orrin on watch.
- Liss put pressure on the carryover kit. Froakie with Share on won 1/20 at earned levels, 5/20 at ace +2, and 18/20 at ace +4. Turtwig with Share on won 4/20 at earned levels and 15/20 at ace +2. Sable had already used an average of 16.1 items on Froakie's line and 21.4 on Turtwig's.
- Froakie and Turtwig reached the Hall of Fame from earned-level wins. Froakie beat Iona 14/20 at earned levels and 19/20 at ace +2. Turtwig's highest-HP earned Liss win led to 3/20 at earned levels against Iona and 16/20 at ace +2. The lower-HP Liss continuation gave 1/20, 4/20 and 14/20 across earned, ace +2 and ace +4.
- The earlier Fennekin Share-off run reached ₽0 before Tilda's retry and after Orrin's second whiteout. The frozen Fennekin checkpoints paid for medicine and kept ₽920 after Tilda's restock and ₽6,384 and ₽5,520 at the two Orrin attempts. A continuation from an earlier earned Orrin win cleared Halda with a turn-one wallet of ₽172 and four Hyper Potions. Keep the affordability check open for the release playthrough.
- For League review, test an obtainable Steel or Poison answer and compare medicine remaining after Sable before proposing a Liss party change. The Iona trials show why the remaining team HP and kit need to stay attached to each result.
- **Petra, Share off.** Turtwig went 0/20 at Lv. 45, 0/20 at ace +2 and 5/20 at ace +4 with the reserves at Lv. 46. Leading with its own Breloom at ace +4 gave 4/20. Walrein finished 12 of the 15 standard ace +4 losses. The prior Hariyama and Magneton preparation passed. Recheck how an earned team can acquire and bring both answers before proposing a party or item edit. Fennekin's separate earned party went 8/20, 1/20 and 20/20 at the same three bands.
- **Fennekin with Share on.** At Corwin, the inherited Lv. 41 Fennekin party won 4/20 at earned levels and 19/20 at Lv. 44. That branch's starter had missed evolution earlier and the party went 0/20 at Vane in each band. A separate earlier earned Delphox checkpoint reached Vane at Lv. 53 and won 19/20, then won 20/20 at Liss and 15/20 at Iona and reached the Hall of Fame. The two parties had different teammates and checkpoint histories.
- **Share-off reach.** Froakie's earned checkpoint stopped at Renn (0/20 earned and at ace +2, 20/20 at ace +4). Turtwig cleared Corwin but stopped at Petra. Fennekin cleared all eight badges and Crown Finn, then stopped at Hush Trench before Vane. These are the original earned stops. Follow-up E below covers the guide-prepared routes through the League.
- **Postgame probes.** The three Share-on Hall of Fame parties ran ten targets each, covering Lv. 63–70 ordinary aces in the Lv. 60–75 band, the Lv. 60 trio and Regi sample, and the Lv. 65 Survey sample. Twenty-nine of 30 cleared the guide gate at ace +2. Fennekin's Hall Iona went 0/20 at earned Lv. 63 and 2/20 at ace +2, then 16/20 at ace +4 with the four reserves at Lv. 70. Froakie and Turtwig both went 0/20 at earned levels against Hall Iona and passed at ace +2. These are standalone battle probes from native Hall of Fame parties. Treat Hall Iona as a prepared late-postgame rematch.

### Piece 16 follow-up A · Liss

Froakie's Share-on ace +2 result rose from 5/20 to 9/20 with a Lv. 53 Magneton in Manectric's slot, Greninja at 59 / 59, the same Mudsdale lead and the same ₽24,936 wallet. Magnemite is on Wrackyard at Lv. 25–28 and evolves at 30. Magneton learns Flash Cannon at 34. The modeled swap preserved the other five party members and the remaining medicine. Immediately after Sable, Froakie's party had 717/1,031 HP and 290 PP, with 22 Hyper Potions and three Full Restores. Turtwig's party had 778/1,112 HP and 337 PP, with nine Hyper Potions and two Full Restores. Turtwig's existing ace +2 result was 15/20. The prepared Froakie party clears the six-win threshold. [Post-Sable party and preparation records](../../.local/qa/sol-p16/followups/A-LISS.md)

### Piece 16 follow-up B · Petra

At ace +2 with Exp. Share off, the prepared Turtwig party improved from 0/20 to 19/20 and Fennekin from 1/20 to 20/20. Both used a Lv. 43 Hariyama on lead and a Lv. 43 or 44 Magneton in reserve. Both starters were Lv. 48 and shared or led the party maximum. Kiln Road Makuhita is Lv. 21–23 and evolves at Lv. 24. Wrackyard Magnemite is Lv. 25–28 and evolves at Lv. 30. Mina gives Turtwig's Hariyama access to Brick Break at the Coldrun Icehouse before Petra. Fennekin kept its native Drain Punch Hariyama and modeled additional training. These are legal party-preparation diagnostics on the frozen candidate. Walrein retained Sitrus Berry. [Party, level and wallet comparison](../../.local/qa/sol-p16/followups/B-PETRA.md)

### Piece 16 follow-up C · Renn

Froakie with Exp. Share off went from 0/20 to 20/20 at ace +2 on the frozen candidate. Lv. 31 Drednaw closed all 20 baseline losses. The covered team led with Lv. 31 Manectric from a modeled Foghorn Walk Electrike catch at Lv. 23–26 and trained its own Shroomish into Lv. 31 Breloom with Giga Drain. Frogadier led the level band at Lv. 33 in all 40 trials. Both arms started with ₽22,276. Renn's party can stay as it is. [Parties, RNG trials and native win save](../../.local/qa/sol-p16/followups/C-RENN.md)

### Piece 16 follow-up D · Orrin

The frozen encounters confirm that Tidepool Cave offers Geodude and West Sea Shellos at Lv. 9–11, and Route 2 offers Shroomish at Lv. 4–6. All are available before Bellmouth. The earlier 17/20 preparation used Lv. 24 Geodude with Rock Tomb, Lv. 24 Breloom evolved at 23, and Lv. 24 Shellos with Ancient Power learned at 20, alongside Lv. 27 Grotle. The test used the optional Lantern Tunnel Hard Stone on Shellos. Kiln Road offers a nearer Fighting catch in Lv. 21–23 Makuhita, which evolves at Lv. 24. The trial's Lv. 24 reserves require training. [Encounter and move checks](../../.local/qa/sol-p16/followups/D-ORRIN.md)

### Piece 16 follow-up E · Share-off Hall of Fame

All three Share-off lines reached the Hall of Fame, rolled credits and passed native Continue on the frozen candidate. They continued from the prepared Renn or Petra wins above. An arrival trial used the party's actual levels at that checkpoint, including any preparation carried forward. A stall below six wins triggered a full-party ace +2 floor, applied with native Rare Candy level-ups. All 700 new seeded battles met turn-one starter parity, and all 27 selected target handoffs cleared the six-win threshold. Combined with the three earlier Share-on clears, the six-line Hall of Fame criterion is covered under the Share-off grinding rule. [Full target tables, route retries and save hashes](../../.local/qa/sol-p16/followups/e-guide/REPORT.md)

| Share-off line | Champion Iona at arrival | Whole-party ace +2 | Selected Iona starter / party max at turn one | Wallet at Hall of Fame Continue |
| --- | ---: | --- | ---: | ---: |
| Froakie | 8/20 | Unneeded | 59 / 59 | ₽45,440 |
| Turtwig | 1/20 | 4/20 with Torterra leading, 7/20 with Magneton leading | 61 / 61 | ₽36,432 |
| Fennekin | 0/20 | 17/20 | 61 / 61 | ₽36,412 |

Froakie also needed the whole-party Lv. 48 band for Petra (0/20 to 20/20) and Lv. 59 for Liss (0/20 to 6/20). A separate Lv. 59 Liss replay reached 15/20 with Manectric leading and owned Poison Jab and Iron Head coverage. The selected Iona win used the 6/20 Liss branch. Lapras reached Lv. 60 after Iona, with Greninja at Lv. 59. Turtwig's passing Iona replay used the same party, levels and supplies as its 4/20 trial, with a different lead.

The Fennekin route first whiteouted at Marris, Lenn and Tarn. A Lv. 48 party floor let it reach Vane, where it won 0/20 both at arrival and after a Lv. 50 reserve floor while carrying fainted members. After a native clinic return and purchase of one Max Potion, the same Lv. 50 reserve floor won 20/20. The wallet was ₽128 before Hush Trench and ₽444 after stocking for Vane. Froakie and Turtwig both resumed from native Iris whiteouts, bringing reserves to Lv. 52. Turtwig hit ₽0 on that retry. Turtwig and Fennekin had ₽32 and ₽12, respectively, at Victory Road Finn. Keep these alongside the Tilda and Orrin economy watch.

The League used Victor's finite test kit. Its availability from route earnings remains an economy question. This pass covered scripted single battles and the main route. Optional doubles, the Rayquaza encounter and Share-off postgame were outside this continuation. No gameplay data change is proposed.

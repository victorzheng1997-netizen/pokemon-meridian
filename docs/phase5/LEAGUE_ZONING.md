# Phase 5 zoning: the League

**Status:** **Approved by Victor on 2026-11-27** (§8: home respawn, credits text now). Written by Claude at `e8d758e`. It builds on Neon's asset check ([report](../../.local/qa/neon-victory-road-assets/report.md) items 5–7) and Sol's source check (Victory Road packet [§11](VICTORY_ROAD_ZONING.md#11-r0-source-check-sol)). Building starts only after Victory Road is scored.

This packet covers the five League pieces of the [Phase 5 checklist](../ROADMAP.md#phase-5-checklist-victor-2026-11-26):
- the League lobby with a clinic and shop;
- the Elite Four;
- Champion Iona;
- the Hall of Fame and credits;
- continuing after the Hall of Fame.

The League Gate (the summit plateau, the arch and the badge check) is in the [Victory Road packet](VICTORY_ROAD_ZONING.md).

Sources: [story beat 8](../STORY.md#story-beats), the [League table](../STORY.md#league-and-badges), the [Rayquaza retry rules](../STORY.md#rayquaza-encounter) and the Victory Road packet §4.

## 1. The run at a glance

Every room is native Emerald League architecture, reused whole. The League is the one place in Meridian where the game should feel ceremonial and familiar.

| Step | Room | Native layout | Tilesets |
| --- | --- | --- | --- |
| 1 | **Lobby:** clinic, shop and the Elite Four door | `EVER_GRANDE_CITY_POKEMON_LEAGUE_1F` (19 × 12) | Building + PokemonCenter |
| 2 | Hall | `SHORT_HALL` (11 × 13) | Building + EliteFour |
| 3 | **Mira Vex**, Ghost | Phoebe's room (dark wood and purple) | Building + EliteFour |
| 4 | Hall | `SHORT_HALL` | 〃 |
| 5 | **Anvil Ossa**, Steel | Sidney's room (warm stone) | 〃 |
| 6 | Hall | `SHORT_HALL` | 〃 |
| 7 | **Sable Kore**, Dragon | Drake's room (dragon and lava) | 〃 |
| 8 | Hall | `SHORT_HALL` | 〃 |
| 9 | **Liss Oren**, Fairy | Glacia's room (ice and glass, which reads as crystal) | 〃 |
| 10 | The long walk | `HALL4` (11 × 34) | 〃 |
| 11 | **Champion Iona** | `CHAMPIONS_ROOM` (13 × 13) | 〃 |
| 12 | **Hall of Fame** | `HALL_OF_FAME` (15 × 17) | Building + CableClub |

The STORY order (Ghost, Steel, Dragon, Fairy) is kept. Each Elite Four member gets the room that suits their type, and the warps chain them in that order. Fairy comes last before Iona, so the Dragon room's fight leads straight into the type that beats it.

**Reuse, not composition.** The rooms keep their native layouts unchanged. Sol decides in L0 whether to point new group-75 maps at the vanilla layouts or to reuse the vanilla map entries with Meridian scripts (§9). I still score every room in mGBA.

## 2. The lobby

- **Clinic:** the native nurse, plus a Meridian heal location, **League Lobby** (new ID). A whiteout anywhere in the run returns here.
- **Shop:** the vanilla League stock (Ultra Ball, Hyper and Max Potion, Full Restore, Full Heal, Revive, Max Repel). Sol checks it against the late curve.
- **The Elite Four door:** guards at the door, using the vanilla lobby pattern. The eight-badge check is already done at the gate outside, so the guards give a short send-off, open the way and set the entered flag.
- **One NPC with heart:** someone at the clinic counter who notices the cleared sky. "First time in weeks the wind's let up. Did you see something up on the cliffs?" Sol drafts and I edit.

## 3. The Elite Four and Iona

| Seat | Trainer (reused slot, native defeat bit) | Team brief (Sol drafts; Gen 9 legal; pinned data) |
| --- | --- | --- |
| 1 | **Mira Vex**, Ghost: Phoebe 262, `0x606` | Five Pokémon. Ghost cover with status and tricks. |
| 2 | **Anvil Ossa**, Steel: Sidney 261, `0x605` | Five Pokémon. Steel walls and a sweeper. |
| 3 | **Sable Kore**, Dragon: Drake 264, `0x608` | Five Pokémon. The Dragon families placed before the League (Bagon line, Dratini line). |
| 4 | **Liss Oren**, Fairy: Glacia 263, `0x607` | Five Pokémon. Fairy that answers the Dragon room. |
| Champion | **Iona Meres**: Wallace 335, `0x64F` | Six Pokémon. Pelipper leads and Metagross is the ace (STORY). The rest reflect a sea cartographer. |

**Levels** are set in the League balance pass. The working bands sit above Vane and Finn's summit battle: Elite Four aces in the low to mid 50s, and Iona's ace at the top of the curve. Rayquaza's level (Victory Road §4) sits just above the Elite Four aces.

**The round.** The vanilla room scripts are reused: walk in and the door closes; a win opens the north door and dims the spotlights; reloading inside a room restores the doors. A loss or whiteout resets the whole round, using Meridian's own reset: `VAR_ELITE_4_STATE`, the door flags `0x4FB`–`0x4FE`, and `cleartrainerflag` on all five reused bits if the rooms read them (Sol, R0). The Champion's permanent completion is separate from the round.

**Dialogue.** Sol drafts and I edit. Each member gets an intro, a defeat line and a parting line, short and in character. Iona's lines pay off the arc: she charted the trench approach, and now the weather has cleared.

## 4. The Hall of Fame and credits

- **Hall of Fame:** the native room and record effect. The player stands at the machine at (7,5) so the native overlays line up. `src/hall_of_fame.c` doesn't depend on species or maps, so it is reused as is.
- **Meridian's own game-clear script.** Never call vanilla `SetGameClearFlags`, which touches about 15 Hoenn flags. Meridian's script does four things:
  1. sets the Champion state;
  2. resets the Elite Four round;
  3. clears Rayquaza's **tried** flag if **caught** is clear (Victory Road §4);
  4. sets the respawn (§5).
- **Starter in the credits.** Record the Lab choice in one saved field that tells the three starters apart from an unset legacy save. The credits read it through a Meridian-only resolver, and Hoenn's shared `sStarterMon` stays untouched. Legacy saves fall back to the one starter line the Pokédex shows. If that's ambiguous, they use the first Hall of Fame party member.
- **Credits text and scene:** §8 question 2.

## 5. Continuing after the Hall of Fame

- After the credits, Continue starts the player at the respawn chosen in §8 question 1. Both the Hall of Fame script's `setrespawn` and `GameClear()`'s Continue warp point there. `GameClear()` currently hardcodes Littleroot, which is one C edit.
- The postgame opens: the ferry to Gull's Rest Island (STORY beat 8). Rayquaza waits on its terrace again if it wasn't caught.
- Repeat clears skip the credits (native).

## 6. Encounters

None in the League. The lobby shop is the only supply point after the gate.

## 7. Checks and acceptance

- Every room scored 8 or higher in mGBA, entry to exit, including both door states in each Elite Four room.
- **The round:** win each seat in order; lose at each seat (whiteout to the lobby, the round reset, doors restored); save and reload inside a room.
- **Champion:** win and loss. After a win, the Hall of Fame record, credits, Continue to the respawn, and a repeat clear that skips the credits.
- **Credits:** the right starter for each of the three choices, and for a legacy save.
- **Rayquaza after the Hall of Fame:** caught stays gone; tried comes back.
- **Legacy Continue:** a save in the lobby, and a pending warp through the League doors.
- Starter parity at each seat, recorded in the League balance pass.

## 8. Questions for Victor

1. **Where does Continue put the player after the credits?**
   - **A. Home in Seabell (recommended).** It's the classic Gen 3 bookend: the journey ends where it began, and Mom says a few words.
   - **B. Crown Landing's clinic.** Practical, because the postgame ferry leaves from there.

   **Decided: A** (Victor, 2026-11-27), provided Sol's L0 confirms the player can travel back quickly. Otherwise B.
2. **How much credits work?**
   - **A. Text now (recommended).** Meridian's title, staff and attribution pages, with Emerald's bike scene kept for now. A Meridian scene (Wingull and the migrating Pokémon returning over the strait, as STORY describes) becomes Phase 7 polish.
   - **B. Full now.** The custom scene is built with the League. That's more C and graphics work on the critical path.

   **Decided: A** (Victor, 2026-11-27). The custom scene goes on the Phase 7 polish list.

## 9. ID reservations (proposed, Sol confirms in L0)

| Kind | IDs |
| --- | --- |
| Trainers | Reused vanilla slots 261–264 and 335 (§3). The 1016 cap is untouched. |
| Maps | Either new group-75 maps 116–127 pointing at the vanilla layouts, or the vanilla League map entries reused with Meridian scripts (Sol picks, with save safety) |
| Layouts | None new |
| Heal location | **League Lobby** (new) |
| Saved field | **Starter choice** (§4), set at MeridianLab on receipt |
| Flags and vars | Champion completion; reuse `VAR_ELITE_4_STATE` and door flags `0x4FB`–`0x4FE` |

**L0 (Sol, paper):**
- confirm the IDs and the map-entry approach;
- check Fly or the quick-travel route for §8 question 1;
- check the lobby shop against the curve;
- confirm the round reset covers whiteout from inside every room.

## 10. L0 source check (Sol)

### Map and save identities

Append twelve maps to Meridian group 75 after the Victory Road gate (115). Point each header at the existing native layout from §1, including the shared `SHORT_HALL`. Give the new headers Meridian scripts and events. This keeps the Ghost → Steel → Dragon → Fairy route independent of Hoenn's warps, badge gate, rival scenes and Cable Club. Close the unused lobby escalator at (1,7) through the Meridian map setup. No layout IDs, layout binaries, existing map IDs or existing warp slots change. Assign the new maps' slots once and keep them stable, including both sides of the connection to the gate.

| Map IDs | Rooms in ID order |
| --- | --- |
| 116–119 | Lobby, entry hall, Ghost, Ghost–Steel hall |
| 120–123 | Steel, Steel–Dragon hall, Dragon, Dragon–Fairy hall |
| 124–127 | Fairy, long hall, Iona, Hall of Fame |

Keep the trainer slots and first-bank defeat bits in §3. Reserve `HEAL_LOCATION_MERIDIAN_LEAGUE_LOBBY` as the next heal entry, **54 (`0x36`)**, with the native nurse landing at **(3,4)** on map 116. Set it on lobby entry, following the native lobby's `ON_TRANSITION`, so it is active even when the player skips the nurse. The engine saves the heal destination as a map and coordinates, so appending the table entry preserves existing destinations and the save structure.

Reserve **`VAR_MERIDIAN_STARTER_CHOICE` (`0x40F9`)**, after the Finn state reservation at `0x40F8`. It fits in the existing saved variable array. Use `0` for unset, `1` for Turtwig, `2` for Fennekin and `3` for Froakie. In MeridianLab, write it on the successful `MON_GIVEN_TO_PARTY` branch that sets `FLAG_SYS_POKEMON_GET`. Meridian credits use that saved choice and the legacy Pokédex / Hall of Fame fallback in §4. Preserve `VAR_STARTER_MON` and `sStarterMon` for Hoenn.

### Hall of Fame return and supplies

Apply §8's **Crown Landing Clinic** fallback. The pinned `region_map.c` Fly table has no Crown destination, and Seabell has no direct scripted transfer to Crown. The Crown ferry serves Gull's Rest in the postgame plan. Set both the Hall of Fame script's `setrespawn` and the pending Continue warp in `GameClear()` to `HEAL_LOCATION_MERIDIAN_CROWN_LANDING_CLINIC` (**53**, map 99, **(7,5)**). Scope the C branch to the Meridian Hall of Fame and retain the native Littleroot destinations for Hoenn.

Keep the native lobby stock. Hyper Potions restore 120 HP at the configured item generation. Max Potions cover larger HP pools in the low to mid 50s; Full Restores cover HP and status together, and Full Heals and Revives cover status and knockouts separately. This covers the League's HP, status and revival needs. The shop has no PP recovery, so players bring any PP medicine they want for the five battles. Ultra Balls and Max Repels remain available for the journey outside the League.

### Round reset and Continue

- **Whiteout.** Standard trainer losses reach `CB2_WhiteOut`. `DoWhiteOut()` runs `EventScript_WhiteOut` before resolving the saved heal warp, while the losing map is still current. Dispatch there to the Meridian reset for group 75 maps **116–127 inclusive**, covering all five battle rooms and every lobby, hall and Hall of Fame map in the slice. The existing native reset clears the four door flags and `VAR_ELITE_4_STATE`. The Meridian reset also clears the five `cleartrainerflag` bits in §3. Use the same Meridian reset when recording the Hall of Fame. Keep permanent completion (`FLAG_IS_CHAMPION` and the native `FLAG_SYS_GAME_CLEAR` managed by `GameClear()`), the lobby's first-entry ceremony flag and the Rayquaza flags outside the round reset. The Hall of Fame alone handles the approved Rayquaza retry reset.
- **In-room Continue.** An ordinary reload keeps the round. `InitMapFromSavedGame()` runs `ON_LOAD`, and a pending Continue warp loads the destination through the normal map-load path. Key the four entry sequences to the Meridian seat order in `VAR_ELITE_4_STATE`. Rebuild entry collision, north exit and spotlights from that saved stage and the seat's door flag. Give Iona a saved entry stage and an `ON_LOAD` path keyed to her current-round trainer flag, so the introduction plays once per round and the north exit stays open after her win. Require the current round's wins for Hall of Fame entry. Check pending League arrivals against the same saved progress and door state, including arrivals on a changed door cell.
- **L1 acceptance.** Exercise a real loss at each of the four seats and at Iona, with a clean lobby round after each. Save and Continue before and after each win, including Iona. Check the halls, a pending warp through the lobby doors and the Hall of Fame entrance, and repeat Continue. Check the Hall of Fame record, Crown return and a second clear. L0 traces the engine paths on paper. These runtime checks remain for the wired build.

## 11. Balance pass (Victor's option 3, 2026-11-28)

Levels are set from the [curve table](GYM_CURVE_PIECE_2.md#pacing-close-out-decision-victor-2026-11-28) and Sol's hand checks, without new pacing runs. The campaign walk verifies them. Sol proposes final parties for Mira, Anvil, Sable, Liss and Iona, plus Rayquaza's level and Finn's summit team, against these anchors: Petra's ace is 46, Vane's is 48, and the provisional values are Finn 52, Rayquaza 56, the Elite Four 53–57 and Iona 55–59. Emerald's shape is the reference: the Elite Four climbs about two levels per seat, and the Champion's ace sits a few levels above the last seat. Claude approves.

### Option 3 proposal (Sol)

| Battle | Team in slot order | L1 levels | Proposed levels | Reason |
| --- | --- | --- | --- | --- |
| Rayquaza | Rayquaza | 56 | **49** | An optional legendary one level above Vane. A catch can join at the projected starter's level. |
| Finn, summit | Pelipper, Magnezone, Roserade, Lycanroc | 49 / 50 / 50 / 52 | **47 / 48 / 49 / 50** | The same partners gain three to four levels from the Crown match, with Lycanroc two above Vane's ace. |
| Mira | Sableye, Banette, Dusclops, Mismagius, Dusknoir | 53 / 53 / 54 / 54 / 55 | **49 / 49 / 50 / 50 / 51** | Gives the starter a close opening matchup and keeps Ghost status pressure. |
| Anvil | Skarmory, Magneton, Aggron, Bronzong, Excadrill | 53 / 54 / 54 / 55 / 55 | **50 / 51 / 52 / 52 / 53** | Moves the ace two levels up and gives the Steel walls room below it. |
| Sable | Altaria, Flygon, Haxorus, Dragonite, Salamence | 54 / 55 / 55 / 55 / 56 | **52 / 53 / 54 / 55 / 55** | The ace advances two levels. Dragonite keeps its Lv. 55 evolution floor. |
| Liss | Mawile, Azumarill, Clefable, Gardevoir, Sylveon | 54 / 55 / 55 / 56 / 57 | **54 / 55 / 55 / 56 / 57** | The existing team already has the next two-level ace step. |
| Iona | Pelipper, Lanturn, Drednaw, Kingdra, Lapras, Metagross | 55 / 55 / 56 / 56 / 57 / 59 | **55 / 55 / 56 / 56 / 57 / 59** | Drizzle and a six-member team already raise the pressure. Metagross is two levels above Sylveon. |

**Share-off estimate.** The final curve table's complete-path median entering Petra is Lv. 43. Start halfway through that level at 74.6k XP. With the starter eligible for about 60% of defeated slots, Petra, Sander and Crown Finn add 11.4k. The Hush route, Vane and three incidental Surf wins add 16.6k. Eda, the two required 1F trainers, three Strait and three 1F wild wins add 9.0k to reach the terrace at 111.7k (Lv. 49). Garran and three Upper wild wins add 5.9k to reach the summit at 117.6k (Lv. 50), and Finn adds 4.8k to reach the lobby at 122.4k (Lv. 50). The estimates use native encounter weights, the pinned Gen 9 EXP scale and Medium Slow growth for each starter. The route budgets assume wins on one pass and exclude Rayquaza EXP.

Varying the Petra start from Lv. 42 to 44, starter participation from 50% to 70%, and incidental wins gives **Lv. 48–51 at summit Finn**, **Lv. 48–52 at the lobby**, and **Lv. 51–55 entering Iona**. The low case enters the lobby at 108.1k XP, about 1.8k short of Lv. 49. The optional Upper trainer Vera is worth about 2.2k at that level with half participation, so the low case can close the Rayquaza gap during the climb. This revises the above-Elite-Four working target in §3 to account for a pre-League catch.

The hand-played Vane win was at 49/49 with Share on and inherited Cloudstep training. Its remaining reserves and supplies made a win around Lv. 47 plausible, matching the reference projection. The paused Share-off lines held starter parity and stopped before Petra. The complete-path estimate and the low-preparation case still need verification on the campaign walk. [Final curve table](../../.local/qa/sol-gym-curve-piece2/projection.log) · [XP model](../../.local/qa/sol-league-balance/projection.log) · [Vane hand check](../../.local/qa/sol-hand-vane/REPORT.md)

### Approval (Claude, 2026-11-28)

**Approved** as proposed: Sol's `28ac4ae`, on ROM `0851d3cc…f86e`.
- **Elite Four and Iona:** the aces step 51 → 53 → 55 → 57 → 59. That's Emerald's two-level climb, one or two levels above Emerald's (Sidney 49 → Drake 55, Wallace 58), which fits Meridian's later Vane at 48 and the Victory Road EXP.
- **Finn at the summit:** ace 50 against a projected starter of 48–51.
- **Rayquaza at 49:** the right call for a pre-League optional catch, since a higher level would break starter parity for the rest of the League. Emerald's Hoenn legendaries are likewise met near the player's level.

The campaign walk checks the projected ranges on an earned party. That includes the low case, which is about 1.8k XP short of Rayquaza parity at the lobby.

**Open for Victor (optional, later):** the post-Hall of Fame Rayquaza returns at Lv. 49. A postgame level bump (for example to Emerald's 70) would need a small script change when the tried flag clears. Phase 6 can decide this alongside the Gauntlet.

The Elite Four and Champion Iona pieces are closed. Phase 5 is at 23/27.

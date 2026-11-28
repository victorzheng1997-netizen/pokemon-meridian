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

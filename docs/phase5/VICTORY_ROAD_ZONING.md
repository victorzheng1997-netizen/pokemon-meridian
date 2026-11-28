# Phase 5 zoning: Victory Road

**Status:** **Approved by Victor on 2026-11-27** with the four-map climb (§8). Written by Claude at `d161656`. Neon's asset check came first, as the working-pace rule requires ([report](../../.local/qa/neon-victory-road-assets/report.md)). Every piece here is native or a named substitute. Sol checks the IDs and the C hooks (§9). Building starts only after Victory Strait V1 is installed and scored.

This packet covers the four Victory Road pieces of the [Phase 5 checklist](../ROADMAP.md#phase-5-checklist-victor-2026-11-26): the climb, the Rayquaza encounter and its retry rules, Finn's last battle before the League, and the League gate. The lobby, the Elite Four, Champion Iona, the Hall of Fame and continuing after it come in the League packet. §10 lists what that packet inherits from Neon's check.

Sources: [story beats 7 and 8](../STORY.md#story-beats), [the Rayquaza encounter rules](../STORY.md#rayquaza-encounter), the [region plan](../REGION_PLAN.md) (the League headland), the [expansion plan](../EXPANSION_PLAN.md#wild-habitats), and the [Victory Strait packet](VICTORY_STRAIT_ZONING.md) §12 (the headland island).

## 1. The climb at a glance

The player lands on the strait's headland island. They walk the skirt around to its south face and enter the cave. The climb then alternates dark and open: cave, open cliff face, cave, summit.

| # | Map | What it is | Tilesets |
| --- | --- | --- | --- |
| 1 | **Victory Road 1F** | The cave under the headland. Ladders, one-way ledges and a still pool (Surf). It exits high on the north cliff. | General + Cave (Victory Road and Granite Cave assemblies) |
| 2 | **Headland Ledge** | The exposed face, outside. A switchback path climbs in the wind with the strait below. A spur leads to **Rayquaza's ledge**, an old weathered terrace. | General + Pacifidlog (the island's rock words; Sky Pillar Top's weathered floor for the terrace) |
| 3 | **Victory Road Upper** | A shorter, harder cave. It exits onto the summit. | General + Cave |
| 4 | **League Gate** | The summit plateau. The flower path and ceremonial arch lead to the League doors. Finn waits at the cave mouth, looking over the sea. | General + EverGrande (the arch, the facade and the door `0x21D`) |

**How it reads.** The cave mouth faces away from the beach, so the player discovers it by walking the island. From the ledge, Rayquaza's terrace shows across a gap before the spur reaches it. The League roof shows at the top of the gate map from the cave mouth. Every map has one landmark: the still pool, the terrace, a lit crystal chamber (Granite Cave's lit floor), and the arch.

## 2. Maps, sizes and connections

| Map | Size | Warps and connections |
| --- | --- | --- |
| Victory Road 1F | about 40 × 36 | South: from the strait's cave mouth. North: an arrow exit onto the Headland Ledge. |
| Headland Ledge | about 36 × 40 | South-east: the 1F exit. North: the Upper cave mouth. West spur: Rayquaza's terrace (dead end with a view). No map connections; the sky border is Sky Pillar Top's `0x2C1`. |
| Victory Road Upper | about 40 × 30 | South: from the ledge. North: an arrow exit onto the League Gate. |
| League Gate | about 30 × 40 | South: from the Upper cave. North: the League doors (warp to the lobby, League packet). |

All sizes are within the padded 10,240 limit.

**The strait change.** The cave mouth goes on the island's south face at **strait (19,73)**, with the approach from (19,74) on the sand skirt. It's Sky Pillar Outside's sand-floor mouth: arch `0x064` above `0x0A7` at elevation 3, flanked by `0x0A9`. I install it with V1. The beach sign at (25,62) changes from "Not yet" to a pointer: "VICTORY ROAD ↓ Follow the shore around the point."

## 3. Route brief

| Map | What the player sees and does |
| --- | --- |
| **Victory Road 1F** | Three trainers (two required), one item on a ledge loop and one hidden item. The still pool in the middle reflects light from a crack. A one-way ledge drop makes the return a shortcut. |
| **Headland Ledge** | Switchbacks up the cliff with the strait below. One trainer (optional, faces the spur). At the halfway turn, the spur splits west to Rayquaza's terrace. The weather is `WEATHER_SUNNY_CLOUDS` once `0x297` is set, so the arrival's cleared sky carries on. Wingull call overhead. |
| **Victory Road Upper** | Two trainers (one required) and a dark-to-light run toward the exit. One item. |
| **League Gate** | The plateau opens out. Finn's battle triggers across the path at the cave mouth (Wally pattern, §5). Past it, the flower path runs to the arch and the League doors. A ceremonial guard at the arch checks all eight badges. A clinic stays inside the League lobby (League packet), so the gate map has no healing. |

**Trainer budget (4 / 6 / 1, decided).** Victory Road uses six: 1F three, Ledge one, Upper two. Three are required. Finn uses 1015.

**No HM obstacles.** No Strength boulders, Rock Smash rocks or waterfalls. Vanilla puts those in as object events or optional tiles, so they're simply left out. Surf stays as the one pool crossing on 1F, and it's optional.

## 4. Rayquaza on the ledge

**Presentation.** On the terrace, `OBJ_EVENT_GFX_RAYQUAZA_STILL` rests coiled, as at Sky Pillar Top. Approaching plays the cry and the encounter. The battle uses the vanilla static legendary flow (`setwildbattle`, `BattleSetup_StartLegendaryBattle`, `FLAG_SYS_CTRL_OBJ_DELETE` for the catch). Base Rayquaza with pinned Gen 9 data. **Level:** set in the League balance pass, as STORY says. The working proposal is just above the Elite Four's aces.

**Retry rules** ([STORY](../STORY.md#rayquaza-encounter)). The League stays reachable whatever happens on the terrace, because the spur is a dead end off the main path.

| Outcome | What happens | Flags |
| --- | --- | --- |
| Never challenged | Rayquaza stays on the terrace. | — |
| **Caught** (including sent to storage) | Gone for good. | Set **caught** (permanent). |
| **Defeated, fled or whited out** | It flies off. It returns after the Hall of Fame. | Set **tried** *before* the battle starts, so a whiteout counts too. |
| After the Hall of Fame | If not caught, clear **tried**. Rayquaza is back on the terrace. | Meridian's own game-clear script clears **tried**. Never call vanilla `SetGameClearFlags`. |

The terrace's `ON_TRANSITION` shows Rayquaza only when `0x297` is set, **caught** is clear and **tried** is clear. The vanilla single `FLAG_DEFEATED_RAYQUAZA` is not used. It would lock Rayquaza out for good on a KO, and the vanilla Hall of Fame never clears it.

## 5. Finn's last battle

Story beat 7: Finn waits near the summit. A Wingull comes in off the water and Finn stops to listen, then asks for the match.

- **Where:** League Gate, across the path just outside the Upper cave's exit. It's a 2–3 tile choke with the sea view behind.
- **How:** Victory Road 1F's Wally pattern. Coord triggers across the choke are gated on a Finn state var. Finn is added and walks the lane-matched path. `trainerbattle_no_intro` uses trainer **1015**. Afterwards `copyobjectxytoperm` keeps Finn where the battle ended. A Wingull object flies in for the listening beat before the battle.
- **Team:** Lycanroc and Finn's established team, at levels set in the League balance pass. Sol drafts it, and it must pass the Gen 9 checks.
- **Dialogue:** Sol drafts and Claude edits. Keep it short and warm. They want to see how far they and Lycanroc have come.

## 6. Encounters (Sol)

| Table | Theme |
| --- | --- |
| Victory Road 1F and Upper, land | The deep cave: the Geodude line, Golbat, Machoke, Sableye and Duskull for the Ghost and Dragon run-up the expansion plan asks for. **Bagon is the rare signature slot.** |
| 1F pool: Surf and rods | Still cave water: Zubat over water; Barboach and Whiscash; Goldeen on the rod. |
| Headland Ledge | None (no grass on the rock face). |

Sol checks the roster plan and the late curve, and writes the availability report entries.

## 7. Checks and acceptance

- Every map is scored 8 or higher by Claude in mGBA, from several positions and in both directions.
- All warps both ways, including the strait's cave mouth and both arrow exits.
- **Pre-unlock:** the island is only reachable after `0x28A`. Rayquaza shows only after `0x297`. Check that the League Gate can't be reached without passing Finn's trigger lanes.
- **Rayquaza states:** never met, caught, KO'd, fled, whited out, and the Hall of Fame reset. Each is tested through Save and Continue, plus a test with the party full so it's sent to storage.
- **Finn:** each lane, then a win and a loss (whiteout returns to the last clinic with Finn's state intact), then Continue on the gate map.
- **Legacy Continue:** a save on each new map, and a pending warp through each cave mouth.
- Starter parity at Finn's battle, recorded in the League balance pass.

## 8. Questions for Victor

1. **The shape of the climb:** four maps (cave → open ledge with Rayquaza's terrace → upper cave → summit gate), as in §1? Or three, with the ledge folded into the cave as an open pocket? **Decided: four** (Victor, 2026-11-27). The open ledge is where the cleared sky and the strait view pay off the arrival scene, and a separate map keeps Rayquaza's terrace a clear side trip.

## 9. ID reservations (proposed, Sol confirms)

| Kind | IDs |
| --- | --- |
| Maps | Group 75 **112** Victory Road 1F · **113** Headland Ledge · **114** Victory Road Upper · **115** League Gate |
| Layouts | **899–902** |
| Trainers | **1009–1014** Victory Road · **1015** Finn. Defeat flags are in the second bank. |
| Story flags | **`0x29B`** Rayquaza tried (cleared at game clear if not caught) · **`0x29C`** Rayquaza caught · **`0x29D`** Rayquaza object hidden · **`0x29E`** Finn's summit battle done |
| Item flags | **`0x29F`–`0x2A3`** (three visible, two hidden) |
| Var | One Finn lane/state var (Sol picks a free one) |

Sol also checks, ahead of the League packet:
- whether the Elite Four and Champion can reuse the vanilla Sidney, Phoebe, Glacia, Drake and Wallace trainer slots and their first-bank defeat flags, so the 1016 cap isn't touched;
- the three C traps in §10.

## 10. Handed on to the League packet (from Neon's check)

- **Rooms:** the League lobby (Building + PokemonCenter, 19 × 12), the four Elite Four rooms and halls (Building + EliteFour), the Champion room, and the Hall of Fame (Building + CableClub). All are native. `data/scripts/elite_four.inc` (door locks and sequence) and `src/hall_of_fame.c` are reusable.
- **C traps for Sol:**
  - `GameClear()` hardcodes Littleroot as the respawn.
  - The credits pick `GetStarterPokemon(VAR_STARTER_MON)`. That always shows Treecko, because Meridian never sets the var and `sStarterMon` is still Hoenn's trio.
  - `src/data/credits.h` hardcodes Emerald's staff text and the Brendan/May scene.
- **Badge check.** Vanilla's lobby guards check only Badge 6. Meridian's gate checks all eight.
- **After the Hall of Fame.** Meridian's game-clear script clears Rayquaza's **tried** flag (§4) and sets the Continue warp to a Meridian heal location.

## 11. R0 source check (Sol)

### Reservations

The effective engine has 111 Meridian maps (group 75, indices 0–110), layouts through 897, and trainers through 1004. Append the strait at map 111 and layout 898 first. The four road maps then take 112–115 and layouts 899–902 in the §9 order. The four strait trainers use 1005–1008. The six road trainers use 1009–1014 and defeat bits `0x4E9`–`0x4EE`. Finn uses 1015 and `0x4EF`. This brings `TRAINERS_COUNT_EMERALD` to the existing 1016 limit.

The nine flag slots `0x29B`–`0x2A3` are free for the §9 story and item assignments. Reserve `VAR_MERIDIAN_VR_FINN_STATE` at `0x40F8` (0 waiting, 1 complete). Keep the approach lane in a temporary script var. Advance the saved state and set `0x29E` after a win so whiteout leaves the trigger ready for a rematch. Gate the approach scripts on the completion state and reconstruct Finn's post-battle position on reload.

### Rayquaza battle and retry

- Set tried `0x29B` before `BattleSetup_StartLegendaryBattle`. Its scripted-wild return callback sends defeat to `CB2_WhiteOut`, which abandons the encounter script and warps to the last heal location. The whiteout script resets the League round and the field reload clears temp flags and `FLAG_SYS_CTRL_OBJ_DELETE`. Neither clears `0x29B`. The bit remains set in the running save and survives the next ordinary Save and Continue. Resetting to a save from before the fight restores that earlier state.
- Use `0x29D` as the fixed Rayquaza object's template flag. Follow Sky Pillar Top's resume pattern with `FLAG_SYS_CTRL_OBJ_DELETE`: when `GetBattleOutcome` reports `B_OUTCOME_CAUGHT`, set caught `0x29C` and remove the fixed local ID. The removal command sets the object's template flag when the object is active. A fixed ID also works when a coord trigger left `VAR_LAST_TALKED` unset. Clear the control flag when the encounter script resumes. A catch sent to the PC has the same caught outcome.
- On the live return from a KO or flee, hide and remove the object. On map transition, derive visibility from arrival `0x297`, tried and caught. On successful Hall of Fame entry, Meridian's own game-clear script clears tried only if caught is clear, before the Hall of Fame save. The permanent caught bit takes precedence on every reload.

### League slots and C work

| Reused trainer slot | ID | Native defeat bit |
| --- | ---: | --- |
| Sidney | 261 | `0x605` |
| Phoebe | 262 | `0x606` |
| Glacia | 263 | `0x607` |
| Drake | 264 | `0x608` |
| Wallace, for Champion Iona | 335 | `0x64F` |

These are in the legacy trainer flag range (`0x500 + trainer ID`). The five IDs have no Meridian consumers and cost no additional trainer slots. Update the party rows in place. The native Elite Four rooms also use separate door flags `0x4FB`–`0x4FE` and `VAR_ELITE_4_STATE` (`0x409C`). Their `trainerbattle_no_intro` skips the generic defeat check, and the vanilla round reset clears only those four door flags and the state var. Define the Meridian round reset for loss and successful clear. If the room scripts consult the generic trainer bits, clear all five with `cleartrainerflag` at round reset, including Wallace's reuse. Keep permanent Champion completion separate from the round.

1. **Respawn.** The Hall of Fame script's `setrespawn` controls the last-heal warp, and `GameClear()` in `src/post_battle_event_funcs.c` separately overwrites the one-shot Continue warp with Littleroot. Point both Meridian paths at `HEAL_LOCATION_MERIDIAN_HOME` (Home `(5,4)`, or the heal location chosen in the League packet). Preserve native Hall of Fame saving and the existing group-75 Continue handling. Use Meridian's game-clear script for the Champion bits, round reset and Rayquaza retry.
2. **Starter in credits.** `MeridianLab` gives the selected species and currently leaves `VAR_STARTER_MON` at its default zero. `credits.c` reads that zero through the Hoenn `sStarterMon` table and selects Treecko. Record a Meridian choice on successful Lab receipt in one saved field that distinguishes all three choices from an unset legacy save. Resolve it in the Meridian credits path and leave the shared Hoenn starter table intact for its other callers. For old saves, use the starter line only if the owned Pokédex gives one unambiguous match. Otherwise use a clearly named fallback such as the first Hall of Fame party member. Reserve the saved field in the League packet.
3. **Credits text and scene.** The title and staff pages are in `src/data/credits.h`. The Brendan/May bike scene setup and the end-card asset load are in `src/credits.c`; a text edit only changes the pages. Scope the Meridian title and contributor credits with attribution, the scene or asset choice, and the end card as a League presentation pass. Reuse the credits task sequence and verify first clear, repeat-clear skip and the return to Continue.

This is an ID and source-path check. The §7 battle, visual and Save/Continue cases remain for the implementation passes.

## 12. Cave composition (Claude, 2026-11-28)

**Neon's drafts were reviewed and not installed.** Neon drafted 1F and Upper in `.local/qa/neon-vr-drafts/`. The static checks passed, but the composition scored about 6: rectangular rooms with one-tile walls, bridges laid over rock instead of across a lower floor, and large empty floors. I kept the reserved IDs and flags and recomposed both caves in `.local/qa/claude-vr-caves/`.

**Method.** Each map is drawn as a class grid (rock, low floor at elevation 3, high floor at elevation 4, stairs, water, bridge). Every edge word is then picked from native brown-cave layouts by its 20-cell neighbourhood (`cavetile.py`, learned from Victory Road 1F/B1F/B2F, Granite Cave, Shoal Cave, Sky Pillar Entrance and Altering Cave). On native Victory Road 1F, the learner rebuilds the map visually intact. Hand-placed native pieces:
- Pool frame: Victory Road B2F (`1180/1189/1181` top, `1190/1192` sides, `127b`, rock lip `0754–0756`).
- 2×2 sea rock `0550/0551/0558/0559`.
- Floor ledges: Victory Road 1F (39–41,27), `364c/3651/364d`.
- North doorways: Granite Cave Steven's Room (`060b–060d` over `0613/4214/0615`, at elevation 4).
- Entry mats with sunlit rims: Victory Road 1F (15,40–41), `3207` over `0658–065a`.
- Bridge: Victory Road 1F/B2F (`42bb/42c3` ends, elevation-15 `f2bc/f2c4` over the floor channel).

The checker models elevation 0 (stairs), elevation 15 (bridges) and ledges.

### Victory Road 1F (40 × 36, map.bin `vr1f-map.bin`)

The main path: entry → entry hall → east gallery → stairs → east terrace → bridge → upper corridor → doorway. Off the main path:
- **The still pool hall**, the landmark, with Surf optional. It's visible from the entry hall through a west passage.
- **A shortcut.** From the upper west room, stairs lead down to a pocket holding the item, and a one-way ledge drops into the pool hall.
- **A floor channel** that runs under the bridge to a hidden item.

| Event | Cell | Note |
| --- | --- | --- |
| Warp 0, entry mat | (13,34) | ↔ strait (19,73). Arrow mat, press south. |
| Warp 1, doorway | (16,3) | Elevation 4. Approach from (16,4). → Headland Ledge. |
| 1009 (required) | (33,21) | Faces down, sight 2. Covers the single-width stair top (33,23). |
| 1010 (required) | (18,4) | Faces west, sight 2. Covers the doorway approach (16,4). |
| 1011 (optional) | (9,19) | Pool hall. Faces down, sight 3. |
| Item `0x29F` | (10,12) | Shortcut pocket. Reached only from the upper west room. |
| Hidden `0x2A2` | (26,2) | Dead end of the under-bridge channel. |

Static check: all 598 land cells and 40 water cells are reachable. The doorway can't be reached without (33,23) or without standing on (16,4), and the pocket can't be reached without the terrace. The return to the entry works by the shortcut alone.

### Victory Road Upper (40 × 30, map.bin `vrup-map.bin`)

The main path: entry → south hall → west passage → crystal chamber (a smooth dais ringed by six crystals) → stairs → summit run → doorway. An east spur leads to the item, past an optional trainer.

| Event | Cell | Note |
| --- | --- | --- |
| Warp 0, entry mat | (8,27) | ↔ Headland Ledge. |
| Warp 1, doorway | (31,1) | Elevation 4. Approach from (31,2). → League Gate. |
| 1013 (required) | (23,3) | Faces down, sight 2. Covers the single-width stair top (23,5). |
| 1014 (optional) | (30,12) | East spur. Faces down, sight 2. Row 15 passes clear. |
| Item `0x2A1` | (35,23) | End of the spur. |

Static check: all 472 land cells are reachable, and the doorway can't be reached without crossing the stair top.

**Still to do.** Headland Ledge and League Gate (outdoor) come next. Neon is researching their native assemblies (`.local/qa/neon-vr-outdoor/`). Both caves get installed and handed to Sol with the outdoor pair, and are scored in mGBA on Sol's build.

## 13. Outdoor composition and install (Claude, 2026-11-28)

Built from Neon's native-assembly research ([report](../../.local/qa/neon-vr-outdoor/report.md)). The sources are `cledge.py` and `cgate.py` in `.local/qa/claude-vr-caves/`. All four layouts are installed in `game/data/layouts/` and are waiting for Sol to register them (layouts 899–902, maps 112–115).

| Layout folder | Size | map.bin SHA-256 (first 16) | Border | Tilesets |
| --- | --- | --- | --- | --- |
| `MeridianVictoryRoad1F` | 40 × 36 | `c01ed94ddb81ca4b` | 4 × `0x0211` (native Victory Road) | General + Cave |
| `MeridianHeadlandLedge` | 36 × 40 | `7236b5dc455e9e6c` | 4 × `0x02C1` (sky) | General + Pacifidlog |
| `MeridianVictoryRoadUpper` | 40 × 30 | `c02500136537f204` | 4 × `0x0211` | General + Cave |
| `MeridianLeagueGate` | 30 × 40 | `4420aecedba8106e` | 4 × `0x00A1` (General sky, pixel-identical to `0x2C1`) | General + EverGrande |

### Headland Ledge

A sea cliff climbed in four grass tiers (`0x3001`). Each tier's south face is native General words: `047C` crest, `04A9` body, `0491` foot, with `0470`/`0472` sides and `0478`/`047A` foot corners. Faces are capped at three rows, so pink plateau tops (`0471`) break up the walls. Stairs are cut into the faces (`30AF` with `30CF`). Open sky (`06C1`, with collision) surrounds the upper cliff and the terrace. The strait shows at the foot, behind a cliff, so it can't be reached by Surf. Everything walkable is at elevation 3.

| Event | Cell | Note |
| --- | --- | --- |
| Cave mouth A (door `30A7`) | (11,30) | ↔ Victory Road 1F doorway (16,3). The player steps out to (11,31). |
| Cave mouth B (door `30A7`) | (24,10) | ↔ Victory Road Upper entry mat (8,27). Approach from (24,11). |
| 1012 (optional) | (10,19) | Faces west, sight 3, watching the spur turn-off (x 6–8). |
| Rayquaza (`RAYQUAZA_STILL`) | (6,7) | Sky Pillar terrace floor `3234` (x 4–9, y 5–9), with a rubble ring `36AD`/`060F` open to the sky. Approach from the spur (x 6–8, y 10–17). Two clear rows to the north, per Neon's footprint check. |
| Weather | — | `WEATHER_SUNNY_CLOUDS` once `0x297` is set (§3). |

The climb: tier 0 (rows 31–34) → stairs (21–22, 28–30) → tier 1 (rows 25–27) → stairs (7–8, 22–24) → tier 2 (rows 18–21; the spur leaves at x 6–8) → stairs (29–30, 15–17) → tier 3 (rows 11–14) → mouth B. Static check: all 376 land cells are reachable from mouth A, including the terrace and mouth B.

### League Gate

Native Ever Grande assemblies, copied cell for cell from Neon's grids:
- The League facade and plaza at x 10–20, y 0–7, anchored at row 0. The door is `061D` at (15,5).
- The wide arch at x 13–19, y 10–14.
- The narrow guard arch at x 13–17, y 20–24.
- A three-wide brick path, x 14–16 from row 8 to row 31.
- Rippling flower beds (`7288+`, `7290+`, phase `(x+y)%8`), cypress stacks and bushes.

Walkable cells are at elevation 7, as in native Ever Grande. Pink General cliffs frame the plateau, and the sky shows past both sides.

| Event | Cell | Note |
| --- | --- | --- |
| Cave mouth (door `00A7`) | (8,31) | ↔ Victory Road Upper doorway (31,1). The player steps out to (8,32). |
| Finn's lanes | (11,32), (11,33), (11,34) | The arrival choke is three rows deep. Every route east crosses x 11 (checked). Finn waits at (14,33) facing west, with the drop to the sky behind. Wingull beat as in §5. |
| Badge guard | (18,25) | Faces west. Badge-check triggers at (14–16, 25), just south of the narrow arch. The east lawn is closed at rows 21–24, so the arch is the only way north (checked). |
| League doors | (15,5) | Approach from (15,6). → the League lobby (League packet). |

Static check: all 394 land cells are reachable from the cave mouth. The doors can't be reached without crossing row 25 at x 14–16 and Finn's x-11 lanes.

Scores come from my mGBA walk of all four maps on Sol's wired build.

## 14. Review and close (Claude, 2026-11-28)

**All four pieces approved:** Sol's `96ead1d`, `5800905` and `0e889b6`, on ROM `7faff944…c989`. Scores and notes are in the [map audit](../../MAP_AUDIT.md#claude-review-victory-road-2026-11-28). Every map scores 8 or higher in every category. Sol's draft lines are approved unchanged. Rayquaza (Lv. 56) and Finn (Lv. 49–52) are provisional until the League balance pass. Rayquaza's Hall of Fame reset is tested in the League slice. Phase 5 is at 18/27.

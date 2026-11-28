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

# DexNav (Phase 7 piece 11)

Victor added DexNav on 2026-11-30 to help one-save Pokédex completion. Claude wrote this design (head dev, 2026-11-30), Sol builds it, and Claude reviews it. It uses the pinned engine's own DexNav (`src/dexnav.c`, `include/config/dexnav.h`). Every result follows the engine's rules and stays Gen 9 legal.

## Decisions

| Topic | Decision |
| --- | --- |
| How it opens | The native **DEXNAV** Start-menu entry, shown once `DN_FLAG_DEXNAV_GET` is set. The native R-button quick search runs on the registered species. It is not a key item. |
| When it's received | **After Badge 1, in Saltbloom Town**, from an existing NPC on the main path, in a short scene. Sol proposes the NPC, and Claude confirms. It is a survey tool, so Larch's name comes up once, warmly. Older saves past Badge 1 get it from the same NPC. Saltbloom is on the main path and can be reached by Fly once Badge 5 is earned. |
| Hidden Pokémon | **On.** `DN_FLAG_DETECTOR_MODE` is set together with the DexNav, so rustling hidden Pokémon appear while walking, as in Omega Ruby and Alpha Sapphire. The engine's default step count, rate and probability apply. The pinned detector needs a hidden-only table, which Meridian doesn't have. So when a map has none, it falls back to the current land table, or the Surf table while surfing, using that table's species and levels. This is an intentional engine deviation (Claude, 2026-11-30). |
| Search levels | Without them, every search stays at level 0, so egg moves, Hidden Abilities and held items never roll. The engine's per-species array would need about one byte per national species, which is more than SaveBlock 3 can hold. **Use a regional-indexed array instead:** one byte per regional Pokédex entry (181, plus some headroom up to about 200), placed after the first-pickup history in SaveBlock 3. Neither the pickup history (`+0x01`–`+0x6E`) nor the chain (`+0x00`) moves. Show the measured free space in the doc. If the free space doesn't verify, turn search levels off, document that, and tell Claude. |
| Chains | Native chain rules, including the cap of 100 and the reset conditions. The engine's chain shiny boost stays, because it's an official mechanic. |
| Where it's off | **The Safari Zone**: the Clay Ridges Pit Ponds, Ridge Scrub and Kiln Ruins. Hidden or searched battles there would bypass the Safari ball rules, so block both the Start-menu search and the hidden-Pokémon detector. **The Gauntlet**: every Battle Frontier map section. **Scripted scenes**: covered natively, because the Start menu only opens in free movement. Check that the R quick search is also blocked while a script runs. **Maps with no wild table** show the engine's empty result. |
| Species shown | Only species in the current map's encounter tables, by design. Seen or caught display follows the native rules. |
| Save fields | `DN_FLAG_DEXNAV_GET` and `DN_FLAG_DETECTOR_MODE` are permanent flags from a confirmed spare. `DN_FLAG_SEARCHING` must not survive a reload into a stuck state. Use a temporary flag, or clear it on load. `DN_VAR_SPECIES` and `DN_VAR_STEP_COUNTER` come from confirmed spare vars. List all of them in the as-built section. |

## Tests (mGBA, built ROM)

- A search on every land and Surf table in the game. Use the encounter JSON to list the tables, and each table needs at least one successful search through to battle entry. **Fishing stays tied to the rods**, as in ORAS, and the native selector reads only land, Surf and hidden tables (Claude, 2026-11-30). Cast each rod once on a fishing map while a search is registered, to show nothing breaks.
- A chain of 5 or more on one route, then a break, then confirm the reset.
- Search levels go up after battles and survive Save and Continue. The regional index maps correctly at the first and last entries (#001 and #181).
- The hidden-Pokémon detector fires during a walk and does not fire in the Safari Zone or the Gauntlet.
- The Safari Zone and Gauntlet blocks, plus the R quick search attempted during a scripted scene.
- The giver on a new game after Badge 1, and on a legacy save past Badge 3.
- Legacy Continue on every touched map, including pending warps and repeat Continue.

## As built

Nora gives DexNav in Saltbloom after the Shoal Badge. Her survey dialogue and any Great Ball turn-in come first. The gift and detector unlock follow in the same conversation, even if the gauge quest is unfinished or she is still holding the Great Balls.

DexNav opens from Start. In the selector, A searches for the selected Pokémon and R registers a seen species. In the field, R searches for the registered species or reveals a detector signal. Hold A while moving to sneak toward a signal. The selector reads the current map's active land and Surf tables, including night variants. It opens with empty slots on maps without encounter data. Fishing uses the regular rods. The Start menu, R shortcut and detector are unavailable in Safari sessions, the three Clay Ridges reserve maps and every Battle Frontier map section. Field scripts suppress R and detector rolls.

SaveBlock 3 has 1,624 bytes across 14 logical save sectors. The previous ROM used 111 bytes, leaving 1,513 free. The linked ARM build uses 312 bytes with DexNav, leaving 1,312 free. Prior saves from three lineages had zeroes throughout the new range. The sector offsets and checksum lengths are unchanged.

| Field | Location |
| --- | --- |
| Native chain | SaveBlock 3 `+0x00` |
| First-pickup history | SaveBlock 3 `+0x01`–`+0x6E` |
| Regional search levels | SaveBlock 3 `+0x6F`–`+0x137`, with 181 live bytes and 20 reserved bytes. An entry uses its regional number minus one as the array index. |
| `DN_FLAG_DEXNAV_GET` | Permanent `0x897` |
| `DN_FLAG_DETECTOR_MODE` | Permanent `0x898` |
| `DN_FLAG_SEARCHING` | RAM-only special flag `0x4003`. An active signal also closes when the field locks. |
| `DN_VAR_SPECIES` | `0x40FE`, registered species and encounter type |
| `DN_VAR_STEP_COUNTER` | `0x40FF`, detector step counter |

The two permanent flags replace unused Ruby and Sapphire debug flags outside Meridian's trainer banks. The two vars were unused in the pinned engine. Existing map IDs and warp slots keep their assignments.

The detector now starts from free movement when no signal is active. Meridian lacks hidden-only tables, so natural signals use the active land table on foot and the active Surf table while surfing. They use the engine's slot weights and select a level within that slot. The configured 100-step interval, 25% check and 15% hidden-only roll are retained, with the last roll applicable only to a compatible hidden-only table. Like an intentional DexNav search, a signal can appear while Repel is active. This detector fallback is the intentional deviation from the pinned engine. Manual searches keep the engine's chain, level bonuses, shiny rolls and Generation 9 battle configuration.

mGBA controller, flash and linked-ROM evidence is in `.local/qa/sol-p7-dexnav/REPORT.md`.

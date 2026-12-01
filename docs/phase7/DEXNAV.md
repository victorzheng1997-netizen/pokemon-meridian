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

Sol fills this in.

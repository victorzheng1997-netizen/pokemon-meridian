# Copperhold relay HQ layout handoff

These are the relay HQ floors from the approved [Badge 6 zoning](ZONING.md), with gate option A (required). Claude designed the floor plan and the switch puzzle. Neon drafted the tiles from native New Mauville, Stern's Shipyard and Facility assemblies, without cropping any native room. Claude reviewed and accepted both floors. The installable copies are in `.local/qa/claude-badge6/hq/`. Neon's full report, including the assembly sources, every ±1 shift and the BFS per state, is `.local/qa/neon-badge6-hq/REPORT.md`.

| Floor | Size | Tilesets | `map.bin` SHA-256 | Initial state | Links |
| --- | --- | --- | --- | --- | --- |
| 1F turbine hall | 22 × 14 | General + Facility | `7b662dbc…a83cb3` | blast door closed | exit mat (9–10, 13) ↔ Copperhold (44, 19); stairs down (12, 1) ↔ B1F |
| B1F switch floor | 26 × 16 | General + BikeShop | `09018569…eb07b` | blue barrier down, green up, generator off | stairs up (6, 10) ↔ 1F |

Each folder has renders of every state, a `collision-*.txt` for each state, and the `border.bin`.

## The solve

1. **1F:** the player enters at the lobby, walks east through the turbine hall (worker W1 at (15, 6)), then west into the stairwell and down the stairs at (12, 1). The console at (7, 3), read from (7, 4), opens the 3 × 2 blast door at (8–10, 7–8). That's a shortcut back to the lobby.
2. **B1F:**
   - **Path to the button:** from the stairs, walk up the west corridor into room N (worker W2 at (8, 3)). Go east through the lowered blue barrier B1 (13, 2–5), down corridor E, and into room D (worker W3 at (11, 11)).
   - **Green button (17, 12):** pressing it lowers G1 (9, 9–12) and G2 (17, 2–5), and raises B1.
   - **Generator room R:** go back up E and through G2. The guard waits there, then Rusk at (21, 6), the red switch at (22, 6) and the power-log console at (24, 2), read from (24, 3).
   - **Generator:** pressing the red switch turns the 4 × 2 generator on, at (20–23, 2–3).
   - **Neon's BFS:** the stairs stay reachable in every state, so nothing can soft-lock the player. Room R stays closed until green is pressed.

## State changes for Sol's scripts

Neon's report, section 3, has the exact words, collision and behavior for each change:
- 1F blast door: 6 cells;
- B1F green press: 13 cells (B1, G1, G2 and the button);
- generator on: 9 cells (the generator and the red switch).

Use those tables as they stand.

## Claude's review notes (for Sol)

- **Required guard.** When G2 is down, its lower two cells, (17, 4) and (17, 5), are both walkable. A guard at (18, 4) looking left only sees row 4, so the player could slip past on row 5. Keep the guard at (18, 4), but trigger the battle with coord events on (17, 4) **and** (17, 5), the same way scripted Sluice battles work elsewhere, instead of relying on sight. Clear the events with the guard's defeat flag.
- **W1 on 1F has to stay optional.** You enter the hall from the lobby at (15, 10–11), and that's on W1's sight column (x 15). Give W1 a **sight range of 3**, so it watches rows 7–9 only. The player can then step to x 16 and walk past. W2 and W3 sit in rooms wide enough to walk around at the default range.
- **Keep the states on reload.** Reapply the barrier, button, generator and blast-door metatiles from their flags in `MAP_SCRIPT_ON_LOAD` on both floors. Then a Save and Continue in room R, or after opening the shortcut, reloads in the same state. Neon raised this too.
- **Old saves (option A):** when the feed flag is set, or on an older save that is already past the relays, load B1F with green pressed and the generator on, and leave the crew out. Nothing should force a warp.
- **To check in mGBA:**
  - Does the open blast door's frame rim draw over the player at (9, 7)? Neon's doubt 1.
  - Do both generator states read clearly? Native New Mauville barely changes the generator's art, so the red switch and the log line may have to carry the moment.

## Not yet tested

These are drafts on disk only. Sol registers both maps from the batch's reserved IDs, wires the warps and scripts, and drafts the Rusk scene, which Claude then edits. After that, Claude walks the solve, the shortcut, a whiteout and a Save and Continue in each state, and scores both floors.

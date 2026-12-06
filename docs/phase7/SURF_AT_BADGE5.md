# Surf at Badge 5 (Vic, 2026-12-05)

Vic asked for Surf at Wrackford Port, the Gym 5 town, instead of from Iona in Crown Landing after Badge 8. Emerald also gives Surf right after its fifth Gym. It ships in FB31, after FB30.

## Claude's reachability check

`.local/qa/claude-exppass/surf5.py` floods the water the player can reach from any shore at the Badge 5, 6 and 7 stages, across all maps. It lands only where the engine lets a surfing player land: elevation 3, with no object in the way. Then it walks on foot from each landing.

- **No gate is bypassed** at any of the three stages. Copperhold's river runs up into Copperline, but the Copperline footbridge is at elevation 4, so the player can't climb onto it from the water. No layout change is needed.
- **New ground:** small shore pockets in Saltbloom (26 cells), Causeway (11), Tidetop (8), Wrackford (3) and Reedwater Loop (2). None of them holds an item, a trainer or a story event.
- **Water encounters** already run Lv. 24–42 on these maps, so they fit a Badge 5 Surf. The highest slots are Cinder Quay (up to 41) and Wrackford (up to 42). Vic owns those numbers, and they're unchanged.
- Hush Trench, Victory Strait, Ferry Run and the postgame seas are reached only from Crown Landing or later, so early Surf can't reach them before Badge 8.

## The one story gate (Sol)

Today `FLAG_MERIDIAN_SURF_RECEIVED` does two jobs: it means the player has the HM, and it means Iona has cleared them for the trench. Split those jobs.

- **New flag `FLAG_MERIDIAN_TRENCH_CLEARANCE`,** set by Iona in the Chart House. It replaces the Surf flag wherever the meaning is "Iona has cleared you":
  - the Hush Trench Continue reset;
  - the Crown Landing resume cells for Victory Road and the League;
  - the Ferry Office's Lapras gift;
  - any Hush Trench or Victory Strait script check.
- **Harbour patrol gate.** Before clearance, a patrol on the Crown Landing water turns the player back from the Hush Trench seam. Use a native pattern, for example coord events with a short message and a step back, like the Newmoon mist.
- **Iona.** She gives the trench clearance and her log scene, not the HM. Draft her new lines, and I'll edit them.

## Giving Surf (Sol)

- **Renn** gives HM03 Surf in the Wrackford Gym Arena with the Dock Badge and TM03 Water Pulse, and sets `FLAG_MERIDIAN_SURF_RECEIVED`.
- **Saves already past Badge 5,** Vic's included: talking to Renn after the Badge gives the HM if the flag isn't set.
- **Field move.** It stays gated on `FLAG_MERIDIAN_SURF_RECEIVED` (`field_move.c`), so it's usable as soon as Renn gives it.

## Validator and docs

- **Validator (Sol):**
  - `hm_stage` moves from 8 to the Dock Badge stage;
  - the Iona rule becomes a Renn rule, plus a check that the trench gate holds before clearance;
  - Surf reach and the water tables are judged from Badge 5;
  - the availability report follows.
- **Docs (Claude, after the build):** the walkthrough's Dock Badge and Crown Landing sections, the guide's stuck steps, and `VIC_RUN_NOTES.md`.

## Built

- **FB31** (`07f47241`; Claude's wording `a2ececba`). Renn gives HM03 with the Dock Badge, and also on a repeat talk for saves that already have the Badge. Iona's clearance uses the appended flag `0x9B7`, and the old log-match bit migrates to it on Continue. The Crown patrol turns the player back at the trench seam.
- **Final pass (Claude, layout).** Give the patrol a narrow channel. It covers a wide seam today, with two awkward retreat cells around a rock (Sol's note).

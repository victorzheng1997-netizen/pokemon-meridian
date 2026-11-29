# Roadmap

| Phase | Status | Playable acceptance criteria |
| --- | --- | --- |
| 0. Foundation | Local build established | Pin a stable expansion commit, document host and cross tools, generate engine data, compile Meridian, and confirm it boots in mGBA. |
| 1. Playable opening | Opening verified through the Saltbloom Town survey with all three starters. First-time human pacing and original artwork remain open. | The player can start at home, get any one starter, pass Finn on either outcome, capture Pokémon, battle route trainers, heal, use storage, save, and reload. Use an unguided run to evaluate the 20–40 minute opening target. Finish the native-resolution art pass. |
| 2. Core systems | Core systems verified for the playable slice. The published report covers 110 entries through the eighth badge. | Publish and test the regional Pokédex order, encounter coverage by badge, shops, progression flags, reusable TMs, and move relearning. Extend the scripted availability report as new badges and sources become playable. |
| 3. First act | Complete as a playable milestone. See the latest [map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#phase-3-closeout). | Reach and defeat the first three Gym Leaders through the intended routes and dungeons. Finish the first rival rematch and uncover the antagonist's first action. Test early losses, gates, and return paths. |
| 4. Region | Complete, 44/44 (`23648c2`). [Archived checklist](ROADMAP_ARCHIVE.md#phase-4-checklist) | Every main settlement, route, and navigable dungeon is linked. Defeat eight gyms and approach Victory Road. Validate field ability gates and routes back to healing. |
| 5. Campaign | Complete, 27/27 (`529ed40`). See the [Phase 5 checklist](#phase-5-checklist-victor-2026-11-26). | Shut down Sluice's Hush Trench transmitter, see Rayquaza descend at Victory Road, clear the League, and continue a Hall of Fame save. Verify the optional encounter and postgame retry. |
| 6. Postgame | In progress. See the [Phase 6 checklist](#phase-6-checklist-victor-2026-11-29). | Enter a postgame area, find optional legendary encounters, rematch trainers, and play the Gauntlet: all seven Battle Frontier facilities on Gull's Rest Island, with Emerald's mechanics and native interiors, around an original hub (Victor, 2026-11-28). See [the Gauntlet decision](#the-gauntlet-victor-2026-11-28). |
| 7. Release | Planned | Run the final world-polishing pass to bring every map to 9/10. Test complete playthroughs across starter picks, audit art and audio, verify save compatibility boundaries, eliminate reproducible softlocks, and validate a patch round trip on the exact named base. |

## Earlier phases

Phases 1–4 are finished. Their notes and checklists are in the [roadmap archive](ROADMAP_ARCHIVE.md). The headings below keep older links working.

## Phase 4 checklist

Complete, 44/44 (`23648c2`). [Archived checklist](ROADMAP_ARCHIVE.md#phase-4-checklist)

### Existing-map quality gate

Cleared 2026-11-18. The world reached 8/10 on 2026-11-20. [Archived gate](ROADMAP_ARCHIVE.md#existing-map-quality-gate)

### Phase 4 first milestone

Done. [Archived](ROADMAP_ARCHIVE.md#phase-4-first-milestone)

### Badges 5–8 and the League approach

Done. [Archived](ROADMAP_ARCHIVE.md#badges-58-and-the-league-approach) · [Remaining settlements](ROADMAP_ARCHIVE.md#gym-free-settlements)

## Acceptance checks for each stretch

- [ ] Register maps, trainers, heal points, and story flags with save-compatible IDs. Verify older saves and a native Save and Continue through the new gates.
- [ ] Add legal trainer teams and habitat-appropriate encounters under the pinned Generation 9 rules. Update the Pokédex availability report by badge, including any new field encounter methods and evolution sources.
- [ ] Set and test field ability unlocks, pre-unlock blockers, and returns after each unlock. Check both directions of every seam and warp, clinic whiteouts, Gym losses and wins, and any one-time rewards through Continue.
- [ ] Render every new and changed map and inspect mGBA captures of approaches, scripted terrain states, and animation. Run `scripts/validate-content.py` and resolve relevant findings before moving to the next stretch.
- [ ] Walk from a three-badge save through Badges 4–8 to the Victory Road approach in mGBA. Save and Continue at the far end, then verify the return route and healing. Record the tested ROM and any untested branches in [MAP_AUDIT.md](../MAP_AUDIT.md).

## Phase 5 checklist (Victor, 2026-11-26)

Victor confirmed 27 pieces. The count stays fixed, like Phase 4's 44, so progress is comparable. Each piece follows the same gate: built, committed, walked in mGBA and scored 8 or higher.

- **Carried from Phase 4 (4):** Sol's audit and calls; Neon's Day Care test; Finn and Petra balance; the Badge 8 earned pacing runs.
- **Gym curve closer to Emerald (2):** Leaders and juniors; route trainers, wild levels and re-pacing. [Plan](#gym-curve-closer-to-emerald-victor-2026-11-23)
- **Surf (5):** the Surf HM and its unlock; Lapras at Crown Landing; a check of every coast and river Surf opens; Crown Landing's sea exits; Surf and rod tables for all water already built.
- **Hush Trench (4):** the trench sea route; the Drowned Gauge Station; Vane's final battle; the transmitter shutdown.
- **Victory Strait (2):** the crossing once the wind eases; Rayquaza's arrival over the headland.
- **Victory Road (4):** the climb; the Rayquaza encounter and its retry rules; Finn's last battle before the League (added by Victor, 2026-11-26, in the spirit of Wally at the end of Victory Road); the League gate.
- **The League (5):** the League lobby with a clinic and shop; the Elite Four; Champion Iona; the Hall of Fame and credits; continuing after the Hall of Fame.
- **Campaign walk (1):** one earned playthrough from an early save to the Hall of Fame, with Save and Continue at each stop. It also closes the Phase 4 acceptance walk to the Victory Road approach.

**Phase 5 complete: 27/27 (2026-11-29).** The campaign walk passed on ROM `326d570d…` ([review](../MAP_AUDIT.md#claude-review-phase-5-campaign-walk-2026-11-29)). Next is Phase 6, the Gauntlet. G0's hub is already composed, wired and scored. A Vs. Seeker rematch packet is in draft, because Victor wants trainer rematches as in the originals.

## Gym curve closer to Emerald (Victor, 2026-11-23)

Victor wants the Gym Leaders and their juniors more in line with Emerald. Route trainers and wild Pokémon then get rebalanced around the new Gym curve.

- **The gap now.** Meridian's Gym aces are 11, 16, 20, 23, 27, 32, 37 and 44. Emerald's are 15, 19, 24, 29, 31, 33, 42 and 46. So Meridian runs 1–6 levels lower, with the largest gap at Badge 4. Every Meridian Leader has three Pokémon. Emerald's Leaders have four from Wattson on, and Winona and Juan have five.
- **Scope:**
  - Leader levels and team sizes.
  - Junior levels and counts, matched to Emerald's Gym trainers.
  - Then route trainers, wild levels and the [level-curve model](BADGE_LEVEL_CURVE.md), so the experience available before each Gym still reaches it.
- **Standards that still apply:**
  - Gen 9 legality.
  - Legitimate stats, with no stat inflation.
  - Starter parity at the first turn of every pacing target.
  - The full starter × Exp. Share matrix, because this changes progression.
- **Owners:** Sol owns the teams, the balance and the pacing runs. Claude reviews the dialogue and maps the change touches.
- **Timing (Victor confirmed, 2026-11-23):** one balance pass after Phase 4 is finished and before the Phase 7 map polish. Until then, new Badge 7–8 content follows the current curve, so every badge is retuned and re-paced together, once.

## Phase 6 checklist (Victor, 2026-11-29)

Victor confirmed 20 pieces, then added 8 for the postgame story on 2026-11-29, making **28**. Like Phase 5's 27, the count stays fixed from here.
- **Island, G0 (7):** the Harbor map, the Heights map, the ferry and sail scene, the clinic, shop and respawn, the Frontier Pass with its map button off, the lobby exits to the island, and the Ferry Run sea route.
- **Pools and the first facilities, G1 (5):** Gen 9-legal pools, Meridian Pokémon in the pools, the Battle Tower with Iona, the Battle Factory with Corwin, and the Battle Arena with Finn.
- **Dome and Palace, G2 (2):** Sable and Liss.
- **Pike and Pyramid, G3 (2):** Mira and Petra.
- **Rematches (3):** the Vs. Seeker prototype, the route rematches, and the Gull's Rest rematch hall.
- **Checks (1):** the streak and Continue matrix.
- **Postgame story (8):** the Survey Log and gauge clues, the weather and beast trios, Sluice's last cell, the Regi chambers, the Gull's Rest nightmares with Cresselia and Darkrai, Farwater Shoals with the Latis and Manaphy, the rig finale with Finn's tag battle, and Iona's rematch and the survey's end ([zoning](phase6/POSTGAME_ZONING.md)).

Farwater Shoals is optional and isn't counted. The progress graphic is `.local/qa/claude-gate/phase6-progress.html`.

## The Gauntlet (Victor, 2026-11-28)

Victor chose to bring Emerald's Battle Frontier into Meridian's postgame as **the Gauntlet** on Gull's Rest Island. It replaces the earlier single Battle Tower-style facility.

- **Mechanics:** all seven facilities (Tower, Dome, Palace, Arena, Factory, Pike and Pyramid), Battle Points, the exchange corner and the Frontier tutors. Everything runs on the pinned engine's native C, scripts, pools and save block, under the game's Gen 9 rules. There are no new save fields.
- **Maps:** each facility keeps its native lobby and battle rooms, the way the League rooms and the Crown Landing battle hall preview already reuse native rooms. Their exits are retargeted to Gull's Rest. The outdoor hub is an **original** Gull's Rest layout composed from native pieces. It holds the seven facility buildings, the exchange, the tutors, the ferry landing and the rematch base. It isn't a tile-for-tile copy of the Frontier map (AGENTS.md visual standard).
- **Decided in the Phase 6 packet:** the Frontier Brains (Emerald's seven or Meridian leaders); the build order (possibly Tower, Factory and Pike first); and the Battle Pyramid test plan (its random floors carry the most risk).
- **Owners:** Sol wires the facilities and retargets the scripts. Claude composes the hub and reviews it. Neon runs the facility and streak Save/Continue matrix.
- **Timing:** Phase 6, after the League.

## Notes for the final polish pass (Phase 7)

Moved to [Phase 7 polish notes](PHASE7_POLISH_NOTES.md). Add new deferred items there.

# Roadmap

| Phase | Status | Playable acceptance criteria |
| --- | --- | --- |
| 0. Foundation | Local build established | Pin a stable expansion commit, document host and cross tools, generate engine data, compile Meridian, and confirm it boots in mGBA. |
| 1. Playable opening | Opening verified through the Saltbloom Town survey with all three starters. First-time human pacing and original artwork remain open. | The player can start at home, get any one starter, pass Finn on either outcome, capture Pokémon, battle route trainers, heal, use storage, save, and reload. Use an unguided run to evaluate the 20–40 minute opening target. Finish the native-resolution art pass. |
| 2. Core systems | Core systems verified for the playable slice. The published report covers 110 entries through the eighth badge. | Publish and test the regional Pokédex order, encounter coverage by badge, shops, progression flags, reusable TMs, and move relearning. Extend the scripted availability report as new badges and sources become playable. |
| 3. First act | Complete as a playable milestone. See the latest [map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#phase-3-closeout). | Reach and defeat the first three Gym Leaders through the intended routes and dungeons. Finish the first rival rematch and uncover the antagonist's first action. Test early losses, gates, and return paths. |
| 4. Region | Complete, 44/44 (`23648c2`). [Archived checklist](ROADMAP_ARCHIVE.md#phase-4-checklist) | Every main settlement, route, and navigable dungeon is linked. Defeat eight gyms and approach Victory Road. Validate field ability gates and routes back to healing. |
| 5. Campaign | Complete, 27/27 (`529ed40`). See the [Phase 5 checklist](#phase-5-checklist-victor-2026-11-26). | Shut down Sluice's Hush Trench transmitter, see Rayquaza descend at Victory Road, clear the League, and continue a Hall of Fame save. Verify the optional encounter and postgame retry. |
| 6. Postgame | Complete, 28/28. See the [Phase 6 checklist](#phase-6-checklist-victor-2026-11-29) and the [streak matrix](phase6/GAUNTLET_ZONING.md#15-streak-and-continue-matrix-claude-2026-11-29). | Enter a postgame area, find optional legendary encounters, rematch trainers, and play the Gauntlet: all seven Battle Frontier facilities on Gull's Rest Island, with Emerald's mechanics and native interiors, around an original hub (Victor, 2026-11-28). See [the Gauntlet decision](#the-gauntlet-victor-2026-11-28). |
| 7. Release | Locked, 35 pieces, 6 done (1, 2, 3, 6, 7 and 9), with slice 5a done. See the [Phase 7 checklist](#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor). | Run the final world-polishing pass to bring every map to 9/10. Test complete playthroughs across starter picks, audit art and audio, verify save compatibility boundaries, eliminate reproducible softlocks, and validate a patch round trip on the exact named base. |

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

## Phase 7 checklist (proposed by Claude, 2026-11-29; awaiting Victor)

Phase 7 is the release. It turns the [polish notes](PHASE7_POLISH_NOTES.md) into **35 pieces** in five groups. Victor locked 28 on 2026-11-29 and added Fly and the Town Map the same night. On 2026-11-30 he added the story review, the quality-of-life options, DexNav, following Pokémon, and the code and file cleanup. Phase 6 finished on 2026-11-29 with the streak and Continue matrix.

**Decisions waiting on Victor** (gathered 2026-11-29). Phase 7 work starts once these are settled:
1. ~~**The checklist.**~~ **Locked at 35 (Victor, 2026-11-29/30):** build piece 2 split into four (trades, doubles, Safari Zone, diploma with daily events), Fly with the Meridian Town Map was added as piece 6, and on 2026-11-30 Victor added the story review (piece 9), the quality-of-life options, DexNav and following Pokémon (pieces 10–12), the code and file cleanup (piece 28), and the player's guide (piece 34). Piece 30 is Victor's run plus the last fix pass.
2. ~~**Emerald features.**~~ **Decided 2026-11-29:** add NPC trades (8), route double battles (12 pairs), a Safari Zone, a Pokédex diploma and 2–3 daily events. Skip the roaming legendary, Dive, Waterfall, contests, Secret Bases and the Trick House. The audit is in piece 1. Rematches were already covered in Phase 6.
3. ~~**Gift Pokémon.**~~ **Decided 2026-11-29:**
   - **Gifts:**
     - the two starters the player didn't pick, from Larch after Badge 4;
     - one of Treecko, Torchic or Mudkip, offered early (about Badge 2);
     - a Riolu Egg;
     - a Larvitar Egg, as an eighth gift from a new giver, such as a quarry worker on Old Quarry Road or Kiln Road;
     - Beldum from Iona after the League;
     - a Lileep or Anorith fossil, revived at the Bellmouth Museum;
     - Eevee;
     - Lapras, which stays at the Crown Landing ferry office. It remains the only source for regional #124.
   - **Eevee and stones:**
     - Vaporeon, Jolteon and Flareon work: their stones are sold at Cinder and Reedbud.
     - Espeon, Umbreon and Sylveon work through friendship, time of day and a Fairy move.
     - Leafeon and Glaceon cannot evolve yet. No Leaf Stone or Ice Stone exists in Meridian, and the engine's map-based method points at Emerald maps.
     - Shiftry and Vileplume (regional #121 and #131) also need the Leaf Stone. Place both stones under piece 15 or piece 8.
4. ~~**The symbol host.**~~ **Decided 2026-11-29:** the rival hosts, Rowan or Marin, whichever is opposite to the player, using the existing art. They replace Emerald's Scott in the Gull's Rest symbol-reward house. Claude writes the lines ([finding](phase6/GAUNTLET_ZONING.md#15-streak-and-continue-matrix-claude-2026-11-29)).
5. ~~**The human playthrough.**~~ **Decided 2026-11-29:** Victor plays the unguided run (piece 30) once the game is fully built. A last fix pass for bugs and missed features follows, before the release package. The friend's first run is the finished game.
6. ~~**Pokédex questions.**~~ **Decided 2026-11-29:**
   - **(a) Breeding:** keep the Clayturn Day Care, which runs on Emerald's scripts. Test it in mGBA with a normal pair, with Ditto, and with Manaphy to Phione.
   - **(b) Trade evolutions:** use the engine's item-use methods, with the Linking Cord and held-item trade items used directly. Every evolution item must be obtainable in an easy way: sold in a shop, given as a reward, or placed as a visible overworld item, never hidden only. Missing now: Leaf, Dawn and Sun Stones, King's Rock, Reaper Cloth, Deep Sea Tooth and Scale, and Razor Claw. The Dragon Scale also gets an easy source beyond wild held items.
   - **(c) One-save completion:** every regional Pokémon must be obtainable on one save. The unpicked-starter gift covers the starters. The diploma rewards completion, and piece 8 verifies every entry in the ROM.
     - **Victor, 2026-11-30:** After the Hall of Fame, the Reedcross float maker gives the two unpicked Hoenn starters, including Mudkip if it was unpicked. Bellmouth Museum revives the other fossil. The first choices stay available at their original points in the story.
     - **Victor, 2026-11-30:** After the Hall of Fame, the keeper outside the Clayturn Day Care gives one Ditto for breeding. Peta's Eevee remains a one-time gift. Ditto is outside the regional Pokédex.
     - **Victor, 2026-12-01, hidden abilities:**
       - **Starters:** Turtwig and Fennekin always come with their hidden ability, Shell Armor and Magician, on new games. This matches Froakie, which already comes with its hidden ability Protean and gets Battle Bond only on evolving into Greninja. It also covers Larch's later gifts of the unpicked starters; an unpicked Froakie gets Protean but no Battle Bond.
       - **Reedcross Gen 3 gifts:** the player chooses the normal or hidden ability for the first gift and for each remaining gift after the Hall of Fame.
       - **Mudkip line:** its hidden ability becomes Swift Swim, Mega Swampert's official ability, instead of Damp. This is the second approved Gen 9 data exception after Battle Bond, scoped to the Mudkip line.
       - **Who builds it:** Sol, as the first change in piece 13, so the League batches use the final abilities.
7. ~~**Agents.**~~ **Decided 2026-11-29, for now** (Victor regroups as limits and resets change): Sol gets a new thread at the start of the next work session, with one standalone handoff covering the Phase 7 build. Neon's routine Phase 7 jobs are pre-approved once Neon is back around 2026-12-03: walks, pacing runs, the Day Care breeding test, and the item and Pokédex reachability checks. New or unusual Neon jobs still go to Victor. **Update 2026-11-30:** Sol's new thread f809def5 also died with the provider 400, which happens at OpenAI's edge and is not caused by the commands. Victor had Claude take over Sol's Phase 7 pieces. Slices 5a (7ed5ace) and 6a (5e2ab16) are done.
8. **Claude's gap check (Victor, 2026-11-30):**
   - **Badge icons:** keep Emerald's art on the Trainer Card. Victor is fine with it.
   - ~~**Pokédex AREA page:**~~ done in 6c. The habitat glows work on the new Town Map, after fixing a bug that hid every Meridian habitat ([as built](phase7/FLY_AND_TOWN_MAP.md#10-slice-6c-as-built-2026-11-30)).
   - **Weather:** add weather where it fits during the map polish (pieces 17–23). 101 of 139 maps have none.
   - **Acro Bike:** add it only together with Acro rail spots, during the map polish. Otherwise skip it.
   - **Title screen and intro speech:** check both in mGBA during the art audit (piece 25).
   - Sol's gap check came back in thread f809def5.
9. **Sol's gap check (Victor, 2026-11-30):**
   - **Fixes, no decision needed:**
     - the clock is never initialized, so berries and daily resets can't work (fix first, in piece 5);
     - the regional Pokédex list (154 entries) is missing most gift lines, so append them in piece 8 without renumbering;
     - Machop has no direct source (piece 8);
     - Running Shoes, the Repel prompt and the Hall of Fame PC already work.
   - **Victor's calls:**
     - Add a reusable Escape Rope, and allow escaping in every cave where it is safe (pieces 15 and 32).
     - Add the Itemfinder, with hidden items kept as in Emerald. Evolution items are never hidden-only.
     - Add the Wailmer Pail.
     - Skip the full PokéNav.
     - Fly lands at a landmark in towns without a clinic.
     - Every gift line joins the regional Pokédex. The diploma needs everything except the Mythicals.
     - **The Town Map opens straight from the Start menu** (a MAP entry), not as a key item, to save clicks. It uses the same Badge 5 and destination checks if it can launch Fly.
     - Claude renames "SOMEONE'S PC" in the dialogue pass.

**Order:** settle Victor's content decisions first, because new features bring new maps and lines. Then build the features and run the balance pass. The map polish comes after that, so it covers the final content. The dialogue, art and audio passes follow, and the release checks run last on the frozen ROM.

- **Content decisions and new content (12):**
  1. **Emerald feature-parity audit.** Done 2026-11-29.
     - **Already in:**
       - rematches (the Vs. Seeker and the Gull's Rest Rematch Hall) and the Gauntlet's 7 facilities;
       - Emerald's Day Care scripts at Clayturn (breeding untested), tutors at Copperhold and Crown Landing, the Move Deleter and Summary-screen relearning;
       - berry trees, all three rods, the Mach Bike, the Name Rater and Exp. Share;
       - the rig tag battle and the Gauntlet doubles;
       - 13 Legendary encounters plus Darkrai (the six survey-log birds and beasts, the Regi trio, Latias, Latios, Rayquaza and Cresselia), plus the Manaphy Egg and the Lapras gift.
     - **Emerald's counts for comparison:** 4 NPC trades (FireRed and LeafGreen have 9); 7 route twin or couple pairs plus Tate and Liza, and a double battle whenever two trainers spot the player at once.
     - **Victor's picks:**
       - 8 NPC trades, spread across the journey, with some giving a route to trade evolutions (see decision 6);
       - 12 route double battle pairs across 25 route maps, plus a few spots where two trainers spot the player at once;
       - a Safari Zone, a Pokédex diploma and 2–3 daily events on the in-game clock.
     - **Skipped:** the roaming legendary, Dive, Waterfall, contests, Secret Bases, the Trick House, Mirage Island, the Game Corner and the Weather Institute.
  2. **NPC trades** (Sol): 8 trades spread across the journey, some carrying evolution items or trade-evolution species.
     - **Status 2026-11-30: done** (Claude, [as built](phase7/TRADES.md)). They supply Machop and the Gallade, Dusknoir and Kingdra items. Adding trades to the availability report moves to piece 8.
  3. **Route double battles** (Sol, objects placed with Claude): 12 paired trainers across the 25 route maps, plus a few two-trainer sight lines.
     - **Status 2026-11-30: done** (Claude, [as built](phase7/DOUBLES.md)). There are 12 pairs, Route 2 through Hush Trench. Two-trainer sight lines move to the map polish, and Vs. Seeker rematches for the pairs go to Sol (both Victor, 2026-11-30).
  4. **Safari Zone** (Claude composes and scores the maps to 9; Sol does the rules, encounters and wiring).
  5. **Pokédex diploma and daily events** (Sol): the diploma for a full regional Pokédex, and 2–3 daily events on the in-game clock.
     - **Done 2026-11-30** (Sol f2b264b, Claude review accepted with edits). The clock initializes silently on New Game and legacy Continue. Larch awards the regional diploma. Reedbud's nursery, Crown Landing Market and Bellmouth Clinic host the daily events. See [diploma and daily events](phase7/DIPLOMA_AND_DAILY.md).
  6. **Fly and the Meridian Town Map** (Victor, 2026-11-29):
     - **Claude redraws the Town Map** (the region map screen) as the Meridian peninsula from the [north-star map](maps/meridian-region-plan.svg). It is still Emerald's Hoenn art with Meridian names pinned on.
     - **Sol wires Fly:**
       - Fly is given after Badge 5 (Renn, Wrackford Port); Claude suggests the rival hands it over;
       - the field-use unlock moves to Badge 5;
       - each town gets a visited flag and a clinic landing point;
       - each map section is placed on the new map.
     - **Tests:** fly to every town; no flying to an unvisited town or past a story gate; old saves and Continue.
     - **Status 2026-11-30: done.** 6a design, 6b wiring ([as built](phase7/FLY_AND_TOWN_MAP.md#9-slice-6b-as-built-2026-11-30)) and 6c peninsula art, grid and Pokédex AREA fix ([as built](phase7/FLY_AND_TOWN_MAP.md#10-slice-6c-as-built-2026-11-30)).
  7. **Gift Pokémon** (Sol): the eight gifts in decision 3. Each is Gen 9 legal, at or below the curve, uses a one-time flag and has a full-party fallback.
     - **Status 2026-11-30: done** (Claude, [as built](phase7/GIFTS.md)). The regional Pokédex entries for the gift lines move to piece 8.
  8. **Pokédex completion:** the Day Care breeding test and the easy evolution-item sources from decision 6, then an in-ROM check that every regional Pokédex entry can be obtained on one save.
     - **Done 2026-11-30** (Sol d0ce102, Claude review 5af709e). The 181-entry roster preserves all existing numbers. The linked ROM audit verifies an acquisition path for every entry. mGBA checks cover the three Day Care pairings, the postgame gifts, and the regional Pokédex screens. The native diploma's completion check works with the new count. Its Meridian giver and presentation belong to piece 5. See [gifts and regional roster](phase7/GIFTS.md) and [availability](AVAILABILITY.md).
  9. **Story review with Victor** (Victor, 2026-11-30). Victor asked for a story review earlier but never got to weigh in. This is his input session. It runs early, before pieces 2–8 add their story lines (gifts, trades, the Fly handoff, the symbol host), so new lines follow the agreed story.
     - **Claude writes a one-page story summary** of the game as it plays in the current ROM, checked against the built scripts: the main story from Seabell to the Hall of Fame, the rival arc, Sluice and Vane, Rayquaza, and the postgame chapters.
     - **Claude lists the problems:** plot holes, beats that are told rather than shown, characters who drop out, and places where the docs and the ROM disagree. For example, [STORY.md](STORY.md) still names Finn in the beats and has no postgame section.
     - **Victor reads it and decides** what stays, what changes and what's missing.
     - **Changes are sorted:** line changes go to the dialogue read (piece 24); new or changed scenes and events are built before the map polish. STORY.md is rewritten to match.
     - **Done 2026-11-30.** See the [story review](phase7/STORY_REVIEW.md). Victor approved all 11 fixes, and Sol's consult was folded in. STORY.md has been rewritten to the new canon. Every fix uses the lines-only form, so nothing needs staging before the map polish. The fixes and Sol's three postgame lines go to piece 24.
  10. **Quality-of-life options** (Victor, 2026-11-30). These are mostly engine settings.
     - **Fast text by default** for new games. Old saves keep the speed already chosen in Options.
     - **Item descriptions on first pickup** (`OW_SHOW_ITEM_DESCRIPTIONS`, first time only).
     - **Fishing without the Gen 3 timing press:** a bite hooks without the reel-in timing (`I_FISHING_MINIGAME`). Rod tables and odds don't change.
     - **No repeat location banner** when crossing back over the same seam (`OW_HIDE_REPEAT_MAP_POPUP`).
     - **Competitive items in the Gauntlet prize shop:** Mints, Ability Capsule, Ability Patch, and Bottle and Gold Bottle Caps, plus a stat-judge NPC like Emerald's Battle Frontier has. These are official items, so the Gen 9 standards hold.
     - **Tests:** each option in mGBA on a new game and on a legacy Continue, and each shop item used in the field.
     - **Done 2026-11-30** (Sol 5b4f2f5, Claude review accepted with two line edits). Fast text, first-pickup descriptions, automatic fishing hooks and seam banner suppression are in the ROM. The Exchange Corner carries training items, and the existing IV judge offers Hyper Training. See [quality-of-life options](phase7/QOL_OPTIONS.md).
  11. **DexNav** (Victor, 2026-11-30): the engine's DexNav (`DEXNAV_ENABLED`), for searching a route for a chosen Pokémon to help with one-save Pokédex completion.
     - **Design first:** how it opens (Start menu or a registered key item), when it's received, and where it's off (the Safari Zone, the Gauntlet, scripted scenes).
     - Its hidden abilities, egg moves and chains use the engine's own rules. Every result stays Gen 9 legal.
     - It needs a save var or flag from a confirmed spare.
     - **Tests:** a search on every land, Surf and rod table, plus chains, old saves and Continue.
     - **Design done 2026-11-30 (Claude):** [DexNav design](phase7/DEXNAV.md). It opens from the Start menu, is received after Badge 1 in Saltbloom, and is off in the Safari Zone and the Gauntlet. It uses regional search levels. Sol builds it.
     - **Done 2026-12-01** (Sol 19e986d, Claude review accepted as built). Nora grants DexNav after Badge 1. All 45 eligible land and Surf tables reached battle entry in mGBA. The five-win chain, search level persistence, detector, rod casts, access blocks and legacy Continue checks passed. See the [as-built notes](phase7/DEXNAV.md#as-built).
  12. **Following Pokémon, with an Options toggle** (Victor, 2026-11-30): the lead Pokémon walks behind the player, as in HeartGold and SoulSilver (`OW_FOLLOWERS_ENABLED`).
     - **The toggle:** an Options menu row bound to the engine's follower-disable flag (`B_FLAG_FOLLOWERS_DISABLED`), the same way the Exp. Share row works. It defaults to on, and turning it off restores the classic look straight away.
     - **Scripts:** every scene that moves the player gets the follower hidden or moved with it.
     - **Tests:** every cutscene and scripted walk, doors and warps, ledges, Surf, the bike, Fly, the ferries, the Gauntlet, the Safari Zone, large and Legendary sprites, toggling in both directions, old saves and Continue. The softlock sweep (piece 32) also covers both settings.
     - **Done 2026-12-01 (Claude), ROM `c0ea6d23`.** It is on by default, with a FOLLOWER Options row, put away in Gauntlet challenge rooms, and off in the Safari Zone as the engine does natively. Hoenn chat lines are remapped. See the as-built section. The **design and scene audit were done 2026-11-30:** [following Pokémon design](phase7/FOLLOWERS.md). Every species has a native sprite. The engine already handles scripted movement. Followers are put away in Gauntlet facility rooms. Hoenn-only chat lines are remapped to Meridian places.
- **Neon extras, outside the 35 (Victor, 2026-12-01).** These don't change the piece count.
  - **Emerald leftover sweep:** list every leftover Hoenn or Emerald reference in names, region text, items, menus (such as the POKéNAV Start-menu entry) and graphics, with a proposed fix for each. Fixes go to the owner, and Victor decides what stays.
  - **Automatic smoke test:** one QA command run on every new ROM. It covers the validator, legality, legacy Continue samples, seam walks and key scenes.
  - **Text checker:** a QA script for box overflow, typos, capitalization and placeholder lines. It feeds Claude's full dialogue read (piece 23).
  - **Fresh-eyes playthrough:** Neon plays act by act like a new player, with scripted battles, and reports confusion, missed signposts, dead ends and grind walls before Victor's run (piece 30).
  - **Release sweep (proposed 2026-12-05, waiting on Vic):** all three models sweep every map and hunt bugs before the release package, split by lens with two blind reviewers per map. The fresh-eyes playthrough becomes its step 3c. [Plan](phase7/SWEEP_PLAN.md).
- **Balance (4):**
  13. **League balance pass.** Approved parties and starter abilities implemented. On the final ROM Sable passed 19/20 at ace+4 after 4/20 at ace+2, and Iona passed 8/20 at ace+2. Rayquaza stays Lv. 49 before the League and Lv. 70 after the Hall of Fame. Ready for Claude's review. [League evidence and piece 16 follow-up](phase7/BALANCE_PLAN.md#piece-13-recheck-with-final-abilities) · [Starter abilities](phase7/GIFTS.md#starter-abilities-in-piece-13)
  14. **Trainer AI and difficulty.** Leaders and rivals play well, with no stat inflation. **Done, accepted by Claude 2026-12-01** (35a98a80, f4133062, a8649162). Petra alone gets Smart Mon Choices, with no Smart Switching anywhere; she won 16 of 20 at ace+2 on ROM `39215e76…`. Orrin's 0/20 for Froakie was a test-driver fault, not the party: the driver's reserve damage forecast ignored Echoed Voice's ramp and Reflect. With the corrected forecast, Fennekin went 20/20, Turtwig 20/20 and Froakie 10/20 at ace+2, and Froakie 20/20 at ace+4, so Orrin's party stays as it is. The driver fix and the open Petra, pre-Renn and earned-band checks move to piece 16 ([notes](phase7/BALANCE_PLAN.md#orrins-reserve-damage-forecast)).
  15. **Items, shops and money** (Neon, with Sol reviewing mechanics; Victor, 2026-12-01) compared with Emerald: shop stock, TM placement, prize money and hidden-item density. Every evolution item comes from a shop, a reward or a visible overworld item (decision 6).
     - **Base piece done, accepted by Claude 2026-12-01.** Fogwatch Hyper Potion and Revive (5320feb9). Gifts: a reusable Escape Rope from the Saltbloom clinic hiker, a Wailmer Pail from the Route 2 gardener, and a Dowsing Machine from the Lantern survey volunteer. Escaping allowed in 19 dungeon maps (e72a45bc). The trainer-bank flag collision migrated (1039627e). Shared ROM `2a76ed5b…`. Still open: the TM expansion below.
     - **TM expansion (Victor approved, 2026-12-01).** Grow from 10 TMs to 55. All TMs stay reusable (`I_REUSABLE_TMS`).
       - **25 unused Emerald TMs placed** (no engine change): Dig, Facade, Rest, Toxic, Bulk Up, Calm Mind, Shadow Ball, Dragon Claw, Thunderbolt, Flamethrower, Light Screen, Reflect, Rain Dance, Sunny Day, Sandstorm, Taunt, Giga Drain, Psychic, Sludge Bomb, Earthquake, Fire Blast, Thunder, Blizzard, Hyper Beam, Solar Beam. Dead slots stay unplaced: Frustration, Return, Secret Power, Snatch and similar.
       - **20 modern TMs appended as TM51–70** (Sol, `tms_hms.h`; teachables regenerate from Gen 9 data): Thunder Wave, U-turn, Swords Dance, Rock Slide, Volt Switch, Poison Jab, X-Scissor, Iron Head, Drain Punch, Dazzling Gleam, Energy Ball, Will-O-Wisp, Air Slash, Dark Pulse, Flash Cannon, Stone Edge, Play Rough, Dragon Pulse, Nasty Plot, Dragon Dance. Append only, so no item IDs move.
       - **Pacing:**
         - Act 1 gets utility and mid-power moves. U-turn, Swords Dance and Rock Slide are side-route rewards. No Ground move comes before Gemma.
         - Act 2 gets the coverage moves. Thunderbolt is at the Copperhold Relay HQ and Flamethrower at Windbreak's hearth house. The Bellmouth Store gets a utility TM counter.
         - Act 3 gets the big moves. Earthquake and Stone Edge are on Victory Road. The Crown Landing Market gets a TM counter: Fire Blast, Thunder, Blizzard, Hyper Beam, Solar Beam, Play Rough, Dragon Pulse, Nasty Plot and Dragon Dance.
       - **Who:** Neon drafts the exact spots and lines and installs the pickups and counters. Claude reviews. Piece 16 re-paces with the TMs available.
       - **Engine half done, accepted by Claude 2026-12-01** (fd478f43, ROM `80943b8b…`). TM51–70 are appended in order. 50 TM flags are reserved, `FLAG_MERIDIAN_TM_00`–`_49` at 0x40A–0x43B, clear of every trainer bank and checked by the validator. The TM case holds 57 of 64 (55 TMs, plus Fly and Surf).
         - All 45 moves are SV TMs, Toxic included (TM175).
         - The engine's TM compatibility is the union of every official game and learn method, so it's wider than SV's own TM lists. Toxic is the outlier, with 491 extra entries. Evidence: `.local/qa/sol-p7-tms/compatibility.csv`.
         - **Victor chose to keep the union (2026-12-01).** It's written down as an intentional rule in [MECHANICS.md](standards/MECHANICS.md#implementation-rules).
       - **Placement plan approved** (`.local/qa/neon-p7-tms/PLAN.md`). It has 28 free TMs on 28 maps, plus 8 utility TMs at the Bellmouth Store 2F counter and 9 at the Crown Landing Market counter.
       - **Installed and accepted (Claude, 2026-12-01).** Neon's commit 451824b4: 24 TM balls, 4 NPC gifts and the 2 counters. It uses `FLAG_MERIDIAN_TM_00`–`_27`. Shared ROM `1fd4c112…`.
         - The validator passes. In mGBA, every pickup and gift was received, its flag set, and it survived a save, a Continue and re-entering the map. Both counters sold.
         - Not checked: the full-Bag branch, and teaching every TM.
         - Crown Landing prices verified (2026-12-02): Play Rough, Dragon Pulse, Nasty Plot and Dragon Dance (TM67–70) each show and charge ₽5,500 in mGBA on the synced shared ROM `0bb58d53…`. Their prices were set in `68e94cf5`.
     - **Reopened for Act 2–3 and done (Claude, 2026-12-02).** Neon's clinic Mart counters in Wrackford, Copperhold, Highmoor and Coldrun (6a0e8d43, accepted in 00154e7f). Sol's 20 sell-item pickups (₽61,250), Len's Amulet Coin after Badge 4 (3d995add) and two Exp. Candy pickups (fa8793bf).
  16. **Full pacing matrix.** **Done, accepted by Claude 2026-12-02** (f99b1fa4 → c2166d1b). No trainer party changed: Liss, Petra's Walrein and Renn pass with type coverage the player can catch (Magneton, Hariyama, Manectric and Breloom), and the guide teaches those preparations. Carried forward: Orrin vs. Turtwig with Share on at earned levels, and the Share-off wallet (₽0 to ₽32 late on the test route), both checked in Victor's playthrough (piece 30). *(Exp. Share now defaults to on for new games. Victor approved it on 2026-12-01. Sol's d500b337 sets the flag in `NewGameInitData`, and Claude accepted it. Old saves keep their setting. See [Expansion plan item 2](EXPANSION_PLAN.md).)* Every starter in both Exp. Share modes from the start to the Hall of Fame, with starter parity at every target battle. It includes the Renn and Froakie hint and the postgame level bands.
     - **Progress (Claude, 2026-12-02).** Neon runs it on the frozen ROM, and the stages are in `.local/qa/neon-p7-pacing/`.
       - **Stage 1b** (Act 1): route wins rose from 79% to 96% after the fair-player rules for healing and rematches (`docs/phase5/FAIR_PLAYER.md`).
       - **Balance fix:** Sol's `3817bf4a` tuned Lio (Dewpider: Infestation and Sticky Web instead of Bug Bite) and Gemma (Rockruff Lv 14, Rock Throw, no berry).
       - **Stage 1c** (`.local/qa/neon-p7-stage1c/`, ROM `2083ddf9…`, N=20 whole legs for the four stalled lines): Gemma 80/80, Lio 79/80, starter parity 80/80, and no seed hits ₽0. **Act 1 is accepted.**
       - **Stage 2** (Badges 4–6, `stage2/REPORT.md`): froakie-on cleared at the first try, with 40/40 trainers and ₽36,620. fennekin-off stalls at Orrin: 8/20 from the pre-Orrin save at earned Lv. 24 and 20/20 at ace +2 (Lv. 31). That fits the harder Exp. Share off mode, so the party is unchanged. Froakie with Share on before Renn wins 20/20.
       - **Watch items, decide after the break:**
         1. **Share-off money.** fennekin-off hit ₽0 before Tilda and again at Orrin, and benched Hariyama to keep starter parity. Check payouts and the price of healing items (piece 15 economy).
         2–3. **Pip and Walt vs. Fennekin: fixed in `ceefa9dc`** (ROM `9ce22a99…`). Pip's Surskit uses Thief, and Fennekin now wins 19/20. Walt is optional, and his Binacle is now Lv 7 with Pickpocket, so Fennekin wins 12/20. Rill is unchanged. Details are in `BALANCE_PLAN.md`.
         4. **Isla and the Sedge Flats rival are fixed.** Isla now uses Lv. 18 Roselia without an Oran Berry. Turtwig with Exp. Share on wins 17.0/20 and Froakie with it off wins 10.3/20 in the paired trials. Victor accepted Fennekin's harder battle against Lombre as a type matchup. The Sedge rival now uses Lv. 16 Staravia. See the [balance results](phase7/BALANCE_PLAN.md#islas-roselia).
       - **Frozen-ROM continuation (Sol).** Turtwig before Renn won 20/20 at both earned and ace +2. The four requested full-party Share-off ace +4 comparisons all won 20/20. All three Share-on starters reached the Hall of Fame from earned-level wins, with Fennekin continuing from an earlier earned Delphox checkpoint. The 30 Share-on postgame probes passed their guide checks, with Hall Iona on Fennekin requiring ace +4. The original Share-off routes stopped at Renn, Petra and Hush Trench. [Results, checks and original stops](phase7/BALANCE_PLAN.md#piece-16-frozen-rom-continuation)
       - **Guide-level continuation (Sol, accepted).** All three Share-off lines reached the Hall of Fame and verified Continue on the same frozen ROM. All 27 new target handoffs cleared six wins with starter parity. Together with the three earlier Share-on clears, this covers the six-line Hall of Fame criterion under Victor's Share-off grinding rule. Turtwig's Victory Road retry hit ₽0, so the economy watch stays open. [Preparation, results and remaining coverage](phase7/BALANCE_PLAN.md#piece-16-follow-up-e--share-off-hall-of-fame)
- **World polish to 9 (7):** 96 of the 116 rated maps still have at least one category at 8.
  17. **High priority:** Copperhold City, Wrackford Port's north lawn and the Gym tile-pair hits.
  - **Pieces 18–21:** Neon drafts fixes from the deferred list, and Claude finishes, installs and scores them (Victor, 2026-12-01).
  18. **Act 1 maps**, Seabell through Badge 3. **Done, accepted by Claude 2026-12-03:** every Act 1 map and category scores 9. Slice 1 is 329999cf, covering Seabell, Route 1, Lantern, Route 2 and Saltbloom ([review](../MAP_AUDIT.md#claude-review-piece-18-slice-1-seabell-to-saltbloom-2026-12-01)). Sol's relocation is in be757a2b and 80a04c8a. Slice 2 covers Tidetop, Reedbud, Reedcross, Reedwater Loop, Sedge Flats, Cinder Quay and Old Quarry Road ([review](../MAP_AUDIT.md#claude-review-piece-18-slice-2-tidetop-to-old-quarry-road-2026-12-01)). It blocks no walkable cells. Reedwater Loop's pools are rounded and Sedge Flats R is 9 ([review](../MAP_AUDIT.md#claude-review-reedwater-loop-pools-and-grass-2026-12-02)). The outdoor 8s are cleared (2026-12-02): Tidepool Cave's exit and wall stubs (`1e8b5b27`), the Old Quarry Road cove shoreline (`2ad64bb0`) and the Lantern signal lamp in Slateport's monument bed (`2ef1f226`) all score 9. Slice 3 (`6e18ba7b`) rebuilt the three Act 1 Gyms as native Rustboro, Fortree and Lavaridge mazes, with trainers forced where the old floors forced none, and put the Clinics, Marts, Home, Lab and Kiln Shed on their native assemblies ([review](../MAP_AUDIT.md#claude-review-piece-18-slice-3-act-1-gyms-and-interiors-2026-12-02)). Buying and healing passed in mGBA, so the shop and clinic F scores are 9 ([review](../MAP_AUDIT.md#claude-review-act-1-shops-and-copperhold-f-2026-12-02)). The last two 8s, Seabell Town R and Saltbloom Gym R, reached 9 with Sol's reward commit `b332b020` ([review](../MAP_AUDIT.md#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02)).
  19. **Act 2 maps**, Badges 4–6. **Done (Claude) 2026-12-02.** Every Act 2 map, Gym, interior and barge floor now scores 9 in every category. Copperhold City F reached 9 once piece 16's earned pacing was accepted. Slice 1 covers Kiln Road, Foghorn Walk, Wrackyard, Dry Dock, Fogwatch and Clayturn ([review](../MAP_AUDIT.md#claude-review-piece-19-slice-1-act-2-outdoor-maps-2026-12-02)). Slice 2 covers Bellmouth and Wrackford Gyms and the R re-scores after Sol's pickups ([review](../MAP_AUDIT.md#claude-review-piece-19-slice-2-act-2-gyms-and-r-re-scores-2026-12-02)). Neon's barge deck and hold pass is accepted ([review](../MAP_AUDIT.md#claude-review-neon-piece-22-slice-1-salvage-barge-deck-and-hold-2026-12-02)). Wrackyard's terrace ledge is capped ([review](../MAP_AUDIT.md#claude-review-wrackyard-terrace-ledge-2026-12-02)).
  20. **Act 3 maps**, Badges 7–8, Victory Road and the League. **Done, accepted by Claude 2026-12-03.** Every Act 3 map scores 8 or higher in every category ([current scores](../MAP_AUDIT.md#current-scores)), with each change blind-checked by Sol (slices 1–8, `.local/qa/sol-second-check/`). Vic accepted the native-fidelity 8s ([decision](../MAP_AUDIT.md#claude-decision-native-fidelity-8s-accepted-vic-2026-12-03)). The outdoor routes still at 8 (Moor Road, Cloudstep Path, Coldrun Pass and Victory Strait) carry over to the final 9 pass.
  21. **Gull's Rest and the postgame maps.** **Done, accepted by Claude 2026-12-03.** Every postgame map scores 8 or higher, and Newmoon Islet, the salvage rig, Signal Tower 3F and the Rematch Hall reached 9 today. Ferry Run (G 8) and Farwater Shoals (T and G 8) carry over to the final 9 pass, after a side-by-side check against Emerald's own sea routes.
  22. **Interiors and stand-in assemblies** (Neon builds, Claude scores; Victor, 2026-12-01): the shared furniture sets, the barge, the Pump House, the weir, the headframe and the lamps. **Done 2026-12-02.** Three slices were accepted ([barge](../MAP_AUDIT.md#claude-review-neon-piece-22-slice-1-salvage-barge-deck-and-hold-2026-12-02), [12 interiors](../MAP_AUDIT.md#claude-review-neon-piece-22-slice-2-pump-house-shipping-records-and-ten-houses-2026-12-02), [tunnel, weir and quarry pass](../MAP_AUDIT.md#claude-review-neon-piece-22-slice-3-lantern-tunnel-clayturn-nits-and-outdoor-drafts-2026-12-02)). The quarry's timber winch stays. The Lantern lamp draft was rejected, and the lamp moves to Claude's piece 18.
  23. **Frontier Pass map screen**, redrawn for Gull's Rest. **Done, accepted by Claude 2026-12-02** (1e3a2541, private ROM `f3bd2497…`). Sol (Business) drew the Map page from the real Harbor and Heights layouts, and Claude approved the art after one revision, when the houses were redrawn so they no longer read as mushrooms. The art fits the vanilla 144 tiles and palette bank 6. All seven hotspots point at their buildings and use the in-game facility names. The Map button is back. In mGBA all seven descriptions, the return to the field, a Save and Continue, and the Battle Factory lobby marker all pass. Flags, vars and the Frontier record are unchanged. [Report](../.local/qa/sol-p7-frontier-pass/REPORT.md)
- **Words, art and sound (4):**
  24. **Full dialogue read**, aiming for Gen 3 warmth and a distinct voice per speaker, and checked in mGBA. **Done by Claude 2026-12-01**, awaiting Vic's read in piece 30. Claude read every story and NPC line in all 144 maps and rewrote 51 strings, mostly in Act 1, where the voice was flattest: June, Larch, the rival, Nora, Gemma, Isla and Tilda. Speakers stayed distinct, and no line changes a flag, branch or item. A casing sweep made BADGE, GYM, LEAGUE, ELITE FOUR and CHAMPION uppercase in 19 more strings, in the Gen 3 style. ROM `9630402c…`, and the validator passed 144 maps. In mGBA, the revised Windbreak and League Gate lines show with correct wraps and page breaks. Hale's pre-battle line wasn't seen because the fixture save had already beaten him; that edit only changes casing. Drafts and tools are in `.local/qa/claude-p7-dialogue/`.
  25. **Art audit:** the native-resolution art pass and the original artwork left open from Phase 1. **Done, accepted by Claude 2026-12-03** (88a6b934, 2eac1f0d, eca84701, fe6ce61c, 1f2f7ce1; [audit](phase7/ART_AUDIT.md)). 25 items: 12 already OK, 13 fixed. Larch's Lab furniture was rebuilt, the intro text was fixed, and Sol's sweep removed the Hoenn text. Vic's decisions: native portrait pairs (Isla/Greta, Iona/Winona, Liss/Lucy, Petra/Glacia, Larch/Birch's field sprite), the Rayquaza title and opening movie kept, and Ash-Greninja's native back sprite. Shared engine ROM `0e1d6d23…` matches Sol's verified build, and the smoke test passes.
  26. **Music, sound and seams, as in Emerald:**
     - every area uses the kind of track Emerald uses for that kind of place;
     - spread out the overused tracks (Slateport 14 maps, Victory Road 12, the Aqua and Magma hideout 6) with Emerald tracks not yet in use;
     - check encounter and battle music by trainer type, including any villain crew, the Frontier Brains, and special Legendaries and Mythicals;
     - tracks change cleanly at seams, doors and scenes;
     - sound effects and cries stay the engine's own.
     - Claude proposes a track for each area, and Victor approves or swaps them before they lock.
     - **Map tracks locked (Victor approved, 2026-12-01).** 12 changes to 24 maps, all Emerald tracks:
       - towns: Lantern Town → Oldale, Reedcross → Petalburg, Fogwatch → Verdanturf, Windbreak → Fallarbor, Gull's Rest → Battle Frontier;
       - routes: Tidetop → Route 101, Coldrun Pass → Route 122, Ferry Run and Farwater Shoals → Route 120;
       - interiors: Pump House → Mt. Pyre, Drowned Gauge B1F → Cave of Origin, Copperhold School → Trainer School, Chart House → Lilycove Museum.
       - Slateport drops from 3 places to 1, Route 119 from 6 to 4, and the hideout track from 3 to 2. Victory Road stays on the League rooms, as in Emerald.
       - Reedwater Loop keeps Route 119: `MUS_ROUTE118` is Emerald's placeholder that plays the Route 110 or 119 track depending on position, not a track of its own.
       - mGBA checked the arrival track on every changed map and both directions of every walkable seam. Evidence: `.local/qa/claude-p7-music/music-check.log`.
     - **Battle and encounter music approved (Victor, 2026-12-01; Sol reviewed the source).** All Emerald tracks. Plan page: https://claude.ai/artifact/RHonS3JaX2rKGYag7VofsM. Sol installs, Claude checks in mGBA.
       1. **Jingles by trainer type** follow Emerald's choice for each type: 153 ordinary rows. Only the `Music:` field changes, on every rematch row too, and headers, order and classes stay.
       2. **The Sluice crew** (33 rows) gets the Aqua jingle, and `TRAINER_CLASS_SLUICE_WORKER` joins `MUS_VS_AQUA_MAGMA` in `GetBattleBGM`. The Rig multi-battle gets the grunt theme and no new scripted cue.
       3. **Vane:**
          - `trainerbattle_no_intro` gains an optional trailing music argument, and Vane passes NO_MUSIC.
          - `playbgm(MUS_ENCOUNTER_AQUA)` plays before both his first speech and his retry speech.
          - `GetBattleBGM` checks for `TRAINER_MERIDIAN_VANE` in the regular-trainer branch and returns `MUS_VS_AQUA_MAGMA_LEADER`. His class stays Gentleman.
       4. **Leaders play no jingle**, which takes NO_MUSIC on 16 calls:
          - the seven Gym leaders that lack it (Isla, Tilda and Orrin keep their won pointers; Halda, Corwin, Renn and Petra get an explicit `NULL, NO_MUSIC`);
          - all eight Gull's Rest Hall leader copies;
          - Hall Iona.
          - Claude's call: the rule covers rematches too.
       5. **Darkrai** joins the Deoxys case in `BattleSetup_StartLegendaryBattle` (`MUS_RG_VS_DEOXYS`, Blur transition).
       - **Kept:**
         - a mixed two-trainer double uses opponent A's battle theme, the engine's rule;
         - League Iona's and the E4's scripted cues stay unless the audio check finds a flash.
       - **Installed and accepted (Claude, 2026-12-01).** Sol's commit 68e94cf5, ROM `9367b176…`. Every check below played the expected tracks in mGBA, with each track change recorded from the first line of dialogue to the battle. Evidence: `.local/qa/claude-p7-music/battle-music.log`.
         - **Leaders, no jingle:** Renn (no won pointer) and Isla (won pointer) go from the Gym track to the Gym Leader battle. Gemma's Gull's Rest rematch goes from the Hall track to the Gym Leader battle.
         - **Jingles by type:** Picnicker Girl, two Fishermen Hiker, Cooltrainer Cool and Expert Intense, each followed by the trainer battle.
         - **Sluice crew:** a Sluice grunt plays the Aqua jingle, then the Aqua/Magma battle. The Rig multi-battle with Marin as partner plays the Aqua/Magma battle.
         - **Vane:** his first approach and his retry both play the Aqua jingle, then the Aqua/Magma leader battle.
         - **Darkrai** plays Deoxys's battle theme.
         - **Older saves:** they continue normally, including two saves from before the migration, and a save from after the shutdown loads a silent B2F.
         - **Not seen in play:**
           - the map music returning after Vane's battle ends (the scripted player couldn't finish the fight; the jingle is played without being saved, so the map's own track should come back);
           - the Rig with Rowan as partner, and a double with two separate trainers (Sol checked both in its no-screen run);
           - cutting the power (that code didn't change).
       - **mGBA sign-off covers:**
         - a rematch;
         - a double with two separate trainers;
         - a Gym leader with a won pointer and one without;
         - a Hall leader;
         - the Rig with each partner;
         - Vane's first approach, his retry, the return trip and the cut-power silence;
         - Darkrai and one unchanged survey Legendary;
         - a legacy Continue.
  27. **Ending and credits:** the Hall of Fame, the credits and the return afterward.
     - **Done, accepted by Claude 2026-12-01** (46736255, 00ae8ace; ROM `92c13780…`). Evidence: `.local/qa/sol-p7-ending/`.
       - **Credits:** the Meridian pages now fit MUS_CREDITS. THE END lands 137 frames before the music ends, against 126 upstream.
       - **Checked in mGBA:**
         - the Hall of Fame record, with all six Pokémon, nicknames, levels and OT;
         - the Meridian pages and all three starter slides;
         - the rival art in both bike pairings;
         - a second clear adding a new entry;
         - an older Champion save reaching the postgame.
       - **New: the Champion nurse line at the Crown Landing Clinic.** It shows only in chapter 0 and points to Larch, then the ferry.
       - **New: Larch gives the Survey Log before any pending starter gift**, which was checked with a full party and a full PC.
       - **Intentional difference from Emerald:** a repeat clear skips the credits.- **Cleanup, release checks and the guide (8):**
  28. **Code and file cleanup** (Victor, 2026-11-30). This runs once the content is final, after piece 27 and before the release checks, so the checks test the cleaned game.
     - **Code:** dead code in the engine patch, unused flags and vars, temporary test hooks. IDs, flags and anything old saves rely on stay as they are.
     - **Scripts and data:** unused map scripts, leftover placeholder text and objects, and `scripts/qa/`.
     - **Docs:** fold the phase docs and archives into a final set that matches the game.
     - **Slice 1 accepted by Claude (2026-12-03)** (a2528bdd, 17ce1fab; [report](../.local/qa/sol-p7-piece28-slice1/REPORT.md), local only). The release-scout items below are fixed. In release builds the AI-vs-AI flag compiles to 0, the Fogwatch questionnaire is blocked, and the three LTO warnings are gone. The dev-save migrations and their tests are retired, while IDs, flags, vars, map groups, layouts and special slots are unchanged (identifier check). Dev ROM `fc455948…`, release ROM `283ae475…`. The patch round trip matched byte for byte, availability is 181/181, and the escape checker finds 0 trapped states. **Slice 2 accepted by Claude (2026-12-03)** (c77b9edf, ccfc1b4b, fbe9e452). An audit of the entry points found no orphan scripts, placeholder objects or dead map events. Two single-use Barge Hold helpers were inlined with the same behavior. One one-off progression probe moved to `scripts/qa/archive/`. Rusk's post-restoration line stays because it is reachable. Dev ROM `fd12dcdf…`, release ROM `f5e2a659…`, with all slice 1 checks passing again. **The code and scripts are done. Folding the docs is still open (Claude, last, before piece 35).**
     - **Docs fold plan (Claude, 2026-12-03; run after piece 30's fix pass, so the fold isn't churned).** There are 84 build packets in 15 folders, with about 200 inbound links.
       - **Keep as the final set:** `README.md`, `AGENTS.md`, `MAP_AUDIT.md` (current scores and the latest reviews), `MAP_AUDIT_ARCHIVE.md`, and in `docs/`: `GAME_DESIGN`, `STORY`, `REGION_PLAN` (with `maps/`), `WALKTHROUGH`, `AVAILABILITY`, `TECHNICAL_ARCHITECTURE`, `TEST_PLAN`, `MAP_QA_TECHNIQUES`, `ROADMAP` (with its archive), `DEV_LOG` and `standards/`.
       - **Move to `docs/systems/`** (one reference per shipped system): the balance plan, save compatibility, the softlock sweep, the Safari Zone, gifts, followers, Fly and the Town Map, the text checker, the art audit, Kyogre and Groudon, and the campaign walks.
       - **Move to `docs/archive/` with `git mv`**, so history is kept: the build packets in `badge5–8/`, `pilot/`, `sideroutes/`, `lantern/`, `lanterntunnel/`, `pumphouse/`, `reedcross/`, `slice5/`, `tidetop/` and the phase 5–7 zoning and wiring docs. Also archive the superseded plans: `BADGE_LEVEL_CURVE_ARCHIVE`, `REED_PACING`, `PHASE7_POLISH_NOTES`, `CONTENT_TRACKER`, `EXPANSION_PLAN`, `GYM_FREE_SETTLEMENTS` and `SETTLEMENT_IMPLEMENTATION_PLAN`.
       - **Links:** a script rewrites every moved path, and a link check must find 0 broken links. `AGENTS.md` links to several moved files, so its link edits need Vic's OK at the time.

     - **Sol's release scout (2026-12-02):**
       - Gate the AI-vs-AI QA path in release or clear its flag on load. The battle controller still reads it under `RELEASE=1` if a development save carries the bit. Engine references: `include/constants/flags.h:767`, `include/config/battle.h:286`, `src/battle_controllers.c:59,296`.
       - Remove the inherited questionnaire from Fogwatch Shop (0, 4) or block its interaction in the event layer. The prompt opens from (0, 5) in mGBA. Engine references: `src/field_control_avatar.c:525`, `data/scripts/questionnaire.inc:27,43`.
       - **Release LTO notes:** Colosseum multiboot declaration mismatch (`src/intro_frlg.c:249`, `include/multiboot_pokemon_colosseum.h:4`), Faraway Island Mew return-type mismatch (`include/faraway_island.h:4`, `src/faraway_island.c:46`), and an overread warning in the legacy Mystery Gift client (`src/mystery_gift_client.c:102`, `src/mystery_gift_scripts.c:13`).
  29. **Scripted campaign walks**, one per starter, from the start through the postgame. **Done, accepted by Claude 2026-12-03** (Sol, f3e77fd1 → 1446b65f, ROM `59a2e141…`). [Results](phase7/CAMPAIGN_WALKS.md)
       - Turtwig and Froakie went from New Game to the Hall of Fame (8:52 and 8:37 on the in-game clock) and through the postgame, including the Kyogre and Groudon catches. All 24 badge checkpoints passed Save and repeat Continue.
       - Fennekin's earned chain stalled at Anvil after entering the League with ₽0 and no medicine left after Mira. No party changed. The retest from the same save with the §7 kit passed every seat: Mira 20/20, Anvil 14/20, Sable 20/20, Liss 20/20, Iona 16/20, with Delphox tied for highest level throughout.
       - **Carried to piece 30:**
         - **Economy watch:** Fennekin whited out 8 times and lost ₽34,716, against 4 whiteouts and ₽7,368 for Turtwig.
         - **Magician Everstone trap:** Fennekin's Magician stole an Everstone from a wild Roggenrola in Tidepool Cave. Roggenrola holds one as its common item. Fennekin then stayed unevolved to Lv. 58, which also weakened that chain. **Warned in FB87 (Claude, 2026-12-10, Vic's call):** a Pokémon that reaches its evolution level while holding an Everstone now gets a line saying it can't evolve, after a battle level-up and after a Rare Candy. The guide's Fennekin and Roggenrola pages carry a tip. Roggenrola's held item is unchanged. The money watch was closed with no change (Vic: the bots' team choices caused the losses).
  30. **Unguided human playthrough** by Victor, on the fully built game, followed by a last fix pass for bugs and missed features.
  31. **Save compatibility:** old saves at each phase boundary, including pending warps and repeat Continue. **Done, accepted by Claude 2026-12-03** (d70a1d5d, 16dbe587, [report](phase7/SAVE_COMPATIBILITY.md)). Vic's clean save break (2026-12-02) turned this into a save-ID lock plus a carry-over harness. `scripts/qa/save_lock.py` generates `phase7/save_lock.json` from the built ELF: flags, vars, trainers, maps, warp slots, object IDs, specials, the Dex, TM and rematch indexes, 18 save structures and the flash budgets. It rejected a rebuilt flag swap. Carry-over between two dev ROMs in mGBA passed, as did current-build Continue: pending coordinate, pending warp slot, repeat Continue and Farwater postgame. **Freeze the lock on the `RELEASE=1` candidate, then replay the candidate's saves on each fix build (piece 35).** **Claude's code review (2026-12-03), follow-ups before the release candidate:**
     - Lock each map's walkability. A post-RC fix to a layout's collision could leave a saved player standing inside a wall, and the lock covers layout IDs but not collision.
     - Make the carry-over compare story vars (and ideally PC boxes) as well as flags.
     - Optional: let a `FLAG_UNUSED_*` be renamed at the same value without a lock rewrite.
     - **All three are done** (Sol, dfa36264). The lock now covers collision and elevation for 673 maps and passes same-value `FLAG_UNUSED_*` renames. The carry-over test now compares the vars bank and all 14 PC boxes.
     
     Checked and fine: the Dex append room is 201, so piece 36's #182–183 fit without a save-structure change. Spare flash is SaveBlock1 304 B, SaveBlock2 84 B and SaveBlock3 1,312 B.
  32. **Softlock sweep:** every gate, scene, whiteout return and one-way drop. **Done, accepted by Claude 2026-12-02** (4ac2a675 → 7f2471c1, [report](phase7/SOFTLOCK_SWEEP.md)). A directed escape checker over 38 story snapshots finds 0 trapped states. mGBA covered all 13 heal points, whiteout from all 45 regions, every required battle and blocker loss with retry, the Gym puzzles, Drowned Gauge, the reserve, the ferry and coast, Victory Road, the Hall of Fame, all 28 Gauntlet loss and retirement cases (with Pyramid wild losses), 20 HQ switch cases, 122 survey outcomes and the expanded Coldrun, each with FOLLOWER on and off. No defect was found. The frozen release-candidate replay is a named piece 35 item (`scripts/qa/replay-softlocks.sh`).
  33. **Patch round trip** on the exact named base. **Done, accepted by Claude 2026-12-01** (976f769f). From tag `expansion/1.17.2` (`79dd4369…`) in pristine clones, `meridian.patch` applies strictly (zero fuzz, five hunks at small offsets) and rebuilds ROM `92c13780…` and ELF `43b63480…`, byte for byte with the shared build. The patch now also records the two shared-engine inputs it lacked: Ash-Greninja's 56 × 56 back sprite and the inherited 17-byte Stern's Shipyard 2F border, which is kept verbatim so the link layout matches. Steps are in [Rebuild from scratch](TECHNICAL_ARCHITECTURE.md#rebuild-from-scratch). Re-run the round trip on the final ROM before release (piece 35).
  34. **The Meridian player's guide** (Victor, 2026-11-30; Neon owns it from 2026-12-01). A full, high-quality guide in the spirit of Bulbapedia, with interactive pages, charts and graphs. It's written on the frozen ROM, after the release checks, so every number matches the game.
     - **Data straight from the game.** A script reads the game's own data (species, learnsets, encounter tables, trainers and their parties, items, shops, TMs and maps) and generates the pages. No number is typed by hand, and the script is rerun if the ROM changes.
     - **Pages:**
       - a Pokédex entry for each Pokémon, with base stats as a chart, types, abilities, its evolution line, learnsets and where to find it, by method and time of day;
       - every route and town, with a rendered map, encounter tables, trainers, items and a link to the next stop;
       - Gym Leaders, the Elite Four, Iona, the rival, the Gauntlet's Brains and rematches, with full parties;
       - items, TMs, shops, gifts, trades and daily events;
       - a type chart, the level curve and the Pokédex completion checklist.
     - **The walkthrough:** the main story from Seabell to the Hall of Fame, then the postgame chapters. Claude writes it from the story review and Victor's playthrough.
     - **Interactive:** search, filters (type, route, method, badge), sortable tables, clickable maps, and a spoiler toggle that hides story beats, Legendaries and the postgame until the reader opts in.
     - **Format:** a static site of plain HTML that opens offline in a browser, so it goes in the release zip. Victor can also have a private claude.ai copy.
     - **Who:** Claude leads the design, the walkthrough and the final edit. Sol writes the data extractor, since Sol owns the trainer and encounter data. Neon spot-checks pages against the game in mGBA. Victor reviews it before it ships.
     - **Generator accepted (Claude, 2026-12-01).** Neon's commit 0842901e reads every compiled table from the built ROM and ELF through `scripts/guide/rom.py`. Source files now supply only prose, events and map layouts. The built-in checks pass: no zero stats or powers, spot values match, 55 TMs plus 2 HMs, both counters, and the Gen 9 type chart. Claude rebuilt it on `9367b176…` and every check passed. Hand checks also matched: Torterra and Greninja stats, Flash Cannon, Earthquake, and the ₽5,500 counter prices. Neon clicked through search, the spoiler toggle, the map lightbox and the checklist export.
       - **For the final-ROM rerun:**
         - Item descriptions joined from wrapped lines leave a stray space ("snow-and- wind" for Blizzard).
         - The Froakie line's page should note the starter-only Battle Bond exception.
         - The charts page filters and phone widths haven't been clicked through yet.
         - The walkthrough opens with a short **Exp. Share** section (Victor, 2026-12-01): on by default, what it does, how to switch it in Options, and that off is the harder mode with Leaders tuned to need preparation. **Written 2026-12-01** at the top of `docs/WALKTHROUGH.md`.
       - **Coverage pass accepted by Claude (2026-12-03)** (cad5af55, ROM `7d542ebb…` at `c1ee2571`). The guide covers 181 regional Pokémon plus 4 forms, 65 locations with rendered maps (the new Coldrun and all side routes included), 50 boss entries among 204 trainers, 17 marts, 55 TMs and 2 HMs, 39 hidden items, 28 gifts, 8 trades and 3 daily events. The three follow-ups above are closed (phone width checked at 375 px). All 10 mGBA spot checks matched. **Final rerun:** `.local/venv/bin/python3 scripts/build-guide.py` on the frozen `RELEASE=1` build. **Walkthrough done (Neon, accepted by Claude 2026-12-03)** (29eff439…14763ca0, checked on ROM `59a2e141…`). Vic moved it to Neon. It covers the whole game: 12 open sections from Seabell to Crown Landing, plus the side routes and gifts, and 10 sections behind the spoiler toggle, from Hush Trench through the League and all six postgame chapters. A `<!-- spoiler -->` marker gates them. Claude's review pass: bold and bullets now render, Windbreak sits between Copperline and Highmoor in the location order, the dex check expects 183, and the intro and Rayquaza retry lines were edited. Claude cross-checks it against Sol's piece 29 campaign walk once that lands.
       - The piece stays open until the guide is regenerated on the final ROM.
  35. **Release package:** a private zip with the game, mGBA, the player's guide and a START HERE guide for one M1 Pro Mac. **Run the per-build smoke test** (`scripts/qa/smoke.py`, about 10 s, accepted by Claude 2026-12-03, 5b9c6f32, [report](phase7/SMOKE_TEST.md)) on the candidate and every fix build. **Freeze the save lock** on the candidate and replay its saves on every fix build ([commands](phase7/SAVE_COMPATIBILITY.md#piece-35-release-candidate-carry-over)). **Build it in release mode** (`RELEASE=1`). Dev builds turn on the engine's debug menus (R + Start in the field, Select in battle), which can set any flag and break a save. Confirm in mGBA that both menus are gone. After release, back up `.local/` (about 14 GB) to Google Drive and trim the Mac copy.
     - **RC1 (Sol, accepted by Claude 2026-12-03).** `RELEASE=1` build from `7a610ae0`. ROM `938508d4…`, ELF `02974835…`. The frozen play copy, checksums and save lock are in `.local/rc1/`. Smoke, content validation (155 maps) and trainer legality passed. Both debug inputs are inert. The save lock is frozen and matched the tracked file. Carry-over fixtures in `.local/rc1/saves/`: Brackish early, Quarry Deep postgame, and two pending Fogwatch saves. All four passed re-save and repeat Continue. Collision and elevation changes now need Vic's OK. [Report](../.local/qa/sol-rc1/REPORT.md)
     - **Early package for Vic's friend (Claude, 2026-12-10, Vic's go).** Built from FB87 before the final release, so saves are protected the same way as Vic's (carry-over on each fix build, using the friend's latest `.sav`). `scripts/release/make-package.sh full|update` builds the zip from a RELEASE=1 ROM, the guide and the launcher app, and never includes a `.sav`. START HERE now covers updates (quit first, keep the `.sav`, walk out and back in), in-game Save over save states, and bug reports (what, where, screenshot, `.sav`). Checked: a fresh unzip has the right ROM and guide, the app and nested mGBA pass `codesign --verify --strict --deep`, the keys install on a fresh config, and the unzipped launcher opens the packaged ROM in mGBA. Not checked: Gatekeeper on a Mac that downloads it, which only the friend's Mac can show (START HERE covers Open Anyway).
     - [x] **Launcher keys (Claude, 2026-12-05).** On first launch, `Play Pokémon Meridian.app` gives mGBA Vic's keyboard layout: WASD to move, O = A, P = B, Q = L, E = R, Return = Start, Backspace = Select. It writes the keys only when `~/.config/mgba/config.ini` has no keyboard section yet, so a player's own bindings stay. Source: `scripts/release/launcher/main.swift`. Rebuild with `scripts/release/build-launcher.sh <app>`. Checked on a fresh config: mGBA loads the section and keeps it on exit, and Vic's own config is untouched. The START HERE page should list the same keys.
     - [x] **Frozen release-candidate softlock replay.** Done on RC1 (Sol). No softlock in the replayed cases: 40 escape states with 0 suspect cells, 52 whiteouts, 90 regional probes, 36 required scene losses, 38 blocker restarts, the Gauntlet, the survey under both follower settings, the Relay HQ switches, and the Kyogre and Groudon gates. Still open: the carry-over replay from RC1 to the first fix build. Regenerate the gate, scene, whiteout and one-way traversal inventory from the frozen `RELEASE=1` build. Replay the native batches on that same ROM, including both FOLLOWER settings and repeat Continue. Archive the ROM and ELF hashes with the findings. [Commands and evidence checklist](phase7/SOFTLOCK_SWEEP.md#piece-35-frozen-release-candidate-replay)
  36. **Kyogre and Groudon** (Victor, 2026-12-03; **approved** the same day; **done 2026-12-03**: wiring 7c4be15c, lines and scores by Claude). An optional postgame coda, chapter 6 "The old pair". Kyogre is in a sealed sea cave off Hush Trench, and Groudon is in a hot cavern under Old Quarry Road. Both are Lv. 70, both are added to the regional Pokédex as #182–183, and there is no Primal Reversion. It lands before piece 29. [Zoning packet](phase7/KYOGRE_GROUDON.md)
     - **IDs reserved** (Sol, d0b3cae3). The maps are MAP_MERIDIAN_TRENCH_HOLLOW (75.153, layout 921, General + Cave) and MAP_MERIDIAN_QUARRY_DEEP (75.154, layout 922, General + Lavaridge), both 20×18 placeholders. Flags 0x2A6 and 0x2A8–0x2AB, Survey Log gauge bits 0x0100 and 0x0200 on VAR 0x40FB, and Dex #182–183. Availability is 181/183 until the catches are wired. Then Sol wires them.
     - **Layouts composed** (Claude, a0775ef9). Trench Hollow builds around Marine Cave End's pool, mirrored and widened: Kyogre at (9,8), the trigger at (9,12) and the exit mat at (13,16). Quarry Deep builds around Terra Cave End's lava: Groudon at (9,8), the trigger at (9,12) and the exit mat at (3,16). Quarry Deep moved to General + Cave for the native lava.
     - Entrances: the Hush Trench shelf islet at (27,22) opens to Granite Cave's mouth, and the Old Quarry Road face at (38,9) opens to the Lantern Tunnel mouth. Before chapter 6 each stays closed in the layout, and the setmetatile opens it. The unsafe-ground sign is at (40,10). Wiring went to Business Sol.

**Owners:** Claude leads, writes the briefs, takes the story review, the map polish (pieces 17–23), the dialogue read and the art audit, and gives every sign-off. Sol takes features, gifts, the Pokédex, balance, items and the patch round trip. Neon (back around 2026-12-02, with each job approved by Victor) takes pacing runs, campaign walks, the softlock sweep and save matrices. The progress graphic is `.local/qa/claude-gate/phase7-progress.html`.

## Playtime estimate (Claude, 2026-11-30)

No one has timed a real playthrough yet. The campaign walks were scripted. This estimate comes from the game's size compared with Emerald: about 190 trainers against Emerald's 300+, 139 maps, and a Champion in the low-to-mid 50s.

| Part | Estimate |
|---|---|
| Main game to the Hall of Fame | about 15–22 hours on a first run that fights most trainers. Emerald usually takes about 25–35. |
| Postgame story (the five chapters) | about 5–8 hours |
| The Gauntlet's 7 facilities and the rematch hall | open-ended. One clear of each is roughly 5–10 hours. |
| Pokédex completion | a few hours more |
| **Total** | about 20–30 hours for both stories, and 40+ for everything |

Phase 7's additions (doubles, the Safari Zone, trades, gifts and daily events) add an hour or two. **Victor's playthrough (piece 30) replaces this with a measured number** from the Trainer Card clock, logged at each badge. If the main game comes in well under 15 hours, the routes are still too thin.

**Measured so far (updated 2026-12-06).** Vic plays at normal speed and fights every optional trainer. His Trainer Card read 2h15m at Badge 1 and 5h30m at Badge 4. At that pace the main game projected to about 12 to 16 hours, so Vic approved the [length pass](phase7/LENGTH_PASS.md) for Badges 5 to 8 (built in FB14 to FB19, about +1.5 to 2.5 hours). The eight Gym redesigns (FB22 to FB29) add more walking and juniors. The current projection is about 15 to 19 hours to the Hall of Fame, inside the target. His times at Badges 6, 7 and 8 go in the [run notes](phase7/VIC_RUN_NOTES.md) as he reports them.

**Measured: Hall of Fame at 17:36 (2026-12-08, [run note 82](phase7/VIC_RUN_NOTES.md)).** That is a developer's run: Vic knew every route and puzzle, built his team from Pokémon he already wanted without hunting for them, never had to grind (the level curve was tuned to his team as he went), and got a Salamence by save edit before Victory Road. A first-time player who catches a team, explores, reads the story and loses a few battles should land at about **22 to 28 hours** to the Hall of Fame, inside Emerald's usual range.

## Expansion idea (Victor, 2026-11-30)

Victor asked about an expansion: a brand-new map with new trainers, new Pokémon and a new story. **Status: idea only.** Nothing is scheduled. It would be its own phase, after Phase 7 and the friend's release.

**It fits in this ROM.** The built ROM uses about 26 MB of the GBA's 32 MB, which leaves about 6 MB. Most of what's used is the engine's full national Pokédex, not Meridian content:
- **Cries: about 9 MB**, for every species in the engine (about 1,500 forms);
- **Pokémon art: about 6 MB**, again for every species;
- music instruments about 1 MB, graphics and tilesets about 1.5 MB, maps about 1 MB (including Emerald's unused Hoenn maps), fonts about 0.4 MB, and the engine code.

Meridian uses only a few hundred of those species, counting the regional Pokédex, the gifts, the Legendaries, the Gauntlet pools and the trainers. The engine can switch off unused families (`include/config/species_enabled.h`) without changing species IDs, which would free roughly 10 MB. That isn't needed now, because ROM size doesn't affect play on an emulator. It's the lever if the expansion runs short. Every species any trainer, wild table, gift, trade or Gauntlet pool uses has to stay on. Maps, scripts and trainers are small. New tilesets and music take most of the space, so the budget is checked when the region is planned. Free save flags and vars get counted in the same planning step.

**Claude's recommended shape** (Victor to decide):
- **Where:** a new region or island chain reached by ferry after the Hall of Fame, the way FireRed reaches the Sevii Islands. It gets its own Town Map page.
- **Size:** about half of Meridian, with 6–8 settlements and their routes, a dungeon or two, and its own trainers at the postgame level band and above.
- **Pokémon:** species outside the current 154-entry regional Pokédex, appended without renumbering. Gen 9 legality and the mechanics standards still apply.
- **Story:** a new arc with its own cast, which can follow on from the postgame or stand alone.
- **Saves:** a 1.0 save continues straight into the expansion. The existing save rule (stable IDs, legacy Continue) already covers this.
- **Process:** the same way as Phases 4–6: a region plan and north-star map first, Victor's approval, then built stretch by stretch to the 8/10 gate.

## Starter kit for future fan games (Victor, 2026-12-10; after piece 35)

After the release, pull the general tools out of Meridian into a clean starter kit (a template repo or folder) with a short "start a new game" doc. About a day of Claude's time. Many tools have Meridian map names, flag numbers and map lists built in, so each one needs those made into settings.

- **Build:** the pinned pokeemerald-expansion setup, the patch workflow, `build-rom` with `RELEASE=1`, and the macOS setup script.
- **Checks:** the save lock, smoke test, carry-over harness, softlock/escape checker, text checker, trainer legality check and validator skeleton.
- **Emulator harness:** the native field plans, the battle batch runner, the bots, and the write-capable runner for save editing.
- **Map tools:** the head-clip, invisible-wall, blocked-step and seam scanners, plus the tip, shoreline and walk-check fixers.
- **Guide and release:** the guide builder, its browser sweep, the launcher with preset keys and a START HERE template.
- **Rulebook:** the map, mechanics, dialogue and working-pace standards, with the agent work split, written for any region.

### Unused entrances (future hooks)

The 2026-12-03 invisible-wall scan found three entrance-shaped spots that lead nowhere. They're closed off for now, with flavour text where it fits. Any of them could open later into a side area, a postgame room or an expansion link. Opening one needs a warp and a destination map (Sol), plus the art and collision change below (Claude).

| Map | Cells | What it is now | To reopen |
| --- | --- | --- | --- |
| Kiln Road | (6,45) | Brick kiln firebox. Solid, no warp. Sign `MeridianKilnRoad_Kiln`: "The dial keeps climbing, though the kilns are cold…" | Add a warp on the firebox cell. The art already reads as an opening, and the cold-kiln line is a ready story hook. |
| Clay Ridges Kiln Ruins | (20,9) | Kiln mouth. Solid, no warp. The sign at (18,10) says the old kiln was sealed. A "bricked up from inside" line on the mouth is queued for the next fix build. | Add a warp on the mouth. "Sealed from inside" sets up a reveal. |
| Salvage Rig | (11–13, 17–18) | A facility door frame under the deck building, painted as wall in `adb75311` (now `07c9` ×3 over `075d` ×3). | Restore the door words `06c3 06c4 06c5` / `06cb 06cc 06cd` (Facility secondary) and add a warp. Collision was never changed. |

These two are real entrances, so they aren't free to reuse: the Hush Trench shutter at (18,72) opens to the Drowned Gauge after Kerr and Marris, and the Hush Trench hollow mouth at (27,21–22) leads into Trench Hollow.

## Notes for the final polish pass (Phase 7)

Moved to [Phase 7 polish notes](PHASE7_POLISH_NOTES.md). Add new deferred items there.

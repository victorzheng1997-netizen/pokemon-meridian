# Roadmap

| Phase | Status | Playable acceptance criteria |
| --- | --- | --- |
| 0. Foundation | Local build established | Pin a stable expansion commit, document host and cross tools, generate engine data, compile Meridian, and confirm it boots in mGBA. |
| 1. Playable opening | Opening verified through the Saltbloom Town survey with all three starters. First-time human pacing and original artwork remain open. | The player can start at home, get any one starter, pass Finn on either outcome, capture Pokémon, battle route trainers, heal, use storage, save, and reload. Use an unguided run to evaluate the 20–40 minute opening target. Finish the native-resolution art pass. |
| 2. Core systems | Core systems verified for the playable slice. The published report covers 110 entries through the eighth badge. | Publish and test the regional Pokédex order, encounter coverage by badge, shops, progression flags, reusable TMs, and move relearning. Extend the scripted availability report as new badges and sources become playable. |
| 3. First act | Complete as a playable milestone. See the latest [map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#phase-3-closeout). | Reach and defeat the first three Gym Leaders through the intended routes and dungeons. Finish the first rival rematch and uncover the antagonist's first action. Test early losses, gates, and return paths. |
| 4. Region | All eight Gyms are playable through the Glacier Badge. See the [Phase 4 checklist](#phase-4-checklist). | Every main settlement, route, and navigable dungeon is linked. Defeat eight gyms and approach Victory Road. Validate field ability gates and routes back to healing. |
| 5. Campaign | Planned | Shut down Sluice's Hush Trench transmitter, see Rayquaza descend at Victory Road, clear the League, and continue a Hall of Fame save. Verify the optional encounter and postgame retry. |
| 6. Postgame | Planned | Enter a postgame area, find optional legendary encounters, rematch trainers, and complete a Battle Tower-style run from a campaign save. |
| 7. Release | Planned | Run the final world-polishing pass to bring every map to 9/10. Test complete playthroughs across starter picks, audit art and audio, verify save compatibility boundaries, eliminate reproducible softlocks, and validate a patch round trip on the exact named base. |

## Phase 1 closeout notes

The closed-out build clears the whole intro text box and presents each starter's description before a confirmation that defaults to No. Guided mGBA runs tested both appearances, both ways to decline, all three starters, Finn, Shell Cove, both gauges, Nora's turn-in, and Continue at Saltbloom Clinic.

1. **Measure first-time pacing.** A player following the in-game cues should record survey time, missed gauges, catches, trainer choices, healing stops, and the first badge time if they continue. The earlier human run ended after Finn. The guided [opening checks](TEST_PLAN.md#opening-acceptance) cover progression and save behavior.
2. **Finish presentation.** Replace the inherited title backdrop and temporary portraits with original native-resolution art. The long hedges on Route 2 and around the saltworks remain on the visual polish list.

## Phase 2 status

- **Core systems verified at Phase 2 closeout.** mGBA displayed Froakie at No. 007 and an older save's caught Mudkip at No. 050. Buying and selling, repeat use of TM17, summary-screen move relearning, Continue, and the Shoal Badge ledger gate passed. The 110-entry order retains those numbers.
- **Availability published.** The report lists the source or restriction for every entry through the Glacier Badge. One fresh save can obtain 100 entries, including the chosen starter line and its evolutions. [Regional availability](AVAILABILITY.md)
- **Full roster designed.** The plan assigns all 250 species to playable sources or proposed habitats and milestones. Add entries as those sources become playable. [Regional roster plan](POKEDEX_ROSTER_PLAN.md)

## Phase 3 milestones

1. **First-badge handoff.** Keep the Saltbloom Town survey and Tidepool Cave return working for older saves. Reserve trainer IDs 864–922 for first-act battles. [Trainer allocation](TECHNICAL_ARCHITECTURE.md#opening-state)
2. **Tidetop Trail and Reedbud Town.** The cave ladder leads to a two-way trail, a clinic and shop, and Bess's old drum at the Sluice Works. Starly and Fletchling are available before Isla. The Reed Badge and receipt set up Cinder Quay.
3. **Reedbud Town to Cinder Quay.** The Reed Badge opens Sedge Flats. Finn clears the bridge after a rematch, Rusk's scene opens the gym, and two kiln valves lead to Tilda and the Kiln Badge. A guided win with a trained Buizel, separate loss runs, Continue, and the walk back to Tidepool Cave passed. [Development log](DEV_LOG.md#2026-11-18--cinder-quay-and-phase-3-closeout)

The first act is ready to play through the Kiln Badge. The visual audit records the remaining maps below the target and the unguided playtest gap.

## Phase 4 checklist

The current ROM reaches Petra's Glacier Badge in Coldrun Village. The remaining Phase 4 milestone is the Victory Road approach through Crown Landing. [Region plan](REGION_PLAN.md) · [Story and Gym order](STORY.md#league-and-badges)

### Existing-map quality gate

- [x] Record the verified first-act comparison build. Fix and retest the Route 2 banks, Reedbud Town sluice and nursery, and Cinder Quay freight yard.
- [x] Verify Tidepool Cave's animated pool and both map links. Document the historical border defect and the current rock boundary.
- [x] Clear the north-cut visual gate. Refine the cave entrance, Route 2 and Saltbloom Town foliage, and the Reedbud Town and Cinder Quay junctions. Inspect the full layouts and matched mGBA captures. [Map evidence](../MAP_AUDIT_ARCHIVE.md#kiln-road-and-bellmouth-opening)
- [x] **Copperhold City visual review (Opus or Claude).** Done 2026-11-19: the hillside is now one continuous terrace with the tram running down into the depot. [Review](../MAP_AUDIT_ARCHIVE.md#badge-68-review-and-copperhold-terrace) Review the current playable map against the flagged draft. Focus on whether the hillside reads as one landscape, whether the track and station approaches make both trip directions obvious, and whether the upper walk and relay yard have clear destinations. Follow the map QA guide and inspect both boarding approaches in mGBA. [Flagged draft](../.local/qa/badge7/review/user-flagged-copperhold.png) · [Latest comparison](../.local/qa/badge7/copperhold-before-after.png) · [Map QA guide](MAP_QA_TECHNIQUES.md)

### Phase 4 first milestone

- [x] **Cinder Quay north cut.** Open it with the existing Kiln Badge flag. The closed gate and an older badge save with Overheat pending passed.
- [x] **Kiln Road connection.** Build the brickworks yard and wild habitat, link both ends in both directions, and verify the return to Cinder Clinic.
- [x] **Bellmouth City harbor and records.** Open the clinic, harbor walk, and shipping office. Play through Pell's altered-record scene, Continue, and the return to Cinder. The east gate checks the Signal Badge and Pell's berth lead. [Bellmouth City layout](REGION_PLAN.md#kiln-road-and-bellmouth-city)
- [x] **Badge 4.** Open Orrin Bell's Normal Gym, its two-bell signal, the optional warm-up battle, and the Signal Badge with reusable TM05 Roar. [Gym verification](../MAP_AUDIT_ARCHIVE.md#bellmouth-gym-and-the-signal-badge)
- [x] **Kiln Road scenery.** Kiln Road uses the Lavaridge tileset for a raised brickworks yard with a bank kiln, ash-grass beds and ash-dusted trees. Emerald has no chimney tile, so the kiln dome marks the first bend. [Map evidence](../MAP_AUDIT_ARCHIVE.md#kiln-road-brickworks)

### Badges 5–8 and the League approach

- [x] **Wrackford Port and Badge 5.** Foghorn Walk, Wrackford Clinic, Dry Dock's berth-three report, and Renn Marlow's Water Gym are playable. Renn awards the Dock Badge and reusable TM03 Water Pulse. [Map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#wrackford-and-the-dock-badge)
- [x] **Copperhold City and Badge 6.** The Dock Badge opens Wrackyard. Reset three Copperhold City relays and take the hill tram to Halda Finch's Electric Gym. Halda awards the Copper Badge and reusable TM34 Shock Wave. [Map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#copperhold-and-the-copper-badge)
- [x] **Highmoor Town and Badge 7.** Copperline opens with the Copper Badge. Help Finn repair the storm-damaged footbridge, face Corwin Gale for the Summit Badge and TM40 Aerial Ace, then reset the Signal Tower and collect Pell’s survey. [Map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#copperhold-and-highmoor-badge-7)
- [x] **Coldrun Village and Badge 8.** Cloudstep Path leads to Coldrun Village's clinic, reservoir, and Icehouse. Mina's pressure log opens the winter intake at Petra Rime's Ice Gym. Petra awards the Glacier Badge and reusable TM13 Ice Beam. [Map and playtest evidence](../MAP_AUDIT_ARCHIVE.md#cloudstep-path-and-coldrun-badge-8)
- [x] **Bring the world to 8/10 before Crown Landing (blocking).** Closed 2026-11-20 after the last unscored map, Shipping Records, reached 8 in every category. [Gate review](../MAP_AUDIT_ARCHIVE.md#shipping-records-and-the-810-gate-2026-11-20) Under the [review gate](../AGENTS.md#working-agreement-between-claude-and-sol), raise every map below 8 to at least 8 and get a re-review. Cloudstep Path, Highmoor Town, Highmoor Gym, the Signal Tower, Copperline, Wrackyard, Coldrun Village, Coldrun Icehouse, Coldrun Gym, Copperhold City and Copperhold Gym passed at 8 or above on 2026-11-19. On 2026-11-19 Tidepool Cave rose to 8. Wrackford Port, Dry Dock, Wrackford Gym, Reedbud Field House, Brine House, Crew House, and the Bellmouth, Wrackford, Copperhold, Highmoor and Coldrun clinics were reviewed at 8 or above. No map is below 8. Every map in the rebuilt pilot stretch scored 8 or higher in each rated category. [Pilot scores](../MAP_AUDIT_ARCHIVE.md#pilot-stretch-review-kiln-road-to-wrackford-2026-11-20) Claude leads the composition fixes. Sol updates scripts and the validator when a layout change touches a [gameplay cell to preserve](../MAP_AUDIT_ARCHIVE.md#gameplay-cells-to-preserve-in-the-810-pass). [Scores](../MAP_AUDIT_ARCHIVE.md#badge-68-review-and-copperhold-terrace)
- [ ] **Crown Landing and Victory Road approach.** Starts after the polish item above passes review. Connect Coldrun Pass, check the eighth-badge gate, and verify the return to healing. Crown Landing is the stop for trench clearance and Surf access. The Hush Trench shutdown opens Victory Strait and the approach to Rayquaza's headland scene in Phase 5. [Campaign plan](STORY.md#rayquaza-encounter)

**Side routes.** The five former shortcut concepts are approved as optional side routes and scheduled in the [expansion plan](EXPANSION_PLAN.md#order-of-work). The [north star map](REGION_PLAN.md#world-map-north-star) gains each one in the slice that builds it. [Side routes](REGION_PLAN.md#side-routes)

### Gym-free settlements

- [x] Document the eight Gym-free settlements, Emerald references, and designs for the four new towns between Gyms. [Settlement designs](GYM_FREE_SETTLEMENTS.md)
- [x] Pilot Clayturn Town as the first town on an existing main stretch. Verify through travel, old saves, and both native map seams before using the pattern elsewhere.
- [ ] Add Reedcross Village, Fogwatch Village, Lantern Town, and Windbreak Village as individual slices. Build Crown Landing and Gull's Rest Island with their existing League and postgame milestones. [Implementation and QA plan](SETTLEMENT_IMPLEMENTATION_PLAN.md)

### Acceptance checks for each stretch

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

## Notes for the final polish pass (Phase 7)

Victor decided to leave these items until the release polish pass. The pass brings every map to at least 9 in every rated category, not only the maps named here (Victor, 2026-11-23). High-priority items come first.

- **Emerald feature parity (Victor, 2026-11-23).** Match the systems a player expects from Emerald. Start with an audit of which systems Meridian already has, then decide what to add. Do this before the map and dialogue passes, because new features bring new maps and lines.
  - **Already in:** berry trees, fishing with all three rods, the Mach Bike, move tutors, the Name Rater, PC storage, Exp. Share and the planned Windbreak Day Care.
  - **Not found in the docs yet:** double battles and tag battles, NPC trades, a roaming legendary, a Safari Zone, contests with Pokéblocks, Secret Bases, a rematch system like Match Call, the Dive and Waterfall field moves, and a Frontier-style facility (Phase 6 plans a Battle Tower). Field moves follow Victor's preference: no Cut or Rock Smash-style blockers, and Surf is fine.
- **Gift Pokémon (Victor, 2026-11-23).** Add a few fun, strong gifts, such as the other starters or iconic Pokémon. Nothing is decided yet. Victor will choose later, as part of feature parity. Ideas so far, none chosen:
  - **In the current Pokédex plan:** the two starters the player didn't pick, from Larch after a milestone; Mudkip, which also closes the [single-save gap](POKEDEX_ROSTER_PLAN.md#verification-and-decisions-still-open); and Beldum from Iona after the League, like Steven's gift.
  - **New species:** a Lileep or Anorith fossil from Old Quarry Road, revived at Bellmouth Museum; Lapras at Crown Landing when Surf opens; and Eevee.
  - **Rules:**
    - Gen 9 legal, with gift levels at or below the curve, so starter parity holds.
    - One-time flags that persist through Save and Continue, and a full-party fallback.
    - Sol owns the species, levels and flags.
- **Dialogue pass (Victor, 2026-11-23).** One full read of every line in the game, after Phase 5 and 6 add their story text. The goal is Gen 3 warmth and a distinct voice for each important speaker, because Victor found the current drafts too stiff. The pass covers signs, names, directions that update as objectives complete, and repeat lines. Each revised line is read in mGBA, including branches and repeat conversations. Sol drafts story lines and Claude edits them.
- **Pokédex completion (Victor, 2026-11-23).** Settle the open decisions in the [roster plan](POKEDEX_ROSTER_PLAN.md#verification-and-decisions-still-open): breeding access, alternatives to trade evolution, and whether one save can complete the regional Pokédex. Then verify that every entry can be obtained.
- **Items and money (Victor, 2026-11-23).** Compare shop stock, TM placement, prize money and hidden-item density with Emerald, so rewards feel familiar.
- **Trainer AI and difficulty (Victor, 2026-11-23).** One pass after the Gym curve change, so Leaders and rivals play well without stat inflation. The battle standards in `AGENTS.md` apply.
- **Music (Victor, 2026-11-23).** Check that each area has fitting music and that tracks change cleanly at seams, doors and scripted scenes. This is part of the release audit of art and audio.
- **Ending and credits (Victor, 2026-11-23).** Check that the Hall of Fame, the credits and the return after the credits all work and feel complete.
- **High priority: Copperhold City (2026-11-23).** Victor marked it high priority. It's the Badge 6 hub, and it scores 8 in four categories: T, W, R and F ([review](../MAP_AUDIT_ARCHIVE.md#copperhold-at-54--44-and-its-four-interiors-2026-11-23)). The goal is 9 in every category.
  - **W, the river seam:** Copperline's river gorge (x 14–27, row 25) runs into Copperhold's north woods with no bank. Give it a real course, for example into the relay HQ's turbine intake. See the [seam note](badge6/COPPERHOLD_LAYOUT.md). The approved [Badge 7 zoning](badge7/ZONING.md) fixes it early, while Copperline's layout is open.
  - **T, the Copperline cut:** replace the hedge column at (28, 7) with trees or terrain that match its collision.
  - **R and F, a re-score:** the placeholders behind these 8s are resolved (the HQ, the tutor and the Air Balloon gift are all wired), so re-score after the earned pacing runs. Those runs include the Turtwig and Fennekin re-check after Sol's lighter Magneton movesets in `b661b6c`.
  - **Also:** re-read the five split text boxes in mGBA (ROM `20065921…278e` changed only text), and re-check the Copperhold Gym tile-pair hits queued [earlier](../MAP_AUDIT_ARCHIVE.md#saltbloom-gym-juniors-and-dais-2026-11-20).
- **Map items deferred in reviews (gathered 2026-11-23).** Several [map audit](../MAP_AUDIT.md) reviews say an item "goes on the final-polish list", but until now the list existed only in those reviews. These are all the named items. Each map's remaining 8s are explained in its review section, and the goal is 9 in every category.
  - **Missed by an earlier slice:**
    - **High priority: Wrackford Port's north lawn** is still plain. It was [scheduled for the Badge 5–6 slice](../MAP_AUDIT_ARCHIVE.md#wrackford-port-and-dry-dock-810-pass), but that slice didn't change Wrackford's layout.
    - **High priority: Gym tile-pair hits** in Copperhold, Cinder, Highmoor and Bellmouth Gyms were [queued](../MAP_AUDIT_ARCHIVE.md#saltbloom-gym-juniors-and-dais-2026-11-20) but never checked.
    - **Bellmouth's old items:** the fence at (29–31, 18), the sand corners at (32–33, 17) and the forest tip at (35, 16) from the [full tile audit](../MAP_AUDIT_ARCHIVE.md#remaining). The pilot rebuild probably replaced them, so confirm before working on them.
  - **Hedge fragments and stubs:**
    - The assembly scan's older hedge candidates: Reedbud (31, 17), Saltbloom (28, 22), Lantern Town's stub at x 31, rows 6–7, Copperhold (28, 7), Wrackyard (4, 62) and the two on Cinder Quay.
    - The long hedges on Route 2 and around the saltworks (Phase 4 note 2 above), and Tidetop's south hedge band (rows 22–23).
  - **Rectangles and flat fills:**
    - **Water:** the rectangular water on Tidetop Trail (the tidepools), Reedcross (the ponds), Reedwater Loop (the pond lobes), Old Quarry Road (the cove) and Reedbud (the sluice basin).
    - **Long straights:** Tidetop's 34-tile road to Reedcross, Route 1's east straight, and the long straight banks and streets of Sedge Flats and Cinder Quay.
    - **Flat fills:** Reedwater's reed beds, the forest east of the quarry cove (x 20–55, rows 19–26), Kiln Road's open grass (11–23, 12–17) and Foghorn Walk's open field.
    - **Repeated mound shapes** on Routes 2 and 3.
    - **Edges:** Sedge's gauge pad meets the grass abruptly, and Tidepool Cave's outer rock leaves a broad dark margin at some camera positions.
  - **Stand-in assemblies:**
    - **Reedwater Loop and Old Quarry Road:** Reedwater's weir is a line of sea rocks. Old Quarry Road's winch headframe is put together from props, and its grey steps cut through the brown cliff.
    - **Salvage barge and Pump House:** the barge hold's crates are stacked lid on base. The Pump House has open grating in its west half and black edges in the camera.
    - **Lantern Tunnel and Lantern Town:** the tunnel's outcrops are boxed. Lantern Town's lamp reuses Seabell's beacon.
    - **Coldrun Village:** the clinic path meets the white court at (12–13, 13–17) with no transition piece.
  - **Interiors:** the Lantern, Reedcross and Clayturn houses share the GenericBuilding furniture set, three Clayturn cottages reuse Bellmouth's layouts, and the Shipping Records side desk repeats the main desk.
  - **Spurs and text:**
    - Short spur advisories around Seabell's lab, the Kiln Shed's storage, and Saltbloom's grove and drying beds.
    - FINN's existing line still scrolls to a third line.
- **Open tests from the reviews.** These aren't map polish, but they belong to the release pass:
  - first-time pacing from the Shoal Badge to the Kiln Badge, and the less-prepared Shoal party's loss to Etta;
  - the possible Halda overshoot after [Neon's wire6 recheck](badge6/PACING.md), and the six Badge 6 all-optional-fight runs;
  - Surf at the map edges once Surf is obtainable;
  - an unguided human playthrough.
- **Renn and the Froakie line (2026-11-21).** In Sol's Badge 5 pacing runs, Frogadier lost to Renn four times in each Exp. Share mode at Lv. 23–25. It won at Lv. 26 with Manectric. Renn's Lombre takes a quarter of the damage from Water moves and answers with Mega Drain. The coverage already exists before Wrackford:
  - **Lombre:** Lotad → Ludicolo (Water Stone from Reedbud Supply) or Budew → Roselia.
  - **Pelipper and Drednaw:** Electrike → Manectric from Foghorn Walk.
  - **Victor's decision:** keep Renn's team (Pelipper 25, Lombre 25, Drednaw 27).
  - **Polish options:** a short hint before Wrackford, for example from a Fogwatch or Wrackford local ("Renn's Lombre shrugs off Water"). Or rerun the Froakie case at parity with a Ludicolo or Roselia party. [Pacing evidence](badge5/BARGE_WIRING.md)

# Notes for the final polish pass (Phase 7)

Moved verbatim from [ROADMAP.md](ROADMAP.md#notes-for-the-final-polish-pass-phase-7) on 2026-11-26. Read it when Phase 7 starts or when a review defers an item to the final pass.

Victor decided to leave these items until the release polish pass. The pass brings every map to at least 9 in every rated category, not only the maps named here (Victor, 2026-11-23). High-priority items come first.

- **Emerald feature parity (Victor, 2026-11-23).** Match the systems a player expects from Emerald. Start with an audit of which systems Meridian already has, then decide what to add. Do this before the map and dialogue passes, because new features bring new maps and lines.
  - **Already in:** berry trees, fishing with all three rods, the Mach Bike, move tutors, the Name Rater, PC storage, Exp. Share and the planned Windbreak Day Care.
  - **Not found in the docs yet:** double battles and tag battles, NPC trades, a roaming legendary, a Safari Zone, contests with Pokéblocks, Secret Bases, a rematch system like Match Call, and the Dive and Waterfall field moves. A Frontier is now planned: Phase 6 brings all seven facilities as the Gauntlet ([decision](ROADMAP.md#the-gauntlet-victor-2026-11-28)). Field moves follow Victor's preference: no Cut or Rock Smash-style blockers, and Surf is fine.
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
    - The long hedges on Route 2 and around the saltworks ([Phase 1 closeout note 2](ROADMAP_ARCHIVE.md#phase-1-closeout-notes)), and Tidetop's south hedge band (rows 22–23).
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
- **Frontier Pass map screen (Victor, 2026-11-28).** Redraw the Pass's Map page for Gull's Rest Island. It's disabled in Phase 6. See the [Gauntlet packet](phase6/GAUNTLET_ZONING.md) §5.
- **High priority: the symbol host is still Emerald's Scott (Claude, 2026-11-29).** The Gull's Rest symbol-reward house plays Scott's original script, with his name and his backstory lines. [Gauntlet §4](phase6/GAUNTLET_ZONING.md) gave that role to a Meridian character. Victor picks who it is, Claude writes the lines, and the owner of `patches/meridian.patch` installs them. The rewards themselves work ([matrix](phase6/GAUNTLET_ZONING.md#15-streak-and-continue-matrix-claude-2026-11-29)).


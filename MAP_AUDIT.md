# Pokémon Meridian map audit

This is the working audit file. Finished reviews from Phases 1–4 are in [MAP_AUDIT_ARCHIVE.md](MAP_AUDIT_ARCHIVE.md), which was moved there verbatim on 2026-11-26 with its anchors intact. Search the archive rather than reading it whole.

## Current scores

These are the latest category scores per map, collected from every category table in the archive as of `e9b9370`. Update a row whenever a map is re-scored, and link the new review. The key: T is tile placement, V is environment, W is world fit, N is navigation, R is reward design, C is collision, F is functionality and G is Gen 3 authenticity. A dash means the category doesn't apply. The full rating rules are in the archive's [evidence-based ratings](MAP_AUDIT_ARCHIVE.md#evidence-based-ratings).

| Map | T | V | W | N | R | C | F | G | Latest review |
| --- | -: | -: | -: | -: | -: | -: | -: | -: | --- |
| Seabell Town | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Player's Home | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-3-act-1-gyms-and-interiors-2026-12-02) |
| Larch's Lab | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [re-review](#claude-re-review-larchs-lab-furniture-2026-12-02) |
| Route 1 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-1-seabell-to-saltbloom-2026-12-01) |
| Lantern Center | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-3-act-1-gyms-and-interiors-2026-12-02) |
| Route 2 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-1-seabell-to-saltbloom-2026-12-01) |
| Saltbloom Town | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-1-seabell-to-saltbloom-2026-12-01) |
| Saltbloom Mart | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-act-1-shops-and-copperhold-f-2026-12-02) |
| Saltbloom Clinic | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-3-act-1-gyms-and-interiors-2026-12-02) |
| Saltbloom Gym (Gemma's Salt Cuts) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-fb26-saltbloom-gym-gemmas-salt-cuts-2026-12-05) |
| Tidepool Cave | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-tidepool-cave-exit-and-wall-stubs-2026-12-02) |
| Tidetop Trail | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-2-tidetop-to-old-quarry-road-2026-12-01) |
| Reedbud Town | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-2-tidetop-to-old-quarry-road-2026-12-01) |
| Reedwater Loop | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-reedwater-loop-pools-and-grass-2026-12-02) |
| Reedbud Clinic | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-act-1-shops-and-copperhold-f-2026-12-02) |
| Reedbud Supply | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-act-1-shops-and-copperhold-f-2026-12-02) |
| Reedbud Gym (Isla's Terraced Marsh) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-1-gyms-and-fogwatch-2026-12-08) |
| Sedge Flats | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-2-act-2-gyms-and-r-re-scores-2026-12-02) |
| Cinder Quay | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-2-tidetop-to-old-quarry-road-2026-12-01) |
| Cinder Clinic | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-3-act-1-gyms-and-interiors-2026-12-02) |
| Quay Supply | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-18-slice-3-act-1-gyms-and-interiors-2026-12-02) |
| Kiln Shed | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-kiln-shed-rebuild-2026-12-03) |
| Cinder Gym (Tilda's Ash Pits) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-fb28-cinder-gym-tildas-ash-pits-2026-12-05) |
| Cinder Gym B1F (flues) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neon-held4-blind-check-fixes-2026-12-10) |
| Wrackford Port | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-2-act-2-gyms-and-r-re-scores-2026-12-02) |
| Dry Dock | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-1-act-2-outdoor-maps-2026-12-02) |
| Bellmouth City | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-2-act-2-gyms-and-r-re-scores-2026-12-02) |
| Kiln Road | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-2-act-2-gyms-and-r-re-scores-2026-12-02) |
| Clayturn Town | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-1-act-2-outdoor-maps-2026-12-02) |
| Clay Ridges Reserve Gate (native Safari entrance) | 9 | 8 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-clay-ridges-reserve-2026-11-30) |
| Clay Ridges Pit Ponds | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-clay-ridges-reserve-2026-11-30) |
| Clay Ridges Ridge Scrub | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-clay-ridges-reserve-2026-11-30) |
| Clay Ridges Kiln Ruins | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-clay-ridges-reserve-2026-11-30) |
| Clay Ridges Rest Hut (native Safari rest house) | 9 | 8 | 9 | 9 | — | 9 | 9 | 8 | [review](#claude-re-review-neons-full-blind-pass-2026-12-03) |
| Clayturn interiors | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-22-slice-2-pump-house-shipping-records-and-ten-houses-2026-12-02) |
| Bellmouth Store 1F/2F, Ferry, Houses A–D | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Bellmouth Name Rater | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-indoor-v-8-pass-2026-12-03) |
| Bellmouth Museum | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Sluice field office 1F/2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neons-blind-check-of-the-fresh-walk-maps-2026-12-09) |
| Foghorn Walk | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-19-slice-1-act-2-outdoor-maps-2026-12-02) |
| Bellmouth Gym (Orrin's Fog Wharf) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-re-review-fb30-bellmouth-gym-re-tile-2026-12-05) |
| Lantern Town | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-lantern-town-signal-lamp-2026-12-02) |
| Lantern houses | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-22-slice-2-pump-house-shipping-records-and-ten-houses-2026-12-02) |
| Route 2 / LANTERN BRIDGE | — | — | — | — | — | — | — | — | Superseded by the Route 2 row |
| Shipping Records | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Reedcross Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-surf-s2-maps-2026-11-26) |
| Reedcross houses | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-22-slice-2-pump-house-shipping-records-and-ten-houses-2026-12-02) |
| Reedbud Pump House | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Lantern Tunnel | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neon-piece-22-slice-3-lantern-tunnel-clayturn-nits-and-outdoor-drafts-2026-12-02) |
| Old Quarry Road | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-old-quarry-road-cove-shoreline-2026-12-02) |
| Fogwatch Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-1-gyms-and-fogwatch-2026-12-08) |
| Fogwatch shop | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Fogwatch keepers' house | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-fb21-fogwatch-expansion-2026-12-05) |
| Fogwatch west home | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-fb21-fogwatch-expansion-2026-12-05) |
| Fogwatch east home | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-fb21-fogwatch-expansion-2026-12-05) |
| Fogwatch net loft | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-fb21-fogwatch-expansion-2026-12-05) |
| Keeper's cottage | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Salvage barge deck | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neon-piece-22-slice-1-salvage-barge-deck-and-hold-2026-12-02) |
| Salvage barge hold | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neon-piece-22-slice-1-salvage-barge-deck-and-hold-2026-12-02) |
| Wrackford Gym (Renn's Hull) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-1-gyms-and-fogwatch-2026-12-08) |
| Wrackford Gym arena (Renn's Hold) | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-fb22-wrackford-gym-renns-hull-2026-12-05) |
| Wrackyard | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-wrackyard-terrace-ledge-2026-12-02) |
| Wrackford Clinic (with Mart counter) | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-15-clinic-mart-counters-2026-12-02) |
| Copperhold Clinic (with Mart counter) | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-15-clinic-mart-counters-2026-12-02) |
| Highmoor Clinic (with Mart counter) | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-15-clinic-mart-counters-2026-12-02) |
| Coldrun Clinic (with Mart counter) | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-neon-piece-15-clinic-mart-counters-2026-12-02) |
| Copperhold City | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-story-stakes-staged-tiles-copperhold-and-storm-station-1f-2026-12-08) |
| Copperhold Bike Shop | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](MAP_AUDIT_ARCHIVE.md#copperhold-at-54--44-and-its-four-interiors-2026-11-23) |
| Copperhold Trainer School | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](MAP_AUDIT_ARCHIVE.md#copperhold-relay-hq-1f-b1f-and-the-gym-juniors-2026-11-23) |
| Copperhold Move Tutor House | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-1-gyms-and-fogwatch-2026-12-08) |
| Copperhold House | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Copperhold Relay HQ 1F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Copperhold Relay HQ B1F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Copperhold Gym (Halda's Relay Hall) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-1-gyms-and-fogwatch-2026-12-08) |
| Copperline | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-copperline-saddle-mounds-and-band-2026-12-02) |
| Windbreak Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-2-windbreak-mast-2026-12-04) |
| Windbreak Mast Yard | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Windbreak Mast Cable Gallery | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-2-windbreak-mast-2026-12-04) |
| Windbreak Mast Deck | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-2-windbreak-mast-2026-12-04) |
| Windbreak Watch House | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Windbreak Hearth House | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Windbreak Bunkhouse | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Clayturn Day Care | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](MAP_AUDIT_ARCHIVE.md#badge-7-copperline-windbreak-village-the-clayturn-day-care-and-the-highmoor-gym-juniors-2026-11-23) |
| Highmoor Gym (Corwin's Weather Vanes) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-1-gyms-and-fogwatch-2026-12-08) |
| Signal Tower 1F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Signal Tower 2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](MAP_AUDIT_ARCHIVE.md#claudes-review-of-sols-phase-4-audit-2026-11-26) |
| Signal Tower 3F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-3-sleetfold-frostline-and-the-storm-station-2026-12-04) |
| Signal Tower 4F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-3-sleetfold-frostline-and-the-storm-station-2026-12-04) |
| Cloudstep Path | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Sleetfold Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Sleetfold Clinic | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-fb19-icehouse-gauges-sleetfold-counter-and-cabin-props-2026-12-05) |
| Sleetfold House 1 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-3-sleetfold-frostline-and-the-storm-station-2026-12-04) |
| Sleetfold House 2 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-3-sleetfold-frostline-and-the-storm-station-2026-12-04) |
| Sleetfold Shepherd's House | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-3-sleetfold-frostline-and-the-storm-station-2026-12-04) |
| Storm Station 1F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Storm Station 2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-length-pass-slice-3-sleetfold-frostline-and-the-storm-station-2026-12-04) |
| Frostline Trail | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Coldrun Gym (Petra's Frozen Intake) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-fb25-coldrun-gym-petras-frozen-intake-2026-12-05) |
| Coldrun Gym cellar | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-fb25-coldrun-gym-petras-frozen-intake-2026-12-05) |
| Moor Road | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Highmoor Town | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Coldrun Pass | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neon-held4-blind-check-fixes-2026-12-10) |
| Coldrun Icehouse | 9 | 9 | 9 | 9 | 9 | — | — | 9 | [review](#claude-review-neons-blind-check-of-the-fresh-walk-maps-2026-12-09) |
| Coldrun Pass tunnel | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |
| Crown Landing | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Hush Trench | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-hush-trench-edges-2026-12-02) |
| Drowned Gauge Station 1F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-drowned-gauge-shutter-plaques-2026-12-03) |
| Drowned Gauge Station B1F (both states) | 9 | 8 | 8 | 8 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Drowned Gauge Station B2F | 9 | 9 | 8 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-drowned-gauge-shutter-plaques-2026-12-03) |
| Victory Strait | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-sea-routes-against-native-sheets-2026-12-08) |
| Victory Road 1F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-victory-road-1f-sign-and-cloudbreak-summit-art-2026-12-08) |
| Victory Road Depths | 9 | 9 | 9 | 8 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-3-victory-road-depths-and-the-held-8s-2026-12-08) |
| Headland Ledge | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 8 | [review](#claude-review-victory-road-1f-and-headland-ledge-edges-2026-12-03) |
| Cloudbreak Summit | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 8 | [review](#claude-review-final-polish-victory-road-1f-sign-and-cloudbreak-summit-art-2026-12-08) |
| Victory Road Upper | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 8 | [review](#claude-review-victory-road-upper-corners-2026-12-03) |
| League Gate | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| League Lobby (native Ever Grande League 1F) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| League chambers and halls (native, 10 maps) | 9 | 9 | 8 | 9 | — | 9 | 9 | 9 | [review](#claude-review-league-l1-2026-11-28) |
| Gull's Rest Harbor | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Gull's Rest Heights | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Gull's Rest Rematch Hall | 9 | 9 | 9 | 9 | 9 | — | — | 9 | [review](#claude-review-neons-blind-check-of-the-fresh-walk-maps-2026-12-09) |
| Route 16 Ferry Run | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-sea-routes-against-native-sheets-2026-12-08) |
| Route 17 Farwater Shoals | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-sea-routes-against-native-sheets-2026-12-08) |
| Newmoon Islet | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-newmoon-islet-rim-corners-2026-12-03) |
| Salvage rig | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-neon-held4-blind-check-fixes-2026-12-10) |
| Regi chambers (native, 3 maps) | 9 | 8 | 8 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-survey-chapter-2-and-the-regi-chambers-2026-11-29) |
| Trench Hollow (Kyogre) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-36-kyogre-and-groudon-2026-12-03) |
| Quarry Deep (Groudon) | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-36-kyogre-and-groudon-2026-12-03) |
| Crown Landing clinic | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Crown Landing chart house | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Coldrun Village | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Coldrun House 1 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-20-act-3-fields-houses-and-the-strait-beach-2026-12-03) |
| Coldrun House 2 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Coldrun House 3 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-re-review-neons-full-blind-pass-2026-12-03) |
| Coldrun House 4 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Coldrun House 5 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Coldrun House 6 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Coldrun House 7 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-re-review-neons-full-blind-pass-2026-12-03) |
| Coldrun House 8 | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Coldrun Mart | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-coldrun-village-expansion-2026-12-02) |
| Crown Landing late market | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-crown-landing-late-market-three-floors-2026-12-07) |
| Crown Landing late market 2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-crown-landing-late-market-three-floors-2026-12-07) |
| Crown Landing late market 3F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-crown-landing-late-market-three-floors-2026-12-07) |
| Crown Landing tutor house | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Crown Landing ferry office | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Crown Landing battle hall | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Crown Landing House A | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-20-sols-act-3-interior-and-town-drafts-2026-12-02) |
| Crown Landing House B | 9 | 9 | 9 | 9 | — | 9 | 9 | 9 | [review](#claude-review-piece-21-sols-rewards-and-interior-drafts-2026-12-02) |
| Salvage Barge Cabin | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | [review](#claude-review-final-polish-batch-2-act-3-outdoors-and-rewards-2026-12-08) |

Some smaller interiors were scored as one overall number before category ratings existed, such as several clinics and houses. Every one of them is at 8 or above, according to the [8/10 gate review](MAP_AUDIT_ARCHIVE.md#shipping-records-and-the-810-gate-2026-11-20). Give each one a category row the next time it changes.

**Open issues carried into Phase 5:** The walkable water on Moor Road, Fogwatch and the six single shore tiles was fixed in Surf batch S1 ([review](#claude-review-surf-s1-maps-2026-11-26)). Copperhold City is still marked high priority for the 9/10 pass ([roadmap](docs/ROADMAP.md#notes-for-the-final-polish-pass-phase-7)).

## Phase 5 reviews

New reviews go here, newest last.

### Crown Landing dialogue recheck (2026-11-26)

mGBA verified the edits on `e4084fb`, ROM SHA-256 `1783860a7c3c781481c3af584fb179b2273628bb45502880b6c18a52fc0d7645`. All five Finn intro paragraphs, the in-battle defeat line and both repeat paragraphs fit in two lines or fewer. All 14 paragraphs in Iona's first scene and all three repeat paragraphs fit. Iona granted clearance `0x287` once, and the repeat scene appeared on both subsequent Continues. Finn's defeat flag persisted after Continue. [Finn frames](.local/qa/sol-phase5-gym-curve/dialogue/finn-dialogue.png) · [Iona frames](.local/qa/sol-phase5-gym-curve/dialogue/iona-dialogue.png)

### Gym curve, Leaders and juniors (2026-11-26)

Candidate for Claude's gameplay and dialogue review. The [level-curve table](docs/BADGE_LEVEL_CURVE.md#phase-5-gym-teams) lists the new parties and Emerald reference trainers. The ROM builds the Gym changes on `22a977d`, which includes the committed Surf S1 layouts. ROM SHA-256 `b6ca11fac8adab6505597bcaab302b226239661b48d1fb8495dccd6896f4feda`. The validator passed all 107 maps and the trainer legality checker found zero problems. [ROM and evidence folder](.local/qa/sol-phase5-gym-curve/)

mGBA loaded the intended parties and recorded wins against all eight Leaders and 29 juniors on disposable copies of a late earned save. Delphox was Lv. 46 and matched the party maximum at turn one. All eight badges, intended TMs and defeat flags survived Save and Continue, and the eight Gym doors worked in both directions. These replays exercise battle wiring and rewards. The six earned pacing runs are queued for the route and wild-level pass. [Gym door log](.local/qa/sol-phase5-gym-curve/doors.log) · [Edited junior dialogue](.local/qa/sol-phase5-gym-curve/junior-dialogue.png) · [Neon brief](docs/phase5/GYM_CURVE_NEON_QA.md)

Finn and Iona also passed the dialogue checks on this ROM. Finn's replay produced one whiteout before the winning attempt at starter parity. [Finn frames](.local/qa/sol-phase5-gym-curve/dialogue-final/finn-dialogue.png) · [Iona frames](.local/qa/sol-phase5-gym-curve/dialogue-final/iona-dialogue.png)

### Claude review: Gym curve piece 1 (2026-11-26)

Reviewed `689ae0f` with ROM SHA-256 `b6ca11fac8adab6505597bcaab302b226239661b48d1fb8495dccd6896f4feda` and ELF `13936650…`. Both hashes match the evidence folder. **Approved, with two required guide-text fixes before the piece 2 candidate.** Layouts are unchanged, so no map score moves.

- **Levels.** All eight Leaders match Emerald's first-battle spread and party sizes exactly: 12/12/15, 16/16/19, 20/20/22/24, 24/24/26/29, 27/27/29/31, 29/29/30/31/33, 41/41/42/42 and 41/41/43/43/46. All 29 juniors match the named Emerald trainers in the pinned engine's vanilla data. Every added slot is a real species at a reachable level, with engine learnsets and abilities, and there are no stat edits.
- **Edited lines.** Orla, Shear and Kite now describe their single Pokémon and fit in two lines (the [junior frames](.local/qa/sol-phase5-gym-curve/junior-dialogue.png)). The voice is right. The other junior lines still match their reduced parties.
- **Required: Coldrun guide.** "PETRA's ICE types crack under FIGHTING moves" now leads players into the new Froslass, which is part Ghost and immune to Fighting. Add a warning about Froslass.
- **Required: Wrackford guide.** "An Electrike … can handle Pelipper" now leads into the new Palpitoad, which is part Ground and immune to Electric. Mention that Palpitoad ignores Electric moves and that Grass hits it four times as hard.
- **Recommended for piece 2 (Sol's call).** The higher levels leave four juniors well past their evolution level: Kit's Rolycoly 23 (Carkol at 18, and Tilda's own Carkol is 22), Coil's and Mica's Electrike 29 (Manectric at 26), Elsie's and Ross's Swinub 39 (Piloswine at 33) and Neve's Vanillite 39 (Vanillish at 35). Evolve them where the learnsets allow, and update any lines that name the species. Staravia 36, Fletchinder 36 and Tympole 26 are close enough to leave. Gemma's ace rises from 11 to 15, the biggest relative jump, so the piece 2 matrix should show it is winnable at parity without extra grinding.

### Surf S1 gameplay candidate (2026-11-26)

ROM SHA-256 `0b98c2a687cf23cf0d527622f7984780e3966ce4735f9fa1994440969ade9def`. Iona grants HM03 once, retries after a full TM pocket, and grants it on the next talk in a save with existing trench clearance. The new gift paragraphs fit in two lines. mGBA blocked a prepared Swampert with Surf at the bank and in the party menu, both before and after the Dock Badge. A Floatzel learned Surf through HM03 and launched from Crown Landing. [Crown quay](.local/qa/sol-surf-s1/quay.png) · [Iona dialogue](.local/qa/sol-surf-s1/iona-dialogue.png)

The legacy Moor Road tarn save moved to the bank. Pending coordinate warps recovered to land on each corrected map. Two Save and Continue cycles preserved the surfing avatar and coordinates on Crown Landing's sea, the Moor Road tarn and the Breakwater–Brackish Shore seam. The seam worked in both directions. The validator passed 107 maps and Gen 9 trainer legality reported zero problems. The assembly scan returned the same advisories on the seven changed layouts as before S1. The Surf survey found 4,699 reachable water tiles across 20 maps and one newly reachable land tile, the existing Tidetop item islet. [Capture log](.local/qa/sol-surf-s1/capture.log) · [Continue checks](.local/qa/sol-surf-s1/continue-checks.log) · [Survey](.local/qa/sol-surf-s1/survey.log)

### Claude review: Surf S1 maps (2026-11-26)

Reviewed Sol's `dc7595e` on ROM `0b98c2a6…9def` together with Claude's layouts from `dfebd47`. **Approved with one tile fix, now applied.** The approval covers all seven changed maps. On six of them, Seabell Town (Breakwater), Route 1 (Brackish), Route 2 (Causeway), Lantern Town, Fogwatch Village and Moor Road, only the elevation bits changed, from 3 to 1. Metatile IDs and collision are unchanged, so nothing visible moved and the scores stand. The water that could be walked on is gone (C stays 9).

- **Crown Landing quay.** Row 40 now reads as Slateport's grass bank over the shore lip. The east and west ends close under the edge trees with native wall caps. The launch at (43,40) to (43,41) is readable from land and water, and Iona's gift lines fit their boxes. The 2×2 sea rocks are General `0x150/151/158/159` set in `0x170` sea, the same assembly Slateport, Lilycove and Routes 105–107 use. The square water patch visible behind them on some frames is Emerald's own non-animated rock background.
- **Fixed.** The east rock sat in the shore-lip row at (46–47, 41–42), so the brown bank edge broke above it. It now sits at (46–47, 42–43), matching the west rock's depth. mGBA shows the lip unbroken from land, (46,41) and (47,41) are now open water, and moving down from either cell is blocked by the rock. The net tile count is unchanged: two water cells were freed and two blocked. The rerun Surf survey still reports 4,699 water tiles and one new land tile, and the validator passes 107 maps. ROM SHA-256 `8ec9b833463e14ad82e515b7e56f45c7ee49eb16e8bc081d248b8d53347c6363`. [Land](.local/qa/claude-surf-s1/frames/east-from-land.png) · [Water](.local/qa/claude-surf-s1/frames/east-from-water-west.png) · [Collision log](.local/qa/claude-surf-s1/rock.log)
- **Scores.** Unchanged and at least 8 in every category: Crown Landing 9/8/9/9/9/9/9/9, and the six elevation-only maps as listed. Neon's rewalk of Sol's checkpoints is running on Sol's ROM. Gameplay sign-off waits for that report. The rock move doesn't affect any of its checkpoints.

### Surf S1 gameplay sign-off (2026-11-26)

**Passed on the final S1 ROM**, built from `e0bde13` with SHA-256 `8ec9b833463e14ad82e515b7e56f45c7ee49eb16e8bc081d248b8d53347c6363`. Neon verified Surf learned through the Summary move reminder before and after Renn, Iona's gift and retry, Crown Landing launch and dismount, the corrected water on all six maps, and legacy and pending Continue recovery. Two Save and Continue cycles kept the surfing avatar and position at the sea, tarn and seam. The Breakwater–Brackish seam worked both ways after reloading. [Pre-HM](.local/qa/neon-surf-s1/r12/row1.log) · [Iona](.local/qa/neon-surf-s1/r12/row2.log) · [Corrected water](.local/qa/neon-surf-s1/r34/row4.log) · [Continue and seams](.local/qa/neon-surf-s1/r56/run_all.log)

Neon's Row 3 layout comparison picked up the six-cell east-rock move committed in `e0bde13` after `dc7595e`. A byte-for-byte comparison against the Git layout blobs confirmed that both ROMs match their own source revisions and differ only in those six Crown Landing cells. On the final ROM, Surf launches from both restored lip cells at (46,41) and (47,41), and the north dismount at (47,41) returns to land. The 2×2 rock blocks movement from all four sides, including the three south and east approaches flagged in Row 3. All seven S1 checkpoints are covered by the rewalk and corrected-ROM check. [ROM comparison](.local/qa/sol-surf-s1/signoff/source-rom.log) · [East-rock recheck](.local/qa/sol-surf-s1/signoff/east-rock.log)

### Surf S2 Crown Landing gameplay checks (2026-11-26)

ROM SHA-256 `d1ec3f78df549f3f99b90cee02972077b8de26d5ed8c731f33b2a456f6a4ec18`, with Claude's reef layout from `d86654b`. The ferry clerk gives one Lv. 35 Lapras after Iona hands over HM03. mGBA exercised the pre-HM dialogue on a legacy clearance save, decline and retry, delivery to the party, full storage and retry into the freed PC slot. Both delivery paths survived two Save and Continue cycles and repeat talks. Lapras arrived with Ice Shard, Confuse Ray, Water Pulse and Brine. It learned Surf from the Bag and launched using its own party action. The compiled regional Pokédex preserves entries 001–123 and appends Lapras at 124. [Controller log](.local/qa/sol-surf-s2/controller.log) · [Lapras Surf](.local/qa/sol-surf-s2/lapras-surf.log) · [Pokédex comparison](.local/qa/sol-surf-s2/dex-rom.log)

The patrol blocks the reef throat at (24,43) and can be spoken to while surfing. With the shutdown flag set in a disposable fixture, slot 12 disappears and (24,44) opens. The approaches on either side stay blocked. The camera shows sea beneath the reef, and the west horizon for Ferry Run and the southeast water for Hush Trench remain within Crown Landing. The clerk and notice report the gate state. Two Save and Continue cycles preserved a surfing save at the open reef throat. A native S1 save and a pending coordinate warp on reef cell (20,43) resumed on the quay and stayed there after another Save and Continue. Pending coordinate fixtures covered all 16 new reef cells. [Patrol](.local/qa/sol-surf-s2/frames/patrol-blocking-reef.png) · [Reef horizon](.local/qa/sol-surf-s2/frames/reef-south-edge.png) · [Legacy Continue](.local/qa/sol-surf-s2/reef-migration.log)

The validator passed 107 maps, trainer legality found zero issues, and the assembly advisories matched S1. The Surf survey counted 4,683 water tiles and the existing Tidetop item islet as the only additional reachable land. The live transmitter event and sea connections belong to later packets. [Validator](.local/qa/sol-surf-s2/validator.log) · [Survey](.local/qa/sol-surf-s2/survey.log)

### Surf S2 Group A save and seam checks (2026-11-26)

ROM SHA-256 `446d2eeadfff5f6c453e49bada4276644c41e7350e45c27a1df6faf7ccce55c0`, with Group A layouts from `8bcf4a5`. Pending-coordinate Continue recovered all 42 newly solid cells with and without HM03. All 187 cells raised from elevation 1 to 3 across nine maps kept their coordinates and resumed on foot after HM03. Native saves made on the previous ROM at Breakwater's beach, Causeway's sea, and Reedbud's roof and raised bank stayed on foot through a second Save and Continue. Unchanged Causeway water preserved the surfing avatar. [Pending matrix](.local/qa/sol-surf-s2-group-a/pending.log) · [Native saves](.local/qa/sol-surf-s2-group-a/native.log)

The Causeway–Saltbloom path and Breakwater–Brackish Surf seam worked both ways. The new Causeway forest stopped Surf at x=61, and the reopened Route 1 pond supported launch and dismount after HM03 while staying closed to Surf before it. The validator passed 107 maps, the availability report matched the checked-in copy, and trainer legality found zero issues. The assembly scan added one tree-cap advisory at Breakwater (0,17). The pending rock-weir layouts and S3 tables were outside this build. [Controller log](.local/qa/sol-surf-s2-group-a/seams.log) · [Breakwater frame](.local/qa/sol-surf-s2-group-a/frames/native-0-Breakwater-recovered.png) · [Assembly scan](.local/qa/sol-surf-s2-group-a/assemblies.log)

### Claude review: Surf S2 maps (2026-11-26)

**Approved. S2's map work is closed.** Eleven maps changed between `d86654b` and `fc38f65`. Neon walked all 20 coast maps (`.local/qa/neon-surf-s2/`) and re-walked the Group A fixes 17/17 on ROM `7bb718c9…63bc` (`.local/qa/neon-surf-s2a/`). Sol's `3970f38` and `18fc944` cover the gameplay and save recovery. The edge calls are recorded in [Surf zoning](docs/phase5/SURF_ZONING.md#s2-edge-calls-claude-2026-11-26).

- **Shore elevation, region-wide.** 179 sand and grass shore tiles on 9 maps sat at elevation 1, which Emerald never uses for them, so Surf rode up onto dry sand. They're now at native elevation 3. Reedwater Loop's north pool becomes reachable, and Route 1's pond gets its native rim collision back and becomes surfable.
- **Composition.** Crown Landing gets a reef gate around the patrol anchor. Reedbud's pond gets an east shore and a solid roof row instead of a house standing in the water. Causeway's sea ends at a shore that meets Saltbloom's forest. Seabell's beach ends in a capped tree. Tidetop and Sedge Flats get river weirs.
- **Neon's first draft (weirs).** It closed every mouth in its sandbox, used only native rocks, kept the edge rows as water, and its evidence was complete. One fix was needed: the outer rocks sat on the bank-edge columns and cut squares into the sand banks. I moved every rock onto interior water and gave the edge tiles beside them collision. The draft still saved the layout search, so the trial counts as a pass.
- **Checks.** The validator passes 107 maps and the assembly scan returns 74 advisories, none on the changed maps. The survey finds 4,633 water tiles (the draft's count; the exact before/after survey in `2317375` gives 4,641) and no new regions reachable on foot. Edge hits on Tidetop go from 16 to 0, and on Sedge Flats from 21 to 4 (the cove's open horizon). In mGBA, both north weirs block. ROM SHA-256 `4cda958bc31aac9fcc888a2b01f92ba8e242c192d0d0adadd0b3a96e506f3f2a`. [Weir frame](.local/qa/claude-surf-s2/weirs/frames/Tidetop-weir.png)
- **Scores.** Unchanged and at least 8 in every category on all 11 maps. Every row above now links here. Accepted for Phase 7: where land meets the sea at a map corner, the single border draws trees over the off-map water.

### Claude review: Surf S3 tables and Gym guide hints (2026-11-26)

**Approved.** S3 (`54af1c3`) changes no layouts. It installs on the approved `fc38f65` weirs. The 36 cut-off water cells behind the weirs are the river scenery I accepted in S2, and Continue now moves legacy saves out of them. ROM SHA-256 `5e69eb151fb9d1e0fed77a38912d53004d154111f59cabc0d8896856fee81ce9`. Sol's [pilot notes](docs/phase5/SURF_ENCOUNTER_PILOT.md#installed-on-the-final-s2-layouts) cover the samples, seams, ponds and save checks, and I relied on them.

- **Tables.** The habitats read well. Freshwater Marill, Wooper and Tympole are inland, Shellos, Binacle and Wingull are on the coast, and Spheal and Sealeo are at Coldrun. Evolved slots respect their evolution levels: Gastrodon 30, Barbaracle 39 and Walrein 44.
- **For Gym curve piece 2 (Sol).** The Super Rod arrives with the Dock Badge. The new Super Rod rows at Foghorn Walk (35–38), Fogwatch (36–39) and Dry Dock (36–40) can then be fished before Halda, whose ace is Lv. 33. Wrackford's existing 38–41 rows already behave this way. Settle all of them together in the curve pass you already planned.
- **Gym guides (`d824abf`).** The type calls are correct: Froslass is immune to FIGHTING, Walrein takes super-effective ELECTRIC damage, Palpitoad is immune to ELECTRIC and takes 4× from GRASS, and Grass is super effective on Drednaw. The text is short and in the guide's voice. In the next build that touches Coldrun, change one line to warm it up: "FIGHTING moves crack ICE, but\nthey can't touch FROSLASS."

### Claude review: Gym curve piece 2 plan (2026-11-26)

**Approved as the direction, with four changes before the ROM candidate.** The plan (`62f0602`) changes no maps or dialogue. Tuning each stretch, leaving Halda's bands alone and keeping Reedwater, the Quarry and Moor Road as lower-pressure optional paths are all right. The junior swaps are legal at their fixed levels: Carkol at 23, Manectric at 29, Piloswine at 39 and Vanillish at 39. No line of junior dialogue names the old species.

1. **Project the candidate before building it.** Put the proposed levels into `project.py` and print a candidate column next to each current one. Targets: the complete main route with Share off arrives 0–3 below the ace. The required path with Share off arrives no more than 5 below. The complete route with Share on arrives no more than 1 above. Also put the one-Pokémon line from the log (9/16/20/23/27/31/35/39) in the doc, because it is the closest to the parity rule.
2. **Corwin's required path is a structural gap.** The required pair sits at 30 against a Lv. 42 ace. Moving two Medium Slow Pokémon from 30 to 37 takes about 22,000 EXP each, and Lis at 34/35 gives under 2,000. Level changes on Copperline can't close that, so the complete Copperline path is the design target for Corwin. The required-only path there needs 34 or higher (8 below the ace) and must still pass starter parity. Raise the optional field teams as proposed. Don't add gates. Orrin's required path (20 against 29) gets the same treatment if Ivo's third slot doesn't bring it to 24.
3. **Settle the rod bands in this candidate.** The Super Rod comes with the Dock Badge, so the Foghorn Walk (35–38), Fogwatch (36–39), Dry Dock (36–40) and Wrackford (38–41) rows are all fishable before Halda's Lv. 33 ace. Cap every rod row that is reachable before a Gym at that Gym's ace level.
4. **Nit.** `project.py` labels the first stretch `Mica`. Rename it `Gemma`.

The order stays the same: candidate projection, ROM candidate with the pinned legality check, a targeted Gemma parity check, then the six-run matrix. No map work is needed unless a later fix adds required fights, and I place those.

### Claude review: Gym curve piece 2 projection and weir Continue (2026-11-26)

**Both approved. Build the ROM candidate with the changes below.**

**Weir Continue (`2317375`).** Approved. Mapping each cut-off cell to a fixed bank on the open side of its own weir is clearer than routing it through the shore search, and the bank still goes through the collision check. 212 pending-coordinate cases, five native pockets and two Save and Continue cycles cover it. I corrected the 4,633 figure in my S2 notes above.

**Projection (`3f61a0f`).** All four review changes are done. Build the variant with all three layers from `optional-budget-sensitivity.log` (early buffers, Kiln Road slots and Copperline slots). It gets closest to the targets without adding gates. Complete Share-off then arrives 3/3/4/4/3/1/4/3 below the ace, so all eight are within one of the 0–3 target. Complete Share-on stays at or below +1 everywhere except Halda.

1. **Halda, Share on, 35 against a Lv. 33 ace.** Make one trim on the Renn leg's optional EXP, such as capping the Foghorn Walk optional trainers at 26. Leave Jory, Arden and Breck alone, and re-project. If Halda still projects at 35, keep it and document +2 as a deviation for the most generous configuration. Don't spend a second cycle on it.
2. **Required-path gaps are accepted as structural for this candidate.** At Orrin the required pair reaches 21 against a target of 24, at Corwin 31 against 34, and at Petra 35 against 41. The one-starter line reaches 40 against Walrein's 46. The model counts only eight wild wins per leg, so earned play decides. If an earned required-only run can't beat Orrin, Corwin or Petra at starter parity in two attempts without dedicated grinding, it goes back to me and I place a required fight. No new gates before that evidence exists. The 1–2 level misses at Gemma, Tilda and Renn are within the model's noise.
3. **Legality of the added slots.** The pinned legality check must clear every new slot. Bram's Gigalith 36 is a trade evolution, so it needs the alternative method documented under standard 16, or it should be swapped for Boldore. Swapping Camerupt 33 for Growlithe 24 on Edda is right.
4. **Rod caps approved.** That covers 46 Super Rod rows capped at 33, Binacle in twelve slots, Palpitoad for the one Seismitoad and the native weights preserved. The legality check also covers the shifted Palpitoad bands, which have a floor of 25.

The order is unchanged: ROM candidate with the pinned legality check, the targeted Gemma parity check for all three starters (separate first-attempt and retry results), then the six-run matrix. No map work is needed.

### Claude review: Gym curve piece 2 ROM candidate (2026-11-26)

**The build is approved. Gemma needs one more check, which blocks the six-run matrix.** Candidate `1e6d58f`, ROM `d2c25946…43fa`. The legality check, the evolution floors, the validator, the rod caps (41 rows at 33 and 5 Coldrun rows at 46), Gigalith via the Linking Cord, Halda's recorded +2 and the Coldrun guide all stand as reported.

**Why Froakie loses to Gemma.** The logs show the same exchange every time:
1. Froakie moves first and Water Gun deals about 20.
2. The Oran Berry restores 10.
3. Rock Tomb deals about 21 and drops Froakie's Speed. From then on, Rockruff moves first and two-hits Froakie.
4. The driver then spends three to five turns on Potions that heal about as much as each hit deals. Froakie attacks once more and faints, and Wooper at Lv. 4 comes in last.

Two things are wrong, and they need to be separated.
- **The driver isn't a fair player model.** It heals into a slower, losing exchange instead of attacking or switching. It kept Water Gun at Lv. 14 instead of Water Pulse. In the adapted run, Makuhita had Rockruff at 22 HP and in Arm Thrust range, but the driver healed three times.
- **Rockruff is a harder ace than Roxanne's Nosepass.** Nosepass has base 30 Speed and 45 Attack, so Rock Tomb never flips the speed order against a starter. Rockruff has 60 Speed and 65 Attack, so one Rock Tomb decides the fight against the frail Froakie line.

**Fix, in order:**
1. **Fix the driver and re-run Froakie on the same ROM.** Start from the earned pre-battle saves: the 12/12 save, and the 14/14 branch with Makuhita and Shellos. Attack when the foe is in KO range. Don't heal when the next hit undoes the heal. Switch to a partner with a super-effective move. Learn and use Water Pulse at Lv. 14. If Froakie wins by its second attempt at starter parity, there's no data change. Fennekin also needed its partners, so that's an even outcome.
2. **If it still fails,** replace Rockruff's Rock Tomb with Rock Throw, its Lv. 12 level-up STAB move. Keep Lv. 15, the Oran Berry and Gemma's TM gift and line. Her text explains Rock Tomb without her needing to use it. Then re-run the Gemma check for all three starters with the fixed driver.
3. **Only if that also fails,** remove the Oran Berry. Rockruff's level stays at Emerald's ace of 15.

Each step reports first-attempt and retry results, the turn-one starter and party maximum, and the ROM hash. The six-run matrix goes to Neon once all three starters pass.

**Re-check (`aa4ba8f`, same ROM): accepted, with no data change.** With the fixed driver, Froakie's earned branch lost its first attempt and won its second at 14/14. It got there through catches and the cave trainers, with no wild training. Froakie chipped Rockruff with Water Pulse and Quick Attack, and Makuhita finished Rockruff and Binacle. That meets step 1. Froakie has the thinnest margin of the three starters: Rock Tomb still flips the speed order, and Makuhita carries the fight. So the Rock Throw swap in step 2 stays the agreed fix if either Froakie run in Neon's six-run matrix loses Gemma twice. The matrix goes ahead on `d2c25946…43fa`.

### Claude review: Hush Trench H0 (2026-11-26)

**Accepted (`3d26ef9`, ROM `267e15d3…7685`).** The §10 IDs are reserved. The flags `0x28B`–`0x296` and `VAR_MERIDIAN_WELLS_STATE` (`0x40F7`) are defined, and the active trainer count stays 991 until parties are installed. Waterfall changes from `BADGE_UNLOCK` to `CANT_UNLOCK`, and the old badge argument is removed. In mGBA, the falls held at all ten climb bases on Copperline and Coldrun Pass, with eight badges and HM07. The control run on the previous ROM climbed, which confirms the test. Continue passed on both maps, on foot and surfing, from native saves and pending coordinates. Dive keeps its badge-7 gate, and none of the 107 maps has a Dive behavior. The legality check and the validator are clean. No map changed, so there's no score. H1 starts after I pick the assemblies from Neon's research.

### Claude review: Gym curve earned matrix (2026-11-27, `eeb07da`)

**Gemma passed: all six configurations won by attempt two at parity, and the Rock Throw fallback stays unused. Orrin met the required-fight trigger. Tilda and Nibs need diagnosis before any tuning.**

1. **Orrin: I'm placing a required fight on Kiln Road with an existing trainer, so no new ID.** Move **Beck from (12,8) to (23,28), facing east with sight 2**. The road through the middle of Kiln Road narrows to x 23–25 at row 28. Beck stands on (23,28) and sees (24,28) and (25,28), so every path south passes him. The cells on both sides stay open after the battle. His team and lines don't change. This touches only an event coordinate; the layout is unchanged.
   - **Done (`1bad8b1`, ROM `71dfd749…4352`).** Beck is at (23,28), and he triggers from both cells in native checks. Older saves that already beat him pass after two Continues. Nibs's Shellos is now Whismur Lv. 14 (Soundproof), which is neutral to all three starters. Legality is clean, and the validator passes 108 maps.
   - **Tilda diagnosis, accepted: test her as she is.** The stalls come from the driver, not the data. It used Water Gun on Growlithe, then lost the Water users to Torkoal's Clear Smog. A logged Super Potion never left the bag. It chose Quick Attack for 2 HP after a 12-HP Water Gun, and used a resisted Wing Attack on Carkol. The diagnostic retry that kept Ground and Water coverage for Carkol and Numel won at 21/21. The re-run uses checked item use, move choice that weighs damage, and coverage saved for the matchups that need it. Tilda's data doesn't change.
2. **The player model:** the matrix runs fled every wild battle. Froakie with Share on won no wild battles in its whole run. That's stricter than both the planning model (eight wild wins per leg) and the way Emerald's own curve plays. From now on, the driver fights the wild battles it meets while walking the route, doesn't seek them out or pace the grass, and logs how many it fought. Fleeing every battle is a stress test, not the parity standard.
3. **Nibs:** my approved trial added Shellos (Water/Ground) at Lv. 14 to Nibs, a required Pump House fight. It walls Fennekin, which explains ten losses and seven recovery wild wins. Replace that slot with a legal species at Lv. 14 that doesn't hard-counter any starter. Sol picks it.
4. **Tilda:** three runs stalled at 17–20 against a Lv. 24 ace. Sol diagnoses it the way we did Gemma (exchange logs, driver tactics, matchups) and sends me the findings before changing any data.

**Re-run scope (Vic, keep it lean): no re-run from New Game.** On the next candidate, resume from Neon's earned native saves:
- the three Tilda stalls, from their save before Tilda;
- the three Orrin runs, from their save before Kiln Road;
- Fennekin's Pump House stretch, for both Share settings, to confirm the Nibs swap.

Each run then continues through the untested Gyms, Renn to Petra, and the Summit legs. The saves came from runs that fled every wild battle, so these runs arrive a little low; that's the conservative direction. Log the wild battles fought on each leg.

### Claude review: Hush Trench H1 (2026-11-27)

**Approved. Hush Trench scores 8 or higher in every category, Crown Landing keeps its scores, and the trench sea-route piece is done.** Sol's wiring `9a93d3b`, ROM `53f78d61…b781`. My layout `9a1c9cb` is unchanged and its hashes match. Evidence: Sol's `.local/qa/sol-hush-h1-wiring/`, plus eight composition views of mine in `.local/qa/claude-hush-h1/walk/` (the mouth, the lane, mid-coast, the camp, north of the stack, the west and east channels, the south-west reef).

- **What works.** From the mouth, the markers lead down a calm lane between two north currents. The stack fills the bottom of the frame from row 48 on. The east channel between the stack's cliffs and the coast is the strongest view on the route. The beach is the only landing, and the Sluice pair flanking the door make the stop read at a glance. Rain over everything, with currents on both sides, gives the route its own identity among the Meridian sea maps.
- **Runtime (Sol):**
  - both seam directions at x 32, 44 and 59, with x 31 closed;
  - Surf launch is refused before HM03;
  - all four current runs;
  - all six trainer stops, including the native double;
  - the locked shutter;
  - five pickups that stay collected;
  - the healer;
  - rain and sun from `0x28A`;
  - Continue from each of Crown's four rock cells, the trench fallbacks, and a save on a current.
  - Legality is clean, and the validator passes 108 maps.
- **Scores:** T 8, V 8, W 8, N 8, R 8, C 9, F 9, G 9. Crown Landing's single rock blends into the reef gate (Sol's `seam-32-0-crown` frame), so its scores don't change.
- **Polish for the 9 pass (Phase 7):**
  - The south reef along rows 78–79 is an even fence of alternating rocks. Break it up with Route 131's crag groups.
  - The mouth (rows 0–12) is open water with two rocks. One more native formation there would help.
  - The coast repeats a four-row stratum. Add a cove or a step in the rim.
  - The stack is plainly Sky Pillar's island. That's accepted for native fidelity.
- **Polish installed (`aef9a8d7…8153`, Neon's draft from `.local/qa/neon-hush-polish/`).** The south reef is now Route 131/132 crag groups instead of an even fence. A 3×3 Route 131 boulder at (10–12, 9–11) gives the mouth a landmark. A Sky Pillar four-row cove at rows 67–70 breaks up the coast. All 115 cells are verbatim from native maps, and no event cell changed. My re-check: still no Dive or Waterfall behaviors; all 220 current cells exit into calm water; 28 seam cells; 1,874 reachable cells, all of which can return; max reachable x is 32; no reachable cell on an edge. The H2 build confirms it in mGBA. Scores stand until then.

### Claude review: Drowned Gauge Station H2 (2026-11-27)

**Approved. All three floors score 8 or higher in every category, and the station piece is done.** Sol's wiring `1250f41`, ROM `dc78bfef…91eb`, ELF `b3fa09d5…1b83`. Layouts as installed in `97d20df` (B1F, both states) and `a7ef376` (1F, B2F). Evidence: Sol's `.local/qa/sol-hush-h2-wiring/`, plus 16 mGBA frames of mine from fixtures on that ROM in `.local/qa/claude-hush-h2/walk/` (`sheet-1f.png`, `sheet-b1f.png`, `sheet-b2f.png`; script `walk.py`).

- **What works.** 1F opens on the drowned gauge: the drum and its railed basin fill the first frame beside the exit stairs, and the only way round them is the south corridor past Rusk and the required worker, so the hall reads without a sign. The west/east split is clean, and the shutter alcove reads as a closed room until `0x28A`, then as a doorway, on both floors. B1F is Shoal Cave's tide pair, and the flooded and drained states read at a glance; ladder A, ladder B and doorway C each sit where the puzzle needs them. B2F's twin turbines and the conduit over the shutdown console make the dais the obvious goal from the walkway.
- **Runtime (Sol):** the trench door both ways and its guard gate; Rusk's scene and repeat; both consoles from both halls; ladders A and B and doorway C in both states; the flooded return from B2F; both shutters blocked before `0x28A` and working with it; the B2F console locked while Vane is undefeated; six crew fights at parity; four persistent items; 23 pending and repeat Continue cases and two mismatched well saves. Validator 111 maps, Gen 9 audit clean.
- **Scores:** 1F T 8, V 8, W 9, N 8, R 8, C 9, F 9, G 9. B1F T 9, V 8, W 8, N 8, R 8, C 9, F 9, G 9. B2F T 8, V 8, W 8, N 8, R 8, C 9, F 9, G 9.
- **For H3 (Sol):** B2F can be crossed without entering Vane's westward sight, by row 7 or round the west well via (3,8). The console's defeat check already makes him required. If his intro is a coord trigger, it needs to cover both approaches.
- **Polish for the 9 pass (Phase 7):**
  - 1F's west hall between the console and the alcove (x 11–17, rows 2–5) is open floor. One more native Aqua machine set would fill it.
  - The closed shutter looks exactly like wall. Fine for now, since the shutdown text announces it, but a native panel beside each shutter would hint at it.
  - B1F is recognisably Shoal Cave's inner room. Accepted for native fidelity, as the trench's stack was.
  - B2F's walkway between the wells is plain floor. A narrower walkway with railings on both sides would read more like a causeway.

### Claude review: Hush Trench H3, Vane and the shutdown (2026-11-27)

**The shutdown is approved, and Crown Landing and B2F keep their scores.** Vane's battle piece closes when the six earned Vane pacing legs (queued with Neon) pass. Sol's wiring `c5fd936`, ROM `f2d79dd1…a042`. I edited the dialogue in `scripts.pory` (Vane's intro, rematch, post-win and exit lines, the Wingull cue, Iona's first and repeat lines, and four Crown residents), rebuilt in the shared engine (ROM `dda08cc3…acfd`, ELF `f139fb94…1f6f`) and re-ran Sol's scene checks on it with every page captured: `.local/qa/claude-hush-h3/` (`read.py`, `sheet.png`, logs).

- **Passed on my build:** both Vane approaches, the Drizzle turn-one parity (46 vs 46) and the whiteout to the Crown clinic with the shorter rematch line; the decline branch, the confirmed cut with the live B2F shutter, the Wingull cue, Vane's walk through the shutter to (20,9), the shutdown repeat line, trench sun and repeat Continue; Iona's first scene once and her repeat line, before and after Continue; the patrol lane both ways; the ferry clerk with and without the Lapras gift. Every edited page fits the box, with clean page breaks.
- **Not re-run on my build:** the controller win. The text changes shift the battle RNG, so Sol's seeded win took a different path. Sol's win on `f2d79dd1` stands as the runtime evidence; the edited post-win line was checked in the compiled script only.
- **Staging.** Iona at (53,39) under the lit lamp, with the sailor beside her, makes the return read as a homecoming. Vane leaving by the stair the shutdown just opened is the right last image for the station.
- **Scores:** no layout changed. Crown Landing's object 13 sits on open quay and blocks no path, and B2F's events don't change its composition, so both keep their scores.
- **Vane's piece closed (2026-11-27, Victor's call).** Victor approved closing on one clean hand-played win, with the other five starters folded into the Phase 5 campaign walk. Sol hand-played the earned Fennekin Share-on Crown lineage on `dda08cc3`, which inherits two Cloudstep training rounds and added no grinding. Of three starts at Delphox 49/49: the first lost, the second was cut off when the emulator session ended, and the third won on T15.
  - **Margin:** three fainted. Delphox and Mudsdale were at full HP. Four Full Restores and a Revive were unused.
  - **After the win:** the cut, both shutters, Vane's exit, the clear weather, the patrol lane, Iona's first and repeat lines, and 2/2 Save and Continue at Crown all passed.
  - **Sol's read:** a clear about two levels lower is plausible.
  - [Report](.local/qa/sol-hand-vane/REPORT.md). **Hush Trench is complete: Phase 5 is 12 of 27.**

### Victory Strait V1 gameplay checks (Sol, 2026-11-27)

ROM `823d1037…4dc3`, ELF `dcdb33f6…3592`. The mGBA walk covered both Crown seams in both directions, pre-shutdown legacy and pending Continue, repeat Strait saves on land and water, all 16 southward current runs, four Surf landings, the closed cave, the directional sign, and both pickups. Validator, assembly scan and Gen 9 trainer legality passed. Eda at (34,2) is the sole required swimmer. All four fights were played through, and Eda's defeat persisted on Continue. The compiled encounter slots and native Surf and rod samples matched the tables. The Rayquaza scene and the full pacing matrix remain outside this pass. Claude's map scores are pending. [Report](.local/qa/sol-strait-v1-wiring/REPORT.md) · [mGBA frames](.local/qa/sol-strait-v1-wiring/evidence.png)

### Claude review: Victory Strait V1 (2026-11-27)

**Approved: Victory Strait scores 8 or higher in every category, and the crossing piece is done.** Sol's wiring `8ae5ac4` on ROM `823d1037…4dc3`; my score fix below, on ROM `07572152…22ac`. Evidence: Sol's `.local/qa/sol-strait-v1-wiring/` (seams, Continue, currents, landings, items, fights, encounters) and my views in `.local/qa/claude-strait-v1/walk/` (`sheet-1.png`, `sheet-2.png`, `sheet-fix.png`).

- **What works:**
  - The reef lane reads at once from the Crown seam. Eda covers the only passage.
  - The atoll and the pocket give the shoals two clear, different landmarks.
  - The race reads as a band, with a calm lane beside it.
  - The headland island lands on one beach that faces the approach. The skirt walks round to the Victory Road mouth, and the pointer sign sends the player there.
  - `WEATHER_SHADE` sets the mood before the arrival.
- **Fixed in this review (layout only, no event moved).**
  - **Problem:** the middle of the strait and the approach to the headland showed whole screens of empty sea.
  - **Fix:** seven open-ocean rock groups (2×2 pinnacles and whitecaps) at (29,29), (35,27), (7,30), (24,47), (35,45), (20,52) and (30,52). The last two frame the beach approach.
  - **Checks:** clear of every event and sight line. The static check passes: 2,336 cells reachable, all returning, the only edge cell is (35,0), and every current ends in open water. Validator passed (112 maps).
  - **Hash:** layout `map.bin` `4aa054db…8448`.
- **Phase 7 polish:** a second visible item (`0x299` spare), and a little more detail on the island's south skirt.
- **Scores:** T 8, V 8, W 9, N 8, R 8, C 9, F 9, G 8. **Phase 5 is 13 of 27.** V2 (the arrival scene) is next.

### Claude review: Victory Road (2026-11-28)

**Approved: all four Victory Road maps score 8 or higher in every category, and the four Victory Road pieces are done** (the climb, the Rayquaza encounter and retry, Finn's last battle, the League gate).

Sol's wiring is `96ead1d`, `5800905` and `0e889b6`, on ROM `7faff944…c989` (ELF `4202e513…`). The layouts are mine (`20cb3c8`, [VR packet](docs/phase5/VICTORY_ROAD_ZONING.md) §12–§13). Evidence:
- Sol's `.local/qa/sol-victory-road/REPORT.md`: every warp both ways, sight lines, pickups, pending and repeat Continue on each map, Rayquaza's seven outcome states, Finn's lanes, win and whiteout, and the badge lanes.
- My 48 camera views in `.local/qa/claude-vr-score/` (`walk.py`, `sheet-*.png`).

- **Victory Road 1F.** The still pool reads as the landmark from the pool hall, with a clean rock lip and the sea rock. The bridge spans a real floor channel, and the underpass works. The doorway with its lintel reads as the way on, with 1010 beside it. The shortcut pocket's item shows from the ledge row. The walls follow native wall thickness, and I found no fragments at camera scale. T 8: a few stepped corners in the channel and at the hall's west end are plain. Polish idea: more floor variety in the long gallery.
- **Headland Ledge.** Four grass tiers switch back up stairs cut into the cliff, with pink plateaus breaking up the faces. Sky surrounds the upper cliff, and the strait shows at the foot. Rayquaza coiled on the Sky Pillar terrace is the strongest picture on the climb (V 9, N 9). Sol's assembly scan lists rock-base candidates. In the frames these are the rule-tiled foot and side words: they read cleanly, with a few small side-edge stubs at tier ends. Phase 7: hand-finish those ends.
- **Victory Road Upper.** The crystal ring around the smooth dais reads as a chamber, and the stair and summit run lead to the doorway. W 8 and N 8: the plainest of the four. Polish idea: a second landmark on the summit run.
- **League Gate.** Ever Grande's facade, both arches, the brick path and the rippling beds give a proper ceremonial approach (T 9, V 9, G 9). Finn's choke under the cave mouth is three rows deep with the drop behind it. The guard arch is the only way north.

**Dialogue:** Sol's Finn, guard and Rayquaza lines are approved as drafted. They're short and warm, and Finn's Wingull listening beat lands.

**Provisional balance, for the League pass:** Rayquaza Lv. 56; Finn Pelipper 49, Magnezone 50, Roserade 50, Lycanroc 52. Delphox was highest at turn one of all seven fights.

**Not yet tested:** full pacing, natural rare rolls, and the real Hall of Fame reset of Rayquaza's tried flag (League slice). The League doors stay closed until the lobby exists.

### Claude review: League L1 (2026-11-28)

**Approved as structure.** Sol's `cb02464`, on ROM `2e91410d…cc6b` ([report](.local/qa/sol-league-l1/REPORT.md)). Twelve group-75 maps (116–127) on the pinned native layouts:
- the lobby, with heal 54 and the native shop;
- Mira, Anvil, Sable and Liss in Phoebe's, Sidney's, Drake's and Glacia's rooms;
- the five halls, Iona's chamber and the Hall of Fame.

The interiors are Emerald's own, unchanged, so I scored them from Sol's key frames (lobby arrival, send-off, shop, halls, Iona's entrance, each battle, the Hall of Fame record, the credits and the post-credits Crown clinic) rather than from a separate walk. They read cleanly with Meridian's people in them. W 8 for the chambers: they're native Hoenn rooms and carry no Meridian landmark. Phase 7 may theme them.

Sol's checks passed:
- every room in order, a whiteout and fresh attempt at each, and Save/Continue in every hall and around each chamber;
- Hall of Fame save → Crown Landing Clinic;
- Rayquaza back on the uncaught save and hidden on the caught one;
- all three starter credit slides and the legacy resolver;
- a repeat round with no repeat roll.

The credits open with "POKéMON MERIDIAN" and a "Built on POKéMON EMERALD by GAME FREAK / pokeemerald-expansion / RHH contributors" page. Emerald's own staff roll follows as attribution. A custom Meridian scene is Phase 7, as approved.

**Dialogue:** approved as drafted, with one edit. The lobby guard now says "MIRA of the ELITE FOUR waits beyond this door. Once you step through, there's no turning back until it's over." It was "We'll be here when you come back", which read oddly before the run. Text only; it ships in Sol's next build.

**Closed pieces:** the League lobby, the Hall of Fame and credits, and continuing after the Hall of Fame. **Still open:** the Elite Four and Champion Iona. Their structure is done, but their parties are provisional (Mira 53–55 through Iona 55–59) until the League balance pass. That pass uses Neon's pacing close-out.

### Claude review: Gull's Rest G0 hub (2026-11-28)

Walked on Sol's `70dde2a` ROM `09e9f587…`, using the post-HoF quay fixture `283001ad…`. I took 16 Harbor views and 15 Heights views, including both sides of the seam (`.local/qa/claude-gullsrest-score/sheet2-*.png`). Sol's report covers the 16 door round trips, the 11 signs, the ferry in both directions, the pre-HoF gate, and v1 Continue.

- **v1 → v2.** The first walk, on `6b38f022`, showed garbage across the seam, because a connected map is drawn with the current map's secondary tileset. In v2, every cell within 9 columns of the seam, on any row visible from the other side, uses General primary tiles only. That means a sea cove, a tree belt across the seam, and the road with its rail and rock seawall. The matched frames show it clean in both directions. The rail across the seam now matches too (Heights `map.bin` `f9b50b5b…`, rides the next build).
- **Gull's Rest Harbor.** The quay lands under the flags with planters, and the Dome stands on its plateau straight ahead (W 9). The Factory, the clinic, the rematch hall and the Pike garden each face the square or the street, and every door is the native assembly. T 8 and V 8: the square is wide and plain, and the west grove is a uniform canopy.
- **Gull's Rest Heights.** The road comes in under the tree belt to the Exchange and Ranking Hall row, and the stairs climb to the Tower terrace. The Tower is the island's landmark (W 9), with the Palace garden and the Pyramid plaza on either side. The Arena sits on its rock pad and the lounges on the seawall. G 9: every facility is Emerald's own piece. T 8, V 8 and N 8: the terrace promenade is a broad empty band, and the lower-east lawn is generic.
- **Phase 7 polish ideas, for 9s:**
  - break up both squares with trees, benches or a statue;
  - vary the groves with lawn edges and flowers;
  - give the Heights terrace a planted median;
  - give the Harbor pier a lamp or bollards.


### Claude review: Phase 5 campaign walk (2026-11-29)

**Passed. Phase 5 is 27/27.**
- **ROM:** Sol's `cd3fd0d` lever-3 build, `326d570d…`.
- **Line:** Fennekin with Exp. Share off, from Sol's earned pre-Renn save (`cb7e3da6…`) to the Hall of Fame. The pre-Renn save covers Badges 1–4, which were earned under fair play on the earlier line.
- **Method:** Neon's scripted fair-player driver, with no agent hand play, under [CAMPAIGN_WALK.md §7](docs/phase5/CAMPAIGN_WALK.md#7-automated-target-battles-victor-2026-11-28). Each target ran N=20 at starter = ace + 2, with ace + 4 as the fallback. The walk added Save, Continue and a clinic check at every leg end, a restock before every target, and the League kit.
- **Faults:** zero map, warp or script faults across Legs 1–7. Evidence: `.local/qa/neon-campaign-walk/REPORT.md`.

| Target | Result | Starter at turn one |
| --- | --- | --- |
| Renn | 20/20 at +2, after levers 1–3: Pelipper Water Gun, the driver's ace-answer rule, Drednaw Water Pulse | 33 |
| Halda | 20/20 at +2 | 35 |
| Corwin | 20/20 at +2 | 44 |
| Petra | 12/20 at +2 | 48 |
| Finn (Crown) | 16/20 at +2 | 49 |
| Vane | 15/20 at +4, after the restock and team-level rule | 52 |
| Finn (summit) | 20/20 at +2 | 54 |
| Mira | 20/20 at +2 | 55 |
| Anvil | 20/20 at +2 | 55 |
| Sable | 17/20 at +4 | 59 |
| Liss | 8/20 at +2 | 59 |
| Iona | 13/20 at +4 | 63 |

Parity held at every turn one. Rayquaza fled after one Great Ball and returned after the Hall of Fame, as designed. The Hall of Fame, the credits and repeat Continue all passed. The money ledger matches Sol's model exactly: 51,780 earned, 36,200 spent and 14,404 lost to whiteouts by the lobby (`GYM_CURVE_PIECE_2.md`, money check).

**Closes:** Finn and Petra balance, the Badge 8 pacing runs, route and wild re-pacing, the campaign walk, and the Phase 4 acceptance walk to the Victory Road approach.

**Untested, and carried to the Phase 7 full-game pass:**
- Turtwig and Froakie past Badges 3–4;
- Exp. Share on;
- the other starters through the League;
- optional side routes;
- the post-HoF Rayquaza recapture at Lv. 70, which Sol checked by fixture.

## Claude review: Ferry Run and the Rematch Hall (2026-11-29)

**ROM:** Sol's ferry-hall build (`.local/qa/sol-phase6-ferry-hall/`, ROM `54c1867a…`), with my quay fix `ebfa1ab` already in it. There were 14 views, 12 on Ferry Run and one inside each neighbour at its seam. [Sheet](.local/qa/claude-ferryrun-score/sheet.png) · [Walk](.local/qa/claude-ferryrun-score/walk.py)

**Ferry Run: T 8, V 8, W 9, N 9, R 8, C 9, F 9, G 8.**
- **Route.** It reads as one clear sea lane. You come out of Crown Landing's west channel, run south along the wooded headland, then turn east into the Harbor's south sea.
- **Look.** Five grassy islets, wave rocks and the swimmers break up the open water. The headland's tree wall is the route's landmark, and it also screens off the unreachable band.
- **Seams.** Both seams show their neighbour correctly from either side. From Ferry Run, the Harbor's west cliff shows its paving and rail row correctly. All tiles are primary, so the shared tileset causes no garbage.
- **Fix in this review.** The west edge was a one-tile rock wall standing in open sea, rows 0–51. I turned it into water, so the map edge now blocks the way it does on native sea routes. Only cells in columns 0–2 changed. No events, warps or seams moved. The new layout is `ab57a2ad…`.
- **Polish target for 9.** The middle stretch (rows 16–40) is wide open water with only two islets. One more reef or rock cluster near x 10, y 33 would help T and V.
- **Quay bypass.** Closed in `ebfa1ab`. Sol re-traced from the ferry and all six door arrivals, and every one stops on foot at the quay edge.

**Rematch Hall teams (slots 755–763 and 768): approved.**
- Each Leader keeps their type and gets five Pokémon at Lv. 60–69. Rowan and Marin are at Lv. 64–70, built on their story team plus Staraptor.
- Items and abilities fit each team, for example Drought with a Heat Rock and Drizzle with a Damp Rock.
- Two Leaders share a species: Ludicolo (Isla and Renn) and Coalossal (Gemma and Tilda). That's acceptable, because each runs a different ability and role.

**Hall dialogue:** edited in `e4b8b16`.
- The host's two lines and the rival's lines are rewritten.
- Orrin's and Petra's openers are changed. Petra's line spoke as if she were up on a mountain, but the hall sits beside the sea.
- Corwin's line got a small edit.

## Claude review: postgame coast and survey chapter 1 (2026-11-29)

**ROMs:** Sol's coast build `9800210` (ROM `9a15cf70…`, `.local/qa/sol-postgame-coast/`) for the maps, and Sol's chapter 1 build `894a217` (ROM `40d32742…`, `.local/qa/sol-survey-chapter-1/`) for the survey. There were 40 views across Farwater, Newmoon, the rig and Crown's east band. [Farwater sheet](.local/qa/claude-coast-score/sheet-fw.png) · [Newmoon sheet](.local/qa/claude-coast-score/sheet-nm.png) · [Rig sheet](.local/qa/claude-coast-score/sheet-rig.png) · [Rig seams](.local/qa/claude-coast-score/sheet-rig-sea.png) · [Walk](.local/qa/claude-coast-score/walk.py)

R is a dash on all three maps because no trainers or items are placed yet. Chapters 3–5 add them, and I score R when they land. The other categories are final.

**Farwater Shoals: T 8, V 8, W 9, N 9, R —, C 9, F 9, G 8.**
- **Seams.** Crown's east band and Gull's Rest Heights both draw cleanly from Farwater on the shared Frontier East secondary, with no garbage tiles. The rig seam at the south edge shows open sea from both sides.
- **Composition.** The west coast reads as the far side of the Heights cliff. The east rock stacks and the Manaphy sandbar give the route two landmarks. Four sandbars are plain sand. Sol's chapter 4 swimmers and items should sit on them, so they aren't blocking.

**Newmoon Islet: T 8, V 9, W 8, N 8, R —, C 9, F 9, G 8.**
- The horizontal fog suits Darkrai's island and doesn't hide the path. The pier, cliff steps, winding forest path and flowered clearing read in order from the landing. The west pocket at (7–9, 20–21) is a dead end, so it needs the item §8 suggests.
- The Ferry Run seam is open water on both sides.

**Salvage rig: T 8, V 8, W 8, N 9, R —, C 9, F 9, G 8.**
- The deck vocabulary of rails, hull, derrick lattice, stacks and console reads as a working rig under shade. The pier, hull stairs and platform stairs line up.
- **Fixed after the walk:** Sol's three sealed deck pockets. Crates moved from (7–8, 11), (10, 14) and (21, 15) into (7–8, 10), (10, 10) and (21, 10), which closes the pockets into crate nooks. A flood fill from the pier now reaches every walkable cell. The new layout is `2653b47b`, which replaces `da04c4ac`. No events, seams or stairs moved, and the fix rides Sol's next build.

**Crown Landing east band:** it holds its current scores. The trimmed path and the grass band show cleanly from both Crown and Farwater.

**Survey chapter 1 (`894a217`):** accepted. The six encounter objects sit on readable cells beside their gauges ([sites](.local/qa/sol-survey-chapter-1/site-review.png)), and Sol's validation covers all 24 outcomes, rearming and legacy Continue. I made a Gen 3 voice pass on Larch, the eight gauges and the rival's chapter 1 lines (`e7daf8f`, text only). It ships in the next build.

## Claude review: survey chapter 2 and the Regi chambers (2026-11-29)

**ROM:** Sol's `21b3b34` (ROM `b77622dd…`, `.local/qa/sol-survey-chapter-2/`), which includes `e7daf8f`, rig `2653b47b` and the §9 parents. [Sol's frames](.local/qa/sol-survey-chapter-2/review.png) · [My frames](.local/qa/claude-ch2/sheet.png)

**Accepted.**
- **Doors.** All three §9 doors match the composition in both states.
  - Tide Caves shows the braille wall, then an open arch.
  - The Icehouse shows an ice rock, then an ice ladder.
  - The Wrackyard boulder shows a cave mouth that reads like Emerald's native Regi tombs.
  - The parents keep their scores.
- **Chambers.** The three chambers are native layouts with the braille gate open on load. They're scored together: T 9, V 8, W 8, N 9, R 9 (the Regi), C 9, F 9, G 9.
- **Rig fix.** It's verified in the game: the crate nooks hold and the strips are open.
- **Dialogue.** I made a Gen 3 voice pass on Vane, Larch's chapter-2 reports, and Tera, Merrin and Greer (text only), which ships in the next build.

## Claude review: survey chapter 3 (2026-11-29)

**ROM:** Sol's `e2d25b9` (ROM `ab254897…`, `.local/qa/sol-survey-chapter-3/`). [Frames](.local/qa/sol-survey-chapter-3/review.png)

**Accepted.**
- **The Heights scene.** The moonrise night palette reads well on the Heights rail. Cresselia sits on the promenade where the rival points.
- **Darkrai.** Darkrai stands in the Newmoon clearing at (16, 12), the islet's landmark.
- **Newmoon R scored at 8.** Three pickups reward the side cells:
  - the Dusk Ball in the west pocket (8, 20), the dead end §8 asked to reward;
  - the Max Revive on the path at (12, 24);
  - the Lum Berry in the clearing at (20, 14).
- **Coverage.** Sol's validation covers the wait, the decline, both rivals, all Cresselia and Darkrai outcomes, Feather recovery and fateful delivery. Hardware without an RTC is untested. The staged moon doesn't need a clock.
- **Dialogue.** I made a light Gen 3 pass on the harbor clerk, the Feather bag-full and receipt lines, and the rival's resolution, text only. It ships in the next build.

## Claude review: survey chapter 4 (2026-11-29)

**Accepted.** Sol's `e93d97f`, ROM `223f3d18…24b1` (built outside `.local/`), with evidence in `~/Documents/Codex/Meridian/chapter-4-restoration/` (`review.png`, `VALIDATION.md`, 19 walk saves). I relied on Sol's mGBA checks and frames, per one check, one checker.

**Farwater Shoals R 9.** Every landmark pocket now pays off. The Pearl String sits in the west cove, the PP Up in the west pocket and the Rare Candy on the east sandbar, and the Max Ether is on the north sandbar. Four swimmers (Lv. 60–64) cross the x 5–20 lane with six-tile sight and stay off the sandbars and coves. The south sandbar holds Manaphy's egg keeper at (11,55), beside the low rock, as the reward at the end of the lane. Nelle's repeat line points the player south to it.

**Latias and Latios.** Latias at Victory Strait (22,17) floats in open water beside the tall rock and the white shallows, and Latios at Ferry Run (7,22) sits off the rocky sandbar. Both are visible from the lane, and Larch's Survey Log names each spot. The other ratings on both routes are unchanged.

**Gate.** The turn-back fires at Crown (59,41–44) and Heights (55,47), including before the League on the Crown side. It uses a plain tide line, with no field-move obstacle.

**Voice pass and a fix.** The Egg keeper's gift line had lost its `\p` (it would have shown "warm.pI"), so I restored it. I also rewrote the gift and full-party lines so the full party is named as the reason. Nelle's intro mentioned rain on a sunny map, so I changed it to "Rain or shine". Larch's notes now credit the swimmers who saw the pair. These are text-only changes, built in the next shared build.

## Claude review: survey chapter 5 and the finale (2026-11-29)

**Accepted; Claude finished it.** Sol built chapter 5 almost to the end, then his thread died with a provider 400 and his usage was nearly spent, so Vic had me take over. Sol's work was uncommitted, and his last check had caught one illegal partner move (Gardevoir's Helping Hand). I made three changes:
- **Partner team.** It's now three of the rival's own Pokémon: Pelipper 63, Staraptor 64 and Lycanroc 65 with a Sitrus Berry. Every move is Gen 9 legal, and spread moves that would hit the player's side are left out. This replaces Sol's Mudsdale and Gardevoir, which didn't match Rowan and Marin's established team.
- **Text.** Fixed the casing of "CHIEF:".
- **Build.** I rebuilt in the shared engine: ROM `bc6c1d33…`. The validator passed on all 139 maps, and all of Sol's chapter 5 checks pass on this ROM: the rig lead with a full party, the gate both ways, legacy and pending Continue, cancel, loss and retry, the three crew trainers, both pickups, the debrief, and Larch's report. Sol's scripted tag-win driver stalled in the party menu after a faint, so the Rowan and Marin wins ran with the foes held at 1 HP (`tag_win_seeded` in `check.py`). Both won, kept the party order and passed repeat Continue. That run covers the post-win script, not battle balance. Logs are `claude-*.log` in `~/Documents/Codex/Meridian/chapter-5-finale/`.

**Salvage rig R 9.** Three crew trainers (Tam, Loa and Kell) guard the west walkway, the east walkway and the lower deck. The Max Elixir and the Ability Capsule sit beside the crates at (7,11) and (21,11), so both walkways pay off. The platform ends with the tag battle against Rusk and the chief at the transmitter console. The weather is shade.

**Story.** The rig opens on the first visit to Farwater's south sandbar, not on the Egg, so a full party can't stall the story. Rusk's motive is lost wages and one last signal to lure something rare to sell, and he leaves to tell his crew the truth. Iona's debrief on the Heights unlocks her Rematch Hall bout, Lv. 66–70 with Metagross as her ace, which ties the rival's Hall ace. Larch's report at the Lab then rearms any late, uncaught encounters.

## Claude review: Clay Ridges Reserve (2026-11-30)

Phase 7 piece 4, the Safari Zone. Final ROM SHA-256 `c32244bbd7e77076b1f039d31e1428a392a20b0d5568820606f31cc57c412a3e`. This covers Claude's layouts (`b8a5bf6` plus the scenery pass in this commit), on top of Sol's gameplay (`cf858d0`, `6867b65`). Evidence: `.local/qa/claude-p7-safari/` (`views.py`, 28 frames in `frames/`, `doors.py`, `scan.log`, `validate2.log`).

**What was checked**
- **mGBA walks.** 28 scripted views ran across Clayturn's east end and all three reserve maps. Every target was reached by a real D-pad walk from the lodge arrival, the Pit → Kiln seam and the Kiln → Ridge seam, with wild encounters off. Sol's runs cover all six seam lanes both ways, both hut exits, the lodge prompt (cancel and exit), time-up, retire and repeat Continue on `d64dbe80`. That ROM differs from this one only in Pit Ponds and Ridge Scrub scenery cells, which move no events.
- **Doors.** The General house's painted door is `0x021`, the animated door on column 1. Both houses moved one tile right onto the wired (32,22) and (32,9). In mGBA the Rest Hut door warps natively, and the lodge door now opens Sol's leave prompt.
- **Ponds.** All 134 pond tiles are the native fishable Safari NW/SW assembly (MB `0x10`, elevation 1), with the `0x002` bank under each bottom row. The rounded `0x0C8`–`0x0DA` pieces are walkable shallows (MB `0x16`), not fishing water, and are gone. All three rods hooked from the banks in Sol's run.
- **Static checks.** `scripts/validate-content.py` passes 144 maps, and the Kiln Ruins (14,2) dead-end advisory is closed. The only advisories left are two pockets behind the desk in the native Gate interior. The assembly scan shows no Clay Ridges or Clayturn findings. A local copy of the scanner falls back to the engine for native-reuse layouts. The shared script still errors on `Route121_SafariZoneEntrance`; tell Sol before changing it.
- **Town Map.** CLAY RIDGES RESERVE has a cell at (18,8), east of Clayturn, with a road link.

**Notes per map**
- **Clayturn Town (52×24).** The main road runs on to a green-roofed gatehouse at the east end, with a sign. Columns 0–43 are byte-identical. V stays 8 because the gatehouse reuses the Drivers' Rest assembly, so the town has two matching civic halls.
- **Pit Ponds.**
  - The landmark is the Old Pit, a stepped flooded clay pit, with drying racks on its dredged clay bank. The Pearl is there.
  - The reed pond and the small west pit are also fishable.
  - The lodge sits at the plaza, and the trunk path north is readable from the arrival.
  - Scenery pass: a spoil heap south of the reed pond, a tree pair on the west field, and flowers at the small pit.
- **Ridge Scrub.**
  - Clay mounds and scrub, with a sand flat in the middle field for the Trapinch and Sandile flavor.
  - The Red Terrace is a raised clay yard with stairs, and the Soft Sand is on it.
  - The east lane drops over two one-way ledges back to the plaza, with a tree line so the lower lane can't be entered from the side.
- **Kiln Ruins.**
  - The landmark is the sealed old kiln (Kiln Road's terrace with its arch), in a walled clay yard with racks and stairs. The PP Up is there.
  - The rest hut is beside it, and a sign explains the kiln.
  - A tree band now closes the strip behind the yard.
- **Gate and Rest Hut.** Both are native Emerald Safari interiors. V is 8 because they keep Lilycove's Safari furnishing.

**Not checked:** animation frame by frame, a physical cartridge, a full campaign run past Badge 4, and the catch odds on this exact ROM (Sol's compiled batches ran on `146debfe`, and the rules code is unchanged since).


## Claude review: Neon's ferry fix, the first trial-lane commit (2026-12-01)

Neon's `7084136` is **accepted**.
- **The change:** two `sign` bg_events at (26, 46) and (27, 46) in `MeridianGullsRestHarbor/map.json`, both pointing at the existing ferry script. It touched only that file, and the new events are appended after the existing ones, so existing event indices don't change.
- **Why this fix:** bg_events at elevation 0 match from the elevation-3 dock. The object itself is pinned to the water's elevation, so it can't be fixed by changing its elevation.
- **Shared ROM `9aafc4c2`:** 9/9 pass covering the dock, water boarding, the round trip with followers on and off, and legacy pending-warp and repeat Continue. The validator passes.

## Claude review: piece 17, Copperhold, Wrackford and the Gym tile pairs (2026-12-01)

These are Claude's own layout changes, on shared ROM `cec35a9e`. Evidence is in `.local/qa/claude-p7-polish/`: `p17walk.py`, its logs and the frames.

**Copperhold.**
- **The river seam (W).** Copperline's river used to run off its south edge into Copperhold's tree tops. It now continues into a pond behind the relay HQ, as the HQ's water intake.
  - **Tiles:** the same General pond water as Copperline (`0B8`/`0A1`/`0BA` at elevation 1), at x 40–49, rows 0–10, with the `002` bank on row 11.
  - **Alignment:** the edges match Copperline's river at x 16–25 exactly through the `up` 24 connection.
- **The hedge column at x 28, rows 0–7 (T).** It's now a vertical fence (`542`), a railing between the north path and the Gym terrace. A first draft used grass, and the validator caught that it let players walk onto the tram-only terrace. The fence keeps it blocked, and the validator passes on 144 maps.
- **mGBA:**
  - Surfing from the bank north across the seam into Copperline and back, then landing.
  - Walking the north path both ways across the Copperline seam.
  - The fence blocks.
  - Legacy saved and pending-warp Continue, each with repeat Continue.
- **Scores.** T and W rise to 9. R and F stay at 8 until piece 16's earned pacing runs re-score them, as the polish notes ask.
- **Sol:** asked to add a Copperhold water table (Copperline has only a land table, so there is nothing to mirror).

**Copperline.** W rises to 9 with the river's new course. T and V stay for the Act 3 pass.

**Wrackford Port.** The plain north lawn has a purpose now, using native Slateport props on grass:
- a boat-repair corner, with an upturned hull (`265`–`267`) at (14–16, 7) above a beached rowboat (`26D`–`26F`) at (15–17, 9);
- two crate stacks (`32E`/`32F`/`33E`/`33F`) along the warehouse at (26–27, 4–5) and (26–27, 7–8);
- flower beds by the clinic and the Gym approach.

No events moved. Every walkable cell stays connected except the 14 now blocked. In mGBA every new prop blocks and the flowers stay walkable, and legacy saved, pending and repeat Continue pass. T, V and G rise to 9. R stays at 8, because the lawn adds no reward.

**Gym tile pairs.** The flagged hits in Copperhold, Cinder, Highmoor and Bellmouth Gyms are secondary tiles touching copies of themselves that Emerald's reference maps never place that way. Checked by eye, they are all ordinary repeats of floor, brick, wall lattice, mat or railing, and they render correctly. Nothing changes. The renders are `pairs-*.png`.

## Claude review: piece 18 slice 1, Seabell to Saltbloom (2026-12-01)

These are Claude's own layout changes, on shared ROM `d8ddbb45…`, which includes Sol's Exp. Share default, `d500b337`. Evidence is in `.local/qa/claude-p7-act1/`: the scripts `kit.py`, `capwalk.py` and the per-map drafts, plus the `cap/` frames and `cap-sheet.png`.

- **Seabell Town (V 8 → 9).** The northeast corner had staggered trees with 1-tile grass slivers leading nowhere, plus a hedge column (`0C7`) at the Route 1 seam. It's now a clean dense forest block, x 26–31 down to row 11 and x 24–25 to row 3, paired to Route 1's forest across the seam. The lab's east side is a small yard with three flower tiles. R and G stay at 8.
- **Route 1 (V 8 → 9).** The 24-tile east straight now dips one row at x 44–49 and rejoins at x 50, so the sign and the Lantern seam stay put. The rectangle of tall grass south of the ledge has irregular ends. In mGBA, a 24-step walk along the road went through the bend into Lantern Town.
- **Lantern Town (no score change).** The hedge stub at x 31, rows 6–7, under the tunnel rock is now a tree pair. The shore hedge at (30–31, 18) is a tree, on both sides of the Route 2 seam. V stays at 8 for the lamp stand-in, which is Neon's piece 22.
- **Route 2 (T 8 → 9, V 8 → 9).** The hedge bands along the top, the whole east edge and the shoreline are now native 2-wide tree stacks, using the upper (`1D4`), lower (`1DC`) and trunk (`1E4`) tiles. Odd leftover columns use single bushes (`0CE`). G stays at 8 for the repeated mound shapes, which are on the list for Route 3.
- **Saltbloom Town (V 8 → 9).** The hedge ring is now forest. The empty grass lane on the west edge, x 1 rows 1–7 and 18–20, is closed. G stays at 8 for the grove and drying-bed spur advisories.

**Checks.**
- The validator passed 144 maps.
- In mGBA, frames from twelve positions match the renders. Two fixture placements landed off-target (Route 2 top, Saltbloom south), and the renders cover those areas.
- Collision diff: Route 1 and Route 2 are unchanged. 42 cells are newly blocked, listed in `newly-blocked.txt`: 30 in Seabell, 10 in Saltbloom and 2 in Lantern. Old saves standing on them need a stateless Continue relocation, like the existing Reedbud spit one. **Sol added it** in `be757a2b`, extended in `80a04c8a`, so the gate is closed.

**Follow-up: the remaining 8s (same day, ROM `bdccd652…`, which matches Sol's private draft byte for byte).**
- **Saltbloom G → 9.** The dead-end grass lane beside the drying beds (x 31–32, rows 16–23) is now a tree stack joined to the east forest. The survey gauge sits between two bushes.
- **Route 2 G → 9.** The three identical 6 × 3 rock mounds now come in different sizes. The west one is 6 × 4 and grew into the blocked tree row above it. The east one is 4 × 3, and its old right column became the tall grass beside it. The shore mound is unchanged.
- **Seabell G → 9.** The west forest edge is a clean stack at x 2–3. The two north hedges are now lower canopy halves. The open strip at x 14–17, rows 0–1, which read as an exit, is now two tree pairs, and a leftover stump above the lab is gone. **R stays at 8.** A hidden pickup in the lab yard would need a reclaimed save flag, because the native permanent item-flag range is full, so Sol left it out.
- **Relocation.** Sol's `80a04c8a` relocates all 67 cumulative newly blocked cells, and 134 mGBA cases passed. Claude's frames from seven positions match the renders. The validator passes with no spur advisories on these maps.
- **Lantern Town V and G stay at 8** until the lamp stand-in is replaced in piece 22.

## Claude review: piece 18 slice 2, Tidetop to Old Quarry Road (2026-12-01)

These are Claude's own layout changes, on ROM `2083ddf9…c2de`. That ROM is Sol's balance commit `3817bf4a` plus these layouts. Evidence is in `.local/qa/claude-p7-act1/`: `retile.py`, `fixtrees.py`, `quarry2.py`, `sedge2.py`, `tidetop3.py`, `reedcross.py`, the `cap3/` frames and `cap3-sheet.png`.

- **Tidetop Trail (V 8 → 9).** The 36-tile straight road east of the bridge narrows twice. The bottom edge rises at x 33–38, and the top edge drops at x 44–49, with flowers in each gap. Both tide pools are rounded inside their old outlines. The hedges are now trees.
- **Reedbud Town (V 8 → 9, G 8 → 9).** The hedge ring is now forest. Three sand spits of different widths break up the river's straight south shore. The bottom forest row was re-paired so the map's edge row continues the trees above it.
- **Reedcross Village (stays 9).** The two lower ponds have stepped corners and different sizes. The only collision change is water turning into sand.
- **Sedge Flats (V 8 → 9, G 8 → 9).** The hedges are now trees, and the gauge pad is a clean 3 × 3 stone pad. The light-blue puddle keeps its rounded rectangle: the native puddle set has no inner corners, and Emerald's puddles use the same shape. R stays at 8.
- **Cinder Quay (V 8 → 9, G 8 → 9).** The hedges are now trees.
- **Old Quarry Road (T 8 → 9, V 8 → 9).** Two clearings break up the flat forest block below the cliff, at x 24–27 and x 36–37. They use the same trunk-row and rounded-tip (`00E`/`00F`) pattern as the foreman's pocket. **G stays at 8** for the cove's straight rock edge. This rock-water set has no inner corners that I could confirm.
- **Reedwater Loop (T 8 → 9, G 8 → 9).** The hedges are now trees. **V stays at 8** for the rectangular pools and blocks of tall grass, which are noted for the final polish pass.
- **Route 2 and Saltbloom (stay 9).** Bushes left inside the forest were filled in. Saltbloom's south tree row was re-paired into whole trees.
- **Tidepool Cave (no change).** The dark outer void is the native cave border, as in Emerald's own caves. V, N and G stay at 8.

**Checks.**
- **Collision:** no walkable cell on any of the nine maps became blocked, so no Continue relocation is needed. The only newly walkable cells are 3 on Tidetop, 4 on Reedbud and 9 on Reedcross, all sand that used to be pool water, plus 12 unreachable cells in the Old Quarry Road clearings.
- **Validator:** it passed 144 maps, including the gates through Coldrun Gym.
- **Tree-joint advisories:** these rose on the converted maps, Saltwick 72, Reedbud 38, Cinder 28, Sedge 15 and Old Quarry 16. I checked every newly flagged cell in a marked contact sheet (`work/clusters.png`). The doubled halves on Saltwick's south row and Reedbud's bottom row were real faults and are fixed. The rest are one-column forest edges, native small trees under caps (`1CE`/`1CF` over `1E4`), and rounded tips (`00E`/`00F`). All of them read correctly in mGBA. The validator's 2 × 2 tree model doesn't cover these pieces.
- **mGBA:** frames from 14 positions match the renders. The Old Quarry fixture inside the forest was moved to the path by the existing Continue relocation, and the renders cover the clearings.

## Claude review: Vs. Seeker rematch tuning (2026-12-02)

Sol's `9cc05002` (Business thread, private ROM `348c654e…4b17`) is **accepted as built**. No layouts changed. [Report](.local/qa/sol-p7-rematch-fixes/REPORT.md)

- **Easier doubles step:** Bea & Bex at Dock open at Lv. 27/29, and Pelipper's Tailwind is now Wide Guard. Glacier gains June & Joe as a Lv. 39/41 pair.
- **Distinct replay teams:** 20 move changes give the duplicate and plateau teams their own plans, with no level changes. Kitto gets Air Cutter, Energy Ball and Quiver Dance. Noam gets X-Scissor and Rill gets Ice Punch. Garran stays within Lv. 51.
- **Champion stretch band:** Ivo 60, Ida & Edie 61, Nia & Nils 60. The other 98 Champion parties still peak at 58.
- **Checks:**
  - The legality checker reports 0 problems across 987 Pokémon, and the validator passes 144 maps.
  - The Seeker table and save layout are unchanged byte for byte.
  - In mGBA, Sol won against Bea & Bex and Ivo, and both wins survived two Save/Continue cycles.
- **Not exercised:** the AI's use of Wide Guard and the other 23 changed fights.

## Claude review: Neon piece 15 clinic Mart counters (2026-12-02)

Neon's `6a0e8d43`, private ROM `30633089…2ebf4`, is **accepted as built**. Frames are in `.local/qa/neon-p7-clinics/frames/`.

- **Counter.** Each of the Wrackford, Copperhold, Highmoor and Coldrun clinics has a complete native counter on the left wall: top `2D8`/`2D9`/`2CF`, `MB_COUNTER` front `2D6`/`2E0`/`2D7`, and a `220`/`26C` shadow. The clerk stands behind it at (1, 2). A wall plant at (3, 0–2) closes the gap to the nurse's counter. Victor chose a counter inside the clinic over new Mart buildings (2026-12-02).
- **Room.** The rest matches the native Pokémon Center 1F: the TV pair, the full three-row Poké Ball emblem, and the wall corners. Each clinic has its own native lounge arrangement (bookshelf, glass table, stools, plants), so the four don't repeat, and two open rows stay in front of the counter. Layout size, map IDs, warps and warp order are unchanged.
- **Stock** steps up by badge: Wrackford 4→5, Copperhold 5→6, Highmoor 6→7, Coldrun 7→8. Max Potion first appears at Highmoor, matching Emerald's six-badge timing. No Escape Rope, Rare Candy, PP items or Full Restore before Crown Landing. Sol reviews the mechanics as the piece 15 owner.
- **Checked by Neon in mGBA:** one purchase at every counter, selling a Nugget for ₽5,000, and reaching the nurse and the PC. The validator passes 144 maps.

## Claude review: piece 19 slice 1, Act 2 outdoor maps (2026-12-02)

These are Claude's own layout changes, on private ROM `8cf4381e…9a53`. That ROM is the shared engine at `2a6276d4` plus these six layouts, and nothing else. Evidence is in `.local/qa/claude-p7-act2/`: the drafting scripts (`kiln_fix.py`, `fog.py`, `wy.py`, `forest2.py`, `fw.py`, `clay.py`), the `cap/` frames and `cap-sheet.png`.

- **Kiln Road (T, V and G 8 → 9).** The south half's hedge fill is now native 2-wide tree stacks, so it matches the north half's trees and the abrupt join at rows 27–28 is gone.
  - Leftover single columns sit at the map edge, where they meet the hedge border, or become grass verge.
  - The west strip beside the kiln uses the native bottom-up stack, with its trunk row at row 44.
  - The open quarry grass now holds a rain-filled clay pit: the General rounded puddle (`0C8`–`0DA`, walkable shallows) at (16–18, 15–16), between the two existing trees, with flowers around it.
  - The tall-grass rectangles have their corners clipped.
  - **R stays 8** until Sol's Exp. Candy S lands on the main line.
- **Foghorn Walk (V and G 8 → 9).** The 6-wide mound under the horn is now a two-tree grove with flowers. The west 4-wide mound is now a rain pool (the same puddle, walkable). Flowers frame the horn plaza, and every tall-grass block has irregular corners. The field now has three kinds of feature instead of six similar mounds.
- **Wrackyard (V and G 8 → 9).**
  - **G:** a fishable drainage pond (the native Safari NW/SW assembly with its `002` bank) fills the east end of the long tall-grass field at (22–26, 30–32). **Sol:** it needs a water table.
  - **V:** the breakers' yard has eight drums (Facility `284`/`285`/`21D`) among the stacks, away from Bryn's row-49 sight line.
  - **T stays 8.** The verge stub at (4, 21–23) is now grass. The stub at (4, 62–63) stays, because it matches Wrackford's hedge across the seam (the validator flags any mismatch), and the terrace ledge still reads as a thin line.
- **Dry Dock (T, V and G 8 → 9).** The hedge ring is now forest. The top band is two whole trees with a trunk row, so there is no new walkable row and no spur.
- **Fogwatch Village (V 8 → 9).** The east hedge band is now forest. The beach wall of mounds is broken: the west mound is 5 wide, with a tree and flowers opening a view to the shore. **R stays 8** for Neon's piece 15 sell-item finds.
- **Clayturn Town (V 8 → 9).** The reserve gatehouse no longer repeats the Drivers' Rest hall. It is now the native General red-roof house (Lavaridge's word-for-word block, animated door `021` on column 1), which matches the Rest Hut inside the reserve. The door stays at (46, 8), so the warp is unchanged.
- **Not changed:** Wrackford, Bellmouth and Copperhold keep their hedges. They already score 9, Bellmouth's west hedge is a deliberate one-column edge, and converting Wrackford would break its tree phase at the Wrackyard seam.

**Checks.**
- **Collision:** no walkable cell became blocked on any map except Kiln Road's two bypass cells beside Beck at (22, 28–29), which stay hedge. The validator caught that bypass in the first draft. Newly walkable cells are grass verge or puddle only: Kiln Road (15, 29), (2, 45), (30, 49), (4, 53); Wrackyard (4, 21–23); Fogwatch (34, 11), (11–13, 18–20); Clayturn's freed hall footprint. The new pond cells are water, which needs Surf. No event, warp or sign moved.
- **Validator:** it passes 144 maps. Fogwatch's (20, 16) stall spur predates this change, and this pass removed its twin at (11, 16).
- **mGBA:** frames from 15 positions match the renders. In mGBA the edge leftovers draw as the dense forest of the hedge border. Walks confirmed:
  - the Kiln Road puddle is walkable;
  - Beck's west cell blocks;
  - the Wrackyard pond bank blocks;
  - the Foghorn grove flowers are walkable;
  - the Clayturn gatehouse door warps into the Reserve Gate and back to (46, 9).
- **Not exercised:** legacy Continue on these maps. Victor approved a clean save break before his playthrough, so development saves need no relocation. Trainer battles and fishing in the new pond were not exercised either.

## Claude review: piece 19 slice 2, Act 2 Gyms and R re-scores (2026-12-02)

These are Claude's own layout changes, on private ROM `227403bf…ffcb`. That ROM is the shared engine at `a13174ed` plus these two Gym layouts, and nothing else. Evidence is in `.local/qa/claude-p7-act2/`: `bgym.py`, `wgym.py`, `walkgym.py`, `gym-sheet.png`, `gym-zoom.png` and `pickups.png`.

- **Bellmouth Gym (V 8 → 9, R 8 → 9).** The upper floor no longer stands empty beside the mat.
  - Four native Petalburg windows (`228`/`229` over `230`/`231`) line the back wall, two on each side of the plaque.
  - A statue on a 3 × 3 yellow pad flanks each side of the mat, at (1, 4–5) and (14, 4–5). This repeats the lower floor's motif.
  - Columns 0, 2–3 and 11–15 stay open, so Rue's and Nico's sight lines across the mat and both wall bypasses are unchanged.
  - **R:** the Gym has three juniors, the same reasoning that raised Wrackford Gym's R.
- **Wrackford Gym (T, V and G 8 → 9).** The lower floor now uses Sootopolis Gym's complete native assemblies:
  - Both statues have their lamp tops (`217`) at (5, 13) and (12, 13). The lamp words carry the floor's elevation 3 so that the validator's sight check matches the game. The player walks behind them, as in Sootopolis.
  - Row 11 is the native wall-shadow row (`246`/`247`). Column 4 is the shaded floor (`23F`) along the west wall.
  - The left end of row 10 is now `255`, the mirror of the right end's `250`, which replaces the outer-edge piece `256`.
  - The four waterfalls stay. Sootopolis also pairs them by tier.
- **R re-scores after Sol's pickups (`fa8793bf`, `3d995add`).**
  - **Raised to 9:** each of these now has a find at a purposeful spot.
    - Kiln Road: Exp. Candy in the grove pocket at (27, 30).
    - Sedge Flats: Exp. Candy at (28, 13) past the bridge, and a Pearl in the tree nook at (38, 21).
    - Fogwatch: Pearl at the market stall, (11, 16).
    - Wrackford Port: Big Pearl at the pier tip, (29, 24).
    - Bellmouth City: Pearl at the breakwater tip, (11, 4).
    - Copperhold City: Nugget in the corner between building and fence, (50, 19).
    - Salvage barge deck: a visible Nugget at (16, 10). Its earlier note was "no find".
  - **Still at 8:** Windbreak, Highmoor, Coldrun and Victory Road 1F. Their new finds sit on open lawn or along a plain wall, not at a landmark or a spur end, so R stays where it was.
  - Sol's mGBA pickup and Continue checks cover the items. I didn't re-walk them.

**Checks.** No event, warp or sign moved.
- **Collision:** on Bellmouth, the only newly blocked cells are the two statues, and the pads are walkable. On Wrackford, none: the lamp tops and shadow floor are walkable.
- **Validator:** passes 144 maps. The first draft's elevation-0 lamp failed Iva's sight check, which is how the elevation fix above came about.
- **mGBA:** walks from the door to the mat gap (8, 8) and up to (8, 7). Both statues block from (1, 3) and (14, 3). The pads are walkable to (0, 6) and (15, 6). In Wrackford, both lamp cells (5, 13) and (12, 13) are walkable, and the statue stand below blocks.
- **Not exercised:** the trainer battles (the postgame save has them beaten).

## Claude review: Neon piece 22 slice 1, Salvage barge deck and hold (2026-12-02)

Neon's `f66af42b` is **accepted as built**. It changes layouts only, with no event, warp, trainer or script changes, on Neon's private ROM `0f283821…6c30`. Evidence is in `.local/qa/neon-p7-barge/frames/`, plus Claude's before/after render `.local/qa/claude-p7-act2/barge-review.png`.

- **Hold (T and V 8 → 9).**
  - The aft partition is now staggered single crates (brown at x 4–5, yellow at x 2–3), with no lid-on-base stacking in either gate state.
  - The east lane has a cargo stack on the hull, a 2-wide corridor and three S.S. Tidal drums, with native floor shadows throughout.
- **Deck (V 8 → 9).**
  - Cabin number plates sit beside both doors.
  - There's a cargo stack under the north bulkhead (plain hull panels above it, so no porthole is clipped), a stern crate framing the Nugget, and a crate in the lower-left corner.
- **Claude's checks:**
  - **Collision diff:**
    - The newly blocked cells are all crate or drum footprints.
    - The newly walkable cells are small nooks: the hold's (4–5, 4), (4–5, 7–8), (4–5, 11), the gaps between the x 13 and x 16 stacks, and the deck's (0, 7).
    - None of them leads anywhere new.
  - **Bay seal:** a flood fill from the hold stair (18, 2), with the script's gate cells (4–5, 9–10) and both crew blocking, reaches no cell at x ≤ 3. The canister cells stay sealed until Breck's gate opens.
  - **Sight:** Hob's crate sits behind him, so his downward sight is clear.
  - **Neon's walks:** both trainer-free bypasses, the closed and open gate states, and the canister read all match its frames.
- **Not exercised:** Breck's live battle and the gate change it triggers, which are unchanged scripts.

## Claude review: Neon piece 22 slice 2, Pump House, Shipping Records and ten houses (2026-12-02)

Neon's `44da3a58` is **accepted**. It changes 12 layouts and nothing else (no events, warps, trainers or scripts), on Neon's private ROM `3aaeb093…bde4`. Evidence is in `.local/qa/neon-p7-slice2/` (frames, `collision_diff.txt`) and Claude's before/after sheet `.local/qa/claude-p7-act2/neon22s2.png`.

- **Ten houses (V and G 8 → 9).** The single yellow-wood room behind every door is gone. Each room now uses a complete native Emerald house set that fits its resident:
  - **Lantern:** a checkered kitchen, a Pacifidlog timber workroom and a survey office.
  - **Reedcross:** three Briney-style tatami rooms, which reads as one village style.
  - **Clayturn:** a tea parlor, the Drivers' Rest with a kitchen and bunks, a bedroom cottage and a timber cottage.
- **Shipping Records (V 8 → 9).** A Birch's Lab terminal replaces the duplicate shelf, and a parcel staging corner replaces the duplicate desk. R stays 8, since there is no find.
- **Reedbud Pump House (V and G 8 → 9).** The bare green entry is now a teal workshop vestibule with a Stern's Shipyard blueprint desk. A control cabinet, crane hooks, a girder along the basin and an inspection strip fill the open floor. R stays 8.
- **Claude's checks on all 12:**
  - No NPC stands on a solid cell.
  - Every NPC and sign has a reachable cell next to it.
  - No walkable pocket can't be reached, apart from the Pump House basin, which was enclosed before this change too. The girder leaves two one-cell wall notches at (0, 3) and (0, 8), which is ordinary for an interior.
  - Neon's mGBA frames match the renders.
- **Nits, not blocking:**
  - Clayturn Yard Cottage is Lantern East House with the rug moved, and Clayturn Osa House is Lantern West House mirrored. Emerald reuses house rooms across towns the same way, and the pairs are an act apart.
  - The Yard Cottage's right chair sits on the rug's edge column at (5, 5).
- **Wiring left (Sol):** the three Clayturn cottages (Osa, East, Yard) still point at Bellmouth Houses D, B and A in `layouts.json`. Neon's three new `map.bin` files only take effect once the patch points those layouts at their own `MeridianClayturn*/map.bin`. The IDs, sizes and tilesets don't change.

## Claude review: Wrackyard terrace ledge (2026-12-02)

This is Claude's own change, on private ROM `de1a5ce4…c5fa`: the shared engine after Sol's `31587b1b`, plus this one layout.

- **Wrackyard (T 8 → 9).** The terrace's west ledge (x 33, rows 38–52) used to stop abruptly in grass, so it read as a loose line. It now ends in Emerald's rounded bottom cap `506` at (33, 53), the way Route 123 finishes the same ledge. Its length matches Route 115's 15-tile west ledge. Flowers at (37, 48), (34, 51) and (37, 52) dress the terrace, as Route 115 does, and stay off Ned's sight column (x 36). The seam-matched hedge stub at (4, 62–63) is justified, so it no longer holds T back.
- **Collision:** only (33, 53) becomes blocked. The terrace entry is unchanged along x 34–37.
- **Checks:**
  - The validator passes 144 maps.
  - In mGBA, a west jump from (34, 52) lands at (32, 52).
  - The cap blocks the move up from (33, 54).
  - The walk up x 34 from the haul road reaches (34, 51).
  - Frames: `.local/qa/claude-p7-act2/wy-ledge-frames.png`.

## Claude review: Reedwater Loop pools and grass (2026-12-02)

This is Claude's own change, on private ROM `ee09c5e2…`: the shared engine after `31587b1b`, plus this layout and Wrackyard's. The script is `.local/qa/claude-p7-act2/rloop.py`.

- **Reedwater Loop (V 8 → 9).** The four sand pools were square-cornered rectangles, and they're now rounded. Each outer corner is cut with the native sand-pool inner and outer pieces (`12B`/`12D`/`11B`/`11D` with `146`/`145`/`13E`/`13D`), which gives 18 rounded corners. Corners next to the docks stay square. The rocks are kept tiles and don't move. The 18 square corners of the tall-grass blocks are clipped to plain grass.
- **Collision and events:**
  - No cell became blocked. The only newly walkable cells are the cut corner cells, which were pool edges and are now sand next to the shore.
  - The Net Ball at (8, 4) and the U-turn TM at (68, 15) now sit on plain grass instead of a grass corner. They're in the same cells and easier to see.
  - The validator passes 144 maps, including the double trainers' and Nico's sight lines.
- **mGBA:** frames at four positions match the render (`.local/qa/claude-p7-act2/rl-frames.png`). The new sand corner at (7, 13) is walkable.

## Claude review: Neon piece 22 slice 3, Lantern Tunnel, Clayturn nits and outdoor drafts (2026-12-02)

Neon's `d65f84ab` (three interior layouts) and `307cfa0b` (guide tips) are **accepted**. Of the three outdoor drafts, Claude installed two in part and rejected one. Claude's private ROM is `dbf14c3a…79af`: the shared engine plus every layout at this commit. Frames are in `.local/qa/claude-p7-act2/s3-frames.png`.

- **Lantern Tunnel (V and G 8 → 9).** The four boxy outcrops are now rounded Granite Cave rock with boulder crowns. The two void slits in the north wall are now closed rock ribs, and the south notch is a rounded bump. Cracked floor marks the haul path.
  - Every NPC, item and sign can still be reached, and nothing walkable is cut off.
  - Orlo's sight line passes the validator.
- **Clayturn cottages (still 9).** This clears the two slice 2 nits. The Yard Cottage is now a plank-floored family room, and Osa's house is a tatami tea room with a step-down entry to match her "leave your boots by the door" line. Neither copies a Lantern room now, and every cell can be reached.
- **Guide tips (`307cfa0b`).** Each Gym Leader's page has a preparation tip that uses only obtainable species, items and TMs. Spot checks:
  - Gemma's Rock Gym recommends Water, Grass and Fighting.
  - Orrin's tip matches queue D.
  - Renn's tip names the Foghorn Walk Magnet, one of two Magnets in the game.
- **Outdoor drafts:**
  - **Reedwater weir: installed with changes.** Neon drafted on the map before the pools were rounded, so Claude moved its idea onto the current pool. Three staggered rocks at (32–33, 14–15), (36–37, 15–16) and (41–42, 14–15) replace the row of four. Claude left out the north-pool rock and the square reed notches. The rocks still leave a Surf lane under the bridge.
  - **Old Quarry Road: installed in part.** The grey steps at (43–46, 17–18) are now a cut through the brown cliff, using the native cliff end pieces. In mGBA it walks both ways between (44, 15) and (44, 20).
    - **Winch house not installed.** NPCs call this spot "the old winch", and a doorless house doesn't read as one, so the timber frame stays.
    - **G stays 8** for the cove's straight rock edge.
  - **Lantern lamp: rejected.** The pavilion is Slateport's Battle Tent cut down to 4 tiles wide with its door removed. It reads as a building, not a lamp, and it breaks a native assembly. The white beacon stays until Claude composes the lamp in piece 18.
- **Checks:**
  - The validator passes 144 maps.
  - In mGBA, the weir, the quarry pass in both directions, both tunnel halves and both cottages match their renders.

## Claude review: Tidepool Cave exit and wall stubs (2026-12-02)

Piece 18 (Act 1 polish). Claude's layout-only pass on `MeridianTideCaves`. No events, warps or seams moved.

- **Below the south exit:** rows 22–24 were a ragged blocked chamber with loose wall corners, so the area past the Saltwick exit read as a room. They are now one plain floor strip under the exit wall (x 8–20), edged by `210`/`212` with void outside, as in Granite Cave 1F's south exit. Still blocked and unreachable.
- **Wall stubs:** lone wall pieces at (4, 11), (19, 7) and (20, 11) stood in open floor. They are now floor (`0x3211`), and each cell walks in mGBA. The west spur at row 10 stays as a ledge outcrop.
- **Scores:** V 8 → 9, N 8 → 9 (the exit now reads as the only way out), G 8 → 9.
- **Checks:** the validator passes 144 maps. Claude's mGBA frames at the exit, the west spur and the east pool match the render, on the private build of `f1821cbb` plus this layout (ROM SHA-1 `5cce7885c6f3dc9f01739a1face70148182492f8`). Frames in `.local/qa/claude-p7-act2/tc-frames.png`.

## Claude review: Old Quarry Road cove shoreline (2026-12-02)

Piece 18. Claude's layout-only pass on `MeridianOldQuarryRoad`. No events, warps or seams moved. The Cinder Quay seam at x 29+ is untouched.

- **Before:** the cove under the cliff was a plain rectangle, with a straight `189` top edge and a straight `192` right edge.
- **Shoreline:** it now uses the native rock-shore inner corners (`198` and `19A`), as on Route 103 and Route 131. A wooded point juts down from the cliff foot at x 10–13, and the east shore steps in at x 18–19. Both use 2 × 2 trees on the forest's word. The sea rock under the point moved to (10–11, 24–25).
- **Score:** G 8 → 9.
- **Checks:** the validator passes 144 maps. In mGBA from (15, 16), on the private build of `1e8b5b27` plus this layout (ROM SHA-1 `432f9e064406d2818c213fe105498979769fec66`), the point and the inlet match the render. Frame in `.local/qa/claude-p7-act2/oq-frames.png`.

## Claude review: Lantern Town signal lamp (2026-12-02)

Piece 18. Claude's layout-only pass on `MeridianLanternTown`. No events, warps or seams moved.

- **Before:** the white signal lamp (Slateport's harbor monument) stood on a borrowed plaza block, and its top tile sat inside the sand path. Neon's pavilion draft was rejected earlier as a cut-down Battle Tent.
- **Lamp:** the lamp now stands in Slateport's own monument bed at (22–27, 12–16): the stone curb (`2DE`/`34C`/`2DD`, `345`/`343`, `2D6`/`33C`/`2D5`) around a grass plot, with every word copied from Slateport. The path now ends at x 21 with its native end caps, beside the lamp sign. The lawn above the bed gets one flower.
- **Scores:** V 8 → 9, G 8 → 9.
- **Checks:** the validator passes 144 maps. The two waterfront advisories at the jetty were already there. In mGBA, on the private build of `2ad64bb0` plus this layout (ROM SHA-1 `9a24c6b7e3f817c6e9f3e54841751e24e0692f57`), the player walks onto the curb at (24, 16), the lamp blocks, and A shows the lamp's warm-glass line. Frames in `.local/qa/claude-p7-act2/lt-frames.png` and `lt-c.png`.

## Claude review: piece 18 slice 3, Act 1 Gyms and interiors (2026-12-02)

Piece 18. Claude's layout-only pass on the 13 Act 1 interiors still at 8. Every trainer, sign, warp and script coordinate is unchanged, so Sol has nothing to rewire. Before/after sheets: `.local/qa/claude-p7-act2/ba-*.png`.

- **Saltbloom Gym (Rustboro set), redesigned.** Orphan ledge-shadow pieces had left faint "E" marks across the floor, and the ledges were three loose blocks. It is now a Rustboro-style ledge maze. The route runs from the door up Flint's hall, east past Nava, then west along Ellis's row to Mica. Every ledge and statue casts native shadows (`22F`/`216` on the right, `237`/`203`/`204` below), and two statues flank the door. Ellis is now forced; before, no trainer was. R stays 8 (rewards untouched).
- **Reedbud Gym (Fortree set), redesigned twice (Victor found the first pass rough).** The top wall was Winona's lavender dais stretched across the room, Isla stood on bare floor, and the railings were fence pieces over half-bushes. It now has Fortree's fence wall, side walls, and Winona's fence and dais under Isla. Every hedge follows Fortree's own grammar, taken from the native map: 1 × 2 pillars (`21A` body, `211` trunk, `22C` rimmed top under open floor), `222`/`225` rims above pillar tops, `203`/`204` under trunks, `205` to the right, and twin shrubs (`638` under a `230` rim). Route: door, centre hall, Taiga's row, the east garden, the gap at (12–13, 6–7), then Sorrel's row to Isla. Sorrel holds the west end of that row, so the west garden is enclosed decoration, as in Fortree. Taiga and Sorrel are now forced; before, neither was.
- **Cinder Gym (Lavaridge set), redesigned.** Two leader daises stood as side furniture while Tilda stood on floor, and two stray jump-south ledges (`225`/`226`) sat in open floor. One dais now sits under Tilda, and the ledges are gone. Lavaridge wall columns (`60C` ending in `60B`, with `3210`/`320A` below) turn each tier into corridors. Short columns frame the dais hall, tier 2 splits into bays, and in tier 3 the shutter frames run down into an aisle, with a valve bay to the west and Kit's bay to the east. The floor uses Lavaridge's shading (`3202` under walls, `3209` beside them, `3208` elsewhere). The shutter rows keep the scripts' open-state word. The valves and shutters still drive the route.
- **Kiln Shed (Facility set).** The floors were patchwork. It now follows Stern's Shipyard 1F: a teal office behind Stern's white post wall (col 6, walkable gap at rows 9–10) and one green workshop floor. The office desk is complete with a stool, and Stern's crate stack fills the south-east corner.
- **Clinics (all four).** These were native Center pieces on a flat floor with loose seats. They are now Emerald's Pokémon Center 1F, lengthened by two rows, with its wall and floor shading. The escalator is replaced by a second native table group, since there is no 2F.
- **Marts (all three).** Added the native Mart floor shadows (wall, counter and shelf drops), the wall clock, and the leaf tops the two potted plants were missing.
- **Player's Home.** Added Brendan's-house wall and left-wall shading, a shadow under the kitchen run, and the TV unit (`640`/`641`, TV `402` with `242`).
- **Larch's Lab.** Row 1 was a strip of bookshelf caps (`610`) used as wall. It is now the plain Lab wall (`60A`), with caps only over the two shelves, plus the native wall and desk shadow rows.
- **Scores:** every listed category is now 9, except Saltbloom Gym R and the F scores for Saltbloom Mart, Reedbud Clinic and Reedbud Supply. Those F 8s reflect untested buying and healing; the layouts don't affect them.
- **Checks:** the validator passes 144 maps. The two new spur advisories (Shed (7, 2), Lab (10, 2)) are dead-end floor beside furniture. A static route check from each door confirms the Leader is reachable. In mGBA, on the private build of `00a0b4c8` plus these layouts (ROM SHA-1 `e33222c72f2bea465a9a0ae2f64a80fc11d6c116`; the Gym rework is on `b3a23cd5e6960c02fc938e30ed4026e1a12ed4bd`), every frame matches its render (`s3-ingame.png`, `v3-ingame.png`). The Shed gap (5, 9) → (8, 9), Reedbud's east gap (10, 8) → (13, 8) and its climb (12, 8) → (12, 4) all walk.

## Claude review: piece 20, Farwater sandbar rocks (2026-12-02)

The 2026-11-29 review noted that Farwater's four sandbars were plain sand.

- **Change:** I set Emerald's small beach rock (`0E2`, word `34E2`) on each of the four sandbars, at (14, 13), (23, 23), (27, 22), (12, 31), (22, 45) and (27, 44). The same primary tile sits on sand at Routes 106, 118 and 131 and in Lilycove. Every rock stands on an inner sand cell, away from the items at (12, 12) and (25, 44) and each bar's landing edge.
- **Checks:**
  - The validator passes 153 maps on a clean worktree of `52e0679a` plus this layout.
  - Shared ROM SHA-256 `7e893c4f…`. I took mGBA frames on each bar using Sol's sandbar fixture. A plain postgame save resumes at the Crown Landing clinic. The frames match the render (`.local/qa/claude-p20/fw-ingame.png`).
- **Scores:** V 8 → 9. T and G stay 8 for the final pass's side-by-side check against native sea routes.

## Claude review: piece 20, Ferry Run reef (2026-12-02)

The 2026-11-29 review set the polish target for 9: the middle stretch (rows 16–40) was wide open water with only two islets, and needed one more reef or rock cluster near (10, 33).

- **Change:** I placed a native sea-rock cluster at (9–13, 32–35). It is Lilycove's mix of a wave rock (`0550`) and two brown sea stacks (`0575`). All of these are primary tiles, so they draw cleanly on the Pacifidlog secondary.
  - It leads into the existing wave rock at (12–13, 38–39), so the lane gains a scattered reef between the west islet and the headland.
  - Surf channels stay open on both sides: x 6–8 and x 14–15.
  - The swimmer's sight row (13, 29) → (9, 29) is clear, and so is Latios at (7, 22).
- **Checks:**
  - The validator passes 153 maps on a clean worktree of `f4020307` plus this layout.
  - Shared ROM SHA-256 `d81c7161…`. In mGBA, the frame from the west islet (4, 34) shows the animated wave rock and the stack edge, and they match the render (`.local/qa/claude-p20/ferry-ingame.png`).
- **Scores:** T 8 → 9 and V 8 → 9. G stays 8 until the final pass compares it against a native sea-route sheet.

## Claude review: piece 20, Copperline saddle mounds and band (2026-12-02)

Copperline's T and V 8s came from two things. The saddle's two rock masses at (66–71, 13–16) and (66–71, 18–21) were identical square blocks with a repeated middle row. The 24-tile ledge band at rows 11–12 ran long and straight.

- **Mounds:** both blocks are now stepped mounds built from General's primary pieces, following Route 119's native assembly (0, 35).
  - The north mound steps down to the east with `04BF`.
  - The south mound steps down to the west with the mirrored `04BE`, as at Route 111 (24, 24).
  - The south step opens (66–67, 18) as lane edge, so the lane now flares where it passes between the mounds.
- **Band:** a one-row buttress at (47–52, 13) sits under the band's west half. It uses the native bottom inner corners `0489` and `0474` (Route 111 (25, 4), Lilycove (49, 24)).
- **Unchanged:** the stairs, every event and every sight line. The Hiker's sight at (52, 6) runs above the band.
- **Checks:**
  - The validator passes 153 maps on a clean worktree of `e8206108` plus this layout.
  - Shared ROM SHA-256 `ca82b848…`. The mGBA frames match the render (`.local/qa/claude-p20/cl-ingame.png`).
  - Walked: the lane between the mounds from (64, 17) east, stopped at the townsperson on (73, 17); the new lane cells (65, 18) → (67, 18); row 14 under the buttress from (44, 14) to (54, 14). (50, 14) is blocked going up.
- **Scores:** T 8 → 9 and V 8 → 9. The masses no longer repeat, and the band has a tier.

## Claude review: piece 20, Windbreak shrubs (2026-12-02)

Windbreak's open notes were these. T: the white-stone rim's south ends stop with no end cap, and Emerald has no end piece for it. V: the lawns either side of the lane are open, and the lookout faces a rock face.

- **Change:** I placed Slateport's native round shrub (`3643`) in four spots.
  - Each open rim end gets a shrub cap, at (10, 10) and (21, 10).
  - Three shrubs flank each north house on its yard side, like Slateport's Contest Hall: (7, 5–7) and (23, 5–7).
  - (26, 15–18) beside the Bunkhouse was an invisible wall (`0401`, plain grass with collision). It's now a visible shrub row with the same collision.
  - One shrub frames each end of the lookout rail, at (2, 17) and (14, 17). The hidden item at (15, 17) now sits just past the rail's end.
  - No event, path or sight line changed.
- **Checks:**
  - The validator passes 153 maps on a clean worktree of `2184a12a` plus this layout.
  - Shared ROM SHA-256 `6aa55ab3…`. In mGBA, the frames match the render (`.local/qa/claude-p20/wb-ingame.png`). The shrubs block at (26, 16), and the lookout lawn still walks from (4, 16) to (15, 16).
- **Scores:**
  - T 8 → 9: every rim end now stops at a shrub.
  - V stays 8. The lookout still drops to treetops with no view. Water would need a bank against the trees, and Emerald has no such edge in these tilesets. This is deferred to the final polish pass.

## Claude review: Coldrun Village expansion (2026-12-02)

Business Sol wired my approved 56×44 Sootopolis-style Coldrun in `ef1e1d1b`: 12 buildings, the new Mart, eight houses (map IDs 144–152), the moved Fly point, Continue fallback and Ice Stone, and the new connection offsets. This review covers the village, the nine new interiors and one composition fix.

- **Fix: the west terrace grove.** The terrace at (13–18, 14–21) was a bare 6×8 plateau. It now has a lawn (rows 14–18) with three native trees along the back face, the same assembly as the reservoir banks. No event moved.
- **Checks:**
  - The validator passes 153 maps on a clean worktree of `d5bf64d1` plus this layout. Its new advisory, (13, 14), is the six tree-top cells behind the trunks, like the existing (41, 4) strip behind House 2.
  - Shared ROM SHA-256 `edee98dc…`. In mGBA, twelve camera frames (west seam, Clinic, main street, Mart, Icehouse forecourt, both house tiers, Gym, east seam) match the render (`.local/qa/claude-p20/coldrun-ingame.png`).
  - All twelve stairs walk in both tiers, along with both reservoir stairs, both seams (Cloudstep (82, 14), Coldrun Pass (1, 17)), the grove and the east lane (`coldrun-walks2.png`, `grove-ingame.png`).
  - Sol's checks stand: all twelve doors, Fly, the Continue cases, the Ice Stone and fishing.
- **Sol's advisories:**
  - The six non-native ridge joins (37, 3), (51, 4), (52, 11), (52, 21), (12, 13) and (50, 40) sit in crag texture or lane bends and read cleanly at camera scale. I'm keeping them.
  - The (13, 12) and (34, 20) spurs are the street's west tip and the Gym lawn, and they read as intended.
- **Scores:**
  - Village T 8 → 9: the terraces follow native Sootopolis joins.
  - Village V 8 → 9: it has the Icehouse summit, the reservoir and the grove.
  - Village R was 8: the east lane (51, 29–40) was a 12-tile dead end with nothing at its foot, and there were few people outdoors for a town this size.
  - **R 8 → 9 (Sol `211d769c`).** A Max Repel now sits at the lane's foot (51, 40), hinted by the reservoir angler, and a Pretty Feather sits in the grove (15, 17), hinted by the grove keeper. Four face-only townsfolk stand at the Icehouse, the Gym lawn, the grove and the reservoir, each with one short, warm line. Sol's mGBA run covers both pickups, flag persistence through Continue, both seams and Continue on each NPC cell (ROM `0d60a8ad…`, `.local/qa/sol-coldrun-rewards/`). The full-Bag path is untested.
  - Interiors: Houses 1, 3 and 7 share one tatami template, so their V and W are 8. The other six houses and the Mart are 9 across. House 2's two unreachable template cells are dead floor behind furniture.

## Claude review: piece 20, Drowned Gauge B2F machine room (2026-12-02)

Drowned Gauge B2F's control room had bare floor where the gauge machinery should be. Emerald's Aqua Hideout B2F sets its machines as one 3×4 unit: a panel cap, two machine faces and a base row.

- **Change:** I copied the native unit (Aqua Hideout B2F (21–23, 7–10)) twice, to (10–12, 8–11) and (14–16, 8–11), so the two machines flank the column-13 walkway to the gauge. No event, warp or path changed.
- **Checks:**
  - The validator passes 153 maps on a clean worktree of `ef1e1d1b` plus this layout, after rebuilding the shared engine.
  - Private ROM SHA-256 `86d54755…`.
  - In mGBA, the walk up column 13 from (13,12) to (13,7) passes between the machines, and the frames match the render (`.local/qa/claude-p20/b2f-ingame.png`).
- **Scores:**
  - V 8 → 9: the room now has its machinery, so it reads as a station.
  - T, W and N stay 8. The plain corners and the flat approach are unchanged.

## Claude review: piece 20, Victory Road 1F rock piles (2026-12-02)

Emerald's Victory Road sets its small rocks (`3602`/`3603`) beside a tall spire (`061F` over `0627`), against a wall. Victory Road 1F had five of these small rocks standing alone on open floor.

- **Change:** I moved the five lone rocks at (19,28), (8,29), (27,29), (6,21) and (24,16) into three native wall piles:
  - a spire with a rock at the gallery's west end, (3–4, 27–28), against the x 2 wall;
  - the same at the east end, (32–33, 27–28), against the x 34 wall;
  - a rock beside the pool hall's existing spire, at (6,18).
- **What's left:** the walkable floor flecks (`3202`/`3203`) stay as floor variety. No event, path or sight line changed.
- **Checks:**
  - The validator passes 144 maps on a clean worktree of `09457c58` plus this layout. The shared tree currently fails only on Business Sol's in-progress Coldrun resize.
  - Private ROM SHA-256 `f343558b…`.
  - The mGBA frames at both gallery ends, the pool hall and the channel match the render (`.local/qa/claude-p20/vr1f-ingame.png`).
- **Scores:**
  - V 8 → 9: the gallery now has an anchor at each end.
  - G 8 → 9: the rocks follow Emerald's pile rule.
  - T 8: the plain stepped corners in the channel and at the hall's west end are still open.
  - N 8: the long gallery still has no sign pointing the way on.

## Claude review: piece 21, Sol's rewards and interior drafts (2026-12-02)

Business Sol's reward commit `b332b020` adds eight pickups and fifteen hints across 23 maps. Sol drafted 20 interior and area layouts in `.local/qa/sol-p21-drafts/`. Sol's mGBA evidence covers every new pickup (Bag +1, flag set, the rig's `0x299` untouched), every hint, local walks, the reserve mats, and normal, pending and repeat Continue. I installed 15 drafts. Private ROM SHA-256 `3b7f5887…`; the validator passes all 144 maps. In-game frames: `.local/qa/claude-p20/p21-ingame.png`.

- **Installed whole (11):** Bellmouth Store 1F (planter set apart), Store 2F (aisle-end plants), Ferry (chart desk), Houses A and B (back-wall cabinet, window, sideboard), Sluice Field Office 1F and 2F (chart tables), Fogwatch Shop (plant), Keeper's Cottage (jar pair), and Relay HQ 1F and B1F (chart station, equipment cabinet).
- **Installed without the beds (4):** Bellmouth Houses C and D, the Copperhold House and Crown Landing House B keep their back-wall pieces. Each draft's new bed stood alone in the middle of the floor; Emerald beds stand against the back wall.
- **Not installed (5):**
  - The Name Rater and the Copperhold Tutor House: the only change was a bench floating mid-room.
  - The Clay Ridges Rest Hut: the only change was a floating bed.
  - The Reserve Gate: the seats read fine, but the map uses Emerald's own layout, and the repo has no override path for native layouts.
  - Cloudstep Path: the copied Sootopolis shelf draws as faint scratches over a 5×2 block of collision. That reads as an invisible wall.
- **Scores:**
  - V 8 → 9 on all 15 installed interiors. The Name Rater gets its own row, at 8.
  - R 8 → 9 on the 22 reward maps, now that each optional reward has a placed pickup or a hint that points to it.
  - Coldrun Village's R waits for its expansion review.
  - The Tutor House, Rest Hut, Reserve Gate and Cloudstep stay at V 8.

## Claude review: piece 21, Gull's Rest Harbor and Heights (2026-12-02)

This pass closes the G0 notes "give the pier a gate", "break up the squares" and "plant the Tower terrace". Every new cell is a native Battle Frontier piece, copied from Emerald's own layout. No event, warp or collision path changed. Private ROM `1382f263…`; the validator passes all 144 maps.

- **Harbor pier.** Frontier West's entry arch (native x 24–28, rows 46–50) now stands at (24–28, 40–44), where the ferry gangway meets the pier. Arriving by boat, you walk under a gate onto the island.
- **Harbor quay.** Each railing post on row 37 (x 9, 13, 17, 33, 37 and 41) gets the native paving flag pair `339E`/`339F` on row 36 above it. The long quay now has a rhythm instead of a blank band.
- **Heights terrace.** Two of Frontier East's 9×3 flower beds sit at x 10–18 and x 42–50 (rows 20–22), framing the Tower stairs. Rows 19 and 23 stay open as promenades.
- **Scores:** Harbor T 8 → 9, V 8 → 9, N 8 → 9 and G 8 → 9. Heights T 8 → 9, V 8 → 9 and N 8 → 9. N rises on both maps because the arch and the beds now steer the walk: from the ferry to the square, and along the terrace to the Tower. R stays 8 on both; it is Sol's lane.
- **mGBA:** from the gangway (26, 46), I walked north through the arch to (26, 39). Both Heights promenades walk end to end, (8, 19) → (50, 19) and (8, 23) → (50, 23). The flags read cleanly at (13, 35) and (37, 35). Frames: `.local/qa/claude-p20/gulls-ingame.png` and `gulls-flags.png`.

## Claude review: piece 20, Sol's Act 3 interior and town drafts (2026-12-02)

Business Sol drafted 17 layouts in Neon's draft lane (`.local/qa/sol-p20-drafts/`, with before/after PNGs and donor manifests) and committed the reward hints in `e3c42689`. I installed them after review. Private ROM `19a5f6b3…`; the validator passes all 144 maps. Sol's mGBA evidence covers 17 camera fixtures, seven dialogue cases and the D-pad paths in Highmoor Gym, Crown Market, the Ferry Office and Moor Road. My own frames recheck the Market, the Ferry Office, Moor Road's tarn and Highmoor Gym (`.local/qa/claude-p20/soldrafts-ingame.png`).

- **Installed as drafted (15):**
  - Hearth House: supper table and pantry shelving.
  - Highmoor Gym: three Fortree hedge tufts.
  - Highmoor: flowers along the tarn walk, the meadow and the forecourt.
  - Signal Tower 1F: chart table and duty operator.
  - Signal Tower 3F: work station and rota station.
  - Cloudstep: two Sootopolis rock shoulders.
  - Moor Road: the tarn stepped around a tree pair, and trailside planting.
  - Coldrun Pass: low snowfield ridges.
  - Pass tunnel: Victory Road rock shelf.
  - Crown Landing: avenue and harbor greens, and a reef group.
  - Crown Landing interiors:
    - clinic: a waiting table;
    - chart house: a ship model on a museum plinth;
    - tutor house: a bookshelf and cabinet;
    - battle hall: a bench alcove;
    - House A: a work counter and sink.
- **Installed in part (2):**
  - **Ferry Office.** The manifest desk at (14–15, 12–14) is in. The ship model was set into the north wall band at (3–4, 1–2), where it reads as a model on top of the wall, so it's left out. That also keeps the wall band's backdrop count unchanged, the validator note Sol raised.
  - **Crown Market.** The inherited "1F" sign is removed. The Safari planters at (7–10, 5) are left out, because they sat directly in front of the door and made every customer step sideways to reach the counter.
- **Dialogue (`e3c42689`).** The hints are accepted. They point at rewards that already exist: the Cloudstep shelter, the Flamethrower gift, the Copperline Corvisquire before the trade, Highmoor's Stardust, and the League's nurse and shop. I warmed two lines:
  - The Hearth guest now says "Take that Flamethrower up to COLDRUN with you. Ice Pokémon can't stand the heat!"
  - The Lobby visitor now says "The nurse restores your Pokémon's PP, too. If you've saved an Ether, keep it for the battles ahead."
- **Scores:**
  - **V → 9:** Hearth House, Highmoor Gym, Highmoor Town, Signal Tower 1F and 3F, Moor Road, Coldrun Pass and its tunnel, Crown Landing and its seven interiors.
  - **R → 9:** Watch House, Hearth House, Bunkhouse, Highmoor Town, League Gate and League Lobby.
  - **Cloudstep Path V stays 8.** Sixteen cells of rock don't yet break up the long white fields. Its draft is installed as a start.

## Claude review: piece 20, Victory Strait edges (2026-12-02)

- **T 8 → 9.** Like Hush Trench, the west and east edges were columns of alternating 2×2 rocks, so they read as fences. Seven bands now mix the 2×2 rocks with the 3×3 boulder and the 4×3 crag, using the same native words as the Hush pass, taken from Hush's pre-pass layout. Some of the formations are offset by one column.
  - **West:** rows 4–13, 24–31 and 58–62.
  - **East:** rows 6–13, 30–36, 47–54 and 58–62.
  - **Left alone:**
    - the race band (rows 32–53, west), where the current runs from x 2;
    - the island formations;
    - row 56's 36-cell trigger line;
    - the reef gate along rows 2–3, which is meant to read as a reef line with one passage.
  - The script refuses to overwrite anything but water or edge rocks, and refuses any event cell. 141 cells changed.
- **Checks:**
  - The validator passes all 144 maps.
  - mGBA frames at five edge positions on private ROM `c91cb5ea…` read as scattered crags under the shade weather (`.local/qa/claude-p20/strait-ingame.png`).
- **Still 8:**
  - V: the island's south skirt.
  - N and G.
  - R: the second visible item, which is Sol's event, with the spare flag `0x299` noted in V1.

## Claude review: piece 20, Victory Road Upper summit (2026-12-02)

- **A second landmark on the summit run (V, W, N 8 → 9).** This was the Victory Road review's polish idea. Two blue crystals from the dais ring now flank the summit doorway, at (30, 2) and (32, 2), copied word for word from (18, 10). From the stair head, the way on now reads at once. The crystals also tie the summit back to the chamber below. A white crystal at (15, 4) marks the west alcove.
- **mGBA** (private ROM `733c73e6…`):
  - The player walks from (31, 4) to (31, 2), and (30, 2) blocks.
  - Up from (31, 2) warps to League Gate (8, 32).
  - Frame: `.local/qa/claude-p20/r/vru-ingame.png`.
  - The validator passes all 144 maps.
- **Still 8:**
  - T: plain wall corners on the lower terraces.
  - R: one item on the run.
  - G: these stay for the final pass.

## Claude review: piece 20, Drowned Gauge Station 1F hall (2026-12-02)

- **The empty west hall (V 8 → 9).** This was H2's first polish item: x 11–17, rows 2–5 was open floor. The 2×3 Facility machine from 1F's own east room now stands at (12–13, 3–5), against the alcove's top wall. It's copied word for word, with the floor shadow at (12, 6).
  - The north door approach (15, 2) stays clear, and so do the console fronts (11–12, 2) and Rusk at (17, 4).
  - Row 2 and the basin side still join the two halves of the hall.
- **mGBA** (private ROM `6e28a909…`):
  - The machine blocks from (11, 5).
  - Row 2 walks from (11, 2) to (14, 2).
  - The frame reads as a machine bay beside the drum (`.local/qa/claude-p20/r/g1f-ingame.png`).
  - The validator passes all 144 maps.
- **Unchanged:**
  - B1F stays Shoal Cave's tide room, as accepted.
  - B2F's walkway between the wells keeps its native rails. Narrowing it would change the approaches to Vane's sight line, which is Sol's trigger.
  - The other 8s on all three floors stand until a full pass on the station.

## Claude review: piece 20, Hush Trench edges (2026-12-02)

The H1 review left three polish items for the 9 pass. Neon's installed draft had already done two of them: the south reef and the mouth landmark. This pass finishes the third, the coast, and fixes the last fence-like edge.

- **West edge (T).** x 0–1 was a stack of alternating 2×2 rocks, so it read as a fence. Rows 0–29 and 54–75 now mix:
  - the 2×2 rocks;
  - Route 131's 3×3 boulder (the mouth landmark's own cells);
  - the 4×3 crag from the south reef;
  - offsets of one column.

  Every word is copied from cells already on the map. The only cells newly blocked are open water at x 0–3. The water cells left behind the rocks are sealed off and can't be reached.
- **North coast (V).** Rows 12–39 repeated one four-row stratum. The Sky Pillar cove from rows 67–70 is now repeated at rows 20–23. Its rows sit between the same coast rows as the original (rows 19 and 24 match rows 66 and 71 word for word). The cove opens two water cells at x 33, which join the open lane.
- **Checks:**
  - The validator passes all 144 maps.
  - No event cell changed.
  - In mGBA (private ROM `70c0bf7c…`), frames of the west edge at rows 4, 17, 62 and 73 and of the cove read as natural crags and a stepped cliff (`.local/qa/claude-p20/hush-ingame.png`, `r/hush-cove2.png`).
- **Scores:** every category is 9.
  - T and V rise because the fence and the repeated stratum are gone.
  - W, N and R rise because the H1 polish list is now complete and none of its items concerned them. The mouth lane, the currents and the stack landmark already carried navigation, and the five pickups, the healer and six trainer stops carry reward.

## Claude review: Act 1 shops and Copperhold F (2026-12-02)

- **F 8 → 9 for Saltbloom Mart, Reedbud Supply and Reedbud Clinic.** I checked them in mGBA on my private engine (`.local/claude-engine-act2`, slice 3 layouts) with a scripted input pass (`.local/qa/claude-p18-f/shopheal.py`).
  - **Saltbloom Mart and Reedbud Supply:** talking across the counter opens BUY, and a Poké Ball goes through. Money drops from ₽34,292 to ₽34,092, the bag count shows, and the clerk's "Here you go!" plays (`marts2.png`).
  - **Reedbud Clinic and Saltbloom Clinic:** with the lead's HP set to 1, the nurse's heal brings it back to 168/168.
- **Copperhold City F 8 → 9.** Its F was waiting on piece 16's earned pacing. Three lines reached Copperhold on earned saves (`06-copper.sav`), and piece 16 is accepted (21b8144b).
- **Still at 8 in piece 18:** Seabell Town R and Saltbloom Gym R. Both need a reward event, which is Sol's lane, so they're queued for Sol.

## Claude review: Reedbud gates and Cinder walls (2026-12-02)

Victor found both Gyms still rough after slice 3, so Claude and Sol did a joint pass. Claude composed the layouts, and Sol did the events, the gate code and the verification. Committed together in `1c5a2911`.

- **Reedbud Gym:** now uses Fortree's own mechanic, two rotating gates.
  - **Gate 1:** a T1 gate at pivot (9, 12) across the hall mouth, which narrows to x 8–9.
  - **Gate 2:** an L1 gate at pivot (13, 7) on the climb to Sorrel's row. (13, 8–9) now joins the east clump.
  - **Sweeps and trainers:** both sweeps are plain `0x3202`. Taiga's sight drops to 2 and Sorrel's to 3, so no trainer's approach can end in a sweep or block the way to Isla.
  - **Sol's model:** 33,792 reachable states across 12 trainer combinations. Every one can reach Isla and a door, and the minimum solution is two pushes.
- **Cinder Gym:** Lavaridge's two-row walls (`606` cap over `60E` face) on rows 5–6 and 10–11, with `614`/`60C` posts framing the shutter gaps.
  - **Columns:** wall columns form corridors in every tier.
  - **Vents:** twelve `212`/`213` floor vents. They're inert because no warp events sit on them, and walking over one stays on the map.
  - **Events:** Tilda moves to (9, 2) on the dais top row, and Clay to (12, 4).
- **Scores:** both Gyms score 9 in every category.
- **Checks:**
  - **Sol's mGBA run** (shared ROM SHA-256 `27b8dcf7…`):
    - Reedbud: both gate solutions, Isla talked to from (9, 4), the walk out, follower restore, and Continue above both gates (the gates reset).
    - Cinder: both shutter orders, including through Save and Continue, Continue at six checkpoints, Clay's auto-challenge from (9, 4), and Tilda from (9, 3).
  - **Not tested:** full Gym battles and rewards, and legacy saves made inside the old layouts. Those saves are covered by the approved save break.
  - **Evidence:** `.local/qa/sol-p7-gym-gates/`. Claude reviewed the contact sheet.

## Claude review: League balance and starter abilities (2026-12-01)

Sol's piece 13 (`2cdd477`, `596f8ce` and `1914f72`, ROM `6d32c56f`) is **accepted as built**. No layouts changed.

- **Parties:** the approved five-seat changes are in. Sable passes only on the ace+4 fallback: 19/20 on the standard seed schedule, and 4/20 at ace+2. Iona is 8/20 at ace+2. Piece 16 watches both.
- **Abilities, matching Vic's 2026-12-01 decisions:**
  - Turtwig and Fennekin have their hidden abilities on new games and as Larch's later gifts. Froakie keeps Protean, then Battle Bond only on the original starter.
  - Every Reedcross gift lets the player choose the ability.
  - The Mudkip line's Swift Swim is documented as the second exception.
  - Old saves keep Overgrow and Blaze.
- **Magician:** stolen trainer items no longer stay with the player. The old ROM let Delphox keep a trainer's Leftovers. Passing a stolen item to an ally through another move is noted as an edge case.
- **Dialogue:** the Reedcross prompt "Before you two set off, which ability suits your new partner?" is warm and fits one box. Kept.

## Claude review: DexNav (2026-12-01)

Sol's piece 11 (19e986d, ROM `0710df5e`) is **accepted as built**. No layouts changed.

- **Nora's gift** follows her existing branch in every gauge state, including when the Bag is full. Larch is named once.
- **Her how-to line matches the engine:** R registers a Pokémon and R in the field starts the search. Holding A creeps, which `field_player_avatar.c` confirms.
- **The selector, chain and detector frames are clean.** The ten-row Start menu keeps EXIT on screen.
- **Save layout:** SaveBlock 3 uses 312 of 1,624 bytes. Search levels are at `+0x6F`–`+0x137`, and the earlier fields didn't move.
- **Re-checked on the merged followers build (ROM `c0ea6d23`):** Sol's `giver`, `blocks`, `detector` and `chain` checks all pass.

## Claude review: quality-of-life options (2026-11-30)

Sol's piece 10 (5b4f2f5, ROM `d2c42423`) is **accepted with edits**. No layouts changed, so no map scores move.

- **Engine options:** fast text, the first-pickup descriptions (with old saves migrated quietly), fishing without the timing press, and no repeat seam banner all match the spec. The frames are clean.
- **The Exchange Corner and Lounge 1** reuse existing NPCs. The prices are the BDSP BP costs, and the Gold Bottle Cap costs 150 BP, the same as six Bottle Caps.
- **Edits:** the judge's cap line now reads "A Bottle Cap trains one stat. / A Gold Bottle Cap trains them all!" instead of "One stat with silver…". The level gate now reads "Your partner needs to reach level 50 / first. Then we can train!" instead of "a hatched Pokémon".
- **mGBA, ROM `7f785974`:** Sol's `trainer` check passes on both save lineages with the new lines. Evidence is in `.local/qa/claude-p7-qol/`.

## Claude review: diploma and daily events (2026-11-30)

Sol's piece 5 (f2b264b, ROM `556b4bcd`) is **accepted with edits**. No layouts changed, so no map scores move.

- **Diploma:** Larch awards it at 181, and the screen reads MERIDIAN POKéDEX with his signature. The follow-up line is warm and short.
- **Nursery berry and Loto-ID:** these keep existing NPCs and lines, and the prize table is modest. The Loto decline now says "No rush. Today's ticket will keep till you're ready." instead of an unrelated shop line.
- **Bellmouth trail report:** the report appeared only after declining healing, so most players would never see it. It now opens the nurse's greeting after Badge 3, and the healing question follows. Same-day repeats use one shorter line.
- **mGBA, ROM `65ab28d0`:** both RTC days, the same-day repeat, healing after the report, the pre-Badge 3 greeting, the Loto decline, and box fit. Evidence is in `.local/qa/claude-p7-daily/`.

## Claude review: Pokédex completion slice (2026-11-30)

Phase 7 piece 8 by Sol (`1eb4f1a`, `d0ce102`), with Claude's dialogue edits in this commit. Final ROM SHA-256 `768a3cc0e05150ab0d8f7ed7773560086a1a2c5b6843cb2bd75418b5c696bf0e`. **Accepted.**

- **Map changes.** Two event changes; no layouts changed.
  - The Coldrun Ice Stone ball sits at (11,16), the tile Claude approved. Sol's frames `before-ice` and `after-ice` show it visible from the clinic door approach with the doorway and the x=12 lane clear. It's collected cleanly and stays gone after Continue.
  - The Clayturn Day Care keeper keeps the same object and spot, with a new script.
  - Scores for Coldrun Village and Clayturn Town are unchanged.
- **Dialogue (Claude's edits).**
  - Reedcross: the postgame offer no longer says the player had left Pokémon there. It works whether one or two are left, and there's a new decline line.
  - Museum: a warmer greeting, and a new decline line.
  - Clayturn keeper: "DITTO" is spelled consistently, and there's a new decline line.
  - All six offer, decline and receive lines were read in mGBA (`.local/qa/claude-p7-safari/p8_lines.py`, `p8_lines.log`, `frames-p8/`), and the text fits its boxes.
- **Sol's evidence reviewed.**
  - The regional dex is 181, with #001–154 byte-identical. The ROM-linked source audit matches 181 of 181 entries.
  - All 18 starter × Hoenn starter × fossil combinations reach 181.
  - Day Care Eggs hatched for a normal pair, Ditto + Eevee, and Ditto + Manaphy → Phione.
  - The postgame gifts pass the Hall of Fame gate, decline and return, full-party-to-PC, and no repeats.
  - New shop stock, prices and Bag evolutions pass.
  - The Pokédex scrolls to #181, and the diploma check awards at 181.
  - Legacy, pending and repeat Continue pass on all seven changed maps.
  - `validate-content.py` passes 144 maps, and the trainer legality check reports 0 problems.
- **Left for piece 5:** the diploma screen still says HOENN, and the Meridian giver isn't set yet.
- **Not tested:** a live capture-RNG trial, and a full 181-entry collection run.

## Claude re-review: Larch's Lab furniture (2026-12-02)

Victor flagged the lab's tables and the floating Poké Balls. The earlier 9 was too generous. The furniture was built from fragments.

- **What was wrong:**
  - The starter "table" was five one-tile desk bottoms (`24B`/`24D`), so the balls sat on a white ring cut into the tile tops.
  - The wall desk held only the bottom half of Birch's round machine (`21C`–`21E`, without `214`–`216`).
  - Both side desks lacked their top pieces, and each had two different chairs stacked.
  - The Log desk ended in a vertical-desk piece.
  - Stray desk legs (`222`) stood at the wall base.
  - Cabinet tops under both bookshelves had no body.
- **What changed (layout only, same 15×11 size, no event moved):**
  - The starter table is Emerald's postgame starter table from Birch's lab (`LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB_WITH_TABLE`): top `293 294 295`, walkable legs `29B 29C 29D`, widened to five tiles with middle pieces under the balls at (5,6), (7,6) and (9,6).
  - The wall desk is Birch's computer desk and book table.
  - The Log desk at (2–4,4–5) is a book table.
  - The west and east desks use Birch's 3-tile desks, each with one chair.
  - The full round machine and printer stand at (11–13,6–7).
  - The cabinets under the shelves are finished with `228`/`204`.
  - Floor uses elevation 3, and furniture uses elevation 0 with collision, as in Birch's lab.
- **mGBA, private build `18cae560…`:** played a new game into the lab. The balls rest on the table. Chose Fennekin through the Yes/No prompt and received the 3 Potions. Read the Log from (5,4), talked to Larch from (8,5), and walked to both side desks. `validate-content.py` passes 153 maps. [Frame](.local/qa/claude-p25-lab/ingame-before-after-choice.png) · [layout](.local/qa/claude-p25-lab/lab-new.png)
- **Score:** 9 in every category, re-earned on this layout. Not tested: the postgame starter gifts at the table. That script doesn't touch the tiles.

## Claude review: piece 25 art audit closeout (2026-12-03)

The full record is in [ART_AUDIT.md](docs/phase7/ART_AUDIT.md#closeout-claude-2026-12-03).

- **Map change:** Larch's Lab furniture was rebuilt (`88a6b934`, [re-review](#claude-re-review-larchs-lab-furniture-2026-12-02)). Larch now uses Birch's field sprite, matching the intro (`fe6ce61c`). The lab stays at 9 in every category.
- **Art scores:** 9 in each of the five areas (title and intro, characters, Pokémon sprites, menus and maps, and visible text).
- **Verified** in mGBA on Business Sol's ROM `0e1d6d23…`.

## Claude review: piece 36, Kyogre and Groudon (2026-12-03)

- **Layouts (Claude, `a0775ef9`):**
  - **Trench Hollow** builds around Marine Cave End's still pool, mirrored and widened, inside its native wall collar. Kyogre is at (9,8), the trigger at (9,12) and the exit mat at (13,16).
  - **Quarry Deep** builds around Terra Cave End's lava pool. Groudon is at (9,8), the trigger at (9,12) and the exit mat at (3,16), with a rock outcrop in the quarry floor. Quarry Deep moved to General + Cave for the native lava.
  - In both caves the walls, the shore hall and the floors are original.
- **Entrances:**
  - **Hush Trench:** the shelf islet's sealed recess at (27,22) opens to Granite Cave's mouth after chapter 6. The player surfs to the sand at (27,23).
  - **Old Quarry Road:** a new mouth at (38,9) opens in the face above the middle dig pit, using Lantern Tunnel's two-tile mouth. The unsafe-ground sign is at (40,10).
  - Before chapter 6 both stay solid. Neither shows a dead-end hole.
- **Wiring (Sol, `7c4be15c`):** each entrance has warps in both directions, Iona's debrief sets the chapter 6 flags, both Lv. 70 encounters use the Rayquaza retry rules, and the Survey Log and Pokédex count them (183/183). Sol's controller pass covered:
  - the closed and open states of both entrances;
  - catch, KO, flee and whiteout, then retry on return;
  - Save and Continue inside each cave;
  - pending warps.

  [Evidence](.local/qa/sol-piece36-wiring/frames/)
- **Dialogue:** Claude edited Larch's briefing, the rival's closing line, the quarry sign's open text and Kyogre's retry line. Each was read in mGBA on shared ROM `a8c7e578…` ([frames](.local/qa/claude-p36/wire/frames/)).
- **Scores:** both caves get 9 in every category. Hush Trench and Old Quarry Road keep their scores, since each only gains a closed-then-open mouth.

## Claude review: piece 20, Act 3 fields, houses and the strait beach (2026-12-03)

This is a layout-only pass over four Act 3 maps. No event, warp, flag, ID or connection moved. Shared ROM SHA-256 `c6078c02…` (built on `b0bf659f` plus these layouts). The validator passes all 155 maps, and smoke passes. The save lock was refreshed for walkability, which is allowed before the release candidate. mGBA frames: `.local/qa/claude-p20b/p20b-ingame.png` (13 positions, walker `walk.py`).

- **Cloudstep Path (V 8 → 9).** The plateau "shoulders" had their bottom corners swapped (`06E2` where `06E0` belongs), so they drew as pinched knots. Both fields now use Sootopolis City's own ridge pieces (┌ `2D3`, ┐ `2D4`, └ `2E0`, ┘ `2E2`, ─ `2E1`, │ `2DA`):
  - **West field:** stepped terraces climb into both north corners, the way Sootopolis's contour lines do. A 3×2 boulder mass at (25–27, 6–7) sits beside Runa. The stair lane on row 8 stays open.
  - **East field:** there are boulder masses at (65–68, 9–10), (71–74, 8–9) and (76–77, 9–10), plus a bay off the north ridge at (68–72, 5–6).
  - **Cairn:** the cairn under its sign at (79, 5) is now a boulder instead of a faint rim stroke.
  - **Checks:** a static check keeps every trainer's sight line clear (Yara, Siv, Maeve, Leif and Sonja). Runa, the Icy Rock and the cairn sign can all still be reached.
  - **mGBA:** the walks run up both west stairs into the field, and up the east stair to (79, 9). (69, 8) stops at the bay, and (75, 7) walks down between the masses.
- **Windbreak Village (V 8 → 9).** This was the deferred note "the lookout drops to treetops with no view". Under the lookout cliff, (4–13, 21–23) is now a tarn built from Route 102's native pond: the `0B0`–`0B2` bank, the `0B8`/`0BA` sides, `0A1` water and the `002` shore. A tree pair stands at each end. It can't be reached, so it reads as the view the sign promises. The rail still blocks at (8, 17), and the lawn walks from (4, 16) to (15, 16).
- **Coldrun Houses 1, 3 and 7 (V and W 8 → 9).** They were borrowing Reedcross and Clayturn's tatami rooms. Each now has its own 11×8 room in `game/data/layouts/MeridianColdrunHouse{1,3,7}/`, built from Sootopolis City's house pieces: the stone floor, arched and round windows, and their furniture. This matches the village's Sootopolis look. Sol repointed the three layout paths in `b0bf659f`, and the size, tilesets, warps (4–5, 7) and NPC spots are unchanged.
  - **House 1 (the angler):** a dresser, a bookshelf and a plant, and a four-chair table.
  - **House 3 (the pass worker):** a fridge and sink counter, a sofa, and a low table with a chair.
  - **House 7 (the supply keeper):** twin bookshelves, a poster, a dresser and a TV, and a side table with two chairs.
- **Victory Strait (V 8 → 9).** This was the H1 note "the island's south skirt". Plain sand ran straight into the shallows on row 74, with no shore edge.
  - **Fix:** the south beach is now autotiled with the native corner set (`1A5`/`1A6`/`1A7`, `18D`/`18E`, `19D`/`19F`; `18D` is confirmed against Route 133). Two sand lobes at (10–15, 75) and (22–27, 75) echo the north beach's steps.
  - **Unchanged:** the Victory Road mouth (19, 73), its approach and the item at (9, 74).
  - **mGBA:** the beach walks both ways, (9, 75) → (15, 75) and (30, 74) → (24, 74).
  - **Still 8:** N and G. R is still Sol's second item.
- **Still open in piece 20:**
  - Headland Ledge T and G;
  - Victory Road 1F and Upper T (plain corners);
  - Drowned Gauge Station's remaining 8s;
  - League chambers W.

## Claude review: piece 20, Drowned Gauge shutter plaques (2026-12-03)

- **What was wrong.** On 1F (15–16, 10–11) and B2F (19–20, 12–13), the shutter is a stretch of the partition drawn with the top-wall cap `0619` instead of the partition cap `06E0`, because the scripts swap those cells to floor when it opens. Closed, it read as a stray stepped corner in the wall (the T note). It also looked exactly like wall (the H2 note "a native panel beside each shutter would hint at it").
- **Change.** The native wall plaque `0624`, the same one beside the 1F entry stairs and on B2F's north wall, now sits on the wall face next to each shutter: 1F (17, 11) and B2F (21, 13). It changes no collision. No event, warp or script cell changed, and the shutter cells are untouched.
- **Checks.**
  - Shared ROM `08bf3391…`. Smoke and the validator pass.
  - In mGBA, from (16, 12) on 1F and (20, 14) on B2F, the plaque reads beside the doorway in the postgame fixture, where the shutter is open (`.local/qa/claude-p20b/gauge-plaques.png`).
  - The closed state matches the layout render.
- **Scores.**
  - **1F:** T 8 → 9 and N 8 → 9. The notch now reads as a marked shutter, and the plaque points at the way down.
  - **B2F:** T 8 → 9 and N 8 → 9 for the same reasons.
  - **Unchanged:** B2F W stays 8; the walkway between the wells is held because it would change Vane's approaches. B1F stays at V, W and N 8: it is Shoal Cave's tide room as-is, and a station-themed rework there is a bigger change, held for Neon's blind assessment and Vic.

## Claude re-review: Neon's blind calibration (2026-12-03)

Vic approved an independent blind assessment by Neon (advisory scores; Claude keeps the official ones; any gap of 2 or more points comes back for re-review). Neon's 10-map calibration is in `.local/qa/neon-map-review/` (`scores.md`, `proposals.md`). Seabell, Route 2 and the barge hold matched exactly. Saltbloom, Copperline, Lantern Tunnel and Coldrun were within one point; their proposals go into the final polish list. Three maps had a gap of 2 or more, and on re-review I agree with Neon:

- **Highmoor Gym: V 9 → 7 and G 9 → 8.** Next to native Fortree Gym, where hedge columns divide the whole floor, Highmoor is mostly open yellow floor with a few hedge groups: (2–11, 4–5), (2–8, 7–10) and (2–7, 12–16). Its hedges are native, but there aren't enough of them. Any rework must keep the turnstile puzzle and the junior trainers' sight lines, so it needs Sol.
- **Newmoon Islet: V 9 → 7.** The cliff ring is a symmetrical oval, and the tree fill inside is even. The Darkrai clearing is bare.
- **Salvage rig: V 8 → 7.** It's a plain square deck on open sea, with sparse deck dressing and no waterline detail.

All three are now below 8. They head the polish queue ahead of the remaining Act 3 corners, and they stay blocking until a re-review scores 8 or higher.

## Claude review: Newmoon Islet terrace (2026-12-03)

This answers Neon's blind notes and my re-score: the cliff ring was a symmetrical oval, the tree fill was even, and the Darkrai clearing was bare. The generator is `.local/qa/claude-farwater/newmoon.v2.py`, and rows 0–8 (the Ferry Run band and channel) are unchanged.

- **Coast.** The row-width mask is now asymmetric:
  - a north lobe that leans west;
  - a west headland on rows 18–22, around the item pocket;
  - an east bay on rows 19–22, and a south-east shoulder.

  The two-tile sea lane round the east side to the pier is kept. A seventh whitecap sits off the bay at (32, 22), and another moved to (0, 27).
- **Terrace.** A native General rock band, the same pieces as Windbreak's lookout cliff (`0468`/`047C`/`046A` over `0478`/`0479`/`047A`), crosses the forest at (8–23, 17–18), with General steps at (18–19, 17–18). This lifts the clearing onto an upper tier, the way Southern Island's interior steps up. Path: pier → the south steps → a winding lower path past both lower items → the band steps → the clearing.
- **Clearing.** It is wider and irregular, (11–22, 10–15), with nine flower cells spread off-axis. A lower east glade at (18–23, 22–23) breaks up the tree mass.
- **Checks.**
  - All five events are unmoved and reachable from the pier (a static flood fill finds 135 land cells): Darkrai at (16, 12), and the items at (20, 14), (8, 20), (12, 24) and (17, 24).
  - The validator passes all 155 maps, and smoke passes. The save lock was refreshed for walkability, which is allowed before the release candidate. Shared ROM `ad60c3b3…`.
  - mGBA, on Sol's `newmoon-pier.sav` fixture, under the fog: up the south steps (16, 29) → (16, 26), the west pocket, the band steps (18, 19) → (18, 15), and Darkrai in the clearing (`.local/qa/claude-p20b/nm-ingame.png`).
- **Scores.**
  - **V 7 → 9:** the outline, the tiers and the clearing all read differently now.
  - **N 8 → 9:** the steps and the band make the route to Darkrai read.
  - **G 8 → 9:** this is Southern Island's terraced grammar.
  - **T and W stay 8.** The rim tiler still makes a few thick rock blobs at the south-west and south-east corners.

## Claude review: salvage rig waterline and decks (2026-12-03)

This works through Neon's blind notes in order: no waterline, sparse decks, and a rigid box.

- **Waterline.** Abandoned Ship's deck sits in a band of pale wash with pillar shadows below its hull. The rig now has the same native band on both sides of the pier:
  - the wash is `059E`, with the `05B5`/`05B7` sides and the `05BD`/`05BE`/`05BF` bottom edge, at (5–12, 26–27) and (19–26, 26–27);
  - the shadow `0734` sits under the end pillars at (6, 26) and (25, 26).

  The band is blocked, as it is natively, so the hull can't be surfed against. The surf approach from the Farwater seam to the pier is unchanged; a static flood fill reaches (15, 30).
- **Decks.** I added deck dressing from the rig's own vocabulary:
  - crates `0661` at (13, 15), (18, 14), (19, 21) and (20, 21);
  - buoys `0735` at (21, 21) and (24, 12);
  - deck damage `07C8` at (22, 20).

  Each one clears all three trainers' sight lines: (7, 12–14), (24, 15–18) and (8–9, 20). The NPCs, the rival and both items are still reachable (153 land cells). An earlier draft cut off the item at (21, 11), and I caught and fixed that before installing.
- **Checks.** Shared ROM `7322e06e…`. The validator passes 155 maps and smoke passes. The save lock was refreshed for walkability. mGBA, on Sol's `rig-pier.sav`: up the hull stairs from the pier, the lower deck, the upper platform's east nook, and the pier from the sea (`.local/qa/claude-p20b/rig-ingame.png`).
- **Scores: V 7 → 8,** which clears the gate. The square silhouette is the remaining V point. It is listed for the final pass: a side gantry or a stepped corner, which would need native inward rail corners.

## Claude re-review: Neon's full blind pass (2026-12-03)

Neon blind-scored all 137 maps outside the held-back Act 3 set. Its notes are in `.local/qa/neon-map-review/` (`scores.md`, `proposals.md`). I re-reviewed every map where Neon was two or more points below me, using Neon's current renders. Those renders postdate `2a91ee19`. Neon was right on most of them: I had scored the alpine and moor stretch, and two Act 1 and 2 interiors, too generously. Vic flagged the Kiln Shed from a screenshot in the same hour.

- **Kiln Shed: V 9 → 7, G 9 → 7, T and W 8.** The room had a half desk (`249/24A` at (11–13, 7) with no top row), stools on leftover teal squares on the green floor, and a large empty workshop floor.
  - **Rebuild in progress:** it is now a crop of native Stern's Shipyard 1F, keeping the office desks, the engine bay, the girders and the crate stacks. The stair to Stern's 2F becomes plain wall, and the border is now the native dark border. The door is unchanged.
  - **Waiting on Neon** (Vic moved the job from Sol, who is low on usage): the layout stays uncommitted until Neon moves Rusk to (15, 7), the manifest sign to (10, 6) and the equipment sign to (16, 6). The engine covers or boxes in all three old spots. I re-score when Neon's move lands.
- **Coldrun Houses 3 and 7: V 9 → 7, then fixed to 9.**
  - House 3's low table hugged the left wall, and both right halves were bare.
  - House 3 now has the low table centred with a chair on each side, a dresser between the windows, and plants in both lower corners.
  - House 7 has a second sitting group on its right and a corner plant.
  - Checked in mGBA from the door and beside the NPC (`.local/qa/claude-rescore/rescore-ingame.png`).
- **Blocking (V 7), to be fixed:**
  - **Moor Road:** six rocks in a near-grid on a bare moor, and a square fenced pond. N 8, G 8.
  - **Coldrun Pass:** bare white slabs with a few outcrops.
  - **Pass tunnel:** a box cave with one rock column. G 8.
  - **Coldrun Icehouse:** previously unscored. A square ice room with one ice sheet. G 8.
  - **Gull's Rest Rematch Hall:** previously unscored. Eleven identical plants along the back wall, and nothing that reads as a champions' venue. G 8.
- **Down a point (8), not blocking:**
  - **Cloudstep:** the east mesa is still a box.
  - **Coldrun Gym:** wide bare ice floors.
  - **Signal Tower 3F:** no focal transmitter for the climax. G 8.
  - **Clay Ridges Rest Hut:** a verbatim native Safari rest house, as sparse as the original. G 9 → 8.
- **Neon's harsher calls I didn't adopt:** the ones above where I scored 8 against Neon's 7, plus the Regi chambers (native clones, already V 8) and the Ferry Run R (its item note goes to Sol's item pass).

## Claude review: Kiln Shed rebuild (2026-12-03)

**Accepted: Neon's `a4a82aa5` (events and Rusk's route) and `2f8475c9` (render-maps fallback).**

- **Layout.** The committed `map.bin` is byte-identical to my native Stern's Shipyard 1F crop. It has the office desks and stools, the post wall with its gap at rows 9–10, the engine bay, the girders and the crate stacks. The stair to 2F is now plain wall, and the border is the native dark one. On the new `scan-tile-pairs.py` the old room gives 10 hits, including the half desk; this one gives 0.
- **Events.**
  - Rusk is at (15, 7), the manifest sign at (10, 6) (the paper bench), and the equipment sign at (16, 6) (the crate stack).
  - After the manifest, Rusk walks around the engine and the girder to (11, 8). That puts him a step down and to the right of the player at the bench, facing them. Neon's frame shows it reading naturally (`.local/qa/neon-polish-b/shed-mgba/shed2/froakie-on/joba/frames/05-rusk-arrived.png`).
  - Neon noted that (14, 7) is the engine edge, so you talk to Rusk from (15, 8) or (16, 7).
- **Checks (Neon).**
  - ROM `c92509d7…`, the validator passes 155 maps, the save lock is rewritten for (1, 2), and smoke passes.
  - In mGBA: walked the office through the post gap, both signs, and Rusk before and after the manifest, including his live walk and the flag being set.
  - Not re-tested: the TM pickup at (2, 2) and the door back to the Quay. Neither changed.
- **Scores: all 9.**

## Claude review: Highmoor Gym hedges (2026-12-03)

Neon's blind note ("mostly open yellow floor … sparse Fortree partitioning") stood at V 7. I added six hedge clumps in the room's own native column vocabulary: cap `609`, body `61A`, bottom `611`, with `3207`/`3205` shadows on the right and `3203` below.

- **Lower band:**
  - a west partition at (7–8, 12–14), which makes the west control a nook you reach round its foot;
  - a centre clump at (10–12, 12–13) above the youngster;
  - an entrance flank at (3–5, 16–17).
- **Middle band:**
  - a corner clump at (2–3, 7–8) by the guide;
  - a partition at (6–7, 7–8) between the deck landing and the centre block;
  - a clump at (17, 7–8) behind the east console.

**Checks:**
- The two deck gaps and the `setmetatile` cells are unchanged, and the route works: door → west control → middle band → east control → Leader.
- All four trainers' sight cells are open floor, and the youngster and the guide can still be talked to.
- The new `scan-tile-pairs.py` raises only one new pattern: hedge caps under the rail rows. The existing centre block already used it, and it renders cleanly.
- Shared ROM `d8e2150c…`. The validator passes 155 maps, the save lock is rewritten for walkability, and smoke passes.
- mGBA, five frames across all three bands (`.local/qa/claude-highmoor/gym-ingame.png`).

**Scores: V 7 → 8,** which clears the gate. The Leader's hall (rows 3–5) is still wide and open, which is the remaining V point. For the final pass, it needs a flanking-hedge design that keeps the top junior's sight line (5–7, 4).

## Claude review: Neon job B polish drafts (2026-12-03)

Neon drafted all five maps that were blocking at V 7, in `.local/qa/neon-polish-b/` (with `SUMMARY.md` listing every walkability change). I installed four of them. On `scan-tile-pairs.py` they add 0 new hits and clear 5 existing ones; Neon's BFS (with ice physics on the Icehouse) found every event, warp, seam and sight line reachable.

- **Moor Road: V 7 → 8.**
  - The rock near-grid and the fenced square pond are gone. In their place are natural stepped tarns, tall-grass sweeps, wildflowers and capped tree clumps.
  - Roads, the gate cells, the seams and every trainer's sight line are unchanged.
  - The grass is a little busy in small patches; consolidating it is a final-pass item.
- **Coldrun Pass: V 7 → 8.** Native Sootopolis terrace balustrades with stairways break up both slabs, and the floating ridge slivers are gone. The seam row (0–2, 17), the warp and the waterfall are unchanged.
- **Coldrun Pass tunnel: V 7 → 8.** Granite Cave-style stepped walls, alcoves and buttresses replace the box. There is now a central rock spur, and the boulder column is broken up. Kirsty's full sight line is now open.
- **Coldrun Icehouse: V 7 → 8.** Shoal Cave-style glacier walls, two raised ice plateaus and branching ice bays with boulder stoppers. The exit, the Regi door and its `setmetatile` cells are unchanged.
- **Icehouse slides, verified in mGBA (`.local/qa/claude-ice/`).** My own ice-physics search (`icebfs.py`) checked three game states: door shut, postgame with Merrin, and door open. In all three it found every target reachable, and every reachable stopping cell can slide back to the exit. I then drove seven model routes on ROM `a2c6e776…` with a Repel count patched into the test save, and all seven ended on the predicted tile: Mina, the chart, Never-Melt Ice, the Star Piece, the Regi door, and from the Star Piece and from the door back to the exit. The real slides are (12, 13) → (12, 5), (9, 13) → (9, 5) and (13, 7) → (9, 7) → (9, 13).
- **Gull's Rest Rematch Hall: approved, not yet installed.** It's a Battle Tower lobby crop with arena doors, a reception counter and a mat. The map reuses the native `LAYOUT_BATTLE_FRONTIER_LOUNGE1`, so it needs a new Meridian layout appended in the patch, plus the host moved (5, 3) → (6, 4). That wiring is with Neon.
- **Checks:**
  - Shared ROM `a2c6e776…`. The validator passes 155 maps. The save lock is rewritten for the walkability and elevation changes only, and smoke passes.
  - mGBA, six frames: Moor Road centre and tarn, both Pass terraces, the tunnel entrance and the Icehouse door (`.local/qa/claude-rescore/jobB-ingame.png`).

## Claude review: Neon jobs C and D (2026-12-03)

Job C was the defect hunt for Kiln Shed-type breaks: half assemblies, cut trees, props on the wrong floor and tiles never used natively. Neon worked from the `scan-tile-pairs.py` report plus seven of Vic's screenshots, and drafted 43 maps in `.local/qa/neon-pairs/` (`SUMMARY.md`, `triage.md`). Job D installed the Rematch Hall.

- **Job C: installed all 43 drafts in 42 files (Coldrun Mart shares Cinder Mart's block data).** Most are tree caps and bases restored, half desks and counters completed, and stray tiles swapped for their native pieces. Across all maps the scanner drops from 580 suspect cells in 275 pairings to 451 in 187. Most of the remaining cells are trees without caps under roads, cliffs and roofs, which are mine for the next session.
- **The four new Marts (Cinder, Reedbud, Saltwick, Coldrun)** now use a full native counter. In mGBA, from the counter front, all four clerks answer: three give their greeting or gift line, and Coldrun opens BUY/SELL/QUIT.
- **Cinder Quay fix (mine).** The draft turned tree bases at (32–35, 3) into grass, which opened a path around the freight gate to Kiln Road and beyond. The validator's gate check caught it as "unexpected reachability before the manifest". I extended the boulder through rows 2–3 (0x470–0x47A). It renders as one whole rock beside the road, and the validator passes again.
- **Safety:**
  - No event became unreachable, and no event cell or trainer sight cell changed collision.
  - Every changed edge cell is blocked on the neighbour side, so no new seam crossings.
  - Progression gates: 409 of 417 proved. The 4 unproved are the same pre-existing native handlers as before.
- **Job D: Gull's Rest Rematch Hall, V 7 → 8.** It's a new layout, `LAYOUT_MERIDIAN_GULLS_REST_REMATCH_HALL` (13×8, appended at the end of the patch so no layout ID shifts). It's a Battle Tower lobby crop with arena doors, a reception counter, a PC, a sofa and a mat, and the host moved from (5, 3) to (6, 4) behind the counter. In mGBA the host is talkable from the counter front, and the room reads as a champions' venue rather than a plant-lined hallway.
- **Checks:**
  - Shared ROM `f334a844…`. The validator passes 155 maps. The save lock is rewritten (923 layout ids, walkability and elevation only), and smoke passes.
  - mGBA frames: the four Mart counters, plus Cinder Quay, Causeway, Tidetop and Kiln Road (`.local/qa/claude-jobc/jobc-ingame.png`), and the hall (`hall2.png`).
- **Next session:** add tree and pine completeness rules to the scanner (from Neon's `draft_wave4_trees.py`), then fix the remaining trees without caps.

## Claude review: tree slice 1, real breaks (2026-12-03)

The tree rules (`5e5488aa`) flagged 583 cells. About 155 were real breaks: pines with no top or no trunk, half trees, two right halves side by side, and trunks with no crown. The other ~428 are whole round trees whose tip row is clipped where the crown meets a path, cliff or fence. Those are slice 2.

- **Pines (Gull's Rest Harbor and Heights, Newmoon, Ferry Run, Saltwick, Sedge Flats).** Every pine column now reads as top, body, trunk. The cliff-base hedges at Gull's Rest became real pines: a `0CE` top set into the cliff base and a `016/017` trunk below. Trunk stubs crowded by a cliff became grass. The tileset pine tops (Battle Frontier `3F8`, `01D`) are respected. Harbor's north edge faces the sea, so the plaza's top row is now the Battle Frontier railing (`26C/26D`) instead of floating pine tops.
- **Newmoon upper grove (Vic's screenshot).** The trunk-only bases under the north cliff at (13,10), (19–20,10), (11–12,11) and (21–22,11) are gone. Every pine along the cliff fringe now has a top. The clearing approach and the pickups are unchanged.
- **Coldrun east strip.** A column of right halves sat against the white rock. The rock edge moves one column east, so the strip is two columns of whole trees. (53,26) stays walkable for the save lock.
- **Small sites:** Bellmouth, Causeway, Cloudstep, Kiln Road, Lantern Town, Reedbud, Reedwater Loop, Saltwick, Sedge Flats and Tidetop. Lone half tips became grass. Trunk-and-tip tiles under paths became grass tips. Duplicate half columns were removed.
- **Checks:**
  - Shared ROM `e7e9624a…`. The validator passes, the save lock passes, and smoke passes.
  - The scanner now has 0 real tree breaks. Total suspect cells drop from 1032 to 889, and 436 tip cells remain for slice 2. The only new pair hit is `26C↓270` at Harbor (12–13, 0) and (32, 0), the railing's corners, which read cleanly in mGBA.
  - mGBA frames are in `.local/qa/claude-trees/ig1.png`, `ig2.png` and `ig-nm.png`. Newmoon was captured with Sol's `newmoon-unlocked.sav`.
- **Scores:** unchanged. These fixes lift no category over a threshold on their own. Sol's blind second check comes next.

## Claude decision: clipped tree tips accepted (2026-12-03)

Slice 2 was meant to cover the ~436 cells where a whole round tree's top crown sits straight under a sand path, snow ledge, fence, road or roof with no tip row.
- **Why it can't be fixed natively.** A forced-tip re-tile solver (`.local/qa/claude-trees/tipfix.py`) found a native fix for only 2 trees. Emerald has no tip tile for those edges. The other solutions cut paths in two or deleted a road.
- **How it reads.** In mGBA (`ig-tips.png`: Coldrun Pass, Old Quarry Road, Cloudstep, Brackish) the crowns read as normal round trees.
- **Decision.** Vic accepted it as a documented deviation (`docs/standards/MAP_STANDARDS.md`).
- **Installed: Crown Landing (51–55, 12).** The crowns under the cliff base get native tips set into the rock (`1F0/1F1`).
- **Scanner:**
  - It no longer flags a top crown's up side (`1D4–1D7`).
  - It always checks a pine trunk or body for its crown above, and a round trunk for its crown. This is the Newmoon stub that slipped past: the old Newmoon now flags 25 cells.
  - Current maps: 0 tree hits, and 452 suspect cells in all (non-tree pairs, as after job C).
- **Checks:** shared ROM `41e722c4…`. The validator, save lock and smoke pass.

## Claude review: Newmoon and Lantern Town docks (2026-12-03)

Sol's slice 1 blind check scored Newmoon Islet and Lantern Town G 7. Both landings were built from Pokémon Center roof tiles (`1AA–1BC`), which leave a roof lip over open water.
- **Newmoon (14–19, 30–33): a Pacifidlog raft.** Native sides `218/21C`, floor `221`, bottom lip `228/229/22C` and the step `22A` at (17, 33). The raft's top row meets the cliff base below the stairs.
  - mGBA: Surf launches from the step. Surfing back lands on the raft edge, as on the old dock.
- **Lantern Town (8–11, 19–24): a Slateport stone pier.** Native rims `234/202/23C`, the `2FE/25D/2FF` end, a `189` water wall below, `192/190` side shading and `19A/198` corners. The only scanner hit is the shoreline-to-rim join at (7, 20).
- **Collision and elevation are unchanged on every cell. Behaviour changes:**
  - The raft lip `228/229/22C` is native ocean water. It still stands and surfs like the old dock.
  - The pier tiles are Normal, like the roof tiles they replace.
- **Checks:**
  - Shared ROM `1dcc1e4d…`. The validator, save lock and smoke pass.
  - Frames: `.local/qa/claude-trees/ig-dock.png` and `nm-walk.png`.
- **Scores:** my table's G for both maps stands. Sol's 7 was a prompt to re-review, and the roof lip it caught is now fixed. The scores hold pending Sol's blind check.
- **Fix after Sol's blind check (F 7: Continue regression).** Sol found that a save standing on the raft lip (15/16/18, 33) continued as Surfing, because `229` is native ocean water and the initial transition picks Surf from behaviour. Row 33 is now land (`220/221/224`). The water-backed lip `228/229/22C` moved into row 34, which was already water (elevation 1). No collision or elevation changed. The raft is five rows, with no step tile.
  - mGBA, ROM `9bbf8db3…`: a pending Continue at (15–18, 33) loads on foot. Smoke passes.

## Claude review: Signal Tower 3F transmitter (2026-12-03)

Neon's blind pass (V 7, G 7) and my re-score (G 8) both noted that the tower's climax room had no focal transmitter.
- **Change:** Aqua Hideout B2F's native generator (4×6, Facility tileset) now stands at (9–12, 0–5) in the back wall. Its base sits on the Reset console at (11, 5), so the "SIGNAL RESET" interaction happens at the machine. The right desk, its stool and the stool at (8, 3) went to make room. The generator's floor corners became Space Center floor.
- **Walkability:** 10 floor cells under the machine are now blocked, (9–12, 2–3) and (10–11, 4). (9, 4), (12, 4), (9, 5), (12, 5) and (13, 5) are walkable. All events are unchanged and reachable. Reset is read from (11, 6) facing up.
- **Save lock:** rewritten (`save_lock.py write`). The diff covers walkability only, for Signal Tower 3F plus the cells today's tree slice opened (Coldrun, Ferry Run, Newmoon, Gull's Rest Heights, Reedbud, Sedge Flats).
- **Checks:** shared ROM `b4e970e4…`. The validator, save lock and smoke pass. In mGBA the room reads with the transmitter as its centrepiece, and Reset answers from the machine front (`.local/qa/claude-trees/ig-st3.png`).
- **Score:** G 8 → 9 and V 8 → 9, pending Sol's blind check.
- Follow-up (2026-12-03, Vic's report): after the reset, the 3F script still swapped a lit PC tile (`0x005`) onto (11,5), so a monitor sat in the generator's base. Claude removed the swap on load and on reset (Sol's script, reported to Sol) and changed the line to "The transmitter hums back to life." ROM `59b6faf6`; validator, lock and smoke pass. mGBA on the postgame save shows the generator whole from (11,6) and (7,6).
- Sol blind check (2026-12-03, ROM `59b6faf6`): passes every category at 9. The stair and all five events are reachable. Reset works before and after Badge 7 and repeats correctly. Stair round trips and Continue (two native, one pending-coordinate) keep both flags, and (11,5) stays `0x256`. The two pair advisories are old wall/desk joins. Astrid's sight tile (13,7) was already covered by the table, and her battle still triggers from (14,7). [Report](.local/qa/sol-second-check/slice-3.md).

## Claude review: Newmoon Islet rim corners (2026-12-03)

This addresses the two 8s from the terrace review, which were caused by the stepped rock blobs at the south-west and south-east corners.
- **Fix.** The outer rim now uses Southern Island's diagonal grammar:
  - each step beside a west shore corner (`181`) is the slanted piece `07B`, with `089` above it;
  - each step beside an east shore corner (`180`) is `07D`, with `074` above it.

  There are 14 steps, at (3–13, 22–29) on the west and (21–28, 18–29) on the east. Only metatile ids changed, so collision and elevation are unchanged and the save lock passes without a rewrite.
- **Checks.** The pair scan finds 0 suspect cells. The validator, lock and smoke checks pass on ROM `f8436416`. In mGBA on `newmoon-unlocked.sav`, under the fog, the corners now read as sloped rock rather than square stairs (`.local/qa/claude-trees/nm-diag-ig2.png`).
- **Scores.** T 8 → 9 and W 8 → 9, pending Sol's blind check.

## Claude review: salvage rig north-east notch (2026-12-03)

This deals with the rig's last V point, its square silhouette.
- **Fix.** The east walkway's top three rows, (23–25, 9–11), are now open sea, so the rig steps in at its north-east corner. The upper tier's rail turns down at (22, 9) (`25E`). The walkway gets its own top rail at row 12: an end cap `265`, then `269`, then the corner `25E`. The crate at (23, 10) and the buoy at (24, 12) went with the cut. No event moved: the Ability Capsule at (21, 11) is on the upper tier, and the east crew at (24, 14) still sees (24, 15–18).
- **Checks.** The only new non-native join in the pair scan is the end cap against the tier rail, `262→265` at (22, 12). `25E↓262` was already there at the old corner. The save lock was rewritten for this map only, with 4 walkability rows. The validator and smoke pass on ROM `4033946c`. On `rig-pier.sav` in mGBA, the corner reads as a step from the upper tier (`.local/qa/claude-trees/rig-ig2.png`).
- **Scores.** V 8 → 9, pending Sol's blind check. T, W and G stay 8: the rail joins that aren't native (`25E↓262`, `26A↓3C9`, `26A↓218`) and the pier's bottom lip.

## Claude review: salvage rig wash landing (2026-12-03)

**Sol's slice 4 blind check** (ROM `4033946c`, [report](.local/qa/sol-second-check/slice-4.md)):
- **Newmoon Islet** passes at T 9 and W 9, with every category at 8 or higher.
- **The rig's notch** passes at V 9. The east crew, the Ability Capsule, the Surf in the notch and pending Continue are all verified.
- **Rig G 7.** Sol marked G down because the standalone landing at (13–18, 26–29) still used the Pokémon Center roof pieces (`1AA–1BC`), the same fault as the old docks.

**The fix** follows Abandoned Ship, where the stairs lead straight down into the pale wash band.
- The rig's two wash strips now run as one band, `19E` over the `1BE` edge, from x 7 to 24 on rows 26–27. The roof-tile pad is gone, and (13–18, 28–29) is open sea.
- At the foot of the stairs, (14–17, 26) is walkable wash (`MB_SHALLOW_WATER`, elevation 3). The edge cells below it, (14–17, 27), are surfable (`MB_OCEAN_WATER`, elevation 1). The rest of the band stays blocked, as it is natively.

**Checks.**
- In mGBA on `rig-pier.sav`, Surf starts from the wash at (15, 26). Surfing back up from (15, 31) lands on foot and climbs the stairs to (15, 24).
- The pair scan no longer flags any landing pairs. The save lock was rewritten for this map only, with 3 rows.
- The validator and smoke pass on ROM `4aae388a`.

**Scores.** G is back to 8 and T stays 8, pending Sol's recheck. Both are held by the rail joins that aren't native (`25E↓262`, `26A↓3C9`, `26A↓218`).
- **Sol's recheck** (ROM `4aae388a`, addendum in [slice 4](.local/qa/sol-second-check/slice-4.md)): G 9. All four Surf launch, dismount and stair routes pass. All 20 pending Continue cases load in the right mode, including every former pad cell. The old pier save and fresh land and sea saves pass ordinary and repeat Continue. Claude accepts G 9: the landing is now fully native, and the rail joins are counted under T, which stays 8 with W.

## Claude review: Victory Road 1F and Headland Ledge edges (2026-12-03)

Both maps were held at T 8 for plain wall corners and edge stubs.
- **Victory Road 1F, the hall's west end.** The wall now steps from the x 5 edge to the x 2 edge in one native corner row at (2–5, 14): `21B`, `219`, `219`, `21A`, the same pieces Emerald's Victory Road 1F uses at (1–3, 12–13).
  - The doubled edge column at x 1 (rows 15–30) is now wall fill, so the west wall is a single `212` edge, as it is natively.
  - The stub at (4, 12) became fill, and (3–4, 15–16) became floor.
  - The channel's corner at (27–29, 22–25) is left as it is: it is already Emerald's sawtooth (`21A` beside `21B`).
- **Headland Ledge, tier-end stubs.** Where a grass tier poked one cell into the plateau, the plateau's face now runs straight down:
  - east: (31, 12–13) and (31, 19–20) are the `072` face, with fill behind them at x 32;
  - west: (5, 18–19) are the `070` face, with fill behind them at x 4.

  No event or sight line is affected: Nell at (10, 19) sees x 7–9, and the item is at (30, 11). The south-east pocket's diagonal steps stay as they are; a mocked fix only moved the stagger.
- **Checks.**
  - The pair scan finds no new joins: Victory Road 1F has 0, and Headland only has its existing sky-edge pairs.
  - The save lock was rewritten for these two maps (7 rows).
  - The validator and smoke pass on ROM `4552b5be`.
  - mGBA on the postgame save: Headland's east edge from (29, 12) and (29, 19) and its west edge from (6, 18), and Victory Road 1F's corner from (4, 17), all read cleanly (`.local/qa/claude-trees/fix-ig2.png`).
- **Scores (pending Sol's blind check).**
  - Victory Road 1F: T 8 → 9. N stays 8 until the gallery gets a pointer sign, which is Sol's event.
  - Headland Ledge: T 8 → 9. G stays 8 for the sky-edge joins.
- **Victory Road Upper, north-west corner** (same session). This had the same tiler artifacts as Victory Road 1F. The floating face stubs at (4–5, 9), (3, 10) and (2, 11) and the doubled edge at x 1 (rows 12–24) are now wall fill. That leaves the native step `21B 219 21A` at (2–4, 12) and a single `212` edge at x 2. Only wall cells changed, so the save lock passes without a rewrite and the pair scan finds 0. mGBA from (4, 14) and (4, 21): `.local/qa/claude-trees/vru-ig2.png`. **T stays 8:** the other lower-terrace corners, at (36–38, 2–7), (20–23, 20–22) and (33, 23–25), are still to do.
- **Sol's slice 5 blind check** (ROM `94b4c5d9`, [report](.local/qa/sol-second-check/slice-5.md)): Victory Road 1F and Headland Ledge pass at T 9. Upper's north-west corner reads cleanly, and its T stays 8. Every event approach and reciprocal warp is reachable. In mGBA, Nell triggered from (7, 19), the Star Piece and Max Revive were collected, and the stair between 1F and Headland works both ways. All six newly blocked Headland cells resume on foot with a walkable exit, and repeat Continue works. Both pre-unlock cases return to Crown Landing. Upper's wall-only edits leave the reachable set unchanged.

## Claude review: Victory Road Upper corners (2026-12-03)

This finishes Upper's T 8 list, after the north-west corner earlier today.
- **North-east room (33–37, 1–6).** The room is now a rectangle:
  - The ragged east boundary at (35–37, 2–4) is raised floor (4 cells opened).
  - The face row runs `219` along row 1 to x 37, with the `210` cap at (38, 1). The inner corner `222` is at (37, 2), and a single `210` edge runs down x 37.
  - The doubled x 38 edge and the stub at (36, 6) are now fill and ledge.
- **Middle block (20–23, 19–24).** The face stub at (22, 20) and the doubled x 23 edge are now fill.
- **South-east (30–33, 18–25).** The doubled x 30 edge (rows 18–22) and the doubled (32, 24–25) are now fill.
- **East wall.** The doubled x 38 edge (rows 11–25) and the floating faces at (36–37, 10) are now fill.
- **Two short spines and the south-west stub.** These went at (12, 26–28), (29, 8–9), (3, 26) and (4, 27–28).
- **Checks.**
  - A detector for doubled `210`/`212` edges and floating `219` faces now finds only spine joins, which are intentional.
  - The pair scan finds 0. The save lock was refreshed for this map (2 rows, the 4 opened cells). The validator and smoke pass on ROM `10e8f2b0`.
  - mGBA from (34, 4), (19, 22), (33, 21), (35, 18), (10, 26), (27, 9) and (6, 26): `.local/qa/claude-trees/vru3-ig2.png`, `vru4-ig2.png` and `vru5-ig.png`.
- **Victory Road 1F.** The same detector finds more doubled edges there, but they belong to wall spines, and removing one column leaves gaps. They stay as they are: Sol has already passed 1F at T 9.
- **Scores.** T 8 → 9, pending Sol's blind check. G stays 8: the dais crystals (`359`) aren't used in Emerald.
- **Sol's slice 6 blind check** (ROM `10e8f2b0`, [report](.local/qa/sol-second-check/slice-6.md)): T 9 and G 8 are confirmed.
  - The only change to reachable floor is the four north-east cells, and no route was lost.
  - In mGBA, Stone Edge was collected from (36, 3), the summit doorway works both ways, the Full Restore was collected, and Garran and Vera trigger.
  - Pending Continue on all four new cells loads on foot at elevation 4. An in-game save at (35, 2) passes ordinary and repeat Continue.

## Claude decision: native-fidelity 8s accepted (Vic, 2026-12-03)

Vic accepted these as deliberate 8s, so they don't need a final-pass rework:
- Drowned Gauge B1F (V, W, N 8), which is Shoal Cave's tide room as-is;
- the Regi chambers (V, W 8) and the 10 League chambers (W 8), which are Emerald's own rooms;
- Drowned Gauge B2F (W 8). Narrowing the walkway would change both of Vane's approaches.

Next up is the indoor rooms held at V 8.

## Claude review: indoor V 8 pass (2026-12-03)

- **Bellmouth Name Rater.** The back wall was bare. It now has the native house window pair (`206` over `20E`, as in `HouseWithBed`) at (7, 0–1) and (9, 0–1), clear of the cabinet at x 5 and the fridge at x 10. Only wall cells changed, so collision is unchanged. mGBA from (8, 3): `.local/qa/claude-trees/nr-ig2z.png`. The ROM is `21784786`, and the validator, lock and smoke pass. **V 8 → 9,** pending Sol's blind check.
- **Clay Ridges Reserve Gate and Rest Hut (Claude, on Vic's "up to your call", 2026-12-03).** Both are accepted 8s on the same native-fidelity grounds. They are verbatim copies of Emerald's Safari Zone entrance and rest house, and they are as sparse as the originals.
- **Coldrun Gym (wide bare ice floors).**
  - Sootopolis Gym's ice boulders (`203`) now sit on the blocked ice band at (4, 9), (7, 9), (13, 9) and (16, 9). They're on row 9 so that none of them sits directly under the band's wall edge. This changes no collision.
  - The back wall gains a second pair of the Gym's own fountains at (4–5, 1–3) and (15–16, 1–3), copied from the centre pair. Four row-3 floor cells are now blocked. They are clear of every trainer's sight line: (3, 3) faces down and (15, 5) faces left.
  - The bridge cells at (10–11, 8–9) that the script swaps are untouched.
  - The pair scan's two remaining hits are the existing band corners. The save lock was refreshed (1 row). The validator and smoke pass on ROM `228fd7d1`. mGBA from (10, 6) and (10, 11): `.local/qa/claude-trees/cg-ig2.png`.
  - **V 8 → 9,** pending Sol's blind check.
- **Gull's Rest Rematch Hall.** The right corner now has the Battle Tower lobby's twin plants (`25F` over `267` at (11–12, 6–7)), exactly as the native lobby pairs them at (23–24, 8–9). Two floor cells are now blocked, and the host at (6, 4) and the counter front are untouched. With that, the room is a faithful lobby crop. The lock was refreshed (1 row), and the validator and smoke pass on ROM `8397aead`. mGBA from (9, 6): `.local/qa/claude-trees/rh-ig.png`. **V 8 → 9 and G 8 → 9,** pending Sol's blind check. N stays 8.
- **Coldrun Icehouse and Pass tunnel stay at V 8.** After today's job B rework, both read as native Shoal Cave and Granite Cave rooms. Neither has a clear native addition that would lift it to 9, so both are left for the final pass.
- **Sol's slice 7 blind check** (ROM `8397aead`, [report](.local/qa/sol-second-check/slice-7.md)): all three rooms pass at V 9, and the Rematch Hall's G 9 is confirmed.
  - **Name Rater:** the dialogue and the Champion rematch menu work.
  - **Coldrun Gym:**
    - All four juniors trigger from their farthest sight tile, and the leaders start by interaction.
    - The bridge lanes block without the log and open with the valve.
    - All eight pending cases on the blocked cells, across both bridge states, recover and can move.
  - **Rematch Hall:** only (11, 7) is blocked. (11, 6) stays walkable under the plant top, which matches the native plant. This corrects my note above.

## Claude review: Highmoor Gym hedge columns (2026-12-03)

This follows up the re-review note that Highmoor had too few hedges next to native Fortree Gym.
- **Change.** I added five Fortree hedge columns, each a `209` top over a `211` body, with the `203`, `205` and `207` shadows below and to the right:
  - (3, 3–4) and (15–16, 3–4), framing the leader band's corners;
  - (15, 7–8), beside the east lever's computer;
  - (2, 13–14), under the picnicker.

  The gate cells (5–6, 11) and (13–14, 6) and their `setmetatile` scripts are untouched.
- **Static check, with the gates open.** A flood fill from the door reaches the leader's front and an approach cell for every trainer, both lever computers and the guide. Every sight-line cell stays open: (5–7, 4), (3–4, 12), (15–16, 10) and (14–16, 16). I dropped a sixth column at (13, 15–16) because it cut off the trainer at (17, 16).
- **Checks.** The pair scan adds only three joins of the kinds the Gym already has: shadow over fence, and fence over hedge top. The save lock was refreshed (8 rows). The validator and smoke pass on ROM `5c69e691`. mGBA from (9, 4), (13, 9) and (4, 13): `.local/qa/claude-trees/hg-ig2.png`.
- **Scores.** V 8 → 9, pending Sol's blind check. G stays 8: the floor is still more open than Fortree's, and a full hedge maze would mean redesigning the puzzle.
- **Sol's slice 8 check found two faults** ([report](.local/qa/sol-second-check/slice-8.md); C 7 and F 6 on `5c69e691`):
  - **(16, 7) became a sealed pocket** between the new (15, 7–8) column and the computer. A pending or in-game save there trapped the player.
  - **My hedge writer dropped elevation 3 to 0** on the five shadow cells. Eider's tile (4, 4) went from `3202` to `0205`.

  **Fix:**
  - The (15, 7–8) column is gone, so (16, 7) is back to how it was.
  - Every changed cell now keeps its original elevation 3.
  - A static check found one more potential pocket, (16, 5), sealed by the top-right hedge, the pillar and the fence. The x 16 column is now 3 tall, (16, 3–5), so that tile is visibly blocked.

  The flood fill now finds no walkable cell that can't be reached. The lock was refreshed, and the validator and smoke pass on ROM `0be50283`. The claim stays V 9, G 8.
- **Sol's recheck** (ROM `0be50283`, slice 8 addendum): C 9 and F 9. Highmoor Gym is now V 9 and G 8, with every other category at 9.
  - Eider's elevation and sight helper pass, and all trainer triggers replay.
  - Both levers and all four gate lanes work.
  - All nine blocked cells, (16, 5) included, pass pending and repeat Continue in both gate states (18 cases).
  - From (16, 7) the player can walk out with the east gate closed or open, and the earlier trapped save now recovers.

## Claude review: length pass slice 1, Copperhold and Relay HQ (2026-12-04)

Sol's slice 1 (`da2c43b6`, ROM `a85ea958`) changes events and scripts only. No layout changed, so every score holds at 9.

- **Copperhold Gym.** Two new talk-to-battle juniors stand on floor cells: Ada at (4,4) beside the dais, Leni at (15,12) by the east statue. The x 8–9 lane and both barrier rows stay clear, and Halda can be reached with both juniors undefeated.
- **Relay HQ B1F.** The two-step feed job uses the existing console and floor button. The pressed-button state shows on the floor, a mid-job Continue resets safely, and the job doesn't replay after Halda.
- **Bellmouth and Signal Tower 1F.** The new pointer lines are Claude's edited copy, gated on Badges 4 and 7.

## Claude review: length pass slice 2, Windbreak Mast (2026-12-04)

Personal Sol's final slice 2 build (`8fea5954`, ROM `87de20fb`, report `.local/qa/length/s2-final/REPORT.md`) carries Claude's three Mast layouts, the Windbreak north path, and Sol's events and scripts. From Vic's decision on 2026-12-04, Claude designs every new map. The gallery and deck are Claude's own layouts, replacing Sol's drafts.

Checks on the built layouts:
- `scan-tile-pairs` is clean on all four maps.
- `scan-assemblies` is clean on the yard and Windbreak. It needs a vanilla-layout fallback to run, because the script reads a Route 121 layout from `game/`.
- The collision check against native usage is clean. Its only flags are the four tower-leg cells on the yard row 9, which are solid on purpose (native water base).
- A flood fill reaches every deck floor cell from the lift.
- Sol's native run covered both seam lanes, the gallery barriers with Continue, the lift round trip, and the deck route Ivo → Dara → BRIGID.

- **Windbreak Village** holds at 9. The new path at x 8–9 reads as the village's north exit, with matching path corners at (7,1) and (10,1).
- **Mast Yard.** Mossdeep's lattice towers, rebuilt with a grass base, are the landmark. The fence, the gate road and two Mossdeep sheds frame them: the control shed, with its door to the gallery, and the supply shed, which is locked with a sign. **V 8:** the south lawn is plain, two tall-grass bands and tree clumps. **R 8:** the yard holds one Damp Rock and three crew. Both are held for the final polish pass, along with the ledges the zoning packet suggested.
- **Mast Cable Gallery** (32×20). Three furnished New Mauville rooms are joined by native barrier passages. Room A has a split wall, B has the lab machine, and C has the generator and lift. Four floor buttons let every barrier be reopened from either side, and the state is reset safely on Continue. It holds a hidden Ether and four crew.
- **Mast Deck** (16×12). The Space Center 2F shell has a console bank, windows and the lift door. An upper walkway is divided by a rail from the lower chart floor, and the way down by the lift is held by Ivo. Dara covers the approach, and BRIGID stands at the chart tables. The storm board is on the console and VANE's note is on a chart table.

Still open: Sol's blind second check of these maps, batched with slice 3. All four maps clear 8, so slice 3 is unblocked.

## Claude review: length pass slice 3, Sleetfold, Frostline and the Storm Station (2026-12-04)

Personal Sol wired slice 3 in `18422039` (report `.local/qa/length/s3/REPORT.md`) on Claude's layouts from `e0bdaab4`. Claude's review fixes are in `cac16e6f`, and the reviewed ROM is `7042dccd` (shared engine, built from the working tree with Sol's pending egg change).

Checks:
- Sol's registered `scan-tile-pairs` run flagged 41 cells. Thirty-four were Frostline crag strokes stacked in ways the native maps never use. Claude regenerated the crag under native Sootopolis vertical and horizontal pair rules, gave the east wall above the gap the native end piece, and put the 3F shelf beside the 4F antenna machine. Six advisory flags remain, and all are accepted: Frostline (57,18) matches Cloudstep's corner, the 3F and 4F edge flags match the original 3F, and Sleetfold (15,11)/(16,12) is Route 119's own tree screen beside the Weather Institute. A Station 1F bookshelf move was reverted because it blocked (4,2), which the save lock caught.
- The invisible-wall scan has no findings on any new map. `save_lock.py check` and `validate-content.py` pass on `7042dccd`.
- Sol's native runs cover both old seam edges on FB15 saves, the Sleetfold–Frostline lanes, the sentries, Fly and whiteout, the Frostline met location, the Icehouse circuit with Continue, BRIGID and VANE.
- Claude's own mGBA frames: `.local/qa/claude-length/s3/walk/sheet-*.png`.

- **Sleetfold Village** (40×30, General + Fortree). The landmark is the native Route 119 Weather Institute set against a two-row rock wall, with its sand forecourt opening onto the arrival street. The clinic is the first building, and the Station is visible from the Cloudstep seam. Two sheep folds use Route 117's post fence, and the cairn is a Fortree boulder with a sign. The lane to Frostline rises past the Station's east side to the sentries. **R 8:** there's no pickup in the village. Held for the final pass, for example a hidden item in a fold.
- **Clinic and houses.** The clinic is a byte copy of the standard Meridian clinic, and the shop clerk stands at the right end of the main counter, (9,4). The other Act 3 clinics have a separate Mart counter. Matching them is a final-pass option. The houses are native House1, House2 and Sootopolis House1, per Vic's slice 3 reuse rule.
- **Storm Station 1F and 2F.** Both keep the Weather Institute's shell. 1F gets a three-console storm board, a moved bookshelf and re-placed desks, with four crew whose sight lines cover the lobby corridor and the desk lane. 2F alternates consoles and shelves along the top wall, and BRIGID's alcove is reached only through the pillar gap. **1F R 8:** the story rewards are on 2F, and 1F has none.
- **Frostline Trail** (70×30, General + Sootopolis, snow). The route runs from the meadow up the snowfield stairs, along the lower terrace, over the ridge stairs and across the upper terrace into the Coldrun woods. The optional tarn basin holds a Coldrun-style still pool and a Big Pearl, and the way back is the same stairs. Grass pockets on both ends carry the snow-line table, and there are two side pickups. **V 8:** the plateau's outline is still rectangular, like Cloudstep's. Held for the final pass: a stepped rim or a broken bottom edge.
- **Signal Tower 3F** keeps 9: the only change is the Space Center up-stair at (6–8,0–1). **4F** reuses the tower's machine as the antenna feed, with observation windows and a rail over HUSH TRENCH, chart tables and the bearing desk.

Every new map and category clears 8. Sol's blind second check of the slice 2 and slice 3 maps is still open, as is the full campaign pacing (Task 17).

## Claude review: FB18 Salvage Barge Cabin (2026-12-05)

New 14×9 crew bunk room behind the barge deck cabin's two doors (run note 11). Layout `ab2f8fa2` (Claude), wiring `0af63c24` (Sol), ROM FB18 `5ed38c56`.

- **T 9:** built entirely from S.S. Tidal cabin pieces: wall-mounted bunks with headboard shelves, life ring, desk, table with two chairs, bin, two exit mats. Wall shadows follow vanilla rows.
- **V 8:** reads as a crew room, but the right half below the desk is plain floor apart from the item ball. Final-pass idea: a second bin or crate.
- **W 9:** matches the deck cabin outside. The two mats line up with the two deck doors.
- **N 9:** both doors and all four mat cells round-trip (Sol's mGBA run). Small room, no dead pockets.
- **R 8:** an Ether and the SLUICE crew log, which ties into the canister scenes in the Dry Dock and Hold.
- **C 9 / F 9:** walkable cells match the art; save, repeat Continue and the invalid-coordinate fallback pass.
- **G 9:** Emerald cabin assembly and arrow-warp mats.

Also checked in mGBA on FB18 (`.local/qa/claude-fb18/`): heads draw over the Wrackford crates (salvager at 30,14 and the player) and over the Coldrun pool rim. Fogwatch (21,14) is now the stall corner 0x227, walkable like the west stall and Slateport's.

## Claude review: FB19 Icehouse gauges, Sleetfold counter and cabin props (2026-12-05)

Layouts `f35dba4b` (Claude), wiring `4701c79d` (Business Sol), ROM FB19 `6443ec4c`. Checked from Sol's mGBA frames in `.local/qa/fb19/native/`.

- **Coldrun Icehouse V 8→9, N 8→9:** both gauges are now visible gray instrument stands (0x003, the same as Mina's chart): upstream against the north wall at (9,3), downstream by the exit at (13,17). Mina's directions point at real objects, and both readings work in order. G stays 8 (the General stand on cave ice is a small tileset mix).
- **Sleetfold Clinic:** the clerk now stands behind Coldrun's separate Mart counter at (1,2), like the other Act 3 clinics, and sells across it. Scores unchanged at 9.
- **Salvage Barge Cabin V 8→9:** a second life ring on the wall and a bin in the far corner fill the empty right half.
- **Story:** BRIGID now hands over her storm log, and IONA (or the chart keeper after the shutdown) reads it once at the Crown Landing Chart House, points to HUSH TRENCH and gives a Max Repel. The lines fit the existing lamp-and-stones directions.

## Claude review: Sol's slice 9 blind check and FB20 (2026-12-05)

Business Sol blind-scored the 16 length-pass and FB18–19 maps on FB19 ([report](.local/qa/sol-second-check/slice-9.md)). All ROM layouts match the commits. Both lanes of every new seam pass both ways, every warp round-trips, and the head-clipping scan finds only PC doors. Fifteen maps cleared 8 in every category. The one gap of 2 or more was **Sleetfold Village C 7 / F 7**.

- **Sleetfold (FB20, `b7972750`).** Sol was right. The Weather Institute stamp kept Route 119's plateau elevation 4 on seven walkable cells: (24–25, 11–12), (17–18, 12) and (22, 12). This map's ground is 3, so the forecourt grass stopped the player. All seven are now elevation 3. Their metatiles are covered-layer, so heads still draw correctly. The unreachable strips (2–37, 2) and (24–33, 25) are now blocked. The save lock shows only these 53 cells changed. A flood fill from the west seam reaches every walkable cell. On FB20 the validator, smoke and escape audit pass (0 suspect cells). Sol's native recheck ([report](.local/qa/fb20/REPORT.md)) passed: the forecourt both ways, the Station door, both seams, Continue fallback from saves seeded on the blocked cells, and Vic's save carry-over. **Sol re-scores C 9 / F 9,** which matches the table. FB20 installed as a `RELEASE=1` build (`1366964b`).
- **Held for the final 9 pass (each under a 2-point gap, no map below 8):**
  - Isolated Continue pockets that normal play can't reach: Sleetfold House 1 (8–9, 1), Windbreak's lower rim (4–13, 23), and the Icehouse terrace tops (6–7, 7–8), (6, 9) and (15, 9–10). Block them the same way, with a fallback check.
  - Six trainer sight lines end at scenery (Tamsin, Ailsa, Tove, Astrid, Orla, Asta). All six still start their battle from the last clear tile. Shorten the configured ranges.
  - Polish notes:
    - the Mast Yard sheds read as enterable;
    - Sleetfold's south spur at (19, 25) is empty;
    - Frostline's crag foot at (57, 18–19) and its regular shelf edges need work;
    - the Icehouse's three stands share one metatile.
  - Sol's tree-join and Frostline-corner proposals are dropped, because native references support the current tiles.

## Claude review: FB21 Fogwatch expansion (2026-12-05)

Run note 9 (Vic: "Fogwatch is really small"). Design: `docs/phase7/FOGWATCH_EXPANSION.md`. Claude's layout and interiors are `833a42df`, and Sol's wiring and dialogue are `4f677a84` and `abe1190d`. Reviewed on FB21: RELEASE=1 ROM `d78b6275…`, dev ROM `7ef61db2…`.

- **Layout.**
  - Fogwatch grew from 36×28 to 52×33, east and south only, because the RC1 lock freezes every old walkable cell and both doors (0 violations).
  - Added: two red-roof homes on the road, a paved signal yard with the white beacon (the landmark, visible from the plaza's east edge), the green-roof keepers' house, a boat-shed net loft with a sand yard, the basin opened east with a 3-wide fishing pier, and a south beach.
  - Per Vic's mid-task note, the market court lost its three boulders, its lone tree and the stray flowers.
- **Checks (Claude).**
  - `clipcheck`: no Fogwatch cells.
  - `wallscan`: only the six known cottage-roof `2C1` cells (pre-existing).
  - Reach: every door, the pier tip, the beach, the yard and both hidden items, from both seams.
  - Tile pairs: only the Cinder Quay pier pattern and one old paving pair.
  - Shore corners use `145` (top right) and `13D` (bottom right).
- **Sol's native QA.**
  - Both land seams, both ways.
  - Six door round trips and both mats in every new room.
  - Surf to (38,26) and an Old Rod cast from the pier tip.
  - Both hidden items, the sign, and the gift on first talk, on repeat and with a full Bag.
  - Vic's FB20 save, plus FB20 saves at (18,10) and (20,4), continued on the same cells, then passed native Save and two Continues.
  - Lock, smoke, softlocks and text passed.
- **Interiors.** Native rooms, unchanged: the keepers' house is Slateport's Fan Club, the west home Petalburg House 1, the east home Mossdeep House 1, and the net loft Pacifidlog House 1.
- **Scores.**
  - Fogwatch: V 8, everything else 9. After the declutter, the lawn between the market and the shore (x 7–31, rows 18–20) is wide and plain. Final polish: one deliberate feature there, such as a bench pair or a drying rack line, without bringing clutter back.
  - All four interiors score 9.
- **Not done.** No surf link to Wrackford's harbour, because Wrackford's west edge is a tree wall (a ruling in the plan's ledger). A hooked fishing battle wasn't exercised.

## Claude review: FB22 Wrackford Gym, Renn's Hull (2026-12-05)

Run note 13, the Gym redesign. Design: `docs/phase7/GYM_REDESIGN.md`; anchors: `docs/phase7/GYM_WRACKFORD_ANCHORS.md`. Claude's layouts are `28d9317f` and Sol's wiring is `a0c96c4e`. Reviewed on FB22: RELEASE=1 ROM `11662129…03e5`.

- **Layout.**
  - The hull is 52×60, General + InsideShip: eight compartments on a void, joined by Petalburg-style hatches.
  - Each room is built from native ship pieces and has its own character: crates on grating, bunks, tables and stools, capstans, flooded bays.
  - The arena is the old Wrackford room with its platform, with two return mats in place of the town mat.
- **Sol's native QA.**
  - The winch before and after the dock logs.
  - All 14 hatch prompts, locked and unlocked, plus cancel.
  - Both return lanes of every mat pair.
  - A full Cargo → Galley → Ballast → Renn run with native battles, the Badge and Water Pulse, then back out to town.
  - Two repeat Continues.
  - Starter parity held at turn one in all nine battles.
  - Vic's FB21 save carried over. Old-Gym fixtures at (4,4), (8,9) and (9,8) resume at the gangway.
  - Validator, legality, lock, smoke, text and the 79-state escape audit passed.
- **Claude's checks.**
  - Native frames of the Cargo Hold, Galley, Chain Locker and the arena from Sol's lane saves.
  - The plaques and guide teach the rule, and the hatch prompts name each room.
  - The juniors' tactics match their rooms: Neri absorb, Mara sustain, Dax Scald, Inez traps, Bram heavy hitters.
- **Dialogue.** Claude's edit is in the working tree and goes into the next fix build (FB23):
  - "the GALLEY" in both prompts;
  - the Cargo plaque now reads "The cargo crew trains in fast water.";
  - Mara's lines are warmer and her post-battle line hints at her tactic;
  - Inez's post-battle line hints at her trap tactic.
- **Scores.**
  - Hull: V 8, everything else 9. The rooms read well but are sparse, and each room floats on black void. Final polish: one more prop per room (pipes in the Pump and Engine rooms, a ration shelf in the Galley).
  - Arena: 9 (R doesn't apply).
- **Not done.** End-to-end play of the other seven hatch routes, and campaign pacing with the +1 junior per run (this goes to the EXP pass after the Gyms).

## Claude review: FB23 Copperhold Gym, Halda's Relay Hall (2026-12-05)

Run note 13, the Gym redesign. Anchors: `docs/phase7/GYM_COPPERHOLD_ANCHORS.md`. Claude's layout is `04777d8a` (composer `.local/qa/claude-copperholdgym/compose.py`), and Sol's wiring is `c9245a11`. Reviewed on FB23: RELEASE=1 ROM `6d88dc8d…7bfd`.

- **Layout.** 22×38, Building + MauvilleGym, in native Mauville assemblies:
  - pole fences with 2-wide beams;
  - two centre blocks built as the native wall-around-void;
  - standalone poles in the court and the hall;
  - the platform under the badge emblem;
  - statues at the door.
- **Mechanic.** Every switch flips all red and green beams. The switch that was pressed last can't flip them back. Claude's breadth-first search over position × state × last switch found no trap: the door and Halda are reachable from all 2,014 configurations. Every route fights 4 juniors.
- **Sol's native QA.**
  - Both beam colours in both lanes, and the inactive repeated switch.
  - The Hall 1 → west → east → Hall 1 → Hall 2 recovery.
  - Both alcoves, and the beams off after the Badge.
  - Native battles on the east route (Coil, Tansy, Cato, Leni) and Ada on her own.
  - The Badge, Shock Wave and repeat Continues.
  - Vic's FB22 save carried over. The old (8,9) fixture resumes at the door.
  - Starter parity held. The directed sweep, legality, lock, smoke and text all passed.
- **Dialogue.**
  - Sol's tram-themed lines for Tansy and Cato are good.
  - Claude changed Tansy's post-battle line to hint at Volt Absorb. It goes into the next fix build.
  - The guide's rule line teaches the one-press rule.
- **Scores.** V is 8, everything else 9. The two void blocks read as the native wall construction, but they're large, and the landing row is plain. Final polish: relay consoles (the native `21C`/`21E` panels) set into the block faces.
- **Not done.** Full battle runs of the other three route combinations, and campaign pacing (+4 junior battles per run; this goes to the EXP pass).

## Claude review: FB24 Highmoor Gym, Corwin's Weather Vanes (2026-12-05)

Run note 13, the Gym redesign. Anchors: `docs/phase7/GYM_HIGHMOOR_ANCHORS.md` (revision 2, `97c95345`). Claude's layout is the vane maze `fbfbabc0…` (composer and checker in `.local/qa/claude-highmoorgym/run_m8/`), and Sol's wiring is `29ff8c60`. Reviewed on FB24: RELEASE=1 ROM `ff20a034…a0cd`.

- **Layout.** 24×30, Building + FortreeGym. A braided maze of native Fortree planters, with Fortree floor shadows, the railing, the dais under the emblem and statues at the door. Five native rotating gates stand on the decision points. The first draft had two vanes that never turned (Sol's catch), so revision 2 requires every vane to swing and to matter.
- **Mechanic.** Claude's port of `rotating_gate.c` gives these results:
  - no trapped state;
  - the shortest route is 110 steps with 7 pushes, against 38 with no vanes;
  - removing any vane shortens the route.

  Claude's approach check covers all 72 combinations of where the sight juniors stop after walking up to the player. With each of them, every reachable state can still reach Corwin and the door. Sol's directed audit of the final binaries found 7,160 states, every one able to reach town and Corwin.
- **Juniors.** +0 new, 5 in total. Every run fights 4: Finch, Shear, Kite and Sidra. Eider guards a west dead end and is optional.
- **Native look.** Claude toured the maze with a model-planned walk (`.local/qa/claude-fb24/tour/`). The planters, shadows and vane sprites draw cleanly, and the vanes read clearly against the floor.
- **Sol's native QA.**
  - The teaching vane both ways, all five vanes, and wrong-way recovery.
  - The full route from both mats (109/110 steps).
  - The live junior run at turn-one starter parity.
  - The mast gate, the guide, the statues, the Badge and Aerial Ace.
  - Vic's FB23 save and the old (2,9) fixture carried over. Saves made among the vanes kept their angles.
- **Dialogue.** The guide's vane line is good. Claude added the type tip that the old guide line had ("CORWIN's birds hate Electric, Ice and Rock moves!"). It goes into the next fix build.
- **Scores.** V is 8, everything else 9. The maze is native and readable, but it is uniform: the same planter pillars and floor all the way to the summit court, with no landmark inside the maze. Final polish: one feature in the maze's open centre (for example a native Fortree mat or a planter ring), and fewer single pillars in the west decoy area.
- **Not done.**
  - A live win against Corwin. One live attempt with the post-junior Lv. 41 party lost to his Staraptor; a seeded win covered the Badge.
  - The optional Eider and Nila bouts.
  - Campaign pacing, which goes to the EXP pass.

## Claude review: FB25 Coldrun Gym, Petra's Frozen Intake (2026-12-05)

Run note 13, the Gym redesign. Anchors: `docs/phase7/GYM_COLDRUN_ANCHORS.md` (`46ec2054`, with the Hedda fix in `cf51442b`). Claude's layout is 1F `d38a13b3…` and the cellar `117e9500…` (the native B1F). The composer and solvers are in `.local/qa/claude-coldrungym/`. Sol's wiring is `ae163e26`. Reviewed on FB25: RELEASE=1 ROM `ac273b02…6429`.

- **Layout.** The 1F is the native Sootopolis Gym frame at 17×26, with three ice fields, two floor landings and rocky shores. The cellar is the native B1F, an appended map at (75,175).
- **Mechanic.**
  - Vanilla cracked ice, with stair thresholds 8, 22 and 49. Claude's exact solver gives 1, 6 and 2 solutions; vanilla's top field has 4.
  - The juniors' walk-up is simulated, and every solution fights the four landing juniors.
  - The story gate ices over the entrance stairs until Mina's log is in hand.
- **Sol's native QA.**
  - All three stages cleared, plus a deliberate fall from each, the cellar route out, and the ladder both ways.
  - The gate before and after the log.
  - All seven junior battles and Skye at parity.
  - The ice and stairs restore after battles and on repeat Continue.
  - Vic's FB24 save and the old (10,8) fixture carried over.
  - The directed audit covered 105,016 states, with an escape from all 46 fall cells.
- **Native look.** Clean. The iced and thawed entrance stairs, the cracked ice, the opened stairs and the landings all read clearly, and the cellar is pure native.
- **Dialogue.** Sol's lines are good: the guide's rule and type tip, the intake sign, Tern and Oona, and the cellar lines. No edits.
- **Juniors.** +2 new (Tern and Oona, Lv. 41–42, legal), 7 in total. A clean run fights 4.
- **Scores.** 9 in every category for both maps.
- **Not done.** A live Petra win: two live Lv. 46 Delphox attempts whited out, and a seeded win covered the Badge, Ice Beam and persistence. Campaign pacing goes to the EXP pass.

## Claude review: FB26 Saltbloom Gym, Gemma's Salt Cuts (2026-12-05)

Run note 13, the Gym redesign. Anchors: `docs/phase7/GYM_SALTBLOOM_ANCHORS.md` (`eb84c594`). Claude's layout is `f9015387…` (composer `.local/qa/claude-saltwickgym/compose.py`), and Sol's wiring is `bf5e625c`. Reviewed on FB26: RELEASE=1 ROM `327504c5…7208`. FB26 also carries the Emerald-format Gym signs (`a67899f3`).

- **Layout.** 15×22, Building + RustboroGym. Native Rustboro rock blocks (rim, body and front, rectangles only) with vanilla floor shading, the dais under the emblem and statues at the door. Two S-bend cuts lead to the cross corridor and the last cut.
- **Route.** 28 steps by either cut. Each junior has sight 1 at their cut's only turn, so none of them ever moves. A run fights Ellis or Nava, then Cole.
- **Sol's native QA.**
  - Both cuts, and the juniors holding their posts.
  - Both exits, the Potion, both statue bases and the ledger hints.
  - The (12,6) and dais legacy saves move to the mat. Pending warps, repeat Continue and Vic's FB25 save carry over.
  - The directed audit covered all 153 states.
  - All three starters beat Gemma after healing at the clinic. Their three attempts straight after the juniors lost.
- **Native look.** Clean and native, and it reads like Rustboro.
- **Dialogue.** Claude fixed four lines for the next fix build:
  - Ellis's intro names Aron and Nava's names Probopass; the inherited lines named Gemma's Roggenrola and Binacle (Sol's catch);
  - Cole's "middle lane" became "the cut";
  - the statue sign now uses the Emerald format, which Sol's FB26 missed.
- **Scores.** 9 in every category.
- **Not done.** Campaign pacing, and Share-off.

## Claude review: FB27 Reedbud Gym, Isla's Terraced Marsh (2026-12-05)

Run note 13, the Gym redesign. Anchors: `docs/phase7/GYM_REEDBUD_ANCHORS.md` (`729eda9a`, wording fix `22b88636`). Claude's layout is `ec13efc4…` (composer `.local/qa/claude-reedbudgym/compose.py`), and Sol's wiring is `c4eccda0`. Reviewed on FB27: RELEASE=1 ROM `10107493…0a2c`. The ROM's layout matches the committed `map.bin` byte for byte.

- **Layout.** 20×26, Building + FortreeGym. Native Fortree planters, floor shading, railing, side walls and dais, with Fortree's one-way ledges (`20C`/`20D`). The rotating gates are gone from Reedbud; Highmoor keeps its gates and its teaching vane still turns both ways.
- **Route.** 36 or 38 steps by the west or east middle ramp. All four juniors have sight 1 at their ramps and never move. A run fights Basil, Sorrel or Mallow, then Taiga. The side pockets are optional dead ends with a ball each (Paralyze Heal west, Super Potion east), left by the ramp or a ledge.
- **Sol's native QA.**
  - Both middle ramps, the forced junior orders, and the juniors holding their posts.
  - All 16 ledges, both pockets with each ball taken or left, both exits, both statue Badge states, and the guide.
  - The directed audit found a way to the door from every state, in all four pickup combinations.
  - The old (9,11) save moves to the mat. Pending warps, repeat Continue and Vic's FB26 save carry over.
- **Claude's native tour.** Seven viewpoints from the court down through both pockets, terrace 1 and the hall, ledges included (`.local/qa/claude-fb27/tour/`). The terraces read clearly, and the ledge rails and pocket balls are visible from the ramps.
- **Dialogue.** Basil's lines are fine. The guide's first line said a side ramp drops you down a ledge, but the pockets can also be left by their ramp. It now reads "The side ramps only lead to dead ends!", which ships in the next fix build.
- **Scores.** 9 in every category except V 8. The hall and terrace 1 are wide stretches of bare floor; a planter pair or a shrub accent would help. Held for the final polish pass.
- **Not done.** Campaign pacing and Share-off. In Sol's controlled Isla bouts, Braixen at 18 won, while Grotle at 19 and Frogadier at 18 lost. Balance is Vic's call.

## Neon's blind second check: FB20–FB27 maps (2026-12-05)

Neon blind-scored 14 maps ([report](.local/qa/neon-second-check/fb26.md)). Thirteen were on FB26 revised `c3ac5619`, and the Reedbud Gym was on FB27 `10107493`. Neon locked its rows before reading this file. Every map cleared 8 in every category, and no category differs from Claude's by 2 or more. Reedbud matches exactly.

- **Passed in mGBA:**
  - the Sleetfold forecourt fix and both slice-9 strips;
  - every Fogwatch and Gym door;
  - Wrackford's 14 hatches;
  - Highmoor's vane maze, with 0 traps in 7,160 states and all 72 walk-up combinations;
  - Coldrun's three ice stages, falls and intake gate;
  - Copperhold's beams, with 0 traps in 2,014 states;
  - Saltbloom's cuts.
- **P2, held for the final pass** with the slice-9 pockets: Fogwatch West Home (8–9, 1) is a Continue pocket behind the potted plants, the same pattern as Sleetfold House 1.
- **P3, queued for Sol with FB29:**
  - Highmoor Gym's statues (8,28)/(15,28) reuse the town sign script and never show CERTIFIED TRAINER;
  - Wrackford Arena's statues (5,14)/(12,14) have no sign events.
- **P3, Claude, final pass:** the Coldrun Gym intake signs (7,21)/(9,21) sit on plain wall-rail tiles with no visible plaque.
- **P4, final pass:**
  - Fogwatch's pier corner (34,25);
  - the portraits in Fogwatch Keepers;
  - the Net Loft's interior fit;
  - the Wrackford capstan's backing tile (23,51);
  - the joins where Saltbloom Gym's blocks touch, and its right wall end at (14,20).

## Claude re-review: FB30 Bellmouth Gym re-tile (2026-12-05)

Reviewed on FB30, RELEASE=1 ROM `68a62bd0…`, source `0b27378d`. The built layout is `5f98b2de…`. Collision (504 cells) and all 114 walkable elevations are unchanged.

- **Tiles.** Sol's full-light post-Badge frames (`.local/qa/fb30/bellmouth-full-light.png`) cover the court, north passage, both nooks, west turn, crossing, east branch and entrance. Every water face has its rim, and the rock fill is plain with no floating strips. The dead-end caps below Nico and at the east end are gone. The corners at (2,18), (2,22) and (3,22) join cleanly.
  - The scanner has 5 hits, all deliberate: back-to-back side rims where two walls meet, and one face end. They read cleanly, but they aren't vanilla pairings, so T is 8 until Neon's re-check.
- **Continue.** Sol reproduced the reset on FB29 at (4,25), (7,9), (2,18) and (6,5), in the dark and after the Badge. On FB30, all eight old fixtures and eight fresh saves resume in place. Repeat Continue, pending slots and the legacy fallback pass.
- **Also in FB30:**
  - the 8 approved EXP cuts are now townspeople. Sol checked each from a beaten save and an unbeaten approach;
  - Kjell's new line, "The pines catch the wind. Stand still and you can hear the snow fall.", kept as drafted;
  - Orrin's win line.
- **Scores:** T 8, the rest 9. Neon re-checks Bellmouth on FB30.
- **Neon's blind re-check on FB30** ([report](.local/qa/neon-second-check/fb30.md)) passed at 9 across.
  - Every FB29 tile item is fixed in lit frames, and the 5 scanner hits read cleanly in-game.
  - Save and Continue on elevation-1 floor resumes in place, in the dark and after the Badge.
  - The 8 converted townspeople pass: none battles or blocks a path.
  - Its in-game evidence clears the scanner caveat, so **T is raised to 9**.
  - P4s for the final pass: a 2 px step gap at (5,6) below Orrin's platform, and a flush rim start at (11,10).

## Neon's blind second check: FB29 Cinder and Bellmouth Gyms (2026-12-05)

Neon blind-scored three maps on FB29 `dfc6ad9a` ([report](.local/qa/neon-second-check/fb29.md)) and locked its rows before reading this file. Both re-checks of its FB26 P3s pass: the Highmoor and Wrackford Arena statues show CERTIFIED TRAINER after their Badges.

- **Cinder Gym 1F and B1F: pass,** 9 across (B1F has no N). No category differs from Claude's by 2. Neon walked all 9 hole and vent pairs both ways, both item rooms, the court ledges, all three buried juniors, Continue on both floors and the old (8,10) save. It found 0 traps in 561 states.
- **Bellmouth Gym: fails the gate,** at T 6, V 7, F 7, G 7, against Claude's 9s. Neon is right on both P2s, and its scores stand until the fix passes review.
  - **P2, tiles.** Neon found 43 scanner hits, confirmed in lit mGBA frames. Grey rim strips floated inside the rock fill, and rims were missing above several water faces, for example (2,7), (5–6,7), (2,10), (11,13) and (10–11,16). Below Nico (8,13) and at the east dead end (14,19) there were floating caps.
    - **Cause.** Dewford's art is offset by half a tile, and `dewkit.py` copied vanilla words by neighbourhood, so vanilla's hand-drawn lines leaked into new contexts. Claude scored it from the dark frames and a full render without zooming. That was a miss.
  - **P2, Continue.** 56 of the floor cells carry Dewford's elevation 1, and the Continue safety check (`SetContinueGameDestination`) treats elevation 1 on dry floor as the surf level. Saving on those cells sends the player back to the mat on Continue. That isn't a softlock, but it is wrong. The validator already allows dry elevation-1 floor on the Dewford tileset.
- **Fix (Claude, layout `5f98b2de…`).**
  - Re-tiled with `dewkit2.py` (in `.local/qa/claude-bellmouthgym/`). Cells are tri-state, so the map frame matches vanilla's. Rock with no floor in its 3×4 window becomes plain fill, and there is no whole-cell copying.
  - On vanilla Dewford, the tiler reproduces every word outside the leader-room corner.
  - Two explicit rules from the tile sheet: rock with floor below is a face (`224`, `226`/`225` at ends open to floor), and rock above a face is a rim row (`21C`, `21E`/`21D`).
  - The corner cells (2,18), (2,22), (3,18), (3,22) use vanilla's words for the same shapes, and the stray post at (6,6) became fill.
  - Scanner: 43 hits → 5. Those 5 are back-to-back side rims and one face end. All of them render cleanly.
  - Collision and floor elevation are byte-for-byte unchanged. The script asserts both.
- **Fix (Sol).** The Continue check should accept elevation 1 on non-water floor on the DewfordGym tileset, the same rule the validator already uses.
- **Re-score** after the fix build, from lit in-game frames at every corridor turn. Neon then re-checks Bellmouth.

## Claude review: FB28 Cinder Gym, Tilda's Ash Pits (2026-12-05)

Run note 13, the Gym redesign. Anchors: `docs/phase7/GYM_CINDER_ANCHORS.md` (`392948c5`). Claude's layouts are 1F `67770216…` and B1F `bb413742…` (composer `.local/qa/claude-cindergym/compose.py`), and Sol's wiring is `00fcb3e0`. Reviewed on FB28: RELEASE=1 ROM `113f00be…0272`. Both layouts match the committed bytes.

- **Layout.** Both floors are 20×23, Building + LavaridgeGym, every tile native to Lavaridge:
  - 1F: brick bands and columns, Flannery's dais, statues and court ledges;
  - B1F: pink flues.
- **Mechanic.** Vanilla Lavaridge holes and vents with 9 warp pairs. Sol scoped out Lavaridge's one-tile east hop after a vent launch for this map only, because it would put the player inside a wall at both C pairs. The launch, ash puff and fall are unchanged. It is recorded as an intentional difference in `docs/EMERALD_DIFFERENCES.md`, and vanilla Lavaridge still hops.
- **Sol's native QA.**
  - All 18 hole and vent directions.
  - Both branches, in 48 inputs each.
  - All three buried juniors popping out.
  - The court ledge, both item rooms, the signs, and the manifest gate before and after.
  - The fixtures at (8,10) and (9,3) recover to the mat. B1F Continues reset to the mat. Vic's FB27 save carries over.
  - The directed escape covered 561–563 nodes in all four item states.
- **Native look.** It reads as Lavaridge. The hall lane shows Tilda behind the ledge, a clear landmark, and the buried juniors' ash puffs read well.
- **Dialogue.** Clay's lines named Growlithe and Torkoal, but his party is Salandit and Charmeleon (Sol's catch). His intro and after-battle tip are rewritten, and ship in the next fix build. Asha's and Dune's lines are fine.
- **Scores.** 1F is 9 in every category. B1F is 9 except V 8: the centre flue room (x 6–13, rows 13–22) is large and plain, with only two vents. Held for the final polish pass.
- **Not done.** Campaign pacing and Share-off. In Sol's runs, Frogadier at 24 beat Tilda by both branches, while Braixen at 21 and Grotle at 22 lost replays before the Gym. Balance is Vic's call.

## Claude review: FB29 Bellmouth Gym, Orrin's Fog Wharf (2026-12-05)

Run note 13, the Gym redesign, now complete for all eight Gyms. Anchors: `docs/phase7/GYM_BELLMOUTH_ANCHORS.md` (`540b942c`; layout refresh `a19c53b1`). Claude's layout is `448872cc…` (composer `.local/qa/claude-bellmouthgym/compose.py`, native tiler `dewkit.py`), and Sol's wiring is `2286559c`. Reviewed on FB29: RELEASE=1 ROM `dfc6ad9a…f9a`. The layout matches the committed bytes.

- **Layout.** 18×28, Building + DewfordGym. Every tile is the tile vanilla Dewford Gym uses for the same neighbourhood, with the closest match at 11 corridor turns. Orrin's platform and the entrance with its statues are vanilla pieces at their vanilla cells. The corridor maze is original.
- **Mechanic.** Vanilla Dewford darkness. The light widens as each of the five juniors is beaten, and the room is fully lit after the Badge. Sol verified all 32 defeat combinations, and Save and Continue at every light level.
- **Sol's native QA.**
  - All five walk-ups with the light animation.
  - Both optional fights after the Badge.
  - The three item detours, the guide states and both door slots.
  - The old fixtures at (7,13) and (4,4) move to the mat. Vic's FB28 save carries over.
  - The directed escape covered 408–420 states across eight pickup combinations.
- **Also in FB29:**
  - Highmoor Gym's statues now show CERTIFIED TRAINER after Badge 7, read from the side because the cells below them are solid;
  - the Wrackford Arena statues now have sign events.

  These were Neon's two P3s.
- **Native look.** In the dark only a small circle shows, so the maze reads through its corridors and water faces. At full light it is a clean Dewford maze. The joins at the 11 closest-match turns read cleanly in-game.
- **Dialogue.** The new juniors' lines are fine. Orrin's win line still said "the whole hall ringing", from the bell puzzle, and now reads "Fog to the rafters, and you still found your way to me." It ships in the next fix build.
- **Scores.** 9 in every category.
- **Balance, for Vic.** In Sol's runs, Frogadier at 28 lost to Orrin after winning all five junior battles, and Braixen 25, Grotle 27 and Frogadier 27 lost shorter replays. A Lv. 39 party won. Nothing was changed.

## Claude review: FB56 Victory Road Depths (2026-12-07)

A new third cave floor between Victory Road 1F and Headland Ledge (Vic approved draft v4 on 12-07). 46x36, built from the same General + Cave kit as 1F and Upper. Map ID 177 and layout 945 are appended at the end of their tables. The 1F cave mouth and Headland Ledge's lower door now lead into the Depths. Both directions were checked in mGBA from Vic's save with the route flags set.

| T | V | W | N | R | C | F | G |
| -: | -: | -: | -: | -: | -: | -: | -: |
| 8 | 9 | 9 | 8 | 9 | 9 | 9 | 9 |

- **Landmark:** the spring and three-wide waterfall into the lake (Emerald B2F's falls and foam pieces) can be seen from the west passage and the south shore. The bridge crosses a real canyon with both ends on rock.
- **Route:** the hall, the west lane, the south shore (the ELIN & TAL double holds it), the east column, the stairs, the shelf, the bridge and the exit. The validator checks it in both directions and checks that the pair blocks the shore together.
- **Rewards:** a Full Restore in the west high room, a Max Elixir in the hall alcove, a Max Ether in the channel under the bridge, and two Surf pockets beside the falls (a Rare Candy, and a hidden Max Revive). Each one returns the way it came.
- **Evidence:** the tile-pair scan has 0 suspects, after one fix: the row-27 wall ended in a thin lip at x 40-41, and now its face runs to an end cap against the east wall. Both cells were already solid. The invisible-wall scan has no candidates. The 0x359 crystals beside the falls are not used in vanilla, but 1F uses them the same way. Frames are in `.local/qa/claude-fb56/frames/`.
- **T 8:** the long open floor in the hall and the east column is plain. A polish idea for the final pass is more floor variety and one more rock group in the east column.
- **N 8:** the west passage and the west bank are optional and come back to the shore, but a first-time player may walk them before finding the shore lane.
- **Continue:** the bridge is elevation 15 like 1F's. A save on top of the bridge resumes on the shelf at x 30 or 34, and a save under it resumes in the channel at (x, 6). The route guard sends a Depths save back to Crown Landing until the trench clearance and the transmitter shutdown are done.
- **Owed:** Neon's blind second check (Vic's 12-03 rule), when Neon is back.


## Claude review: FB57 Sleetfold back wall and the lone-tree tips (2026-12-07)

Vic's notes 49 and 50.

- **Sleetfold back wall (note 49):** the band behind the Storm Station was rock fill (0x07C over 0x0A9) under a grass strip, with no top and no base, and a one-cell grass notch at x 26. It is now a native General mountain, built the way Route 103's north wall is: a rounded top (0x068, 0x069, 0x06A) on row 2, plateau (0x071), face (0x07C) and base (0x091). The face steps up once over x 4-14 with the native corner pieces (0x074, 0x07D, 0x089, 0x07B). The x 26 notch is closed. That is the only collision change, a dead-end cell with no events. Scores unchanged (T 9 holds).
- **Tips (note 50):** the tip tools now treat the lone-tree crowns 0x1D6 and 0x1D7 like the forest crowns, so lone trees under paths, sand, cliff edges and fences get their tip. About 150 cells across 23 maps, including Frostline (36-37, 19). Walkability is unchanged everywhere except Sleetfold (26, 5). New tiles went into blank, unused sheet slots, and every new metatile is in use. All the changed cells were checked on the review sheets.
- **Owed:** Neon's blind check of both, when Neon is back.

## Claude review: FB58 objects for the alternate forms and Megas (2026-12-07)

No layout changed. New objects only, placed on open floor and checked in mGBA frames:

- **Gull's Rest Heights:** florist (14,19) above the west planter, sky-watcher (46,19) above the east planter, hiker (4,36) on the south walk; Mega Stone balls at (3,17) and (54,17) in the corners by the cliff wall. Each NPC can be reached from the open tile above or beside it.
- **Gull's Rest Harbor:** islander (33,31) by the Pokémon Center corner. **Clinic:** stone collector (1,2) at the west end of the counter.
- **Item balls:** the three Regi chambers (12,21), Salvage Rig (24,13) and (13,10), Barge Hold (19,3), Newmoon Islet (20,10) and (6,20), Farwater Shoals (10,31) and (25,21).
- Scores unchanged. **Owed:** Neon's blind check of the Heights placements, when Neon is back.

## Claude review: FB59 Orb balls and Neon's FB59 commit (2026-12-07)

- **Quarry Deep and Trench Hollow:** one item ball each at (10,12), beside the encounter trigger at (9,12), hidden until Groudon or Kyogre is caught. No layout change. Scores unchanged.
- **Neon's commit b09d6393** (finished FB59 while Claude was paused): reviewed and accepted. Larch's stone grants check space per stone, the Orbs gate on the catch flags, and the guide and availability changes match Sol's FB58 findings.

## Claude review: FB62 Icehouse intake gauges, run note 52 (2026-12-07)

- **Change.** The Upstream gauge (9,3) and the Downstream gauge (13,17) were General sign posts (0x003). Each is now a dial gauge on a pipe: a white dial with a needle and a red zone, fed by a pipe down the north wall face (9,2) or out of the ice ridge (13,16). The safety chart (6,15) stays a sign.
- **Tiles.** Ten new tiles appended to the Cave sheet (secondary 0x1B0 onward, after the lava animation slots) in General palette 1, plus three appended metatiles: 0x39E gauge on ice floor (covered layer, so sprites draw in front), 0x39F pipe on the wall face, 0x3A0 pipe on the ledge (jump-south behavior kept). Existing Cave metatiles are untouched. Composer: `.local/qa/claude-note52/gauge.py`.
- **Checks.** Collision bits, bg events and scripts unchanged. Validate (178 maps), save lock, smoke and animzones pass. In mGBA (ROM `00e50064`) both gauges draw, the player stands in front of them, and both still read UPSTREAM / DOWNSTREAM GAUGE (`.local/qa/claude-fb62/frames/sheet.png`).
- **Score.** Coldrun Icehouse stays at 9. The gauges now read as machinery, which fixes Vic's note.

## Claude review: Cloudbreak Summit, Rayquaza's map (2026-12-07)

Vic asked for Rayquaza to get its own map (option A, [design](docs/superpowers/specs/2026-12-07-rayquaza-summit-design.md)). This is a new 23x22 map, 178, with layout 946 appended. It uses a new secondary tileset, `gTileset_MeridianSummit`, because Pacifidlog has all 504 of its tiles in use. The new tileset keeps Pacifidlog's palettes and the Sky Pillar floor, rubble and step pieces, and adds drawn clouds (General palette 1 on the native sky), broken pillars, a carved circle and a tablet (Sky Pillar palette 6). The composer is `.local/qa/claude-rayquaza/summit.py`. On Headland Ledge, the nook where Rayquaza used to lie now has Sky Pillar steps and a stair through the rubble (0x29D, then 0x244 with MB_NON_ANIMATED_DOOR at (6, 4)). That stair is the new warp 2.

| T | V | W | N | R | C | F | G |
| -: | -: | -: | -: | -: | -: | -: | -: |
| 8 | 9 | 9 | 9 | 9 | 9 | 9 | 8 |

- **Landmark:** Rayquaza is coiled on a carved storm-dial circle with gold studs at the four winds. A ring of broken pillars and open sky with clouds surround it. The walkway runs straight from the stair to the circle.
- **Scene:** a 15-cell step band on row 11, gated on VAR_TEMP_1, clears the weather, shakes the camera and plays the cry, then a line of text leads into the battle. The level is 65 before the Hall of Fame and 70 after. ON_TRANSITION hides Rayquaza and sets VAR_TEMP_1 once it has been tried or caught, so the scene never fires on an empty circle. No new flags: it reuses ARRIVAL_SEEN, TRIED, CAUGHT and the hide flag. Headland Ledge now always hides its old object.
- **mGBA** (`.local/qa/claude-rayquaza/runA`, `runB`, from Vic's FB64 save with the route flags set):
  - nook to summit and back;
  - Continue before the scene;
  - scene, battle at Lv. 65, then run: Rayquaza flies off and the text shows;
  - Continue after the battle and walk;
  - return visit: no scene and an empty circle;
  - post-Hall of Fame retry: Lv. 70.
- **Not played:** the catch path, which is the same ON_RESUME code moved from Headland Ledge, and the daytime overcast-to-sunny look (every capture ran at night).
- **Evidence:** the tile-pair scan finds 0 suspects on the summit; its tiles are new, so the scanner has no native neighbours to compare them with. On Headland Ledge the only new pairings are the stair next to rubble and sky; the other hits there were already present. Walkcheck: only (6, 4) changes, from blocked to walkable. Reach from the stair is 191 cells with no sky cell reachable, and the validator checks both warps and reaching the circle.
- **T 8:** the rim is one boulder piece all the way round. For the final pass, add a second rim variant and a toppled pillar.
- **G 8:** the clouds, pillars and circle are new art in native palettes, not native pieces.
- **Map section:** the summit reuses MAPSEC_MERIDIAN_HEADLAND_LEDGE with no name popup, and the tablet names it. A new map section would be value 253, which is METLOC_SPECIAL_EGG, so a caught Rayquaza would show the Egg met location.
- **Owed:** Neon's blind second check (Vic's 12-03 rule), if Vic okays it.

## Claude review: Crown Landing late market, three floors (2026-12-07)

Vic note 60: from outside it's the tall department store, but inside there was one room with every clerk at one counter. Vic picked option A and added vitamins and Mints. Two new 18x8 maps (179 and 180, layouts 947 and 948) were appended. They're built from native Lilycove department store pieces with the elevator walled over (`.local/qa/claude-market/compose.py`). 1F gets the native up-stair at (16,1), which is warp 2.

| Floor | What's there |
| --- | --- |
| 1F | Everyday goods (Clerk), Loto-ID at the counter (CLERK2 object, same ID), a floor guide by the stairs (TM_CLERK object, same ID), the shopper and the girl |
| 2F | Battle goods (X items, evolution items, PP Up) and vitamins (HP Up to Carbos, ₽10,000), a top counter between two shelves, and stairs down (16,1) and up (13,1) |
| 3F | TMs and all 21 Mints (₽20,000) at the U counter, and stairs down (13,1) |

- **mGBA** (`.local/qa/claude-fb67/run`, Vic's save): 1F to 2F to 3F and back by the stairs, and the vitamin and Mint shops open their Buy menus. Continue on Vic's newest save (Crown Landing), then save and Continue again (`carry`).
- **Checks:** validator (181 maps, every counter reachable), save lock refreshed (two 1F object scripts changed, IDs unchanged), smoke 14/14, text, and guide sweeps with 0 problems.

## Claude review: story stakes staged tiles, Copperhold and Storm Station 1F (2026-12-08)

This review covers the `story-stakes` branch only. The layouts are unchanged. Both maps swap staged metatiles at runtime with `setmetatile`, so the review scores the staged states.

**Copperhold City, 9 in every category (unchanged).**
- **Blackout:** the house windows swap to dark glass (0x3C9 to 0x3CB) until the tram feed is restored.
- **Restoration cutaway:** the windows switch to the glow set (0x3CC to 0x3CE). The glow set uses palette 12, which is light-blended, so at night the windows glow warm against the dark tint. In daytime they match the ordinary windows.
- The roofs, walls and frames keep their native colors in all four states: day, night, blackout and restored.
- **Evidence** is in `.local/qa/sol-copperhold-glow/final/`:
  - blackout day and night;
  - restoration, day and night;
  - Fly return and whiteout;
  - repeat Continue.
- No staged tile leaks after a reload.

**Storm Station 1F, unchanged at T9 V9 W9 N9 R8 C9 F9 G9.**
- The two monitors on the back counter swap from idle grey to red (0x29E/0x29F) for scene 7.
- They stay red when you come back in, and after a Continue.
- The red reads clearly at a glance, and it sits inside the native monitor frame, with no seams against the counter or the desk.
- R stays 8 for the reason in the length-pass review. The story tiles don't touch rewards.
- **Evidence** is in `.local/qa/sol-story-words/plans/scene7/`: board idle, board flashing, and red on re-entry and after a Continue.

Both maps clear the 8 gate. Plan Task 9 Step 4 is done.

## Claude review: final polish, batch 1, Gyms and Fogwatch (2026-12-08)

Vic asked for the final map polish (every 8 to 9). Batch 1 closes the V 8s that had a named fix. Every change uses a native assembly found in an Emerald layout. Reviewed on RELEASE=1 ROM `b12be033…` (`.local/qa/claude-polish/b1/`).

- **Wrackford Gym (V 8 → 9).** Every room now has the SS Tidal shading: `21D` under the back wall and down the left wall on the grey floors, and `23A`/`23B`/`23D` on the orange floors, as SS Tidal's lower deck and cabins use them. Left-wall runs shorter than 3 cells are left plain. The Pump Room crates get their native `2E7` shadow, and two drums (`27F`) frame the bridge mouth. The Engine Room gets two drums at the pool corners. The Galley and Crew Cabins each get one lifebuoy on the back wall (`276` over `27E`, SS Tidal's cabin assembly). No warp, junior or door cell moved. The bridge mouths stay two wide.
- **Copperhold Gym (V 8 → 9).** Two Mauville consoles stand on the landing below the north block, at x 8 and x 13: `216` over `21E`, with the native `209`/`24F`/`203` shading. Only (8,16) and (13,16) are newly blocked, and the corridor stays 4 wide between them. The lower landing is untouched, because the HallTwo trigger sits at (13,30).
- **Highmoor Gym (V 8 → 9).** The centre column at x 10 is now Fortree's narrow shrub strip (`232`, `233`, `233`, `23B`), and the two west posts at (2,16) and (6,16) are Fortree's small shrubs (`238`, with the `230` shade top). Collision is identical cell for cell, so the vane solutions and sight lines are unchanged.
- **Reedbud Gym (V 8 → 9).** There's a small-shrub pair on terrace 1 at (8,19) and (11,19), and one in each hall corner at (3,23) and (16,23), each with Fortree's `207`/`201`/`206` shade. Four cells are newly blocked, and none is on a route, a junior or the item balls.
- **Copperhold Move Tutor House (V 8 → 9).** A framed window (`207` over `20F`) sits on the back wall at x 7, the pair native houses use on this wall.
- **Fogwatch Village (V 8 → 9).** Slateport's rowboat (`220`–`222` over `228`–`22A`) sits on the lawn by the shore at x 22–24, rows 19–20. That's the one feature the FB21 review asked for, and it brings back no clutter.
- **Checks.** `save_lock.py write` refreshed the walkability rows for these maps. The other entries it added (story flags, kickoff flag, story-stakes IDs) are additions from FB73–FB79. `check` passes. `validate-content.py` passes 181 maps with only the old advisories.
- **mGBA.** Fourteen captures cover all eight Wrackford rooms, the Copperhold landing, the Reedbud hall and terrace, the Tutor House and the Fogwatch shore. Continue in Highmoor and Reedbud returns the player to the Gym entrance, so the Highmoor maze art was checked on the layout render. Its collision didn't change.
- **Still 8 in this group:** Cinder Gym B1F V. The Lavaridge set's only props are the warp vents and the low walls, and the walls would seal pockets. It's held for a later idea.

## Claude review: final polish, batch 2, Act 3 outdoors and rewards (2026-12-08)

Batch 2 of the final polish. Reviewed on RELEASE=1 ROM `53ea5a5f…` (`.local/qa/claude-polish/b2/`). Every rim and ledge piece is a native pairing found in Emerald's own layouts.

- **Windbreak Mast Yard (V and R 8 → 9).** The south lawn is now a lower terrace. Two General ledge runs (`0D5`, `087` ×3, `0D6`) cross it at row 17, at x 8–12 and x 17–21, so the yard reads as a step above the lawn. The road stays open at x 13–15. Joss and Neve face along row 16, so their sight lines don't touch the ledges. A hidden Smooth Rock at (2,19) in the west pocket joins the Damp Rock as a weather-rock pair.
- **Cloudstep Path (V 8 → 9).** The east mesa is no longer a box. The upper crag now steps down into the terrace's north-west corner (x 60–64, rows 4–7). The new rim uses `2D3`/`2E1` and Sootopolis's own inner corner `2E2` at (64,7), and the crag fill was solved against native pairs. Twelve terrace cells are now crag. Siv, Yara, Maeve, Leif, Sonja, the cairn and both stairs are all still reachable. Yara's up-and-down walk now stops at row 8.
- **Frostline Trail (V 8 → 9).** The bottom rim bulges one row into the meadow at x 38–46, stepping down with `2D4` over `2E0` and back up with `2D3` over `2E2`, the way Sootopolis steps its rims. Signe (29–30, 20), Nils and the stairs are untouched. The only non-native pairs are rock against grass, which native Sootopolis maps never have.
- **Moor Road (V, N and G 8 → 9).** The blind pass gave N 8 and G 8 for the rock grid and the square fenced pond, and both were replaced in job B. The last V note was busy grass. Single flowers were thinned, and tall-grass spurs, holes and fragments under 6 cells were merged in the central moor (26 cells). The road, the seams, the events and every sight line are unchanged.
- **Coldrun Pass tunnel (V and G 8 → 9).** After job B's stepped walls, alcoves and spur, the last thing that didn't read as native was the boulder count. Four lone boulders were removed, at (5,6), (16,9), (20,11) and (3,11). Those cells are now open, and none is in a trainer's sight line.
- **Sleetfold Village, Storm Station 1F and Salvage Barge Cabin (R 8 → 9).** Each has a hidden item: a Moomoo Milk in the west sheep fold (12,23), a Cell Battery in the station's lower corridor (18,11), and a Pearl String in the cabin's bin (12,8). The four new hidden-item flags are `0x9E2`–`0x9E5` in the story flag bank. They're additions only, and the save lock lists them. The bin pickup was verified in mGBA: the Pearl String message shows, and flag `0x9E5` is set.
- **Checks.** `save_lock.py` was refreshed: the four flags plus walkability rows for Cloudstep, Frostline and the tunnel. The validator passes 181 maps. mGBA captures cover the Mast Yard, Cloudstep, Frostline, Moor Road, the tunnel, Sleetfold's fold and the Station corridor.
- **Still 8 here:** Coldrun Pass V. The lower slab's straight south face uses the custom grass-tuft face tiles, and there's no native step pair for them. It's held.

## Claude review: final polish, batch 3, Victory Road Depths and the held 8s (2026-12-08)

Reviewed on RELEASE=1 ROM `4a8a0ae5…` (FB80, `.local/qa/claude-fb80/`).

- **Victory Road Depths (T 8 → 9).** There are three new rock groups on the plain floors: at (34,19) and (35,18) in the east column, at (29,24) and (30,25) in the south band, and at (12,26) in the west hall. The blocked ones are (34,19) and (29,24), and none is on a trainer's sight line or a route. Native Victory Road keeps its lower floor plain and gets its floor variety from raised `211` tiers, so rock groups were the faithful fix here. N stays 8: the optional west loop is by design.
- **Held at 8, each with a reason:**
  - **Victory Road 1F N.** The fix is a pointer sign at the gallery foot, but native caves have no signposts, so it would cost G. Vic's call.
  - **Cloudbreak Summit T and G.** The summit set's two rim pieces (`204`, `205`) read the same at camera scale, so a real second rim variant and a fallen pillar need new tile art. G is new art by design.
  - **Coldrun Pass V.** There's no native step pair for the grass-tuft face tiles (batch 2).
  - **Cinder Gym B1F V.** The Lavaridge set has no free-standing prop that isn't a warp vent (batch 1).
  - **Victory Strait N and G, Route 16 Ferry Run G, Route 17 Farwater T and G.** These need the side-by-side check against native sea-route sheets that the earlier reviews named. That's next.
  - **Salvage rig T and W.** The square silhouette needs native inward rail corners.
  - ~~**Gull's Rest Rematch Hall N, Coldrun Icehouse G and the Sluice field office G.**~~ Walked fresh and raised to 9 on 2026-12-09 (see the next review).
  - **Headland Ledge G and Victory Road Upper G.** These are the sky-edge joins and the dais crystals, which have no native counterpart.
  - **Accepted by Vic as native-fidelity 8s (2026-12-03):** Drowned Gauge B1F and B2F, the Regi chambers, the League chambers, and the Clay Ridges Gate and Rest Hut.

## Claude review: final polish, sea routes against native sheets (2026-12-08)

This is the side-by-side check the piece 20 reviews held for. Victory Strait, Ferry Run and Farwater were rendered next to Routes 108, 124, 129 and 132 (`.local/qa/claude-polish/sea_native.png`, `sea_ours.png`), and `scan-tile-pairs.py` was run on all three.

- **Route 17 Farwater Shoals (T and G 8 → 9).** The strict scan's only finding was a deep-water edge column (`1B7` over `19C 19B`) that ran one or two rows below the deep body's bottom edge, at (6,8–11) and (6,26–27). Emerald never ends deep water in a one-cell stub. Both bodies now end on their own bottom row with the native corner (`19C` then `1AE`), and the stub cells are shallows. The strict scan is now 0. The sandbars in their shallows match Route 129's and 132's layout. The save lock was refreshed: the four former deep cells are now walkable shallows at elevation 3.
- **Route 16 Ferry Run (G 8 → 9).** The scan is clean. The rocky islets with stepped cliff skirts and the sea rocks off them read like Routes 108 and 124's outcrops, and the island coast uses the same General cliff faces. No change was needed.
- **Victory Strait (N and G 8 → 9).** The scan was clean, but the side-by-side showed a gap. Native open-sea routes break up their central water with diagonal chains of 2×2 rocks, and these also steer the player. The Strait's centre had only scattered single groups. It now has a Route 124-style chain of four, alternating small peaks (`175 176` over `17D 17E`) and whitecaps (`150 151` over `158 159`), at (25,33), (27,35), (29,37) and (31,39). It runs from the north reach toward the island's approach. Surf reachability from the north seam lost only the 16 rock cells. The beach, the Victory Road mouth, all three items and all four trainers are still reachable, and the swimmer's sight row 42 is clear. The strict scan stays 0. mGBA from (24,31) and (30,41): `.local/qa/claude-polish/b5/sheet.png`.
- **Checks** on RELEASE=1 `d8d4c5da…`: lock refreshed (Strait rock cells, Farwater elevations), validator passes. Farwater is postgame-gated (chapter 4+), and Vic's save is short of that, so its check is the layout render plus the scan. Not installed yet. It ships with the next build.

## Claude review: final polish, Victory Road 1F sign and Cloudbreak Summit art (2026-12-08)

Vic approved both held items. Reviewed on RELEASE=1 ROM `531f1d9e…` (FB81, `.local/qa/claude-fb81/`).

- **Victory Road 1F (N 8 → 9).** A signpost now stands at the gallery foot, at (15, 32), tucked into the wall corner beside the entrance corridor from the Strait. It reads: "VICTORY ROAD / Follow this hall east. Climb the stairs and cross the bridge to go deeper." That matches the route: east along the hall, up the stairs at (33, 24) and west over the bridge to the Depths mouth at (16, 3).
  - General's signpost `01B` sits on a grass base, which showed as a green patch in the cave. The Cave set now has one appended metatile, `3A1`: the Cave floor `201` under the General signpost's top layer. It is appended at the end, so no other cave map changes.
  - **G stays 9.** Native caves have no signposts, but this is the native signpost art on the native floor, the pair scan finds 0, and Vic chose the sign over the strict cave rule.
  - The bg event and the sign script are new in Sol's files (`map.json`, `scripts.pory`); no flags or IDs were added.
- **Cloudbreak Summit (T 8 → 9).** There is new art in `gTileset_MeridianSummit` (tiles 0x29B–0x2A6, metatiles `235`–`238`):
  - a second rim boulder, `235` (with the `204` top-row base as `236`): one large rock, a back rock and a pebble, lit from the top left like the first boulder and in its palette. It is mixed into the rim at 11 spots with uneven spacing;
  - a toppled pillar, `237 238`, lying beside the broken stump at (5, 9), with its snapped end toward the stump and its capital away from it. It replaces the lone boulder at (6, 9) and blocks (7, 9).
  - **G stays 8:** the summit is new art by design.
- **Checks.**
  - Walkcheck: only (7, 9) on the summit and (15, 32) in Victory Road 1F become blocked, and neither is on a route, a trigger row or a sight line. The top-row rim cells keep their elevation 3.
  - The pair scan finds 0 on both maps. The validator passes 181 maps. Smoke passes, and the guide's sweeps show 0 problems in both spoiler modes.
  - The save lock was refreshed (two blocked cells).
  - Carry-over from FB80 on Vic's current save passes, using the intersection lock `lock-both.json` because the Farwater cells changed after FB80.
  - mGBA from Vic's save: the sign's text, from (15, 33) facing up, and the summit rim and fallen pillar from (8, 4) and (14, 4) (`.local/qa/claude-fb81/sign-run3`, `summit-run3`).
- FB81 also carries the Farwater and Victory Strait changes from the sea-route check.

## Claude review: final polish, fresh walk of the held 8s (2026-12-09)

Reviewed on RELEASE=1 ROM `777b17e7…` (FB83, `.local/qa/claude-fb83/`). Renders, native comparisons and mGBA frames are in `.local/qa/claude-held3/` (`sheet.png` before, `after_sheet.png` and `hall_after.png` after). The fix script is `apply.py`.

- **Sluice field office (G 8 → 9).** The fresh walk found the reason: the room is a Stern's Shipyard crop that had lost the shipyard's divider. On 1F a 7-tall stack of red shelf middles (`227`) stood in for the wall, and the bottom half had no divider at all, so the hex office floor ran straight into the workshop mesh. Column 9 is now the native white pillar wall, copied word for word from Stern's Shipyard 1F column 6 (`211 20A 20A 209 211 20A 209 210 220`, then the `212`/`208` doorway at rows 9–10, then `211 20A`). On 2F both girders repeated their base piece (`335 257 257`, and a 2-tall `335 257`). Each is now a native 3-piece stack (`335 25F 257`), with every cell's collision kept, so 2F walkability is unchanged.
  - 1F walkability: (9,11) and (9,12) are now blocked. A flood fill from the door, with Jory standing aside at (11,5) as his script places him, reaches every walkable cell and the stairs. Jory's sight lane at x=12 is unchanged. The lock was refreshed for this map only (two cells).
  - mGBA: the player and the follower walk through the doorway both ways, and (9,11) blocks.
- **Coldrun Icehouse (G 8 → 9).** FB62 had already redrawn the two gauges. The leftover was Mina's safety chart at (6,15), a General sign post (`003`) standing on cave ice. It's now metatile `3A2`, appended to the Cave set: the wooden cave signpost from Victory Road 1F (`3A1`) drawn over the Icehouse's own ice floor (`385`'s bottom layer), so there's no brown square under it. No new tile art. Collision and the bg event are unchanged, and in mGBA it still reads ICEHOUSE SAFETY. The ledge strip with the downstream gauge's pipe at (12–15,16) is FB62's jump-south ledge and stays.
- **Gull's Rest Rematch Hall (N 8 → 9).** The layout was already a faithful Battle Tower lobby crop. The N gap was that the room promised things it didn't do: the wall board and the PC did nothing when you pressed A. The board at (2,1) now reads "REMATCH HALL. Ask at the counter to battle a LEADER, your rival or the CHAMPION again. Use the PC to change your team." The PC at (10,1) runs `EventScript_PC`, so you can swap teams between rematches without walking back to the clinic. Both were tested in mGBA. These are two bg events and one sign script in Sol's files, reported to Sol.
- **Checks.** Validator (181 maps), save lock, smoke, text (0 hard errors), guide rebuild and both browser sweeps pass. Vic's save carries from FB82 to FB83 with Save and two Continues.
- **Not done:** Neon's blind second check of these three maps.

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Sluice field office 1F/2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Coldrun Icehouse | 9 | 9 | 9 | 9 | 9 | — | — | 9 |
| Gull's Rest Rematch Hall | 9 | 9 | 9 | 9 | 9 | — | — | 9 |

## Claude review: Neon's blind check of the fresh-walk maps (2026-12-09)

Neon checked the first FB83 build (`777b17e7`) blind, at thought level medium, in thread `mcp:08fcadef` ([report](.local/qa/neon-held3/REPORT.md), local only). Neon's scores: Sluice 1F T6 V7 W7 N8 R8 C9 F7 G6; Sluice 2F T4 V5 W6 N8 R8 C4 F8 G4; Icehouse T6 V6 W7 N8 R7 C8 F7 G6; Rematch Hall T7 V8 W9 N8 C7 F9 G8. I had over-scored all three maps. Each finding was checked against the native map before acting. The fixes are rebuilt as FB83 `583b6877…` (`.local/qa/claude-held3/apply2.py`; frames in `.local/qa/claude-held3/neonfix_sheet.png` and `hall_exit.png`).

- **Sluice 1F, fixed.**
  - The wall consoles at (5–7,1) had lost their bottom halves. They now have them (`238 239 23A`, walkable, as Stern's 1F (8–10,2)).
  - The two desk stools moved in front of their desks, from (2,5) and (2,8) to (1,6) and (1,9), as native desks place them.
  - The west stack now ends on its `237` cap at (11,8).
  - **Kept:** the hex walkway along row 2 in the east bay. Running the grate up to the wall leaves a hex stub under the stair base (`2B6/2B7` are hex pieces), which looked worse in the trial render.
  - **Kept:** the STAFF ONLY line on the console at (6,1), which reads as the console's label.
  - **Kept:** the side stool at the table at (2,11). Mossdeep Space Center seats tables from the side.
- **Sluice 2F, fixed.**
  - Neon's main point was right: the engine machinery sat cut off on open floor. Stern's 2F encloses it in a railed pit. The whole native pit (x8–15, y5–12) is now copied word for word to (10–17, 4–11), with a `204` shadow under its rail.
  - This also undoes my girder change from earlier today. Native 2F draws the girders `335 257 257` seen from above, which is what the map had. My `25F` middle piece came from 1F. With the pit closed, the girders' walkable cells can't be reached, so Neon's walk-through finding is gone.
  - The vault floor is teal (`202`) instead of grate, so the desks' teal margins no longer cut into it.
  - The vault rail's two girder posts (`297`) are plain rail (`269`), and the floor under that rail is shadowed (`204`).
  - Events: TAMSIN moved from (16,11) to (13,3), facing down above the pit rail, because the new rail row would otherwise shut her in. The TANK sign moved from (14,5) to the rail at (14,4) and still reads from (14,3). The southeast corner behind the pit is now closed off and holds no events.
  - **Not a bug:** the walkable top of the timber stack at (0,10). Native Stern's 1F leaves `21F` walkable too (`21Fc` at (7,11) and (20,10)).
- **Coldrun Icehouse, fixed.**
  - The brown void frame (`023`) and the border are solid glacier (`381`), as in Shoal Cave's Low Tide Ice Room.
  - The free-standing one-row ledge at (12–15,16) is gone. It was a ledge with flat snow on both sides, with the gauge pipe on top of it. It's plain snow now, and the downstream gauge stands on its own.
  - The ICE SHELF sign at (4,14) sat on a rock and promised a side branch the room doesn't have, so its bg event and script were removed. The validator no longer requires it. Mina's ICEHOUSE SAFETY sign already covers sliding.
  - **Kept:** the exit mat `207`. It's Emerald's own cave exit mat (behavior `0x65`), and Shoal Cave's only ice-room warp is a ladder (`37F`, `0x61`), so there's no ice exit piece to use instead.
  - **Kept:** the rocks on snow and the (13,12) corner. At game scale neither shows a halo or step (`rock_cmp.png`). The Cave set's only snow-backed rock is `278`, a brown rock with a blue gem that no native map uses.
- **Rematch Hall, fixed.**
  - The exit moved from the corner (1–2,7) to the center (6–7,7), under the counter mat, as in the Battle Tower lobby. The left corner gets the lobby's plant pair (`26E 25F` over `276 267`), and the runner opens into an aisle at (6–7,6). Both warps keep their slots and their Harbor destination.
  - In mGBA, going in from the Harbor lands on (6,7), and stepping off goes back out to the Harbor (27,31).
  - **Not a bug:** walking onto the bench and the plant leaves. The native lobby has the same walkable bench (`228c 230c 238c`) and plant tops (`25Fc`).
  - **Kept:** the cut counter shadow at (5,3). It comes from cropping the lobby to 8 rows, and restoring the row would move every event.
- **Checks.**
  - Validator (181 maps), text, smoke, guide rebuild and both browser sweeps pass.
  - The lock was refreshed for Sluice 2F walkability, the Rematch Hall's walkability and warp positions, and the Icehouse.
  - The A/B carry-over tool can't compare builds with moved warps without rebuilding FB82's whole engine tree. Instead, Vic's save (`b80732f2`) was played directly on FB83, as for FB67: Continue at Crown Landing Clinic (7,8), Save, then two Continues, all passing.
- **Events changed in Sol's files** (reported to Sol): `MeridianBellmouthSluice2F/map.json` (TAMSIN, TANK), `MeridianColdrunIcehouse/map.json` and `scripts.pory` (ICE SHELF sign removed), `MeridianGullsRestRematchHall/map.json` (warp positions), and `scripts/validate-content.py` (Icehouse event list).

| Map | T | V | W | N | R | C | F | G |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| Sluice field office 1F/2F | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Coldrun Icehouse | 9 | 9 | 9 | 9 | 9 | — | — | 9 |
| Gull's Rest Rematch Hall | 9 | 9 | 9 | 9 | 9 | — | — | 9 |

## Claude review: final polish, last held 8s (2026-12-10)

Vic asked me to bring the last held 8s up to 9. Reviewed on RELEASE=1 ROM `23c84161…`, built from `64ab6d72` plus these layouts. The evidence is in `.local/qa/claude-held4/`: the apply scripts, the renders, the native comparisons and the mGBA frames `walk/sheet1.png` and `walk/sheet2.png`.

- **Cinder Gym B1F (V 8 → 9).** The centre flue room now has a native Lavaridge south-ledge band across row 20: `225` at x 6, then `226` from x 7 to x 13, set between the two column ends. Native Lavaridge B1F breaks up its floors with exactly these bands, and the "low walls" I had held back for are really one-way south ledges, so a band seals nothing. Above the band, the floor stays 208/209 as it does natively. The right end, `226→228`, is a native pair. The left end, `228→225`, is its mirror.
  - **Solver.** I re-ran the hole- and vent-aware solver with the band. The route is 46 steps and there are no traps or unreachable floor. Avoiding Clay, both juniors in the basement, or Kit and Pyra still blocks every route. The band only makes the centre room one way, from the vents down to the exits at (5,22) and (14,22).
  - **mGBA.** I dropped through hole A west from the 1F hall, walked down and jumped the band to (7,21). Up was blocked there, and the west exit worked.
- **Coldrun Pass (V 8 → 9).** The lower slab's long straight south face now steps up into two grassy bays, at x 9–13 and x 20–22. In each bay the tuft face runs one row higher, on row 21. Each side of a bay uses the slab's own edge pieces: `2D8` over `30A` on the left and `2DA` over `308` on the right. The floor of each bay is the forest-floor tile `30B`, which is solid and isolated. Only the 12 bay cells were lost from the walkable area. The flood fill from the west seam reaches every walkable cell. The hidden item (12,20), the item ball (32,21), Bjorn and Sigrid are unaffected. mGBA at night from (11,20) and (21,20): the bays read as recesses between the cliff and the trees.
- **Salvage rig (T 8 → 9; W stays 8).**
  - **Right-hand rails.** They are now the native right rail `2A4` (25E↓2A4↓26A, as in Aqua Hideout's closed rail rectangles) in place of `262`.
  - **Upper deck front.** It now has `218`/`220` pillars at both ends and beside the stairs (x 9, 14, 17, 22). That is the assembly the rig's own lower deck and the Abandoned Ship deck use, so `26A↓3C9` and `266↓3C9` are gone.
  - **Pair scan.** The pair scan went from 5 cells to 3. Two are `26A↓218` at the right ends, the mirror of the native `268↓218`. The third is the T-join `2A4→265` where the east wing meets the deck.
  - **W stays 8.** Emerald's rail set has no inward corner piece. I checked `286`, `295`, `296` and `297`, and each is a corner, end cap or T from above. Without an inward corner, the outline can only step through that one T-join, so the square silhouette stays. Raising W needs one new inward-corner metatile, which is Vic's call (as with the Cloudbreak art).
  - **mGBA.** Checked on the RC1 postgame fixture from (16,20) and (19,19).
- **Still 8, with reasons unchanged:** Cloudbreak Summit G, Headland Ledge G and Victory Road Upper G are custom art or joins that have no native counterpart. Victory Road Depths N is by design. The native-fidelity 8s were accepted by Vic on 2026-12-03.
- **Checks.**
  - Save lock: refreshed. The only changes are two walkability rows, Cinder B1F row 20 and Coldrun Pass row 21. `check` passes.
  - Validator: passes 181 maps. Smoke: passes.
  - Invisible-wall scan: no hits on the three maps.
  - Pair scan: Cinder has one new mirror pair, Coldrun Pass is unchanged apart from the custom tuft tiles, and the rig went from 5 to 3 cells.
  - Not done yet: Neon's blind second check.
- **Salvage rig W (8 → 9, Vic approved the corner tile on 2026-12-10).**
  - **New corner.** `0x3EC` was a blank, unused Facility slot. It now holds an inward rail corner: the vertical rail from above (`260`'s shaded floor and bar column) turns west into a top rail, using `26A`'s own corner tiles (`2BF`/`2CF`) in the left column. Every 8×8 tile is an existing Facility tile, so no new pixel art was drawn, and G stays 9.
  - **West wing.** With that corner, the rig gets a west wing at x 3–6, rows 18–22. Its rails are `25D`, `269`, the new corner at (6,18), `260` down the west side and `268` at the bottom. Below it, the front wall continues with a `218`/`220` pillar at x 3, the shelf extends west, and one crate stands against the rail at (4,19). The sea rock that sat at (2–3, 16–17) moved to (1–2, 14–15) so it doesn't crowd the corner. The outline now steps out on both sides, a low west wing and a taller east wing, and no longer reads as a square block.
  - **Walkability.** The deck flood fill from (16,20) reaches 165 cells, up from 152. Every walkable cell is reached, and the new cells are the wing and its shelf. The deck crew's sight row (8–9, 20) is unchanged.
  - **Checks.** RELEASE=1 ROM `0e9adb2f…`. The save lock was refreshed (rig rows only), and the validator and smoke pass. The pair scan is unchanged at 3 cells: the new corner is custom, so the scan doesn't judge it. The invisible-wall scan has no rig hits.
  - **mGBA.** On the RC1 postgame fixture I walked into the wing to (4,20), went up past the crate to (7,18), then did Save and Continue (`walk/sheet3.png`).


## Claude review: Neon held4 blind-check fixes (2026-12-10)

Neon blind-checked the three maps on `0e9adb2f…` (`.local/qa/neon-held4/REPORT.md`) and scored them lower: Cinder B1F T 7 / G 7, Coldrun Pass T 6 / G 7, and the rig T 5 / V 6 / G 5. I checked every frame Neon cited, and each issue held up except the two noted below. I fixed the rest. Reviewed on RELEASE=1 ROM `19059777…` (held4d). The evidence is in `.local/qa/claude-held4/`.

- **Cinder Gym B1F.**
  - **Floating bands.** The flue-hall bands at rows 7–8 now end in native Lavaridge column stubs instead of open ends. At x 5 and x 14 the stub is `229`, then `228`, then a `230` cap. At x 8 and x 10 it is `229`, then a `230` cap. The floor under each cap is shaded `210`, with `20A` to its right. The gap at x 9 stays open, because Clay stands on (9,10).
  - **Solver.** The route is 46 steps, with 551 cells reachable and no traps. Every attempt to dodge the juniors is still blocked.
  - **Not changed.** The outer T at (0,11) and (19,11) stays, because native Lavaridge B1F has no outer border column to copy. The `228→225` ledge end is the mirror of the native `226→228`, as in the previous section.
- **Coldrun Pass.**
  - **Bay floors.** The two bays now use the snow-with-tufts floor `300`/`301` instead of `30B`, which looked like water.
  - **East edge.** (53,5) changed from `2FD` to `2D8`, so the edge runs unbroken.
  - **Pink pixel.** The Sootopolis override corner `30A` showed a stray pink pixel. Its bottom-layer tiles moved from palette 3 to palette 7, which fixes both slab corners, (35,22) and (53,11). Frostline Trail uses the same tile once and gets the same fix.
- **Salvage rig.**
  - **East outline.** The east outline now uses mirrored copies of the west rail set, placed in blank Facility slots:
    - `3F7`: the north-east corner, mirroring `25D`.
    - `3EB`: the east rail, mirroring `260`.
    - `3D5`: the south-east corner over the pillars, mirroring `268`.
    - `3B1`: a T-join where the east wing meets the deck at (22,12).

    Each is built only from existing tiles flipped horizontally, and the dark edge now faces the sea.
  - **Upper deck.**
    - The shaded floor `22A` runs along the wall base on row 19, with the pillar-base shadow `333` under each pillar.
    - The severed consoles at (15–16,10) are now crates, so a row of four crates sits against the rail.
  - **Shallow shelf.** The rectangle is now stepped. Rows 26–27 stay as the full shelf, and a bulge on row 28 at x 9–18 uses the native inner corners `1A3` and `1A4`. The Surf landing under the stairs moved down to (14–17,28).
  - **West wing and Vic's screenshot.** Vic flagged the tile beside the deck hand at (11,20). It was `3C8`, the Abandoned Ship deck-damage tile, which only looks right on a brown deck. That tile and its twin at (22,20) are now crates, and both stay solid. The gas cylinder `21A` is a wall-mounted piece, so native maps use it only on row 0 against a wall. The one at (7,20) was also walkable, and it is now a solid crate.
  - **Hidden walls.** I found three solid floor cells and opened them:
    - (20,19): the old scorch cell, under the new shading.
    - (19,14) and (20,14): under the striped column, solid since before this pass.

    Every neighbouring cell was already open, so no new route appears.
- **Checks.**
  - The save lock is refreshed and `check` passes. Only rig, Cinder and Coldrun rows changed.
  - The validator (181 maps) and smoke both pass.
  - The invisible-wall scan has no hits on the three maps.
  - Pair scan: the rig and Coldrun Pass have 0 suspect cells. Cinder has 12, all of them the new stub pairs, which are native pieces in a new arrangement.
- **mGBA (held4d).**
  - Rig, on the RC1 postgame fixture: I walked row 21 past the deck hand. Up at (7,21) is blocked by the crate, and right at (21,20) is blocked by the east crate. I stepped onto (19,14) and (20,14).
  - Coldrun Pass, at night: I walked from (11,19) to (21,19).
  - Cinder: I dropped through the 1F hole. The frames are in `run_rig_d/`, `run_pass_d/` and `run_cinder_d/`.
- **Scores.** All three maps stay 9 in every category, pending Neon's re-check of these specific fixes.
- **Neon re-check (held4d, `.local/qa/neon-held4d/REPORT.md`).**
  - **Coldrun Pass and the salvage rig: 9 in every category.** The pair scan is 0 on both. In mGBA Neon confirmed the rig's Surf landing in both directions, out from (15,27) to (15,28) and (15,29) and back, and stepped onto every opened cell.
  - **Cinder Gym B1F: T 8, V 8, G 8, held.** I take Neon's lower score. Where a stub meets its band, the `229` T-top leaves a small open cap at (5,7), (8,7), (10,7) and (14,7).
  - **Why it stays.** Native Lavaridge B1F never ends a band mid-room: every band runs wall to wall, and there is no L-corner for this band style. The only corner in the tileset, `22E`, belongs to the thin-wall set and doesn't match the `22B`/`233` band. The secondary tileset is full at 61 metatiles. Closing the caps needs new corner art, which is Vic's call, as with Cloudbreak.
  - **What Neon passed.** The ledge end `228→225` and the outer T at (0,11) and (19,11) read cleanly in game.
  - **Save.** Vic's current save (`.local/qa/claude-fb83/vic-now.sav`, unchanged on the Desktop since 12-08 21:50) loads and Continues on held4d.
- **Cinder Gym B1F corner tiles (T, V, G 8 → 9; Vic approved the corner tile on 2026-12-10).**
  - **New corners.** The Lavaridge Gym secondary tileset is now mirrored into `game/data/tilesets/secondary/lavaridge_gym/` and has two new metatiles after its last slot:
    - `0x23D`, the left band end: `229` with its top-left quarter swapped for tile `203` flipped.
    - `0x23E`, the right band end: `229` with its top-right quarter swapped for tile `203`.
  - **No new art.** Tile `203` is the band's own end corner from the native tile sheet, where the top edge turns down the side, and no native metatile places it at a band end. Every pixel is an existing tile, and the outline and inner bevel line up with `211`, the column below.
  - **Placement.** The corners sit at (5,7) and (10,7) (left ends) and (8,7) and (14,7) (right ends). The collision and elevation bits are unchanged, so the walkability and the solver route are the same.
  - **Checks.** RELEASE=1 ROM `1f0884c4…` (held4e). The save lock `check` passes, and the validator and smoke pass. The invisible-wall scan has no hits on Cinder. The pair scan drops from 12 suspect cells to 7, because the new corners are custom and the scan doesn't judge them.
  - **mGBA.** On Vic's save, with junior Asha's beaten flag set in the test copy only, I took the real route: down hole A, over the ledge, up the west vent, across 1F, then down the hole at (7,9) into the flue hall. All four band ends read as closed U-shaped walls, with Clay at (9,10) (`run_flue8/flue_hall.png`, `flue_hall2.png`).
  - **Neon.** A blind re-check of the corners is pending.
  - **Neon re-check (held4e, `.local/qa/neon-held4e/`): 9 in every category.** Neon noted one tiny residual that doesn't block: a 2px red notch on the outer lower quarter of each corner, left over from the T joint. I fixed it in FB85. The outer lower quarter now uses the plain column tile `210` instead of `211` (`0x23D` bottom-left `7610`, `0x23E` bottom-right `7210`). The render shows clean outer edges, and the inner side keeps `211` so it still meets the band. It's a one-tile swap that follows Neon's own note, so I didn't ask for a second re-check.

## Claude review: three-model sweep map fixes (2026-12-10)

The fixes for the merged map findings M-01 to M-19 are in [SWEEP_FINDINGS](docs/phase7/SWEEP_FINDINGS.md#three-model-sweep-map-part-2026-12-10). They were built as the FB86 candidate (`de7c11a8…`, source `842d25b3`), and every check passes: validator, text, smoke, save lock, carry-over with an FB85∩FB86 intersection lock, the guide and both browser sweeps.

- **Neon blind check (`.local/qa/sweep/neon/fb86-blind.md`).** All 21 changed maps were scored in mGBA, and 20 of them got 9 in every category: Windbreak Mast Yard, Copperline, Cinder Quay (with and without Badge 3), Reedbud Gym, Home, Breakwater Rival House, Saltwick Brine House, Coldrun House 6, Cinder Crew House, Drowned Gauge B2F, Reedcross East House, Route 16, Coldrun Houses 2/4/5/8, Sleetfold Houses 1 and 2, Fogwatch Home West and Kiln Road (the moved PP Up is reachable). The current scores stand.
- **Headland Ledge (T 8, fixed after the check).** The upper terrace's west wall stepped in at row 9, which left a sky notch at (3,9) behind the corner boulder. The wall now continues straight down: (3,9) is the boulder `20F` and (4,9) is terrace floor. The only walkability change is one new walkable floor cell. I rated T 9 from the render. Neon checks this one tile in the next blind pass. G stays held at 8 for the custom west edge, the lower of my score and Neon's 9.

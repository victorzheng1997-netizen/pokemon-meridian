# Gym-free settlement implementation plan

The [settlement design](GYM_FREE_SETTLEMENTS.md) defines the eight-town target and what each town does. This plan records the proposed integration points from the [world map north star](REGION_PLAN.md#world-map-north-star). The current reference build is Meridian through Badge 8. World expansion still follows the [visual quality gate](../AGENTS.md#visual-quality-gate), including the separately tracked [Copperhold City review](ROADMAP.md#existing-map-quality-gate).

## Main-route integration

Each proposed through-town replaces one direct route connection with two joined connections. Keep the neighboring layouts and their landmarks where practical. Place access gates at the same story conditions the player meets today. Scope the first pass around the public through lane and the town’s principal stop.

| Town | Current link or approach | Planned flow and milestone |
| --- | --- | --- |
| **Lantern Town** | `MeridianBrackish` connects east to `MeridianCauseway`. `MeridianCenter` is entered from Route 1. | Route 1 → Lantern Town → Route 2. Design the inhabited street around the same Center. Preserve its indoor map, healing and storage, survey interactions, and a safe return to the Center entrance for existing saves. Exercise both gauges and onward travel to Saltbloom Town. |
| **Reedcross Village** | `MeridianTidetop` connects east to `MeridianReedbud`. | Tidetop → Reedcross Village → Reedbud Town. Keep the Tidepool Cave ladder and Shoal Badge condition. Preserve Reedbud Town’s early visits before and after the sluice and drum. |
| **Clayturn Town** | `MeridianKilnRoad` connects north to `MeridianBellmouth`. Cinder’s gate already checks the Kiln Badge. | Kiln Road → Clayturn Town → Bellmouth City. Keep the validated brickworks and both connections back to Cinder Quay. Aim to retain both existing end approaches by choosing the town’s dimensions and reciprocal edge offsets to fit. |
| **Fogwatch Village** | `MeridianFoghornWalk` connects east to `MeridianWrackford`. Bellmouth City checks the Signal Badge and Pell’s lead. | Foghorn Walk → Fogwatch Village → Wrackford Port. Keep the original signal turnout and Magnet available. Verify the return to Bellmouth City, the shop, and the arrival at Wrackford Clinic and the Dry Dock route. |
| **Windbreak Village** | `MeridianCopperline` connects east to `MeridianHighmoor`. Copperline’s bridge is the route gate. | Copperline → Windbreak Village → Highmoor Town. Place Windbreak Village on the far side of the bridge so a pre-rescue save cannot reach it. Verify the return across the repaired bridge and keep the Highmoor Gym, receiver, and Cloudstep flags independent. |
| **Crown Landing** | `MeridianColdrun` ends at the signed Coldrun Pass closure. | Coldrun Village → Coldrun Pass → Crown Landing under the eighth badge condition. Provide healing, Surf access, and Iona's clearance for Hush Trench as the campaign permits. Keep Victory Strait closed until the transmitter is shut down. Check the return to healing from the trench and Rayquaza's headland. |
| **Gull’s Rest Island** | The story places a ferry link at Crown Landing after the Hall of Fame. | Test outbound and return ferry journeys together with postgame access. The playable arrival should have a distinct harbor and a reason to stay or return. |

Routine movement through a new town should take one obvious public lane. Give optional activities a visible end and a clear return to that lane. Bypasses and additional routes between areas are [deferred](REGION_PLAN.md#deferred-shortcuts). Verify each approach in the relevant badge and story states and keep the original progression gates on the main route.

## Build sequence

1. **Pilot Clayturn Town.** Its public lane and freight yard test the two-seam pattern in an established stretch with an existing upstream gate. Profile the walk from Cinder through the pilot to Bellmouth City and back before choosing how to scale the other towns.
2. **Add Reedcross Village and Fogwatch Village as separate slices.** Reedcross Village exercises boardwalks, terrain transitions, and a modest optional reward. Fogwatch Village adds the shop and a wider service court. Compare shop stock and rewards with nearby towns so the new stops fill a gap.
3. **Add Lantern Town and Windbreak Village as separate slices.** Lantern Town touches the opening and an existing Center entrance. Windbreak Village touches the repaired-bridge progression. Give each a dedicated old-save check and full route playback.
4. **Build Crown Landing with the League approach and Gull’s Rest Island with the postgame ferry.** Track these under their existing campaign milestones. Confirm the story gates on Hush Trench, Victory Strait, and Ferry Run before opening their exits.

## Save and progression contracts

- The Badge 8 registry has **49 Meridian maps in group 75, at map indices 0–48**. Append new map and layout entries when each slice is built. Keep existing map, layout, region-section, heal, trainer, and event IDs stable. Preserve existing warp slots. If Lantern Center’s paired return needs retargeting, keep the existing slots and verify both current and older saves on each side of the door. [Technical architecture](TECHNICAL_ARCHITECTURE.md)
- Keep existing branches, pickups, Gym entrances, and prerequisite flags reachable at their current badge stages. A through-town adds a passable road with no new mandatory town quest. Add the town to the validator’s appropriate reachability stages and check every new connection and return warp.
- Add a safe Continue fallback for each new map. At changed entrances, compare saved positions from the previous ROM with the new collision and elevation. Exercise a valid save and any position that newly needs recovery. Preserve party, badges, story flags, inventory, and existing healing destination across Continue.
- Prefer engine-native services and items. Keep the pinned Generation 9 battle configuration and per-move physical/special split. A reward uses an available item ID and a unique persistent flag. Verify full-Bag retry and single-claim behavior. A playable encounter or evolution source requires the existing availability report to reflect its reachability. [Mechanics standards](../AGENTS.md#mandatory-pokémon-mechanics-and-battle-accuracy-standards)

## Acceptance for each settlement

| Check | Required evidence |
| --- | --- |
| Native tile and assembly choices | Compare with an appropriate official Emerald reference. Render each changed layout and border at native scale. Keep a coordinate grid, raw tile words, layout comparisons, collision diff, and neighbor views at the registered offsets. |
| Real traversal | Use D-pad input in mGBA from both neighboring maps. Walk both ways through town, each apparent side branch, every service door, and each signed closure. Verify connected camera edges, shared tile families, elevation, animation, and player or NPC layering. |
| Story and pacing | Start before and after the relevant badge or story gate. Reach the same next Gym and return without a new task. Revisit after the Gym. Read new lines in the GBA text box and confirm repeat dialogue. Record any walk or branch still untested. |
| Services, rewards, and saves | Exercise the actual inventory, healing, shop, or claim path where applicable, including cancellation, a full Bag, whiteout, and Save and Continue. Re-run the relevant older-save milestones using disposable copies. |
| Release evidence | Run `scripts/validate-content.py --all-advisories` and `scripts/qa/scan-assemblies.py`. Review new findings and preserve matched emulator captures of the seams, entrances, and scripted states. Record the ROM hash, map coordinates, remaining issues, and exercised paths in `MAP_AUDIT.md`. |

Use the [map QA techniques](MAP_QA_TECHNIQUES.md) and [test plan](TEST_PLAN.md) for the capture and controller workflow. Hand a contributor the settlement brief, its two neighbor maps, the applicable save and gate states, and the baseline evidence together.

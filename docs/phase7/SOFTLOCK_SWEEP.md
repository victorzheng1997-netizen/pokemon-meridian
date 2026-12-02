# Piece 32 softlock sweep

Baseline `09457c58` was built in a private engine while Coldrun's expansion was in progress. ROM SHA-256 `868990da767a77072e54c09c33cc0dce592aded02e86df7232e416b68dd9bb83`. ELF SHA-256 `4938c211eda1283c1e23b609bfc9fa5927ae7d1ed521b73e6323bd538f53ae75`.

The [source inventory](../../.local/qa/sol-p7-softlock/inventory.json) indexes individual sites by map, script line or coordinates. Generate it with `python3 scripts/qa/check-softlocks.py --engine <prepared-engine> --inventory <output.json>` from the corresponding source checkout. Counts include repeated sites in group triggers and optional encounters.

| Inventory | Check | Baseline result |
| --- | --- | --- |
| Story gates and blockers, 405 compiled gate sites, 538 object placements, 168 trainer objects, 80 coord events | Trace the closed/open predicates and reachable approaches. Cover each side with the native controller where the blockers change or the script controls the arrival. | 399 proved, four allowlisted, two open in the static gate checker. Both open rows are Reedbud's native rotating-gate initialization hooks. [Gate ledger](../../.local/qa/sol-p7-softlock/gates-baseline.log) |
| Scenes and scripted walks, 99 map hooks and 45 movement commands | Enter from the triggering approach. Record loss and retry where applicable. Save and Continue before and after, including pending warps and repeat Continue. Run FOLLOWER on and off. | Indexed. Runtime matrix pending. |
| Battles, 342 compiled script commands | Identify required and scripted encounters separately from ordinary rematch and optional variants. Let the battle driver lose, check return and re-entry, then confirm the scene can resume. | Indexed. Runtime matrix pending. |
| Whiteout, 13 registered heal points across 45 region sections | Check return point before and after each explicit respawn override, and walk out in the matching progression state. Include the starting home, island/ferry landings and League reset. | Indexed. Runtime matrix pending. |
| Directed traversal, 13 layouts with forced tiles, 321 active native warps, 80 seam connections and 25 scripted travel, layout or respawn commands | Reverse-reachability check for sampled story states, then mGBA landing and escape tests. Cover ledges, ice, currents, ferry lanes, Gym puzzles, Victory Road and both Drowned Gauge layouts. | Indexed. Directed walk audit pending. |
| Safari reserve and Gauntlet | Check both sides of the entry gates, voluntary leave, native limits, whiteout or facility defeat and recovery, and follower settings. | Native entry adapters indexed separately from Meridian map JSON. Runtime matrix pending. |

## Slices

1. Static escape checks and evidence triage. Use the existing validator's sampled states for town and route gates and the existing progression script tracer for gate openers. Record source topology, managed movement and the limits of the model separately.
2. Acts 1–3 scene and whiteout replay. Batch by earned progression checkpoint. Capture pre-scene and post-scene state, including both follower settings.
3. Surf, Victory Road, League and postgame. Include the lower Gauge door in both layouts, ferry/boat return, island whiteout and the special Safari and Gauntlet rules.
4. Coldrun integration. Rebuild privately from the accepted expansion and rerun the altered gate and traversal cases. Report layout defects with map coordinates for Claude.

## Fix commits

None in the inventory slice.

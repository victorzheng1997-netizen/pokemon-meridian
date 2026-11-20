# Fogwatch Village gameplay handoff

Fogwatch sits on the main road from Foghorn Walk to Wrackford Port. The existing Bellmouth gate still requires the Signal Badge and Pell's lead. The village's market and beach are optional stops. The shop sells the approved seven items at native prices. The village has no pickup or fishing table. Foghorn's Magnet stays on its original cell. [Layout handoff](FOGWATCH_LAYOUT.md) · [Approved zoning](ZONING.md)

ROM SHA-256 `8ac7020c8b462bcc94dd882e5caa738161d96fe26b3b239879dde5a65af7246f`. [ROM and matching ELF](../../.local/qa/badge5-sol/fogwatch-staging/candidate/)

## Registration and travel

| Map | Group 75 index | Layout | Continue fallback |
| --- | ---: | ---: | --- |
| Fogwatch Village | 77 | 863 | (18, 10) |
| Fogwatch Shop | 78 | 864 | (3, 6) |
| Keeper's Cottage | 79 | 865 | (3, 7) |

All three maps share the new Fogwatch region section at (12, 9). The west pair joins Foghorn (71, 9–10) to Fogwatch (0, 9–10). The east pair joins Fogwatch (35, 12–13) to Wrackford (0, 12–13). All four offsets are zero. Foghorn and Wrackford keep their layouts and their existing map, warp, and event IDs. Valid older saves resume on their saved map and tile.

| Building | Village warp and approach | Interior entry and exit slots | Village return |
| --- | --- | --- | --- |
| Shop | 0 at (10, 8), approach (10, 9) | Arrive at slot 0 (3, 7). Slots 0 and 1 are (3–4, 7). | (10, 9) |
| Cottage | 1 at (16, 8), approach (16, 9) | Arrive at slot 0 (3, 8). Slots 0 and 1 are (3–4, 8). | (16, 9) |

The crate tender works from (17, 17), facing east into the crates. This keeps the stall approaches connected on both sides. The two signs are read by facing south from their designated talk cells. The beach resident at (18, 21) points anglers to Wrackford's piers. The shop clerk handles transactions across its native counter, and the keeper can be approached from (4, 4) inside the cottage.

## Verification

- Controller inputs checked both lanes of both village connections in both directions, the village signs and residents, both building door round trips and both exit mats for each building, and the walk to Wrackford Clinic and Dry Dock and back to Bellmouth. Each of the seven items was purchased through the native shop menu and checked against the Bag and money. [Walk and purchases](../../.local/qa/badge5-sol/fogwatch-staging/village.log)
- Bellmouth's gate stayed closed in each of the three incomplete badge and lead states, and opened when both prerequisites were set. [Gate checks](../../.local/qa/badge5-sol/fogwatch-staging/gate.log)
- Four native and four pending saves from the prior ROM covered both original apron pairs. All eight kept their exact positions, party, Bag, money, badges and checked migration flags through Continue, Save and another Continue. [Baseline](../../.local/qa/badge5-sol/fogwatch-staging/legacy-baseline.log) · [Candidate](../../.local/qa/badge5-sol/fogwatch-staging/legacy-candidate.log)
- The content validator passed 80 maps and the availability report regenerated identically. The assembly scan found no new candidates. The two three-tile stall spurs flagged by the validator were walked and captured. The clerk's closed bay matches the native Mart layout. [Validation](../../.local/qa/badge5-sol/fogwatch-staging/validation.log) · [Assembly scan](../../.local/qa/badge5-sol/fogwatch-staging/assemblies.log) · [Native renders](../../.local/qa/badge5-sol/fogwatch-staging/renders/)

Claude's independent walk and scores follow this handoff.

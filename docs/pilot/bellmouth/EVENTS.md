# Bellmouth placement inventory

| Exterior event type | Placement list |
| --- | --- |
| Connections | South to Clayturn along Kiln Avenue. East to Foghorn Walk along Harbor Street. Keep the reciprocal offsets and approaches in the layout handoff. |
| Ten door warps | Existing clinic, shipping office, and Gym retain their IDs and exterior warp slot order. Append department store 1F, maritime museum, Sluice field office 1F, ferry office, Name Rater, House A, House B. |
| Resident objects | All 18 outdoor roles in the [cast](RESIDENTS.md). Keep the existing Dock Watch object identity, service and Good Rod claim. |
| Scene object | Pell outside the field office, temporarily present after the vault. Reuse his existing role at the shipping office before the scene. Preserve the public counter and its earlier clue. |
| Signs | Arrival and city wayfinding, shipping records, clinic, Gym, market/store floors, museum, Sluice field office, ferry hours closure, Name Rater, House A sail mender, House B tally clerk, harbor overlook and east-road gate. Reuse the returning city, office, Gym, harbor and Foghorn sign scripts where they fit. |
| Gate | Preserve the east-road restriction until both Signal Badge and Pell's lead. Update the blocking metatiles and sign interaction from the coordinate handoff. |
| Entry and return | Preserve the older-save Continue fallback behavior. New destination on the public road to be supplied with layout. Check both directions of each seam and outbound doorway. |

| Interior | Event list |
| --- | --- |
| Clinic | Keep entry return, nurse, heal point, and PC. |
| Shipping office | Keep entry return, Pell's public counter and records interaction. The pre-lead version points to the field office and leaves the lead unset. Return dialogue for saves that already have the lead. |
| Gym | Keep entry return, guide, short and long bell interactions, signal rail, Mara, Orrin and badge/TM rewards. Rue faces east from (4, 5) with four tiles of sight. Nico faces west from (11, 6) with three. Both have bypasses in the upper hall. |
| Department store 1F | Exterior return, up stairs, Mae and Solly, floor directory. Mae opens stock menu. |
| Department store 2F | Down stairs, Idra and Linnet, floor directory. Idra opens stock menu. |
| Maritime museum | Exterior return, Ina, Umi and all six [exhibits](README.md#museum-exhibit-placement). Place plaques to be readable from the public aisle. |
| Sluice field office 1F | Exterior return, staff door interaction and publicity notice, Moss object, Jory object, stairs up and down-side landing. The desk bell and staff-door sign can share Moss's initial exchange. |
| Sluice field office 2F | Stairs down, Tamsin, Wick, Arden, sample tank inspection, sorting manifest, vault entrance or gate interaction. Reserve safe movement cells for the scene and leave paths back to the clinic. |
| Vault on 2F | Vane and Rusk temporary objects, encounter trigger, carbon-copy interaction, ledger, phone and window as set pieces, and a scripted exit path for Vane and Rusk. The carbon copy alone advances the lead. If the vault remains on 2F, use an internal gate and movement events; add a reciprocal warp only if the layout handoff gives the vault a separate room. |
| Ferry office | Exterior return, Fen, Doss, service suspension placard. No boat warp until the postgame script exists. |
| Name Rater | Exterior return and Lark. |
| House A | Exterior return, Sula, Tavi, and optional sail interaction. |
| House B | Exterior return, Len, Fia, and optional tally-book interaction. |
| Optional House C | Exterior return, Merrit and Teo. |
| Optional House D | Exterior return and Della. |

Optional household flavor interactions: “The patch is newer than the sail. On the corner, in faded ink: ORRIN.” and “The last boat still has an empty line beside it. Someone has put the kettle on.”

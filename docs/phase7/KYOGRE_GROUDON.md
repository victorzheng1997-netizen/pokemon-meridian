# Phase 7 piece 36: Kyogre and Groudon

**Status: approved by Victor 2026-12-03** with all three §7 recommendations: Hush Trench and Old Quarry Road, Lv. 70, and regional Pokédex #182–183. Zoning packet by Claude, 2026-12-03. Victor asked for it ("we might as well") after keeping Emerald's opening movie, which shows Groudon, Kyogre and Rayquaza, in the art audit ([piece 25](ART_AUDIT.md)). 

## 1. The idea

Rayquaza came down from the sky to settle Meridian's weather in the main story. The old pair it settles, the sea and the land, are the last thing the survey finds. Once the survey ends, two final gauge readings appear in the Survey Log. Each leads to a sealed chamber in a place the player already knows. Both encounters are optional and stationary, and both happen once, like the other postgame legendaries.

Kyogre and Groudon pay off the opening movie, which the player sees on every boot. They also make the postgame's last chapter feel like an ending.

## 2. The story beat

**Chapter 6, "The old pair"**, unlocks after the survey's end in chapter 5, when Iona thanks the player at the Tower. It is a small coda:

- **Larch** (Lab, or by phone if Match Call is used for the survey):
  > "Two more readings came in overnight. The sea is swelling under HUSH TRENCH with no wind above it. And the ground under OLD QUARRY ROAD is warm. Warm, in the dark! Rayquaza calmed the sky. I think what it calmed is waking now."
- **The Survey Log** gets two entries, **Hush Trench, deep swell** and **Old Quarry Road, ground heat**. Each is marked done after its encounter resolves.
- **The rival** adds one line at Crown Landing after both resolve. This is optional, and Claude edits it.

Sol drafts these lines and Claude edits them for Gen 3 warmth. The text above only shows the tone.

## 3. Sites

| | Kyogre | Groudon |
| --- | --- | --- |
| **Host map** | Hush Trench | Old Quarry Road (side route, 56 × 27) |
| **Why here** | The story's own mystery: "older stonework beneath the modern gauge network", the blank in Pell's survey and the missing hour. Rayquaza was seen over Hush Trench. | A quarry dug too deep, between Cinder Quay (the fire Gym) and Saltbloom. Kiln Road already hosts Moltres and Entei, so it isn't overloaded again. |
| **New map** | **Trench Hollow:** a small sea cave, mostly water with one stone ledge. Native cave and water assemblies, an original layout. About 20 × 18. | **Quarry Deep:** a small hot cavern with ash floor and rock ledges, an original layout. About 20 × 18. |
| **Entrance** | A cave mouth on a Hush Trench rock face, reached by Surf. It's sealed by rubble until chapter 6. The cell is to be fixed in the layout handoff (§6). | A cave mouth in the quarry face, closed by a fenced-off "unsafe ground" board until chapter 6. Then it opens. The cell is to be fixed in the layout handoff (§6). |
| **Access rule** | Surf only, which the player has long since gained. No Dive and no field-move blocker (Victor doesn't want Cut or Rock Smash style blockers). | On foot. |
| **Return** | Exit the way you came in. | Exit the way you came in. |

Before chapter 6, each entrance reads as clearly closed (rubble or a fence board), so nobody walks into a dead end. That follows the map standard on future connections.

## 4. Encounters

| | Kyogre | Groudon |
| --- | --- | --- |
| **Level** | 70, matching Rayquaza's post-Hall of Fame retry, at the top of the 60–75 postgame band | 70 |
| **Ability** | Drizzle | Drought |
| **Moves** | The engine's level-up moveset at 70 | The engine's level-up moveset at 70 |
| **Retry** | Like Rayquaza's retry after the Hall of Fame: after a KO, flee or whiteout, it re-arms on the next visit. Nothing is lost for good. | The same |
| **Music and transition** | The engine's native Kyogre and Groudon battle cases (`BattleSetup_StartLegendaryBattle`) | The same |

**Out of scope:**
- Primal Reversion, the Red and Blue Orbs, and any weather-field overworld effect. Primal forms aren't in Gen 9 battles, and they would add balance work.
- Roaming.
- Changes to the opening movie, which [piece 25](ART_AUDIT.md) keeps as it is.

## 5. Pokédex and data

- **Regional Pokédex:** Kyogre and Groudon are appended as **#182 and #183**, after the current last entry. No existing position moves. The save lock allows appends before the release candidate.
- **The diploma, Pokédex completion (`availability.py`), the completion checklist and the guide** all update from data. Sol confirms that 183/183 can be obtained on one save.
- **Gen 9 legality:** both species and both abilities are standard, and the engine's own data is used.
- **Flags:** two encounter flags, one chapter 6 flag and two entrance-open states. Sol reserves them in the postgame block. Nothing is renumbered.

## 6. Work and owners

| Step | Owner |
| --- | --- |
| Approve this packet | Victor |
| Reserve the IDs: 2 maps (Group 75), flags, Survey Log entries | Sol |
| Layout handoff: pick the entrance cells on Hush Trench and Old Quarry Road, then compose Trench Hollow and Quarry Deep to 9 | Claude |
| Wire the warps, the closed-entrance states, chapter 6, the two encounters, the Pokédex append and the Survey Log | Sol |
| Draft the lines; Claude edits them | Sol, then Claude |
| Update the guide data, then spot-check both encounters | Neon |
| Checks: validator, availability 183/183, softlock escape checker (new snapshots), save lock regenerated (allowed before the release candidate), smoke test. In mGBA: the pre-unlock closed states, both encounters with catch, KO and flee, the retry and both directions through each entrance. | Sol; Claude scores |

**Order:** this lands **before piece 29 (the starter walks)** and Victor's playthrough, so the full-game checks cover it. It's sized like the Regi chambers: two small maps and two encounters.

## 7. Questions for Victor

1. **Sites:** Hush Trench for Kyogre and Old Quarry Road for Groudon (recommended), or other places?
2. **Level 70** for both (recommended), or 65 to match the other chapter 4 legendaries?
3. **Regional Pokédex:** add both as #182–183 (recommended, so the diploma counts them), or keep them out of the regional Pokédex as National-only extras?

# Slice 5 zoning: Coldrun Pass and Crown Landing

**Status:** Victor approved this packet as drafted on 2026-11-24. He chose to bring Surf with the Hush Trench batch, extended the wiring arrangement to Slice 5 (Claude reserves the IDs and wires the slice, then Sol audits), and approved a Neon job to draft the teams. He plans to celebrate finishing Phase 4 once Slice 5 is done. Slice 5 is the Phase 4 part of the League approach, the last two pieces of the Phase 4 plan: Coldrun Pass with the eighth-badge gate, and the Crown Landing hub. The source plans are:
- [roadmap](../ROADMAP.md#badges-58-and-the-league-approach): "Connect Coldrun Pass, check the eighth-badge gate, and verify the return to healing. Crown Landing is the stop for trench clearance and Surf access."
- [region plan](../REGION_PLAN.md) and [settlement briefs](../GYM_FREE_SETTLEMENTS.md#existing-and-planned-anchors)
- [hub targets](../EXPANSION_PLAN.md#hub-cities)
- [roster](../POKEDEX_ROSTER_PLAN.md)
- [story beat 6](../STORY.md#story-beats)

Hush Trench, the Drowned Gauge Station, Victory Strait and Rayquaza are Phase 5 and are **not** in this slice. Their exits from Crown Landing stay clearly closed. Rows marked **Sol** are proposals that Sol confirms or replaces at its audit, about 2026-11-26.

## Order on the main journey

Petra (Glacier Badge) → Coldrun Village's east road → Coldrun Pass → the pass tunnel → Crown Landing: Finn, the clinic, then Iona at the chart house.

## Coldrun Village (change)

Today the pass is only a sign at (35, 16) and a fence at (34–36, 14) beside the east bank. The village's east edge is solid trees.

| Item | Plan |
| --- | --- |
| East road | The main road (rows 18–19) runs through the village from Cloudstep. It continues east through the trees at (37–39, 18–19) to a new `right` connection with Coldrun Pass. No existing walkable cell changes. The fence and sign stay. |
| Gate | A pass crew member stands in the road a few cells inside Coldrun Pass until the Glacier Badge. He's an object flagged `FLAG_BADGE08_GET`, like the Moor Road warden. There's no grass before him. |
| Text | The pass sign and Petra's post-badge line change from "closed while crews clear the pass" to directions east. Finn's post-badge line points to Crown Landing. |

## Coldrun Pass (route) and the pass tunnel

[Region plan](../REGION_PLAN.md): "Lake outlet and a short rock tunnel."

| Item | Plan |
| --- | --- |
| Maps | **Coldrun Pass**, a new outdoor route of about 64 × 26, General + Sootopolis like Coldrun. **The pass tunnel**, a new small cave of about 24 × 16, with a cave tileset chosen after Neon's research. |
| Route | The reservoir's outlet stream leaves the village and runs east beside the road in a rocky gorge. The road climbs in two steps beside the falls, with snow giving way to bare rock. It reaches the tunnel mouth in a cliff face at the east end. |
| Tunnel | A short rock tunnel with one bend, a side chamber and a mouth at each end. The east mouth opens high above Crown Landing. |
| Landmark | **The outlet falls:** the stream drops beside the road in a native waterfall, visible from both steps. |
| Trainers | **6 on the pass and 2 in the tunnel**, about Lv. 42–46 (after Petra's Lv. 40–44). One on the pass is **required**, on the public road past the first step. The rest stand in side bays with room to pass. **Sol:** the teams, classes and the exact curve. Neon can draft them, if Victor approves that job. |
| Items | 2 visible items and 1 hidden on the pass. 1 visible item in the tunnel's side chamber. **Sol:** which items. |
| Wild | The pass gets a mountain table. The tunnel gets a cave table with **Gible as its rare slot**, as the roster plans. **Sol:** the exact tables. |

## Crown Landing (hub)

[Settlement brief](../GYM_FREE_SETTLEMENTS.md#existing-and-planned-anchors): the headland gateway between Coldrun Pass and the League approach, with "a chart house [that] faces the ferry quays". The hub target is the Ever Grande and Lilycove model: about 60 × 45, 15–25 residents and 8–12 doors.

| Item | Plan |
| --- | --- |
| Map | New, about **60 × 45**. The tileset is chosen after Neon's research. Lilycove is the likely pair, for the harbor, market and Center/Mart exteriors. |
| Arrival | The tunnel's east mouth lets out on the high road at the north-east. The road descends past the clinic to the market street, then down to the quays. The chart house stands on the quay front, looking out over the ferry piers and the strait. |
| Landmark | **The chart house:** a tall harbor building with a lamp, facing the ferry quays. It's the first thing seen from the high road. |
| Doors (8) | Clinic (whiteout checkpoint), the late market (Mart), the chart house (Iona), the tutor house (Move Reminder and Move Deleter), the ferry office, the battle hall preview, and 2 houses. |
| Residents | About 16 outdoors, plus the interior staff and residents. They give directions to Victory Strait and the trench, rumors of the green shape over the clouds, ferry talk, and lines that change after Iona's clearance. |
| Finn | Finn waits on the high road below the tunnel mouth for the third rival battle the [expansion plan](../EXPANSION_PLAN.md#additional-improvements) lists. **Sol:** required or optional, the team, and the story text. |
| Iona | At the chart house, Iona compares Mina's log with the storm records and clears the player for the Drowned Gauge Station. That sets a new clearance flag and gives directions to Hush Trench, which is Phase 5. **Sol:** the scene. Story dialogue is Sol's to draft. Claude edits it, or drafts a placeholder for Sol to replace. |
| Closed exits | **Victory Strait** (until the transmitter falls), **Hush Trench** (needs Surf, Phase 5) and **Ferry Run** (until the Hall of Fame). Each is sea from the quays, closed by water until Surf. A ferry clerk and a harbor notice say why each is shut. |
| Night | Litwick appears at night around the chart house lamp, per the roster. **Sol:** whether it's a land slot here or later. |

## Surf (decided: with Hush Trench)

The roadmap makes Crown Landing "the stop for Surf access". Surf, though, opens every coast and river already built, and AGENTS.md requires checking each one when Surf arrives. **Victor's decision:** in this slice, Iona's clearance names the trench. Surf comes with the Hush Trench batch (Phase 5), together with the full-coast Surf audit and Lapras.

## Save safety

- The only change to an existing map is Coldrun's east lane, (37–39, 18–19), from trees to road. No walkable cell becomes blocked, and no warp slot, sign or NPC moves.
- Every other map is new.
- Crown Landing's clinic adds a heal location.
- **Old saves to check:** a post-Glacier Badge save standing in Coldrun near the east bank, and one in Coldrun's clinic. Both should load in place, see the open lane, and reach Crown Landing.

## ID reservations

Claude reserved these on 2026-11-24 as the next append-only IDs. Each was checked as unused in the prepared engine at `6c0f232`: group 75 holds 0–95, there are 881 layouts, `TRAINERS_COUNT_EMERALD` is 982, and `0x283` and up are `FLAG_UNUSED`.

| Kind | IDs |
| --- | --- |
| Maps | Group 75 indices **96–106**: Coldrun Pass, the pass tunnel, Crown Landing and its 8 interiors. Group 75 allows up to index 127. |
| Layouts | **882–892** |
| Trainers | **982–990**: 8 on the pass and tunnel, plus Finn's Crown Landing team. Defeat flags `0x4CE`–`0x4D6`. |
| Flags | About 6 item flags plus the clearance flag, from `0x283`. A heal location for Crown Landing's clinic. |

## Building order

Victor approves this packet once. It's built in two batches, and each batch is walked and scored before the next starts.

| Batch | Pieces | Why |
| --- | --- | --- |
| **5A: the way in** | Coldrun's east lane, Coldrun Pass, the tunnel, Crown Landing's exterior, the clinic and the chart house, with Finn and Iona | The story path and the eighth-badge gate. The ROM then reaches Iona's clearance. |
| **5B: the hub** | The market, tutor house, ferry office, battle hall preview, 2 houses, and the residents | The hub services. Every door gets a purpose. |

## Checks

- **Gate:**
  - Before the Glacier Badge, the crew member holds the pass.
  - After the badge, the whole route to Crown Landing works in both directions, including the seam and the tunnel warps.
- **Healing:** the clinic's whiteout returns, and a loss on the pass or in the tunnel returns there once it has been visited.
- **Story:**
  - Finn's battle: a loss and a win.
  - Iona's clearance, then Continue.
  - Iona's repeat line.
- **Closed exits** read as closed.
- **Old saves:** as listed above.
- **Standard checks:** the validator, Gen 9 legality and the assembly scan. Neon's D-pad walks. Claude's scores for every new and changed map.
- **Pacing:** earned runs from the after-Petra saves, logging starter parity at the required pass trainer and at Finn.

# Badge 8 zoning: the three-floor Signal Tower, the longer Cloudstep Path and the Coldrun Gym juniors

**Status:** Victor approved this batch as drafted on 2026-11-24, with the tower crew as Highmoor's storm-watch staff. This is Slice 4 batch 2, the second of the three packets in the [Badge 7 zoning](../badge7/ZONING.md#slice-4-in-three-batches). Claude drafted it from the maps at `b5c4efa`, Sol's [late-Gym proposal](../pilot/late-gyms/README.md), the [curve drafts](../pilot/expansion-curve.json) and the [junior drafts](../pilot/expansion-juniors.party). Sol is out until its budget resets, so Victor extended the Badge 7 arrangement: Claude reserves the IDs and wires this batch, and Sol audits the IDs and wiring and gives the balance sign-off afterward ([why](../badge7/ZONING.md#id-reservations)). Neon is researching the native multi-floor assemblies for the tower in `.local/qa/neon-badge8-tower-research/`. Rows marked **Sol** keep the current curve drafts until Sol's audit.

**Order on the main journey (unchanged):** Corwin → Signal Tower (receiver reset, Pell's survey) → Highmoor's east gate → Cloudstep Path → Coldrun Village → Petra. The curve already counts the tower crew and Cloudstep before Petra ([curve](../pilot/EXPANSION_CURVE.md)).

**Save safety in this batch.**
- The tower keeps its map ID, its door cells and Highmoor's warp 2. The two new floors are new maps.
- Cloudstep grows only to the east, so columns 0–41 keep their coordinates. Only the Cloudstep ↔ Coldrun seam moves, and Coldrun's own coordinates don't change.
- The Coldrun Gym juniors sit in the existing 21 × 18 Gym, and no walkable cell changes.
- Two saved positions need a check: an old save inside today's tower room, and an old save on Cloudstep's old east exit (x 36–41, rows 8–9). Both are in the [checks](#checks).

## Signal Tower (three floors, Highmoor Town)

Today it's one 16 × 12 room, `gTileset_Building` + `gTileset_Lab`. Pell stands at (11, 6), the receiver reset is the sign at (8, 5), with a `setmetatile` when it's lit, and the receiver log is at (4, 6). The [expansion plan](../EXPANSION_PLAN.md#story-dungeons) wants a storm climb to the receiver reset and Pell's survey.

| Item | Plan |
| --- | --- |
| Maps | **1F:** today's map ID, re-laid out as the lobby. **2F** and **3F** are new. Each floor is about 16–22 × 12–16. Claude picks the size and the tileset pair after Neon's research. The current Building + Lab pair is the default, so that no new tileset needs registering. |
| Floors | **1F, lobby and storm desk:** the door, the crew desk, the receiver log and stairs up. **2F, equipment floor:** generator racks and cable runs. Storm damage shows as a sparking panel, a leaking window and pushed-aside crates. The route to 3F goes around them, not through them. **3F, receiver room:** the receiver console, Pell and the watch record. A window row shows the storm. |
| Stairs | The stairs on each floor sit at the opposite end from the floor's arrival point, so every floor is a short walk with the crew on it, and no stair is stacked above another. Each stair returns the player to the same floor they left. |
| Gate | Before the Summit Badge, a crew member at the 1F stairs turns the player back: "Corwin's orders, nobody goes up in this storm." That replaces today's "ask Corwin" reset line. With the badge, the stairs open. The existing flags `FLAG_MERIDIAN_HIGHMOOR_SIGNAL` and `FLAG_MERIDIAN_HIGHMOOR_SURVEY` don't change. |
| Story | Pell moves to 3F with the receiver. The reset console, its lit-state `setmetatile` and the survey handoff move with him, word for word. The receiver log stays on 1F, and its watch-record text still switches after the survey. Highmoor's east gate still needs the badge and the survey. |
| Crew | **6 trainers**, two per floor, from the curve drafts: Corvisquire/Electrike Lv. 32 up to Magneton/Corvisquire Lv. 35. **Two are required:** the 1F stair guard (after the gate opens) and one on 2F's lane to the stairs. The other four stand in visible side bays, each with room to pass. The crew are Highmoor's storm-watch staff and Bird Keepers testing the player before the climb. They are not Sluice. The story doesn't put Sluice here, and I'm not adding it. **Sol:** the final teams, and the classes for the two required trainers. |
| Items | One visible item on 2F in a side bay, plus one hidden item on 1F. **Sol:** which items. |
| Exterior | Highmoor's tower door at (27, 10) stays. Claude checks that the exterior reads as a tall tower from the approach. Any exterior touch-up is a Highmoor layout change with a re-walk and a re-score, and it moves no cell. |
| Music | Mt. Pyre's summit theme on all three floors, as now ([architecture](../TECHNICAL_ARCHITECTURE.md)). |

## Cloudstep Path (route, Highmoor Town → Coldrun Village)

Today it's 42 × 25, General + Sootopolis. The trail leaves Highmoor west at rows 11–12, passes the wind shelter and the two ash-white terraces, and exits east at rows 8–9. It has two trainers: Tess, who is required, and Runa. Emerald's mountain approach, Route 120, is about 40 × 100 with 8+ trainers.

| Item | Plan |
| --- | --- |
| Map | 42 × 25 → **about 84 × 25**, with the new columns on the **east**, like Copperline. Columns 0–41 keep their coordinates. The shelter, the terraces, Tess, Runa and all three signs stay where they are. The east sign moves to the new east end, and its text doesn't change. |
| Seams | The `left` seam with Highmoor stays the same. The `right` seam moves to the new east edge and leads to Coldrun, with a new offset. Coldrun's coordinates and its other connections don't change. Today's east exit (x 36–41, rows 8–9) becomes ordinary trail. |
| Landmark | **The snow line.** The new half climbs from grass into snow, with a switchback stair and a signed ridge cairn at the top looking down on the Coldrun reservoir. |
| Layout | One main trail east that rises in two steps. Optional pieces: Yara's short shelter turnout with a visible return, and a grass pocket beside the trail. Every branch comes back to the same trail. |
| Trainers | **8 in total.** Tess stays required and Runa stays optional. Add **Siv, required**, on the public trail just past the snow line. Add **Yara, optional**, at the turnout. Add four more optional trainers from the curve drafts: Snover/Swinub Lv. 34 up to Snover/Staraptor Lv. 37. **Sol:** the final teams and classes. |
| Items | One visible item at the cairn and one hidden item. **Sol:** which items. |
| Wild | The new grass shares Cloudstep's existing table. The snow half gets a **snow table**, with Snover, Swinub and Vanillite at the curve levels. **Sol:** the exact table. It's the habitat-appropriate home for the Ice species already in the plan. Sol's optional **Machoke foothill pocket** (Lv. 37–39, a Fighting answer before Petra) is a balance call, and Sol decides it at the audit. I'll place the grass pocket either way, so the decision doesn't move any cells. |
| North star | Claude redraws Cloudstep's longer footprint on the [peninsula map](../maps/meridian-region-plan.svg). The coastline doesn't change. |

## Coldrun Gym juniors

- Skye stays. Add **4 optional juniors**: Elsie, Neve, Ross and Vail, which makes 5. That meets the 4–5 target for Gyms 6–8. Their teams come from [`expansion-juniors.party`](../pilot/expansion-juniors.party), with Vail at Lv. 37.
  - **Sol:** Sol's [late-Gym note](../pilot/late-gyms/README.md#summit-badge-to-petra) proposes Vail at Lv. 39. That's a balance call for Sol's audit.
- Claude places the juniors in bays the player can avoid, inside the existing 21 × 18 Gym.
  - Both intake signs stay reachable without a forced fight.
  - The open winter crossing keeps a clear path to Petra.
  - The guide at (13, 15) gets a line that points out Fighting and Electric for the Gym.
  - No walkable cell changes.
- **Not in this batch:** Sol's Brick Break TM at Mina's counter. It changes matchup options, so it waits for Sol's balance call.

## ID reservations

Victor extended the Badge 7 arrangement, so Claude reserved these on 2026-11-24 as the next append-only IDs. Each one was checked as unused in the prepared engine and the patch at `367af47`. Sol audits them after its reset.

| Map | Group 75 index | Layout |
| --- | ---: | ---: |
| Signal Tower 2F | 93 | 879 |
| Signal Tower 3F | 94 | 880 |

The tower's 1F keeps `MAP_MERIDIAN_SIGNAL_TOWER` and its layout.

| Trainer | ID | Permanent defeat flag |
| --- | ---: | --- |
| Tower 1F stair guard (required) | 960 | `0x4B8` |
| Tower 1F crew | 961 | `0x4B9` |
| Tower 2F lane (required) | 962 | `0x4BA` |
| Tower 2F crew | 963 | `0x4BB` |
| Tower 3F crew A | 964 | `0x4BC` |
| Tower 3F crew B | 965 | `0x4BD` |
| Cloudstep Siv (required) | 966 | `0x4BE` |
| Cloudstep Yara | 967 | `0x4BF` |
| Cloudstep draft A | 968 | `0x4C0` |
| Cloudstep draft B | 969 | `0x4C1` |
| Cloudstep draft C | 970 | `0x4C2` |
| Cloudstep draft D | 971 | `0x4C3` |
| Coldrun Gym Elsie | 972 | `0x4C4` |
| Coldrun Gym Neve | 973 | `0x4C5` |
| Coldrun Gym Ross | 974 | `0x4C6` |
| Coldrun Gym Vail | 975 | `0x4C7` |

`TRAINERS_COUNT_EMERALD` becomes 976, which is still under the bank limit of 1016. Defeat flags come from the second Meridian bank (`0x493 + id − 923`).

| Flag purpose | ID |
| --- | --- |
| Tower 2F item | `0x27A` |
| Tower 1F hidden item | `0x27B` |
| Cloudstep cairn item | `0x27C` |
| Cloudstep hidden item | `0x27D` |

Existing flags are reused unchanged: `FLAG_BADGE07_GET`, `FLAG_MERIDIAN_HIGHMOOR_SIGNAL`, `FLAG_MERIDIAN_HIGHMOOR_SURVEY` and `FLAG_BADGE08_GET`.

## Checks

- **Signal Tower:**
  - the door in both directions, and every stair in both directions;
  - the gate before the badge, and an old save inside today's room before and after the reset and the survey;
  - the reset, the survey, and Highmoor's east gate after Continue;
  - every crew sight line, with a clear lane past each optional trainer.
- **Cloudstep Path:**
  - both seams in both directions;
  - an old save on the old east exit (x 36–41, rows 8–9) and one on Coldrun's west edge;
  - the turnout and its return;
  - the snow-table encounters.
- **Coldrun Gym:**
  - each junior's sight line;
  - both intake signs and Mina's log flow;
  - the path to Petra with every junior unbeaten;
  - a loss and a win, then Continue on the deck.
- **Pacing:** earned runs for all three starters with Exp. Share off and on, starting from the after-Corwin saves in `.local/qa/neon-badge7-pacing/`. Log starter parity at turn one of the two required crew fights, Siv, Tess and Petra. Run the shortest route first.
- **Standard checks:** the validator, Gen 9 legality, the assembly scan, and Claude's mGBA walk with scores for every changed map.
- **Order:** the tower first, because it's on the story path and holds the save question. Then Cloudstep, then the Gym juniors, all on shared fixtures.

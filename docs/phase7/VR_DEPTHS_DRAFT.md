# Victory Road Depths (draft, 2026-12-07)

Status: draft only. Vic picked option 2 (add a third floor) on 12-07 and asked for a draft tonight. Nothing is built or wired.

## Why

Our Victory Road is two cave floors (1F 40x36, Upper 40x30) with 5 trainers. Emerald's is three floors (1F 46x45, B1F and B2F 46x31) with 16 trainers plus Wally. With Victory Strait we reach 9 trainers to Emerald's 17. A third floor brings the cave to Emerald's shape without padding the existing floors.

## Where it goes

Today: Victory Strait -> VR 1F -> (16,3) cave mouth -> Headland Ledge -> VR Upper -> League Gate.

Draft: VR 1F -> **VR Depths** -> Headland Ledge.

- VR 1F warp at (16,3) changes destination from Headland Ledge to VR Depths. Its slot order stays the same.
- VR Depths gets two warps: an entry ladder back to VR 1F, and an exit cave mouth to Headland Ledge.
- Headland Ledge warp 0 changes destination from VR 1F to VR Depths.
- New map ID and layout ID are appended to the end of their groups, so saves keep working (release-candidate rule).
- Both directions have to be checked: walking back from Headland Ledge must land in the Depths, not 1F.

## Layout idea

46x40, Emerald Victory Road B1F tiles (same cave tileset as our 1F and Upper). It's a lower cave where Victory Strait seeps in from above.

- **Landmark:** an underground lake in the middle, fed by a thin waterfall from the ceiling crack, the same water as the Strait. You can see it from the entry ladder, so the goal is clear.
- **Route:** the main path loops around the lake on a raised rock shelf (ledges and stairs like Emerald B1F). You go down the west side, cross the south end and climb the east side to the exit in the northeast.
- **Surf side path (optional):** Surfing across the lake reaches a small island with an item and one trainer, then returns to the main shelf. Surf is fine (no Cut or Rock Smash style blockers, per Vic).
- **No field-move blockers** on the main path.

```
  0         1         2         3         4
  0123456789012345678901234567890123456789012345
0 ##############################################
1 ##..H.......#######################.......X..##   H = ladder up to VR 1F
2 ##..........#######################..........##   X = exit to Headland Ledge
3 ##...T1.....###....waterfall....###....T6....##
4 ###=====....###......||.........###...=====..##   = = ledge (one way, down)
5 ###.........###....~~~~~~.......###.........###
6 ###...........#..~~~~~~~~~~.....#...........###
7 ####....T2.....~~~~~~~~~~~~~~..........I2..####
8 ####..........~~~~~~ii~~~~~~~.............#####   i = island (item + T7)
9 #####.........~~~~~~iT~~~~~~~.......T5....#####
0 #####...I1.....~~~~~~~~~~~~~...............####
1 ####...........~~~~~~~~~~~~.................###
2 ####.....=====..~~~~~~~~~~..........=====...###
3 ###..T3.............................T4.......##
4 ###..............S.......................S...##   S = stairs
5 ##############################################
  (rows 16-39: second, wider lower gallery under the shelf, same idea,
   drawn properly in the real composition)
```

This is a direction sketch, not a tile map. The real layout gets composed with Emerald's native cave assemblies and has to pass the map standards (8/10 or better in every category) before it's wired.

## Trainers (draft)

Six trainers on the main path and one on the island, so Strait plus the cave reach 16, about Emerald's count. Levels fit between Vane (61, Drowned Gauge B2F) and the rival at the League Gate (64).

| # | Spot | Class | Team (draft) | Levels |
|---|---|---|---|---|
| T1 | first shelf | Cooltrainer | Gallade, Hippowdon, Starmie | 58/58/59 |
| T2 | west shelf | Black Belt | Hariyama, Conkeldurr | 59/59 |
| T3 | southwest | Psychic | Gardevoir, Bronzong, Reuniclus | 58/59/59 |
| T4 and T5 | southeast pair | Cooltrainer twins (double battle) | Salamence, Garchomp + Milotic, Kingdra | 59/59 + 59/59 |
| T6 | by the exit | Expert | Aggron, Tyranitar, Excadrill | 59/60/60 |
| T7 | island (Surf) | Swimmer | Lapras, Gyarados | 59/60 |

All species and levels are placeholders. Final teams go through the regional dex and Gen 9 legality check, and Vic owns the numbers.

## Items (draft)

- I1: Full Restore (west shelf)
- I2: Max Elixir (east shelf)
- Island: Rare Candy
- One hidden Max Revive by the waterfall

## Level curve after Petra (flag for Vic)

Raising the Badge 7 to 8 stretch (FB53) left the League approach lower than what comes before it:

| Area (in order) | Levels now |
|---|---|
| Petra | 51-56 |
| Rival, Crown Landing | 55-58 |
| Coldrun Pass | 44-48 |
| Hush Trench | 44-47 |
| Drowned Gauge | 47-48 |
| Vane | 61 |
| Victory Strait | 47-51 |
| VR 1F, Headland Ledge, Upper | 50-53 |
| Rival, League Gate | 61-64 |

Proposed when the Depths are built (Vic decides): Coldrun Pass 53-55, Hush Trench 54-56, Drowned Gauge 56-58, Strait 56-58, VR 1F and Upper 57-60, Depths as above. That gives a steady climb from Petra (56) through Vane (61) to the rival (64).

## Work order when Vic says go

1. Compose the Depths layout (Claude), render it and score it against the map standards.
2. Register the map and wire warps, trainers and items (Sol's lane, or Claude if Sol is out).
3. Trainer teams, then the curve pass above, both with Vic's numbers.
4. Build, check both warp directions, smoke, carry-over on Vic's save, guide rebuild and sweep.

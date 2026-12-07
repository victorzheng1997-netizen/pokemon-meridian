# Victory Road Depths (draft, 2026-12-07)

Status: BUILT in FB56 (Vic approved 12-07). Map `MeridianVictoryRoadDepths` (ID 177, layout 945). Changes from this draft: trainer names are Darien, Osric, Kane, Vesper, Elin & Tal (the double), Halvard and Nerissa; the under-bridge item is a Max Ether; facings were set so no sight line hits a rock; the shore pair blocks the south shore together; Halvard faces the bridge. Score and evidence in MAP_AUDIT "Claude review: FB56 Victory Road Depths". The text below is the original draft.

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

## Layout (composed draft, 12-07)

![VR Depths draft](img/vr-depths-draft.png)

46x36, composed with the same cave kit as VR 1F and Upper (`.local/qa/claude-vr-depths/cdepths.py`): native Emerald cave edges, the 1F pool assembly scaled up for the lake, the Upper door and entry mat. Not installed.

- **Entry:** mat at (10,34), bottom left, arriving from the VR 1F top door.
- **Main loop:** south hall, then north up the west passage, along the lake's west bank, east under the lake on the south shore, up the east column, stairs at (39,8-9) onto the high shelf, then west over a bridge (31-33,4-5) to the exit door at (28,1). The hall and the east column don't touch, so you can't skip the lake loop, and the exit can't be reached without the bridge.
- **Landmark:** a spring runs out of the north wall and drops over a three-wide waterfall into the lake (Emerald Victory Road B2F's waterfall and foam pieces, word for word). The lake's top edge steps down on the west side, and two rocks stand in the water. It's visible from the west passage.
- **Optional:**
  - the west high room (stairs at (6,8-9)) with a Full Restore;
  - the hall's east alcove with a trainer and a Max Elixir;
  - the channel under the bridge, walked from the lake's east bank, with an item at its north end (32,2), in the spirit of Emerald's under-bridge pickups;
  - Surf across the lake to the two pockets either side of the waterfall (Rare Candy west, hidden Max Revive east) and the swimmer on the water.
  All return the way they came.
- **Structure (v3, after Vic's "kinda bare"):** rock ridges split the west passage and the east column into two lanes each; a hall spur and a west-room pillar; the bridge channel through the high shelf.
- **Tile pass (v4, after Vic's "looks rough" and "bridge looks like its floating"):** the bridge now crosses a real canyon, with two-wide cliff walls down both sides of the channel and both ends resting on rock, as in VR 1F. Free-standing two-wide ridges (which drew as broken pillars) became low 3x2 mounds plus one rock mass between the west passage and the lake's west bank. The waterfall is flanked by rock instead of floor. The double wall between the east column and the hall alcove is a single wall row. Stray chamfers and two decorations that had opened rock cells were removed.
- **Checks on the draft:** all 728 land cells are reachable; both pockets only with Surf; the exit is unreachable if the bridge is blocked; no sealed pockets. Not yet done: invisible-wall scan, tile-pair scan, in-game walk, Neon's blind check, and a score.
- **Revised 12-07:** waterfall and spring added, the lake's top edge steps, and the map is 4 rows shorter so the bare rock along the bottom is mostly gone. Still to look at in mGBA: the spring's top edge against the wall, and the crystals beside the falls.

## Trainers (draft)

Species are all in the Meridian dex. Moves are left to the game's defaults (last four level-up moves) for the draft; Gen 9 legality check before wiring. Vic owns the levels.

| # | Spot | Class | Team | Levels |
|---|---|---|---|---|
| T1 | south hall | Cooltrainer | Gallade, Flygon, Starmie | 58/58/59 |
| T8 | hall alcove | Hiker | Golem, Aggron | 58/59 |
| T2 | west passage, left lane | Black Belt | Hariyama, Machamp | 59/59 |
| T3 | west bank | Psychic | Gardevoir, Bronzong, Claydol | 58/59/59 |
| T4 + T5 | south shore | Cooltrainer pair (double battle) | Salamence, Garchomp + Kingdra, Lapras | 59/59 + 59/59 |
| T6 | high shelf, east end of the bridge | Expert | Metagross, Tyranitar, Excadrill | 59/60/60 |
| T7 | lake (Surf) | Swimmer | Gyarados, Vaporeon | 59/60 |

With these, Strait plus Victory Road reaches 18 trainers (Emerald: 17).

## Items (draft)

- West high room (13,4): Full Restore
- Hall alcove (41,31): Max Elixir
- West pocket (18,13): Rare Candy
- East pocket (26,12): hidden Max Revive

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

Vic approved these numbers on 12-07 and they ship in FB55 without the Depths (Iven +9 too; Glacier rematch tiers shifted the same; the Vanillish swap done). Proposed: Coldrun Pass 53-55, Hush Trench 54-56, Drowned Gauge 56-58, Strait 56-58, VR 1F and Upper 57-60, Depths as above. That gives a steady climb from Petra (56) through Vane (61) to the rival (64).

Projected teams at those levels (same species, each trainer shifted by one amount per area: Coldrun Pass +9, Hush +10, Drowned Gauge +9, Strait +8, VR +7). Final numbers wait for Vic's post-Petra team (Vic 12-07: "adjust levels as we go").

| Area | Trainers at the proposed levels |
|---|---|
| Coldrun Pass | Bjorn 54/54, Freya 56/56, Ingrid 56/56/57, Magnus 55/55/56, Sander 53/53/54, Sigrid 54/55, double 54/54/55/55 |
| Hush Trench | double 55/56/56/56, Brea 56/56, Dane 55/55, Ebb 54/55, Kerr 56/56/57, Marris 56/56/57, Mira 55/56, Noam 56/56 |
| Drowned Gauge | Lenn 56/56/57, Nera 56/56, Carys 57/57, Pella 56/56, Tarn 57/57/57 |
| Victory Strait | Eda 56/56/57, Merrit 58/59, Naia 58/58, Tavis 55/57 |
| VR 1F, Ledge, Upper | Bram 57/57/58, Iris 58/58/59, Marl 57/57, Nell 57/58, Garran 59/60/60, Vera 58/59 |

Only one Pokémon would sit well past its evolution level: the Coldrun Pass double battle's Vanillish at 54 (evolves at 47). Swap it for Vanilluxe when this is built.

## Work order when Vic says go

1. Compose the Depths layout (Claude), render it and score it against the map standards.
2. Register the map and wire warps, trainers and items (Sol's lane, or Claude if Sol is out).
3. Trainer teams, then the curve pass above, both with Vic's numbers.
4. Build, check both warp directions, smoke, carry-over on Vic's save, guide rebuild and sweep.

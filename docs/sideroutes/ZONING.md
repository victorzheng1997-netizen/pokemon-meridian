# Reedwater Loop and Old Quarry Road zoning

Victor approved this batch on 2026-11-20. Old Quarry Road's west end branches from Lantern Tunnel and does not add a third cave mouth to Saltbloom Town. Victor declined Rock Smash: Meridian uses no Cut, Rock Smash or similar field-move obstacles, and Surf stays the only field move that opens new ground. [Mouth sketch](../../.local/qa/claude-gate/sideroutes/mouths.png)

Both routes are optional. Each opens at or after its approved badge and is traversable in both directions once open. No existing walkable cell becomes blocked, so no saved position needs migrating.

## Reedwater Loop (Reed Badge)

A marsh boardwalk south of Reedcross Village, built around an old weir with two fishing platforms. It's a parallel return between Tidetop Trail and Reedbud Town.

| Item | Plan |
| --- | --- |
| Map | New, about 76 × 22. Exact size comes with the layout handoff. |
| Tidetop Trail | (40–41, 30–31) change from trees to path at the south rim of the sandy flats. New `down` connection, offset 36. |
| Reedbud Town | (12–13, 27–31) change from trees to path at the west end of the south lane. New `down` connection, offset −60. |
| Loop connections | `up` to Tidetop, offset −36. `up` to Reedbud, offset 60. The Loop's top rows under Reedcross Village are solid trees. |
| Gate | A marsh warden stands in a one-cell boardwalk gate a few rows inside the Loop at each end and steps aside on the Reed Badge. There's no grass before either gate. |
| Content | 4 trainers (about Lv. 14–17, between Isla and Tilda), 2 visible items and 1 hidden item, a marsh land table, and Old Rod spots on both platforms |

## Old Quarry Road (Kiln Badge, opened from the Cinder side)

This is the stone haul road from the old quarry down to Cinder Quay's kilns. It runs along a terraced quarry face past an abandoned haul winch and stacked cut stone, with an overlook of the sea.

| Item | Plan |
| --- | --- |
| Map | New, about 56 × 24. Its south edge joins Cinder Quay's north edge at x 0–26. Kiln Road keeps x 27 and up. |
| Cinder Quay | (15–16, 0–1) change from trees to path. Cinder gains a second `up` connection. |
| Cinder gate | A quarry foreman stands in a gate just inside the road until the Kiln Badge. |
| West end | A haul-tunnel mouth leads to a new exit on the north wall of Lantern Tunnel's dig alcove, at about (19–20, 2): a ladder or a north-wall opening, appended as warp slot 2. |
| Latch | The tunnel exit stays latched until the player first arrives from the road side, and it reads as clearly closed before then. |
| Content | 5 trainers (about Lv. 18–21), 2 visible items and 1 hidden item, and a Rock/Ground land table. The foreman's reward is an ordinary item that Sol picks. |

## IDs and checks

- **Append-only IDs:** 2 maps, 9 trainers, about 6 item flags and 1 latch flag. Both gates reuse the existing Reed Badge and Kiln Badge flags.
- **Stable IDs:** Lantern Tunnel's current warp slots 0 and 1 keep their order. No existing warp, sign, NPC or seam moves.
- **Engine check:** confirm in mGBA that the Loop's two `up` connections both load.
- **Order:** Reedwater Loop and both of its mouths first, then Old Quarry Road and the tunnel exit, using the same fixtures.

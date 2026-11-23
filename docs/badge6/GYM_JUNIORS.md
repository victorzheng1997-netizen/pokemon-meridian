# Copperhold Gym juniors: placement handoff

This follows the [Badge 6 zoning](ZONING.md). The Gym layout (18 × 17, Building + MauvilleGym) **doesn't change**. Only three object events are added. The test-bay switch (8, 11), the gate at (8–9, 7–8) and the `FLAG_MERIDIAN_HALDA_TEST_BAY` flow are untouched.

The main route runs up columns 8–9: in from the door at (8–9, 16), past the switch at (8, 11), through the gate, then up to Halda at (8, 3). Every junior's sight line stays off those columns, so the player can reach Halda without a junior fight. The result is four juniors, one in each corner bay.

| Junior | Cell | Facing | Sight line | Bay |
| --- | --- | --- | --- | --- |
| Coil | (2, 13) | up | x 2, rows 12–9 | lower left |
| Luce (existing) | (13, 10) | unchanged | unchanged | lower right |
| Mica | (2, 3) | down | x 2, rows 4–6 | upper left, entered from the centre through (5–6, 3–6) |
| Ohm | (15, 3) | down | x 15, rows 4–6 | upper right, entered from the centre through (11–12, 3–6) |

- **Walkability:** all three cells are walkable today, and each sight line ends at a wall or pylon.
- **Upper bays:** you can only reach them after the gate opens, so Mica and Ohm are optional fights that come after the test bay. Coil is optional before it.
- **Sol:** the teams come from `docs/pilot/expansion-juniors.party` (Junior Halda Coil, Mica and Ohm), with the trainer IDs and flags reserved for the batch. The default sight range of 3–4 is enough. Claude checks each trigger in the mGBA walk.

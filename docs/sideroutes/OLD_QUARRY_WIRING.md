# Old Quarry Road gameplay handoff

Old Quarry Road is an optional route from Cinder Quay to Lantern Tunnel. It opens after the Kiln Badge. Group 75, map 76 uses layout 862 (56 × 27), General + Fallarbor, Route 113 music, and region map cell (9, 8). [Layout](OLD_QUARRY_LAYOUT.md) · [Zoning](ZONING.md) · [ROM and ELF](../../.local/qa/old-quarry-sol/candidate/)

ROM SHA-256 `898d989e4d3c6fddb9928d490a3b7fd4f1baba6b48475cef413119dbff2d17a3`.

## Connections and saves

| Approach | Edge or door | Connection | Arrival |
| --- | --- | --- | --- |
| Cinder Quay | (15–16, 0) | Up, offset −29, appended after Kiln Road | Quarry (44–45, 26) |
| Old Quarry Road | (44–45, 26) | Down, offset 29 | Cinder (15–16, 0) |
| Old Quarry Road | (11, 9), warp 0 | Haul tunnel | Lantern Tunnel (19, 3) |
| Lantern Tunnel | (19, 2), warp 2 | Haul tunnel, after unlatching | Quarry (11, 10) |

The foreman at (45, 22) and solid sign at (44, 22) leave eight grass-free approach cells reachable before `FLAG_BADGE03_GET`. With the badge the foreman moves to (46, 22). The first badge-qualified arrival from the quarry into Lantern Tunnel's new slot sets `0x26F`. The tunnel load script then replaces the solid slab `0x3637` with door `0x3214`, including after Continue.

Cinder opens four previously blocked cells at x 15–16, y 0–1. Lantern Tunnel's six arch cells start solid. The existing walkable cells, object IDs, and two original warp slots keep their positions and order. The quarry's fallback for invalid Continue coordinates is (44, 23). Valid old saves and pending warps use their saved locations.

## Events and availability

| Event | Cell | Registration |
| --- | --- | --- |
| Hiker Lorne | (9, 12) | Trainer 926, flag `0x496`, right 1. Geodude Lv. 19 and Roggenrola Lv. 18. |
| Camper Dene | (32, 12) | Trainer 927, flag `0x497`, left 3. Mudbray Lv. 19. |
| Picnicker Pia | (24, 16) | Trainer 928, flag `0x498`, left 3. Rockruff Lv. 18 and Numel Lv. 19. |
| Ruin Maniac Soren | (21, 10) | Trainer 929, flag `0x499`, down 3. Trapinch Lv. 20. |
| Hiker Marn | (43, 12) | Trainer 930, flag `0x49A`, down 2. Carkol Lv. 20 and Sandile Lv. 21. |
| Foreman's Super Repel | (46, 22) after the badge | Flag `0x26C`. |
| Revive | (23, 7) | Flag `0x26D`. |
| Hidden Stardust | (8, 16) | Flag `0x26E`. |

The native 12-slot land table uses rate 16 with Lv. 17–20 encounters and a 1% Trapinch slot. Each trainer can be bypassed. [Regional availability](../AVAILABILITY.md)

## Verification

- D-pad walks covered both Cinder north connections in both directions, the pre-badge gate, the no-badge and badge-held closed latch, the first quarry-side arrival, reverse travel, and the reopened door after Save and Continue. Both original Lantern Tunnel doors worked in round trips. [Gate and latch](../../.local/qa/old-quarry-sol/gate_and_latch.log) · [Original doors](../../.local/qa/old-quarry-sol/original_warps.log)
- All five optional trainers triggered on sight. Victories, repeat dialogue and defeat flags were checked with a disposable late-game party. The route to the haul tunnel bypassed all five. The Gen 9 trainer legality scan found zero problems. A natural wild encounter triggered in the quarry grass. [Battles](../../.local/qa/old-quarry-sol/battles.log) · [Legality](../../.local/qa/old-quarry-sol/legality.log) · [Wild encounter](../../.local/qa/old-quarry-sol/wild.log)
- All three rewards handled a full Items pocket, a successful retry, and a repeat Continue. [Reward checks](../../.local/qa/old-quarry-sol/rewards.log)
- The Opus harness replayed all ten Neon baseline saves, including four pending warps. Both Continues kept the exact coordinates, party, Bag, money and checked flags. The latch stayed closed, including on attempted entry from the two saves at (19, 3). [Run log](../../.local/qa/opus-quarry-saves/runs/candidate-898d989e/run.log)
- The validator passed 77 maps. Controller inputs opened all three quarry signs and the closed-latch message. The assembly scan flagged two forest tips at (46–47, 23) below the foreman pocket. Whole-map renders and controller captures cover the Cinder seam, steps, winch, cove, and both sides of the new doorway. [Validation](../../.local/qa/old-quarry-sol/validation.log) · [Assemblies](../../.local/qa/old-quarry-sol/assemblies.log) · [Renders](../../.local/qa/old-quarry-sol/rendered/) · [Walk](../../.local/qa/old-quarry-sol/scenes.log)

This slice exercises optional battles. Story pacing and the starter × Exp. Share matrix were outside its scope. Claude's independent scores follow this handoff.

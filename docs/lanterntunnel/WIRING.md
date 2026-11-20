# Lantern Tunnel gameplay handoff

Lantern Tunnel is an optional return route between Lantern Town and Saltbloom Town after the Shoal Badge. The installed and compiled layouts match all three [approved binaries](LAYOUT.md#binaries). The ROM SHA-256 is `041e5e5171dcaae4b6cd4211da2ee0f7340267933ef8b81e9d5773a4a5f3b1cf`. [ROM](../../.local/qa/lantern-tunnel-sol/candidate/pokeemerald.gba)

## Entries, events, and flags

| Map or event | Registration and cells |
| --- | --- |
| Lantern Town | Door (29, 5), warp slot 4, approached from (29, 6). West guard occupies the door until Badge 1 and uses local ID 5. |
| Saltbloom Town | Door (11, 5), warp slot 5, approached from (11, 6). East guard occupies the door until Badge 1 and uses local ID 4. |
| Both guards | Hide on `FLAG_BADGE01_GET` (`0x867`). Each explains the restriction before the badge. |
| Lantern Tunnel | Group 75 map 74, 40 × 15, General + Cave, Tidepool Cave border. Region map cell (6, 10). |
| West arrow | (4, 12), slot 0. Returns to Lantern (29, 6) facing south. |
| East arrow | (35, 12), slot 1. Returns to Saltbloom (11, 6) facing south. |
| Hiker Orlo | (20, 10), local ID 1, west sight 4, trainer 921, defeat bit `0x91E`. |
| Quarry worker | (17, 3), local ID 2, faces down and explains the rubble cut. |
| Super Potion | (4, 5), local ID 3, one-time flag `0x264`. |
| Hard Stone | (32, 3), local ID 4, one-time flag `0x265`. |
| Rock Smash rock | (36, 7), local ID 5, native Rock Smash and per-visit flag `0x13`. |

The two town event arrays append the guards and doors. The preexisting event entries, connections, warp indices, and town dimensions match the baseline. The tunnel border references Tidepool Cave's existing border file. I used the pinned engine's Rusturf Tunnel Rock Smash interaction and music cue. [Rusturf Tunnel map data](https://github.com/rh-hideout/pokeemerald-expansion/blob/79dd436920845ebc145577649de624f65298c209/data/maps/RusturfTunnel/map.json)

## Encounters and pacing

Orlo uses basic trainer AI with Geodude Lv. 10 (Tackle, Defense Curl, Rock Polish) and Steam Engine Rolycoly Lv. 11 (Tackle, Rapid Spin, Smack Down). The engine supplies their stats and RNG. The full trainer legality check passed with zero problems. [Legality log](../../.local/qa/lantern-tunnel-sol/legality.log)

The 12-slot cave table uses the stock land selector and encounter rate 10. Its Lv. 8–11 spread is Geodude 30%, Zubat 25%, Roggenrola 20%, Makuhita 14%, Rolycoly 10%, and Rockruff 1%. Rolycoly becomes available at Badge 1. mGBA produced five table species and a normal Great Ball catch of Lv. 9 Rolycoly. The 1% Rockruff slot passed static validation. [Availability](../AVAILABILITY.md) · [Wild catch](../../.local/qa/lantern-tunnel-sol/wild.log)

All six checks started from earned pre-Gemma saves from the [Reed pacing pass](../REED_PACING.md). Each beat Gemma, healed at Saltbloom Clinic, and triggered Orlo by stepping into (16, 10) from the west. All six won on their first attempt without wild training, and carried the trainer flag through re-entry and Continue. The table records each kickoff level pair and what changed on reaching Tidetop from two copies of the same earned Shoal Badge save.

| Starter and Exp. Share | Starter / party max versus Orlo | Orlo turns | Items | Tidetop level gain from the detour |
| --- | ---: | ---: | --- | --- |
| [Fennekin Off](../../.local/qa/lantern-tunnel-sol/parity-fennekin-off.log) | 12/12 | 6 | 1 Potion | Shellos 8 → 9 |
| [Fennekin On](../../.local/qa/lantern-tunnel-sol/parity-fennekin-on.log) | 12/12 | 3 | 0 | Fennekin 12 → 13, Wingull 9 → 10, Makuhita 11 → 12 |
| [Froakie Off](../../.local/qa/lantern-tunnel-sol/gates.log) | 13/13 | 3 | 0 | No level-ups |
| [Froakie On](../../.local/qa/lantern-tunnel-sol/parity-froakie-on.log) | 13/13 | 3 | 0 | Wingull 8 → 9 |
| [Turtwig Off](../../.local/qa/lantern-tunnel-sol/parity-turtwig-off.log) | 13/13 | 2 | 0 | No level-ups |
| [Turtwig On](../../.local/qa/lantern-tunnel-sol/parity-turtwig-on.log) | 13/13 | 2 | 0 | No level-ups |

Fennekin took the route with Shellos as the Rock counter. Its Exp. Share-off party won with Shellos at 5/33 HP after a Potion. Froakie and Turtwig used their own Water and Grass moves. The paired Tidetop branches won zero wild fights and held their other trainer progress. The haul road also allowed passage from Saltbloom to Lantern without starting Orlo's battle. [Fennekin On curve comparison](../../.local/qa/lantern-tunnel-sol/curve-fennekin-on.log) · [Westward bypass](../../.local/qa/lantern-tunnel-sol/gates.log)

## Save migration and verification

Lantern saves on (25, 2–5) move to (25, 6). Saltbloom saves from the [listed blocked cells](LAYOUT.md#saltbloom-town) move to (11, 6) or to (12, 6) for old x coordinates east of 13. The same mapping applies to pending coordinate Continue warps. The destination cells are outside the old footprints, so a re-save needs no additional flag.

- mGBA loaded all 30 affected coordinates from the prior ROM and the candidate, through both native saved positions and pending coordinate warps. Each result survived a native re-save and Continue with party, Bag, money, and story state preserved. Two unaffected cells supplied four controls across the same paths. [Lantern log](../../.local/qa/lantern-tunnel-sol/migration-lantern.log) · [Saltbloom log](../../.local/qa/lantern-tunnel-sol/migration-saltbloom.log)
- Real D-pad inputs checked both doors before and after victory against Gemma, both south-facing exits, both directions through the tunnel, and Orlo's repeat dialogue. Both item balls remained when the Items pocket was full and each granted one item after space was freed. Save and Continue retained both rewards. [Gate and warp log](../../.local/qa/lantern-tunnel-sol/gates.log) · [Rewards and casing log](../../.local/qa/lantern-tunnel-sol/items.log)
- The rubble blocked the cut without Rock Smash. A separate disposable fixture gave a compatible Makuhita the move and set the native third badge flag. The stock interaction removed the rock, the player crossed (36, 7) and (36, 8), and the rock returned after re-entry. [Rock Smash log](../../.local/qa/lantern-tunnel-sol/rock.log)
- All 75 maps passed the content validator. The assembly scan's Saltbloom hedge fragment at (28, 22) predates this pass. [Validator](../../.local/qa/lantern-tunnel-sol/validation.log) · [Native map renders](../../.local/qa/lantern-tunnel-sol/rendered/MeridianLanternTunnel.png) · [Assembly scan](../../.local/qa/lantern-tunnel-sol/assemblies.log)

The current story does not grant Rock Smash, so its unlock and acquisition were outside this pass. The detour comparison ended at Tidetop and did not replay the remainder of the Reed Badge route. Visual scoring is Claude's next review.

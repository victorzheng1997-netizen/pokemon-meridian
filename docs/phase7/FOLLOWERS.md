# Following Pokémon (Phase 7 piece 12)

Victor added this on 2026-11-30: the lead Pokémon walks behind the player, as in HeartGold and SoulSilver, with an Options toggle. Claude wrote this design and the scene audit (head dev, 2026-11-30). The build uses the pinned engine's own followers (`OW_FOLLOWERS_ENABLED`, `src/follower_helper.c`).

## Decisions

| Topic | Decision |
| --- | --- |
| Engine settings | `OW_FOLLOWERS_ENABLED TRUE`. Keep the native defaults: Poké Ball emergence, bobbing, and `OW_FOLLOWERS_SCRIPT_MOVEMENT`. Keep `OW_FOLLOWERS_COPY_WILD_PKMN` and `OW_FOLLOWERS_WEATHER_FORMS` off. Don't restrict species, met level or met location. |
| Toggle | Add an Options row, **FOLLOWER ON / OFF**, that works the same way as the Exp. Share row. It binds `B_FLAG_FOLLOWERS_DISABLED` to a confirmed spare permanent flag. A clear flag means on, so new games and old saves both start with followers on. Turning it off puts the follower away at once. Turning it on brings it out on the next step. |
| Sprites | **All 181 regional entries have native follower sprites.** So do the forms (Lycanroc, Shellos and Gastrodon), the gifts (Ditto, Manaphy, Phione, Lapras, Darkrai) and every Legendary, including the Battle Bond and Ash Greninja forms. Rayquaza is the only 64×64 sprite. Claude audited the species data on 2026-11-30. `OW_SUBSTITUTE_PLACEHOLDER` stays on as a safety net. |
| Scripted scenes | The engine already returns the follower to its ball on any `applymovement`, unless `FLAG_SAFE_FOLLOWER_MOVEMENT` is set. That covers the 45 `applymovement` scenes in 19 Meridian maps. The scripts don't need hand edits unless a test shows a problem. See the audit below for the cases the engine does not cover. |
| The Gauntlet | Followers stay out in the lounges, lobbies and the Exchange Corner. **They are put away during facility challenges**: the battle rooms, Pyramid floors, Pike rooms and Factory rooms. Rentals, party swaps and Pyramid darkness would otherwise show the wrong Pokémon or clip. Use a temporary hide, not the player's Options flag. |
| Safari Zone | **Off, as the engine already does it** (`GetSafariZoneFlag` in `UpdateFollowingPokemon`). The first draft of this design said followers stay out. The engine's own rule is simpler and matches the Safari's ball-only play (Claude, 2026-12-01). |
| Follower chat lines | The engine has location lines bound to Hoenn maps that never fire here. Remap them to Meridian places (table below). Keep the generic lines (weather, types, Marts, Victory Road music) as they are. Drop the boat lines, because the ferry has no on-board map. |

### Follower lines remapped

| Engine line | Hoenn condition | Meridian condition |
| --- | --- | --- |
| "…is staring straight at the POKéMON LEAGUE." | Ever Grande City | `MeridianLeagueGate` |
| "…staring intently at the mountain peak." | Route 112 | `MeridianCloudstep` and `MeridianColdrunPass` (`orFlag`) |
| "Sniff sniff, something smells good!" | Route 117 Day Care | `MeridianClayturnDayCare` |
| "…very interested in the bicycles." | Mauville Bike Shop | `MeridianCopperholdBikeShop` |
| Machine lines | New Mauville, Stern's Shipyard | Copperhold Relay HQ 1F and B1F, Signal Tower 1F–3F |
| Cold lines | Shoal Cave Ice Room | `MeridianColdrunIcehouse` |
| "…a flower petal on its face!" | Route 117 | `MeridianReedbud`, for the nursery beds |
| Dragon growl | Sky Pillar | Victory Strait's map section, where Rayquaza descends |
| Fear lines (non-Ghost) | Mt. Pyre map section and music | Drowned Gauge map section and its music |
| Rustling leaves | Petalburg Woods | Sedge Flats map section |
| Boat lines | Lilycove elevator (an odd native binding) | Removed |

## Scene audit (Claude, 2026-11-30)

Covered natively by `applymovement`. Test each once:
- **Player-moving scenes (9 in 7 maps):** Breakwater (rival intro), League Gate (two), League Champion walk-in, Hall of Fame walk (two), Route 17 Farwater Shoals and Route 16 Ferry Run (both `ride_water_current`), and Signal Tower.
- **Other `applymovement` maps:** Bellmouth Sluice 2F, Cinder Shed, Copperhold Relay HQ B1F, Copperline, Crown Landing, Drowned Gauge B2F, League Lobby, Reedbud Pump House, Salvage Rig, Sedge Flats, Victory Strait and Wrackford.

Not covered by `applymovement`. Check each one specifically:
- **Scripted warps:** the Clay Ridges gate entry `warp` and the Pit Ponds `warpdoor` exit, plus the ferry `warpsilent` both ways between Crown Landing and Gull's Rest.
- **Custom specials:**
  - `MeridianPlayRayquazaDescent` (Victory Strait), with Rayquaza as the 64×64 follower afterwards;
  - the survey encounter and moonlight specials;
  - `StartRegiBattle`;
  - `EnterSafariMode` and `ExitSafariMode`;
  - `SpawnCameraObject` and `ShakeCamera`;
  - `GameClear` and `SetChampionSaveWarp`.
- **Party changes:** the follower must update after `ReducePlayerPartyToSelectedMons`, `LoadPlayerParty` and `SavePlayerParty` (Gauntlet and League), after a Day Care deposit or withdrawal, after a PC box swap, after a trade, and when the lead faints.
- **Native scripts patched by Meridian:** the Battle Frontier rooms, Route 102–134 and Rustboro `scripts.inc` edits in `patches/meridian.patch`. Grep them for `setobjectxy` and player movement that doesn't use `applymovement`.
- **Movement systems:** doors (including the Clay Ridges lodge intercept), ledges, Surf on and off, the Mach Bike, Fly out and landing, warp pads, Dig and Escape Rope, and whiteout.
- **Busy maps for sprite and VRAM load:** Crown Landing Market, the League Lobby and Gull's Rest Harbor.

## Tests (mGBA, built ROM)

- Every scene and system in the audit with followers on, plus a sample with them off.
- Toggling in both directions in the field. Old saves load with followers on. Repeat Continue and pending warps on any map with a changed script.
- A large sprite (Rayquaza) and a small one through a door, along a ledge and in a one-tile corridor.
- Each remapped chat line fires on its map.
- The Gauntlet hide in a facility room, and that the follower comes back in the lobby.

## As built (Claude, 2026-12-01)

- **Patch:** four engine files, appended to `patches/meridian.patch`.
  - `include/config/overworld.h`: `OW_FOLLOWERS_ENABLED TRUE`, and `B_FLAG_FOLLOWERS_DISABLED` set to `FLAG_SYS_CAVE_BATTLE` (`0x899`), a formerly unused R/S debug flag next to DexNav's `0x897`/`0x898`. A set flag means OFF.
  - `src/option_menu.c`: a **FOLLOWER ON / OFF** row after EXP. SHARE, on the in-game Options only, like Exp. Share. The row height drops from 14 to 12 pixels so the nine rows and CANCEL fit the existing window.
  - `src/event_object_movement.c`: `IsMeridianGauntletChallengeMap()` keeps the follower in its ball on the 22 Frontier challenge maps (battle rooms, corridors, pre-battle rooms, Pike rooms, Pyramid floors and top, and the Tower elevator and multi rooms). Lobbies, lounges and the Exchange Corner are unchanged.
  - `src/follower_helper.c`: the Hoenn-bound chat lines are remapped as in the table above. The boat line stays bound to Lilycove's elevator, which can't be reached, so it never fires.
- **mGBA** (`.local/qa/claude-p7-followers/`):
  - An old Hall of Fame save loads with the follower out.
  - Options OFF hides it at once. ON brings it back on the next step. OFF survives in-game Save and Continue.
  - The Options frame fits all nine rows.
  - The Day Care chat line fired ("Sniff sniff, something smells good!").
  - The Gauntlet guard probe: the follower is out in the Tower Lobby, Lounge 1 and the Exchange Corner, and stays in its ball in the Tower Corridor, Pyramid Floor, Factory Pre-Battle Room and Pike Three-Path Room.
  - A door exit from the Day Care to Clayturn keeps the follower.
- **Merged on main 2026-12-01 over DexNav (19e986d), ROM `c0ea6d23`.** All the checks above re-ran green. Sol's DexNav `giver`, `blocks`, `detector` and `chain` checks also passed with followers on (`.local/qa/claude-p7-dexnav-regress/`).
- **Neon's scene walk (2026-12-01, ROM `c0ea6d23`): 34/34 PASS** (`.local/qa/neon-p7-followers/REPORT.md`).
  - **Scenes and warps:** every story scene, scripted warp, current, the ferry both ways, and the Rayquaza descent.
  - **Specials:** Rayquaza as a 64×64 follower (outdoors, and correctly absent indoors), a Regi battle start, the moonlight survey, and Safari entry and exit.
  - **Movement:** Surf, the Mach Bike, a ledge, Fly, Escape Rope and whiteout.
  - **Party changes:** a fainted lead, Day Care, a PC swap and a trade all update the follower straight away.
  - **Busy maps:** clean.
  - **Starred cases with followers OFF:** all pass.
  - **One finding not caused by followers:** the Gull's Rest Harbor ferry object can't be talked to from the dock (an elevation mismatch). It's sent to Sol.

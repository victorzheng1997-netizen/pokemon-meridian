# Vic's playthrough notes (piece 30)

The fix-pass queue from Vic's unguided RC1 run. RC1 is ROM `938508d4`. Each fix build must replay the RC1 fixtures in `.local/rc1/saves/` and Vic's own save.

## Batch 1: 2h15m, up to Gym 1 (Froakie, Lv. 15 at Gemma)

| # | Note | Owner | Class | Status |
| --- | --- | --- | --- | --- |
| 1 | Seabell: the lab looks like a normal house; make it read as a lab | Claude (map) | should-fix | layout done `77c95009`: Slateport museum block, door kept at (17,6) |
| 2 | Seabell: give the rival a house; the town has only 2 buildings. Maybe add another building | Claude (map) + Sol (new interior, warps) | should-fix | layouts done `77c95009`: rival house (11,7) + cottage (23,7, Chartard trader); Sol wiring |
| 3 | Backstory for the player and the rival | Vic picked A (harbor kids); Sol drafts, Claude edits | story | FB2 `befcb5d1` (Desktop `9127bb64`) |
| 4 | Rival's opening Rockruff Lv. 4 → Lv. 5 (`TRAINER_MERIDIAN_MARIN_OPENING`, `..._TERN`) | Sol | should-fix | FB1 |
| 5 | The rival vanishes after the first battle and the directions; make them walk out | Sol | should-fix | FB1 |
| 6 | Aunt June's heal at home gives no sign; add a fade, the heal jingle and a line | Sol | should-fix | FB1 |
| 7 | Prof. Larch needs a better reason to send the player out | Vic picked A; Sol drafts, Claude edits | story | FB2 `befcb5d1` |
| 8 | WASD + Q/E keys: already saved in Vic's mGBA config (`~/.config/mgba/config.ini`, `QT_K`); the friend's launcher should set the same keys when it has no config of its own | Claude (launcher) | release package | open |
| 9 | Centers skip the nurse's Poké Ball machine animation. All 15 clinic nurse scripts are custom `HealPlayerParty` + fanfare | Sol (script) + Claude (machine metatile, if a layout needs one) | should-fix | FB1 |
| 10 | Friend's request: a first-town NPC trades a shiny Charmander nicknamed "Chartard" for any Pokémon, with no 1.5× traded-EXP bonus. Charmander isn't in the game yet, so the line goes into the dex | Sol | new content | Vic approved; FB1 `1e6b3d30` |
| 11 | Invisible blocks: tiles that look walkable but aren't. Full collision scan | Claude | should-fix | early game done `35ea6b38` (scan in `.local/qa/claude-gate/fb1/`); rest of the game in later builds |
| 12 | More towns and routes? | Vic | scope | shelved until after the run (Vic) |
| 13 | No Poké Ball throw or send-out effect when a battle starts | Sol (investigate) | should-fix | FB1 |
| 14 | Gym 1 too easy: juniors Lv. 8–10, Gemma's ace Lv. 14 (Rockruff); Froakie Lv. 15 | Sol (balance, rerun the starter batches) | should-fix | FB1: Gemma 14/15/17, juniors 12–13 |
| 15 | Screenshots: bad tile placement in the home (floating console, cut cabinet) and Saltbloom (plaza grass edge against sand) | Claude | bad tiles | fixed: home interior (and 3 cloned houses) `77c95009`; Saltbloom plaza edge `35ea6b38` |

FB1 (`c1dbff0b`) and FB2 (`9127bb64`, story only) are installed on Vic's Desktop with his save carried over. Gym 2 (Isla 16/16/18) is unchanged until Vic reports on it.

## Batch 2 (open)

| # | Note | Owner | Class | Status |
| --- | --- | --- | --- | --- |
| 1 | Reedbud: Vic couldn't tell how to lower the plank. Bess stands at (18,15), right in front of the sluice wheel (bg event at (18,14)), so the wheel reads as something on her head. Move Bess off the wheel's column and make the wheel read clearly. Vic also wants a sound effect when the wheel turns and the plank drops | Sol (Bess's coordinates, spin, sound) + Claude (wheel tile) | should-fix | Vic said go. Wheel tile done `c6559d4a`, Sol finishes it in FB3 |
| 2 | The Sluice crew share the male Sailor portrait (women too), and Vane is the stock Gentleman. Vic picked one look for the whole game: Aqua grunt M/F for the crew, Aqua Admin M for Rusk and Archie for Vane, with no on-screen "Aqua" text | Sol | should-fix | Vic approved, FB3 (Sol) |
| 3 | Reedbud's "old drum" is a pot on a grey market square: it doesn't look like a drum, and the square doesn't match the deck | Claude (tile) + Sol (text) | should-fix | Pot on the deck `8412454c`; Sol renames it the gauge housing, with the drum inside, in FB3 |
| 4 | Invisible walls are still around (near Reedbud). Scan every map | Claude | should-fix | Whole-game walk scan (`.local/qa/claude-gate/walls/`); fixes in `6c3989c2`, including the Reedwater Loop bridge and docks; in FB3 |
| 5 | Trainers too easy: raise levels 2–3, and give mid-game trainers more than one Pokémon (a Reedbud Sluice worker had a single Lv. 13 Machop) | Sol (balance), Claude reviews | balance | Vic approved FB4: +2 for ordinary trainers and +3 for leaders, rival and bosses after Badge 1; at least 2 Pokémon from Badge 1 and 3 in required fights from Badge 4; job-themed Sluice teams; legal moves and berries for key fights only (leaders, rival, bosses, Elite Four, Champion), per Vic; one optional Sluice double battle. Veteran mode deferred. Slice A (Reedbud to Cinder Quay) first. Vic set Isla's ace at Lv. 20 (12-03), between the +3 trial (21) and the Lv. 19 fallback. **FB4 (Slice A, ROM 557dcf20, source 061e8bd5) installed 12-03**: Isla 17/16/20, Tilda 23/23/25/26 (the Lv. 26 fallback), Sedge rival plus Kirlia, Bea and Len double; Vic's save carried over. **FB5 (Slice B, ROM 54eb86df, source f9be7624) installed 12-03**: 87 of 281 trainers from Kiln Road to the Champion got extra Pokémon, everyone has at least 2, and the 22 required fights have at least 3. The rival's Gardevoir is in Crown and League Gate for both rivals, and in the VS Seeker Dock, Glacier and Champion tiers. Vic's save carried over. Per Vic, the balance batches were cancelled: he tests the levels in play. **FB6 (ROM 9f799f39, source 38b8af0a) installed 12-03**: per Vic ("I want varied"), the 34 added Wingull became distinct Pokémon that fit each trainer, at the same levels; the Foghorn VS Seeker Dock/Glacier teams got +2, and Eno got a second Pokémon. Vic (12-03): the added Pokémon feel under-levelled. Almost all of them sat 2–5 levels below the trainer's team. Vic's rule for **FB7**: each added Pokémon matches the trainer's lowest original Pokémon, never above the ace (Sol). **FB7 (ROM 6c28f32b, source 28bb22fe) installed 12-03**: 88 add-on slots raised (Noll's Wingull 12→16, Etta 12/13→16, Mallow's Lotad 12→Lombre 15, Kit's Geodude 20→Graveler 25); 14 evolved at the new levels. Vic's newest save (25c42c2a) carried FB6→FB7 |
| 6 | Clipping: the player's torso is hidden on the Reedwater Loop bridge and docks (FB3 regression from levelling them to height 3) | Claude | bug | Fixed in `741b1ba1`: original heights restored, plus four step-up cells; ships in FB4. A game-wide check (`.local/qa/claude-gate/walls/clipcheck.py`) lists about a dozen head-under-object spots (Coldrun and Victory Road pool rims, the Cinder Quay stall, the Wrackford boat, fence posts and others) for an mGBA-verified polish pass |
| 7 | The rival's Rockruff evolves at 25, so the Sedge Flats fight (Rockruff Lv. 21 ace) may feel easy | Sol (Slice A), Claude reviews | balance | Vic chose a second ace: Kirlia Lv. 21 (Psybeam, Draining Kiss, Hypnosis, Disarming Voice) at Sedge Flats, and Rockruff swaps Rock Throw for Rock Tomb (TM); it becomes Gardevoir (Lv. 30 at the docks) on every later rival team in Slice B |

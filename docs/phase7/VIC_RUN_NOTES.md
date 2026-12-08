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
| 8 | WASD + Q/E keys: already saved in Vic's mGBA config (`~/.config/mgba/config.ini`, `QT_K`); the friend's launcher should set the same keys when it has no config of its own | Claude (launcher) | release package | Done: built 12-05 (`e13b8dcf`), tested 12-06 on the installed launcher. A fresh Mac gets Vic's keys; existing mGBA settings are kept and the keys added; a player's own keyboard setup is never touched. The written section matches Vic's working config key for key, and mGBA 0.10.5 reads `~/.config/mgba` on macOS. START HERE lists the keys. The whole-zip test on a clean Mac stays with piece 35 |
| 9 | Centers skip the nurse's Poké Ball machine animation. All 15 clinic nurse scripts are custom `HealPlayerParty` + fanfare | Sol (script) + Claude (machine metatile, if a layout needs one) | should-fix | FB1 |
| 10 | Friend's request: a first-town NPC trades a shiny Charmander nicknamed "Chartard" for any Pokémon, with no 1.5× traded-EXP bonus. Charmander isn't in the game yet, so the line goes into the dex | Sol | new content | Vic approved; FB1 `1e6b3d30` |
| 11 | Invisible blocks: tiles that look walkable but aren't. Full collision scan | Claude | should-fix | early game done `35ea6b38` (scan in `.local/qa/claude-gate/fb1/`); rest of the game in later builds |
| 12 | More towns and routes? | Vic | scope | shelved until after the run (Vic) |
| 13 | No Poké Ball throw or send-out effect when a battle starts | Sol (investigate) | should-fix | FB1 |
| 14 | Gym 1 too easy: juniors Lv. 8–10, Gemma's ace Lv. 14 (Rockruff); Froakie Lv. 15 | Sol (balance, rerun the starter batches) | should-fix | FB1: Gemma 14/15/17, juniors 12–13 |
| 15 | Screenshots: bad tile placement in the home (floating console, cut cabinet) and Saltbloom (plaza grass edge against sand) | Claude | bad tiles | fixed: home interior (and 3 cloned houses) `77c95009`; Saltbloom plaza edge `35ea6b38` |

FB1 (`c1dbff0b`) and FB2 (`9127bb64`, story only) are installed on Vic's Desktop with his save carried over. Gym 2 (Isla 16/16/18) is unchanged until Vic reports on it.

## Batch 2 (open)

Clock: Badge 4 at 5h30m (12-04, Trainer Card). Badge 6 at 8h28m (12-06): Greninja 40, Blaziken 39, Lycanroc 39, Breloom 36, Espeon 36, Pupitar 35; ₽10,057, 38 seen. Badge 7 at 10h26m (12-07, Corwin): Greninja 50, Blaziken 49, Lycanroc 49, Espeon 47, Pupitar 47, Breloom 46; ₽20,965, 42 seen. BRIGID (Storm Station) beaten 12-07 ~3:13 AM on FB53 (clock 11h56m at ~3:20 AM, before Frostline and Petra): Greninja 57, Blaziken 57, Lycanroc 56, Tyranitar 55 (lead), Espeon 55, Lucario 37 (save-edited Riolu + 5 Exp. Candy S). Badge 6 to 7 took about 2h (the Windbreak Mast length-pass content sits between them). Starter Greninja highest. Badge 1 was 2h15m, so Badges 2–4 took about 65 minutes each.

Length pass (Vic, 12-04): Vic plays at normal speed and fights every optional trainer. Sol's audit (`.local/qa/sol-playtime/REPORT.md`) found Badges 5–8 thinnest, Badge 6 → 7 most of all. Vic picked: detour signposting, the Copperline storm-watch job, the Icehouse pressure test, a second Relay HQ job, and a new Sluice story dungeon in the Badge 6 → 7 leg. Not picked: the puzzle house and habitat jobs. Estimate +1.5–2.5h for Vic. Built in FB14 to FB19 (slices 0 to 3). Slice 4's battle check is replaced by Vic's own run (2026-12-06).

| # | Note | Owner | Class | Status |
| --- | --- | --- | --- | --- |
| 1 | Reedbud: Vic couldn't tell how to lower the plank. Bess stands at (18,15), right in front of the sluice wheel (bg event at (18,14)), so the wheel reads as something on her head. Move Bess off the wheel's column and make the wheel read clearly. Vic also wants a sound effect when the wheel turns and the plank drops | Sol (Bess's coordinates, spin, sound) + Claude (wheel tile) | should-fix | Vic said go. Wheel tile done `c6559d4a`, Sol finishes it in FB3 |
| 2 | The Sluice crew share the male Sailor portrait (women too), and Vane is the stock Gentleman. Vic picked one look for the whole game: Aqua grunt M/F for the crew, Aqua Admin M for Rusk and Archie for Vane, with no on-screen "Aqua" text | Sol | should-fix | Vic approved, FB3 (Sol) |
| 3 | Reedbud's "old drum" is a pot on a grey market square: it doesn't look like a drum, and the square doesn't match the deck | Claude (tile) + Sol (text) | should-fix | Pot on the deck `8412454c`; Sol renames it the gauge housing, with the drum inside, in FB3 |
| 4 | Invisible walls are still around (near Reedbud). Scan every map | Claude | should-fix | Whole-game walk scan (`.local/qa/claude-gate/walls/`); fixes in `6c3989c2`, including the Reedwater Loop bridge and docks; in FB3 |
| 5 | Trainers too easy: raise levels 2–3, and give mid-game trainers more than one Pokémon (a Reedbud Sluice worker had a single Lv. 13 Machop) | Sol (balance), Claude reviews | balance | Vic approved FB4: +2 for ordinary trainers and +3 for leaders, rival and bosses after Badge 1; at least 2 Pokémon from Badge 1 and 3 in required fights from Badge 4; job-themed Sluice teams; legal moves and berries for key fights only (leaders, rival, bosses, Elite Four, Champion), per Vic; one optional Sluice double battle. Veteran mode deferred. Slice A (Reedbud to Cinder Quay) first. Vic set Isla's ace at Lv. 20 (12-03), between the +3 trial (21) and the Lv. 19 fallback. **FB4 (Slice A, ROM 557dcf20, source 061e8bd5) installed 12-03**: Isla 17/16/20, Tilda 23/23/25/26 (the Lv. 26 fallback), Sedge rival plus Kirlia, Bea and Len double; Vic's save carried over. **FB5 (Slice B, ROM 54eb86df, source f9be7624) installed 12-03**: 87 of 281 trainers from Kiln Road to the Champion got extra Pokémon, everyone has at least 2, and the 22 required fights have at least 3. The rival's Gardevoir is in Crown and League Gate for both rivals, and in the VS Seeker Dock, Glacier and Champion tiers. Vic's save carried over. Per Vic, the balance batches were cancelled: he tests the levels in play. **FB6 (ROM 9f799f39, source 38b8af0a) installed 12-03**: per Vic ("I want varied"), the 34 added Wingull became distinct Pokémon that fit each trainer, at the same levels; the Foghorn VS Seeker Dock/Glacier teams got +2, and Eno got a second Pokémon. Vic (12-03): the added Pokémon feel under-levelled. Almost all of them sat 2–5 levels below the trainer's team. Vic's rule for **FB7**: each added Pokémon matches the trainer's lowest original Pokémon, never above the ace (Sol). **FB7 (ROM 6c28f32b, source 28bb22fe) installed 12-03**: 88 add-on slots raised (Noll's Wingull 12→16, Etta 12/13→16, Mallow's Lotad 12→Lombre 15, Kit's Geodude 20→Graveler 25); 14 evolved at the new levels. Vic's newest save (25c42c2a) carried FB6→FB7 |
| 6 | Clipping: the player's torso is hidden on the Reedwater Loop bridge and docks (FB3 regression from levelling them to height 3) | Claude | bug | Fixed in `741b1ba1`: original heights restored, plus four step-up cells; ships in FB4. A game-wide check (`.local/qa/claude-gate/walls/clipcheck.py`) lists about a dozen head-under-object spots (Coldrun and Victory Road pool rims, the Cinder Quay stall, the Wrackford boat, fence posts and others) for an mGBA-verified polish pass. 12-05: every flagged object tile moved to the covered layer in `ab2f8fa2`; clipcheck now lists only Pokémon Center doors, which match Emerald. In FB18; Coldrun rim and Wrackford crates checked in mGBA |
| 7 | The rival's Rockruff evolves at 25, so the Sedge Flats fight (Rockruff Lv. 21 ace) may feel easy | Sol (Slice A), Claude reviews | balance | Vic chose a second ace: Kirlia Lv. 21 (Psybeam, Draining Kiss, Hypnosis, Disarming Voice) at Sedge Flats, and Rockruff swaps Rock Throw for Rock Tomb (TM); it becomes Gardevoir (Lv. 30 at the docks) on every later rival team in Slice B |
| 8 | Fogwatch market (12-04, FB17 screenshot): the east stall's top-right roof corner at (21,14) is tile 20B, a plaza display box, instead of the stall's corner piece 227. The box sits on the awning over the fence line, and the stall is the only incomplete one (the west stall and every Slateport stall end in 227). The light strip of grass-edged paving down the stall's left side may also be part of the note | Claude | polish (tile) | Fixed in `ab2f8fa2` (0x227, walkable like the west stall); in FB18 |
| 9 | Fogwatch Village feels really small (12-04). It's 36×28 with 2 doors (shop, cottage) and 3 NPCs, the thinnest settlement after the length pass. Sleetfold has 5 doors, Windbreak 3 doors and 8 NPCs. That matches its brief ("a small service hub with one shop interior", GYM_FREE_SETTLEMENTS.md), so growing it is a scope call for Vic: e.g. more homes and townsfolk, a clinic, a signal keepers' house tied to the foghorn | Claude (layout) + Sol (events) | scope | Done in FB21 (`833a42df`, `4f677a84`, `abe1190d`): 52×33 village, 4 new interiors, 6 new townsfolk, keepers' gift, 2 hidden items; installed 12-05 |
| 10 | Wrackford Port (12-04, FB17 screenshot): the salvager at (30,14) has the top of his head hidden under the crate stack above him. Cause: Claude's FB8 change (`d881a1d5`) set the Slateport crates and pot (0x20C, 0x336, 0x337, 0x33E, 0x33F) to the normal layer, which draws the crate art above sprites. Emerald has them on the covered layer, where heads draw over the crates. The FB8 note claiming the opposite was wrong. It affects every crate and pot in 11 Slateport-tileset maps, among them Cinder Quay, Bellmouth, Wrackford, Dry Dock, Copperhold and Clayturn. Fix: restore Emerald's layer for those five tiles, then check in mGBA | Claude | bug (regression) | Fixed in `ab2f8fa2`; checked in mGBA on FB18 (salvager and player heads draw over the crates) |
| 11 | Dry Dock, Salvage Barge Deck (12-04, FB17 screenshot): the deck cabin in the middle has two doors, at (5,9) and (8,9), that don't lead anywhere. The deck's only warps are the gangway back to the Dry Dock and the hold hatch at (16,2). Either give the doors a purpose (a small cabin interior, e.g. a crew bunk room with an item or a SLUICE note) or make them read as shut (locked-door text, or a door tile that doesn't look enterable) | Claude (layout) + Sol (events) | should-fix | Vic chose the cabin room (12-04). Claude designs the interior with native Emerald ship-cabin pieces; Sol wires the two doors, the item and the note. Vic said go (12-05): room layout and unlocked doors in `ab2f8fa2`; Sol wired it in `0af63c24` (Ether + SLUICE crew log); in FB18, scored in MAP_AUDIT |
| 12 | Gym Leaders don't seem to use or hold items (12-04). Confirmed: no main-story Leader carries bag items (Emerald's Leaders carry two Potions, Super Potions or Hyper Potions; Wallace adds a Chesto Berry on Kingdra). Held items are only on Orrin's Loudred (Oran Berry) and Petra's Walrein (Sitrus Berry). BRIGID ×2 hold one Sitrus Berry. The postgame Hall rematches do hold items. Possible change, Vic's call: Emerald-style medicine per Leader (2 Potions → Super Potions → Hyper Potions by tier, Full Restores late) plus a held item on each ace, and the same for BRIGID, the rivals and VANE | Sol (trainer data), Claude reviews | balance | Vic approved (12-04). Plan, in the next fix build after Vic's go: bag medicine Gemma 2 Potions; Isla and Tilda 2 Super Potions; Orrin, Renn, Halda and Corwin 2 Hyper Potions; Petra 2 Full Restores; BRIGID Mast 2 Super Potions, Station 2 Hyper Potions; VANE 2 Full Restores; rivals (Tern, Rematch, Crown, Summit) none, as in Emerald. Held item on each ace that has none: Oran Berry for Gemma's Rockruff and Isla's Roselia, Sitrus Berry from Tilda on (Torkoal, Drednaw, Manectric, Staraptor, Kingdra) and on each rival ace; existing held items stay. Trainer IDs, levels and parties unchanged. Leaders already beaten on Vic's save are unaffected. Vic said go (12-05); done in `0af63c24`, in FB18 |
| 13 | Gym puzzles feel very basic and the juniors seem placed with no rhyme or reason; all eight Gyms may need a redesign (12-04). Current state: every Gym is a single small room (16–21 × 16–19) with 2–5 juniors, and most puzzles are one or two switches or levers (Cinder: two vents; Copperhold: one test switch; Highmoor: west then east lever; Coldrun: winter intake). Emerald's Gyms are larger and use real mechanics that the engine already has: Mauville's barrier switches, Lavaridge's sand holes, Petalburg's room doors, Fortree's rotating gates, Mossdeep's spin tiles and Sootopolis's cracked ice. Proposal: a Gym redesign slice. Claude designs each Gym around one native mechanic tied to its type and town, with juniors on the puzzle's decision points and each guarding a branch. Sol wires the mechanics and events. Keep map IDs and warps stable; show Vic a design for each Gym before building | Claude (layouts) + Sol (mechanics) | scope | In progress: Wrackford done in FB22, Copperhold in FB23, Highmoor in FB24, Coldrun in FB25, Saltbloom in FB26, Reedbud in FB27, Cinder in FB28, Bellmouth in FB29: all eight Gyms done. Neon's check passed Cinder; Bellmouth re-tiled in FB30 (Neon re-check next); EXP cuts in FB30; program approved 12-05 (`docs/phase7/GYM_REDESIGN.md`); order Wrackford, Copperhold, Highmoor, Coldrun, then Gyms 1–4 |
| 14 | Wrackford Gym (12-06, FB35): every junior has only 2 Pokémon, and most are first stages. Confirmed in FB35: all 8 (Leda, Bram, Dax, Inez, Iva, Mara, Neri, Orla) have 2 Pokémon at Lv. 28. Several are below their natural evolution level: Wooper (Quagsire at 20), Tympole (Palpitoad at 25), Wingull (Pelipper at 25), Krabby (Kingler at 28). Dax has Panpour plus Simipour. Same pattern in the other redesigned Gyms: Cinder, Copperhold, Highmoor and Coldrun juniors have 2 each (Luce and Skye have 3), and a few are under-evolved for their level (Swablu at 38, Swinub at 41, Cubchoo at 41, Snover at 41). Gym redesign juniors were added after the FB5 rule (3 Pokémon in required fights from Badge 4), so they missed it | Sol (trainer data), Claude reviews | balance | Done in FB36 (`c89500c6`, installed 12-06): every Gym junior from Gym 4 on has 3 Pokémon, and every Pokémon past its evolution level is evolved. Levels unchanged. FB38 evolved the rest of the game's trainers the same way |
| 15 | Halda (Gym 6, 12-06) used her Hyper Potions on her first Pokémon as soon as it got low. Vic: Leaders should save items for their ace, or for when they're down to their last Pokémon | Sol (battle AI) | balance | Vic picked: Leaders, the Elite Four and the Champion use items only on the ace or when down to their last two. Sol, FB47 |
| 16 | Copperhold Gym trainers span Lv. 29–37 (Luce 29, five juniors 31–32, Ada and Leni 36–37). Vic: narrow it, start around 33. Ada and Leni also outlevel Halda's first three (34, 34, 35) | Sol (trainer data); Vic owns the numbers | balance | Vic picked 33–36: Luce and Coil, Mica, Tansy 33; Cato, Ohm 34; Ada and Leni 35/35/36; Halda 35/35/36/36/38. Sol, FB47 |
| 17 | Halda's moves are weak for Gym 6 (Vic's guide screenshot): Tackle on Dedenne, Supersonic and Bubble Beam on Lanturn, plus Charge, Cotton Spore and Magnet Rise | Sol (trainer data), Claude reviews | balance | Vic picked: rebuild Halda's sets (Gen 9 legal, TMs allowed) and audit all 8 Leaders for filler moves, levels unchanged. Sol, FB47 |
| 18 | Highmoor (Gym 7) jumps from flat Lv. 38 trainers to Corwin 46/46/47/47, against Vic's Lv. 40 ace after Badge 6 (Claude's heads-up) | Sol (trainer data); Vic owns the numbers | balance | Vic picked: Corwin capped at 45 as 44/44/45/45 (Pelipper, Corviknight, Swellow, Staraptor), and the Gym trainers raised to 40-42 in walking order: Finch, Shear 40; Kite, Eider 41; Sidra, Nila 42. Sol, FB48 |
| 19 | Copperline (rain, 12-06 screenshot): objects Vic read as signs use the Poké Ball item sprite (two screenshots, 9:56 and 9:57 PM). They are the two rescue-trail clues, the wet feather (12,14) and the net scrap (14,11), both item-ball objects that read like signs | Sol (objects), Claude (tiles) | visual | Vic go 12-06: feather and torn net drawn on the grass (Fortree 0x321/0x322, 0ccfe0b6); Sol swaps the ball objects for sign events. FB49 |
| 20 | Windbreak (10:40 PM screenshot): water shows on row 6, beside the girl at (7,6) and under the Keeper's awning (13-16,6), after coming back into town | Sol (engine), Claude (seam check) | bug | Reproduced on FB48: walking south from the Mast Yard leaves cells drawn with Mossdeep tiles in the far buffer row, which the FB47 redraw doesn't cover. Fixing in FB49 (Sol) |
| 21 | In-game trade (GIRDER, Windbreak Bunkhouse): the evolution scene played, but the PC box still has a Lv. 34 Machoke | Sol (trade code) | bug | Engine bug: when the received Pokémon goes to the PC, the evolution runs on a copy that isn't saved. Fixing in FB49 (Sol). Vic's GIRDER can evolve with a Linking Cord (Cinder Mart) |
| 22 | Highmoor pond (10:43 PM screenshot): Vic can walk and run across it | Claude (layout) | design | It's built from Emerald's puddle pieces (Route 120 style, walk-through with a splash), 6 x 4 cells at (13-18,17-20), so it looks like a pond but acts like a puddle. Vic go 12-06: rebuilt as native pond water you Surf on (0ccfe0b6). FB49 |
| 23 | Windbreak (10:46 PM screenshot): invisible wall when stepping down under the stall canopy at (15,5) | Sol (object position) | bug | The Keeper stands at (15,6) under the stall cloth, which draws over him, so he's invisible. Moving him to (15,7) between the stall legs, where he shows and you talk to him from the rug. No other NPC stands under a stall cloth. FB49 (Sol) |
| 24 | Mast Yard (10:49 PM screenshot): Neve says nothing when talked to after her battle | Claude (text), Sol builds | bug | 27 trainers from the length pass had no after-battle line (Mast Yard, Mast Gallery, Mast Deck, Frostline Trail, Signal Tower 4F, Storm Station, Coldrun Gym B1F). Claude wrote one each; check-text clean. FB49 |
| 25 | Joss and Neve face each other across the Mast Yard gate: should it be a double battle? | Sol (trainer data); Vic decides | design | Built as two singles. Their sight lines (3 each) never overlap on the gate path, so they can't both spot you. Proposed: widen both to 4 so they spot you together on the path, which starts Emerald's two-trainer double battle. Teams unchanged. Vic approved: sight 3 to 4 on both. FB49 (Sol) |
| 26 | Mast Yard (10:53 PM screenshot): Vic couldn't find the way to Corwin; the gate at (14-15,13) is shut | Claude (layout), Sol (event) | design | The gate opens from a GATE RELEASE switch on the fence at (13,13), just left of the gate, but that cell looks like plain fence, so nothing shows it's there. Vic go 12-06: an orange control box now stands at (13,13) as the switch (Mossdeep 0x3D9, 0ccfe0b6). FB49 |
| 27 | Mast Yard: the Sluice Workers feel weak next to the areas around them | Sol (trainer data); Vic decides levels | balance | Confirmed. Mast Yard has 2 Pokémon each at Lv. 34-36 (Joss 34/35, Neve 35/35, Tamsin 35/36). Copperline, just before it, has 3 each at Lv. 35-39 (Bram 38s, Perrin 38/39/39). After the Yard come the Mast Gallery at 35-38, the Mast Deck at 38-39, BRIGID at 43, the Gym 7 trainers at 40-42 and Corwin at 44-45. Vic's party is Lv. 41-45. Vic go 12-06: Yard 38-40 with a third Pokémon each (Joss Magneton, Neve Talonflame, Tamsin Whiscash), Gallery 39-41 (Hob's Klink to Klang), Deck 40-42, Corwin +1 (45/45/46/46). BRIGID unchanged at 43/44/45 (Vic). FB50 (Claude) |
| 28 | Espeon's first Psychic after switching in does nothing (seen against Drifblim and Gliscor) | Sol (battle engine) | bug | Reproduced once on FB50 from Vic's save against Tamsin's Gliscor. On the switch-in turn, Espeon's Magic Bounce sent Gliscor's Screech back. The next turn showed "Espeon used Psychic!" but did no damage and gave no message; the second Psychic hit for 78. Other runs, where the foe U-turned or Drifblim used Stockpile, did damage normally. Vic confirmed (12-07): both times he saw it, Magic Bounce had just sent a move back. Lead: some state left over from Magic Bounce's bounce. Root cause (engine bug): while the bouncer uses the bounced move, MoveEndNextTarget marks the target in the bouncer's targetsDone. MoveEndClearBits then restores the original attacker without clearing those marks, so the bouncer's next move skips that target, whatever the move (Psychic and Shadow Ball both checked). Fix: clear the bouncer's marks there (cb466627). On FB50 the first Psychic did 0 damage and Shadow Ball 0; on FB51 they did 76 and 40. FB51 Repro: .local/qa/claude-note28/run.py with vic.sav (Mast Yard 9,11 talk-down, crew 3, vol, delay 23) |
| 29 | Mast Gallery (12:21 AM screenshot): the generator looks broken | Claude (layout) | should-fix | The generator (26-29,2-5, BikeShop 0x2D0-0x2EB) stands bare on the cream platform. In Emerald (New Mauville Inside, 32-35,1-4) it sits in a wall alcove: side pieces 0x2D5/0x2DD/0x2E5 on the left and 0x2D6-0x2D7/0x2DE-0x2DF on the right, plus a base row 0x27F 0x22F 0x22F 0x22F 0x27E with a floor shadow. Without them its top looks cut off by the wall. Actual cause: the power script put the generator-off pieces on rows 2-3 (the lid and the next row) instead of the middle rows 3-4 that New Mauville swaps, so the lid vanished and a section repeated. Layout unchanged; DrawGenerator now swaps rows 3-4 (cb466627). FB51 |
| 30 | Highmoor Gym (12:45 AM screenshot): the tile below Vic at (12,17) is blocked | Claude (layout) | bug | 55 pillar caps (0x209) over floor were solid; Fortree leaves caps walkable. 51 are now walkable one-cell nooks. Four stay solid because gate rotation checks them ((6,9), (18,11), (12,17), (14,19); opening (12,17) alone cut the route from 108 to 96 steps), so their pillars now start a cell higher and the solid cell shows pillar. Gate solver: 108 steps, 56 gate states, no traps, before and after (3b3a3c66). FB52 |
| 31 | Change Blaziken's nature to +Atk -Sp. Def | Claude (save edit) | request | Brave to Naughty with the hidden-nature field (the game's Mint mechanism); personality, shininess, gender and ability untouched. Stats recalculated with the game's formula (checked against the stored Brave stats first): Speed 96 to 107, Sp. Def 91 to 81. Save 12:55 AM; before/after in `.local/qa/claude-fb52/nature-edit/`. FB52 install |
| 32 | Corwin (Gym 7) felt too easy | Claude (trainer data) | balance | Vic beat him with a Lv. 46-50 party against 45/45/46/46, 4 Pokémon, one held item, and a Guts Swellow with no way to get burned. Vic go 12-07 (option 1, no level change): Altaria Lv. 45 added (Dragon Pulse, Moonblast, Flamethrower, Cotton Guard; Moor Road species) for 5 like Halda; held items Pelipper Mystic Water, Corviknight Rocky Helmet, Altaria Leftovers, Swellow Flame Orb, Staraptor Sitrus Berry (kept). Only later playthroughs see it. FB53 b20442b5 (Claude) |
| 33 | Signal Tower trainers (after Gym 7) feel too easy | Claude (trainer data); Vic decides levels | balance | Confirmed. Tower 1F-4F is Lv. 39-43, below Corwin's 46 and Vic's 46-50. The rest of the stretch to Petra is low too: Frostline Trail 43-45, Storm Station crew 42-45, Petra's juniors 41-42; then BRIGID 51-53 and Petra 51-56. Vic go 12-07 (whole stretch): Tower 1F-2F +5 (44-46), 3F-4F +4 (46-47), Cloudstep +5 (45-49), Storm Station crew +5 (47-50), Frostline +5 (48-50), Coldrun Gym juniors +7 (48-49), Skye +9 (46/48/50). BRIGID 51-53 and Petra 51-56 unchanged. FB53 b20442b5 (Claude) |
| 34 | Highmoor: add more buildings later | Claude (layout) | design | Logged only. Vic: "dont do anything yet" |
| 35 | Signal Tower 3F (1:23 AM screenshot): PELL says the switch is on "the console", but you press the big receiver in front of him | Claude (text) | should-fix | The reset is a sign event on the receiver at (11,5); PELL stands at (12,6) beside it, and the real wall consoles sit off to the upper right, so "the console, right there" points the wrong way. 2F ("Reset from the console on 3F") and 4F ("Reset the console downstairs") say console too. Also, the receiver's front is two cells, (10,5) and (11,5), but only (11,5) has the switch, so pressing A from (10,6) does nothing. Proposed: call it the receiver in all three lines, have PELL say to press the switch on the big receiver beside him, and add the same sign event at (10,5). Guide steps reworded 12-07 (receiver, storm bearing computer). Vic go 12-07: PELL "the reset switch is on the big receiver, right beside me" and "read the storm bearing on the computer"; Astrid, 2F and 4F signs say receiver; second reset cell at (10,5). FB53 b20442b5 (Claude) |
| 36 | Signal Tower 4F (1:30 AM screenshot): is the computer desk the thing to press? | Claude (text) | question | Yes. STORM BEARING is a sign event on the desk's computer half at (11,9); press A from below at (11,10). It reads only after the 3F reset, then PELL on 3F gives the survey. PELL calls it "the needle", which doesn't look like a computer. Fixed with note 35. FB53 b20442b5 |
| 37 | Hatch the Riolu Egg in the party | Claude (save edit) | request | Hatched by the game's own code: egg cycles 24 to 0 and the Day Care step counter to 127, then one step up in Sleetfold (20,15 to 20,14) ran the hatch scene; nickname declined. Riolu Lv. 1, friendship 120, saved in game and reloaded clean on FB53. Before/after in `.local/qa/claude-fb53/hatch/` |
| 38 | Riolu: Timid, fix Speed, evolve it | Claude (save edit) | request | Bold to Timid (hidden-nature field), Speed marked Hyper Trained (counts as 31; IV was 1), evolved to Lucario Lv. 1 with Aura Sphere (its evolution move) in slot 3, default name to Lucario, Pokédex seen and caught set. Stats by the game's formula. Saved in game and reloaded clean on FB53. Before/after in `.local/qa/claude-fb53/hatch/evo/` |
| 39 | Fix the party's bad IVs | Claude (save edit) | request | Hyper Trained (Gen 9 Bottle Cap mechanic, all Lv. 50+): Blaziken Atk + Spe (167 to 181 Atk), Espeon SpA + Spe, Greninja SpA + Spe, Pupitar Atk, Lycanroc Atk + Spe and Serious to Jolly. Stored stats checked against the game's formula before and after; saved in game and reloaded clean on FB53. Before/after in `.local/qa/claude-fb53/hatch/ht/` |
| 40 | Also fix HP/Defense on the fragile ones and Lucario's Sp. Atk | Claude (save edit) | request | Hyper Trained HP + Def on Espeon (135 to 150 HP, 76 to 89 Def), Blaziken (162 to 176, 95 to 108), Pupitar (143 to 155, 87 to 99), Lycanroc (163 to 179, 110 to 112); Lucario SpA + Def (no change at Lv. 1, shows as it levels). Current HP raised by the same amount. Formula-checked; saved and reloaded clean on FB53. `.local/qa/claude-fb53/hatch/ht2/` |
| 41 | Put 5 Exp. Candy S (800 EXP each) in the bag | Claude (save edit) | request | Added to the Items pocket's first empty slot (18 of 30), quantity stored with the save's encryption key; saved in game and reloaded clean on FB53. `.local/qa/claude-fb53/hatch/candy/` |
| 42 | Petra: give her team held items (no level change) | Claude (trainer data) | balance | Vic go 12-07 after BRIGID at 55-57: Abomasnow Icy Rock (8-turn snow), Mamoswine Life Orb, Vanilluxe Never-Melt Ice, Froslass Focus Sash, Walrein Sitrus Berry (kept). FB54 a0bee1a1 (Claude) |
| 43 | Greninja to Modest; held items for Greninja, Espeon, Lucario | Claude (save edit) | request | Greninja Naive to Modest (all four moves special): SpA 146 to 160, Spe 199 to 181, SpD 98 to 109, Atk 138 to 124; Life Orb. Espeon Twisted Spoon. Lucario Expert Belt; its Rocky Helmet went back to the bag. Formula-checked, saved and reloaded clean; carry-over FB53 to FB54 passed on the edited save. `.local/qa/claude-fb54/gear/` |
| 44 | Coldrun Pass (3:33 AM, from Claude's render): random fence tile on the west edge | Claude (layout) | bug | A General fence post (0x149) at (2,18) stood in the snow ridge. It's the solid cell beside the Badge 8 crew hiker at (2,17), so it stays blocked; now the ridge edge 0x2DA like the cells above and below. Collision and elevation unchanged (no save-lock change). FB55 |
| 45 | "Same blank?" What does that mean (rival's Dry Dock line) | Claude (text) | should-fix | Story shorthand for the hour missing from every tide log. Plain words in six lines: Dry Dock rival ("It's missing the exact same hour as my tide logs!"), Barge Hold canister ("Then nothing for a whole hour."), Signal Tower 3F PELL x3 ("missing hour", "if their logs are missing that same hour", "If anyone can explain that missing hour"), Icehouse Mina ("the hour that's missing on PELL's survey"). Larch's intro and the Relay HQ log already explain it and stay. check-text clean. FB55 |
| 46 | Use Claude's numbers for the stretch after Petra | Claude (trainer data); Vic approved the numbers | balance | Vic go 12-07 on the curve in `VR_DEPTHS_DRAFT.md`: Coldrun Pass +9 (53-56), Hush Trench +10 (54-57), Drowned Gauge +9 (56-57, Iven included), Victory Strait +8 (55-59), Victory Road 1F, Headland Ledge and Upper +7 (57-60). Glacier rematch tiers get the same shift; Champion tiers rise only where they would sit under the Glacier tier (ace = Glacier ace + 2). Vane, Tera, Petra and the rivals unchanged. The Coldrun Pass double's Vanillish (54) is now Vanilluxe. Also: 11 Pokémon left unevolved by the FB53 raise are evolved, levels unchanged (Skye Abomasnow and Walrein, Hedda Mr. Rime, Station crew Vanilluxe x2, Walrein, Klinklang, Frostline Signe Vanilluxe, Cloudstep Yara Walrein, Torin Flygon, Leif Vanilluxe); trainer legality check 0 problems. FB55 |
| 47 | Build the Victory Road Depths draft | Claude (layout, wiring this time) | design | Vic go 12-07. New third floor between 1F and Headland Ledge: 7 trainers (Lv. 58-60, the Elin & Tal double holds the south shore), 4 item balls and a hidden Max Revive, VR 1F's wild tables. Map ID 177 and layout 945 appended; the 1F mouth and the Ledge door now lead through it. Continue fix for its elevation-15 bridge, and the route guard covers it. Scored in MAP_AUDIT (T 8, N 8, the rest 9). FB56 |
| 48 | Build the Dry Dock rival battle | Claude | story | Vic go 12-07. Rival battle at the Dry Dock after the barge, before Renn: Pelipper 31, Staravia 31, Gardevoir 32, Lycanroc 33 (Sitrus Berry). Lines from draft v3; the two Wrackford lines after Renn say Lycanroc. Vic is past it, so his save is unaffected. FB56 |
| 49 | Sleetfold (11:28 AM screenshot, by the Frostline sign at (29,8)): the back wall looks rough | Claude (layout) | polish | Logged only (NOTES). The wall behind the Storm Station (x 2-37, rows 2-5) is the same three rows of rock fill (0x001, 0x07C, 0x0A9) repeated across the whole width. It has no top ridge or cliff base, and its bottom edge is cut into square notches (the grass notch at x 26, the steps around the dome), so it reads as a texture block, not a mountain. Vic go 12-07. Rebuilt as a native General mountain, the way Route 103's north wall is built: a rounded top on row 2, then plateau, face and base, with one step up over x 4-14 using the native corner pieces. The one-cell grass notch at x 26 is closed (the only collision change: a dead end with no events; lock refreshed). Leave and re-enter Sleetfold to see it. FB57 |
| 50 | Frostline Trail (11:37 AM screenshot): a tree with no tip | Claude (layout) | bug | Logged only (NOTES). The lone tree at (36-37, 20-21), west of the tall grass, stands right under the snow cliff's bottom edge (0x2E1, row 19), so its top tip has nowhere to go. The 12-06 tip sweep missed it: no tip tile exists for that cliff edge. The tree at (56,20) has the same edge above it, but it joins the tree block, so it reads fine. Proposed fix: move the tree down one row to (36-37, 21-22) with a native grass tip at row 20, or add a cliff-edge tip tile like the snow-rim ones. Moving the tree changes collision on four cells (row 20 opens, row 22 closes), so it needs a lock refresh. A tip tile leaves collision as it is. Vic go 12-07. Fixed with a tip tile, so the tree stays where it is: the tip tools now treat lone-tree crowns like forest crowns, which also tipped about 150 other lone-tree cells across 23 maps. No walkability changes from the tips. FB57 |
| 51 | Reached Coldrun (11:54 AM screenshot): "we probs need to run levels for trainers" | Claude (trainer data); Vic decides | balance | Team on arrival: Blaziken 59, Greninja 58, Lycanroc 58, Espeon 57, Tyranitar 57, Lucario 41. Today: Coldrun Gym juniors 48-49, Skye 46/48/50, Petra 51/51/53/53/56, so his lead is 3 over Petra's ace and about 10 over the juniors. The FB55 curve after Petra assumed a Petra-level party (56), so it runs about 3-5 under him too. Proposal sent 12-07: juniors and Skye +9, Petra 57/57/59/59/62; the stretch after Petra waits for his post-Petra team. Vic go 12-07. Built as proposed: juniors 57-58, Skye 55/57/59, Petra 57/57/59/59/62 with her FB54 items. Vail's Arctibax is a Baxcalibur at 58 (Arctibax evolves at 54). Trainer legality 0 problems. FB57 |
| 52 | Coldrun Icehouse (4:24 PM screenshot): "the gauges in the ice house is just signs? feels like this could of been done better" | Claude (layout) | polish | Logged only (NOTES). Right: the Upstream gauge (9,3) and the Downstream gauge (13,17) for Mina's pressure-log task are General metatile 0x003, the same grey post as a plain sign, and so is the safety chart at (6,15). The Icehouse uses General + Cave tiles, which have no machine or meter art. Proposed fix: draw a native-style intake gauge for each reading: a pipe stub with a round dial face and needle, 1 wide by 2 tall, in the Cave sheet's own palette, added as new metatiles (existing tiles untouched), placed where the signs stand. Same collision and same scripts, so no save or event changes. The safety chart stays a sign, since it reads as one. Vic said go 12-07. Built in FB62: dial gauges on pipes (from the north wall and from the ice ridge), new Cave tiles appended. |
| 53 | Coldrun Gym entrance (4:27 PM screenshot): "how do i get up there", then "not super clear, no one would know to do that" | Claude (text) + Sol (script) | clarity | Logged only. The stairs at (8,21) stay frozen until you read the WINTER INTAKE panel, the right-hand pillar at (9,21), after Mina's pressure log. Nothing points there: Mina says "Tell her the reservoir's on winter intake" and "Winter intake for the GYM", the Gym guide at (7,24) only explains the cracked ice, and walking into the frozen stairs gives no message. Proposed fix, all text, no layout or save changes: (1) Mina, when she hands over the log: "Set the WINTER INTAKE panel by the GYM stairs, and the ice on them will melt." (2) The Gym guide, before the stairs thaw: "The stairs are iced over. See the panel on the right pillar? That's the WINTER INTAKE. Bring MINA's log and set it." (3) Walking or pressing A on the frozen stairs: "The stairs are frozen solid. The panel on the right pillar reads WINTER INTAKE." Built in FB60 with note 54 (same map): Mina's two lines, the Gym guide's two lines before the thaw, and a frozen-stairs sign at (8,21). |
| 54 | Coldrun Gym stage 2 landing (4:32 PM screenshot): two trainers face each other across the stairs and didn't trigger; "are these supposed to be double battles?" Same setup on the stage 3 landing | Claude (design); Sol (trainer data); Vic decides | design | Logged only (NOTES). Built as four singles, per the FB25 Gym design: Elsie (5,14) and Neve (11,14) see 1 tile, Ross (3,9) and Vail (13,9) see 2. The stairs land in the middle at (8,14) and (8,9), out of their sight, and each junior spots you when you step onto the landing cell next to them, which every ice solution does at some point. So nothing is broken, but standing face to face across the stairs reads like a double that should start on arrival. Options: (A) keep singles and leave it; (B) widen sight so both see the stairs landing (3 on stage 2, 5 on stage 3), which starts Emerald's two-trainer double as you arrive, like the Mast Yard pair in note 25. Teams unchanged; the solver needs a recheck because the landing becomes a forced stop. Vic picked B (doubles) 12-07. Sight 3 on Elsie and Neve, 5 on Ross and Vail, so both see the stairs landing and start a double on arrival. The solver showed the pair would then block the landing (0 of 6 stage 2 and 0 of 2 stage 3 solutions work), so after the double they walk back to their landing ends, which keeps every solution valid. FB60 |
| 55 | Beat Petra, Gym 8 (12-07, 13:12 play time, ₽47,797, Dex 47): "Very easy, more easy than gym 7." Three critical hits, and most of his team hits Ice hard (Fighting, Fire, Rock) | Claude (levels); Vic decides | balance | Team after: Blaziken 62, Lycanroc 62, Greninja 61, Espeon 60, Tyranitar 60, Lucario 48. Petra's ace is Lv. 62, so his top three sat level with her and the matchup was lopsided. Next stretch (Crown Landing rival to Vane) is 46 to 61 today, 4 to 8 levels under his core. Vic approved the proposal 12-07. **FB64 (ROM 3b1cf5db) installed 12-07**: Coldrun Pass +5 (58-62), Pass Tunnel +13 (59-61, missed in FB55), Rowan at Crown Landing +7 (62-65), Hush Trench +6 (60-63), Drowned Gauge crew and Iven +6 (62-63), Vane 64/65/65/67, Tera 64/65/66/67. Glacier rematch tiers get the same shift and Champion tiers rise to Glacier ace + 2 where lower (note 46 rule). Wilds: Pass Tunnel cave +12 (55-59; the 1% Gible stays 43-45 so it stays legal), Coldrun Pass Surf +12 (53-60) with Sealeo and Spheal swapped to Floatzel and Pelipper (both still fished on the Pass; Surf stays at 5 species, each 25% or less). Fishing unchanged. |
| 56 | Sprite clipping (8:04 PM screenshot, evening tint): on a 2-tile path between two blocks of trees, with rock walls on both sides, the player and the follower are cut into pieces. Their lower parts disappear in the row just above the lower trees | Claude (layout/tiles) | bug | Logged only (NOTES). The cut lines fall on metatile edges, and the hidden row is the one that holds the crown tips of the lower trees. So the likely cause is a tip metatile from the 12-06/FB57 tip tools that draws ground art on the top layer, over sprites. A scan of the outdoor layouts found split metatiles with ground copied into the top layer in Coldrun, Coldrun Pass, Reedbud, Reedcross, Reedwater Loop and Saltwick, but none matched this screenshot. Vic: Crown Landing. A walk along the row 18-19 path on his save (at night, .local/qa/claude-note56) didn't show it yet. The 2-tree blocks over the row 20 tips at cols 4-7 and 54-57 are the likely spot. Vic 12-07: fold into the next fix batch. |
| 57 | Crown Landing rival battle: "Rowan talks about his Wingull a lot but in the rival battle his Wingull evo'd" | Claude (text); Sol (trainer data) | clarity | Logged only (NOTES). Rowan's own Wingull is only in his Lv. 20 team (FINN_REMATCH). It is a Pelipper from Lv. 31 on (Drydock, Crown Landing, League Gate), which is its natural evolution at 25. His Wingull lines are about the wild flocks, the story's sign that the sea is calming: "that Wingull we got off the bridge" (the Copperline rescue), "the Wingull are back over the water", and "the Wingull call every few minutes" at the League Gate. Nothing says they're about the wild birds and not his own, so they read like he's still talking about his Wingull. Proposed fix, text only: have him name his Pelipper once at Crown Landing, e.g. "My Pelipper keeps looking out there too. It was a Wingull from that same flock, once.", and say "wild Wingull" or "the flocks" in the other lines. No party changes. Vic: change his lines. **FB66**: Crown Landing intro ("Remember that wild Wingull we got off the bridge? ... My Pelipper watched it the whole way."), the after-battle line ("The wild Wingull flocks are back over the water. My Pelipper won't stop calling to them.") and both League Gate lines (wild Wingull, and his Pelipper answers them). Wrackford's Fly line is unchanged. |
| 58 | Beat Rowan at Crown Landing (9:05 PM): "super easy, i feel like his team is lacking something". Team after: Greninja 66, Blaziken 66, Lycanroc 66, Tyranitar 64, Espeon 64, Lucario 63 | Claude (proposal); Sol (trainer data); Vic decides | balance | Logged only (NOTES). FINN_CROWN is Pelipper 62, Magnezone 63, Roserade 63, Gardevoir 62, Lycanroc 65 (Sitrus). What's missing: (1) only 5 Pokémon against Vic's 6, and the Staravia from his Dry Dock team is gone with no Staraptor; (2) one held item on the whole team; (3) filler abilities and sets: Keen Eye Pelipper and Lycanroc, Gardevoir with no Moonblast, Lycanroc with Accelerock and Rock Slide; (4) his ace is a Rock type facing Vic's Fighting and Steel types. Also, FINN_SUMMIT (League Gate, later) is 61-64, below this fight, because FB64 lifted Crown but not Summit. That gets fixed with the League stretch proposal. Vic: give his teams items (levels, sets and the 6th Pokémon unchanged). **FB66**: Crown and Summit: Pelipper Sharp Beak, Magnezone Magnet, Roserade Black Sludge, Gardevoir Leftovers, Lycanroc Life Orb (was Sitrus). Dry Dock: Pelipper Mystic Water, Staravia Sharp Beak, Gardevoir Twisted Spoon, Lycanroc keeps Sitrus. Postgame tiers (Dock, Glacier, Champion, Rematch Hall) get the same rule, and Marin's teams match. Found and fixed: Marin's Crown team was still 55-58 because FB64 lifted only Rowan's copy; now 62-65 like his. Trainer legality 0 problems. |
| 59 | "in the guide can you find all the spots that just name Rowan and instead put both names for the rival?" | Claude (guide) | guide | **FB66 guide**: the trainer data only stores ROWAN, so the guide builder now shows "Rowan / Marin" for every rival entry (13: rival bosses, the trainer lists on each map and the Arena Tycoon). The walkthrough prose already named both. Browser sweep 0 problems in both modes. |
| 60 | Crown Landing Market: "looks like a big store, but its only 1 floor and all of the sales people are together" | Claude (layout); Sol (warps, objects); Vic decides | polish | Logged only (NOTES). Outside it's the tall Lilycove department store front with three rows of windows. Inside it's one small room, with the general clerk, battle clerk and TM clerk standing side by side at one counter (8-10,2), plus Loto-ID. Options: (A) a real store with 3 floors and native Lilycove department store interiors: 1F general goods and Loto-ID, 2F battle items, 3F the TM counter, joined by stairs. That adds 2 new maps at the end of the group, and the clerks leave 1F as hidden placeholders so object IDs stay stable. (B) Keep one floor but make it a market hall: separate counters along the walls, one clerk each. Claude recommends A. Vic picked A, plus vitamins and Mints. **FB67**: 1F everyday goods, Loto-ID and a floor guide; 2F battle goods and vitamins (₽10,000); 3F TMs and all 21 Mints (₽20,000). Stairs on native Lilycove pieces, 2 new maps appended, 1F object IDs unchanged. |
| 61 | Crown Landing (10:04 PM screenshot): "sign clips into the building" | Claude (layout) | bug | The Ferry Office notice stood on the house's bottom-right wall tile (44,37), so the house lost its corner. **FB68**: the native corner (Lilycove 0x35E) is back at (44,37), and the sign moved one tile east to (45,37), with its bg event moved too. Lock refreshed for that one cell. |
| 62 | Hush Trench, lower-left islet: "whenever i heal at the scientist on this island, my screen gets darker and darker" | Claude (script fix in Sol's file) | bug | Reproduced in mGBA at night in the rain: brightness 39 before a heal, 7 after one. The healer used fadescreen to black and back on the same map. The engine copies the faded (rain- and night-tinted) palette into the base palette when fading out, so every heal baked in more darkening (the engine's own comment says to use fadescreenswapbuffers here). **FB68**: the healer uses fadescreenswapbuffers both ways, and four heals in a row hold brightness at 39-42. The only other same-map fade pair is the Reedbud Pump House desk, which is indoors with no tint, so it's unaffected. |
| 63 | Beat Vane (11:08 PM, 15:15 play time). Team after: Blaziken 70, Greninja 70, Lycanroc 69, Lucario 68, Espeon 68, Tyranitar 67 | Claude (levels); Vic decides | balance | Everything from here to the Champion is below his team: Strait trainers 55-59, Victory Road 57-60, Rowan at the League Gate 61-64, Elite Four aces 65-68, Iona 65-69 (ace Metagross 69); wilds 43-52. Proposal sent 12-07, waiting on Vic: Strait and Victory Road trainers +12 (aces about level with his lead), Rowan 71-74, Elite Four aces 74/75/76/77, Iona 75-79, wilds +12. |

**12-03 late, from Vic's screenshots (FB8, Claude `d881a1d5`, Sol builds):** The Cinder Gym valves were invisible bare floor, so they now get solid valve posts (Vic: "yes, I bump into them"). The Cinder Quay dock's drums-on-market-mats becomes a crate stack with drums on paving, and the drum on a paving square in the sand is removed. The closed freight gate gets its right end cap. The Reedbud wheel turned into door graphics after any door opened, because its tiles sat in the door-animation slots; it has moved to safe slots. Slateport pots and crates no longer hide heads.
Also in FB8: invisible walls on the Pokémon Center and Mart roof-top rows are removed in 11 towns, 56 cells (`0f459e8f`). All four Mart interiors are replaced with the original Mart layout, per Vic (`e8b2675d`). Sol moves the events to match.
Also in FB8 (`8eff366d`): a new invisible-wall scanner compares each tile with how the original maps use it and keeps only spots you can reach. It removed 85 more invisible walls: grass at four seams, river banks on Sedge Flats and Tidetop, the floor in front of the desks in three offices, a Wrackyard floor tile, the Salvage Rig shallows and the Hush Trench cliff water. These stay solid on purpose: house roofs, Gym hedges and glass, and the fake cave mouths and doors (Kiln Road, Kiln Ruins, Hush Trench, Salvage Rig).
**FB8 (ROM dd05c7da, source c795807e) installed 12-03 late.** Claude checked it in mGBA from Vic's save: the valve posts show, heads draw over the crates, the gate has both end caps, the Marts match the original, and the wheel stays intact after going in and out of a door. Sol's bypass check caught Reedbud (36,13)/(37,13), which went around the east gate NPC; they were reverted in ce964306. Vic's save 0a25fe60, in the Cinder Gym, carried FB7→FB8.

**FB9 (ROM 894e4489, source 5e0fe603) installed 12-03 late.** Vic's request: every wild slot +2 levels (826 slots), except Route 1, which Vic asked to keep at FB8 levels. Trainer prize money +20% (the opening rival pays ₽300 → ₽360). Gifts, statics, trades and eggs unchanged. Also in it: the Salvage Rig door painted as wall (`adb75311`) and the Kiln Ruins "bricked up from inside" sign. Vic's save 2de8e9fa, at Sedge Flats, carried FB8→FB9. The guide was rebuilt from FB9. Open for Vic: the first wild Geodude, Mudkip and Zubat in Tidepool Cave can now roll above the no-badge Lv. 10 obedience limit (six more species have some above-limit rolls; list in `.local/qa/sol-fb9/REPORT.md`). This doesn't affect his run, but it matters for a new player.

**FB10 (ROM eba4566b, source 37e2fc7d) installed 12-03 late.** Per Vic, the pre-Gym-1 areas are back to their FB8 wild levels: Seabell Town, Route 1, Lantern Town and the Jetty, Route 2 and Lantern Bridge, Saltbloom Town and all of Tidepool Cave. Route 2 is Lv. 4–8 again and Tidepool Cave Lv. 7–11. Every other area keeps +2, and trainer prize money stays at +20%. The nine obedience warnings from FB9 are cleared; FB8's own table still allows an occasional Lv. 11 Geodude, Zubat or Shellos before the first badge, as before. Vic's save 2de8e9fa, at Sedge Flats, carried FB9→FB10. The guide was rebuilt from FB10.

**FB11 (ROM f74c0ab0, source 317d5522) installed 12-04.** Build 1 of the variety pass:
- The regional Pokédex goes from 186 to 229 (43 new entries, Kingambit included).
- Encounter rates are flatter. The top species share is now 22% on land (was 50%), 25% on Surf (was 60%), 25% on the Super Rod (was 80%), 50% on the Old Rod and 40% on the Good Rod.
- 324 trainer parties changed. Each trainer has at most one local wild species, and no species appears on more than six teams.
- Every double battle from Badge 1 on now fields four Pokémon.

Vic's save, at Kiln Road (13,22), carried FB10→FB11. 18 species from areas and trainers he had already passed were marked seen in his Pokédex, as he asked (`.local/qa/claude-gate/fb11/mark_seen.py`). The guide was rebuilt against the FB11 engine.

Open for the next build: prize money uses the last party slot's level, so the lower-level reserves added to doubles slightly lower their payout.

**FB12 (ROM 4a3e300e, source 52d699b8) installed 12-04.** Build 2:
- The regional Pokédex goes from 229 to 254. The new early-game families:
  - Routes 1 and 2: Wurmple (both lines), Poochyena, Skwovet, Pichu/Pikachu (2% slots), Nincada.
  - Tidepool Cave: Aron, Nosepass.
  - Tidetop Trail and Reedcross: Seedot, Petilil.
- All early level bounds still match FB8.
- 24 trainer parties changed, clearing 21 leftover off-dex slots.
- Prize money now uses the party's highest level, so add-ons no longer lower payouts. For example, Oda & Ella ₽806 → ₽844 and Lorne ₽960 → ₽1,008. This deviation is documented in MECHANICS.md.

Vic's save, at Kiln Road, carried FB11→FB12. Five more species from passed areas were marked seen: Pikachu, Pichu, Mudkip, Wurmple and Seedot. The guide was rebuilt against the FB12 engine and shows 254 entries.

**FB13 (ROM ce7e684c, layout-only on top of FB12) installed 12-04.** Bellmouth and Crown Landing clinics were rebuilt on the standard clinic layout. Both had lost their side walls and lower corners. The top-left wall corner was broken, the floor emblem had no bottom row, and a bookshelf floated over the table. The other nine centers were checked and are fine. Gull's Rest still uses the stock Emerald center, and its staircase leads nowhere. Only the save lock's walkability for those two maps changed. Vic's save, outside in Bellmouth, carried FB12→FB13 through a native Save and two repeat Continues.

**FB14, length pass slice 1 (ROM a85ea958, source da2c43b6), installed 12-04.**
- The Relay HQ job has two steps: power the room so the trapped worker can leave, then send the feed to the street and read the log.
- Copperhold Gym has two new juniors, Ada and Leni, at Lv. 36–37.
- New hint lines: the Bellmouth Dock Watch after Badge 4, and Hale after Badge 7.
- Approved boss levels: Halda 38, Corwin 47, Petra 56, Crown rival 58, VANE 61, summit rival 64, and the League at Mira 65, Anvil 66, Sable 67, Liss 68, Iona 69. Renn is unchanged.

Vic's Desktop save (b619cf16, Bellmouth, Badge 4) carried over FB13→FB14, and the guide was rebuilt from FB14. Backups of the FB13 ROM, the save and the guide are in `.local/qa/length/s1/install/`. Vic can play through Badge 6, and holds after Halda until slice 2.

**FB15, length pass slice 2 (ROM 87de20fb, source 8fea5954), installed 12-04.**
- Copperline storm-watch: follow the feather and net trail, brace the east side of the windbreak, and your rival works the winch while you bring the Wingull in.
- Windbreak's Watch House lookout points north to the new **Windbreak Mast**, which has three maps, all designed by Claude:
  - the yard: two lattice towers, a control shed, a locked supply shed with a Damp Rock, and 3 crew;
  - the Cable Gallery: three rooms with green and blue floor buttons that open the cable runs, a lift powered by the generator, 4 crew and a hidden Ether;
  - the Mast Deck: Ivo, Dara, and BRIGID at Lv. 43–45, who gives a Heat Rock. VANE's note is on the chart table.
- Highmoor Gym stays closed until the Mast is done. It has a new junior, Sidra, at Lv. 38.

Vic's save (b619cf16) carried over in Sol's checks and is unchanged on the Desktop. The guide was rebuilt from FB15. Backups of the FB14 ROM, the save and the guide are in `.local/qa/claude-length/desktop-backup-s2/`. Vic can now play through Badge 7, and holds after Corwin until slice 3.

**FB16, length pass slice 3 (ROM 7042dccd, source a2f8ecfc + Claude's review layouts cac16e6f), installed 12-04.**
- Cloudstep Path now leads to **Sleetfold Village**, the new 17th settlement and a Fly point. It has a clinic with a shop clerk, two houses, the shepherd's house (where the keeper has a **Riolu Egg**), sheep folds, the weather cairn, and SLUICE's **Storm Station** (the Weather Institute) against the north rock wall.
- **Storm Station:** 4 crew on the forecast floor, 3 in the instrument loft, then BRIGID (Lv. 51–53), who gives an Icy Rock and a Smooth Rock. VANE's scene follows.
- **Frostline Trail** (opens after the Station): a meadow, two snow terraces and an optional tarn with a Big Pearl, 8 trainers (Lv. 43–45) and a snow-line encounter table, then into Coldrun.
- **Signal Tower 4F:** the antenna room above 3F, with 3 watch trainers (Lv. 42–43), the storm bearing for Pell's survey and a Max Elixir.
- **Icehouse:** Mina's pressure test now sends you to two gauges. **Coldrun Gym:** a new junior, Hedda (Lv. 41; named Nessa until FB17).
- **Larvitar's Egg** moved from the Old Quarry Road foreman to the Copperhold Bike Shop mechanic. Vic's save already has it claimed. **Riolu's Egg** moved from Windbreak's Hearth House to Sleetfold.

Vic's save (b619cf16) carried over in Sol's checks and is unchanged on the Desktop. The guide was rebuilt from FB16 (73 maps). Backups of the FB15 ROM and the save are in `.local/qa/claude-length/desktop-backup-s3/`; the old guide backup stopped on an iCloud-evicted sprite and was skipped, because the guide regenerates. Vic can now play through Badge 8.

**FB20, Sleetfold forecourt fix (ROM 1366964b, source b7972750, `RELEASE=1`), installed 12-05.**
- Sleetfold: the grass in front of the Storm Station no longer stops you. Seven tiles kept the raised height of the Emerald building they were copied from. Two strips nobody could reach are now closed off. Found in Sol's blind check of the length-pass maps.
- From FB20 on, fix builds are **release builds**. FB5–FB19 were development builds with the debug menus (R+Start on the map, Select in battle) still active. Vic never used them (12-05). In the release build they're compiled out.
- Vic's save (c2ea47a4) carried over in Sol's check and in Claude's release-ROM check, and it is unchanged on the Desktop. Backup of the FB19 ROM and the save: `.local/qa/claude-length/desktop-backup-fb20/`. Guide rebuilt from FB20.

**FB19, small polish (ROM 6443ec4c, source 4701c79d), installed 12-05.**
- Icehouse: the two gauges Mina sends you to are now visible instrument stands, one on the north wall and one by the exit.
- Sleetfold clinic: the clerk has a separate shop counter, like the other late-game clinics.
- Salvage Barge cabin: a second life ring and a corner bin.
- BRIGID hands you her storm log after the Storm Station. Take it to the Crown Landing Chart House for a one-time scene and a Max Repel.
- Guide rebuilt from FB19.

**FB18, run notes 8, 10, 11, 12 and the clipping list (ROM 5ed38c56, source 0af63c24), installed 12-05.**
- Heads draw over crates, pots, fence posts, pool rims, the Windbreak masts, the Wrackford boat and other solid objects again (about 20 tiles).
- Fogwatch's east stall has its proper corner.
- The Salvage Barge deck cabin's two doors open into a crew bunk room with an Ether and a SLUICE crew log.
- Gym Leaders, BRIGID and VANE carry healing items, and each ace holds a berry (Oran early, Sitrus from Tilda on); rival aces hold Sitrus Berries.
- Guide rebuilt from FB18.

**FB17, slice 3 review fixes (ROM 825d3251, source 9c13abc0), installed 12-04.**
- BRIGID has a line when you talk to her again after the Station.
- The Storm Station boards and instruments read from the desk's front row as well as one step back, across both columns of each board.
- The Icehouse shelf sign moved off the Regice ladder spot to the rock at the foot of the west slide.
- The Old Quarry foreman mentions the Bike Shop Egg only until it's claimed.
- Renames: Coldrun Gym junior Nessa → Hedda, Station crew Jory → Perran, Tower 4F Orla → Linet (trainer IDs unchanged).
- Guide: map names for the Storm Station, Tower 4F and Mast maps, Moor Road next to Highmoor, BRIGID on the story bosses and level curve, postgame Remnant trainers behind spoilers, the walkthrough's Pell/4F order, and a Town Map redrawn with Sleetfold and Frostline.

Vic's save (b619cf16) passed native Save and two Continues on FB17 in Sol's checks and is unchanged on the Desktop. Backups of the FB16 ROM and the save are in `.local/qa/claude-length/desktop-backup-s3fix/`. The guide was rebuilt from FB17.

**FB21, Fogwatch expansion (RELEASE=1 ROM d78b6275, source abe1190d), installed 12-05.**
- Fogwatch grew into a real village: two homes on the road, the signal keepers' house beside a white beacon, a boat-shed net loft, a fishing pier and a beach. The old streets and doors didn't move.
- The market court is open: the boulders and the lone tree are gone.
- The head keeper gives a Mystic Water. A Passho Berry and a Lure Ball are hidden in town.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-fogwatch/desktop-backup-fb21/`. The guide was rebuilt from FB21.

**FB22, Wrackford Gym rebuilt as Renn's Hull (RELEASE=1 ROM 11662129, source a0c96c4e), installed 12-05.**
- Renn now trains inside a beached liner. The winch on the gangway raises the planks, as before (it still needs the dock logs).
- Seven compartments over three decks. Each hatch opens once you beat that room's junior, and you choose one of two hatches each time, so a run fights 3 of the 7 juniors. Five juniors are new (Lv. 28, like Iva and Orla).
- Renn and Leda wait in their old room with the platform, entered from the lowest deck.
- If you Continue inside a Gym on a spot that is now a wall, you start at the Gym entrance.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-wrackgym/desktop-backup-fb22/`. The guide was rebuilt from FB22.
- Claude's small dialogue polish for the new juniors goes into FB23.

**FB52, notes 30-31 (RELEASE=1 ROM 4d981cec, source 3b3a3c66), installed 12-07.**
- 30: Highmoor Gym pillar caps walkable as in Fortree; the four gate-critical caps redrawn so they read as pillar.
- 31: Blaziken nature Naughty (save edit). The save's stored view near Vic (Gym, 16,5) was refreshed so the new caps show on Continue.

**FB65, Cloudbreak Summit (RELEASE=1 ROM 07d27cf9), installed 12-07.** Includes FB64.
- Vic 12-07: Rayquaza "should have its own special map, right now its looking sad". He chose option A ([design](../superpowers/specs/2026-12-07-rayquaza-summit-design.md)). The nook on Headland Ledge now has stone steps up to CLOUDBREAK SUMMIT, a new map above the clouds. It has a ring of broken pillars, a walkway to a carved circle, and Rayquaza coiled on it. Crossing the plaza clears the clouds, shakes the screen and plays its cry, then the battle starts.
- Rayquaza is Lv. 65 before the Hall of Fame (Vic 12-07, was 49) and Lv. 70 after. The retry and catch rules are unchanged. The tablet names the summit, and after a catch it points to the Dragon Ascent teacher in Gull's Rest.
- New: map 178, layout 946 and tileset gTileset_MeridianSummit. No new flags or vars. Save lock refreshed.
- Checks: validate, save lock, smoke 14/14, text (0 hard errors); Vic's save Continues and walks. In mGBA, the stairs work both ways, Continue works before and after the scene, the scene and battle play at Lv. 65, running away and returning both work, and the post-Hall of Fame retry is Lv. 70. The guide was rebuilt and the browser sweep is clean in both modes. Not played: the catch path (same code, moved) and the daytime look. Evidence is in `.local/qa/claude-rayquaza/` and `.local/qa/claude-fb65/`.

**FB64, post-Petra levels (RELEASE=1 ROM 3b1cf5db), installed 12-07.** Note 55. Includes FB63.
- Checks: validate, trainer legality 0 problems, save lock, smoke 14/14, Vic's save Continues (Coldrun Center) and walks, guide rebuilt from FB64 with browser sweep clean both modes. Not played: the raised battles (Vic tests balance). Evidence `.local/qa/claude-fb64/`.
- Next: Victory Strait, Victory Road and the League after Vic's post-Vane team. Hush Trench wilds (41-48) and pre-League Rayquaza (Lv. 49) are still low; raised to Vic.

**Guide: puzzle pictures outside Gyms (no ROM change), installed 12-07.**
- Vic 12-07: "add pics for puzzles outside of gyms". New route pictures on four Stuck? tasks: the Windbreak Mast cable gallery (green and blue buttons, then generator and lift), the Copperhold Relay HQ power (green button, then the console), the Drowned Gauge Station (Surf across flooded B1F to the pump, then the drained basement down to the transmitter) and Victory Road (1F, Depths, Headland Ledge, Upper; new task on the Victory Road page).
- Found while drawing: with Surf, crossing the Depths pool is as short as walking the south shore and skips the Elin and Tal double. Optional trainers, so left as is; the picture uses the shore.
- Checks: guide built from FB63, all 12 pictures linked, browser sweep clean both modes. Two empty "Player's Guide 2/3" folders on the Desktop removed.

**Guide: Gym route pictures (no ROM change), installed 12-07.**
- Vic 12-07, after the stage 3 ice picture: "put pics in the guide for all puzzles". Every Gym's Stuck? task now shows a route picture: Saltbloom, Reedbud, Cinder (both floors, holes and vents lettered), Bellmouth, Wrackford (hull and arena, hatches lettered), Copperhold (switches numbered), Highmoor (vanes in blue) and Coldrun (every ice tile numbered).
- Routes come from `scripts/guide/puzzles.py`, a search over the real map data with each Gym's mechanic (ledges, warps, beam switches, the rotating-gate port, the exact ice solver). The guide build stops if a Gym change breaks a route. Coldrun's two hint steps now point at the numbers.
- Checks: guide built from FB63, browser sweep clean both modes, the Coldrun task opened in a browser with the picture loaded.

**FB63, controls hotfix (RELEASE=1 ROM 9a8279a7), installed 12-07.** Includes FB62.
- Vic 12-07: "my controls are broken". FB60's landing walk-back (a frame-table script with lockall and getobjectxy/walk loops) fired on Continue from the Gym door, where the pairs are off screen, and never released the player. Every FB60 to FB62 Continue inside Coldrun Gym with the stage 2 pair beaten was frozen; FB59 moved fine on the same save.
- Fix: the walk-back is gone. ON_RETURN_TO_FIELD now puts a beaten pair straight back on the landing ends (setobjectxy + turnobject, skipping a cell the player stands on), so there is no lock and nothing to wait on. VAR_TEMP_B/C are no longer used.
- Checks: Vic's save Continues and walks (FB60/62 frozen, FB63 moves); the stage 2 double played to a win in mGBA (enemy HP lowered by memory write), after which Elsie is at (5,14) facing right, Neve at (11,14) facing left, and the player walks; validate, save lock, smoke, guide rebuilt and browser sweep clean both modes. Not played: the stage 3 double (same script shape). Evidence `.local/qa/claude-fb63/`.

**FB62, note 52 (RELEASE=1 ROM 00e50064), installed 12-07.** Includes FB61.
- Icehouse: the Upstream and Downstream gauges are now dial gauges on pipes instead of sign posts. Ten Cave tiles and three metatiles appended; nothing else in any cave changes. Same text, collision and events.
- Checks: validate (178 maps), save lock, smoke, animzones, guide rebuilt and browser sweep clean both modes; mGBA frames of both gauges read from below (`.local/qa/claude-fb62/frames/`). Save untouched; Desktop backup in `.local/qa/claude-fb62/desktop-backup/`.

**FB61, PP Ups (RELEASE=1 ROM 0f105b0e), installed 12-07.** Includes FB60.
- Vic 12-07: more PP Ups through the game, all visible, PP Up buyable late game, 5 into his bag.
- Five new PP Up balls: Tidetop Trail riverbank (25,19), Sedge Flats northwest corner (2,2), Kiln Road west tree strip (1,28), Wrackyard pond nook (27,30), Cloudstep plateau corner (15,8). The hidden Kiln Ruins PP Up (22,6) is now a visible ball on the same flag, so it won't come back if it was already taken. With Copperline, Victory Road and Farwater that makes 9 PP Ups, one about every badge.
- Two PP Max balls after the Hall of Fame: Gull's Rest Harbor garden (44,6) and Gull's Rest Heights (8,31).
- PP Up is sold at the Crown Landing Late Market's second counter (after the Glacier Badge), at the engine price.
- Checks: validate (178 maps), save lock (refreshed for the new flags and objects), check-text, smoke, availability unchanged, guide rebuilt and browser sweep clean both modes.
- Install: Vic's 16:43 save (Coldrun Gym entrance) got 5 PP Ups in the Items pocket by an offline save edit (one bag slot plus its sector checksum; all 14 sectors verified). Not seen in-game before handing back. Desktop backup (FB59 ROM, 16:43 save, old guide) in `.local/qa/claude-fb61/desktop-backup/`.

**FB60, notes 53-54 (RELEASE=1 ROM da8a4c8b), built 12-07, installed with FB61.**
- Coldrun Gym landing pairs are doubles (note 54) and walk back to their posts after the battle. The winter intake now has pointers from Mina, the Gym guide and the frozen stairs (note 53). Note 52 (Icehouse gauges) still waits for Vic's go.
- Checks: trainer legality (0 problems), validate (178 maps), save lock, check-text (0 dashes), smoke, carry-over on Vic's 11:55 save (Save and two Continues), guide rebuilt and browser sweep clean both modes, ice solver with the walk-back (all solutions valid), and mGBA frames from the Gym entrance: the frozen-stairs line, both guide lines, stage 1 solved and the stage 2 double starting on arrival. Not seen in-game: the pair walking back after a won double (the scripted input couldn't win the battle), and the stage 3 double. Evidence in `.local/qa/claude-fb60/`.

**FB59, Primal forms and Sol's FB58 review fixes (RELEASE=1 ROM 7c1ec148), installed 12-07.**
- Started by Claude in its active thread and completed by Neon after Claude hit its 5-hour usage limit (Victor approved).
- **Primal Reversion (postgame only):** catching Groudon in Quarry Deep spawns a Red Orb item ball at (10, 12) on the ledge beside the player; catching Kyogre in Trench Hollow spawns a Blue Orb item ball at (10, 12) the same way. Each Orb stays hidden until its legendary is caught, remains available if left behind or on an existing post-catch save, and triggers Primal Reversion automatically on switch-in when held. Added the postgame exception to `docs/standards/MECHANICS.md` and added both chambers to the guide.
- **Sol's five FB58 review fixes:**
  1. **Larch full-bag recovery:** separate flags (`FLAG_MERIDIAN_MEGA_STARTER_STONE`, `FLAG_MERIDIAN_MEGA_CHOICE_STONE`) and per-stone space/result checks so a full Items pocket (including a full bag that already contains one of the three choice stones) never skips any free Mega Stone.
  2. **Unique Mega Stones unsellable:** restored `.price = 0` on the 12 pickup Mega Stones and Floettite (matching Red/Blue Orb and keeping held-item behavior intact), while the 26 Gull's Rest Clinic stones stay at ₽10,000.
  3. **Native Pokédex regional forms & habitat:** the seven regional-only entries (Vulpix, Ninetales, Sandshrew, Sandslash, Darumaka, Darmanitan, Sneasel) now display their Meridian regional form, and the Pokédex Area screen matches wild encounters by national dex identity across forms (so #257 shows Alolan Vulpix and Frostline Trail).
  4. **Availability form tracking:** `scripts/availability.py` now keeps exact regional form IDs during evolution reachability, moving Clodsire from 0 badges to 2 badges (Paldean Wooper) and naming exact regional evolution parents (`docs/AVAILABILITY.md` regenerated).
  5. **Guide gift labels & postgame gating:** per-gift labels for Gull's Rest Heights (Iona's Lv. 5 Beldum, hiker's Lv. 24 Own Tempo Rockruff, florist's Lv. 50 Eternal Flower Floette holding Floettite), Hall of Fame / spoiler gating for Larch's postgame rewards (`ITEM_MEGA_RING`, free Mega Stones, Survey Log), Floettite added as a held gift item, and Quarry Deep / Trench Hollow added as postgame locations with Red Orb and Blue Orb.
- Checks: trainer legality (0 problems), validate (178 maps), availability (264 of 264 on a fresh save), save lock (passed against FB58 lock, refreshed with 4 appended flags and 2 appended chamber Orb objects), check-text (4,610 records, 0 hard errors), check-links (0 broken), smoke (9.5s), carry-over on Vic's save (Coldrun, FB58 to FB59, Save and two Continues), guide rebuilt (76 locations/PNGs; browser sweep clean: 603 pages spoilers-on, 331 pages spoilers-off at 3 badges), and mGBA live verification of Larch full-bag recovery (0 slots, 1 slot, and full bag with Tyranitarite choosing Garchompite), Aggronite/Floettite mart sale rejection, Pokédex #257 Alolan Vulpix sprite + Frostline Trail habitat, Quarry Deep Red Orb + live Primal Groudon reversion in battle, and Trench Hollow Blue Orb. Not played: Primal Kyogre in battle (Red Orb/Groudon played live; Blue Orb pickup verified and uses the same engine path). Evidence in `.local/qa/neon-fb59/`; FB58 Desktop backup in `.local/qa/neon-fb59/desktop-backup/`.

**FB58, alternate forms and postgame Megas (RELEASE=1 ROM 30005b15), built 12-07.**
- Vic's 12-07 decisions in `docs/phase7/ALT_FORMS_DRAFT.md`: every regional form, the cosmetic forms, all 35 Mega species (postgame only) and the Mega Ring from Larch after the Hall of Fame.
- Regional forms in the wild: Paldean Wooper (Sedge Flats), Galarian Zigzagoon (Brackish at night) and Linoone (Foghorn Walk at night), Alolan Geodude (Old Quarry Road), Alolan Graveler and Grimer (Wrackyard), Hisuian Growlithe (Kiln Road), Hisuian Voltorb (Copperline), Alolan Vulpix (Frostline Trail), Alolan Sandshrew (Coldrun Icehouse), Galarian Darumaka and Hisuian Sneasel (Cloudstep Path). A Thunder Stone on Pikachu at Gull's Rest gives Alolan Raichu; a Harbor islander hints at it. Sleetfold Clinic now sells Ice Stones.
- Dex 254 to 264, appended so no number moves: Clodsire, Obstagoon, Vulpix, Ninetales, Sandshrew, Sandslash, Darumaka, Darmanitan, Sneasel, Sneasler. DexNav search levels got 16 extra save slots for entries past 255 (SaveBlock3 grows from 388 to 404 bytes; old saves read zero there).
- Cosmetic: East Sea Shellos and Gastrodon on the east coast, Flabébé in yellow, orange, blue and white at the Clay Ridges, and an Own Tempo Rockruff (Lv. 24) from a hiker on Gull's Rest Heights for Dusk Lycanroc.
- Megas: Larch gives the Mega Ring after the Hall of Fame, plus the starter's stone (Delphoxite or Greninjite; a Battle Bond Greninja can't Mega Evolve, and Larch says so) and one stone of your choice from Tyranitarite, Garchompite or Salamencite. Twelve stones are item balls in the postgame areas (Regi chambers, Salvage Rig and Barge, Newmoon Islet, Farwater Shoals, Gull's Rest Heights). A collector in the Gull's Rest Clinic sells the other 26 for 10,000 each once you have the ring. A florist on the Heights gives an Eternal Flower Floette holding Floettite; a sky-watcher teaches Dragon Ascent to Rayquaza. Rematch Hall Megas: Gemma Barbaracle, Tilda Chandelure, Halda Manectric, Corwin Staraptor, Petra Froslass, Iona Metagross, and the rival's Gardevoir (in place of Magnezone).
- Checks: trainer legality (0 problems), validate (178 maps), availability (264 of 264 on a fresh save), save lock (refreshed: appended flags, IDs, dex and the SaveBlock3 field), check-text, smoke, carry-over on Vic's save (Coldrun, FB57 to FB58, Save and two Continues), guide rebuilt with labelled form pages (browser sweep clean both modes), and mGBA frames of the Larch scene (ring, Greninjite, the Battle Bond line, the stone choice), the stone shop, the Floette and Rockruff gifts, the Dragon Ascent tutor and the islander. Not played: a Mega Evolution in battle, Alolan Raichu from a Thunder Stone, and the night tables. Evidence in `.local/qa/claude-fb58/`.

**FB57, notes 49-51 (RELEASE=1 ROM 310acaa5), installed 12-07.**
- Sleetfold back wall, lone-tree tips (Frostline and 22 other maps), Coldrun Gym levels. Checks: trainer legality (0 problems), validate, save lock (refreshed for Sleetfold (26, 5) only), check-text, smoke, carry-over on Vic's save (Coldrun, FB56 to FB57, Save and two Continues), walkcheck (only (26, 5) changes), review sheets of every tipped cell, and mGBA frames of the Sleetfold wall and the Frostline tree. Not played: the new Gym levels in battle. Guide rebuilt; browser sweep clean both modes. Evidence in `.local/qa/claude-fb57/`; backups (FB56 ROM, save, guide) in `.local/qa/claude-fb57/desktop-backup/`.

**FB56, notes 47-48 (RELEASE=1 ROM 7329e6bb), installed 12-07.**
- Victory Road Depths and the Dry Dock rival battle. Checks: trainer legality (0 problems), validate (178 maps, Depths route both ways), save lock (refreshed: appended IDs, the two rewired VR warps, and FB52's Highmoor Gym caps), check-text, smoke, carry-over on Vic's save (Sleetfold) with Save and two Continues, tile-pair and wall scans, and in mGBA: all four Depths warps both ways, the bridge Continue, the rival battle start (Rowan, 4 Pokémon) and the after-win path. Not played: a full battle against the new teams, or a loss to the rival. Guide rebuilt; browser sweep clean both modes. Evidence in `.local/qa/claude-fb56/`; backups (FB55 ROM, save, guide) in `.local/qa/claude-fb56/desktop-backup/`.

**FB55, notes 44-46 (RELEASE=1 ROM e6c48d26), installed 12-07.**
- Coldrun Pass fence post, the missing-hour lines, and the post-Petra curve with the evolution fixes. Checks: trainer legality (0 problems), validate, save lock, check-text, smoke, carry-over on Vic's save (Sleetfold, FB54 to FB55, Save and two Continues): all pass. Guide rebuilt from FB55; browser sweep clean both modes. Evidence in `.local/qa/claude-fb55/`; backups in `.local/qa/claude-fb55/desktop-backup/`.

**FB54, Petra's held items (RELEASE=1 ROM a0bee1a1), installed 12-07 with the note 43 save edit.**
- Note 42. Checks: validate, save lock, check-text, smoke, carry-over on Vic's save (Sleetfold Clinic): all pass. Guide rebuilt from FB54; browser sweep clean both modes. Backups in `.local/qa/claude-fb54/desktop-backup/`.

**FB53, Corwin's team, the Badge 7 to 8 levels and the Signal Tower wording (RELEASE=1 ROM b20442b5), installed 12-07.**
- Notes 32, 33, 35 and 36. Checks: validate, save lock, check-text, smoke, and carry-over on Vic's 12-07 save (Highmoor Clinic): all pass. Guide rebuilt from FB53; browser sweep clean both modes. Backups in `.local/qa/claude-fb53/desktop-backup/`.
- Checks: validator, save lock, smoke, clip check passed; Vic's 12:55 AM save carried from FB51 with Save and two Continues; guide rebuilt, sweep 0 problems in both modes.
- Not tested in game: walking into the new nooks (Continue inside the Gym on a fixture lands outside); the gate solver covers the maze.
- Backups are in `.local/qa/claude-fb52/desktop-backup/`.

**FB51, notes 28-29 (RELEASE=1 ROM 54801bb5, source cb466627), installed 12-07.**
- 28: after Magic Bounce sends a move back, the bouncer's next move now hits (engine fix in battle_move_resolution.c).
- 29: the Mast Gallery generator swaps its middle rows when the power changes, like New Mauville.
- Checks: validator, save lock, text, smoke passed; Vic's save (12:35 AM, Mast Deck) carried from FB50 with Save and two Continues; guide rebuilt, browser sweep 0 problems in both modes.
- Not tested: Magic Coat (same code path), double battles.
- Backups are in `.local/qa/claude-fb51/desktop-backup/`.

**FB50, note 27 Mast crew levels (RELEASE=1 ROM f45dda1d), installed 12-07.**
- Mast Yard: Joss 38/39/39 (+Magneton), Neve 38/39/39 (+Talonflame), Tamsin 39/39/40 (+Whiscash). Gallery: Hob Klang 39/Dedenne 40, Ailsa 39/40, Tove 40/41, Merrit 40/41. Deck: Dara 40/41, Ivo 41/42. Corwin 45/45/46/46.
- Vic's save had already beaten Joss, Neve, Tamsin and Hob, so the new levels apply from Ailsa on.
- Checks: validator, trainer legality (0 problems), save lock, text, smoke passed; Vic's save (7097cb13, Mast Gallery) carried from FB49 with Save and two Continues; guide rebuilt.
- Guide browser sweep: 0 problems (560 pages spoilers on, 426 pages spoilers off at 6 badges).
- Not tested: battles against the new teams.
- Backups are in `.local/qa/claude-fb50/desktop-backup/`.

**FB49, run notes 19-26 (RELEASE=1 ROM ccfbcd4b, source 197c3f76), installed 12-06.**
- 19: the Copperline feather and torn net are drawn on the grass and read as signs; the old Poké Ball objects are retired.
- 20: map crossings now redraw every cell drawn from the old map, including the far buffer row (Windbreak row 6 from the Mast Yard is clean; 36 crossings between maps with different tilesets checked).
- 21: in-game trades evolve the received Pokémon in the party and the PC (GIRDER to Machamp, PEBBLES to Golem). Vic's existing GIRDER is unchanged; a Linking Cord evolves it.
- 22: the Highmoor pond is Surf water. 23: the Windbreak Keeper stands at (15,7), visible. 24: 27 trainers have after-battle lines. 25: Joss and Neve start a double on the gate path. 26: an orange control box marks the Mast Yard gate switch.
- Checks: validator, legality, text, smoke, save lock, softlocks and regressions passed; Vic's save (abffb512, Mast Yard) carried from FB48 to FB49 with Save and two Continues; guide rebuilt and browser-swept clean.
- Not tested: physical hardware, link trades, 25 of the 27 new after-battle lines in game.
- Backups are in `.local/qa/claude-fb49/desktop-backup/`.
- Save edit 12-06 (Vic asked): GIRDER (box slot 22) changed from Machoke to Machamp; Machamp was already marked caught. Your save at the Mast Yard gate had kept the old fence tile at (13,13), because Continue restores the tiles saved around the player, so the control box is now drawn into the save too. Done in the game's own Save and checked with a Continue. Save cd7e0705 to 44c0d078; before/after copies in `.local/qa/claude-fb49/girder-edit/`.

**FB48, Highmoor Gym levels (RELEASE=1 ROM e5ee38ba, source eba23cf0), installed 12-06.**
- Note 18: Corwin 44/44/45/45 (moves, ace slot and Sitrus Berry kept); Gym trainers Finch and Shear 40, Kite and Eider 41, Sidra and Nila 42. His other fights are unchanged.
- New level-up default moves: Beautifly Quiver Dance, Skarmory Metal Sound, Swanna Tailwind, Tropius Body Slam, Gliscor X-Scissor, Jumpluff U-turn, Crobat Haze.
- Checks: validator, legality, smoke, save lock and softlock sweep passed; all seven changed battles reach turn one with the right teams; Vic's save (711d0e87) carried from FB47 to FB48 with Save and two Continues; guide rebuilt and browser-swept clean in both modes.
- Not tested: full battle outcomes, a pacing run, physical hardware.
- Backups are in `.local/qa/claude-fb48/desktop-backup/`.

**FB47, map edge redraw and Gym Leader rebalance (RELEASE=1 ROM 8e69f329, source 17836936), installed 12-06.**
- **Map edges:** the camera now redraws a neighbour's cells after a crossing, so leftover strips clear by the third frame (FB46 still showed them 13 frames later). Claude's edge pass (a60502ec): Cloudstep 8 columns wider east, Wrackford crates and a Windbreak bush swapped for plain ground. Only Copperhold (22,4) still differs from one Copperline tile, as accepted.
- **Notes 15-17:**
  - Leaders, the Elite Four and the Champion use items only on the ace or when down to two Pokémon. Halda with five usable kept her Hyper Potion; with two, she healed;
  - Copperhold Gym Lv. 33-36 and Halda 35/35/36/36/38. Leni stays 36/35/36 (Vic confirmed the Lv. 36 Galvantula);
  - 28 Leader sets across all eight Leaders lose their filler moves; levels are unchanged apart from Copperhold. The table is in `.local/qa/sol-seam-redraw/leader-moves.md`.
- Checks:
  - validator, legality, smoke, save lock, progression and softlock sweep passed;
  - Vic's current save (711d0e87, Copperhold (16,19)) carried from FB46 to FB47, with Save and two Continues;
  - guide rebuilt and browser-swept clean in both modes.
- Not tested: physical hardware, a full pacing run, and item use by the Elite Four, the Champion and ordinary trainers.
- Backups are in `.local/qa/claude-fb47/desktop-backup/`.

**FB46, tiles that broke after doors and map edges (RELEASE=1 ROM 995cd40c, source a4c8d1cc), installed 12-06.**
- Vic (12-06): the Copperhold relay cabinets broke after using the Pokémon Center, and a ledge strip appeared on Copperhold's west road.
- **Doors:** every door animation copies its frames into the last 8 secondary tiles. The cabinet art lived there, so it now uses free slots.
- **Map edges:** Emerald draws a neighbour's cells with the current map's tiles and doesn't redraw after a crossing. The tile sweep had put Copperhold-only tree tips (and 52 similar cells on 7 edges) within view of a seam. Those cells are back to shared General pieces.
- New checks: `scripts/qa/tiles/animzones.py` and `edgeview.py`. 390 older edge cells on 13 seams still draw wrong from the other side; that pass is next (Vic said yes).
- Checks:
  - validator, smoke and save lock passed;
  - walkability unchanged;
  - the cabinet survives the Pokémon Center and the Wrackyard walk-in is clean in mGBA;
  - Vic's current save (711d0e87, Copperhold) carried from FB45 to FB46, with Save and two Continues;
  - guide rebuilt and browser-swept clean.
- Backups are in `.local/qa/claude-fb46/desktop-backup/`.

**FB45, overworld Pokémon (RELEASE=1 ROM 1cfcc070, source 03f95a5a), installed 12-06.**
- Vic (12-06): Pokémon in the overworld, beside townsfolk and next to some trainers. Neon drafted it, Sol installed it and Claude reviewed it.
- New Pokémon:
  - 56 town Pokémon across all 18 towns, matched to each place (Wingull on docks, Machop in Wrackford, Mudbray in Clayturn, Spheal at Coldrun, Litwick in Crown Landing).
  - 28 route trainers stand with their real lead Pokémon.
- The four Sleetfold sheep now cry when you talk to them. Talking to any of these Pokémon plays its cry and a short line.
- Rules held:
  - at most 3 species drawn on one screen;
  - nothing in a trainer's sight line, on a path or by a door;
  - new objects added at the end of each map's list, with no new flags.
- Checks:
  - validator, bypass, softlock, text, legality, save lock and smoke;
  - FB44 trainer sights and walkers unchanged;
  - Vic's save (b854b0d3) carried from FB44 to FB45, with Save and two Continues;
  - captures of all 18 towns and four partners;
  - guide rebuilt from FB45 and browser-swept clean.
- Not tested: cries by ear, every interaction, a full playthrough.
- Backups are in `.local/qa/claude-fb45/desktop-backup/`. The FB44 guide is in `.local/qa/claude-fb44/guide/`.

**FB44, trainer placement pass (RELEASE=1 ROM 0a5f6d5d, source 94b2c792), installed 12-06.**
- Vic (12-06): trainers felt randomly placed and mostly saw 1–2 tiles, and some should walk. The research is in [TRAINER_PLACEMENT.md](TRAINER_PLACEMENT.md).
- 68 trainers on 22 maps have a new spot, sight or facing:
  - 47 moved;
  - 9 watch two directions;
  - 13 walk a short beat beside the path.
- They now stand beside the path and look across it, with sight matched to the space.
- Parties, levels, flags and IDs are unchanged, and no battle became newly forced.
- Kept in place:
  - Siv, to keep the battle before Sleetfold unavoidable;
  - Naia, whose walk-up would cross the Rayquaza trigger;
  - Nico, Lorne, Merrit, Ader, Brann, Posy and Oates, because the route checker assumes each of them faces one fixed way. They could join a later pass once the checker handles them.
- Checks:
  - validator, bypass, softlock, legality and save lock (unchanged);
  - every changed trainer spotted the player in mGBA, and all 13 walkers stayed in their lanes;
  - smoke passed;
  - Vic's save (b854b0d3) carried from FB43 to FB44, with Save and two Continues;
  - guide rebuilt from FB44 and browser-swept clean.
- A trainer already loaded before a Continue can sit in its old spot until you leave the map and come back.
- Backups are in `.local/qa/claude-fb44/desktop-backup/`.

**FB43, tile sweep finished (RELEASE=1 ROM 3fd35061, source 7992a343), installed 12-06.**
- Vic (12-06): "fix whats left open" after FB42.
- Tips (`bb3ecc05`): every tree crown now has its tip, including those under fences, ledges, railings, hedges and snowy rims. Under a fence, the treetop draws in front.
- Seams (`05cba537`): sand meeting water partway along a tile border went from 69 to 4, and the 4 left are harmless.
  - Tidetop's tide pools are clean rectangles. A riverbank tree is stacked under the one above, so the sand path runs through.
  - Reedbud loses a stray one-tile pool in its bank.
  - The save lock was refreshed for Reedbud and Tidetop only (`7992a343`).
- Checked by eye and left alone: one-tile sand rims around ponds, which look clean; and snow, paved, cave and interior edges, which are deliberate design.
- Checks:
  - validator, save lock and smoke passed;
  - Vic's save (b854b0d3) carried from FB42 to FB43, with Save and two Continues;
  - in-game frames at six changed spots;
  - guide rebuilt from FB43 and browser-swept clean.
- Tools are now in `scripts/qa/tiles/` (`f364b99d`). Backups are in `.local/qa/claude-fb43/desktop-backup/`.

**FB42, tile sweep and the Escape Rope fix (RELEASE=1 ROM b7e858ec, source b58a8b0b), installed 12-06.**
- Vic (12-06): asked for a bug sweep, then a full tile sweep (tree tips, broken trunks, road tiles), with screenshots of Route 1, Cinder Quay and the Causeway sand bars. Findings are in [SWEEP_FINDINGS.md](SWEEP_FINDINGS.md).
- Bug sweep (`803db376`): the Escape Rope is a reusable key item, so Sleetfold Clinic now sells a Max Repel in its place and the Bellmouth Gym ball holds a Super Repel.
- Tile sweep (`1344d696` to `b58a8b0b`): every sand cell on grass or water uses the piece native Emerald uses for its neighbourhood, and 421 tree crowns got their tip over grass, sand, beach, pavement, quarry ground or the snowy cliff rim. Hand fixes: the Causeway island, the Route 1 junction and the Cinder Quay west blobs. Collision, height and behaviour are unchanged on every cell except the Causeway island; the save lock was refreshed for those rows.
- Checks: validator, save lock, smoke; Vic's save (b854b0d3) carried FB40 to FB42 with Save and two Continues; in-game frames at five changed spots. Guide rebuilt from FB42 and browser-swept clean.
- Still open: 45 crowns under fences, hedges and ledges; about 340 sand cells in shapes Emerald never uses; snow, cobble and cave edges; interiors.
- Backups in `.local/qa/claude-fb42/desktop-backup/`.

**FB40, Copperhold relay cabinets (RELEASE=1 ROM 6a39a1ff, source fd569eac), installed 12-06.**
- Vic (12-06): the three tram relays looked like a glass lamp on a post. They are now grey power cabinets with a yellow bolt plate (Claude's art, `a35db8df`). The light is red until you reset that relay and turns green as soon as the reset message closes (Sol, `fd569eac`).
- Sol's checks: smoke, save lock, validator, text; Vic's save (b854b0d3) carried FB39 to FB40 with Save and two Continues; each cabinet red, then green, then still green after Continue; no reset while the feed is off; the tram door opens only after all three. The one-press Relay HQ console passed again.
- Guide rebuilt from FB40 (new Copperhold map) and browser-swept clean in five modes.
- Backups in `.local/qa/claude-fb40/desktop-backup/`.

**FB39, Relay HQ fixes and Frontier Brain EVs (RELEASE=1 ROM 0a65132a, source 624f3c41), installed 12-06.**
- Relay HQ B1F (Vic, FB38): the first console press only lived in temporary map state, so leaving the room brought the worker back and the street feed never came on. One press now does both steps in order: room power, the worker leaves, then the street feed and the generator. No new save IDs. Rusk now says "Use the console by the generator."
- Relay HQ 1F (Vic, FB38): the stair doorway in the middle wall was a Facility tile no Emerald map uses, solid and leading nowhere. It is plain wall now.
- Frontier Brains (postgame): their EV spreads loaded into the wrong stats (`e9e03bf8`).
- Checks: smoke, text, save lock, Vic's save (b854b0d3, Relay HQ B1F) carried over from FB38 with Save and two Continues, and a native test from that save where one press restores the feed. Guide rebuilt (Stuck step updated) and browser-swept clean in five modes.
- Backups in `.local/qa/claude-fb39/desktop-backup/`. The old guide's iCloud copy was partly evicted; it regenerates from FB38.
- Next (Vic, 12-06): the Copperhold relays become proper relay cabinets with a red or green light. Claude draws them and Sol wires them.

**FB38, evolved trainer teams (RELEASE=1 ROM 5a0e4609, source af0bf5fe), installed 12-06.**
- Neon (Vic-approved, night of 12-06) evolved 207 trainer Pokémon that were past their evolution: level evolutions everywhere (`6f929526`), plus stone, trade and friendship evolutions on higher-level trainers (`af0bf5fe`). Halda now has Magnezone, Petra Mamoswine, Ossa Magnezone. Eight trainer lines name the evolved Pokémon. No pacing batches (Vic is the tester).
- Guide marks postgame trainers (`41e2ebda`); browser crawl clean with spoilers on and off at 0, 3 and 6 badges.
- Neon first installed a non-release build (a95760eb, debug menu on). Claude rebuilt with RELEASE=1 and swapped it in. Vic's save (Relay HQ B1F, Espeon now Timid with Magic Bounce) passed Save plus two Continues on the release ROM.
- Backups in `.local/qa/claude-fb38/desktop-backup/`.

**FB37, Ash-Greninja back sprite (RELEASE=1 ROM 1552714c, source 5bfed8f3), installed 12-06.**
- Ash-Greninja uses the community back sprite Vic picked (red-blue, shuriken on the back), credited in the README (`a1c8f5b7`, `5bfed8f3`). Sol checked normal and shiny Battle Bond in battle, smoke, validator, availability, save lock, text, and Vic's save carry-over at Wrackford Gym (46,20) with two repeat Continues.
- Guide: types on every trainer Pokémon, default moves for teams with none set, pages for Pokémon outside the dex (Shellder and 98 trainer-only species, legendaries, gift, trade and Frontier Pokémon), Back keeps your place, all sub-area links fixed (132 dead links found by a full crawl), no dashes left (`bdc5b270`, `b267329b`). The build now fails on dead links, bare trainer Pokémon or dashes.
- Guide sweep follow-up installed on Desktop (`2ffb6364`, rebuilt from FB37 ROM `1552714c`, previous guide backed up in `.local/qa/neon-guide-sweep/desktop-guide-backup/`): fixed all 15 guide-side findings from Neon's sweep (`.local/qa/neon-guide-sweep/REPORT.md`): spoiler and "I'm at" filter leaks across search/places/Gyms/TMs/trades/daily/level curve/dex, Ditto moved to postgame, Corwin/Petra/Renn/Orrin prep tips, Surf at Badge 5 in `EMERALD_DIFFERENCES.md`, TM62 Will-O-Wisp, Watch House/Bellmouth Ferry/Lantern Tunnel/Pump House pins, Clay Ridges (4 badges) & Old Quarry Road (2 badges) & Kirlia trade (4 badges), Kyogre/Groudon/Manaphy Egg entries, Pokéfan/Pokémon class & regional form names, WCAG AA type pills and 3×2 desktop Team Planner grid. Verified 0 problems across all 4 `browser-sweep.js` modes (559/294/190/427 pages) and 0 layout/contrast/spoiler leaks in `extended-sweep.js`.
- Queued for Sol (next fix build, postgame-only): `src/frontier_util.c:2612-2613` loads Frontier Brain `sFrontierBrainsMons[].evs` via `MON_DATA_HP_EV + j` (vanilla Emerald order `HP/Atk/Def/Spe/SpA/SpD`), whereas the spreads were written in Showdown order (`HP/Atk/Def/SpA/SpD/Spe`).
- Backups in `.local/qa/claude-fb37/desktop-backup-fb37/` (save d2df8856).

**FB36, Gym teams (RELEASE=1 ROM 12e6e6d4, source c89500c6), installed 12-06.**
- Run note 14: every Gym junior from Gym 4 on has 3 Pokémon, stair-stepped to their ace, with no repeated species in a Gym and none of their Leader's species. Every junior's Pokémon past its evolution level is evolved (three-stage lines all the way). Coldrun's Sealeo pile is now 24 distinct Ice lines. One off-type: Nico's Azumarill (resists Fighting). Dune has Houndoom.
- Leaders and bosses evolve at the same levels: Halda's Ampharos and Lanturn, Corwin's Corviknight, Petra's and Brigid's Vanilluxe. Orrin swaps his birds for Dunsparce and Stantler (Hall team too). No levels changed.
- Wrackford Gym: whole wall boxes and grey-floor trash cans (`768ad5ff`).
- Sol checked compiled parties, legality, smoke, validator, availability, save lock, text, and Vic's save carry-over at Wrackford Gym (46,20). No Gym battles or balance batches were run (Vic is the tester).
- Guide rebuilt from FB36: new teams everywhere; Orrin, Halda, Corwin and Petra prep tips and Stuck lines updated (Lanturn's Bubble Beam, Corviknight's Steel, Vanilluxe's Mirror Coat); badge labels lost their dashes.
- Backups in `.local/qa/claude-fb36/desktop-backup-fb36/` (save 8e6f0095).

**FB35, no more lone scrolling words (RELEASE=1 ROM b89bf597, source e85e7020), installed 12-05.**
- 183 dialogue boxes in 88 maps used to push one word onto its own scrolled line. Each now fits its box: trimmed by a word or two, or split into two boxes at a sentence break (`00b14d90`). Three road signs are one line under their title, and two trade lines can't overflow with a long Pokémon name.
- Sol checked the diff as owner (text only, no events or flags) and kept two clues whole in `e85e7020`: LARCH's bridge readings and the Copperhold boy's WRACKYARD power-line hint.
- The text checker now fails on any em or en dash (`d4acb640`).
- Sol read the changed lines on screen in mGBA and ran the Continue, smoke, validator, availability, save lock and text checks. No full dialogue replay, and no trade or heal run-through.
- Vic's save is unchanged (c2ea47a4). Backups are in `.local/qa/claude-fb35/desktop-backup-fb35/`. The guide was rebuilt from FB35, with the new Stuck help from `84ae6402`.

**FB34, postgame text and page breaks (RELEASE=1 ROM aafd6015, source 56207647), installed 12-05.**
- Text audit chapters 10–11 (postgame): Luma, Rill and the Latios hint now match the game, RUSK and IONA use the canon postgame lines, and the rival's Darkrai debrief points to LARCH's notes and FARWATER SHOALS.
- Neon read FB33's changed lines in mGBA. 30 boxes that scrolled mid-sentence now break at a sentence instead.
- The last old words are gone: logbook and paper drum in LARCH's lab and Tidepool Cave, "PC Boxes" in every party-full line, and "Poké Mart" on the Saltbloom shop sign.
- Three more lines change as the story moves on: the Hush Trench swimmer and the Drowned Gauge worker after the shutdown, and HUGH on MOOR ROAD after the Highmoor signal is fixed. The Survey Log description says LARCH's.
- Sol checked the text diffs (no flags, events or IDs changed) and ran the dialogue, Continue, smoke, validator, availability, save lock and text checks. No full replay, and the Survey Log wasn't checked in the Bag.
- Vic's save is unchanged. Backups are in `.local/qa/claude-fb34/desktop-backup-fb34/`. The guide was rebuilt from FB34 and now says Dowsing Machine instead of Itemfinder.

**FB33, text audit chapters 05–09 (RELEASE=1 ROM b22306d1, source 1fd1d3dd), installed 12-05.**
- 203 more lines reworded in the house style, from Badge 5 to the LEAGUE. More trainers now name the Pokémon they actually use, the Cloudstep hiker points to SLEETFOLD VILLAGE, and every step names where to go next.
- Story lines: VANE explains the missing hour and the blank gauges in plain words and says the piled-up storms will blow themselves out. PELL explains his walkout and mentions IONA. PETRA sends you on to find where the signal comes from. IONA's Hall of Fame line brings back the Wingull and the rival.
- Seven lines now change as the story moves on: two in WINDBREAK after the Signal Tower reset, the CROWN LANDING rival after the shutdown, the mother, the BATTLE HALL desk and the CHART HOUSE clerk after you become CHAMPION, and the LEAGUE gate rival after Rayquaza lands.
- Wording only in the audit commits. Sol checked both diffs (no flags, events, IDs or coordinates changed) and ran the dialogue, Continue, smoke, validator, availability, save lock and text checks. No full chapter replay.
- Vic's save is unchanged. Backups are in `.local/qa/claude-fb33/desktop-backup-fb33/`. The guide was rebuilt from FB33.
- Chapters 10–11 (postgame) are installed in the source (`67440bbc`) and ship in FB34. That finishes the chapter 01–11 audit.

**FB32, text audit chapters 01–04 (RELEASE=1 ROM e2a626f1, source 2c563405), installed 12-05.**
- 224 lines from the opening to Badge 4 reworded in the house style (`docs/phase7/TEXT_AUDIT.md`). Trainers now name the Pokémon they actually use. Each step names where to go next, and the old jargon is gone: Pokémon Center instead of clinic, logbook instead of ledger, and tide gauge, paper drum and pen.
- Five lines now change as the story moves on: the Seabell Dockhand, the Lantern lamp keeper, Lena on Route 2, Larch after Badge 4, and the Reedbud gate after the Sedge Flats battle.
- Wording only. No flags, events, levels or parties changed. Sol checked the diff and ran the dialogue, Continue and text checks.
- Vic's save is unchanged. Backups are in `.local/qa/claude-fb32/desktop-backup-fb32/`. The guide was rebuilt from FB32. It now has a step-by-step walkthrough and "What's here" pins on town maps.
- Chapters 05–07 are installed in the source (`e48771e0`) and ship in FB33.

**FB31, Surf at Badge 5 (RELEASE=1 ROM ff6f99d6, source a2ececba), installed 12-05.**
- Renn gives HM03 Surf with the Dock Badge, along with TM03 Water Pulse. Teach it to a Water-type to cross the bays and harbours. If you already have the Badge, talk to Renn again.
- At Crown Landing, Iona now gives clearance for Hush Trench instead of the HM. A harbour patrol turns you back at the trench until she does. The Lapras gift comes after her clearance.
- No encounters, levels or parties changed. 18 Surf tables now open at Badge 5 and 3 at Badge 7.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-fb31/desktop-backup-fb31/`. The guide was rebuilt from FB31.

**FB30, Bellmouth Gym re-tile, EXP trainer cuts, Continue fix (RELEASE=1 ROM 68a62bd0, source 0b27378d), installed 12-05.**
- Bellmouth Gym re-tiled after Neon's check, with no stray rims in the rock and full rims over every water face. The maze, its walls and the trainers are unchanged.
- Saving anywhere on Bellmouth Gym's floor now resumes in place. Before, about half the floor sent you to the door on Continue.
- EXP pass (Vic approved): 8 route trainers are now ordinary townspeople who keep their lines. They are Sana and Pike (Reedwater Loop), Kell and Eno (Foghorn Walk), Ned, Bryn and Gus (Wrackyard), and Kjell (Frostline Trail). Their rematches are gone. No Bellmouth cut.
- Orrin's win line no longer mentions the bells.
- Sol's static curve: starter median with Exp. Share off / on vs the ace is Tilda 23/25 vs 26, Renn 31/34 vs 34, Halda 34/38 vs 38, and Petra 43/47 vs 56. No battle batches.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-fb30/desktop-backup-fb30/`. The guide was rebuilt from FB30.
- Next, FB31: Surf at Badge 5 from Renn (`docs/phase7/SURF_AT_BADGE5.md`). If you're past Badge 5, talk to Renn to get it.

**FB29, Bellmouth Gym rebuilt as Orrin's Fog Wharf (RELEASE=1 ROM dfc6ad9a, source 2286559c), installed 12-05.**
- Dewford's darkness in a Dewford rock maze. Each junior you beat widens the light, and the Badge lights the room. A run fights Mara, Rue and Nico. Fia and Bramley (new) are optional, on an east branch. The walk is 48 steps.
- Three items at dead ends: Escape Rope, Super Potion and Awakening.
- Also fixed (Neon's check): Highmoor Gym's statues now show CERTIFIED TRAINER after the Badge, and the Wrackford Arena statues have signs.
- Clay's line fix from FB28 is in this build.
- New parties for Vic: Picnicker Fia with Swablu 24 and Minccino 25; Fisherman Bramley with Meowth 25 and Tandemaus 26.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-fb29/desktop-backup-fb29/`. The guide was rebuilt from FB29.
- Claude's fix to Orrin's win line (it mentioned the old bells) ships in the next fix build.
- Sol's test: Frogadier at 28 lost to Orrin after all five juniors; Braixen 25, Grotle 27 and Frogadier 27 lost shorter replays; a Lv. 39 party won. Vic tests balance, so nothing was changed.

**FB28, Cinder Gym rebuilt as Tilda's Ash Pits (RELEASE=1 ROM 113f00be, source 00fcb3e0), installed 12-05.**
- Lavaridge's sand holes on two floors. A pit drops you to the flues below, and a vent blows you back up to the same spot. The juniors buried in the sand pop out when you pass. A run fights 3 of 5: Asha or Dune (new), then Kit or Pyra, then Clay. The walk is 48 steps.
- Two vents lead to item rooms beside the court (Burn Heal and Super Potion). The ledge by Tilda's court is the way out.
- New parties for Vic: Picnicker Asha with Slugma 24 and Numel 24; Hiker Dune with Rolycoly 24 and Litleo 25.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-fb28/desktop-backup-fb28/`. The guide was rebuilt from FB28.
- Claude's fix to Clay's lines (they named the wrong Pokémon) ships in the next fix build.
- Sol's test: Frogadier at 24 beat Tilda by both branches; Braixen at 21 and Grotle at 22 lost replays before the Gym.

**FB27, Reedbud Gym rebuilt as Isla's Terraced Marsh (RELEASE=1 ROM 10107493, source c4eccda0), installed 12-05.**
- Three garden terraces with Fortree's one-way ledges. Basil (new, Lv. 15 Seedot) guards the true ramp on the first terrace, then Sorrel or Mallow, then Taiga before Isla. A run fights 3 of the 4 juniors. The walk is 36 steps.
- The side ramps lead to dead-end pockets with a Paralyze Heal and a Super Potion. You leave by the ramp or hop down a ledge.
- The rotating gates are gone from Reedbud. The statues have the Emerald-format sign with CERTIFIED TRAINER after the Badge.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-fb27/desktop-backup-fb27/`. The guide was rebuilt from FB27.
- Claude's guide-line fix ("The side ramps only lead to dead ends!") ships in the next fix build.
- Sol's test: Braixen at 18 beat Isla; Grotle at 19 and Frogadier at 18 lost. Vic approved Basil's party and Isla as they are (12-05).

**FB26, Saltbloom Gym rebuilt as Gemma's Salt Cuts (RELEASE=1 ROM 327504c5, source bf5e625c), installed 12-05.**
- A Rustboro-style rock maze. Take the left cut (Ellis) or the right cut (Nava), then Cole in the last cut. A run fights 2 of the 3 juniors, with no new juniors. The walk is 28 steps.
- Every Gym sign now uses Emerald's format: "[TOWN] POKéMON GYM / LEADER: [NAME]".
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-saltwickgym/desktop-backup-fb26/`. The guide was rebuilt from FB26.
- Claude's fixes to four lines (Ellis's and Nava's Pokémon, Cole's intro, the statue sign) are in the revised FB26 (ROM c3ac5619, built from 59ead9c1), which replaced 327504c5 on the Desktop the same night.
- Sol's test: every starter beat Gemma after healing, and lost when going straight in after the juniors. Vic tests balance, so nothing was changed.

**FB25, Coldrun Gym rebuilt as Petra's Frozen Intake (RELEASE=1 ROM ac273b02, source ae163e26), installed 12-05.**
- Sootopolis cracked ice over three floors. A tile cracks when you step on it and gives way on a second step, and the stairs open once every tile is cracked. A fall drops you into a new intake cellar, with a ladder back to the entrance.
- Mina's pressure log now thaws the iced-over entrance stairs, replacing the old footbridge.
- A clean run fights the 4 landing juniors. The 3 in the cellar fight only if you fall or climb down. Two are new: Tern and Oona, Lv. 41–42.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-coldrungym/desktop-backup-fb25/`. The guide was rebuilt from FB25. The Highmoor guide polish is in this build.
- Sol's two live Petra attempts, with a Lv. 46 Delphox, both whited out. Vic tests balance, so nothing was changed.

**FB24, Highmoor Gym rebuilt as Corwin's Weather Vanes (RELEASE=1 ROM ff20a034, source 29ff8c60), installed 12-05.**
- Fortree rotating gates in a planter maze. Push an arm and the whole vane swings if nothing blocks it. Five vanes, and no way to get stuck.
- A run fights 4 of the 5 juniors (Finch, Shear, Kite, Sidra); Eider is optional. No new juniors.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-highmoorgym/desktop-backup-fb24/`. The guide was rebuilt from FB24.
- Claude's guide-line polish (the type tip) goes into the next fix build. The Copperhold Tansy line from FB23 is in this build.
- Sol's one live Corwin attempt, with the party that had just fought four juniors (Greninja Lv. 41), lost to his Staraptor. Vic tests balance, so nothing was changed.

**FB23, Copperhold Gym rebuilt as Halda's Relay Hall (RELEASE=1 ROM 6d88dc8d, source c9245a11), installed 12-05.**
- Mauville-style barrier switches. Every floor switch swaps the red and green beams, and the switch you just pressed won't swap them back.
- Three stages: the intake hall, a choice of two lanes, then a choice of two alcoves. A run fights 4 of the 7 juniors. Two are new (Tansy and Cato, Lv. 31–32). After the Badge, every beam stays off.
- Vic's save is unchanged and carried over in Sol's check. Backups are in `.local/qa/claude-copperholdgym/desktop-backup-fb23/`. The guide was rebuilt from FB23.
- Claude's line polish for Tansy goes into the next fix build. The Wrackford polish from FB22 is in this build.


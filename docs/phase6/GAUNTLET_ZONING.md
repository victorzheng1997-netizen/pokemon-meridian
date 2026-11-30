# Phase 6 zoning: Gull's Rest Island and the Gauntlet

**Status:** **Approved by Victor on 2026-11-28** with every §5 recommendation. Written by Claude on 2026-11-28, from Victor's [Gauntlet decision](../ROADMAP.md#the-gauntlet-victor-2026-11-28) and Neon's [Frontier source audit](../../.local/qa/neon-gauntlet-audit/report.md). Planning only: nothing here is built until the League is finished (working pace: don't build ahead of polish).

## 1. What the player gets

After the Hall of Fame, the ferry from Crown Landing opens. It sails Route 16, Ferry Run, to **Gull's Rest Island**, a lived-in harbor town that is Meridian's postgame home. The town holds:
- **The Gauntlet:** Emerald's seven Battle Frontier facilities (Tower, Dome, Palace, Arena, Factory, Pike and Pyramid), with Emerald's mechanics running on the Gen 9 engine.
- **Battle Points and their uses:** the Exchange Corner (items, vitamins, decor), the move tutors, the Ranking Hall, the IV judge and the symbol-reward host.
- **The rest of the postgame:** trainer rematches, a clinic and a shop, and the ferry home. The optional Farwater Shoals route (17) is a second way back.

## 2. Key findings from Neon's audit

- **No new map IDs for the facilities.** All 29 facility rooms (Group 26) are reused in place. Their internal challenge warps and C checks stay untouched. Only the **lobby exit warps** in `map.json` change, to point at Gull's Rest. The same goes for the shared rooms (Exchange Corner, Lounge7 tutors, Ranking Hall, Lounge1 IV judge, Scott's House).
- **Saves are clean.** Meridian never touches `SaveBlock2->frontier` or any Frontier flag or var. A new game already zeroes the Frontier record (`ClearFrontierRecord`). Meridian's Continue handler hands Group 26 maps to the vanilla path, so saving inside a facility, including mid-Pyramid, behaves as in Emerald. Never toggle the `FREE_*` save flags.
- **All seven engines are active and unstubbed** in the pinned expansion, with Gen 9 battle mechanics inside them. The Palace AI and the Arena judge are already updated. The Dome's only TODO is cosmetic bio text.
- **Pools are data-only fixes.** `gBattleFrontierMons` has 882 sets. None are missing or banned, but:
  - 73 sets have Gen 3 physical/special mismatches (for example a Modest Alakazam with three elemental punches);
  - 25 sets use moves outside the expansion learnsets;
  - 130 move slots use moves that SV cut.

  The Brains' teams have the same split problems. Of Meridian's dex, only Rayquaza is Frontier-banned, which matches the official rules.
- **Brains are one table.** `gFrontierBrainInfo` and `sFrontierBrainsMons` (`frontier_util.c`) use vanilla trainer slots 805–811, so they don't touch the 1016 cap.
- **Hard links to handle:**
  - The Frontier Pass map screen is hard-coded to the Hoenn Frontier (`frontier_pass.c`).
  - `FLAG_SYS_FRONTIER_PASS` is granted in the Reception Gate.
  - The Frontier heal location is Hoenn's.
- **Pyramid:** its floor generator indexes `LAYOUT_BATTLE_PYRAMID_SQUARE01..16` by offset, so that layout order must never change. It carries the highest test risk: floors regenerated on Continue, the Battle Bag, and the party restored on loss or retire.

## 3. The hub is two outdoor maps (a tileset constraint)

Emerald draws the facility exteriors in **two secondary tilesets**:
- `BattleFrontierOutsideWest` has the Pike, Dome and Factory, and the ferry dock.
- `BattleFrontierOutsideEast` has the Tower, Arena, Palace, Pyramid, Ranking Hall and Exchange.

One map can only use one secondary, so Gull's Rest is **two connected outdoor maps**, each an original layout built from native pieces:

| Map | Tilesets | What's there |
| --- | --- | --- |
| **Gull's Rest Harbor** (west) | General + BattleFrontierOutsideWest | The ferry landing and the island's arrival. The town itself: houses, a clinic and shop, the rematch hall and residents. The **Pike, Dome and Factory**. The pass desk, if we skip the Reception Gate. |
| **Gull's Rest Heights** (east, uphill) | General + BattleFrontierOutsideEast | The **Battle Tower** as the island's landmark at the top. The **Arena, Palace and Pyramid**, the **Ranking Hall** and the **Exchange Corner**. Lounges for the tutors and the IV judge, and the symbol-reward host. |

The two maps share a map connection, a road up from the harbor, so every door is a short walk from the ferry. Composition follows the usual standard: a landmark (the Tower) visible from the harbor, readable routes, purposeful side paths, a score of 8+, and no Frontier tile-for-tile copy.

**New Group 75 IDs (estimate):**
- Harbor and Heights (2 outdoor).
- Gull's Rest clinic and shop interiors (2, or 1 combined).
- A rematch hall (1).
- Ferry Run (1 sea route).
- Farwater Shoals (1, optional).

That's about 6–7 maps, plus a new Gull's Rest heal location. The facility rooms themselves need none.

## 4. Getting there and back

- **Out:** Crown Landing's ferry office (map 103) currently says there are no sailings. After the Hall of Fame its clerk sells passage, and a short sail scene lands the player at the Harbor quay. Route 16, Ferry Run, is the sea channel in between. It can be surfed both ways once it opens, so the island is never a one-way trip.
- **Back:** the ferry home from the Harbor quay, or Surf back on Ferry Run (or Farwater Shoals).
- **Heal and respawn:** a new `HEAL_LOCATION_MERIDIAN_GULLS_REST`, not Hoenn's Frontier heal location. A whiteout inside a facility follows the facility's own rules: the Pyramid returns to its lobby.

## 5. Questions for Victor

1. **Frontier Brains.**
   - **A. Meridian characters (recommended).** Seven figures from the existing cast, using existing sprites and trainer pictures: data and text only, with no new art and no new trainer slots. Candidates: Iona, Finn, Vane (redeemed), and Gym Leaders picked to suit each facility. It keeps the Gauntlet feeling like Meridian.
   - **B. Emerald's seven** (Anabel, Tucker, Spenser, Greta, Noland, Lucy and Brandon), unchanged. Least work, but they'd be strangers with no story in Meridian.
2. **Pool legality.** Run Sol's trainer-legality checker over the Frontier pools. Fix every learnset failure and the 73 split mismatches, and replace SV-cut moves, so the Gen 9 legality gate holds here too. All data swaps (Sol, size M). **Recommended yes.** The gate doesn't relax for the postgame.
3. **Meridian species in the pools.** Add Meridian's 65 Gen 4–9 dex species to the opponent and Factory rental pools (data-only)? That gives rentals and opponents the player's own region. **Recommended: yes, as a later Wave 1 step,** after the legality pass.
4. **Frontier Pass map screen.** Disable its Map button for now (small), or redraw it for Gull's Rest (art and C, Phase 7)? **Recommended: disable now, redraw in Phase 7.**
5. **Extras.** In: the IV judge, the Nature Girl (with the Palace), the symbol-reward host (Scott's role, given to a Meridian character) and the BP move tutors. Your call on the flavor rooms: the BP gambler, the "featured facility" maniac and the Skitty↔Meowth trade. Out: the Sudowoodo static and the Artisan Cave Smeargle, since they're Hoenn extras and not in our dex plan.

**Decided (Victor, 2026-11-28):**
1. Meridian Brains (A), drawn from existing sprites. Claude proposes the seven names in the G1 brief. Vane's place there depends on the story.
2. Sol's legality checker covers every pool and Brain set, cut moves included.
3. Meridian's 65 Gen 4–9 species join the pools after the legality pass, as a later G1 step.
4. The Pass Map button is disabled now. The redraw goes to the Phase 7 notes.
5. The IV judge, Nature Girl, symbol host and BP tutors are in; Sudowoodo and Smeargle are out. The gambler, the maniac and the trade are optional flavor, added in G0 only if they're cheap.

## 6. Building order (waves)

| Wave | Pieces | Owners |
| --- | --- | --- |
| **G0: the island** | Harbor and Heights composition; Ferry Run; the clinic and shop; heal location; pass grant; the Pass map decision; the shared rooms retargeted (Exchange, tutors, Ranking Hall, IV judge, symbol host); the ferry from Crown and the return. | **Claude:** both hub maps and Ferry Run, scores. **Sol:** IDs, warps, ferry scene, pass grant, heal location, retargets. **Neon:** ferry and Continue matrix, BP spend through Continue. |
| **G1: pools + Tower, Factory, Arena** | The legality pass on the pools and the Brains (§5.2), then the three most-used facilities. Proves BP earning, `LOBBY_SAVEWARP`, the rental and swap UI, and mid-streak Save/Continue. | **Sol:** data and wiring. **Neon:** streak and Continue runs. **Claude:** door and lobby review, Brain dialogue edit. |
| **G2: Dome, Palace** | The bracket and preview UI, and the Palace's nature AI under Gen 9 moves. | Same split. |
| **G3: Pike, Pyramid** | The highest test risk, last. Full Pyramid matrix: Continue mid-floor, loss and retire restoring the party and Bag, a full Battle Bag, the held-item gate, and the summit Brain. | Same split; Neon runs the long matrix. |

Each wave is committed, walked and passed before the next. The facility interiors are native and keep their own look, so my scores cover the two hub maps, Ferry Run and the doors, plus a lobby sanity check.

## 7. Checks and acceptance

- **Every lobby exit lands on its own Gull's Rest door**, both ways. The challenge-internal warps are untouched (spot check each facility).
- **Old saves:**
  - A legacy save before the Hall of Fame can't reach the island.
  - A Hall of Fame save continued into the ferry gets a clean Frontier record.
  - Saves inside each lobby and mid-challenge continue correctly, including mid-Pyramid floor regeneration.
- **The Gen 9 legality gate** holds on every pool and Brain set (Sol's checker, logged).
- **BP earned in each facility** can be spent at the Exchange and the tutors, and survives Continue.
- **Symbols** award at the right streaks for the chosen Brains. The symbol host's rewards work.
- **Losing:** whiteout and loss in each facility return to the right place. No facility loss sends the player to a Meridian clinic by mistake.
- **No regressions:** Rayquaza is still banned. Crown's battle hall preview now points to a real place.

## 8. Hub composition plan (Claude, 2026-11-28)

G0 groundwork started while Neon runs the Phase 5 campaign walk. Nothing here is reachable before the Hall of Fame.

**Both maps:** 56 × 48, joined at the Harbor's east edge and the Heights' west edge, with offset 0. The town road crosses the seam at about y 28–33, so the facilities sit a short walk apart. The PC and Mart buildings are General-primary pieces, so a clinic can stand on either map. The facility buildings, flags, arches, planters and white fences come from each map's own Frontier secondary. Ground and cliffs use General's brown cliff set: `007C` crest, `00A9` body, `00CE` foot, the `0074`/`0075`/`007D` diagonal corners and `0073` side mass. The tiler is a rule tiler in the style of `cledge.py`, with explicit high and low marks.

| Map | Area (approx. cells) | What's there |
| --- | --- | --- |
| **Harbor** (OutsideWest) | north plateau x 4–30, y 2–18 | **The Dome** on a fenced plaza, with stairs down on the south side. It's the first big building you see from the quay. |
| | northeast x 34–52, y 4–26 | **The Pike** in its moat garden, entered from the south. |
| | west terrace x 3–20, y 20–33 | **The Factory** with a planter forecourt. |
| | town x 20–55, y 26–38 | The main street: the **clinic** (PC exterior, with a mart counter inside), the **rematch hall** (large hall exterior), two homes and the **pass desk**. The road leaves by the east edge. |
| | quay x 14–34, y 38–47 | A stone pier into the south sea, with flags and the ferry berth. The sea is surfable to the south and west, for Ferry Run. |
| **Heights** (OutsideEast) | top centre x 22–40, y 0–16 | **The Battle Tower**, clipped by the north edge the way Emerald draws it. It's the island's landmark, framed by the road climbing from the seam. |
| | northwest x 3–15, y 6–15 | **The Palace** in its temple garden, inside the tree groves. |
| | east x 38–55, y 2–17 | **The Pyramid** on its sand plaza. |
| | lower east x 40–54, y 26–37 | **The Arena** hall on its rock pad, below the terrace. |
| | lower town x 2–36, y 27–44 | The **Exchange Corner** and **Ranking Hall** on the north row with the IV judge (Lounge1). On the south row are the Nature Girl (Lounge5), the tutors (Lounge7) and the symbol host (Scott's house). Stairs climb to the Tower terrace at x 32–35. |

Order: the Harbor first, then the Heights. Each is handed to Sol with every door, warp, NPC and sign cell, then walked and scored. Ferry Run's size and edge are set after the hub, once Sol reports which Crown Landing edges are free.

## 9. G0 reservations (Sol)

| Group 75 slot | Map | Layout |
| ---: | --- | --- |
| 128 | `MERIDIAN_GULLS_REST_HARBOR` | 903, 56×48, General + BattleFrontierOutsideWest |
| 129 | `MERIDIAN_GULLS_REST_HEIGHTS` | 904, 56×48, General + BattleFrontierOutsideEast |
| 130 | `MERIDIAN_GULLS_REST_CLINIC` | Existing Emerald Pokémon Center 1F |
| 131 | `MERIDIAN_GULLS_REST_REMATCH_HALL` | Existing Battle Frontier Lounge 1 layout, the 13×8 room used by Lounge 2 |
| 132 | `MERIDIAN_ROUTE16_FERRY_RUN` | 905, unconnected 20×20 placeholder |
| 133 | `MERIDIAN_ROUTE17_FARWATER_SHOALS` | Reserved next slot. No map header or layout yet. |

Heal location 55 is `HEAL_LOCATION_MERIDIAN_GULLS_REST`, inside the clinic at (7,4). The Harbor and Heights connect at offset 0. Current Harbor placeholders are quay arrival (10,36), return clerk (10,35), Pass desk (14,35), clinic door slot 0 at (23,28), and rematch hall slot 1 at (29,28). The fixture ferry sells an outbound ticket for ¥500 and offers a free return. Native lobby and shared-room exit slots are paired in the [door draft](../../.local/qa/sol-gauntlet-g0/lobby-exits.md) pending Claude's door cells.

**Ferry Run seam.** Crown's west, east and north edges have no registered connection. Both side edges have Surf water on rows 41–44. North has no walkable or surfable edge approach. South is committed to Victory Strait and Hush Trench, with x 29 the only column between their projected spans. The [regional sketch](../maps/meridian-region-plan.svg) sends Ferry Run west out of Crown, then south to Gull's Rest. Crown's southwest water is the natural seam, with the post-league gate to be designed alongside the composed shore.

## 10. Hub layout handoff (Claude, 2026-11-28)

These cells replace the provisional Harbor cells in §9. **Draft layouts v2** are installed (the cells below are v2):
- Harbor `map.bin` sha256 `58ef0e87…` (v2)
- Heights `map.bin` sha256 `f9b50b5b…` (v2, with the rail continued across the seam)
- Both borders are sea `0x0170`.

Composer: `.local/qa/claude-gullsrest/harbor.py` and `heights.py`. Every door cell holds the native door word of its facility. The cell south of each door is walkable. Scores come after the mGBA walk.

**Harbor** (`MERIDIAN_GULLS_REST_HARBOR`):

| Event | Cell | Note |
| --- | --- | --- |
| Warp → Dome lobby | (22, 14) | |
| Warp → Factory lobby | (8, 28) | |
| Warp → Pike lobby | (40, 15) | the snake's mouth |
| Warp → clinic | (19, 29) | PC exterior |
| Warp → rematch hall | (27, 30) | |
| Warp → home | (43, 32) | resident home; the interior is Sol's choice |
| Signs | Dome (18, 15) · Factory (13, 33) · Pike (43, 18) · clinic (20, 29), (21, 29) | |
| Ferry arrival | player at (26, 44) facing north; ferry at (26, 46) | the pier is x 20–32, y 37–45 |
| Pass desk NPC | (19, 36) facing east | beside the pier head |
| Connection | east → Heights, offset 0 | walkable crossing y 34–36; the rest of the edge is rock or fence on both sides |

**Heights** (`MERIDIAN_GULLS_REST_HEIGHTS`):

| Event | Cell |
| --- | --- |
| Warp → Battle Tower lobby | (27, 14) |
| Warp → Palace lobby | (9, 14) |
| Warp → Pyramid lobby | (47, 13) |
| Warp → Arena lobby | (47, 31) |
| Warp → Exchange Service Corner | (12, 31) |
| Warp → Ranking Hall | (21, 31) |
| Warp → Lounge1 (IV judge) | (30, 32) |
| Warp → Lounge5 (Nature Girl) | (17, 43) |
| Warp → Lounge7 (tutors) | (25, 43) |
| Warp → Scott's house (symbol host) | (33, 43) |
| Signs | Tower (24, 17) · Palace (7, 14) · Pyramid (51, 14) · Arena (44, 36) · Exchange (9, 32) · Ranking Hall (18, 32) |
| Connection | west → Harbor, offset 0 (crossing y 34–36) |

The terrace stairs are x 36–39, y 24–26.

**Ferry Run edge (decided, Claude):** Ferry Run leaves Crown Landing's west edge, through the Surf water at y 41–44, and runs south to the Harbor's west sea (x 0, y 39–47). That matches the region SVG. Its size is set in the Ferry Run slice.

**v2 (2026-11-28), after the first mGBA walk.** The seam showed garbage, because a connected map is drawn with the current map's secondary tileset. So the cells within 9 columns of the seam now use only General primary tiles, on every row visible from the other side. The Pike moved west, the Harbor home moved below the Pike, and a sea cove and a tree belt now run across the seam. On the Heights, the Exchange, the Ranking Hall and the IV judge moved east, and so did the terrace stairs. The seawalls on both maps use the primary fence and rock face near the seam. Below the cove there's no walkable crossing above row 34; the road crossing is y 34–36.

## 11. Frontier Brains (Victor approved, 2026-11-29)

All seven are existing Meridian characters with existing art:

| Facility | Brain | Wave |
| --- | --- | --- |
| Battle Tower | **Iona**, the Champion, on the island's landmark | G1 |
| Battle Factory | **Corwin**, a tinkerer for the rental machine | G1 |
| Battle Arena | **Finn**, the rival's fighting spirit | G1 |
| Battle Dome | Sable | G2 |
| Battle Palace | Liss | G2 |
| Battle Pike | Mira | G3 |
| Battle Pyramid | Petra | G3 |

Vane takes a seat only if the story allows it. Sol drafts the Brain lines and Claude edits them.

## 12. G1 review (Claude, 2026-11-29)

**Accepted.** Sol's checker fix is `7db5c6f`, and the G1 integration is `79bc6b1` (ROM `06bdb43a…`).

**Pools and Brain teams.**
- 282 stock sets were repaired in place. All 882 IDs keep their species, items, natures and EVs.
- 65 Meridian sets were added at IDs 882–946.
- The Lv. 50 audit is clean: zero issues across 947 pool sets and 42 Brain sets. Rayquaza stays banned.
- The review table reads sensibly: like-for-like replacements, with categories kept.
- The Brain teams fit each character: Iona's rain and Steel, Corwin's birds, and Finn's Crown-match partners.

**Brain lines.** They're short and warm, and need no edits.

**Native checks (Sol).**
- Each Brain appeared at the right bout, and Iona's silver symbol was awarded.
- Each loss returned to that facility's lobby.
- Lobby Save and Continue, plus rest-and-continue, worked in all three facilities. The Tower's `LOBBY_SAVEWARP` behaved natively.
- Factory rental and swap worked, and the Arena's three-turn judge was reached.
- BP was earned in each facility, spent at the Exchange, and kept through Continue.

**Not covered.** The doors and lobbies are unchanged since the G0 v2 walk. Corwin's and Finn's symbol screens, gold and repeat Brain bouts, doubles, full seven-bout streaks, the BP tutors and recorded replays weren't sampled. They go to Neon's streak matrix after its reset.

Next is **G2: Dome and Palace**, with Sable and Liss.

## 13. G2 review (Claude, 2026-11-29)

**Accepted.** Sol's `44d8dfb`, ROM `f14cb7c4…`.
- **Brains.** Sable (#806, Drake's art) runs dragons: silver Altaria, Flygon and Haxorus; gold Salamence, Garchomp and Altaria. Liss (#807, Glacia's art) runs Fairies: silver Mawile, Azumarill and Clefable; gold Gardevoir, Sylveon and Mawile.
- **Legality.** Zero issues across 947 pool and 42 Brain sets. The validator passed.
- **Dome (Sol's native checks).** Preview, bracket navigation, the two-Pokémon pick and a full four-round championship all worked. Resting after round one kept the bracket through Continue. BP was earned and spent. Sable was drafted into tournament five, and a loss returned to the lobby.
- **Palace (Sol's native checks).** Rest and Continue worked, and the seventh bout paid 4 BP that was kept. Liss appeared at bout 21, and a loss returned to the lobby. The nature styles picked native moves for three natures. The Nature Girl in Lounge5 works.
- **Lines.** Short and in character, with no edits. One consistency nit for the next Sol brief: Liss's symbol lines don't ask for the FRONTIER PASS the way the other Brains' do.
- **Not covered.** Symbol screens, gold and repeat fights, doubles, low-HP style shifts and recorded battles go to Neon's matrix.

Next is **G3: the Pike and the Pyramid**, with Mira and Petra.

## 14. G3 review (Claude, 2026-11-29)

**Accepted.** Sol's `13051b4`, ROM `b4ab6acd…`. All seven facilities are now playable.
- **Brains.** Mira (#810, Phoebe's art) is Ghost: silver Froslass, Mimikyu and Chandelure; gold Gengar, Mismagius and Dusknoir. Petra (#811, Glacia's art) is Ice: silver Abomasnow, Froslass and Walrein; gold Alolan Ninetales, Mamoswine and Frosmoth. Their lines are in character and need no edits. Liss now asks for the PASS.
- **Pike (Sol's native checks).** Hints and doors, the wild, single-trainer, double-trainer, status and heal rooms, Mira at room 28, Continue at room 3, retreat and loss restoration, and BP.
- **Pyramid (Sol's native checks).** Generated exits, exact mid-floor regeneration, the held-item gate, the full-Bag refusal, retire with the party and Bag restored, Petra at floor 21, and BP. Both loss paths restore the party and Bag. The floor and square IDs are intact (361–377).
- **Pyramid fix.** Sol found and fixed a real freeze: the synchronous resume warp is now deferred to the frame table. Interrupted Continue reaches the lobby.
- **Legality.** 947 pool, 42 Brain and 320 Pyramid wild sets pass. 76 wild slots were repaired, including Weezing. The validator passed.
- **Not covered.** Gold and repeat bouts, the symbol screens, full Pike clears, and the wider Pyramid seed and Battle Bag matrix. All of these go to Neon's matrix.

## 15. Ferry Run layout handoff (Claude, 2026-11-30)

`MeridianRoute16FerryRun` is now **32 × 56** (General + Pacifidlog). Its `map.bin` is installed (sha `acdec654…`) and the border is sea. **The layout registration must change from 20×20 to 32×56 before the next build.** The composer is `.local/qa/claude-ferryrun/ferry.py`, with the plan in `plan.txt`. It uses only General primary tiles, because Crown Landing (Lilycove) and the Harbor (FrontierWest) both draw it.

**Connections** (both on Ferry Run's east edge):
- **Crown Landing:** FR east ↔ Crown west at offset **−41** from FR, so Crown rows 41–44 (its west sea) meet FR rows 0–3. From Crown's side it's west at **+41**.
- **Gull's Rest Harbor:** FR east ↔ Harbor west at offset **+4** from FR, so Harbor rows 0–47 meet FR rows 4–51. From the Harbor's side it's west at **−4**. The surfable crossing into the Harbor is FR rows 42–51 (Harbor rows 38–47, the south sea under the seawall).

**Route shape:** from Crown, the channel runs west along the top, then south past a wooded headland (x 17–31, rows 4–41, unreachable). It turns east below the headland to the Harbor's south sea, around five small islets.

**Gate (Sol):** Ferry Run must stay unreachable before the Hall of Fame. Gate it by Surf at Crown's west sea, for example a moored ferry or a patrol boat on FR rows 0–3 near x 28–31 that leaves when `FLAG_IS_CHAMPION` is set. Run the pre-unlock bypass check.

**Content (Sol):** 4–6 swimmer and sailor trainers in the channel, with lines of sight crossing the lane, and a Surf/rod table for postgame levels.

**Seam fixes riding along (Claude):**
- Crown Landing's sand strip at x 4–8, rows 38–39 became grass, because the Lilycove tiles showed from FR (Crown `map.bin` `51cc2a9c…`).
- The Harbor seawall's flags now start at x 9 (Harbor `map.bin` `b7254321…`).

## 15. Streak and Continue matrix (Claude, 2026-11-29)

**Passed, and Phase 6's last piece is done.** Neon was out, so Claude ran the matrix on the final ROM, `bc6c1d33…` (`04389fd`), using copies of Sol's G1–G3 controllers plus `pyramid_matrix.py` and `rest_matrix.py`. Everything is in `.local/qa/claude-streak/` (`PLAN.md`, `logs/`), and Sol's folders are untouched.
- **Regression baseline.** All 31 of Sol's G1–G3 checks pass on the final ROM. The 12 first-run failures were all in the harness (RNG battle losses, the rival's rename from Finn, a missing save link, a stale HP offset, the flee cursor, and a Rookidee draw specific to Sol's ROM). None was a game bug.
- **Brains, silver and gold, all seven facilities.** Each one appeared at the right streak (gold only once silver was held). Beating them set the matching `FLAG_SYS_*` symbol, and the symbols survived Save and Continue.

  | Facility | Brain | Silver team | Gold team |
  | --- | --- | --- | --- |
  | Tower | Iona | Pelipper, Lanturn, Drednaw | Kingdra, Lapras, Metagross |
  | Dome | Sable | Flygon, Haxorus | Garchomp, Altaria |
  | Palace | Liss | Mawile, Azumarill, Clefable | Gardevoir, Sylveon, Mawile |
  | Arena | the rival | Lycanroc, Pelipper, Roserade | Magnezone, Roserade, Lycanroc |
  | Factory | Corwin | Swellow, Corvisquire, Pelipper | Staraptor, Corviknight, Talonflame |
  | Pike | Mira | Froslass, Mimikyu, Chandelure | Gengar, Mismagius, Dusknoir |
  | Pyramid | Petra | Abomasnow, Froslass, Walrein | Alolan Ninetales, Mamoswine, Frosmoth |

  These wins are flow checks, not balance checks. The foes were held at 1 HP, and where a Brain outsped the test party (Corwin, gold Petra), the player's Pokémon was also kept at full HP and given maximum Speed. The gold Brains' difficulty goes to the Phase 7 balance pass.
- **Pyramid.** Continue mid-floor on floors 1, 3 and 7 restores the identical layout, exit, objects, position and Battle Bag. Four streak values produced 8 distinct generated floors, and every exit was walked. The held-item gate, the full-Bag refusal, retire, wild-loss restoration and interrupted Continue all pass.
- **Pike.** A full seven-door round (single, NPC, partial heal, status, hard battle, full heal, single) ends with the BP award and the party restored in the lobby. Continue at room 3 and retire pass.
- **Tower doubles.** The doubles counter starts a double battle (flags `0x10d`), and a mid-streak rest then Continue leads into another double battle.
- **Recorded battles.** After a Tower win, "Record your battle" writes the record ("…'s battle was recorded on the FRONTIER PASS"), and Continue resumes the streak.
- **BP tutors.** The left tutor taught Body Slam for 48 BP (100 → 52), and the spend survives Continue.
- **Symbol host.** All seven silver symbols earn the Lansat Berry and all seven gold the Starf Berry, and both reward flags survive Continue.
- **Clean record.** Neon's legacy Hall of Fame save and the post-ferry harbor save both have no streaks, no BP and no symbols.
- **Not re-tested.** The Palace's low-HP style change is unmodified engine code. Watching a recorded battle from the Pass wasn't tested, and neither were the Tower's 50- and 100-streak shields.
- **Content finding (not a matrix failure).** The symbol host still speaks as **SCOTT**, word for word from Emerald ("my dream come true…"). §4 gave that role to a Meridian character, and Emerald names aren't allowed. It needs a Meridian name and new lines. Logged in the Phase 7 notes for Victor to choose the character.

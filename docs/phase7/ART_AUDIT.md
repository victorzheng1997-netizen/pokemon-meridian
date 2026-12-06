# Piece 25: art audit (Claude, 2026-12-02)

**Scope.** Every non-map graphic the player sees, plus the original artwork left open from Phase 1.

**Builds.** Private build in `.local/qa/claude-p25/engine`, ROM SHA-256 `18cae560233bdfa8a3e2c0744baa51385c2d0f2490a3853a701cb8a54c5889d8` (HEAD `88a6b934` plus the intro fix below). The shared engine stayed with Sol for piece 31. Key frames are in `.local/qa/claude-p25/key-*.png`, and the frames and driver scripts are in `.local/qa/claude-p25/`.

## What Phase 1 left open

The [Phase 1 closeout](../ROADMAP_ARCHIVE.md#phase-1-closeout-notes) asked to "replace the inherited title backdrop and temporary portraits with original native-resolution art". The 2026-11-17 and 11-18 [development log](../DEV_LOG.md) entries name the same three items. The 11-19 log adds Isla.

| Planned | Exists now |
| --- | --- |
| **Title.** Typeset the game name and disable quickstart. | Done in Phase 1. `meridian_version.png` is a native 128×32, 4bpp, 5-colour banner. |
| **Title.** An original backdrop. | Not done. Still Emerald's Rayquaza backdrop, cloud layers and "© 2005 GAMEFREAK inc." line. The opening movie is also Emerald's: the copyright card, the PRET × RHH card, the Game Freak logo, Brendan cycling, and Groudon, Kyogre and Rayquaza. |
| **Portraits.** Original art to replace the temporary portraits. | Not done. Every Leader, Elite Four member and Brain uses an Emerald named character's art, or FRLG Erika's. The Champion uses a generic class picture (C2). |
| **Legacy region map.** | Done in slice 6c: Meridian Town Map, Pokédex AREA and Fly map art. |
| **Isla.** Matching original art. | Not done (C1). |

## Inventory and findings

Status codes: **OK** means native and correct. **Fixed** means fixed in this piece. **Sol** means it needs Sol. **Vic** means it needs Victor's decision.

### Title and intro

| # | Item | Native? | Origin | Status |
| --- | --- | --- | --- | --- |
| T1 | Intro speech text box | Yes | Meridian text | **Fixed.** `intro.inc` lacked the trailing `\p` that the stock strings have. Two pages printed over old lines, showing "Let's fill in your field card.: coast / has been strangely quiet.", and Larch's "I study the Pokémon on our coast." flashed past unread. Fixed, then confirmed in mGBA. |
| T2 | "This is what we call a “POKéMON.”" | Yes | Engine text | **Sol.** `main_menu.c` prints `gText_ThisIsAPokemon` (`strings.c:46`). Meridian's `gText_Birch_Pokemon` ("Lotad is a good survey partner.") is dead text. |
| T3 | Title backdrop and opening movie | Yes | Emerald | **Vic.** See decision 2. |
| T4 | MERIDIAN banner | Yes | Meridian edit | OK |
| T5 | Professor picture in the intro | Yes | Birch art | **Vic (decision 1).** It reads as Larch in the intro, but Larch's field sprite is `SCIENTIST_1`, so the two don't match. |
| T6 | Naming, gender and main menu screens | Yes | Engine | OK |

### Characters

| # | Item | Status |
| --- | --- | --- |
| C1 | **Isla.** Field sprite is Phoebe, battle picture is Erika (FRLG). These are visibly different people. | **Vic and Sol** |
| C2 | **Champion Iona.** Field sprite is `WOMAN_4`, battle picture is Cooltrainer F, a generic class picture. They don't match, and the Champion has no portrait of her own. | **Vic and Sol** |
| C3 | **Duplicates.** Glacia's art is both Petra (Leader) and Liss Oren (Elite Four). Phoebe's field sprite is both Isla and Mira Vex. | **Vic** |
| C4 | **Temporary portraits.** Each Leader and Elite Four member pairs an Emerald character's field sprite with the matching portrait, and the pairs are internally consistent: Gemma is Roxanne, Corwin is Brawly, Tilda is Flannery, Orrin is Norman, Renn is Juan, Halda is Anabel, Petra and Liss are Glacia, Anvil is Sidney, Mira is Phoebe and Sable is Drake. The Brains reuse their owner's picture. | **Vic** (decision 1) |
| C5 | **Sluice workers** use Team Aqua grunt pictures and field sprites, with the Aqua emblem, plus Sailor. | **Vic** (part of decision 1) |
| C6 | Rowan and Marin use Brendan and May art, the player uses Brendan and May, and generic trainer classes use engine art. | OK |

### Pokémon

| # | Item | Status |
| --- | --- | --- |
| P1 | **Ash-Greninja back sprite.** (12-06: Vic saw the native back in battle and chose the community sprite again; restored, credited in README.) `meridian_back.png` is 64×64 with 12 colours on the shared palettes, so it fits the hardware limits. It adapts a community DPPt-style back by MM980 from PorousMist326's resource. It is cropped closer and drawn more coarsely than the expansion's native `ash/back.png`, which ships unused. The credit appears only in `TECHNICAL_ARCHITECTURE.md`, not in the game credits or the README. | **Vic** (decision 3) |
| P2 | Every other front, back, icon and follower sprite is engine-native. Piece 12 audited followers. | OK |

### Menus, maps and documents

| # | Item | Status |
| --- | --- | --- |
| M1 | Town Map, Pokédex AREA and Fly map: Meridian art, native 8bpp, 31 colours, 225 tiles. The Town Map and cursor labels were checked in mGBA. The Fly map uses the same graphic and was verified in slice 6c. | OK |
| M2 | Frontier Pass map: redrawn for Gull's Rest (piece 23). | OK |
| M3 | Trainer Card front and back, and the badges. The badges are Emerald's art, which Victor kept on 2026-11-30. | OK |
| M4 | Pokédex list, search screen and page menu: no Hoenn or National labels appear. The diploma reads MERIDIAN POKéDEX and is signed by PROF. LARCH. | OK |
| M5 | Center PC menu: SOMEONE'S PC, the player's PC, HALL OF FAME. No Lanette or Birch entry. | OK |
| M6 | Credits and Hall of Fame: Sol's piece 27 frames. The Meridian title, author and attribution pages are present. | OK |
| M7 | Item icons, window frames, fonts and battle UI are engine-native. Meridian has no custom tilesets. | OK |

### Visible Emerald text found along the way

| # | Item | Status |
| --- | --- | --- |
| X1 | "DAD's advice… there's a time and place for everything!" appears on any unusable item (`gText_DadsAdvice`). | **Sol** |
| X2 | An idle TV in all 15 Meridian TV rooms says "MOM/DAD might like this program", picked at random. In Aunt June's home that should be her. | **Sol** |
| X3 | ROM byte scan: every remaining HOENN or EMERALD string sits in unused Emerald maps, the PokéNav, Birch's PC rating or the mystery event. None is reachable from Meridian's menus or maps. Log: `.local/qa/claude-p25/strscan.log`. | OK |

### A map found during the audit

| # | Item | Status |
| --- | --- | --- |
| L1 | **Larch's Lab tables and floating starter balls**, flagged by Victor. | **Fixed** in `88a6b934` ([re-review](../../MAP_AUDIT.md#claude-re-review-larchs-lab-furniture-2026-12-02)) |

**Counts.** 25 items: 12 OK, 2 fixed (T1, L1), 3 for Sol (T2, X1, X2), and 8 for Victor (T3, T5, C1–C5, P1) across three decisions.

## Decisions for Victor

1. **Portraits (C1–C5, T5).**
   - **A. Native re-pick (recommended now, small).** Keep the engine's character art, but remove the mismatches and duplicates by giving Isla, Iona and Liss unused native pairs whose field sprite and portrait match. Candidates are Winona, Lucy and Greta. Point Larch's field sprite at Birch's to match the intro. These are Sol data swaps.
   - **B. Meridian recolours (medium, Claude's art).** New palettes for about 13 reused Leader, Elite Four and Champion portraits and their field sprites, so they stop reading as Roxanne and the others. Sol registers the palettes in the patch.
   - **C. Original drawn portraits (large).** Not recommended at this stage.
2. **Title (T3).** Keep Emerald's Rayquaza backdrop and opening movie, which fit Rayquaza's role in Meridian's ending (recommended), or recolour the backdrop as a Meridian edit.
3. **Ash-Greninja back (P1).** Switch back to the expansion's native back sprite (recommended), or keep the community sprite and add MM980 and PorousMist326 to the credits and the README.

## Victor's decisions (2026-12-03)

1. **Portraits: A, a native re-pick.** No recolours. Claude chose the pairs below. Each is an unused Emerald pair whose field sprite and portrait show the same person. No other reachable trainer or object uses them: the vanilla Winona rows and Fortree Gym can't be reached, and the Lucy and Greta pictures and sprites were freed when Meridian Brains replaced Emerald's.

   | Character | Before (field / battle) | After (field / battle) | Why |
   | --- | --- | --- | --- |
   | Isla, Grass Leader | Phoebe / Erika (FRLG) | Greta / Greta | A practical, outdoorsy look for the plant doctor. Erika's and the other FRLG field sprites (Lorelei, Sabrina) still don't draw in this build (sandbox check, 12-03). |
   | Iona, Champion and Tower Brain | Woman 4 / Cooltrainer F | Winona / Winona | A calm, caped figure in blue and white who suits a rain team and the sea. |
   | Liss Oren, Elite Four and Palace Brain | Glacia / Glacia (shared with Petra) | Lucy / Lucy | A dramatic look for the Elite Four. It ends the Glacia duplicate. |
   | Larch | Scientist 1 / Birch (intro) | Birch / Birch | Matches the intro. |
   | Petra at the Pyramid summit | Brandon (map object) / Glacia | Glacia / Glacia | The summit object was still Emerald's Brandon. |

   Mira keeps Phoebe, and Isla's move ends the Phoebe duplicate. [Contact sheet](../../.local/qa/claude-p25/key-portraits-before-after.png) · [Sandbox field check](../../.local/qa/claude-p25/key-sandbox-field.png)
2. **Title: keep** Emerald's Rayquaza backdrop and opening movie as they are. They fit Rayquaza's role in Meridian's ending.
3. **Ash-Greninja: switch to** the expansion's native `ash/back.png`, and drop the community MM980 sprite.

Business Sol installs points 1 and 3. Sol's text sweep (`fbaa30e0`) covered T2, X1 and X2.

## Brief for Sol (text only, `patches/meridian.patch`)

- **T2.** `strings.c:46`: make `gText_ThisIsAPokemon` read `_("Lotad is a good survey partner.{PAUSE 96}\p")`, or point `main_menu.c:1382` at `gText_Birch_Pokemon`, in which case Claude adds `{PAUSE 96}\p` there.
- **X1.** `gText_DadsAdvice` → `AUNT JUNE's advice…\n{PLAYER}, there's a time and place for\leverything!{PAUSE_UNTIL_PRESS}`.
- **X2.** In `tv.c`, treat `MAP_MERIDIAN_HOME` as the player's house and name AUNT JUNE there. Other houses can keep MOM or DAD.

## Not checked

- Ash-Greninja in an actual battle. No fixture has a Battle Bond Greninja.
- A live Fly map. The postgame party has no Fly user, and the graphic is the same as the Town Map.
- The credits and Hall of Fame on this build. Neither graphic has changed since Sol's piece 27 frames.
- Contest and Battle Frontier facility screens beyond the Pass map.
- A sprite-by-sprite sweep of item icons and Pokémon sprites. They are unmodified engine assets.

## Closeout (Claude, 2026-12-03)

**Installed:**
- Sol `fbaa30e0`: the text sweep, covering T2, X1 and X2.
- Business Sol `fe6ce61c`: seven trainer pictures, two Frontier Brain field sprites, eight Meridian objects and Petra's Pyramid summit object. It also reverts Ash-Greninja to the native back sprite and removes the community sprite. Validator: 153 maps. save_lock and legality: 0 problems.

**Verified by Claude in mGBA** on Sol's private ROM `0e1d6d23…` (`.local/qa/sol-p25-portraits/engine`):

| Character | Field | Battle |
| --- | --- | --- |
| Isla | Greta | Greta |
| Iona (Champion room) | Winona | Winona |
| Liss (from the pre-Liss save) | Lucy | Lucy |
| Larch (in the rebuilt lab) | Birch | — |
| Petra (Pyramid summit) | Glacia | — |

The intro now reads "Lotad is a good survey partner." with no leftover text. Sol's Battle Bond KO frame shows the native Ash-Greninja back sprite. [Field and battle](../../.local/qa/claude-p25/key-verify-sol-rom.png) · [Summit and Greninja](../../.local/qa/claude-p25/key-pyramid-greninja.png)

**Not exercised in mGBA:**
- the Tower and Palace Brain battles;
- Iona's Crown Landing, Gull's Rest and Hall of Fame appearances;
- the Pyramid summit battle;
- the shiny Ash-Greninja.

All of these use the same graphic IDs that were verified above, and Sol checked them in the data.

**Scores:**

| Area | Score | Notes |
| --- | --- | --- |
| Title and intro | 9 | Native art throughout. The Rayquaza backdrop and opening movie are Emerald's, kept by Victor's decision 2. |
| Characters | 9 | Every named character's field sprite and portrait show the same person, with no duplicates. Leaders reuse native character art, by decision 1. |
| Pokémon sprites | 9 | All engine-native. |
| Menus, maps and documents | 9 | Meridian Town Map, Fly and AREA art, the Gull's Rest Pass map, and Meridian-named diploma and PC menus. |
| Visible text in graphics and system menus | 9 | No reachable Hoenn, Emerald, Dad or Birch text. |

**Piece 25 is closed.** The private engines (`.local/qa/claude-p25/engine` and `.local/qa/sol-p25-portraits/engine`) can be deleted once the shared engine absorbs `fe6ce61c`. The kept evidence is the `key-*.png` frames and the reports.

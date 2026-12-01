# Safari Zone: design proposal (Phase 7 piece 4)

Claude drafted this on 2026-11-30, and Victor approved it the same day: option A, Gible and Dratini as rares, and ₽500 for 30 balls and 600 steps. He also asked for an easier Safari and chose the Gentle Safari rules in §3. The Safari Zone is a new area, so the location, roster and timing come before any building. Under the split, Claude composes and scores the maps to 9, and Sol does the rules, encounters and wiring ([ROADMAP](../ROADMAP.md#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor)).

## 1. Where it goes

| Option | Place | Opens | For | Against |
| --- | --- | --- | --- | --- |
| **A. Clay Ridges Reserve (recommended)** | A gatehouse on the east edge of CLAYTURN TOWN leads into the inland Clay Ridges. Those are the large empty brown band on the [north-star map](../maps/meridian-region-plan.svg), between Kiln Road, Old Quarry Road and Bellmouth. | After Badge 4 (ORRIN, Bellmouth) | Inland, so the coastline and the sixteen settlements stay as they are. It's next to the Bellmouth hub, and Fly (Badge 5) lands at Clayturn, so return trips are easy. It turns Clayturn from a stop into a destination. Old clay pits flooded into ponds give land, water and sand habitats in one place. | Clayturn's east side needs a gatehouse and a re-score. |
| B. Storm Moor Reserve | Off Moor Road, into the moor interior west of Bellmouth | Badge 7 (the Moor Road warden) | A strong mood, with heath, standing stones and fog. | It comes late, when most of the roster is already caught. |
| C. Brackish Wetland Reserve | Off Reedwater Loop, in the south marshes | About Badge 2 | Early, and it fits the reed country. | Too early for the rarer species, and the wetlands already have two routes. |

## 2. What's in it (option A)

The roster is all regional species, so the regional Pokédex doesn't grow. The draw is early access, at Safari odds, to species that otherwise wait for Surf after Badge 8 or appear only rarely:

- **Clay scrub (land):** Trapinch, Sandile, Mudbray, Gligar, Drilbur (otherwise Badge 5), Numel, Growlithe. Gible is rare.
- **Pit ponds (fishing from the banks):** Goldeen, Barboach, Magikarp, Horsea (otherwise Badge 5) and Chinchou. Dratini is rare, with the Good and Super Rods.
- **Reed beds (tall grass at the pond edges):** Lotad, Wooper, Surskit and Tympole. These keep the early catches easy.

Levels are 22–28, below Badge 5's juniors. Safari catches can't be battled down, so the starter parity rule isn't affected. Gible occupies 5% of Ridge Scrub land encounters, and Dratini occupies 5% of Pit Ponds encounters on each of the Good and Super Rods. With 4 Badges, no Gen 9 missing-Badge catch penalty applies at these levels (it starts above Lv 45).

## 3. Rules (Gentle Safari, Victor 2026-11-30)

- **₽500** at the gatehouse buys 30 Safari Balls and 600 steps.
- **Bait and Rock replace Pokéblocks.** Meridian has no contests or Pokéblocks, and the engine already has FireRed's Safari menu (BALL / BAIT / ROCK / RUN) behind `IS_FRLG`. Sol switches the Safari to that menu for Meridian.
- **Gentle odds.** Victor asked for an easier Safari. These are intentional deviations from the classic rules:

  | Rule | Classic | Meridian |
  | --- | --- | --- |
  | Chance to run each turn | 15% (`safariEscapeFactor` 3) | **5%** (factor 1) |
  | Bait | Catch odds halved. In the engine's FRLG mode it also does nothing to the run chance, which is a bug. | Catch odds halved, and it **won't run while it eats** (2–6 turns) |
  | Rock | Catch odds doubled while angry (2–6 turns) | Catch odds doubled, and the run chance doubles to **10%** while angry |
  | Gible and Dratini | 1–5% | **5%** each |

  Bait and Rock replace each other's effects. Their catch modifiers expire with their counters and apply to the species' base catch rate. The reserve uses a ×1.5 Safari Ball modifier as approved, overriding the pinned expansion's modern ×1 default for Safari battles.
- **Estimated odds of catching before it runs**, throwing balls only, or after one Rock:

  | Catch rate | Example | Classic | Gentle |
  | --- | --- | --- | --- |
  | 45 | Gible, Dratini | about 53% / 68% | **about 77% / 86%** |
  | 60 | Gligar, Growlithe | about 59% / 74% | **about 81% / 90%** |
  | 180 | Sandile | about 85% / 91% | **about 94% / 97%** |
  | 255 | Trapinch, Magikarp | about 91% | **about 97%** |

  These are design estimates from the capture formula. In 600 mGBA samples per condition at species catch rate 45, the compiled capture routine caught 29 with Bait, 57 with no modifier and 133 with Rock. These samples each used one ball at full HP.
- **Inside the Safari** there's no Fly, no Escape Rope and no battling with your own team, as in Emerald. Following Pokémon (piece 12) stay off.
- **Time up or out of balls** sends the player back to the gatehouse. Emerald's warp points at Route 121, so Sol repoints it.
- **Old saves.** Continue inside the Safari has to be handled, along with pending warps and repeat Continue, under the usual gates.

## 4. Maps (Claude's drafts, 2026-11-30)

All three outdoor maps use General + Lavaridge, like Kiln Road. Drafts are in `.local/qa/claude-p7-safari/` (`pit.py`, `ridge.py`, `kiln.py`, `clayturn.py`).

| Map | Size | Content |
| --- | --- | --- |
| Clayturn Town | 46×24 → **52×24** | The main road runs east to a green-roofed reserve gatehouse (the Drivers' Rest assembly) at (44–48, 4–8), door (46,8), sign (43,9). The path tiles change near the sign, and the existing events keep their coordinates. Continue moves a player saved on the new sign tile one step west to (42,9). |
| Reserve Gate | Emerald's Safari entrance interior (`LAYOUT_ROUTE121_SAFARI_ZONE_ENTRANCE`) | Desk, fee and rules |
| Pit Ponds (west) | 40×30 | The Old Pit, a big flooded clay pit with drying racks on its dredged bank, a reed pond and a small west pit. The lodge door (32,22) is where the player arrives. The trunk path runs north to Kiln Ruins, and the plaza runs east to Ridge Scrub. |
| Ridge Scrub (east) | 40×30 | Clay mounds, scrub, and the Red Terrace (a raised clay yard with stairs). An east lane drops over two one-way ledges back to the plaza. |
| Kiln Ruins (north) | 40×24 | The sealed old kiln in its walled clay yard (stairs at its east end), and a rest hut at door (32,9) using Emerald's Safari rest house interior |

**Connections:** Pit Ponds ↔ Ridge Scrub side by side (offset 0, crossing on rows 23–24). Kiln Ruins sits over both, at offset 20 over Pit Ponds and −20 over Ridge Scrub. Its paths meet Pit Ponds' trunk (Pit x 28–29) and Ridge Scrub's path (Ridge x 10–11). The loop is plaza → Pit Ponds → Kiln Ruins → Ridge Scrub → plaza, about 230 steps, so a 600-step visit can see everything once. Every map is scored to 9 before sign-off.

## 5. Decisions (Victor, 2026-11-30)

1. **Location:** A, the Clay Ridges Reserve, after Badge 4.
2. **Rare species:** Gible and Dratini are in, at 5% each.
3. **Price:** ₽500 for 30 balls and 600 steps.
4. **Difficulty:** the Gentle Safari rules in §3.

## 6. Status (2026-11-30)

Built and signed off. Gameplay by Sol (`cf858d0`, `6867b65`), layouts, Town Map cell and scores by Claude (`b8a5bf6` and the follow-up). Final ROM `c32244bb`. Scores: [MAP_AUDIT](../../MAP_AUDIT.md#claude-review-clay-ridges-reserve-2026-11-30).

## 7. Order of work (as planned)

1. Claude drafts the four layouts while Sol finishes the double-pair rematches. Sol is the only builder until then.
2. Sol registers the maps, the gate events and warps, the encounter tables, the Gentle rules and the return warp.
3. Claude installs and scores the layouts to 9, and checks both directions of every seam in mGBA.

## 7. Implementation

- The clerk checks the Signal Badge and party and box space before charging. The reserve mats in the gatehouse serve as landing points. The lodge and RETIRE end the visit, and exhausted steps or balls return the player to the gatehouse.
- Continue from any habitat or the rest hut returns to the gatehouse desk area, including a pending warp to any of those maps. Safari supplies reset on Continue.
- Pit Ponds holds a hidden Pearl, Ridge Scrub holds Soft Sand, and the kiln yard holds a PP Up. The reserve reuses the dormant Hoenn Safari map section ID so existing Pokémon met locations retain their indices. The Town Map placement is part of Claude's layout pass.

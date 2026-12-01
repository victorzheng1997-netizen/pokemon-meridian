# Safari Zone: design proposal (Phase 7 piece 4)

Claude drafted this on 2026-11-30 for Victor's approval. The Safari Zone is a new area, so the location, roster and timing come before any building. Under the split, Claude composes and scores the maps to 9, and Sol does the rules, encounters and wiring ([ROADMAP](../ROADMAP.md#phase-7-checklist-proposed-by-claude-2026-11-29-awaiting-victor)).

## 1. Where it goes

| Option | Place | Opens | For | Against |
| --- | --- | --- | --- | --- |
| **A. Clay Ridges Reserve (recommended)** | A gatehouse on the east edge of CLAYTURN TOWN leads into the inland Clay Ridges. Those are the large empty brown band on the [north-star map](../maps/meridian-region-plan.svg), between Kiln Road, Old Quarry Road and Bellmouth. | After Badge 4 (ORRIN, Bellmouth) | Inland, so the coastline and the sixteen settlements stay as they are. It's next to the Bellmouth hub, and Fly (Badge 5) lands at Clayturn, so return trips are easy. It turns Clayturn from a stop into a destination. Old clay pits flooded into ponds give land, water and sand habitats in one place. | Clayturn's east side needs a gatehouse and a re-score. |
| B. Storm Moor Reserve | Off Moor Road, into the moor interior west of Bellmouth | Badge 7 (the Moor Road warden) | A strong mood, with heath, standing stones and fog. | It comes late, when most of the roster is already caught. |
| C. Brackish Wetland Reserve | Off Reedwater Loop, in the south marshes | About Badge 2 | Early, and it fits the reed country. | Too early for the rarer species, and the wetlands already have two routes. |

## 2. What's in it (option A)

The roster is all regional species, so the regional Pokédex doesn't grow. The draw is early access, at Safari odds, to species that otherwise wait for Surf after Badge 8 or appear only rarely:

- **Clay scrub (land):** Trapinch, Sandile, Mudbray, Gligar, Drilbur (otherwise Badge 5), Numel, Growlithe. Gible is rare.
- **Pit ponds (fishing from the piers):** Goldeen, Barboach, Magikarp, Horsea (otherwise Badge 5) and Chinchou. Dratini is rare, with the Good and Super Rods.
- **Reed beds (tall grass at the pond edges):** Lotad, Wooper, Surskit and Tympole. These keep the early catches easy.

Levels are about 22–28, below Badge 5's juniors. Safari catches can't be battled down, so the starter parity rule isn't affected. Gible and Dratini are 1–5% encounters, there for the chase.

## 3. Rules

- **₽500** at the gatehouse buys 30 Safari Balls and 600 steps. That's FireRed's count, which suits Bait and Rock.
- **Bait and Rock replace Pokéblocks.** Meridian has no contests or Pokéblocks, and the engine already has FireRed's Safari menu (BALL / BAIT / ROCK / RUN) behind `IS_FRLG`. Sol switches the Safari to that menu for Meridian.
- **Inside the Safari** there's no Fly, no Escape Rope and no battling with your own team, as in Emerald. Following Pokémon (piece 12) stay off.
- **Time up or out of balls** sends the player back to the gatehouse. Emerald's warp points at Route 121, so Sol repoints it.
- **Old saves.** Continue inside the Safari has to be handled, along with pending warps and repeat Continue, under the usual gates.

## 4. Maps

| Map | Size (about) | Content |
| --- | --- | --- |
| Clayturn Reserve Gate | Interior, Emerald-gate size | Reception desk, entry fee, rule sign, exit |
| Reserve, west (Pit Ponds) | 40×30 | Flooded clay pits, fishing piers, reed edges |
| Reserve, east (Ridge Scrub) | 40×30 | Red clay terraces, a one-way ledge loop, sand patches |
| Reserve, north (Kiln Ruins) | 30×24 | Old kiln chimneys as the landmark, a rest hut and a few hidden items |

The three outdoor areas connect in a loop with the gate between them, so a 600-step visit can see everything once. Every map has a landmark and a clear next turn. Each is scored to 9 before sign-off.

## 5. Questions for Victor

1. **Location:** A (Clay Ridges, after Badge 4), B or C?
2. **Rare species:** are Gible and Dratini at Safari odds before Badge 8 all right? Or should the Safari stick to the mid-game species?
3. **Price:** ₽500 for 30 balls and 600 steps?

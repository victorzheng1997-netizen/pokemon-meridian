# Copperhold residents handoff

These are the outdoor residents for the 54 × 44 [Copperhold layout](COPPERHOLD_LAYOUT.md) (`a013c4fa…e27b`). Neon drafted the cast, cells, sprites and density checks in `.local/qa/neon-badge6-residents/` (report, `residents.json` and an annotated render). Claude reviewed the placements on the render and rewrote the lines for a Gen 3 voice and the house style: `format()` wrapping, people and places in capitals, "Pokémon", "Electric", "clinic" and "hill tram" as in the existing script.

**For Sol:** install these with the Copperhold wiring (task 3). The cells, facings, movement types and sprites are Neon's, unchanged. The only flag used is `FLAG_BADGE06_GET`. Local IDs, script names and object order are yours.

## Checks Neon ran (not yet in mGBA)

- 16 outdoor objects in all: the tramkeeper (18, 19), Finn (25, 21) and 14 new residents.
- At most 5 objects in any 17 × 12 camera window (6 with every wanderer at the edge of its box).
- Every home cell, front cell and wander box is walkable. None touches a door, a door front, a sign or relay reading cell, the clinic lane (x 10–12, rows 23–33), the street core (rows 21–22) or the Copperline cut (x 29–31, rows 0–8).
- With every object and every wander cell treated as solid, all doors, signs, relays and resident front cells stay reachable from the Wrackyard seam, and the upper ones from the upper tram landing.

Neon's pre-wiring check (`.local/qa/neon-badge6-prewire/REPORT.md`, at `cf6facb`) re-ran the BFS with every event in place and ran every line through the workspace Poryscript at Emerald's 208-pixel line width. Three boxes (R2, R5 and R8) scrolled to a third line, so Claude split each at a sentence break. The split lines haven't been re-run through Poryscript yet. Neon's `proposed-map-events.json` there lists the old and new events in `map.json` form for Sol.

Claude checks the real objects, wander and text boxes in the mGBA walk after wiring.

## Cast

| ID | Cell | Facing / movement | Sprite | Role |
| --- | --- | --- | --- | --- |
| R1 | (5, 20) | down | `HIKER` | directions: clinic |
| R2 | (14, 24) | left | `WOMAN_3` | directions: the Commons |
| R3 | (21, 23) | up | `YOUNGSTER` | tram fan; badge variant |
| R4 | (30, 23) | up | `OLD_MAN` | town history |
| R5 | (47, 20) | down | `SCIENTIST_1` | relay crew on a break |
| R6 | (44, 24) | right | `FAT_MAN` | freight hauler |
| R7 | (18, 34) | wander left–right, range 1 | `CYCLING_TRIATHLETE_M` | directions: bike shop |
| R8 | (23, 35) | look around | `SCHOOL_KID_M` | directions: school; Ground tip |
| R9 | (33, 35) | wander, range 1 × 1 | `GIRL_2` | directions: tutor |
| R10 | (21, 41) | up | `OLD_WOMAN` | gardener; badge variant |
| R11 | (46, 37) | down | `ARTIST` | sketching the rock |
| R12 | (9, 10) | down | `BEAUTY` | Gym terrace sightseer |
| R13 | (25, 9) | wander left–right, range 1 | `BOY_3` | nervous challenger; badge variant |
| R14 | (28, 8) | right | `RUNNING_TRIATHLETE_F` | Copperline runner; badge variant |

Sprites are `OBJ_EVENT_GFX_*`.

## Lines

**R1, hiker**
- "Whew! WRACKYARD is nothing but grit and gravel.\pIf your Pokémon are worn out, the clinic is just up the street."

**R2, woman at the lane**
- "This lane runs down to the COMMONS.\pBike shop, Trainer School, move tutor...\pMy kids would live down there if I let them!"

**R3, tram fan**
- Default: "I counted thirty-seven rivets on the tram car yesterday!\pWhen it climbs, you can hear the cables sing all the way down here."
- After the badge: "You beat HALDA?! Did your hair stand straight up?\pMine did once, just from touching the tram's handrail!"

**R4, old man**
- "When I was a boy, we carried ore up that cliff on our backs.\pNow the tram does it in a minute. My knees are grateful!"

**R5, relay crew**
- "Another double shift at the substation.\pAnd my tea's gone cold again.\pMind the drums, kid. I've got enough paperwork as it is."

**R6, freight hauler**
- "Forty crates of copper wire, and they went and built the city on a hill!\pNext load, they can push the cart themselves. Oof, my back..."

**R7, cyclist**
- "The bike shop owner gives Mach Bikes to Trainers passing through!\pGo on in. Racing down WRACKYARD's road is the best feeling there is!"

**R8, school kid**
- "This is the Trainer School! We're doing Electric types all week.\pWait... Ground types don't mind Electric moves at all, right?\pI'd better check the board again!"

**R9, tutor fan**
- "See the cottage next to the school? A move tutor lives there!\pMy Pokémon came out knowing a move I'd never even heard of!"

**R10, gardener**
- Default: "Everyone talks about the tram and the wires. Nobody talks about my marigolds!\pThe hill keeps the soil warm, you see. That's why they bloom so bright."
- After the badge: "Oh my, HALDA's Badge! Well done, dear.\pShe finally came down for tea, too. Tell her the marigolds are out!"

**R11, artist**
- "Everyone walks right past this rock.\pNot me! At sunset, it glows like an old copper kettle."

**R12, sightseer**
- "You can see the whole city from up here!\pMy hat nearly blew away when I stepped off the tram."

**R13, nervous challenger**
- Default: "I rode the tram up to challenge HALDA, and now my knees are jelly!\pJust give me a minute... Okay, maybe five."
- After the badge: "You beat HALDA already?! You're not even singed!\pRight. That settles it. I'm going in! ...Right after I heal up one more time."

**R14, runner**
- Default: "The ridge up COPPERLINE stays closed until HALDA gives the all-clear.\pI'll just keep stretching until the wind dies down!"
- After the badge: "The trail's open! COPPERLINE runs clear all the way to the footbridge.\pHold on to your hat up top. The wind nearly took my visor last week!"

## Changes from Neon's draft

- Lines use `format()` instead of hand-placed `\n`, to match the rest of the script.
- "HILL TRAM" became "tram" or "hill tram", as in the existing signs.
- R4: the Mudbray cart became carrying ore by hand, so no Pokémon from outside the regional plan is named.
- R5: "coffee" and "incident forms" became tea and paperwork. Without the "Sluice" label, the line reads as a tired worker, which leaves the HQ story to the HQ.
- R7: the bike is a gift (ZONING), so the line no longer implies buying one.
- R10: the badge line now nods to the tramkeeper's "HALDA rode down for tea".
- R13 and R14: tightened. R14 matches the Copperline sign's storm closure and footbridge.

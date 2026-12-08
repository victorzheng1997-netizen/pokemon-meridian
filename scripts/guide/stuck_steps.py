"""Step-by-step help for story and puzzle spots, shown behind a "Stuck?" reveal on each place page.

Keyed by the place's map id. Each entry is one task:
- "title": what the task is called.
- "goal": one plain sentence that says what you're trying to do and why.
- "words": optional [word, meaning] pairs for story words a young player may not know.
- "steps": revealed one at a time. Each step says where to go using screen directions
  (up, down, left, right) with the compass word, and names a landmark you can see.
- "spoiler": hides postgame tasks until spoilers are on.
- "image": a picture id from scripts/guide/puzzles.py (GYMS or EXTRA); shows that route picture (assets/puzzles/<id>.png).

Write for a 10-year-old: short sentences, one action per step, no dashes, at most one "!".
Keep these in sync with the scripts and layouts when a map or puzzle changes. Directions were
checked against each map's events and layout on 2026-12-05 (FB34).
"""

TIDE_GAUGE = ["Tide machine", "A machine by the water. Its pen draws the water's height on a turning paper roll. Read one by standing in front of it and pressing A."]
SLUICE = ["SLUICE", "A big company with work crews all along the coast. Their crews have been swapping out the old tide machines."]

STUCK_STEPS = {
    # ------------------------------------------------------------------ Shoal Badge
    "MeridianBreakwater": [
        {"title": "Getting your first Pokémon", "goal": "Get a partner Pokémon from Prof. Larch, then set off east toward Lantern Town.",
         "words": [TIDE_GAUGE],
         "steps": [
            "You start in your house, the first house in the top row on the left side of Seabell Town.",
            "Walk right to the biggest building at the top of town, in the middle. That's Prof. Larch's Lab.",
            "Talk to Prof. Larch. Pick Turtwig (Grass), Fennekin (Fire) or Froakie (Water). Then he asks you to pick its Ability. Either choice is fine, and he explains both.",
            "Larch gives you a Pokédex. Your mom's boat is running late, and he wants you to keep an eye on the tide machines along the coast.",
            "Leave the Lab and walk right (east) to the edge of town. Your rival runs up. Watch the Wingull over the dock, then battle your rival for the first time.",
            "Keep walking right onto Route 1. It leads straight to Lantern Town.",
        ]},
        {"title": "Postgame: the Survey Log", "spoiler": True, "goal": "Check all eight tide machines again for Prof. Larch. Five of them have a Legendary Pokémon nearby.",
         "steps": [
            "After the Hall of Fame, visit Prof. Larch in his Lab for the Survey Log.",
            "Check all eight tide machines: Seabell Town, the two on Route 2's bridge, Sedge Flats, Kiln Road, Foghorn Walk, Copperline and Coldrun Pass.",
            "The tide machines at Sedge Flats, Kiln Road, Foghorn Walk, Copperline and Coldrun Pass also have optional Legendary encounters nearby.",
            "Go back to Larch once all eight are checked.",
        ]},
        {"title": "Postgame: the remnant crews", "spoiler": True, "goal": "Vane wants to help. Rusk's last crews are digging into three sealed rooms, and you need to stop them.",
         "steps": [
            "Talk with Vane and Prof. Larch at the Lab.",
            "Beat three crews, in any order: Tera at the bottom of Drowned Gauge Station (B2F), Merrin in Coldrun Icehouse, and Greer in Wrackyard.",
            "Each crew was digging into a sealed room. Once they leave, you can go in and meet Regirock, Regice or Registeel. Those battles are optional.",
            "Go back to Larch. He sends you to Gull's Rest next.",
        ]},
    ],
    "MeridianLanternTown": [
        {"title": "Finding the lamp keeper", "goal": "Prof. Larch said to ask the lamp keeper in Lantern Town about the blank tide machines.",
         "steps": [
            "The Pokémon Center is the building with the red roof at the top of town, near the middle. Go inside. The nurse heals your team for free any time.",
            "The lamp keeper is the fisherman standing in the bottom-left corner inside the Pokémon Center. Talk to him.",
            "He tells you there's a tide machine at each end of the bridge on Route 2.",
            "Leave town on the right side (east). That road is Route 2, and it runs straight onto Lantern Bridge.",
            "Before you go: the fisherman at the end of the jetty, at the bottom of town, gives you an Old Rod. The Survey House on the left side has a Dowsing Machine for finding hidden items.",
        ]},
    ],
    "MeridianCauseway": [
        {"title": "Reading the two tide machines", "goal": "Read the tide machine at each end of Lantern Bridge, then take both readings to Nora in Saltbloom Town.",
         "words": [TIDE_GAUGE],
         "steps": [
            "Walk right (east) along the path. Twins Bea and Bex stand just before the first bridge. They want a double battle, so you need two Pokémon to take them on.",
            "The west tide machine is the small round machine at the left end of the first bridge, just below the path. Stand in front of it and press A. It marked seven Wingull crossings, then stopped at 05:40.",
            "Cross the first bridge, the sandbar and the second bridge.",
            "The east tide machine is at the right end of the second bridge. Press A on it. Its paper is still turning, but the pen hasn't drawn anything.",
            "Keep walking right. The road ends in Saltbloom Town.",
            "Optional: the woman by the berry trees in the top-left corner of the route gives you a Wailmer Pail for watering berries.",
        ]},
    ],
    "MeridianSaltwick": [
        {"title": "Telling Nora", "goal": "Bring your two readings to Nora, then get ready for Saltbloom Gym.",
         "steps": [
            "Nora stands in the middle of the big stone square, just below the Gym. Talk to her.",
            "She sends your readings to Prof. Larch. One tide machine worked and the other stayed blank, so something is wrong.",
            "Next, earn the Gym Badge from Gemma. The Gym is the building at the top of the square.",
            "The Pokémon Center has the red roof on the right. Saltbloom Supply, the Poké Mart, has the blue roof on the left.",
            "Gemma uses Rock types, a big step up from the trainers so far. Train first in Tidepool Cave. Its entrance is in the rocks at the top right of town.",
        ]},
        {"title": "Beating Gemma", "image": "MeridianSaltwickGym", "goal": "Win the Shoal Badge at Saltbloom Gym.",
         "steps": [
            "Water, Grass and Fighting moves hit Rock types hard. Shellos (Water) and Makuhita (Fighting) both live in Tidepool Cave.",
            "Inside the Gym, a long wall splits the room. Take the left lane past Ellis or the right lane past Nava. Both lanes lead to the top.",
            "Cole waits at the top, right below Gemma. Heal at the Pokémon Center first if the trainers wore you down.",
            "Gemma's Roggenrola sets Stealth Rock. After that, every Pokémon you switch in gets hurt by rocks, so try not to switch too much.",
        ]},
        {"title": "After the Shoal Badge", "goal": "Use your new Badge to reach the old logbook in Tidepool Cave.",
         "steps": [
            "Talk to Nora in the square again. She gives you the DexNav, which shows the Pokémon hiding nearby.",
            "Go into Tidepool Cave at the top right of town. With the Badge, the warden lets you up to the high shelf.",
            "The Badge also opens Lantern Tunnel. Its entrance is at the top left of town, and it's a shortcut back to Lantern Town.",
        ]},
    ],
    "MeridianTideCaves": [
        {"title": "Reaching Tidetop Trail", "goal": "Read the old logbook on the high shelf, then climb out to Tidetop Trail.",
         "words": [["Logbook", "A notebook where workers write down what they checked and when."]],
         "steps": [
            "You need the Shoal Badge from Gemma in Saltbloom Gym first.",
            "From the cave entrance at the bottom, walk up and to the right. Head for the top-right corner of the cave.",
            "A warden stands on the narrow path up to the high shelf. Show him the Shoal Badge by talking to him, and he lets you pass.",
            "On the shelf, press A on the logbook tucked under the rock. It says Reedbud Town's new tide machine has never drawn a mark, and someone should keep the old paper roll.",
            "The ladder right next to the logbook goes up. Climb it to come out on Tidetop Trail.",
            "Follow Tidetop Trail right (east) to Reedcross Village, then keep going east to Reedbud Town.",
        ]},
    ],
    # ------------------------------------------------------------------ Reed Badge
    "MeridianReedcross": [
        {"title": "A second partner", "goal": "Optional, but a big help: pick up a second starter Pokémon here.",
         "steps": [
            "Go into the middle house in the top row. That's the Mender's House.",
            "The float maker offers Treecko, Torchic or Mudkip. You also pick its Ability.",
            "Then keep walking right (east) into Reedbud Town.",
        ]},
    ],
    "MeridianReedbud": [
        {"title": "Opening Reedbud Gym", "goal": "The Gym is closed until you find out why SLUICE wants to scrap Reedbud's old paper roll.",
         "words": [SLUICE, ["Sluice wheel", "A wheel that moves a gate or plank over a water channel."], ["Receipt", "A paper that shows who bought or sent something."]],
         "steps": [
            "Find Bess. She stands by the red wheel in the middle of town, at the top of a long wooden walkway that goes down across the river.",
            "Face the red wheel and press A to turn it. A plank drops across the channel so you can use the walkway.",
            "Walk down the wooden walkway across the river. At the bottom, the big grey building to the right is the Pump House.",
            "Inside the Pump House, beat the three crew members, Noll, Etta and Nibs. Then talk to Merrit in the top-right corner and read the order on the desk. It says the old paper roll works fine.",
            "Go back up the walkway. Halfway across the river, on the right side, is the old tide machine. Press A on it and listen. The paper roll still turns. A receipt from Cinder Quay is tucked under its latch.",
            "Now the boy in front of the Gym moves away. The Gym is the building at the top of town, to the right.",
        ]},
        {"title": "Reedbud Gym", "image": "MeridianReedbudGym", "goal": "Win the Reed Badge from Isla, who uses Grass types.",
         "steps": [
            "Bring Fire, Flying, Ice or Bug moves. Starly from Tidetop Trail knows Wing Attack, which hits Isla's whole team hard.",
            "The Gym is three garden steps, joined by ramps. On the bottom step, go up the middle ramp past Basil.",
            "On the middle step, go up either middle ramp. Sorrel guards the left one and Mallow the right one.",
            "Taiga waits in the last gap below Isla.",
            "The side ramps lead to dead ends with an item each. Hop down a ledge to get back.",
            "Winning opens the east gate. Follow Sedge Flats east to Cinder Quay.",
        ]},
    ],
    # ------------------------------------------------------------------ Kiln Badge
    "MeridianSedgeFlats": [
        {"title": "Crossing Sedge Flats", "goal": "Walk east to Cinder Quay. Your rival waits on the way.",
         "steps": [
            "Walk right (east). Your rival stands in the middle of the flats and wants a battle.",
            "Their Kirlia knows Hypnosis, which puts your Pokémon to sleep. Keep a strong second Pokémon ready. Poison, Steel and Ghost moves hit Kirlia hard.",
            "Optional: the short track at the top left leads to the old tide machine.",
            "Keep going right. The road ends in Cinder Quay.",
        ]},
    ],
    "MeridianCinderQuay": [
        {"title": "Opening Cinder Gym", "goal": "Find out who ordered the tide machine swaps. The answer is in the Kiln Shed.",
         "words": [["Shipping list", "A paper that lists every crate sent out, where it went and who ordered it."]],
         "steps": [
            "The Kiln Shed is in the top row of buildings, in the middle, next to the docks. Its sign says KILN SHED.",
            "Go inside. Rusk, a SLUICE crew boss, stands on the right. Talk to him if you like.",
            "Press A on the shipping list on the workbench. Both old paper rolls were tested, worked fine, and were replaced anyway, on orders from SLUICE in Bellmouth City.",
            "Grab TM62 Will-O-Wisp in the shed too.",
            "Reading the list opens Cinder Gym. It's the building at the top right of town.",
        ]},
        {"title": "Cinder Gym sand pits", "image": "MeridianCinderGym", "goal": "Get through Tilda's sand pits and win the Kiln Badge.",
         "words": [["Flues", "The tunnels under the Gym where hot air flows. Vents down there blow you back up."]],
         "steps": [
            "Stepping into a sand pit drops you to the flues below. A vent down there blows you back up to the floor above.",
            "In the first hall, step into either sand pit, left or right of the middle path.",
            "Down in the flues, walk toward the outer wall, past the trainer buried in the sand (Asha on the left, Dune on the right). Step on the vent near the corner to pop up into a side room.",
            "In the side room, get past Kit (left room) or Pyra (right room). Then step into the sand pit at the end of the room.",
            "In the upper flues, Clay is buried in the middle. Beat him, then step on the vent behind him. It blows you up next to Tilda.",
            "Tilda uses Fire types. Water, Ground and Rock moves work well. Buizel from Sedge Flats knows Water Gun.",
            "After you win, hop down the ledge next to Tilda for a quick way out.",
        ]},
        {"title": "Leaving for Bellmouth City", "goal": "Follow the SLUICE orders north to Bellmouth City.",
         "steps": [
            "Kiln Road starts at the top of town, right beside the Gym. The freight gate there only opens once you have the Kiln Badge.",
            "Follow Kiln Road up (north) to Clayturn Town.",
            "In Clayturn, keep following the road north. It leads into Bellmouth City.",
        ]},
    ],
    # ------------------------------------------------------------------ Signal Badge
    "MeridianClayturn": [
        {"title": "Getting to Bellmouth City", "goal": "Keep heading north to Bellmouth City.",
         "steps": [
            "You come in at the bottom of town from Kiln Road.",
            "Follow the cart road up past the cart scale. It leaves town at the top and goes straight into Bellmouth City.",
            "Optional stops here: Drivers' Rest gives you an Eevee, Osa's house has TM60 Dazzling Gleam, and the Pokémon Day Care is on the right side of town.",
        ]},
    ],
    "MeridianBellmouth": [
        {"title": "The SLUICE office", "goal": "Show the Cinder Quay receipt to Pell, then find out what SLUICE has been hiding.",
         "words": [SLUICE, ["Carbon copy", "A thin second sheet under a form. It copies whatever is written on the top sheet."]],
         "steps": [
            "You come into Bellmouth City at the bottom, next to the Pokémon Center. Kiln Avenue is the road running up the middle of the city.",
            "Walk up Kiln Avenue. The Shipping Office is the small grey building near the top, just left of the big green-roofed Department Store. Its sign says SHIPPING RECORDS.",
            "Inside, talk to Pell. He compares your receipt with his records. SLUICE made him write SCRAP, and they took the copy.",
            "Pell sends you to the SLUICE Field Office. It's the big grey building on the right side of the city, below the Department Store.",
            "Inside, battle up to the second floor. The stairs are in the top-right corner of the first floor.",
            "On the second floor, Vane is in the room on the left. Walk in. The bell rings on its own and the floor shakes. Vane admits SLUICE ordered the swaps, and says he can't switch his storm machine off now. Then a call comes in, and he rushes off to dock three at Wrackford Port.",
            "Grab the TM Dark Pulse on the second floor too.",
        ]},
        {"title": "Bellmouth Gym fog", "image": "MeridianBellmouthGym", "goal": "Find your way to Orrin through the fog and win the Signal Badge.",
         "steps": [
            "The Gym is on the right side of the city, with a tan roof.",
            "Inside it's foggy, and you can only see a small circle around you. Every trainer you beat clears a bit more fog.",
            "From the entrance, go up the middle passage. Mara stands at the first corner. Turn left (west) there.",
            "Climb up the left side past Rue, then cross right along the top corridor past Nico.",
            "At the far end, go up to the walkway along the water and follow it left (west) to Orrin. The branch on the right below it is optional, with two more trainers and an item.",
            "Orrin uses Normal types, and Fighting moves are great against all of them. His Loudred holds an Oran Berry, so expect it to heal once.",
        ]},
        {"title": "Getting past the east gate", "goal": "Go east to Wrackford Port, where Vane ran off to.",
         "steps": [
            "You need both the Signal Badge from Orrin and the visit to Vane's office.",
            "The road east is Foghorn Walk. Its gate is on the right edge of the city, past the Gym.",
            "Follow Foghorn Walk right (east) to Fogwatch Village, then keep going east to Wrackford Port.",
        ]},
    ],
    # ------------------------------------------------------------------ Dock Badge
    "MeridianFogwatch": [
        {"title": "Finding dock three", "goal": "Get to dock three, where Vane ran off to.",
         "words": [["Dock three", "A numbered spot where boats tie up. Dock three is spot number three."]],
         "steps": [
            "Keep walking right (east) through Fogwatch Village. The road continues into Wrackford Port.",
            "In Wrackford Port, keep going right along the dock. Don't worry about the Gym yet. It stays closed until you visit dock three.",
            "At the right edge of Wrackford Port, the dock continues into Dry Dock. Dock three is there.",
        ]},
    ],
    "MeridianDryDock": [
        {"title": "The salvage barge at dock three", "goal": "Stop what the SLUICE crew is doing on the barge at dock three. Your rival is already here.",
         "words": [["Booster", "A machine that makes the storm machine's signal stronger. The crew is about to run it at full power."],
                   ["Salvage barge", "A big flat boat that work crews use to pull old things out of the water. This one is tied up at dock three."]],
         "steps": [
            "You come into Dry Dock from Wrackford Port on the left. Walk right along the wide stone dock.",
            "Your rival stands in the middle of the dock. Talk to them. They brought old tide records and spotted a humming cable running into the barge.",
            "Look below the dock. A stone pier with white railings sticks out into the water. The barge is the boat tied up at the right side of that pier.",
            "Walk down the pier and right onto the barge.",
            "On the barge's deck, beat the two crew members, Tove and Hob. TM Iron Head is in the top-left corner of the deck.",
            "Take the stairs in the top-right corner of the deck down into the hold.",
            "In the hold, beat Breck and Gann. Then walk to the top-left corner and press A on the humming machine on the wall. It's the booster. Switch it off. Your rival gets the crew off the barge.",
            "Go back up and off the barge. Talk to your rival on the dock. Their Wingull, Pip, has grown into a Pelipper, and your mother calls on the radio.",
            "That opens Wrackford Gym. Walk back left (west) to Wrackford Port.",
        ]},
    ],
    "MeridianWrackford": [
        {"title": "Wrackford Gym", "image": "MeridianWrackfordGym", "goal": "Board Renn's ship and win the Dock Badge.",
         "steps": [
            "Finish the salvage barge at Dry Dock first. Until then, the Gym's crank is tagged 'Hold for dock three report'.",
            "The Gym is the beached ship at the top of town, in the middle. Use the crank on the left (west) side of the gangway. The gangway rises so you can walk aboard.",
            "Inside, the ship is split into rooms. Each room's hatches open once you beat the crew in that room.",
            "Each time, you can pick either hatch. Either way, you fight three trainers on the way down.",
            "Renn waits at the bottom. He uses Water types. Grass and Electric moves work well, especially against his Drednaw.",
            "Talk to Renn after you win. He gives you the Dock Badge, TM03 Water Pulse and HM03 Surf. Teach Surf to a Water-type to travel across water.",
            "Outside, your rival gives you HM02 Fly. Two people on the dock give you the Super Rod and the Vs. Seeker.",
        ]},
        {"title": "On to Copperhold City", "goal": "Head north to Copperhold City.",
         "steps": [
            "The road north to Wrackyard leaves from the top-right part of Wrackford Port.",
            "Follow Wrackyard up (north). At the top, the road turns right (east) into Copperhold City.",
        ]},
    ],
    # ------------------------------------------------------------------ Copper Badge
    "MeridianCopperhold": [
        {"title": "Getting the tram running", "image": "MeridianCopperholdRelayHq1F", "goal": "The whole city has lost power, so the tram up to the Gym is stuck. Get the power back on.",
         "words": [["Tram switch", "A switch box that passes power to the tram. Copperhold has three, and all three need resetting."],
                   ["Power station", "The building that sends power to the city. SLUICE cut the city's power here to keep their signal towers running."]],
         "steps": [
            "In the dark street, your rival is helping two scared kids. Talk to them if you like.",
            "The power station is the Relay HQ, on the right (east) side of the lower city. Its sign says SLUICE SIGNAL STATION.",
            "On the first floor inside, press A on the big switch marked LOBBY SHORTCUT. A blast door opens. Then take the stairs at the top down to B1F.",
            "On B1F, step on the green button on the floor. The green barriers drop and the blue one rises. TM24 Thunderbolt is on this floor.",
            "Beat Vern, then Rusk by the generator.",
            "Use the console by the generator. It puts the room's power back on so the worker can leave, then sends power to the street. The lights come back on, one house at a time.",
            "Go back outside. Reset the three tram switches by pressing A on each: one beside the Pokémon Center, one beside the tram station and one east past the station.",
            "Step through the red door at the lower tram station to ride up the hill. To come back down, use the red door under the green roof at the top.",
        ]},
        {"title": "Copperhold Gym", "image": "MeridianCopperholdGym", "goal": "Get past the red and green light beams and win the Copper Badge from Halda.",
         "steps": [
            "The Gym is at the top of the hill, so ride the tram up first.",
            "Stepping on a floor switch swaps every red beam with every green one. A beam in your way disappears, and a new one appears somewhere else.",
            "A switch you just used won't swap them back. To undo it, find another switch.",
            "Go in this order: a switch in the entry hall opens the lanes. Either lane's switch gets you to the landing. A switch in a side alcove gets you to Halda.",
            "Halda uses Electric types. Ground-type Pokémon don't get hurt by Electric moves at all. Mudbray and Sandile live in Wrackyard. Her Lanturn is part Water, so use a Grass move on it.",
        ]},
    ],
    # ------------------------------------------------------------------ Summit Badge
    "MeridianCopperline": [
        {"title": "The broken footbridge", "goal": "Help your rival save a Wingull stuck on the broken footbridge.",
         "steps": [
            "Copperline starts at the top of Copperhold City. You need the Copper Badge to go up.",
            "Walk to the damaged footbridge. Your rival is there with a Wingull stuck on the planks.",
            "Your rival grabs the hand crank. Walk out onto the bridge as far as the good planks go.",
            "Your rival's Pip flies out to the young Wingull, but it can't make a sound. Walk toward the Wingull and it hops to you.",
            "Once Wingull is safe, the way right (east) opens. Follow the ridge east to Windbreak Village.",
        ]},
    ],
    "MeridianWindbreak": [
        {"title": "Up to Windbreak Mast", "goal": "Corwin, Highmoor's Gym Leader, is up on the ridge at Windbreak Mast. Go find out what the mast has been doing.",
         "words": [["Mast", "A tall tower that sends signals. SLUICE runs this one."]],
         "steps": [
            "Optional but helpful: the Watch House is the house on the left side of the village. The man inside saw a light flash on the ridge before the storm.",
            "The road to the mast leaves from the top of the village (north).",
            "In the Mast Yard, walk up the path. The guards at the bottom have stepped aside now that the Wingull is safe.",
            "Beat Joss and Neve along the path. Then press A on the gate switch, the GATE RELEASE panel. The fence gate slides open.",
            "Go into the control shed. It's the bigger building on the right inside the fence.",
        ]},
    ],
    "MeridianWindbreakMastGallery": [
        {"title": "The cable gallery", "image": "MeridianWindbreakMastGallery", "goal": "Power up the lift to the top of the mast. A green floor button and a blue floor button control which doors are open.",
         "steps": [
            "This floor has three rooms side by side. You come in at the top of the left room.",
            "Step on the green button on the floor in the bottom-left corner of the left room. The green bar on the right wall goes away, and a blue bar closes somewhere else.",
            "Walk right through the gap where the green bar was, into the middle room. Beat the crew there.",
            "Step on the blue button near the top-left of the middle room. The blue bar in the passage at the top right opens. The green one closes again.",
            "Walk right through the top passage into the right room. Beat Merrit.",
            "Press A on the big round generator in the top-right corner. 'Lift power is on.'",
            "Step onto the lift at the top of the right room to ride up to the deck.",
        ]},
    ],
    "MeridianWindbreakMastDeck": [
        {"title": "Brigid on the mast deck", "goal": "Stop the mast and find out who sent the signal.",
         "steps": [
            "Brigid keeps the ridge signal towers running. Battle her.",
            "After the battle she pulls the shutoff switch, and the mast's hum stops. A Wingull calls nearby for the first time in days.",
            "Read the storm board and the note on the deck. The note is in Vane's handwriting.",
            "Brigid gives you the storm direction and heads off to the storm station. Take it east to Highmoor Town. Corwin is back at his Gym now.",
        ]},
    ],
    "MeridianHighmoor": [
        {"title": "Highmoor Gym vanes", "image": "MeridianHighmoorGym", "goal": "Turn the weather vanes to make a path to Corwin and win the Summit Badge.",
         "words": [["Weather vane", "A spinning arrow that points where the wind blows. In this Gym they're big enough to block your path."]],
         "steps": [
            "If the Gym door says Corwin is up on the ridge, finish Windbreak Mast first. It's north of Windbreak Village.",
            "The Gym is uphill, near the top middle of town.",
            "Push a vane's arm by walking into it. The whole vane swings around, as long as nothing is in the way.",
            "Climb up the middle of the garden maze, then cross right (east) through the middle vane.",
            "Turn the two vanes on the right to reach the top. The left side is a dead end with one optional trainer.",
            "Corwin uses Flying types. Electric, Ice and Rock moves work well, but Rock moves only do normal damage to his Corviknight, which is part Steel. Use Electric or Fire on that one.",
        ]},
        {"title": "Resetting the Signal Tower", "goal": "Get the Signal Tower working again so Pell can see where the strange signal comes from.",
         "steps": [
            "Win the Summit Badge from Corwin first. Until then, Hale won't let anyone climb the tower.",
            "The Signal Tower is at the right (east) end of town. Inside, Hale tests you with a battle, then lets you use the stairs.",
            "On 2F, mind the windy shaft and keep climbing to 3F.",
            "On 3F, the reset switch is on the big receiver machine at the top of the room. Pell stands in front of it. Stand right next to Pell, on his left, face up and press A. The receiver turns back on.",
            "Talk to Pell, then take the stairs up to 4F. Go to the desk with a computer, lower right in the room. Your rival is up here too. Stand right below the computer and press A. It reads the storm direction, which points at Hush Trench. You both see the storm wall, and something long and green circling it. Then your mother calls on the tower radio.",
            "Go back down to Pell on 3F. He gives you a copy of his notes. It shows the blank hour over Hush Trench, and a green shape crossing the sky.",
            "Now Cloudstep Path is open. It leaves from the right (east) edge of town and leads to Sleetfold Village and then Coldrun Village.",
        ]},
    ],
    # ------------------------------------------------------------------ Glacier Badge
    "MeridianCloudstep": [
        {"title": "Crossing Cloudstep Path", "goal": "Walk east over the snowy ridge to Sleetfold Village.",
         "steps": [
            "Walk right (east) from Highmoor Town.",
            "If the snow gets confusing, look for the wind shelter near the start. From there the trail bends uphill to the top right.",
            "At the far right end, the road comes out in Sleetfold Village.",
        ]},
    ],
    "MeridianSleetfold": [
        {"title": "The Storm Station", "goal": "Guards are blocking the trail east. Their boss, Brigid, is in the Storm Station.",
         "steps": [
            "The Storm Station is the building up the hill in the middle of the village. Its sign says STORM STATION.",
            "On the first floor, look at the big storm board. Every storm track ends over Hush Trench.",
            "Take the stairs in the top-right corner up to 2F. Brigid is there. Battle her.",
            "Vane shows up for a moment. He realizes he counted the boats, but never counted the storms.",
            "Brigid gives you her storm log and tells the guards to open Frostline Trail. Downstairs, the storm board now glows red, town after town: the storm wall is spilling over the coast.",
            "Frostline Trail leaves from the right (east) side of the village, past where the guards stood. It leads to Coldrun Village.",
        ]},
    ],
    "MeridianFrostlineTrail": [
        {"title": "Crossing Frostline Trail", "goal": "Walk east to Coldrun Village.",
         "steps": [
            "Walk right (east) from Sleetfold Village.",
            "The trail climbs two sets of carved stone steps in the snow. Stay on the steps.",
            "At the far right end, the trail comes out in Coldrun Village.",
        ]},
    ],
    "MeridianColdrun": [
        {"title": "Mina's frozen water gates", "goal": "The ice on Petra's Gym stairs won't melt until the water flows again. Help Mina thaw her two water gates in the Icehouse.",
         "words": [["Water gate", "A gate that lets water flow through a pipe. The cold off the storm wall froze Mina's gates solid."], ["Hand log", "Mina's notebook of the water flow. She writes it by hand, so the storm machine's signal can't erase it."]],
         "steps": [
            "The Icehouse is at the top of the village, up the terraces. Its sign says ICEHOUSE.",
            "Inside, Mina stands on the left. Talk to her. She asks you to thaw her two frozen water gates.",
            "The upstream gate is at the top of the room, across the ice. Ice makes you slide until you hit something. From the door, walk 4 steps up, then 1 step left. Now press Up once. You slide all the way across. Take one more step up and press A on the gate's crank.",
            "To get back, step down once and press Down. You slide back across. Walk down to the floor by the door.",
            "The downstream gate is right by the door, 2 steps to the right of it. Press A on it.",
            "Go back to Mina and talk to her. She gives you a copy of her hand log for Petra.",
        ]},
        {"title": "Coldrun Gym ice", "image": "MeridianColdrunGym", "goal": "Crack every ice tile to open the stairs, and win the Glacier Badge from Petra.",
         "steps": [
            "The Gym is up the terraces on the right side of the village.",
            "Inside, ignore the summer intake. It's shut for winter. Press A on the winter intake sign to open the stairs.",
            "The ice cracks when you step on it. If you step on a cracked tile again, it breaks and you fall. Crack every tile on a floor, and the stairs to the next floor open.",
            "Each ice floor has numbers in the picture above. Step on the tiles in that order, every tile once. Stepping back down onto the plain floor between ice tiles is always safe.",
            "Top floor: step up on the lone tile left of the rocks and back down, then the tile right of the rocks and back down. Then go up two tiles further right and follow the numbers to the stairs.",
            "If you fall, climb the ladder in the cellar to get back to the entrance.",
            "Petra uses Ice types. Fighting, Rock and Steel moves work well, but Fighting moves can't touch her Froslass. Save an Electric move for her Walrein.",
        ]},
    ],
    "MeridianColdrunPass": [
        {"title": "Crossing Coldrun Pass", "goal": "Cross the mountain pass east to Crown Landing.",
         "steps": [
            "You need the Glacier Badge from Petra. The pass leaves from the right (east) edge of Coldrun Village.",
            "Climb right and up through the pass. The tunnel entrance is near the top right, up the last stairs past the pond.",
            "Walk through the tunnel. It comes out in Crown Landing.",
        ]},
    ],
    # ------------------------------------------------------------------ Crown Landing to the League
    "MeridianCrownLanding": [
        {"title": "Seeing Iona", "goal": "Show Mina's log to Iona, the Champion. She charts the sea currents and knows Hush Trench best.",
         "words": [["Pass", "Permission to go somewhere that's closed off. The harbor patrol won't let you out to Hush Trench without a pass from Iona."]],
         "steps": [
            "You come out of the tunnel at the top right of town. Your rival is waiting and wants a battle. Win, lose or walk past, they end up at the Chart House radio.",
            "Walk down Market Avenue toward the sea. The Chart House is down by the water, a little left of the middle of town. Its sign says CHART HOUSE.",
            "Inside, talk to Iona. She matches Mina's log to the hour the storm first gathered over Hush Trench.",
            "Thunder shakes the Chart House, and your mother calls on the radio. Her boat, the Sea Lark, is sailing home through the storm. Your rival takes the radio to talk the boats home.",
            "Iona gives you a pass to go out to Hush Trench and tells you to follow the lamp's beam across the water.",
            "Stop by the Ferry Office near the bottom right of town. The clerk gives you a Lapras, a great Pokémon for Surf.",
        ]},
        {"title": "Out to Hush Trench", "goal": "Surf out to Hush Trench and find where the signal comes from.",
         "steps": [
            "Hush Trench is south of town, on the right (east) side. The harbor patrol only lets you through after Iona gives you a pass.",
            "Use Surf to go down (south) into the water.",
            "Follow the line of stones in the water. A sign says STAY CLOSE TO THE STONES.",
            "A helper on a rock about halfway down can heal your team.",
            "At the very bottom is the Drowned Gauge Station. Its door is in the rock.",
        ]},
        {"title": "To the Pokémon League", "goal": "After the storm machine is off, cross Victory Strait to the Pokémon League.",
         "steps": [
            "Come back to Crown Landing after the Drowned Gauge Station. The Sea Lark is in. Meet your mother on the pier at the bottom right of town.",
            "The patrol boat has moved. Surf down (south) from the left side of town, through the gap in the reef, into Victory Strait.",
            "Keep surfing down. A sign says VICTORY ROAD: follow the shore around the point. The cave entrance is near the bottom.",
            "Go through Victory Road. You can cross its pool with Surf. Climb up through the east hall.",
            "The top of Victory Road comes out at the League Gate. Your rival waits there for one last battle.",
        ]},
    ],
    "MeridianVictoryRoad1F": [
        {"title": "Getting through Victory Road", "image": "MeridianVictoryRoad1F", "goal": "Climb through Victory Road to the League Gate.",
         "steps": [
            "On 1F, go up the long east passage, then left along the top to the stairs down.",
            "In the Depths, walk along the south shore of the pool, then up the east side and over the bridge at the top.",
            "The stairs come out on Headland Ledge, outside. Climb the ledges with the stone steps, then go in the cave door at the top.",
            "In the upper cave, go up the west side, then right along the steps to the exit at the top. The League Gate is outside.",
         ]},
    ],
    "MeridianDrownedGauge1F": [
        {"title": "Getting through the Drowned Gauge Station", "image": "MeridianDrownedGauge1F", "goal": "Get down to Vane's storm machine on the bottom floor and switch it off.",
         "words": [["Storm machine", "Vane's machine. It pushed storms away from the harbors, and its signal made the tide machines go blank."],
                   ["Wells", "Deep pits in the floor. A pump fills them with water or empties them."]],
         "steps": [
            "Rusk is near the entrance. He's quit SLUICE and gives you a tip: raise the water to cross, lower the water to find the door.",
            "Check the east hall on this floor first. The crew left a Max Potion there.",
            "The pump switches are on the top wall. Each one asks if you want to flood or drain the wells.",
            "While the wells are flooded, you can Surf across the high water to the far stairs.",
            "Drain the wells to walk on the floor of B1F. TM Flash Cannon is on the drained floor, and so are the stairs down.",
            "On B2F, Vane stands on the platform in front of his storm machine. Battle him.",
            "After you win, press A on the switch to cut the power. The storm wall breaks, and Rayquaza comes down into it.",
        ]},
    ],
    # ------------------------------------------------------------------ Postgame
    "MeridianGullsRestHeights": [
        {"title": "Postgame: the nightmares", "spoiler": True, "goal": "Everyone on Gull's Rest is having the same bad dream. Find out why.",
         "steps": [
            "Take the ferry from Crown Landing, or Surf west along Ferry Run.",
            "Talk to your rival on Gull's Rest Heights about the black-wave nightmares.",
            "Meet Cresselia on the Heights and take the Lunar Feather.",
            "Surf to the channel south of the ferry lane on Ferry Run. The feather's light clears the mist. Newmoon Islet is there, and Darkrai is on it.",
            "Go back to your rival on the Heights. The nightmares are gone.",
        ]},
    ],
}

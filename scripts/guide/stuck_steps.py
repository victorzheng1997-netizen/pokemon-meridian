"""Step-by-step help for story and puzzle spots, shown behind a "Stuck?" reveal on each place page.

Keyed by the place's map id. Each entry is one task; steps are revealed one at a time in the guide.
Keep these in sync with the scripts when a puzzle changes (texts quoted here come from scripts.pory).
"""

STUCK_STEPS = {
    "MeridianSaltwick": [
        {"title": "After the Shoal Badge", "steps": [
            "Beat Gemma in Saltbloom Gym. Cole takes the middle lane, Ellis the left and Nava the right. Water, Grass and Fighting moves beat her Rock types.",
            "Talk to Nora in town to pick up the DexNav.",
            "Head back into Tidepool Cave. The badge lets you up onto the high shelf.",
        ]},
    ],
    "MeridianTideCaves": [
        {"title": "Reaching Tidetop Trail", "steps": [
            "You need the Shoal Badge from Gemma in Saltbloom Gym first.",
            "Walk to the inspection shelf. With the badge, the crew lets you up.",
            "Read the survey ledger on the shelf.",
            "Climb the ladder beside it. It comes out on Tidetop Trail, which leads east to Reedcross Village.",
        ]},
    ],
    "MeridianReedbud": [
        {"title": "Opening Reedbud Gym", "steps": [
            "Talk to Bess beside the sluice.",
            "Turn the red sluice wheel at the head of the wooden deck. The plank lowers across the channel.",
            "Enter the Reedbud Pump House east of the deck and beat the three Sluice crew members holding the desk.",
            "Once the crew leaves, cross the plank to the old gauge housing and listen to the drum inside.",
            "Check under the latch: there's a replacement receipt from Cinder Quay. Reedbud Gym is now open.",
            "Isla uses Grass types. Bring Fire, Flying, Ice or Bug moves.",
        ]},
    ],
    "MeridianCinderQuay": [
        {"title": "Opening Cinder Gym", "steps": [
            "Go into the Kiln Shed beside the docks. TM61 Will-O-Wisp is inside.",
            "Read Rusk's shipping manifest in the shed. It points to Sluice orders from Bellmouth City and opens Cinder Gym.",
        ]},
        {"title": "The Cinder Gym vents", "steps": [
            "Turn the valve on your left first, the lower vent. Air rushes in and the first shutter lifts.",
            "Walk through, then turn the valve on your right, the upper vent. Heat rolls out and the last shutter lifts.",
            "The practice floor is open. Tilda uses Fire types: Water, Ground and Rock moves work well.",
            "The Kiln Badge opens the freight gate north of the Gym onto Kiln Road.",
        ]},
    ],
    "MeridianBellmouth": [
        {"title": "The Sluice office", "steps": [
            "Visit Pell at the Shipping Office to match your Cinder Quay receipt.",
            "Cross the street into the Sluice office and battle up to the second floor.",
            "Reach the vault on 2F (TM Dark Pulse is there). Vane admits to swapping the drums and runs toward berth three.",
        ]},
        {"title": "The Bellmouth Gym bells", "steps": [
            "A boat call is short, then long. The short bell is on the west (left) side, the long bell on the east (right).",
            "Ring the short bell on the west side first.",
            "Then ring the long bell on the east side. The center rail opens.",
            "Orrin uses Normal types. Fighting moves pay off; watch for his Staravia.",
        ]},
        {"title": "Getting past the east gate", "steps": [
            "You need both the Signal Badge from Orrin and the Sluice vault record.",
            "Then take Foghorn Walk east toward Wrackford Port.",
        ]},
    ],
    "MeridianDryDock": [
        {"title": "The Salvage Barge", "steps": [
            "Board the Salvage Barge at berth three, east along the quay.",
            "Clear the crew across the Deck (TM Iron Head is there) and go down into the Hold.",
            "Examine the ticking canister below deck. You copy the time printed on its paper strip.",
            "Go back to Dry Dock and speak with your rival. That logs the blank hour and opens Wrackford Gym.",
        ]},
    ],
    "MeridianWrackford": [
        {"title": "The Wrackford Gym gangway", "steps": [
            "The winch is tagged 'Hold for berth three report', so finish the Salvage Barge at Dry Dock first.",
            "Use the west winch. The gangway rises into place.",
            "Cross to Renn. He uses Water types: save a Grass move for his Drednaw and Palpitoad.",
        ]},
    ],
    "MeridianCopperhold": [
        {"title": "Getting the tram running", "steps": [
            "Enter Relay HQ. On 1F, press the big LOBBY SHORTCUT switch to open the blast door.",
            "Go down to B1F. Step on the green button: the green barriers drop and the blue one rises. TM24 Thunderbolt is on the switch floor.",
            "Beat Vern, then Rusk. Use the console behind him to put the room power on and let the worker leave. Use the console again to restore the street feed and print the power log.",
            "Outside, reset the three tram relays: beside the clinic, beside the tram station and in the east yard.",
            "Step through the red door at the lower depot to ride up. The red door under the green roof up top rides back down.",
        ]},
        {"title": "Copperhold Gym", "steps": [
            "Hit the test switch. The middle beam cuts out and the test bay opens.",
            "Halda uses Electric types. Ground types ignore Electric moves; Mudbray and Sandile live in Wrackyard.",
        ]},
    ],
    "MeridianCopperline": [
        {"title": "Crossing the footbridge", "steps": [
            "Speak with your rival at the damaged footbridge.",
            "Turn the hand winch behind you to rescue the stranded Wingull. The way east opens.",
        ]},
    ],
    "MeridianHighmoor": [
        {"title": "The Highmoor Gym levers", "steps": [
            "Two gates, two levers. Start on the west side.",
            "Flip the west lever. The west gate slides open and the lower passage clears.",
            "Then flip the east lever. The east gate opens and the upper passage clears.",
            "Corwin uses Flying types: Electric, Ice and Rock moves work well.",
        ]},
        {"title": "Resetting the Signal Tower", "steps": [
            "Win the Summit Badge from Corwin first; until then Hale won't let anyone climb.",
            "Go to the Signal Tower east of town. Hale tests you with a battle, then lets you up.",
            "Mind the wind shaft on 2F and keep climbing to 3F.",
            "Use the switch on the 3F console. The signal comes back, and Pell gives you a copy of the raw survey.",
            "Take Cloudstep Path east to Coldrun Village and ask at the icehouse.",
        ]},
    ],
    "MeridianColdrun": [
        {"title": "The Coldrun Gym footbridge", "steps": [
            "Go to Coldrun Icehouse first and talk to Mina for today's pressure log.",
            "In the Gym, ignore the summer intake; it's shut for winter.",
            "Use the winter intake. The pressure settles and the footbridge drops into place.",
            "Cross to Petra. Lead with a Fighting type, and save an Electric type for her Walrein. Fighting moves can't touch Froslass.",
        ]},
    ],
    "MeridianDrownedGauge1F": [
        {"title": "Getting through the Drowned Gauge Station", "steps": [
            "Rusk's tip: water up to cross, water down to find the door. Check the east hall on 1F first for a Max Potion.",
            "The wells switch floods or drains the wells. While they're flooded, the high water carries you across to the far stairs.",
            "Drain the wells to walk the floor of B1F. TM Flash Cannon is on the drained floor, along with the way down.",
            "On B2F, beat Vane in front of the transmitter, then pull the switch to shut the pulse down.",
        ]},
    ],
    "MeridianBreakwater": [
        {"title": "Postgame: the Survey Log", "spoiler": True, "steps": [
            "After the Hall of Fame, visit Professor Larch in his lab for the Survey Log.",
            "Check all eight tide gauges: Seabell Town, the two Route 2 bridge gauges, Sedge Flats, Kiln Road, Foghorn Walk, Copperline and Coldrun Pass.",
            "The last five gauges also have optional Legendary encounters nearby.",
            "Report back to Larch once all eight are logged.",
        ]},
        {"title": "Postgame: the remnant crews", "spoiler": True, "steps": [
            "Talk with Vane and Larch at the lab.",
            "Clear three crews in any order: Tera at Drowned Gauge Station B2F, Merrin at Coldrun Icehouse and Greer in Wrackyard.",
            "Each one unseals a chamber (Regirock, Regice, Registeel). Battling the Regis is optional.",
            "Report back to Larch to open the way to Gull's Rest.",
        ]},
    ],
    "MeridianGullsRestHeights": [
        {"title": "Postgame: the nightmares", "spoiler": True, "steps": [
            "Talk to your rival on Gull's Rest Heights about the black-wave nightmares.",
            "Find Cresselia on the Heights and collect the Lunar Feather.",
            "Surf south from Ferry Run to Newmoon Islet and face Darkrai.",
            "Return to your rival on the Heights to lift the nightmares.",
        ]},
    ],
}

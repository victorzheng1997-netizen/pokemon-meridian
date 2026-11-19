# Bellmouth Sluice field office

Draft for Claude's story edit. Each quoted block is a text box or a short run of boxes. Stage directions describe intended effects. The layout determines the final walking paths, object positions, and box breaks.

## Front desk

The office is open to walk-ins. A brass bell sits by a stack of forms. Moss is coaxing a Chewtle away from the bell. The upstairs door is marked STAFF ONLY.

> **Moss:** No, you can't eat it. You'll have to get a job like the rest of us.

The player tries the staff door.

> **Moss:** Hey! I get in trouble if you go up there. Come here, Chewtle. Spit it out.

> **Chewtle:** Chrr!

Optional battle if the player checks the door again with Moss watching. On defeat, Moss looks at Chewtle, then at the bent bell.

> **Moss:** You could've chewed the sign. I hate that sign.

Moss stays by the desk. Jory at the stair landing and Arden at the vault door are the required bouts. Tamsin is tending the pump sample tanks on the second floor. Wick waits near the records sorting room. Let the player walk up to those two to battle and return to the stairs without passing either sight line.

> **Jory:** Turn around. If you get caught up here, they'll ask who let you past. I can't have my mum hear I lost this job.

> **Jory, after:** Go on, then. I was downstairs getting tea.

> **Arden:** He said to knock if the phone rang again. All I can hear is the water in the pipes.

Arden hears the player approach and turns.

> **Arden:** Oh! You can't be here. Carkol, with me!

> **Arden, after:** If he asks, I knocked. I should've knocked.

## Records vault

A telephone receiver rests beside an open ledger. The window looks out on the harbor. Vane is marking arrivals, one finger following the line so he doesn't lose his place.

> **Vane:** Ah. Come here. See that little tug? Wait for it.

A horn sounds from the harbor. Vane puts a pencil mark in the ledger.

> **Vane:** That's nine. I make myself stay till the last one comes in. When I was little, we used to keep the kettle on till we heard my father's horn.
>
> My mother wore a groove in the floor between the stove and the window. You could feel it through your socks.

The player pulls the Cinder Quay receipt from their Bag. Vane sees the blue edge.

> **Vane:** Look at that edge. Pell still uses the cheap blue paper. You can spot his work a mile off.

Vane opens the ledger drawer and lifts out a carbon copy. The player lines up the crate numbers with the Cinder Quay receipt. The ledger entry reads SCRAP. The copy reads WRACKFORD PORT, BERTH THREE.

> **Vane:** You can have that. I signed the change.
>
> Did you see the Wingull out by Seabell? One came down on our roof. It was so tired I could pick it up with my hands.
>
> I carried it to the harbor and it flew right back to that roof.

He closes the ledger. The player takes the copy.

> **Vane:** When we send a storm out past the headland, our signal goes with it. The birds hear us over whatever used to guide them.
>
> I promised I'd find a way to turn it down. Then the boats started coming home.

The receiver clicks. Vane picks it up.

> **Vane:** Hello? ... No. Put Cal on. He knows where the shutoff is.
>
> Hello?

A pause. Vane hangs up with care.

> **Vane:** Berth three. They said the water went still. I told them to get up on deck.
>
> There's a boat waiting for me. If you go down there, keep off the lower steps. Please.

Vane takes the back stairs. Rusk comes in through the office door and sees the receiver on its cradle.

> **Rusk:** Who called?
>
> ... Berth three? I put Cal on that shift. His kid's waiting for him at the ferry.

Rusk grabs the copy, then smooths the edge he crumpled.

> **Rusk:** You saw what I signed for. Those old gauges worked. I knew they worked.
>
> I signed anyway. We hadn't had a full week's pay since March.

He hands back the copy and goes to find a boat.

## Outside

Pell waits far enough from the entrance to pretend he was passing by. He sees the copy in the player's hand and rushes over.

> **Pell:** Oh, thank goodness. I was about to go in after you. I'd got as far as holding the door. Twice.
>
> Did you say the line went dead? Then we haven't got till morning.

He looks toward the fog and points to the road above the seawall.

> **Pell:** Foghorn Walk. East, up on the crest where you can see your feet. It'll take you to Wrackford Port.
>
> Finn went to the dry dock. They asked me to tell you they were only going to look. You know what they're like. Please catch up with them.

On repeat:

> **Pell:** Wrackford. Berth three. I can still smell the ink on that copy.

## Game state

- Keep `FLAG_MERIDIAN_PELL_RECORD_READ` as the berth-three lead. Set it when the player reads the original carbon copy in the vault, before any exit or Pell conversation that relies on the lead.
- For an older save with the lead, keep the existing route gate and journal/sign behavior. Let the player replay the office's evidence as an optional visit. Use a separate unused permanent flag for Vane's one-time scene if the lead and scene can be reached separately. Reserve its numeric ID at integration.
- On a loss, use standard whiteout and trainer defeat handling. Pair any scripted lock with release and a route back to Bellmouth Clinic. The boss for this office is Arden. Vane leaves without a battle.
- The east cutoff still requires the Signal Badge and the lead. The lower-steps warning is story direction. Keep the existing Dry Dock device report and berth checks.
- Add a short Finn beat at Dry Dock only when that stretch is in scope. This scene gives their location and motive without requiring a new battle or a new progression flag.

## Registration

The two floors append Meridian map numbers 49 and 50. Bellmouth outbound slot 5 goes to the right exit mat on 1F. Both exit mats return to that same exterior slot. Trainer IDs 895–899 are Moss, Jory, Tamsin, Wick and Arden, with native defeat flags 0x904–0x908. After Jory's win, he moves from (12, 5) to (11, 5) to clear the stair approach. Arden's native defeat flag opens the vault. The cutscene stages Rusk in the room as Vane takes the call, so both can leave along the same path without crossing the player at the ledger.

The public shipping office gives a tip and the vault's carbon copy sets the original berth-three flag. Already-earned flags continue to open the east road on older saves. Two unused permanent flags record the vault scene and Pell's follow-up. The exterior initially keeps that Pell object hidden. The store and museum exits temporarily occupy disabled slots 3 and 4 until their interiors are registered.

The field-office build at SHA-256 `eadca8d64083ff75b2bf9dd4ad036d34869888a1f007116d8d84a79362cd4e77` passed the 51-map validator and the Gen 9 trainer legality check. In mGBA, a disposable older save entered via Bellmouth, won both sight-triggered battles, read the copy, spoke to Pell, and retained the new state through Save and Continue. Both exit mats, both stair directions, the initially sealed vault, the repeat ledger, and an older save's Foghorn access were checked. Optional fights and whiteout were not exercised in this pass.

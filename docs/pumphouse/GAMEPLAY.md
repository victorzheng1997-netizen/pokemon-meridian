# Reedbud Pump House gameplay draft

The Pump House is the first Sluice crew encounter, after the Shoal Badge and before Isla's Reed Badge. Bess knows the old drum still works. The player finds a Sluice order to scrap it anyway, then reads the working drum and finds the replacement receipt stamped CINDER QUAY. The receipt is the lead that gets the player to Isla and later to Rusk's dispatch shed. Keep Vane's first appearance in Bellmouth. [Story, act 2](../STORY.md#story-beats) · [Approved layout](LAYOUT.md)

## Progression and saves

1. Bess shows the player how to lower the plank. On the far bank a Sluice lookout says the drum is waiting to be hauled away. The lookout is a talk-only object. The drum's own interaction sends the player to the Pump House while the crew is present, so approaching from a different tile gives the same directions.
2. Inside, the player can fight the three workers by entering their sight lanes or talking to them. The desk checks all three native trainer defeat bits. The foreman talks from beside the desk and yields the work order after all three battles. His conversation is optional. The exit stays open from both mats, with a return to the Reedbud clinic for healing.
3. Reading the order with all three fights won starts the stand-down. The foreman lets the drum stay and the crew clears out. Commit the crew flag at the end of the order interaction and remove the four interior objects immediately. The hide flag handles the lookout when the player returns outdoors. Reading the desk again gives the filed note.
4. Return to the drum. The existing interaction shows the tide marks and Cinder Quay receipt, sets `FLAG_MERIDIAN_REEDBUD_DRUM_READ`, and removes the Gym watcher. Its existing repeat line and Isla's native Gym progression still apply. The player can save between reading the order and reading the drum.

| Flag | ID | When it is set |
| --- | --- | --- |
| `FLAG_MERIDIAN_REEDBUD_SLUICE_OPEN` | `0x2A`, existing | The wheel lowers the plank. |
| `FLAG_MERIDIAN_REEDBUD_DRUM_READ` | `0x2B`, existing | The player reads the drum. This remains the sole completion flag. |
| `FLAG_MERIDIAN_REEDBUD_PUMP_CREW_GONE` | `0x479`, proposed | The stand-down completes, or a legacy completed save first loads Reedbud or the Pump House. Shared object hide bit for the lookout, all three trainers, and foreman. |
| `FLAG_ITEM_MERIDIAN_PUMP_ETHER` | `0x472`, proposed | The Ether leaves the floor, either through a successful pickup or when the cache is retired for a legacy completed save. |

The proposed permanent IDs are unused in the current pin and sit outside both trainer banks and daily flags. Recheck allocation at wiring. The three fights use their normal defeat bits. The transitions below use the existing save fields.

- **Older save with the drum read.** When `DRUM_READ` is set and `PUMP_CREW_GONE` is clear, set both new hide bits before Reedbud or the Pump House spawns its objects. Cover direct Continue in Reedbud as well as a seam or warp arrival. The room is empty, both mats work, and the desk has the filed note. Keep the saved plank, badge, trainer and Bag state.
- **New playthrough after the order.** `PUMP_CREW_GONE` is already set by the time the player reads the drum, so the legacy initialization leaves an unclaimed Ether available. A failed pickup leaves the ball in place. No forced rematches on re-entry after a whiteout or Save and Continue.
- **Older Reedbud position on the removed spit.** All six cells at x 28–29, y 20–22 are now blocked in the supplied binary. Before map and avatar setup on Continue, redirect that Reedbud spawn to (30, 25) on the forecourt. Cover saved position and a pending Continue destination on those cells. The coordinate check can be reapplied safely because the destination is outside the six-cell footprint. Preserve all existing warp slots and object local IDs. Append the Pump House door after Reedbud's four existing warps.

## Trainers

The new Tidetop opponents and Ren run Lv. 11–12. Isla's juniors run Lv. 12–14 and Isla runs Lv. 14–16. Three battles here add four Pokémon at Lv. 12–13. The foreman closes the scene in dialogue, so there is a breather before the Gym. Use single battles, the existing Sluice Worker class and Sailor battle portrait, ordinary trainer stat generation, zero EVs, no held items and the basic trainer AI. The moves below are level-up moves at the listed levels in the pin's Gen 9 learnset selection, including its fallback to an earlier official learnset for species absent from Scarlet and Violet. Use the engine's normal type chart, accuracy, damage, abilities and per-move physical/special split. [Tidetop wiring](../../MAP_AUDIT_ARCHIVE.md#tidetop-trail-expansion-2026-11-20) · [Bellmouth crew templates](../../game/data/maps/MeridianBellmouthSluice2F/map.json)

| Worker | Proposed trainer ID / defeat bit | Overworld sprite | Party |
| --- | --- | --- | --- |
| Noll, floor hand | 918 / `0x91B` | `OBJ_EVENT_GFX_SAILOR` | Machop Lv. 12, Guts, Low Kick / Leer / Focus Energy |
| Etta, intake hand | 919 / `0x91C` | `OBJ_EVENT_GFX_WOMAN_3` | Tympole Lv. 13, Hydration, Echoed Voice / Acid / Mud Shot |
| Nibs, parts hand | 920 / `0x91D` | `OBJ_EVENT_GFX_SAILOR` | Rolycoly Lv. 13, Heatproof, Smack Down / Rapid Spin / Tackle. Chewtle Lv. 12, Strong Jaw, Water Gun / Bite / Tackle. |
| Foreman Merrit | Talk only | `OBJ_EVENT_GFX_SAILOR` | Stands beside the work order. |
| Exterior lookout | Talk only | `OBJ_EVENT_GFX_SAILOR` | Waits by the forecourt. |

Check all three starters on the clinic → Pump House → Gym stretch, with party-wide Exp. Share off and on. In particular, check whether Nibs's last pairing is too punishing for Fennekin at the end of the room. Re-run trainer legality on the integrated parties.

## Dialogue draft

### Reedbud

| Speaker and state | Line |
| --- | --- |
| Bess, before the plank | “I know that rattle. I've oiled the drum myself since I was knee-high. Turn this wheel and the plank'll come down. Go hear it for yourself.” |
| Bess, plank down and crew present | “The plank's down. Did you see the fellow waiting by the pool? Ask him why he needs a cart for a drum that still turns.” |
| Lookout | “That's for scrap. Soon as the cart comes, it's gone. Want to argue with the order? Merrit's in the pump house, east of here.” |
| Drum, crew present | “The drum gives a little clack. It's still turning. A Sluice crew is waiting to haul it away.” / “The pump house is just east of the deck.” |
| Bess, crew gone, drum unread | “They called off the cart? Ha! Go on, then. The drum's across the plank. Put an ear to it.” |
| Bess, drum read, before the badge | “Hear it? Same little catch on every turn. I told them it still worked.” / “Take that receipt to ISLA at the GYM. She'll listen.” |
| Bess, after the badge | “You'll find CINDER QUAY past the east gate. I'll stay and keep this wheel oiled.” |
| Gym watcher, crew present | “ISLA said to send anyone asking about the drum to BESS. She's down at the SLUICE WORKS. Mind the wet boards.” |
| Gym watcher, crew gone, drum unread | “The Sluice crew cleared off? Then go see what they were in such a rush to take. ISLA's right here when you get back.” |
| Gym watcher, drum read or badge earned | The watcher is already gone using the existing drum flag. |
| Drum, first read after stand-down | “The old drum turns cleanly. It still carries a full ribbon of tide marks.” / “A replacement receipt is tucked under the latch. It bears a CINDER QUAY stamp.” / “ISLA will want to see this.” |
| Drum, repeat or older completed save | “The old drum still turns. A receipt on the side is stamped CINDER QUAY.” |

### Pump House

| Speaker | Challenge | Loss and repeat |
| --- | --- | --- |
| Noll | “I was told to mind the door. Usually that means I get to finish my sandwich. All right, MACHOP. Up you get.” | “Well, there goes my break.” / “My orders just said mind the door. They never said what was wrong with the drum.” |
| Etta | “Hear that gurgle? If this pump goes quiet, shout. If it bangs, run.” / “TYMPOLE! Let's show them the difference.” | “Hah! You heard that one.” / “BESS can tell how the old drum's running just by the sound. I've been trying to learn that.” |
| Nibs | “See those shiny brass collars? I polished every one! Go on, have a look.” / “A look! I never said you could touch!” | “Now I've got prints all over them.” / “That's a good set of parts. I still want to know why they'd send us good parts for a drum that works.” |
| Merrit, crew still active | “I trust my crew with that pump. If they tell you to step back, you step back.” / “NOLL's by the door. ETTA's at the intake. NIBS is in the parts.” | |
| Merrit, all three down, optional talk | “Didn't think you'd get past NIBS. He's been itching to show somebody those parts.” / “Well? My copy of the order's on the desk. Go on and read it.” | |
| Desk, crew still active | “MERRIT. Leave my papers be a minute, will you? Once my crew's heard you out, I'll show you the order.” | |
| Desk, first read | “SLUICE WORKS ORDER” / “REEDBUD GAUGE DRUM. Bench test passed. Drum turns freely.” / “SCRAP ON COLLECTION. Replacement dispatched from CINDER QUAY.” | |
| Merrit, at the desk on first read | “I was there when it passed. They sent the cart anyway.” / “…Call it off. BESS can keep her drum.” | |
| Filed order, repeat or older completed save | “REEDBUD DRUM. Bench test passed. Scrap pickup canceled.” / “A copy of the replacement receipt is still tucked under the drum's latch.” | |

Use short pages and run the text through Poryscript formatting at wiring. The desk scene should work from the desk approach whether or not the player initiated Merrit's optional talk. The quiet variant is a note on the desk with no voice line.

## Reward and layout requests

One **Ether** (`ITEM_ETHER`) in the spare-parts nook. Use standard item-ball pickup behavior, including the full-Bag retry. The Ether can help a party coming back for Isla or saving low-PP moves for the next route. The crate nook remains accessible during the fights and after stand-down for new players. The old-save desk-only variant retires the ball.

| Feature | Proposed event positions in the composed layout |
| --- | --- |
| Exterior door and return | (30, 24) with entry from (30, 25). Verify that exiting lands on the forecourt facing down. |
| Exterior lookout | (24, 23), facing south, with (24, 24) as the talk cell. Keep the deck and the route east via the forecourt clear. No sight trigger. The nursery keeper stays at (26, 24). |
| Interior mats | (4, 13) and (5, 13), both to the same outside door. The inward steps are (4, 12) and (5, 12). |
| Noll | (7, 11), faces west with range 3 on (6–4, 11). |
| Etta | (7, 3), faces south with range 4 on (7, 4–7). |
| Nibs | (15, 11), faces west with range 3 on (14–12, 11). Check the walk-behind scaffold tiles in the actual approach. |
| Foreman and desk | Merrit at (20, 5), facing south. Put the note interaction on the desk edge at (18, 4), read north from (18, 5). Keep that floor cell and the route around Merrit clear. |
| Ether | Item ball at (20, 10), approached through the south end of the nook. Leave the x 20 approach and the bottom return lane open. |

Use the approved pipe crossings at (8, 9–10) and the lower return on row 13. The desk check covers players who take the bottom lane or approach a trainer from the back. The intended walk needs no field move and leaves room to step around defeated trainers.

For wiring acceptance, walk both mat exits, the three sight lanes, a deliberate bottom-lane bypass, and a talk-initiated battle. Check a loss and healing return, a foreman chat, desk before and after the last win, the crew departing, the drum and Isla, the item with a full Bag and after freeing space, and Continue after a partial clear, after the order, and after the drum. Load old saves on the six spit cells and an old drum-read save in Reedbud. Confirm Bess's and the Gym watcher's visible states with the native text boxes.

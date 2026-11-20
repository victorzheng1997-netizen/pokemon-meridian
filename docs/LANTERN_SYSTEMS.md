# Lantern Town and Route 1 systems handoff

Design reservations pending the composed layouts and coordinate handoff. [Zoning sketch](../.local/qa/claude-gate/lantern/zoning.png)

## Registration and travel

- Append `MeridianLanternTown` as group 75, map 65 (0x41). Append its layout and map section to their registries. Register the 32 × 28 General and Slateport layout, player-facing name, region map position, and walkable Continue anchor. Append any confirmed house interiors after the town in door order.
- Resize Route 1 (75:3) to 56 × 28. Keep columns 0–23, the west seam, pond, Pip and Lio. Retain the cove Potion and its current flag at the handed-off location. Update Lio's directions and the eastern signs for Lantern Town.
- Replace Route 1's east connection and Causeway's west connection with reciprocal Lantern Town connections. Both new seams use offset 0 and rows 8–9. Seabell's existing seam stays at offset 0.
- Move the single exterior Center entrance from Route 1 slot 0 to Lantern Town slot 0. Preserve interior map 75:4, its exit slots 0 (6, 10) and 1 (7, 10), and their order. Both exit slots return to Lantern Town slot 0. Town slot 0 enters interior slot 0. Route 1's retired exterior slot has no active doorway. Confirm no script or warp targets the retired slot before removing it.
- Keep the Center interior, nurse, PC, keeper's survey script and flags, and `HEAL_LOCATION_MERIDIAN_CENTER` at (7, 5). The lamp can have a short optional interaction. Keep the bridge-gauge directions accessible to anyone using the Center. Lantern's services are healing, storage, and fishing.

## Continue migration

Reserve a permanent, unused migration flag after checking the finalized registry. In the existing Continue entry point, recognize the first load on the expanded ROM. Redirect old Route 1 positions in columns 24–35 to a verified walkable road cell near the join with the preserved west portion. The existing fallback for invalid Route 1 cells should use that same safe cell. On subsequent saves, legitimate positions on the new east half resume normally. Set the migration marker on new games before Route 1 can be saved and persist it through normal saving for migrated games.

Keep a valid Center interior position, falling back to (7, 5) if needed. Center exits resolve through the new map scripts and static exit targets, including after whiteout. Audit pending Continue warps and saved dynamic/return warp records for targets in the old Route 1 range before deciding which fields need normalization. Preserve badge, survey, Berry, cache and defeated-trainer flags, party and storage data. Test native saves from both Route 1 halves, the old Center approach, both Center exit lanes, and a new save in the rebuilt east half. Test a whiteout using the old Center respawn, then a second native Save and Continue.

## Optional trainers

| Placement | Trainer and defeat flag | Proposed party |
| --- | --- | --- |
| North grass spur | Bug Catcher Kitto, 904 / `0x90D` | Lv. 5 Wurmple, Shield Dust, Tackle / String Shot / Poison Sting |
| Shell Cove spur | Fisher Bram, 905 / `0x90E` | Lv. 5 Goldeen, Swift Swim, Peck / Tail Whip / Supersonic |

The moves match the pinned Gen 9 level-up tables at Lv. 5. Use normal trainer stats, with default IVs and EVs and no held items. Keep both fights off the main lane and check the sight lines, repeat dialogue and defeat-flag persistence in mGBA. Recheck abilities, opposing-team legality and the Badge 1 curve after wiring.

## Old Rod

Move the current Seabell dockhand gift to the Lantern jetty. Use `ITEM_OLD_ROD` (709) and existing permanent `FLAG_MERIDIAN_OLD_ROD_RECEIVED` (`0x0E9`). A save with the claim flag gets repeat dialogue. If the Rod is already in the Bag with a clear flag, set the flag and use the same repeat dialogue. Otherwise give the item with the standard Bag receipt script and set the flag only when it succeeds. On a full Bag keep the gift available for retry. Retain the Seabell dockhand's Wingull dialogue. Test receipt, repeat, full Bag retry and Continue, including old Seabell claims.

- **Lantern sea and jetty:** Lv. 5–8 Magikarp (70%) and Finneon (30%) in the two Old Rod slots. These waters can share the native map-level table. Populate remainder slots as legal data for later rods, after checking the roster and progression.
- **Route 1 pond and coast:** keep the current native shared Old Rod table, Lv. 5–8 Surskit (70%) and Wooper (30%). The current fishing lookup uses one table per map and time of day. Check whether each bank and the cove actually accept casts. Keep the current land, Good Rod and Super Rod slots intact on Route 1.
- Render the availability report once wired. Check the first rod milestone, habitat names, rates and all listed fishing methods. Keep early availability behind the same reachable story route in the report.

## Resident drafts for Claude

1. **Jetty angler, first talk.** “See that float? I’ve been watching it since breakfast. I could use another pair of eyes! Here, take my OLD ROD. When you get a bite, reel it in quick!”
   - **Full Bag.** “Your BAG’s packed solid. I’ll keep the rod right here.”
   - **Repeat.** “I tried fishing from the beach once. Spent the whole morning catching my own boot.”
2. **Green, older kid.** “I can make it from the well to the lamp without stepping on a crack. Want to see? Wait! That one doesn’t count!”
3. **Green, younger kid.** “I’m the Wingull. You have to be the hat that blows away. Ready? Kyaaah!”
4. **Survey volunteers’ household, volunteer.** “I let the kids call out the numbers while I write. They shout ‘zero’ loudest. That’s how I know they’ve got it right.”
5. **Survey volunteers’ household, partner.** “We used to go down to the bridge together. Now I put the kettle on when I see that little lantern coming home.”
6. **West house, parent.** “My kid brought a Wooper home in a soup pot. It’s got the run of the house now. We eat sandwiches.”
7. **East house, grandparent.** “I mend coats for the bridge crews. Every pocket comes back full of sand. I could make myself a beach.”
8. **Main street, passer-by.** “Heading east? Follow this road straight onto LANTERN BRIDGE. The CENTER’s right here if your Pokémon need a breather.”

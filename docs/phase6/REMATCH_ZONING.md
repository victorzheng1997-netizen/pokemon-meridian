# Phase 6 zoning: Trainer rematches

**Planning draft, 2026-11-29.** Use the Vs. Seeker for optional route battles after Renn. Ship the route feature as its own slice after Phase 5 closes, before adding the G1 facility pools. Give Gull's Rest its own postgame Hall bouts once G0 access is signed off. This packet uses Meridian source `0c9b3a3` and the pinned expansion `79dd436920845ebc145577649de624f65298c209`. [Current campaign curve](../phase5/GYM_CURVE_PIECE_2.md) · [Approved Gauntlet scope](GAUNTLET_ZONING.md) · [Working pace](../standards/WORKING_PACE.md)

## Device and acquisition

Use the existing Vs. Seeker Key Item (`ITEM_VS_SEEKER`, 714), scan effect, emotes, Bag use and registered field shortcut. The **Wrackford salvager at (30,14)** gives it after Badge 5, the Dock Badge. Keep his Super Rod reward independent. Claim the rod first if both gifts are pending, then claim the Seeker on the next talk. Set the Seeker claim bit only when the item reaches the Bag, and let players retry if the Key Items pocket is full. An existing holder gets the repeat explanation. The gift starts discharged. The first practice candidates are the ordinary trainers along Foghorn Walk. This uses an existing object, its existing sprite and its current interaction tile. The route change uses existing trainer objects and requires zero new map IDs, warp slots, terrain edits or connections. [Salvager event](../../game/data/maps/MeridianWrackford/map.json) · [Current gift script](../../game/data/maps/MeridianWrackford/scripts.pory)

| Pinned setup | Meridian proposal |
| --- | --- |
| `I_VS_SEEKER_CHARGING` defaults to 0 and is a **flag ID**, even though the tutorial says to set it to `TRUE`. The engine sets it while invitations are active. | Point it at proposed permanent flag `0x2A5`. Use `0x2A6` for the one-time migration stamp and `0x2A7` for the claimed gift. The live flag header and current callers leave those three available. No new Var is required. |
| `FREE_MATCH_CALL` is already `FALSE`. Turning it on would remove shared storage and compile out the Seeker. The native call scheduler and registration still have paths before the item is acquired, despite the tutorial's blanket statement. | Keep `FREE_MATCH_CALL = FALSE` and bypass random Match Call scheduling and registration in the Meridian build. Keep Match Call and the PokéNav grant off. Check both before and after the gift, including a save with legacy rematch bytes set. |
| The default **five** in `OW_REMATCH_BADGE_COUNT` is checked by the Match Call counter. The pinned Seeker's field-use and step paths do not check it. It also has no 31% roll in the response loop, despite the tutorial. | Gate the gift, charge, scan and invite acceptance on Badge 5. Add an independent **31%** response roll per eligible on-screen trainer. Keep the native 100-step recharge and expiry when leaving the map or walking 100 steps. As in this pin, a scan that actually fires consumes the charge. Invalid uses consume none. |
| Its active-rematch array stores a full trainer ID in a `u8` and later compares the byte to the full ID. Above 255 this truncates, and IDs divisible by 256 appear to be uninvited. The stock selector also uses Hoenn progress flags and preceding rematch wins. | Store only a ready bit per Meridian trainer in the byte array. Resolve the selected team's **16-bit** ID from the row and Meridian flags when the player talks. Keep the existing 100 entries, step counter and save offsets. Select the highest currently unlocked tier so a lapsed player can return at the current curve. |

**Field scope.** Overworld use follows the engine's route/ocean map checks. Explicitly allow the five ordinary route caves in the roster, since `MAP_TYPE_UNDERGROUND` is outside the native outdoor check. All other interiors, including the Hall and the story facilities, stay out of the device's scope. An invitation requires the trainer's own base defeat bit, a current map match, an active visible object and an available tier. Allow talk-to-start only, with no approach retrigger on the original sight line. Keep each responder on its authored tile and use the emote or stationary animation. Bound the scan to active valid object slots and row indices. Keep first battles and any follow-up scripts intact. For existing `trainerbattle_single` entry points, branch after the base fight or its already-beaten check to a normal `trainerbattle_rematch` path with separate dialogue. The engine reads a leading trainer battle or a leading `vsseeker_rematchid` marker, which takes the base ID. Verify the marker and the selected party in the installed scripts. [Pinned tutorial](../../.local/engine/docs/tutorials/vs_seeker.md) · [Response and charge code](../../.local/engine/src/vs_seeker.c) · [Item restrictions](../../.local/engine/src/item_use.c) · [Battle dispatch and retirement](../../.local/engine/src/battle_setup.c)

## Roster, tiers and proposed IDs

**88 route trainers on 21 maps.** Include ordinary route trainers even if the first fight guards a lane, such as Beck, Ivo, Mack, Lis, Tess, Sander and Garran. Include the five ordinary Hush Trench trainers. Keep Finn's story battles, Kerr and Marris, the Pump House, Bellmouth Sluice, Dry Dock barge, Relay HQ, Signal Tower, Drowned Gauge, Gym juniors and Leaders, and League fights outside the route system. Gym Leaders and Finn have separate Hall bouts below.

| Team | Flag | Level target | Eligibility and progression |
| --- | --- | --- | --- |
| Dock | `FLAG_BADGE05_GET` | Last slot Lv. 31, two below Halda's Lv. 33 ace | Wave 1's 37 trainers through the Wrackford approach. Available as soon as the player has charged the gift. |
| Glacier | `FLAG_BADGE08_GET` | Last slot Lv. 45, two below Finn at Crown. Retain higher original slot levels on later routes, up to Lv. 51. | All 88 once their maps and first battles are reached. Crown's Surf, transmitter and League gates stay in place. |
| Champion | `FLAG_IS_CHAMPION` | Last slot Lv. 58, near Iona's Lv. 59 ace | All 88 after Meridian's Hall of Fame. Use the same flag as the Gull's Rest ferry, including on old champion saves. |

Earlier party slots sit two levels apart up to the last slot, with each original slot level as a floor. Keep each trainer's class, species lines, and existing party size. Evolve by the legal level or the appropriate available method when it suits the trainer. For branches, items and special evolutions, choose a form explicitly when authoring. Use the pinned Gen 9 moves, abilities and stats, ordinary IVs/EVs, and no stat inflation. No change to first-fight levels or the main curve. [Mechanics rules](../standards/MECHANICS.md#implementation-rules) · [Gen 9 team checker](../../scripts/qa/check-trainer-legality.py)

Read each arrow as **existing base ID → proposed rematch IDs**, ordered by the tiers the trainer has. Wave 1 has Dock / Glacier / Champion. Waves 2–3 have Glacier / Champion. The Badge 8 unlock keeps the Lv. 45 teams out of the Corwin and Petra legs. The proposed IDs take effect only after the old source references have been retired.

| Wave | Map | Trainers and slot assignments |
| --- | --- | --- |
| 1 | Brackish Shore | Pip 856 → 11/12/13; Molly 857 → 15/29/36; Kitto 904 → 39/45/46; Bram 905 → 58/59/75 |
| 1 | Lantern Bridge | Ollie 858 → 88/92/95; Lena 859 → 106/107/117; Fern 906 → 137/151/152; Rill 907 → 153/154/156; Walt 908 → 157/158/159 |
| 1 | Tidepool Cave | Hank 860 → 160/161/162; Izzy 861 → 163/164/165 |
| 1 | Lantern Tunnel | Orlo 921 → 166/167/168 |
| 1 | Tidetop Trail | Hollis 864 → 169/170/171; Ren 865 → 172/173/174; Posy 915 → 180/181/182; Oates 916 → 213/214/223; Percy 917 → 224/225/227 |
| 1 | Reedwater Loop | Moss 922 → 232/243/286; Pike 923 → 300/319/322; Sana 924 → 326/327/333; Nico 925 → 334/336/337 |
| 1 | Sedge Flats | Linn 869 → 338/340/341 |
| 1 | Kiln Road | Ivo 888 → 342/343/344; Beck 889 → 345/350/351; Nell 890 → 352/359/374; Sal 891 → 378/383/384; Edda 892 → 385/387/397 |
| 1 | Old Quarry Road | Lorne 926 → 398/399/400; Dene 927 → 403/405/408; Pia 928 → 413/414/415; Soren 929 → 416/420/435; Marn 930 → 436/441/442 |
| 1 | Foghorn Walk | Olin 874 → 443/444/445; Alba 900 → 446/447/448; Eno 901 → 450/451/452; Bess 902 → 453/454/455; Kell 903 → 456/457/458 |
| 2 | Wrackyard Road | Dax 877 → 459/460; Mack 886 → 461/462; Venn 937 → 463/464; Bryn 938 → 471/472; Ned 939 → 483/484; Gus 940 → 485/486 |
| 2 | Copperline | Bram 880 → 490/491; Lis 949 → 503/504; Rho 950 → 505/506; Thane 951 → 507/508; Wren 952 → 509/510; Avery 953 → 511/513; Merryn 954 → 539/553; Perrin 955 → 560/568 |
| 2 | Moor Road | Garth 976 → 576/577; Callum 977 → 578/580; Roan 978 → 581/594; Morag 979 → 595/598; Duncan 980 → 603/605; Fiona 981 → 615/617 |
| 2 | Cloudstep Path | Runa 883 → 618/619; Tess 887 → 620/626; Siv 966 → 628/629; Yara 967 → 631/633; Torin 968 → 634/651; Maeve 969 → 652/653; Leif 970 → 667/668; Sonja 971 → 669/670 |
| 3 | Coldrun Pass | Sander 982 → 671/673; Bjorn 983 → 674/675; Sigrid 984 → 676/677; Magnus 985 → 678/679; Freya 986 → 680/686; Ingrid 987 → 692/693 |
| 3 | Pass Tunnel | Casper 988 → 694/695; Kirsty 989 → 696/697 |
| 3 | Hush Trench | Ebb 991 → 698/699; Dane 992 → 700/701; Mira 993 → 702/703; Brea 994 → 708/709; Noam 995 → 710/711 |
| 3 | Victory Strait | Eda 1005 → 712/713; Tavis 1006 → 714/715; Merrit 1007 → 733/735; Naia 1008 → 736/738 |
| 3 | Victory Road 1F | Bram 1009 → 739/741; Iris 1010 → 742/746; Marl 1011 → 747/748 |
| 3 | Headland Ledge | Nell 1012 → 749/750 |
| 3 | Victory Road Upper | Garran 1013 → 751/752; Vera 1014 → 753/754 |

## Capacity and old saves

- **Trainer slots.** All IDs 0–1015 already have definitions. The scan found 13 vanilla symbols with no references beyond the constants and party tables. Keep 851–854 (the four player placeholders), leaving **nine immediately unreferenced candidates**. A further **216** candidates are referenced exclusively by dormant Hoenn Route 102–134 scripts, after excluding Route 111 and native rival variants. Neither group appears in the 78-row native rematch table, whose 369 distinct trainer IDs remain untouched. The scan checked tracked engine maps and scripts, C/headers, assembly, and project overlays. Preserve the live League IDs, Wally and Gym/League rematch references, Frontier Brain IDs 805–811, facility parties, every Meridian base ID and both extended defeat-flag banks. The proposed route waves use **213 slots** (111 + 56 + 46). The Hall takes **9**, for **222 of 225 candidates** and three unassigned dormant reserves (764–766). The plan fits at 1,016 after reclaiming dormant slots. The nine already unreferenced slots by themselves cannot support the roster. [Native reference scan](../../.local/qa/sol-rematch-zoning/audit.log) · [Per-ID source and defeat bits](../../.local/qa/sol-rematch-zoning/allocations.tsv) · [Current flag banks](../TECHNICAL_ARCHITECTURE.md#expansion-trainer-allocation)
+- **Retire the source references first.** Replace the applicable dormant trainer event scripts with inert endings and remove their trainer-object status before reassigning the constants and party records. Check the built script and table references for every reclaimed ID, including aliases and the native exits of any reused room. Audit normal and pending saves, ferries, Fly/Teleport, Escape Rope, respawn, seams and scripted warps for an entry into dormant Hoenn routes. The native Dome corridor and pre-battle room still have warp entries targeting the old Frontier exterior, whose ferry scripts can reach Slateport and Lilycove. Check whether those exits can fire in a supported state and retarget or seal them if they can. Trainer Hill also opens to Route 111. Keep Trainer Hill out of the Meridian graph and verify G0/G1 retargets and fallbacks before signing off. An ID with a surviving caller on a supported path stays pinned. The three reserve slots absorb only a small change in that audit.
+- **Rematch rows are a separate limit.** SaveBlock1 already has the 16-bit step counter at `0x9C8` and **100 one-byte** invitation entries at `0x9CA`. Keep both offsets, the flags/Vars offsets and the flash layout. Appending 88 rows to the native 78 cannot fit. Add a Meridian-only 88-row projection of the rematch table in ROM, use the existing array indices 0–87 for Meridian, and keep the native enum and its special trainer offsets intact. Use explicit table lengths in scan, ready check, tier lookup and end-of-battle cleanup. Do not run the native scheduler or Match Call registration against the Meridian rows. Set a build-time bound of 100 and require unique base and tier IDs. A later wave appends new row indices without reordering existing ones. [Rematch enum](../../.local/engine/include/constants/rematches.h) · [SaveBlock1](../../.local/engine/include/global.h)
+- **One-time migration.** On first load of an older supported Meridian save, before choosing the ordinary or pending Continue destination, clear only the exact reclaim list's native bits at `0x500 + id`. Migrate the full approved allocation once so later waves cannot wipe victories from earlier builds. Reset the old invitation bytes, split step counter and active flag, then set the migration stamp. Initialize new games with the stamp and clean invitation state. Keep original trainer defeats, badge and story flags, items, party, storage, money and pending warp untouched. Use Save and Continue to persist migration. Later reloads discard only transient invitations and restore affected trainer facings while preserving charge and permanent rematch wins. Don't clear broad native flag ranges or rewrite sectors offline. The read-only audit found zero candidate bits set in 13 representative Phase 3/4, Bank 2, campaign and G0 saves. Nine of those saves held the old saturated Match Call counter of 255. Deliberately seed a retired bit and stale invites in a disposable fixture to verify cleanup. Imported stock Emerald saves and cross-version save states are outside Meridian's native-save contract.

## Rewards and pacing

One sweep below means **one win per eligible trainer at that tier** after winning their first fights. It models ordinary trainer payouts at the original class rates, without prize multipliers. For EXP, keep each current species line and team size, promote straightforward level evolutions, then apply the pin's Gen 9 level scaling. The active starter receives every KO at its current level, starting at the listed complete-path reference. The Share column shows a separate scenario with the starter sitting out every KO and receiving passive EXP. These are model estimates before movesets are authored. They assume all invitations are obtained over however many charges are needed. [EXP and payout audit](../../.local/qa/sol-rematch-zoning/audit.log)

| Sweep | Wins / foes | Pokédollars | Starter EXP and resulting level, active | Starter EXP and resulting level, passive with Share |
| --- | ---: | ---: | ---: | ---: |
| Dock, before Halda | 37 / 65 | 31,868 | 22,695, Lv. 33 → 39 | 11,887, Lv. 33 → 36 |
| Glacier, before Surf | 73 / 151 | 107,532 | 120,557, Lv. 49 → 61 | 64,542, Lv. 49 → 56 |
| Glacier, through the League approach | 88 / 179 | 125,464 | 140,505, Lv. 55 → 67 | 74,700, Lv. 55 → 61 |
| Champion | 88 / 179 | 160,080 | 213,794, Lv. 59 → 74 | 114,289, Lv. 59 → 67 |

A full sweep can substantially overlevel a player. The Glacier sweep alone can fund the League kit. A local loop is a better picture of routine use. The five Foghorn battles award **4,216 and about 4,403 EXP at Dock** (Lv. 33 → 34, or Lv. 27 → 29 on the lower reference) and **6,120 and about 6,360 EXP at Glacier** (Lv. 49 stays Lv. 49). Keep payouts at the original class rate, and leave wins optional and repeatable after normal recharge. The fair-player campaign walk takes zero Seeker rematches, so its pacing and starter parity evidence still measures the one-time route. If testing rematch use, log it as an elective run with first clears, rematches and repeat income visible. The League supply allowance remains out of scope. [Fair-player protocol](../phase5/FAIR_PLAYER.md) · [Money economy check](../phase5/GYM_CURVE_PIECE_2.md#money-economy-check)

## Gull's Rest and delivery

The Gull's Rest Rematch Hall (map 131) uses the existing host at **(5,3)** and the exit to Harbor warp slot **1**. After the Hall of Fame, the host offers five-Pokémon singles bouts against Gemma, Isla, Tilda, Orrin, Renn, Halda, Corwin, Petra and the rival, in that order in slots **755–763**. The rival uses shared bout ID **763** with Rowan's trainer data or Marin's alternate data in slot **768**. Gym Leader teams span Lv. 60–69 and the rival team spans Lv. 64–70. Stamp **0x2AB** clears the ten reclaimed bits once on a legacy Continue.

Each bout gives normal battle EXP and prize money. Opponents are available again immediately, and the player can heal at the clinic west of the hall. The host clears the bout's own defeat bit before battle and after a win. Gym and story callbacks, badges, TMs, credits and Vs. Seeker are outside the hall rules. Iona joins in postgame chapter 5. [Hall object and warp](../../game/data/maps/MeridianGullsRestRematchHall/map.json) · [Hall scripts](../../game/data/maps/MeridianGullsRestRematchHall/scripts.pory)

| Slice | Size and review |
| --- | --- |
| Engine proof and Wave 1 | First exercise Olin and Kell at Foghorn as a small prototype covering sight and talk-only trainers. Then ten route scripts, Wrackford's gift, 37 rows, 111 parties and 195 Pokémon slots. Cover the two early cave exceptions. Include migration, a real repeat and a patch-level save-layout check. |
| Wave 2 | Four maps, 28 rows, 56 parties and 132 Pokémon slots. Cover rail/bridge elevations and ordinary route-gate trainers after their first wins. |
| Wave 3 | Seven maps, 23 rows, 46 parties and 96 Pokémon slots. Cover Surf, the three late cave exceptions and the League approach. |
| Hall after G0 sign-off | One existing interior and host, nine parties, about 45–54 Pokémon slots if using five to six per opponent. Review separately from G1's Tower, Factory and Arena. |

**Acceptance.** Close Phase 5 first. Prototype the riskier Seeker behavior on one route before expanding it. Exercise Badge 4 failure, Badge 5 gift and full-pocket retry, Bag and registered use, 99/100 steps, refusals, unfought and off-map trainers, two responders, high IDs, talk with no invitation, loss and retry, expiry, battle completion, and repeat wins at every tier. Walk touched routes and both sides of affected seams with native tile/elevation behavior. Run the Gen 9 team checker and trainer/row/flag reference audit. Verify ordinary and pending Continue, expired invites and repeated Save/Continue with the seeded legacy fixture, an earned pre-Renn checkpoint, a late campaign save and a G0 champion save. Confirm every original gate and item/party record survives. Earn story targets with zero rematches under the existing parity protocol. Claude reviews each changed map before the next slice. Planning evidence here covers source and saved data, with ROM and mGBA acceptance deferred to implementation.

## Approval (Victor, 2026-11-29)

**Approved as proposed.** Build order:
1. **Foghorn prototype**, before G1: the Vs. Seeker from Wrackford's salvager after Renn; the three engine fixes (an explicit Badge 5 check, a Match Call bypass, and full trainer IDs in the invitation field); and the Foghorn trainers' rematch tiers.
2. Then the full rollout of 88 trainers and 213 parties.
3. The Gull's Rest Hall's nine bouts stay with Phase 6.

Neon is out of usage until about 2026-12-02. Sol's own mGBA checks plus Claude's review cover the prototype.

## Rollout review (Claude, 2026-11-29)

**Accepted.** Sol's `9ec1247`, ROM `809afa6c…`, adds 88 trainers on 21 maps with 213 parties. Hall slots 755–763 are reserved.
- **Sol's sampled native checks:** wins on four maps; Pip's tier steps at Badge 8 and after the HoF; Continue; the Wrackford–Wrackyard seam.
- **Migration:** the `0x2A8` stamp passed 15 legacy cases.
- **Static:** the validator passed, and legality shows zero issues across 423 rematch Pokémon.
- **Dialogue:** the 83 new lines read warm and local. Two small edits, text only, in `c012425`.
- **Open:** Sol's evolution-parser correction to the Gen 9 checker was local. It should land in `scripts/qa/` as its own commit.
- **Untested:** whiteouts and retries, the unsampled fights and seams, and a fresh campaign. These are for the Phase 7 full-game pass.

## Sedge Flats rival addition

Victor approved adding the lookout rival to the Vs. Seeker roster on 2026-11-29. The optional rematch row comes after the 88 original trainers and applies after the separate story win. Rowan and Marin share the same invitations, progression checks and win history. The Dock, Glacier and Champion tiers end at Lv. 31, 45 and 58 respectively. The postgame Hall bout remains a separate planned fight.

# Bellmouth hub draft

The approved 60 × 44 General + Slateport layout has Kiln Avenue from Clayturn to the harbor and Harbor Street east to Foghorn Walk. Use the [event inventory](EVENTS.md) for placement, the [cast and dialogue](RESIDENTS.md) for NPC scripts, and the [service drafts](services.pory) for the museum, Name Rater, ferry and marts. [Field-office story draft](../FIELD_OFFICE.md).

## Department store

Both floors use the pinned Gen 9 base item prices and carry the proposed stock from the first visit. The counters serve different jobs. Quay Supply sells the shared items at the same prices and keeps its Fire Stone, Thunder Stone, Linking Cord and Razor Fang stock. Wrackford currently has a clinic, Gym and harbor services and no registered shop. If it gets a counter during the Badge 5–6 build, price shared supplies at the same rates and use a smaller assortment for the dock approach.

| Floor | Stock and price in Pokédollars |
| --- | --- |
| 1F, general supplies | Poké Ball 200, Great Ball 600, Potion 200, Super Potion 700, Antidote 200, Burn Heal 200, Paralyze Heal 200, Repel 400 |
| 2F, harbor and field supplies | Heal Ball 300, Net Ball 1,000, Awakening 200, Ice Heal 200, Full Heal 400, Revive 2,000, Super Repel 700 |

Keep Hyper Potion and Ultra Ball for a later milestone. The approved traveler can already buy essentials at Quay Supply. Bellmouth adds options such as a Net Ball for fishing and a paid Revive for a long trip, which makes it useful as the regional stock-up stop. The outdoor market vendors are talk events. Both purchase menus live in the department store.

## Museum exhibit placement

Set the six plaques around tangible exhibits. Read them from the public aisle in any order. A complete tour progresses from how gauges work to what families did during a storm.

| ID | Exhibit |
| --- | --- |
| GaugeDrum | Brass case or gauge drum beside a strip of paper |
| BridgeReadings | Route 2 map and sample strips |
| WingullRoute | Migration chart with Seabell and the marshes marked |
| EmptySky | Observation notebook with an empty tally column |
| StormBell | Old warning bell and two lengths of rope |
| Homecoming | Harbor ledger and kettle or cup by the window |

The museum researcher offers Exp. Share outside the story path. Claim it once using a new permanent flag whose value will be selected at integration. Bag-full attempts allow a retry. Obtaining it preserves the current sharing setting. Players can still toggle the setting through Options. The gift carries no badge or lead gate.

## Script integration notes

The Name Rater proposal follows the pinned engine's Slateport flow for party choice, Eggs, original trainer checks, and nickname entry. It uses the native nickname callback and omits the Hoenn television segment. Verify cancellation and the return to the room on a disposable save. The ferry is staffed and closed. The draft gives no ticket and starts no travel flow.

The shipping office is Pell's existing public workplace. The Sluice field office is a separate dungeon. Pell can point a visitor to it, but only the vault's carbon copy grants the berth lead. Preserve the existing state on older saves with the lead.

Read the full event list before allocating object slots. The 18 outdoor residents are spread between districts. The engine allows 16 active objects including the player, so check camera loads around Harbor Street, the market and the clinic at integration. For Continue and gate changes, use Claude's upcoming coordinate handoff.

## Interior registration

The nine service and household maps occupy Meridian map numbers 51–59. Bellmouth's original door slots and office slot 5 remain stable. The museum's second entrance appends slot 12 and shares the primary return at slot 4. House D has Della and an apprentice, Renna. The ferry boarding rail and the staff space behind Mae's counter are intentional isolated components.

The museum's one-time gift uses unused permanent flag `0x1E0`. It keeps the existing Exp. Share setting. The store and naming service use the native menus. The ferry has no boarding route in this build.

The 60-map build passed reciprocal warp and progression validation. In mGBA, both museum entrance cells, the other seven public doors, both store stairs, one purchase per floor, six exhibit reads, the Exp. Share claim and full-pocket retry, native nickname entry, and the closed ferry rail were exercised. All route and door tests used controller inputs. The Poké Ball cost 200 and the Heal Ball 300. The gift and its existing toggle state persisted through Save and Continue. The interior resident branches and Name Rater's Egg and traded-Pokémon paths still need in-game reads. ROM SHA-256 `1d178f3a3ac77df2d744687d0bfcf7c441e1cc886c1fcc027b9c5433c8b31c4f`.

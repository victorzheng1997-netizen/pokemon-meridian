# Quality-of-life options

## Field and save behavior

- **Text speed.** New Game starts on Fast. Continue reads the saved Options setting.
- **Item descriptions.** The standard pickup script shows the icon and description the first time a new save obtains an item. It records one bit per item ID. Later pickups show the icon and the usual pickup text. Normal Poké Mart purchases also mark the item as obtained. Pre-feature saves have incomplete history for items that were spent or sold, so their first Continue marks the current item catalog as introduced. Those saves get icons and pickup text for those items.
- **Fishing.** A successful bite hooks automatically. The player can acknowledge the result message at any pace. The existing rods still have base bite rates of 25%, 50%, and 75% in rod order. The encounter tables and bite modifiers are the native Meridian ones.
- **Location banners.** The first crossing between different map sections shows the destination name. Returning over the same seam suppresses the repeat. The engine also suppresses transitions within a shared map section.

The history uses 110 bytes at SaveBlock 3 offset `0x01`, or offsets `0xF81` through `0xFEE` within logical save sector 0. The earlier build used byte `0x00` for the DexNav chain counter and the engine's sector writer zeroed the rest of the reserved space. The ARM layout check and pre-feature save verified that the new bitfield occupies free space. New and migrated saves share the same position and use flag `0x4E8` to distinguish initialized history. The old chain byte stays at offset `0x00`. Keep these offsets stable when enabling additional SaveBlock 3 features.

## Gauntlet Exchange Corner

The vitamin clerk in Gull's Rest offers training prizes. Decline the training list to see the vitamin stock.

| Prize | Cost |
| --- | ---: |
| Any Mint, including Serious Mint | 50 BP |
| Ability Capsule | 50 BP |
| Ability Patch | 200 BP |
| Bottle Cap | 25 BP |
| Gold Bottle Cap | 150 BP |

The first four prices use the in-game Battle Park Exchange in *Brilliant Diamond and Shining Pearl*. Gold Bottle Cap is a Tower reward in *Sword and Shield*. Meridian prices it at six times the single cap so that training one stat still has a lower entry cost. [BDSP Battle Tower and Battle Park stock](https://www.serebii.net/brilliantdiamondshiningpearl/battletower.shtml) · [Sword and Shield Battle Tower rewards](https://www.serebii.net/swordshield/battletower.shtml)

## IV judging and Hyper Training

The existing Lounge 1 judge rates a Pokémon's underlying IVs using Emerald's native judge. He also trains a party Pokémon at level 50 or higher. A Bottle Cap trains one chosen stat and a Gold Bottle Cap trains all eligible stats. The engine applies the effect of a 31 IV to each trained stat while retaining the original IVs for breeding and judging. Perfect or already trained stats are ineligible. Mints and ability items use the Bag and the existing Generation 9 item effects.

Controller evidence and the exact ROM hash are in `.local/qa/sol-p7-qol/REPORT.md`.

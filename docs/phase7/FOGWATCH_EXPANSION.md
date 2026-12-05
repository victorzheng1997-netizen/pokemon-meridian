# Fogwatch Village expansion (run note 9)

Status: done, FB21 installed 2026-12-05. Plan: [FOGWATCH_EXPANSION_PLAN.md](FOGWATCH_EXPANSION_PLAN.md).

## Why

Vic finds Fogwatch really small (run note 9, 12-04). By area it's close to the other new towns: 36×28, against Sleetfold's 40×30 and Windbreak's 32×24. It reads as small because most of it is tree fill and water. Two doors (the shop and a cottage) and three townsfolk sit around one plaza. The fix needs more town, not only more tiles.

## Approaches

1. **Grow it into a real village (chosen by Vic, 12-05).** About 52×38, with a residential terrace to the north and a harbour front to the south, 6 doors and 8–10 townsfolk.
2. Keep 36×28 and fill it. Cheaper and touches no seams, but it would still read as one plaza.
3. Add a second map for a harbour district. Gives the most room, but it needs a new map ID and splits what should be a quick stop.

## Goals

- Fogwatch feels like a working signal-and-fishing village with its own life: keepers' households, fishers and merchants.
- The town has a landmark you can see from the road, and each optional corner has a purpose and a way back.
- It stays a village. Wrackford Port, one screen east, is the big harbour, so Fogwatch gets a modest working waterfront, not a second port.

## Non-goals

- No clinic. Wrackford's clinic is the first door one screen east, and the shop and brief stay as they are (Claude's call).
- No trainers, no change to the Magnet on Foghorn Walk, and no new story beat.

## Anti-goals

- Tree fill padding the map to make it look bigger.
- A copy of Slateport or of Wrackford's piers.

## Layout (Claude composes; final cells set during composition)

```
         ┌──────────────────────────────────────────────────────┐
  north  │ trees   [Keepers' house]   lamp walk   [Home]  trees │  raised terrace,
         │         garden        steps      [Home]            │  steps down
  road ══╡══ [Shop] ═ [Cottage] ══ plaza (canopy + 2 stalls) ═══╞══ road
 (Foghorn│     notice board     well / benches     crates      │ (Wrackford)
   Walk) │ ── sea wall ── [Net loft] ── slipway ── fishing pier ─│
  south  │ ~~~~~~~~ harbour: moored boats, rocks ~~~~~~~~~~~~~~~ │
         └──────────────────────────────────────────────────────┘
```

- **Middle (kept).** The road, the shop, the cottage, the market canopy and the two stalls stay. Warp slots 0 (shop) and 1 (cottage) keep their order.
- **North terrace (new).** The homes go into the tree band at rows 0–3 and open onto the existing back lane at row 4. The signal keepers' house is the landmark. It's tied to the foghorn on Foghorn Walk and stands on a terrace in the new east columns, with a lamp walk in front.
- **Harbour (new).** The basin opens east into the new columns and meets Wrackford's harbour water at the seam. A sea wall, a slipway, a net loft and a short fishing pier sit in the new east and south cells. The existing moored boats stay.
- **Size and the save lock.** About 52×38. The RC1 save lock (`docs/phase7/save_lock.json`) freezes every walkable cell of the current 36×28 map, with its elevation, and both doors at (10,8) and (16,8). So the map grows **only east (x ≥ 36) and south (y ≥ 28)**. Old walkable cells stay walkable at the same height, the basin water stays surfable, and only old tree or blocked cells can turn into buildings. Side connections keep offset 0. The road still meets Foghorn Walk at rows 9–10 and Wrackford at rows 12–14, and the new east columns carry it across. The TM ball at (6,21) and the hidden Pearl at (11,16) stay.

## Doors and interiors

| Door | Interior | New map |
| --- | --- | --- |
| Shop | kept | no |
| Cottage | kept | no |
| Signal keepers' house | native Emerald house room, with logbooks and a lamp bench | yes |
| Home (west) | native small house | yes |
| Home (east) | native small house | yes |
| Net loft | native shed or boathouse room | yes |

New interiors get new map IDs appended at the end of the list. Existing IDs and warp slots don't change. Claude composes all four from native Emerald rooms.

## People and purpose

- 8–10 townsfolk, including the current three: keepers, a fisher on the pier, a net mender, children, and traders at the stalls.
- One keeper explains why the sound signal matters to the coast (from the brief).
- Purpose for the optional corners: one gift from the keepers' house and one or two hidden items on the terrace and the pier. Sol picks items that fill a gap near Badge 5 (checked with `availability.py`).
- Sol drafts the dialogue and Claude edits it for Gen 3 warmth.

## Constraints

- Map and dialogue standards apply, and the map must score 8 or more in every category.
- Both seam directions, the walkability lock and the softlock check.
- Vic's save carries over (RC1 save, standing past Fogwatch).
- The fix build is RELEASE=1.
- No HM obstacles.

## Work split

- **Claude:** the Fogwatch layout and the four interiors, the old→new coordinate table for Sol, the score in `MAP_AUDIT.md`, and the dialogue edit.
- **Sol** (new Business thread): register the four interior maps, warps, connection offsets, objects, signs, scripts, the gift and hidden items, the build, the carry-over check and a native walk.
- **Install:** the next fix build on Vic's Desktop, then a guide rebuild.

## Left to the builder

Exact cell placement, the choice of native metatiles, NPC names and lines, and item choices within the rules above.

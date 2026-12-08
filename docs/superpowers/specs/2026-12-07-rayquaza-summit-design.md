# Cloudbreak Summit: Rayquaza's own map

Vic, 2026-12-07: "i feel like Rayquaza should have its own special map. right now its looking sad." He chose option A, a summit of its own.

## Why

The story builds Rayquaza up for most of the game: the green shape over Hush Trench in the missing hour, Pell's watch record at the Signal Tower, and the sky splitting over Victory Strait. The payoff today is a 4x4 gray stone box in the corner of Headland Ledge, with Rayquaza curled in it. Finding it should feel like the reward for all of that.

## Goals

- A place built for Rayquaza that reads at a glance as "something lives up here": high, open and old.
- A short arrival moment before the battle, so the encounter feels earned.
- A short side trip off the main path. The League climb stays the same length.

## Non-goals

- No new dungeon, puzzle, trainers or wild encounters (that was option B).
- No change to the encounter rules: Lv. 65 before the Hall of Fame, Lv. 70 after, and the same retry and capture rules.

## Anti-goals

- No copy of Emerald's Sky Pillar layout. Native tiles are fine (Vic 12-04: reuse Emerald assets), but the layout is original.
- No field-move blocker on the way up.
- Nothing that could trap the player or break Continue on the summit.

## Approaches considered

- **A. A summit of its own (chosen).** One new map reached from the Headland Ledge terrace. A big moment for little extra length.
- **B. A climb, then the summit.** Two or three floors of ruins first. Rejected because Victory Road already has four parts before the League.
- **C. Rebuild the nook in place.** The cheapest option, but it isn't Rayquaza's own place.

## Design (Claude's calls; Vic approves this doc)

**Name.** CLOUDBREAK SUMMIT. Rayquaza parts the clouds when it arrives.

**The way up.** The gray nook at the top left of Headland Ledge becomes the foot of an old stone stair. A warp at its top leads to the summit, and coming back down returns you to the stair. Rayquaza's object on Headland Ledge stays in the file, permanently hidden, so object IDs and warp slots stay stable. The new warp is appended.

**The summit (sketch, about 24x22).**

```
  ~ ~ sky and cloud banks ~ ~ ~ ~ ~ ~
  ~   .  broken pillars in a ring  .  ~
  ~  |    .  .  .  .  .  .  .     |  ~
  ~  |  .   [ raised stone dais ]  . |  ~
  ~  |  .   [    RAYQUAZA     ]  .  |  ~
  ~  |    .  .  steps up  .  .    |  ~
  ~   .  .  worn stone path  .  .   ~
  ~ ~ ~ ~ ~ ~ ~ [stair down] ~ ~ ~ ~ ~
```

- An old stone platform surrounded by open sky, with a ring of broken pillars and a raised dais in the middle. Rayquaza is coiled on the dais.
- Tiles are native: Sky Pillar stone, pillars and rubble from the Pacifidlog tileset, with Headland Ledge's sky as the border. If the native tiles can't make a cloud bank, I draw a few cloud metatiles in the native palette, the same way as the Icehouse gauges.
- One readable line from the stair to the dais, plus an old stone tablet near the stair. Its line ties back to the watch record ("it rests where the storm breaks") and nudges toward Gull's Rest Heights' Dragon Ascent teacher.

**The arrival moment.**
- On the way up, the weather on the summit is overcast.
- At the foot of the dais steps, a step trigger runs the scene once per visit: the clouds clear (the weather changes to sunny), the screen shakes, Rayquaza cries and rears up, then the battle starts.
- The scene doesn't wait on off-screen objects, so it's safe on Continue (the FB63 lesson).

**After the battle.**
- Fled, lost or knocked out before the Hall of Fame: Rayquaza flies off, the same as today, and the retry rules don't change.
- Caught: the summit stays as a sunny lookout with the tablet.

**Save and IDs.**
- One new map, appended at the end of its group.
- No new flags: it reuses FLAG_MERIDIAN_RAYQUAZA_ARRIVAL_SEEN, _TRIED and _CAUGHT and the hide flag. Only one flag slot is left below the SB3 limit.
- The new map is added to the save lock with Vic's save carried over.

**Music.** The current Headland music, or a quieter native track that fits a legendary lair. Claude picks one in mGBA.

**Who does what.** Claude composes the layout and writes the text. Claude also wires the map, warps and scene in Sol's files, then tells Sol, the way FB60–FB64 were done. Neon blind-checks the new map only if Vic okays the job.

## Checks before install

- Validator, save lock, smoke and trainer legality.
- Walk in mGBA both ways (ledge to summit and back).
- Continue on the summit before and after the scene, and on Headland Ledge.
- The scene plays through to the battle, and run and catch both resolve correctly. Battles use memory writes, not hand-play.
- A score in MAP_AUDIT of 8 or higher in every category, aiming for 9.
- The guide shows the new location and moves Rayquaza's encounter there.

## Left to the builder

The exact tiles and pillar placement, the tablet text, the warp coordinates, and the trigger position.

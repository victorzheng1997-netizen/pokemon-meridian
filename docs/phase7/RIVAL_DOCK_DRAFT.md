# Rival battle at the Dry Dock (draft, 2026-12-07)

Status: BUILT in FB56 (Vic approved 12-07). Trainer IDs `TRAINER_MERIDIAN_FINN_DRYDOCK` (Rowan) and `TRAINER_MERIDIAN_MARIN_DRYDOCK` (Marin, picked by player gender like the other rival fights), with one new defeat flag `FLAG_MERIDIAN_DRYDOCK_RIVAL_DEFEATED` (0x9BF, Meridian bank). Team as drafted. Vic is past this point, so only later playthroughs (and the friend's copy) see it. The text below is the original draft.

## Why

The story has four rival battles: Seabell Town (Lv. 5), Sedge Flats (21), Crown Landing (58) and the League Gate (64). Between Lv. 21 and Lv. 58 the rival never battles you, for most of the game. Emerald has the rival at Routes 103, 110 and 119 and in Lilycove, plus Wally, so the rival stays in view as a measuring stick. The Vs. Seeker rematch tiers at the Sedge Flats lookout (Dock 30-34, Glacier 44-48, Champion 57-61) are optional and most players won't find them.

## Where

**Dry Dock, Wrackford Port, after the Salvage Barge and before Renn (Badge 5).** The rival is already standing there in the story. Today you read the canister on the barge, come back, and the rival compares logs with you, then the Gym opens. The battle slots in at that moment.

- Before: Barge Hold boss Breck, Lv. 30.
- After: Renn, 30/30/32/34.
- The rival's ace goes one under Renn's: Lv. 33.

## Team (draft)

The same line as Sedge Flats, grown up. All four are already the rival's species, and the rematch tier "Dock" uses the same Pokémon at 30-34, so the two stay consistent.

| Pokémon | Level | Item | Moves (draft) |
|---|---|---|---|
| Pelipper | 31 | | Water Pulse, Air Slash, Protect, Roost |
| Staravia (Intimidate) | 31 | | Wing Attack, Quick Attack, Roost |
| Gardevoir | 32 | | Psybeam, Draining Kiss, Hypnosis, Disarming Voice |
| Lycanroc | 33 | Sitrus Berry | Accelerock, Rock Slide, Bite, Howl |

Moves follow the rematch tier's sets; the Gen 9 legality check runs before wiring. Vic owns the levels.

## Script (draft v2, after Vic's "reads bad")

Rowan's voice elsewhere: upbeat, a bit jittery, talks to the dog, and battles to shake off nerves ("Battle me? That always helps." at Crown Landing; "Ha! There go the shakes." after it). The draft now matches that.

Story fix: the rival's Rockruff evolves while you're on the barge. The first Dry Dock talk ("Rockruff carried one") happens before the barge, so it stays. After Renn, the two Wrackford lines that say Rockruff become Lycanroc.

- **Before the battle** (replaces the current "same blank" line):
  "{RIVAL}: The canister's missing the exact same hour as my tide logs!\pAnd I wrote that they'd moved on. Ugh, my head's spinning.\pOh! Look who evolved while you were down there!\pLycanroc's raring to go. Battle me, {PLAYER}? It'll clear my head."
  (v3, Vic 12-07: "same blank" was unclear. The live Dry Dock line now says the same thing in plain words, note 45.)
- **When you win:**
  "Ha! Head's clear. Lycanroc, did you see that?"
- **After the battle:** the existing lines continue ("I'll leave a copy for RENN...", then the directions to the Gym).
- **Wrackford, after Renn:** "Rockruff saw you come out and nearly pulled my arm off!" and "Rockruff wants to see something fly that isn't a Wingull." say Lycanroc instead.
- **If you lose:** you white out as usual; the rival is still at the dock, and talking again starts the battle line.

## Save and build notes

- One new trainer, `TRAINER_MERIDIAN_FINN_DOCK`, appended after the last trainer so no existing trainer ID or trainer flag moves (save lock rule).
- No new flags or vars: the battle sits between two flags that already exist.
- Checks: validator, save lock (one appended trainer), check-text, smoke, carry-over, a native walk of the scene (talk, win, lose and white out, talk again), and the guide rebuild (boss list and level curve gain an entry).

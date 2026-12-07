# Rival battle at the Dry Dock (draft, 2026-12-07)

Status: draft only. Vic asked on 12-07 about a mid-game rival battle; nothing is built or wired. Vic is past this point, so only later playthroughs (and the friend's copy) would see it.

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

## Script (draft)

The battle goes inside the existing rival scene, after the "same blank, same hour" line and before the logs are written, so the flags stay exactly as they are (`FLAG_MERIDIAN_BARGE_DEVICE_READ` in, `FLAG_MERIDIAN_DOCK_LOGS` out).

- **Before the battle:** "{RIVAL}: Same blank. Same hour. I wrote they'd moved on. I was so sure.\pI need to shake this off before RENN's crew sees my face. Battle me? Lycanroc's been pacing the pier all morning."
- **If the rival loses:** "Ha. You read the canister first and you beat me first. Some day I'll get one of those."
- **After the battle:** the existing lines continue ("I'll leave a copy for RENN...", then the directions to the Gym).
- **If you lose:** you white out as usual; the rival is still at the dock, and the scene starts over from the battle.

No em or en dashes, short lines, Gen 3 voice.

## Save and build notes

- One new trainer, `TRAINER_MERIDIAN_FINN_DOCK`, appended after the last trainer so no existing trainer ID or trainer flag moves (save lock rule).
- No new flags or vars: the battle sits between two flags that already exist.
- Checks: validator, save lock (one appended trainer), check-text, smoke, carry-over, a native walk of the scene (talk, win, lose and white out, talk again), and the guide rebuild (boss list and level curve gain an entry).

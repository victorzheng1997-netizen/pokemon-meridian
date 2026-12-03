# Meridian text checker

Run from the project root against a prepared engine. The checker reads the engine and runs Poryscript with the build's command and font configs. It writes the report without building a ROM or changing the engine.

```sh
.local/venv/bin/python3 scripts/qa/check-text.py \
  --engine .local/engine \
  --report .local/qa/text-check.md --all
```

`--engine` defaults to `.local/engine`. Omit `--all` for the top 12 groups and locations per advisory category, or pass `--top N`. The Markdown report always lists the full text inventory and each hard error. Exit status 0 means the audit found no hard errors. Status 1 means it found overflow, broken controls or a placeholder. Status 2 means setup or extraction failed. If the engine's integration snapshot differs from the current patch, the report identifies the mismatch. Prepare a current engine before using its patched-text findings.

## Coverage

- Poryscript source, including raw strings and `format()`. The checker reads the compiled text and its original source-line markers.
- Applied patch text in assembly, encoded C strings, trainer names and region-map labels. The checker compares the prepared engine with its pinned Git base to find changed lines.
- Inherited events and text used from the Meridian map scripts, the 36 native Gauntlet rooms, and selected shared UI and data tables. The map walk follows scripted warps, doors and map connections within the inventory used by the leftover sweep. The script walk follows labels and includes the shared Battle Pike branches. [Leftover sweep](EMERALD_LEFTOVER_SWEEP.md)
- Placeholders, missing or malformed controls, hidden rows, clipping, and text advisories. Spellchecking combines [the glossary](../../scripts/qa/text_words.txt), names from the prepared engine's species, move, item, ability and trainer data, and macOS `/usr/share/dict/words` when present. Capitalization findings include observed variants and counts. The report also flags repeated words, abnormal spaces, unmatched quotes and field pages without closing punctuation.

## Width model

The checker reads the character encoding from `charmap.txt` and the Latin glyph advances from `src/fonts.c`. Poryscript performs the same wrapping as the ROM build. The checker then measures the bytes those strings represent. A `{FONT_…}` control changes the active Latin glyph table. Spacing controls such as `{CLEAR_TO …}` adjust the cursor.

| Consumer | Measured width | Rows |
| --- | ---: | ---: |
| Field dialogue, signs and the text of Yes/No questions | 216 px, or 208 px where the page or scroll arrow takes 8 px | 2 visible |
| Yes/No choices | 32 px after the cursor inset | 2 |
| Single-column script multichoice labels, including explicit dynamic lists without a callback | Up to 216 px after the cursor inset | 1 per label |

`\n` moves to the next row. Once the two rows are full, `\l` scrolls the window one row at a time. `\p` clears the box after the player advances. A third visible row from `\n`, a scroll before the second row, or a row control with no following text can indicate a broken sequence. A final `\p` is a valid wait before closing a native box.

The checker measures `{PLAYER}` and `{RIVAL}` with seven copies of the widest Latin letter in the active font. Generic `{STR_VAR_1}` to `{STR_VAR_3}` use a 20-letter stress case, the pinned engine's item-name length. Change it with `--str-var-chars N`. These buffers can hold longer scripted text. A line that exceeds the box only in this stress case is a **Variable width** advisory. Verify what the call site actually writes before rewrapping it.

The reachability inventory is static. It can include alternatives behind inactive flags and lacks complete coverage of C or script-generated text. Width coverage is limited to resolved field consumers, Yes/No choices and supported multichoice labels. Battle HUD text, bespoke menu and Pokédex windows, grid and callback-driven menus, Braille, non-Latin layout, and text embedded in graphics need separate checks. Engine text in those contexts can still appear in the inventory for spelling and consistency.

## First run and fixes

The first run used `c7035179`. Each run inventoried 4,028 text records and finished in under three seconds on the project Mac. [First-run report](../../.local/qa/sol-text-checker/baseline-audit.md) · [Report after fixes](../../.local/qa/sol-text-checker/final-audit.md)

| Finding | First run | After fixes |
| --- | ---: | ---: |
| Overflow | 1 | 0 |
| Broken controls | 4 | 0 |
| Placeholders | 0 | 0 |
| Unknown words | 267 | 262 |
| Capitalization | 102 | 102 |
| Spacing | 19 | 19 |
| Doubled words | 1 | 1 |
| Quotes | 0 | 0 |
| Page punctuation | 82 | 82 |
| Variable width | 36 | 36 |
| **Hard errors** | **5** | **0** |
| **Advisories** | **507** | **502** |

- Rewrapped the Exchange Corner training-gear prompt.
- Changed the third-row newline on the Pit Ponds lodge sign to a page break. Restored the missing backslash in Dane, Mira and Marris's Hush Trench introductions. [Pit Ponds script](../../game/data/maps/MeridianClayRidgesPitPonds/scripts.pory#L16) · [Hush Trench script](../../game/data/maps/MeridianHushTrench/scripts.pory#L76)
- Fixed both occurrences of “inelegible” in the native Gauntlet eligibility fragments. The corrected spellings were verified in the built ROM at their respective symbols.

## Native evidence

| Case | mGBA observation |
| --- | --- |
| Exchange Corner clerk, baseline, player at (9, 6) | The 257 px line overran the 216 px text window and left the page arrow over the clipped result. [Baseline frame](../../.local/qa/sol-text-checker/baseline-overflow.png) |
| Foghorn Walk’s West Overlook sign, baseline, player at (11, 13) | The 207 px second line and its scroll arrow fit. [Fit frame](../../.local/qa/sol-text-checker/baseline-fits.png) |
| Rewrapped Exchange Corner prompt | The line and the page arrow fit within the box. [Fixed frame](../../.local/qa/sol-text-checker/final-exchange.png) |
| Pit Ponds lodge sign, after entering through the reserve gate | The eastward direction appears on its own page. [Fixed frame](../../.local/qa/sol-text-checker/final-lodge-last.png) |
| Hush Trench trainer introductions | All three resume correctly on the next page. [Dane](../../.local/qa/sol-text-checker/final-dane.png) · [Mira](../../.local/qa/sol-text-checker/final-mira.png) · [Marris](../../.local/qa/sol-text-checker/final-marris.png) |

The text-only private ROM passed the boot, starter, battle, Save/Continue, pending-warp Continue, content-validator and save-ID smoke checks. [Smoke log](../../.local/qa/sol-text-checker/smoke-final.log) · [Interaction log](../../.local/qa/sol-text-checker/final-mgba.log)

- Baseline ROM SHA-256 `72eda75abe25b659b45bf3f15e2ff33f23f484f1cf8aefcbdecdb4ac7bd459b9`
- Fixed ROM SHA-256 `644171eaf47f9bd941c19fa99d3b69107a41e3fec981fdc0c43e3aa68ff22a82`

## For Claude’s dialogue read

Both geometry findings accepted mechanical fixes. The 36 variable-width advisories need call-site values before any line can be judged too long. The report lists the 102 capitalization rulings with exact locations.

| Expected spelling | Other variants | Occurrences to review |
| --- | --- | ---: |
| POKéMON | Pokémon | 87 |
| DRY DOCK | dry dock | 2 |
| POKéDEX | Pokédex | 2 |
| ARDEN, RENN | Arden, Renn | 1 each |
| COLDRUN PASS, COPPERLINE, FOGHORN WALK, HUSH TRENCH, KILN ROAD, OLD QUARRY ROAD, SEABELL, SEDGE FLATS | Title-case spellings | 1 each |
| SURVEY LOG | Survey Log | 1 |

The spelling group includes inherited names, interjections and regional dialogue. Sign, directory and UI headings can account for punctuation advisories. Review the occurrences in context during piece 23. [Full findings](../../.local/qa/sol-text-checker/final-audit.md#capitalization)

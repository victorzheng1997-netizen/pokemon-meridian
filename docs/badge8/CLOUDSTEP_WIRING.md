# Cloudstep Path, lengthened east: layout and wiring

Claude composed and wired the extension on 2026-11-24 while Sol was out of budget, for Sol's audit. The IDs are in [ZONING.md](ZONING.md#id-reservations). The layout is built by `.local/qa/claude-badge8/cloudstep.py` from the validated map at `86d3baf`.

## Layout

- **Size:** 42 × 25 → 84 × 25, General + Sootopolis (unchanged). The border is unchanged.
- **Columns 0–41** keep every word, except the old east exit (x 36–41, rows 8–16), which is re-edged as ordinary trail. Every cell there that was walkable stays walkable, so an old save on the old exit resumes in place.
- **East sign:** moved from (35, 16) to (80, 13), read from (80, 14). The old cell becomes ground. The text doesn't change.
- **The new half (x 42–83):**
  - The main trail runs straight east on rows 14–15. At x 62–63 it climbs the white stone stairs at row 12 onto the snow line.
  - **Meadow:** an optional loop at x 46–59, rows 8–13, with a tall-grass pocket at (50–57, 9–12). The old north exit at rows 8–9 becomes its side trail, so both ends return to the main trail.
  - **Snowfield:** x 61–80, rows 5–11. Its upper tier at rows 0–4 is copied from this map's own west tier. Four native snow blocks turn the crossing into a switchback: 4 × 2 at (65, 9) and (70, 10), and 2 × 2 at (71, 6) and (61, 7). The (61, 7) block shelters Yara's turnout.
  - **The cairn:** the native crag spike `0x2D8` at (79, 5) on the north-east lookout. The first build used `0x2DC`, which draws as flat snow on its own (Neon, `cs3`).
  - **The exit:** stairs down at (78–79, 12) lead to the exit lane at x 78–83, rows 14–15. Trees fill x 64–77 below the snow cliff, so the meadow can't bypass the snow line.

## Seam

| Side | Before | After |
| --- | ---: | ---: |
| Cloudstep `right` → Coldrun | −10 | −4 |
| Coldrun `left` → Cloudstep | +10 | +4 |

Cloudstep's lane at rows 14–15 meets Coldrun's west road at rows 18–19, the same Coldrun cells as before. Coldrun's coordinates don't change. The tree pairs line up across the seam in both directions.

## Events

| Event | Where | Notes |
| --- | --- | --- |
| SIV (966, Expert, **required**) | (61, 11), facing right, sight 2 | Her sight covers (62–63, 11), the only cells off the snow-line stairs. The validator checks that every path to Coldrun passes it. |
| YARA (967, Pkmn Breeder, optional) | (61, 6), facing right, sight 3 | The sheltered turnout in the north-west corner |
| TORIN (968, Hiker, optional) | (48, 11), facing right, sight 2 | The meadow |
| MAEVE (969, Pkmn Ranger F, optional) | (67, 6), facing down, sight 2 | North of the first snow block |
| LEIF (970, Pkmn Ranger M, optional) | (76, 6), facing left, sight 3 | On the way to the cairn |
| SONJA (971, Cooltrainer F, optional) | (80, 7), facing left, sight 2 | The lookout |
| Cairn sign | (79, 5) | Read from (79, 6) |
| Cairn item: Never-Melt Ice, `0x27C` | (80, 5) | `finditem`, picked up from (80, 6) |
| Hidden Hyper Potion, `0x27D` | (57, 9) | In the meadow grass |

- **Teams:** Siv and Yara come from Sol's [late-Gym parties](../pilot/late-gyms/parties.party), with classes added by Claude. The other four are Neon's drafts, unchanged (`.local/qa/neon-badge8-teams/`). Legality: `0 problem(s)`.
- **Sprites:** Siv uses `EXPERT_F` and Yara uses `WOMAN_2`, the native Breeder F sprite (Mt. Pyre's GABRIELLE). The Rangers use the native `PICNICKER` and `CAMPER`, and Sonja uses `WOMAN_5`.

## Engine patch (appended hunks)

- `layouts.json`: Cloudstep's width becomes 84.
- `flags.h`: `0x27C` and `0x27D`.
- `opponents.h`: trainers 966–971. `TRAINERS_COUNT_EMERALD` becomes 972.
- `trainers.party`: the six teams.

## Validator (`scripts/validate-content.py`, Sol's file, edited under the 2026-11-24 arrangement)

- Siv's sight must cover every path past the snow line to Coldrun after the survey.
- The cairn sign, the cairn item and the moved east sign must be reachable after the survey.
- Result: pass, 95 maps, with no new advisories.

## Sol's audit

- **Items:** Never-Melt Ice and the Hyper Potion are placeholders.
- **Wild:** the meadow grass shares Cloudstep's existing table. A separate snow table, which the zoning asked for, isn't possible on the same map: the engine gives each map one land table, and the snowfield has no grass. Sol can decide whether the snowfield gets encounter tiles or the table stays as it is.
- **AI:** Siv uses Check Bad Move.
- **Balance:** Neon flagged that SONJA's Staraptor has no Close Combat.

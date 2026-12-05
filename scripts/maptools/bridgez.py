"""Deck layering fix for the General 1AA-1BC deck family (bridges and piers).

The cap and rail pieces (1AA/1AB/1AC) draw their top layer over the head of a z3 sprite standing
on the walkable cell directly below them (Victor's Reedwater report, 2026-11-20; reproduced on
Tidetop and Reedcross). A z4 sprite draws above that layer (Copperline's deck, Mossdeep's 41AB).
Minimal rule, so pier tips stay z3 for fishing (casting needs ELEVATION_DEFAULT):
- each walkable cap cell, and each walkable cell directly below a cap or rail piece, becomes
  elevation 4 (a walkable cap also covers its own occupant: Claude's walk on 2f3b7c42, 2026-11-20);
- each walkable z3 cell beside one of those becomes elevation 0 (a transition, as Copperline's
  landings), so the player steps z3 -> z0 -> z4 and back.
Blocked rails and caps keep their words. Returns the changed cells."""
CAPS = {0x1AA, 0x1AB, 0x1AC}
SIDES = {0x1B2, 0x1B4}   # blocked pier/lookout sides: a cell below one is treated like a cell below a cap

def fix(words, w, h):
    walk = lambda v: (v >> 10) & 3 == 0
    changed, high = [], []
    for y in range(0, h):
        for x in range(w):
            i = y * w + x
            above = words[i - w] if y > 0 else 0
            under_cap = y > 0 and ((above & 0x3FF) in CAPS or ((above & 0x3FF) in SIDES and not walk(above)))
            is_cap = (words[i] & 0x3FF) in CAPS
            if (under_cap or is_cap) and walk(words[i]) and (words[i] >> 12) in (0, 3):
                high.append((x, y))
    for x, y in high:
        i = y * w + x; v = (words[i] & 0x0FFF) | 0x4000; changed.append((x, y, words[i], v)); words[i] = v
    hs = set(high)
    for x, y in high:
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if not (0 <= nx < w and 0 <= ny < h) or (nx, ny) in hs: continue
            i = ny * w + nx; v = words[i]
            if walk(v) and (v >> 12) == 3:
                nv = v & 0x0FFF; changed.append((nx, ny, v, nv)); words[i] = nv
    return changed

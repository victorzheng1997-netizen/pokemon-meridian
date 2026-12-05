"""Fallarbor terrace stamps (General + Fallarbor), grammar read from Route 114:
top dirt 279; lips 31E (south), 314 (west), 2FD (east), corners 31D (SW) / 31F (SE);
side faces 272 (west of a plateau) / 270 (east); south face 269 x2 rows, corners 26A/27A (SW) and 278 (SE);
base lip 271 below a face where dirt continues."""
DIRT, LS, LW, LE, CSW, CSE = 0x279, 0x31E, 0x314, 0x2FD, 0x31D, 0x31F
FW, FE, F = 0x272, 0x270, 0x269
def plateau(put, x0, y0, x1, y1, w=True, e=True, south=True, base=True, fill=True):
    """Plateau top x0..x1, y0..y1. Faces drawn outside it. put(x, y, tile) ignores off-map."""
    if fill:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): put(x, y, DIRT)
    for y in range(y0, y1 + 1):
        if w: put(x0, y, LW); put(x0 - 1, y, FW)
        if e: put(x1, y, LE); put(x1 + 1, y, FE)
    if south:
        for x in range(x0, x1 + 1): put(x, y1, LS)
        if w: put(x0, y1, CSW)
        if e: put(x1, y1, CSE)
        xa, xb = x0 - (1 if w else 0), x1 + (1 if e else 0)
        for x in range(xa, xb + 1): put(x, y1 + 1, F); put(x, y1 + 2, F)
        if w: put(x0 - 1, y1 + 1, 0x26A); put(x0 - 1, y1 + 2, 0x27A)
        if e: put(x1 + 1, y1 + 1, 0x278); put(x1 + 1, y1 + 2, 0x278)
        if base:
            for x in range(xa, xb + 1): put(x, y1 + 3, 0x271)

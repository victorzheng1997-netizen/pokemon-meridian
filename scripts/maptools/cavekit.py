"""Cave (General + Cave) edge autotiler in Tidepool Cave's vocabulary (validated against it):
side walls 0x210 (floor to the east) / 0x212 (floor to the west) take priority; a 2-row rock face
0x219 above floor whose upper row steps in one cell at each end (ends 0x210 / 0x212); the side wall
continues beside the face's lower row; south lip 0x209 with corners 0x208 / 0x20A; void 0x023."""
FLOOR, VOID = 0x211, 0x023
def tile_mask(F, W, H):
    f = lambda x, y: 0 <= x < W and 0 <= y < H and F[y][x]
    face1 = {(x, y) for y in range(H) for x in range(W) if not f(x, y) and f(x, y + 1) and not f(x + 1, y) and not f(x - 1, y)}
    out = [[None] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if f(x, y): out[y][x] = FLOOR
            elif f(x + 1, y): out[y][x] = 0x210
            elif f(x - 1, y): out[y][x] = 0x212
            elif (x, y) in face1: out[y][x] = 0x219
            elif (x + 1, y) in face1: out[y][x] = 0x210
            elif (x - 1, y) in face1: out[y][x] = 0x212
            elif (x, y + 1) in face1:
                out[y][x] = 0x210 if (x - 1, y + 1) not in face1 else 0x212 if (x + 1, y + 1) not in face1 else 0x219
            elif f(x, y - 1): out[y][x] = 0x209
            elif f(x + 1, y - 1): out[y][x] = 0x208
            elif f(x - 1, y - 1): out[y][x] = 0x20A
            else: out[y][x] = VOID
    return out

"""Elevation-aware flood fill (Emerald rules: z0 matches anything; a mismatch between two nonzero
elevations blocks). Water (z1) cells are skipped (no Surf in these checks)."""
from collections import deque
def reach(words, w, h, start):
    walk = lambda x, y: 0 <= x < w and 0 <= y < h and (words[y*w+x] >> 10) & 3 == 0 and (words[y*w+x] >> 12) != 1
    z = lambda x, y: words[y*w+x] >> 12
    s = (start[0], start[1], z(*start)); seen = {s}; q = deque([s]); cells = {start}
    while q:
        x, y, c = q.popleft()
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if not walk(nx, ny): continue
            t = z(nx, ny)
            if c and t and c != t and t != 15: continue
            st = (nx, ny, t if t != 15 else c)
            if st not in seen: seen.add(st); q.append(st); cells.add((nx, ny))
    allw = {(x, y) for y in range(h) for x in range(w) if walk(x, y)}
    return cells, allw

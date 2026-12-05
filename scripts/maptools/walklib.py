"""Copperhold City and Gym: real D-pad walk on a disposable Summit Badge + survey save."""
from pathlib import Path
from runpy import run_path
from struct import unpack_from
import subprocess, struct, sys
cm = run_path('scripts/qa/capture-maps.py')
work = Path('.local/qa/maptools'); work.mkdir(parents=True, exist_ok=True); version = sys.argv[1]
rom_p, elf_p = work / version / 'pokeemerald.gba', work / version / 'pokeemerald.elf'
NM = '.local/tools/arm-gnu-toolchain-14.2.rel1-darwin-arm64-arm-none-eabi/bin/arm-none-eabi-nm'
sym = {c[2]: int(c[0], 16) for l in subprocess.check_output([NM, elf_p], text=True).splitlines() if len(c := l.split()) == 3}
rom = rom_p.read_bytes(); lay = sym['sSaveSlotLayout'] - 0x08000000
sizes = [unpack_from('<HH', rom, lay + 4 * i)[1] for i in range(5)]
KEY = {'a': 1, 'right': 0x10, 'left': 0x20, 'up': 0x40, 'down': 0x80}
D = {'right': (1, 0), 'left': (-1, 0), 'up': (0, -1), 'down': (0, 1)}
(work / 'walk').mkdir(exist_ok=True)

def clear_flags(data, flags):
    """Clear native save flags in the newest complete slot and fix its checksums."""
    data = bytearray(data); slots = {}
    for base in range(0, 28 * 0x1000, 0x1000):
        sector, _, sig, counter = struct.unpack_from('<HHII', data, base + 0xFF4)
        if sig == 0x8012025: slots.setdefault(counter, {})[sector] = base
    slot = slots[max(c for c, s in slots.items() if set(s) == set(range(14)))]
    touched = set()
    for flag in flags:
        chunk, offset = divmod(0x1270 + flag // 8, sizes[1])
        data[slot[1 + chunk] + offset] &= ~(1 << (flag % 8)); touched.add(1 + chunk)
    for sector in touched:
        base = slot[sector]; words = struct.unpack_from(f'<{sizes[sector] // 4}I', data, base)
        c = sum(words) & 0xFFFFFFFF; struct.pack_into('<H', data, base + 0xFF6, ((c >> 16) + c) & 0xFFFF)
    return bytes(data)

def start(map_num, pos, src=".local/keep/fixtures/highmoor-survey.sav", clear=()):
    save = work / 'walk' / 'fixture.sav'
    data = cm['fixture'](Path(src).read_bytes(), (75, map_num), pos, sizes, False)
    save.write_bytes(clear_flags(data, clear) if clear else data)
    ctx = cm['emulator'](Path('.local/qa/mgba-capture'), rom_p, save); g = ctx.__enter__(); g.ctx = ctx
    g.command('run 0 200'); g.command('press 1 28 85'); g.command('run 0 115')
    return g

def where(g):
    block = int.from_bytes(g.read(sym['gSaveBlock1Ptr'], 4), 'little')
    t = g.read(sym['gPlayerAvatar'] + 5, 1)[0]
    x, y = struct.unpack('<hh', g.read(sym['gObjectEvents'] + 36 * t + 16, 4))
    return tuple(g.read(block + 4, 2))[1], (x - 7, y - 7)

ENCOUNTERS = []
def overworld(g):
    cb = int.from_bytes(g.read(sym['gMain'] + 4, 4), 'little') & ~1
    return cb in (sym['CB2_Overworld'], sym['CB2_OverworldBasic'])
def flee(g):
    for attempt in range(6):
        g.command('run 0 420')                       # intro and "Go!" text
        for _ in range(3): g.command('run 1 4'); g.command('run 0 60')
        g.command('run 10 4'); g.command('run 0 10'); g.command('run 80 4'); g.command('run 0 10')  # cursor to RUN
        g.command('run 1 4'); g.command('run 0 240')
        for _ in range(4): g.command('run 1 4'); g.command('run 0 50')
        if overworld(g): ENCOUNTERS.append(where(g)[1]); g.command('run 0 40'); return
    raise AssertionError('could not flee the wild battle')
def settle(g):
    g.command('run 0 30')
    if not overworld(g): flee(g); return
    g.command('run 0 70')                            # a battle transition still reports the field callback
    if not overworld(g): flee(g)
def go(g, d, n=1, expect_block=False):
    for _ in range(n):
        settle(g)
        m0, p0 = where(g)
        moved = False
        for _tick in range(24):
            g.command(f'run {KEY[d]:x} 2')
            m1, p1 = where(g)
            if (m1, p1) != (m0, p0): moved = True; break
        g.command('run 0 22')
        m1, p1 = where(g)
        if expect_block:
            assert not moved and (m1, p1) == (m0, p0), f'expected {d} to be blocked at {p0}, now {m1} {p1}'
            return
        if (m1, p1) == (m0, p0) and not moved:
            pass
        if m1 != m0:  # seam crossing
            g.command('run 0 30'); return
        want = (p0[0] + D[d][0], p0[1] + D[d][1])
        if p1 != want: shot(g, 'fail')
        assert p1 == want, f'{d} from {p0}: expected {want}, got {p1} on map {m1} overworld={overworld(g)}'

def shot(g, name): g.capture(work / 'walk' / f'{name}.png')
def door(g, d, home=40):
    m0, p0 = where(g)
    g.command(f'run {KEY[d]:x} 10'); g.command('run 0 160')
    m1, p1 = where(g)
    assert m1 != m0, f'{d} at {p0} did not use a door'
    return m1, p1

def press_a(g, closes=3):
    g.command('run 1 4'); g.command('run 0 90')
    for _ in range(closes + 3):
        g.command('run 2 4'); g.command('run 0 60')
def tile(g, x, y):
    # read the live map grid (VMap) through gBackupMapLayout
    base = sym['gBackupMapLayout']; width = int.from_bytes(g.read(base, 4), 'little')
    ptr = int.from_bytes(g.read(base + 8, 4), 'little')
    v = int.from_bytes(g.read(ptr + 2 * ((y + 7) * width + x + 7), 2), 'little')
    return v & 0x3FF, (v >> 10) & 3
def flag(g, f):
    sb = int.from_bytes(g.read(sym['gSaveBlock1Ptr'], 4), 'little')
    return bool(g.read(sb + 0x1270 + f // 8, 1)[0] >> (f % 8) & 1)
def overworld(g):
    cb = int.from_bytes(g.read(sym['gMain'] + 4, 4), 'little') & ~1
    return cb in (sym['CB2_Overworld'], sym['CB2_OverworldBasic'])
def slide(g, d, ticks=60):
    settle(g); m0, p0 = where(g)
    for _ in range(24):
        g.command(f'run {KEY[d]:x} 2')
        if where(g)[1] != p0: break
    g.command(f'run 0 {ticks}')
    if not overworld(g): flee(g)
    return where(g)[1]
def drawn(g, cell):
    for i in range(16):
        raw = g.read(sym['gObjectEvents'] + 36 * i, 36)
        x, y = struct.unpack('<hh', raw[16:20])
        if raw[0] & 1 and (x - 7, y - 7) == cell: return not (int.from_bytes(raw[0:4], 'little') & 0x4000)

_go_raw = go
def go(g, d, n=1, expect_block=False):
    """go() that survives a wild battle starting mid-step: flee, then finish the step."""
    if expect_block: return _go_raw(g, d, 1, True)
    for _ in range(n):
        m0, p0 = where(g); want = (p0[0] + D[d][0], p0[1] + D[d][1])
        for attempt in range(4):
            try:
                _go_raw(g, d, 1); break
            except AssertionError:
                g.command('run 0 60')
                if not overworld(g): flee(g)
                if where(g) == (m0, want) or where(g)[0] != m0: break
                g.command(f'run {KEY[d]:x} 6'); g.command('run 0 20')
                if where(g) == (m0, want): break
        else:
            raise AssertionError(f'{d} from {p0} failed after retries')

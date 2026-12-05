import sys, json, struct
from pathlib import Path
from collections import Counter, defaultdict
E=(Path(__file__).resolve().parents[2] / '.local/engine')
reg=[l for l in json.loads((E/'data/layouts/layouts.json').read_text())['layouts'] if 'id' in l]
st=defaultdict(Counter); want=[int(a,16) for a in sys.argv[1:]]
for l in reg:
    if l['primary_tileset']!='gTileset_General': continue
    p=E/l['blockdata_filepath']
    if not p.exists(): continue
    b=p.read_bytes()
    if len(b)!=l['width']*l['height']*2: continue
    for v in struct.unpack(f"<{len(b)//2}H",b):
        if v&0x3ff in want: st[v&0x3ff][f'c{(v>>10)&3}e{v>>12}']+=1
for m in want: print(f'{m:03X}', dict(st[m].most_common(4)))

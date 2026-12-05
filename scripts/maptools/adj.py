import sys, json, struct
from pathlib import Path
from collections import Counter, defaultdict
E=(Path(__file__).resolve().parents[2] / '.local/engine')
reg=[l for l in json.loads((E/'data/layouts/layouts.json').read_text())['layouts'] if 'id' in l]
up=defaultdict(Counter); dn=defaultdict(Counter); lf=defaultdict(Counter); rt=defaultdict(Counter); where=defaultdict(list)
want=[int(a,16) for a in sys.argv[2:]]; sec=sys.argv[1]
for l in reg:
    if l['primary_tileset'] not in ('gTileset_General','gTileset_Building') or (sec!='any' and l['secondary_tileset']!=sec): continue
    p=E/l['blockdata_filepath']
    if not p.exists(): continue
    w,h=l["width"],l["height"]
    b=p.read_bytes()
    if len(b)!=w*h*2: continue
    c=[v&0x3ff for v in struct.unpack(f"<{w*h}H",b)]
    for y in range(h):
        for x in range(w):
            m=c[y*w+x]
            if m not in want: continue
            if y>0: up[m][c[(y-1)*w+x]]+=1
            if y<h-1: dn[m][c[(y+1)*w+x]]+=1
            if x>0: lf[m][c[y*w+x-1]]+=1
            if x<w-1: rt[m][c[y*w+x+1]]+=1
            where[m].append(l['name'])
for m in want:
    f=lambda C:' '.join(f'{k:03X}:{v}' for k,v in C.most_common(7))
    print(f'== {m:03X} n={len(where[m])} maps={len(set(where[m]))}')
    print('  up ',f(up[m])); print('  dn ',f(dn[m])); print('  lf ',f(lf[m])); print('  rt ',f(rt[m]))

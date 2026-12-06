"""Prove a layout change keeps walkability: collision, elevation and tile behaviour per cell vs HEAD."""
import json, re, struct, subprocess
from pathlib import Path
E = Path('.local/engine')
hdr=(E/'src/data/tilesets/headers.h').read_text(); mts=(E/'src/data/tilesets/metatiles.h').read_text()
def attr_path(ts):
    body=re.search(r'const struct Tileset %s =\s*\{(.*?)\};'%ts,hdr,re.S).group(1)
    sym=re.search(r'\.metatileAttributes = (\w+)',body).group(1)
    rel=re.search(r'%s\[\] = INCBIN_U16\("([^"]+)"\)'%sym,mts).group(1)
    g=Path('game')/rel
    return g if g.exists() else E/rel
def attrs(ts, rev):
    p=attr_path(ts)
    if rev and str(p).startswith('game'):
        b=subprocess.run(['git','show',f'{rev}:{p}'],capture_output=True).stdout
        if b: return b
    return p.read_bytes()
L={l['name'].removesuffix('_Layout'):l for l in json.load(open(E/'data/layouts/layouts.json'))['layouts'] if 'name' in l}
files=subprocess.run(['git','diff','--name-only','--','game/data/layouts'],capture_output=True,text=True).stdout.split()
bad=0
for f in files:
    l=L[f.split('/')[3]]
    old=subprocess.run(['git','show','HEAD:'+f],capture_output=True).stdout; new=open(f,'rb').read()
    a=struct.unpack('<%dH'%(len(old)//2),old); b=struct.unpack('<%dH'%(len(new)//2),new)
    pa={0:attrs(l['primary_tileset'],'HEAD'),1:attrs(l['secondary_tileset'],'HEAD')}
    pb={0:attrs(l['primary_tileset'],None),1:attrs(l['secondary_tileset'],None)}
    def bh(at,v):
        m=v&0x3FF; s=1 if m>=0x200 else 0; i=m-0x200*s
        return struct.unpack_from('<H',at[s],i*2)[0]&0xFF if i*2<len(at[s]) else -1
    for i,(x,y) in enumerate(zip(a,b)):
        if (x&0xFC00)!=(y&0xFC00) or bh(pa,x)!=bh(pb,y):
            bad+=1
            if bad<=15: print('CHANGED',f.split('/')[3],(i%l['width'],i//l['width']),hex(x),hex(y),bh(pa,x),bh(pb,y))
print(len(files),'layouts; cells with walkability change:',bad)

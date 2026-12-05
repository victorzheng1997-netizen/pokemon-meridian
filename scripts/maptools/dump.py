import sys, json, struct
from pathlib import Path
E=(Path(__file__).resolve().parents[2] / '.local/engine')
G=(Path(__file__).resolve().parents[2] / 'game')
def load(name):
    reg={l['id']:l for l in json.loads((E/'data/layouts/layouts.json').read_text())['layouts'] if 'id' in l}
    for base in (G,E):
        p=base/'data/maps'/name/'map.json'
        if p.exists():
            m=json.loads(p.read_text()); lay=reg[m['layout']]
            src = base if (base/lay['blockdata_filepath']).exists() else E
            data=(src/lay['blockdata_filepath']).read_bytes()
            w,h=lay['width'],lay['height']
            return w,h,list(struct.unpack(f'<{w*h}H',data)),lay
if __name__=='__main__':
    name=sys.argv[1]; w,h,cells,lay=load(name)
    x0,y0,x1,y1 = (list(map(int,sys.argv[2:6])) if len(sys.argv)>5 else (0,0,w,h))
    mode = sys.argv[6] if len(sys.argv)>6 else 'id'
    print(name,w,h,lay['primary_tileset'],lay['secondary_tileset'])
    print('    '+' '.join(f'{x:>3}' for x in range(x0,x1)))
    for y in range(y0,y1):
        row=[]
        for x in range(x0,x1):
            v=cells[y*w+x]; m=v&0x3ff; c=(v>>10)&3; e=v>>12
            row.append(f'{m:03X}' if mode=='id' else f'{c}{e:X}'.rjust(3))
        print(f'{y:>3} '+' '.join(row))

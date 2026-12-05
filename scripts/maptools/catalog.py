import sys, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('rm', ROOT/'scripts/qa/render-maps.py'); rm=importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
eng=ROOT/'.local/engine'
prim, sec, start, end, out = sys.argv[1], sys.argv[2], int(sys.argv[3],16), int(sys.argv[4],16), sys.argv[5]
ids=list(range(start,end))
cols=16; sc=3
img=Image.new('RGB',(cols*16*sc, ((len(ids)+cols-1)//cols)*(16*sc+10)),'#222')
d=ImageDraw.Draw(img)
for i,m in enumerate(ids):
    try: t=rm.metatile(eng,prim,sec,m)
    except Exception: continue
    r,c=divmod(i,cols)
    img.paste(t.convert('RGB').resize((16*sc,16*sc),Image.NEAREST),(c*16*sc,r*(16*sc+10)+10))
    d.text((c*16*sc+1,r*(16*sc+10)),f'{m:03X}',fill='yellow')
img.save(out)

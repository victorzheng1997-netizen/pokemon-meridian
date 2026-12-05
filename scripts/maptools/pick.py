import sys, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('rm', ROOT/'scripts/qa/render-maps.py'); rm=importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
eng=ROOT/'.local/engine'
prim,sec,out=sys.argv[1],sys.argv[2],sys.argv[3]; ids=[int(a,16) for a in sys.argv[4:]]
sc=5; cols=8
img=Image.new('RGB',(cols*(16*sc+6),((len(ids)+cols-1)//cols)*(16*sc+16)),'#c0c')
d=ImageDraw.Draw(img)
for i,m in enumerate(ids):
    r,c=divmod(i,cols); t=rm.metatile(eng,prim,sec,m).convert('RGB').resize((16*sc,16*sc),Image.NEAREST)
    img.paste(t,(c*(16*sc+6),r*(16*sc+16)+14)); d.text((c*(16*sc+6)+2,r*(16*sc+16)+1),f'{m:03X}',fill='white')
img.save(out)

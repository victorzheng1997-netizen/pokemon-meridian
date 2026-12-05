import sys
from PIL import Image, ImageDraw
src,out,x0,y0,x1,y1=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7])
sc=int(sys.argv[7]) if len(sys.argv)>7 else 3
im=Image.open(src).convert('RGB').crop((x0*16,y0*16,x1*16,y1*16))
im=im.resize((im.width*sc,im.height*sc),Image.NEAREST)
pad=18
c=Image.new('RGB',(im.width+pad,im.height+pad),'#111'); c.paste(im,(pad,pad)); d=ImageDraw.Draw(c)
for x in range(x0,x1):
    X=pad+(x-x0)*16*sc; d.line([(X,pad),(X,c.height)],fill=(255,0,0) if x%5==0 else (90,90,90)); d.text((X+2,2),str(x),fill='yellow')
for y in range(y0,y1):
    Y=pad+(y-y0)*16*sc; d.line([(pad,Y),(c.width,Y)],fill=(255,0,0) if y%5==0 else (90,90,90)); d.text((1,Y+2),str(y),fill='yellow')
c.save(out)

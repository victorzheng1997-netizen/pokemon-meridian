import sys
from PIL import Image,ImageDraw
B='.local/qa/tiles/'
m=sys.argv[1];x0,y0,x1,y1=map(int,sys.argv[2:6]);s=int(sys.argv[6]) if len(sys.argv)>6 else 3
src=sys.argv[7] if len(sys.argv)>7 else 'renders'
im=Image.open(B+src+'/'+m+'.png').convert('RGB').crop((x0*16,y0*16,x1*16,y1*16)).resize(((x1-x0)*16*s,(y1-y0)*16*s),Image.NEAREST)
d=ImageDraw.Draw(im)
for x in range(x0,x1):
    d.text(((x-x0)*16*s+2,1),str(x),fill=(255,255,0))
    d.line([((x-x0)*16*s,0),((x-x0)*16*s,im.size[1])],fill=(0,0,0))
for y in range(y0,y1):
    d.text((1,(y-y0)*16*s+2),str(y),fill=(255,255,0))
    d.line([(0,(y-y0)*16*s),(im.size[0],(y-y0)*16*s)],fill=(0,0,0))
im.save(B+'zoom.png')

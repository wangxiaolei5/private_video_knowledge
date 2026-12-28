from PIL import Image,ImageOps,ImageDraw, ImageFont
from pathlib import Path
import sys,math
kind=sys.argv[1]
fl=sorted(Path(kind).glob('[0-9][0-9][0-9].jpg'))
f=ImageFont.truetype("C:/windows/fonts/arial.ttf",15)
w,h,cols=(160,104,7) if kind=='assets' else (106,163,10)
if len(sys.argv)>2: fl=[p for p in fl if int(p.stem)>=int(sys.argv[2])]
out=Image.new('RGB',(w*cols,math.ceil(len(fl)/cols)*h),'#303436')
d=ImageDraw.Draw(out)
for i,p in enumerate(fl):
 a=Image.open(p);a.draft('RGB',(220,160)); a.thumbnail((w-2,h-3))
 x=i%cols*w;y=i//cols*h
 out.paste(a,(x+(w-a.width)//2,y))
 d.rectangle((x,y,x+28,y+15),fill='black');d.text((x,y-1),str(int(p.stem)),font=f,fill='white')
out.save(kind+'.jpg',quality=88)

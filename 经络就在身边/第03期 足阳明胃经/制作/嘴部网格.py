from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
P=Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
src=Image.open(P/"画面"/"面部点位底图.png").convert("RGB")
box=(430,1180,860,1520)
c=src.crop(box).resize(((box[2]-box[0])*2, (box[3]-box[1])*2), Image.LANCZOS)
d=ImageDraw.Draw(c)
f=ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf",22)
for x in range(440,861,20):
    gx=(x-box[0])*2
    d.line([(gx,0),(gx,c.height)],fill=(230,120,120,120) if x%100 else (200,60,60),width=1)
    if x%100==0: d.text((gx+2,4),str(x),font=f,fill=(160,30,30))
for y in range(1200,1521,20):
    gy=(y-box[1])*2
    d.line([(0,gy),(c.width,gy)],fill=(230,120,120) if y%100 else (200,60,60),width=1)
    if y%100==0: d.text((4,gy+1),str(y),font=f,fill=(160,30,30))
c.save(P/"核对"/"_嘴部网格.png")
print(c.size)

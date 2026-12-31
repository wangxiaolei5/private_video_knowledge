from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
P=Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC=P/"画面"
KAI=ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf",40)
FANG=ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf",30)
PAPER=(252,243,218)
def dot(d,x,y,r=9):
    d.ellipse([x-r-5,y-r-5,x+r+5,y+r+5],outline=(214,168,96),width=2)
    d.ellipse([x-r,y-r,x+r,y+r],fill=(240,196,122),outline=(150,96,40),width=2)
    d.ellipse([x-3,y-3,x+3,y+3],fill=(255,248,226))
def dash(d,a,b,color=(206,158,88,195),w=3,seg=14):
    (x1,y1),(x2,y2)=a,b
    n=max(2,int((((x2-x1)**2+(y2-y1)**2)**0.5)/seg))
    for k in range(0,n,2):
        t1,t2=k/n,min(1.0,(k+1)/n)
        d.line([(x1+(x2-x1)*t1,y1+(y2-y1)*t1),(x1+(x2-x1)*t2,y1+(y2-y1)*t2)],fill=color,width=w)
def txt(d,s,x,y,f,c=(150,44,22),anchor="la"):
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        d.text((x+dx,y+dy),s,font=f,fill=PAPER,anchor=anchor)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)

src=Image.open(PIC/"面部点位底图.png").convert("RGBA")
PTS={"承泣":(626,1004),"四白":(626,1048),"巨髎":(626,1184)}
lay=Image.new("RGBA",src.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
for k,(x,y) in PTS.items(): dot(d,x,y,r=8)
dash(d,(626,1004),(626,1048),w=2); dash(d,(626,1048),(626,1184),w=2)
full=Image.alpha_composite(src,lay).convert("RGB")
box=(470,950,740,1250); z=3.0
c=full.crop(box).resize((int((box[2]-box[0])*z),int((box[3]-box[1])*z)),Image.LANCZOS)
cv=Image.new("RGB",(1152,2048),PAPER); ox,oy=(1152-c.width)//2,470
cv.paste(c,(ox,oy)); dd=ImageDraw.Draw(cv)
dd.rectangle([ox,oy,ox+c.width,oy+c.height],outline=(206,158,88),width=3)
off={"承泣":(26,-30),"四白":(26,-26),"巨髎":(26,-26)}
for k,(x,y) in PTS.items():
    nx,ny=ox+(x-box[0])*z, oy+(y-box[1])*z
    dot(dd,nx,ny,r=10); txt(dd,k,nx+off[k][0],ny+off[k][1],KAI)
txt(dd,"承泣·瞳孔直下，眶下缘　四白·其下一寸",86,1560,FANG,(58,92,88))
txt(dd,"巨髎·平鼻翼下缘",86,1616,FANG,(58,92,88))
cv.save(PIC/"面部_承泣四白.png")

# 颈段上移
src=Image.open(PIC/"颈前底图_三穴.png").convert("RGBA")
pts={"人迎":(556,925),"水突":(552,1030),"气舍":(544,1162)}
lay=Image.new("RGBA",src.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
seq=["人迎","水突","气舍"]
for n in seq: dot(d,*pts[n],r=10)
for i in range(2): dash(d,pts[seq[i]],pts[seq[i+1]],w=3)
for n in seq:
    x,y=pts[n]; txt(d,n,x+34,y-22,KAI)
txt(d,"人迎·喉结旁一寸半　水突·其下　气舍·锁骨上",56,1900,FANG,(58,92,88))
Image.alpha_composite(src,lay).convert("RGB").save(PIC/"颈段_三穴.png")

# 拼核对
names=["面部_承泣四白.png","颈段_三穴.png"]
ims=[Image.open(PIC/n).convert("RGB").resize((360,640)) for n in names]
sh=Image.new("RGB",(720,640),(255,255,255))
for i,im in enumerate(ims): sh.paste(im,(i*360,0))
sh.save(P/"核对"/"_拼_终核2.png")
print("ok")

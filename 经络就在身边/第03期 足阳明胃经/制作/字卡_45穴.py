from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
P=Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作\画面")
KAI=ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf",64)
FANG=ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf",30)
PAPER=(252,243,218)
im=Image.new("RGB",(1152,2048),PAPER); d=ImageDraw.Draw(im)
d.rectangle([64,64,1088,1984],outline=(206,158,88),width=2)
def t(s,x,y,f,c=(32,40,38),anchor="ma"):
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        d.text((x+dx,y+dy),s,font=f,fill=PAPER,anchor=anchor)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
t("足阳明胃经　四十五穴",576,700,KAI)
t("面颈八　颈三　胸七　腹十二　下肢十五",576,810,FANG,(58,92,88))
rows=["面颈八：承泣 … 头维","颈三：人迎　水突　气舍","胸七：缺盆 … 乳根",
      "腹十二：不容 … 气冲","下肢十五：髀关 … 厉兑"]
y=1000
for r in rows:
    t(r,576,y,FANG,(32,40,38)); y+=92
t("循行示意图 · 不作取穴与诊疗依据",576,1620,FANG,(120,110,90))
d.rectangle([940,1800,1040,1900],fill=(160,60,40))
t("四十五",990,1830,FANG,(252,243,218))
im.save(P/"字卡_四十五穴.png")
print("ok")

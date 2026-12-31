from PIL import Image
from pathlib import Path
P=Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
names=["体内_属胃络脾.png","字卡_起于鼻之交頞中.png","字卡_有胃气则生.png","字卡_旁开两寸.png","字卡_中脘属任脉.png","字卡_持续不适请就医.png","字卡_四十五穴.png","字卡_下一期脾经.png"]
ims=[Image.open(P/"画面"/n).convert("RGB").resize((300,533)) for n in names]
sheet=Image.new("RGB",(300*4,533*2),(255,255,255))
for i,im in enumerate(ims): sheet.paste(im,((i%4)*300,(i//4)*533))
sheet.save(P/"核对"/"_拼_字卡.png")
print("ok")

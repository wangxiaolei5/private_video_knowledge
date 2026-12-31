from PIL import Image
from pathlib import Path
P=Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
names=["下肢_五穴.png","体内_属胃络脾.png","颈段_三穴.png","足背_四穴.png","面部_口角三点.png"]
ims=[Image.open(P/"画面"/n).convert("RGB").resize((330,586)) for n in names]
sheet=Image.new("RGB",(330*5,586),(255,255,255))
for i,im in enumerate(ims):
    sheet.paste(im,(i*330,0))
sheet.save(P/"核对"/"_拼_修正.png")
print("ok")

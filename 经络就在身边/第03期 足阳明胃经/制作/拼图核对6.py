from PIL import Image
from pathlib import Path
P=Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
names=["面部_耳前额角.png","面部_全段_点位.png","面部_承泣四白.png","胸腹_竖排_点位.png","颈段_三穴.png","小腿_六穴.png"]
ims=[Image.open(P/"画面"/n).convert("RGB").resize((330,586)) for n in names]
sheet=Image.new("RGB",(330*3,586*2),(255,255,255))
for i,im in enumerate(ims): sheet.paste(im,((i%3)*330,(i//3)*586))
sheet.save(P/"核对"/"_拼_面部终核.png")
print("ok")

import 画面 as v
from 画面 import *
v.tm=2.1
sf=sk.Surface(1080,1440);c=sf.getCanvas();v.C=c;c.scale(1.5,1.5)
sky(1);header(True)
txt(360,222,'肩 膀 疼',86,white,'k',bold=1.9)
txt(360,330,'你指的是哪儿？',69,gold,'k',bold=1.4)
line(252,414,468,414,gold,1.4,.84);dot(360,414,5,gold)
for j in range(2):
 x=196+328*j
 medallion(x,623,140,not j,jade)
 txt(x,827,['肩前','肩胛周围'][j],39,white,'k',bold=.85)
txt(360,913,'跟着《灵枢》看懂肩部经络',24,jade,'r')
im=Image.fromarray(sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)).convert('RGB')
im.save('../01 肩疼，你指的是哪儿·封面.jpg',quality=97,subsampling=0)
im.resize((450,600),Image.Resampling.LANCZOS).save('封面预览.jpg',quality=95)

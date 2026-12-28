import 绘卷 as g
from 绘卷 import *
name='序章 人活一口气，补的到底是什么'
def paper(which,w,h,sw):
 global canvas
 canvas=sk.Surface(w,h)
 g.C=canvas.getCanvas();g.C.scale(w/sw,w/sw)
 pic(which,sw/2,h*sw/w/2,sw)
def output(fname):
 im=Image.fromarray(canvas.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)).convert('RGB')
 im.save(D.parent/(fname+'.jpg'),quality=96,subsampling=0);return im
def byline(cx,y,k=1):
 push(cx,y,k)
 seal(-172,0,'序章',21)
 txt(27,0,'经 络 就 在 身 边',37,ink,'k',bold=.75)
 line(-140,36,189,36,coffee,1,.53)
 pop()
paper('D01',1200,1600,900)
rect(0,0,900,564,sk.GradientShader.MakeLinear([(0,0),(0,564)],[color('F7F3E9',.27),color('F7F3E9',.74),color('F7F3E9',0)],[0,.64,1]))
byline(450,81,.96)
txt(443,209,'人活一口气',137,ink,'k',bold=4.1)
txt(460,342,'补的到底是什么？',99,red,'k',bold=2)
a=output(name+'·竖封面')
paper('D02',1920,1080,1280)
for x in [0,1]:
 p=sk.GradientShader.MakeLinear([(0,0),(863,0)],[color('F8F4EB',.78),color('F8F4EB',.7),color('F8F4EB',0)],[0,.53,1])
 rect(0,0,863,720,p,.93 if not x else .51)
byline(249,159,.94)
txt(75,320,'人活一口气',116,ink,'k',1,-1,bold=3.2)
txt(71,438,'补的到底是什么？',80,red,'k',1,-1,bold=2)
b=output(name)
paper('D03',1440,1440,900)
rect(0,0,356,900,sk.GradientShader.MakeLinear([(0,0),(356,0)],[color('F7F3E9',.45),color('F7F3E9',.78),color('F7F3E9',0)],[0,.60,1]))
vert(219,141,'经络就在身边',87,ink)
line(147,103,147,710,coffee,1.6,.6)
vert(95,137,'黄帝内经',38,muted,'f')
seal(96,369,'经络',31)
c=output('经络就在身边·合集')
u=Image.new('RGB',(1176,485),'#fff9eb')
for im,w,h,x,y in [(a,345,460,10,12),(b,400,225,370,12),(c,380,380,785,12)]:u.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
u.save('封面预览.jpg',quality=94)

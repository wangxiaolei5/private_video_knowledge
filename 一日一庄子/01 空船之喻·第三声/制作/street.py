from hills import *
r=random.Random(534)
def street():
 W=5200;im=Image.open(A/'land6.png').resize((W,H))
 canvas=np.asarray(im).copy()
 canvas[:720]=gradient(720,W,[(0,'b2cec3'),(285,'f2ecd9'),(540,'f9e6bc'),(720,'c5c8a0')])
 ell(canvas,1243,477,93,93,'edaa67')
 # canal-side street and whitewashed houses
 ink='253d40'
 for n in range(3):
  v=742+106*n;x=-60
  while x<W+260:
   w=r.randrange(136,246);y=v+r.randint(-85,0)
   a,b=x-w//2,x+w//2
   c=mix('fcecc8','889488',r.random()*.36+.13*(2-n));s=mix(ink,'98aa95',.24*(2-n))
   poly(canvas,[(a,y+10),(a,y+205),(b,y+205),(b,y+10)],c)
   poly(canvas,[(a,y),(x,y-44),(b,y),(b,y+48),(a,y+30)],mix(c,s,.32))
   poly(canvas,[(a-18,y+29),(a-8,y+22),(a+22,y-23),(b-26,y-23),(b+15,y+35),(b-24,y+30),(a+6,y+32)],s)
   ln(canvas,a+15,y-26,b-19,y-26,s,7)
   for i in range(a+27,b-26,9):
    ln(canvas,i,y-18,i+(i-x)*.34,y+25,mix(s,c,.25),2)
   for h in [x-44,x+44]:
    poly(canvas,[(h-19,y+60),(h+21,y+60),(h+21,y+104),(h-19,y+104)],s)
    for j in range(4):ln(canvas,h-13+9*j,y+63,h-13+9*j,y+100,mix(c,s,.6),4)
    ln(canvas,h-24,y+105,h+25,y+105,s,5)
   if n==2 and r.random()<.62:
    xx=x+81;ln(canvas,xx,y+28,xx,y+50,s,4);ell(canvas,xx,y+64,15,20,'b85430');ln(canvas,xx,y+82,xx,y+96,'aa462a',4)
   x+=w
 for x in [70,315,661,1120,1286,1650,2040,2220,2680,3200,3390,3745,4050,4210,4500,4620,4950,5160]:
  y=r.randint(560,752)
  ln(canvas,x,1080,x-13,y,ink,13)
  for i in range(13):
   dx=r.gauss(0,72);dy=r.gauss(0,50)
   ln(canvas,x,y+150,x+dx,y+dy,ink,5)
   for j in range(165):
    xx=x+dx+r.gauss(0,29);yy=y+dy+r.gauss(0,24)
    ell(canvas,xx,yy,r.uniform(4,14),r.uniform(2,8),mix(r.choice(['415844','799254','758450','cec374']),'d5b561',r.random()*.44),r.random()*180)
 poly(canvas,[(0,1042),(W,1042),(W,H),(0,H)],'8a978b')
 for j in range(25):ln(canvas,0,1043+j*2,W,1042+j*2,mix(ink,'dec69e',.7 if j<14 else .18),2)
 for j in range(34):
  x=120+j*149
  poly(canvas,[(x,1123),(x+87,1123),(x+119+27*sin(x/431),1650),(x-1+27*sin(x/431),1650)],'e7ddba')
 for i in range(9600):
  x=r.randrange(W);y=r.randrange(1043,1920)
  ell(canvas,x,y,r.randint(1,15),1,mix(tuple(int(v) for v in canvas[y,x]),ink,.1))
 for x in (108,1610,2640,4030,5155):
  ln(canvas,x,1066,x,435,ink,13)
  ln(canvas,x,436,x+68,436,ink,7)
  ell(canvas,x+66,449,19,18,'eeb15d')
  poly(canvas,[(x+40,449),(x+66,425),(x+93,449)],ink)
  ln(canvas,x,716,x+36,716,ink,5)
  poly(canvas,[(x+2,698),(x+78,698),(x+78,909),(x+2,909)],ink)
  for j in range(3):ell(canvas,x+39,737+j*65,25,25,'d15432' if j==0 else '496060')
 sav(canvas,'lane')
def table():
 import cv2 as cv
 y,x=np.mgrid[:1920,:1320].astype('f')
 rng=np.random.default_rng(475)
 a=np.asarray(Image.open(A/'town.png'))
 b=cv.GaussianBlur(cv.resize(a,(264,384)),(17,17),4)
 im=cv.resize(b,(1320,1920)).astype('f')
 wood=gradient(1920,1320,[(0,'e9c580'),(800,'cb9158'),(1102,'975b3e'),(1920,'47312a')])
 for scale,z in [(8,9),(4,6),(13,3),(2,1)]:
  wood+=cv.resize(rng.normal(size=(1920//scale,10)).astype('f'),(1320,1920),interpolation=cv.INTER_CUBIC)[:,:,None]*z
 wood=np.ascontiguousarray(wood)
 for j in range(4):
  py=770+246*j
  ln(wood,0,py,1320,py-99,'70432b',10)
  ln(wood,0,py+8,1320,py-90,'e2a968',5)
  for v in range(136):
   xx=r.randrange(1320);yy=py+15+r.random()*206-xx*.075
   ln(wood,xx,yy,xx+75,yy-5,'be8250' if j==0 else '805233',1)
 im=np.ascontiguousarray(np.where((y>712-.075*x)[:,:,None],wood,im))
 for xx in range(0,1320,179):ln(im,xx,719-.075*xx,xx,566-.075*xx,ink2,26)
 ln(im,0,566,1320,467,ink2,40);ln(im,0,547,1320,448,'ae7240',9)
 sav(rgb(im),'table')
ink2='473026'
street()


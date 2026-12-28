from pathlib import Path
from math import sin,cos,exp,pi
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import math
import numpy as np,cv2,os,random,sys
D=Path(__file__).resolve().parent;os.chdir(D)
cv2.setNumThreads(1)
A=D/'笔墨';A.mkdir(exist_ok=True)
W=1320;H=1920;S=1020
def C(s):return tuple(bytes.fromhex(s)) if isinstance(s,str) else s
def mix(a,b,t):return tuple(round(x*(1-t)+y*t) for x,y in zip(C(a),C(b)))
def pt(x,y):return round(x),round(y)
def path(im,ps,c,w=1):cv2.polylines(im,[np.int32(ps)],False,C(c),max(1,round(w)),cv2.LINE_AA)
def poly(im,ps,c):cv2.fillPoly(im,[np.int32(ps)],C(c),cv2.LINE_AA)
def ln(im,x,y,x2,y2,c,w=1):cv2.line(im,pt(x,y),pt(x2,y2),C(c),max(1,round(w)),cv2.LINE_AA)
def ell(im,x,y,w,h,c,a=0,d=-1):cv2.ellipse(im,pt(x,y),pt(max(1,w),max(1,h)),a,0,360,C(c),d,cv2.LINE_AA)
def rgb(a):return np.ascontiguousarray(np.clip(a,0,255),dtype='uint8')
def sav(im,n):Image.fromarray(im).save(A/(n+'.png'),compress_level=2)
def tex(w,h,scale,aspect=1):
 a=rng.standard_normal((max(2,round(h/scale)),max(2,round(w/scale*aspect))),dtype='f')
 return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def gradient(h,w,stop):
 strip=np.stack([np.interp(np.arange(h),[j for j,c in stop],[C(c)[k] for j,c in stop]) for k in range(3)],axis=-1)
 return np.broadcast_to(strip[:,None,:],(h,w,3)).astype('f')
def paint(im,src,mask):
 a=np.clip(mask,0,1)[:,:,None]
 im[:]=im*(1-a)+np.array(C(src),'f')*a
# Color, distance haze, mountains, reflection and sun.
pal=[
 ('d5d5bf','f6edd5','f9deb3','aac3b4','447774','173e41','c85332',426,550,100),
 ('abc7be','f6ebd4','f2eada','97b4b2','477677','173d46','ed9a5d',846,470,69),
 ('e6b88e','ffedc9','ffe2b0','ceb08a','436366','1a3a3c','d05830',553,581,125),
 ('dfd8c3','f6eedc','eee7d3','b6c6be','62807e','273e42','be5835',856,363,75),
 ('0b2331','27485c','a5b9b5','496b76','233f50','0a212e','fff6d2',710,386,89),
 ('ede4d1','faf3de','f3e7cb','d5ceab','779083','3b504f','b6432d',966,694,58),
 ('a9c8c6','f5e5bb','fff1d4','86aea3','416765','173f40','fcdd8d',470,424,78),
 ('f3d7ab','ffedc9','f0cda4','c7a585','665e51','292e2d','dc6f3c',672,614,102)]
def bush(im,x,y,f,c,b):
 for k in range(max(1,int(f*6))):
  dx,dy=r.gauss(0,5)*f,r.gauss(0,4)*f
  ell(im,x+dx,y+dy,1+r.random()*4*f,1+r.random()*3*f,mix(c,b,r.random()*.49),r.random()*80)
def pine(im,x,y,h,color,fog):
 w=h*.21
 ln(im,x,y,x+.02*h,y-h,color,h/49)
 for j in range(1,15):
  q=j/16;yy=y-h+h*q;ww=w*q**.71*r.uniform(.5,1.38)
  for side in [-1,1]:
   ex=x+side*ww*r.uniform(.7,1.1)
   ln(im,x,yy+ww*.26,ex,yy,color,max(1,h/63))
   for k in range(8):
    b=r.random()
    ell(im,x+(ex-x)*b,yy+(1-b)*ww*.2+r.uniform(-2,2),r.uniform(.08,.47)*ww,h*r.uniform(.013,.055),mix(color,fog,r.random()*.29),-side*10)
def roof(im,x,y,z,c,hl):
 for sign in [1,-1]:
  pts=[(x,y-17*z),(x+30*z*sign,y-5*z),(x+49*z*sign,y-9*z),(x+38*z*sign,y+1*z),(x,y+6*z)]
  poly(im,pts,c);path(im,pts[:3],hl,1.3*z)
 ln(im,x-31*z,y+6*z,x+31*z,y+6*z,c,3*z)
def tower(im,x,y,z,c,haze):
 for j in range(5):
  s=z*(1-j*.097);v=y-33*j*z
  poly(im,[(x-24*s,v),(x-22*s,v-31*z),(x+22*s,v-31*z),(x+24*s,v)],c)
  for k in [-1,0,1]:ln(im,x+k*11*s,v-6*z,x+k*11*s,v-13*z,haze,4*s)
  roof(im,x,v-25*z,s,c,haze)
 ln(im,x,y-176*z,x,y-205*z,c,z*2);ell(im,x,y-193*z,z*3,z*4,c)
def hut(im,x,y,s,c,warm=False):
 poly(im,[(x-30*s,y),(x-30*s,y-37*s),(x+30*s,y-37*s),(x+30*s,y)],mix(c,'fbefc7',.18 if warm else .61))
 roof(im,x,y-39*s,s,c,'cfb895' if not warm else '647573')
 for j in (-1,1):
  for k in range(3):ln(im,x+(j*16+4*k)*s,y-23*s,x+(j*16+4*k)*s,y-11*s,'f8b557' if warm else c,2.65*s)
 ln(im,x,y,x,y-21*s,c,8*s)
def landscape(k):
 global rng,r
 rng=np.random.default_rng(91+k*359);r=random.Random(569+k)
 sky,cloud,hz,shallow,deep,ink,sun,sx,sy,sr=pal[k];night=k==4
 Y,X=np.mgrid[:S,:W].astype('f')
 im=gradient(S,W,[(0,sky),(575,cloud),(928,hz),(S,shallow)])
 n=tex(W,S,187)*4+tex(W,S,71)*2+tex(W,S,9)*1
 im+=n[:,:,None]
 rr=np.hypot(X-sx,Y-sy)
 paint(im,'fff0bd' if not night else '98c1d3',np.exp(-rr**2/(2*sr)**2)*.36)
 paint(im,sun,(sr-rr+tex(W,S,6)*.72+tex(W,S,1)*.6)*.55)
 cloudband=tex(W,S,33,.17)+.66*tex(W,S,7,.11)+.2*tex(W,S,1.8,.1)
 paint(im,cloud,(.14*cloudband+.33)*np.exp(-((Y-sy-sr*.73)/47)**2))
 # Washes, variegated ink and irregular rock edges
 for j in range(6):
  idx=(k+j)%2
  bank=(X/W if idx else 1-X/W)
  h=[374,349,320,251,147,78][j];amp=[120,150,210,310,428,530][j]
  if k==5:h*=.5;amp*=.56
  if k==3 and j==4:amp*=1.58
  elevation=h+amp*(bank**(2+j*.8))-(1-bank)**2*amp
  if j>=4:elevation-=96
  if j>=3:elevation+=np.maximum(0,1-bank*7)**4*178
  if k==0 and j==4:elevation+=84
  if k==4:elevation*=.74
  floor=S-95+18*j
  n=np.zeros((1,W),'f')
  for scl,weight in [(300,77),(144,40),(57,19),(25,10),(10,5),(4,2.2),(1,.7)]:
   n+=cv2.resize(rng.normal(size=(1,max(2,round(W/scl)))).astype('f'),(W,1),interpolation=cv2.INTER_CUBIC)*weight
  y0=np.minimum(floor+8,floor-elevation+n*(.48+.6*bank))
  ypos=Y-y0
  # Vertical brush marks with runnels, paper and broken gradients
  shade=tex(W,S,120,1.6)*.18+tex(W,S,42,1.4)*.11+tex(W,S,23,3)*.083+tex(W,S,6,2)*.047
  haze=np.maximum(0,1-np.maximum(0,ypos)/(288+50*j))
  dark=[.18,.27,.39,.55,.76,.96][j]*(.56+.48*haze+shade)
  dark*=np.clip((floor-Y+cloudband*16)/(45+36*(5-j)),0,1)
  dark*=np.clip(ypos/(5 if j<3 else 2.1),0,1)
  if k==5:dark*=.71
  paint(im,ink,dark)
  if j>1:
   a=rgb(im);num=[0,0,1800,1500,1650,1700][j]
   for m in range(num):
    xx=r.randrange(0,W);yy=int(y0[0,xx]+r.expovariate(1/46)-1)
    if not 70<yy<floor-42:continue
    size=r.uniform(1,4.2)*(j-1)*.43
    base=tuple(int(b) for b in a[yy,xx])
    ell(a,xx,yy,size*1.4,size*r.uniform(.5,1.32),mix(base,ink,r.uniform(.08,.33)),r.randrange(-22,22))
   im=a.astype('f')
  paint(im,hz if not night else cloud,.3*np.exp(-((Y-(floor-73)+cloudband*18)/53)**2))
 im=rgb(im)
 # The two banks and a settlement
 shore=[1,-1,1,-1,1,-1,-1,1][k];origin=0 if shore==1 else W-1
 reach=[361,325,300,308,502,228,380,317][k]
 cx=origin+reach*shore*.48
 def bottom(a):return S-7-(1-a)**1.37*98-11*sin(a*8)-6*sin(a*13)
 edge=[(origin+shore*j,bottom(j/reach)+r.uniform(-4,5)) for j in range(reach)]
 poly(im,edge+[(edge[-1][0],S),(origin,S)],ink)
 if k in (0,3,6):tower(im,cx,bottom(.48)+5,.83 if k!=3 else 1.04,ink,cloud)
 if k in (1,2,4,7):
  for m in range(5 if night else 3):
   a=.25+.117*m
   hut(im,origin+reach*a*shore,bottom(a)+4,.61+r.random()*.47,ink,night)
 for j in range(41):
  a=r.random()**1.4
  if a<.24 or (.63<a<.87 and (k in (0,3,5,6))):
   pine(im,origin+shore*a*reach,bottom(a),r.uniform(43,225)*(1-a*.78),ink,deep)
 for j in range(295):
  a=r.random()
  bush(im,origin+shore*a*reach,bottom(a)+r.uniform(-5,12),r.uniform(.3,2.4),ink,deep if j%12 else ('ba5536' if k in (0,3,7) else deep))
 if night:
  for j in range(11):
   x=595+65*j;y=978-91*(1-((x-933)/380)**2)
   ln(im,x,y,x,y-22,ink,5)
  arc=[(x,978-91*(1-((x-933)/380)**2)) for x in range(595,1301,3)]
  path(im,arc,ink,12);path(im,[(x,y-17) for x,y in arc],ink,3)
  poly(im,arc+[(1299,1020),(1165,1020)]+[(x,1027-118*math.sqrt(max(0,1-((x-921)/230)**2))) for x in range(1151,690,-2)]+[(595,1020)],ink)
  for x in (597,741,1130,1250):
   y=978-91*(1-((x-933)/380)**2);ln(im,x,y,x,y-56,ink,5);ell(im,x,y-53,8,13,'ffc374')
  for j in range(4):hut(im,130+j*72,1001,.9,ink,True)
  ln(im,0,1000,490,1002,ink,16)
 # Wind-stretched cloud strokes
 for j in range(180):
  x=r.randrange(W);y=int(r.choice((825,882,955,995))+r.gauss(0,13))%S;c=tuple(int(v) for v in im[y,x])
  if sum(c)<sum(C(ink))+63:continue
  ell(im,x,y,r.uniform(2,72),r.uniform(.15,1.6),mix(c,hz if not night else cloud,.21))
 lake=gradient(H-S,W,[(0,hz if not night else shallow),(177,shallow),(499,deep),(900,ink)])
 yy,xx=np.mgrid[0:H-S,:W].astype('f')
 tint=tex(W,H-S,54,.33)*4+tex(W,H-S,7,.06)*3+tex(W,H-S,2,.06)*2
 lake+=tint[:,:,None]
 paint(lake,sun,.18*np.exp(-((xx-sx)/(86+yy*.08))**2-yy/491))
 refl=cv2.resize(im[::-1],(W,H-S),interpolation=cv2.INTER_AREA)
 frame=np.vstack((im,rgb(lake)))
 sav(frame,'land%d'%k);sav(refl,'mirror%d'%k)
 print('wash',k,flush=True)
def paper():
 global rng
 rng=np.random.default_rng(427)
 a=tex(1080,1920,1)*3.4+tex(1080,1920,2.7)*2.1+tex(1080,1920,13)*.77+tex(1080,1920,3,.2)*.81+tex(1080,1920,70)*.9
 for j in range(7600):
  x,y=rng.integers(0,1080),rng.integers(0,1920)
  ln(a,x,y,x+rng.normal()*7,y+rng.normal()*4,float(rng.normal()*6))
 sav(rgb(128+a),'paper')
if __name__=='__main__':
 paper()
 for j in range(8):landscape(j)


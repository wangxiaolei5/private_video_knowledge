from book import *
from PIL import Image, ImageDraw, ImageFont,ImageOps,ImageFilter
import cv2, math, random, numpy as np, json,sys
from functools import lru_cache
cv2.setNumThreads(3)
W,H=1920,1080
SIZE=(W,H)
INK='#052f21';GOLD='#ffdd67';WARM='#ffefae';RED='#0a5935';TAN='#865413'
@lru_cache(maxsize=85)
def font(size,face='serif'):
 p=str(prev/'assets'/(face+'.ttf')) if face!='sans' else 'C:/Windows/Fonts/msyhbd.ttc'
 f=ImageFont.truetype(p,size)
 if face=='serif':f.set_variation_by_axes([600])
 return f
def words(d,x,y,s,sz,ink,face='serif',gap=0,v=False):
 f=font(sz,face)
 for i,c in enumerate(s):
  delta=(i-(len(s)-1)*.5)*(sz+gap);a=x+(0 if v else delta);b=y+(delta if v else 0)
  l,u,r,t=f.getbbox(c)
  d.text((round(a-(l+r)*.5),round(b-(u+t)*.5)),c,ink,f)
def seal(d,x,y,s='金华',z=31):
 w=int(z*.72);h=int(1.24*z);d.rounded_rectangle((x-w,y-h,x+w,y+h),radius=6,fill=RED)
 d.rounded_rectangle((x-w+3,y-h+3,x+w-3,y+h-3),radius=4,outline='#ffcd4a',width=1)
 words(d,x,y,s,z,'#ffeb8e','brush',gap=-2,v=True)
def line(d,x,y,l,c,w=2):
 d.line((x-l,y,x+l,y),c,w)
 for p in (x-l,x+l):d.polygon([(p-6,y),(p,y+5),(p+6,y),(p,y-5)],c)
def ramp(clrs):
 return np.uint8(np.stack([np.interp(np.arange(256),[a[0] for a in clrs],[a[1][i] for a in clrs])for i in range(3)],axis=-1))
night,jade,rust=range(3)
arts=[18,32,47,8,67,0,145,38,93,141,39,48,50,69,83,95,97,102,103,138,144,146,147,44,40,6,30,104,104,177,211,180,7,182,110,49]
heroart=[0,47,8,145,18,144,69,38,141]
@lru_cache(maxsize=3)
def raw(i):
 img=cv2.imdecode(np.frombuffer((prev/'assets'/('%03d.jpg'%i)).read_bytes(),np.uint8),1)
 assert img is not None,i
 h,w=img.shape[:2]
 l,r,t,b={104:(.03,.9,.03,.96),182:(.5,.94,.02,.95),110:(.055,.955,.03,.96),49:(.08,.936,.05,.95),0:(.06,.95,.06,.89),180:(.14,.90,.04,.86),177:(.14,.94,.12,.87),211:(.11,.90,.04,.90)}.get(i,(.045,.928,.056,.87))
 return img[int(h*t):int(h*b),int(w*l):int(w*r)].copy()
def art(i,wh,pal,pos=(.5,.5),zoom=1):
 a=raw(i);w,h=wh
 k=min(a.shape[1]/w,a.shape[0]/h)/zoom;u=round(w*k);v=round(h*k)
 x=round((a.shape[1]-u)*pos[0]);y=round((a.shape[0]-v)*pos[1]);a=cv2.resize(a[y:y+v,x:x+u],wh,interpolation=cv2.INTER_LINEAR)
 g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
 p=np.percentile(g[::5,::5],[1,10,21,32,45,68,93,99.8])
 colors=[(4,36,23),(7,62,38),(21,99,57),(75,132,70),(184,145,48),(234,175,43),(255,209,78),(255,230,135),(255,245,188),(255,251,211)]
 if pal==jade:colors[2:6]=[(13,87,51),(44,125,72),(121,152,72),(225,173,53)]
 if pal==rust:colors[3:6]=[(84,122,54),(183,126,34),(240,167,34)]
 # Blend the image histogram with a regular scale so that mist retains soft transitions.
 levels=.87*np.r_[0,p,255]+.13*np.linspace(0,255,len(colors))
 lut=ramp(list(zip(levels,colors)))
 return Image.fromarray(cv2.LUT(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),lut.reshape(256,1,3)))
def glow(im,x,y,rx,ry,strength=.94):
 w,h=im.size
 Y,X=np.mgrid[0:h:6,0:w:6]
 v=np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2)
 u=np.clip((1.58-v)/.88,0,1)
 alpha=Image.fromarray(np.uint8(strength*255*u*u*(3-2*u))).resize(im.size,Image.Resampling.BILINEAR)
 bg=np.stack([255-16*v,231-47*v,142-87*v],2).clip(0,255).astype(np.uint8)
 im.paste(Image.fromarray(bg).resize(im.size),(0,0),alpha)
 return im
@lru_cache(1)
def paper():
 rng=np.random.default_rng(2011)
 a=cv2.resize(rng.normal(0,3,(59,108)).astype('f'),SIZE,interpolation=cv2.INTER_CUBIC)+rng.normal(0,3.1,(H,W)).astype('f')
 a+=np.linspace(10,-18,H)[:,None]
 return Image.fromarray(np.uint8(np.clip(a[:,:,None]+np.array([255,220,125],'f'),0,255)))
def mask(x,start,end):
 u=np.clip((x-start)/(end-start),0,1)
 return np.uint8(255*u*u*(3-2*u))
def grad(start,end,side=False,cap=1):
 a=np.arange(W if side else H)
 y=mask(a,start,end)
 return Image.fromarray(np.uint8((y[None,:] if side else y[:,None])*cap)).resize(SIZE)
fade=grad(727,1010,cap=.98)
def shade(bg):
 bg.paste((2,39,25),(0,0,W,H),fade)
 return bg
def ring(d,x,y,r,c,width=2):
 d.ellipse((x-r,y-r,x+r,y+r),outline=c,width=width)
def astro(d,x,y,r,color,marks=True):
 ring(d,x,y,r,color,2);ring(d,x,y,r-11,color,1)
 if marks:
  for i in range(72):
   a=i*math.pi/36
   u=math.cos(a);v=math.sin(a)
   r0=r-13;r1=r0-(21 if i%9==0 else 11 if i%3==0 else 6)
   d.line((x+u*r0,y+v*r0,x+u*r1,y+v*r1),color,2 if i%3==0 else 1)
   if i%9==0:
    X=x+r*u;Y=y+r*v
    d.ellipse((X-4,Y-4,X+4,Y+4),fill=color)
def roundart(im,x,y,r,i,pal,pos):
 m=Image.new('L',(2*r,2*r));ImageDraw.Draw(m).ellipse((1,1,2*r-2,2*r-2),fill=255)
 im.paste(art(i,(r*2,r*2),pal,pos),(x-r,y-r),m)

def badge(d,n,x,y,light=False):
 words(d,x,y,'太乙金华宗旨  ·  第'+nums[n]+'集',29,INK if light else TAN,'serif',5)
def flower(d,x,y,r,c):
 for k in range(12):
  a=k*math.pi/6
  points=[]
  for u in np.linspace(0,2*math.pi,95):
   length=r*(.5+.5*math.cos(u))
   angle=a+.34*math.sin(u)
   points.append((x+length*math.cos(angle),y+length*math.sin(angle)))
  d.line(points,fill=c,width=2)
def title(n,ending=False,form='h'):
 w,h={'h':SIZE,'v':(1080,1440),'s':(1080,1080)}[form]
 x=w//2;y=h//2
 im=art(heroart[n],(w,h),night,(.52,.59),1.035)
 im=glow(im,x,544,740,615,.97) if ending else glow(im,x,470 if form=='h' else y,690 if form=='h' else 526,404 if form=='h' else 475)
 d=ImageDraw.Draw(im,'RGBA')
 if ending:
  words(d,x,194,book,113,INK,'brush',11)
  line(d,x,308,274,INK)
  for j,s in enumerate(['十三章本    维基文库《太乙金华宗旨》','参校    殆知阁藏外道书','画作    克利夫兰艺术博物馆开放馆藏','普通话合成解说    原创古风配乐']):
   d.text((x,394+j*77),s,fill=INK,font=font(35),anchor='mm')
  d.text((x,777),'古籍讲读，供文化欣赏。请勿强行调息、追逐异象或代替诊疗。',fill=INK,font=font(30),anchor='mm')
  d.text((x,905),('下集  ·  '+titles[n+1] if n<8 else '全  书  终'),fill=INK,font=font(46),anchor='mm')
  return im
 if form=='h':y=470
 r=373 if form=='h' else 408
 astro(d,x,y,r,(78,68,12,166))
 flower(d,x,y,r-36,(147,77,0,78))
 ring(d,x,y,r-66,(134,82,0,116))
 main=176 if form=='h' else 133
 words(d,x,y-204,'全 书 白 话 讲 读',34,INK,'serif',3)
 for z in [-1,1]:line(d,x+z*304,y-204,79,INK,1)
 words(d,x-24,y-7,book,main,INK,'brush',6)
 seal(d,x+int(main*3.39),y+14,vol[n] if form!='s' else '合集',36)
 if form!='s':
  words(d,x,y+180,'第'+nums[n]+'集  ·  '+titles[n],55,INK,'serif',4)
 else:
  words(d,x,y+161,'十 三 章 本',40,INK,'serif',8)
 return im
def illuminated(i):return None
def paint(n,d,j,kind,i,rand,scan=0,q=''):
 h=d['rows'][j][1];pos=(rand.random(),rand.uniform(.13,.88))
 if j==0:return title(n)
 if kind=='excerpt':return excerpt(n,d,j,i,pos)
 if j<0:return title(n,True)
 if j==1:kind='open';h=titles[n]
 pal=jade if rand.random()<.65 else rust
 if kind in ('open','dark','plate','orb'):
  im=art(i,SIZE,night,pos,1.055)
  im=glow(im,960,449,513,435) if kind=='orb' else glow(im,504,415,575,450)
  dd=ImageDraw.Draw(im,'RGBA')
  if kind=='orb':
   x=960;y=449
   astro(dd,x,y,361,(59,74,21,185))
   ring(dd,x,y,310,(116,83,12,135))
   words(dd,x,y-165,'第'+nums[n]+'集',33,INK,'serif',16)
   words(dd,x,y,h,min(116,585//len(h)),INK,'brush',9)
   seal(dd,x,y+168,'金华',30)
  else:
   x=1335;y=446;r=346
   if kind=='plate':
    orig=illuminated(scan)
    if orig is not None:
     orig.thumbnail((802,801),Image.Resampling.LANCZOS)
     w,a=orig.size
     for dx in [9,16]:dd.rectangle((x-w//2-dx,y-a//2-dx,x+w//2+dx,y+a//2+dx),outline=(247,215,162,175),width=2 if dx==9 else 1)
     im.paste(orig,(x-w//2,y-a//2))
     words(dd,round(x-w*.5)-58,430,'一山房刻本',27,INK,'serif',9,True)
   else:
    roundart(im,x,y,r,i,pal,pos)
    astro(dd,x,y,r+54,(55,77,11,195))
    ring(dd,x,y,r+6,GOLD)
   xx=519;yy=434
   badge(dd,n,xx,204,True)
   line(dd,xx,265,167,INK,1)
   words(dd,xx,411,h,min(124,810//len(h)),INK,'brush',2)
   seal(dd,xx,643,vol[n],33)
   lab=q or subs[n]
   dd.text((xx,552),lab,fill=INK,font=font(38),anchor='mm')
  return shade(im)
 if kind=='moon':
  im=paper().copy()
  x,y,r=585,476,367
  roundart(im,x,y,r,i,pal,pos)
  dd=ImageDraw.Draw(im,'RGBA')
  ring(dd,x,y,r+7,TAN,2)
  ring(dd,x,y,r+20,TAN,1)
  words(dd,1510,444,h,min(118,645//len(h)),INK,'brush',5,True)
  dd.line((1393,157,1393,750),fill=TAN,width=2)
  words(dd,1309,440,q or book,min(50,590//max(9,len(q))),INK,'serif',5,True)
  seal(dd,1187,672,vol[n],35)
  return shade(im)
 if kind=='wide':
  im=art(i,SIZE,pal,pos,1.045)
  x=1560 if rand.random()<.5 else 348
  y=412
  dd=ImageDraw.Draw(im,'RGBA')
  sz=min(102,604//len(h));dh=int((sz+6)*len(h)*.5)+46
  dd.rectangle((x-91,y-dh,x+91,y+dh),fill=(255,228,134,240))
  dd.rectangle((x-83,y-dh+8,x+83,y+dh-8),outline=(65,82,9,210),width=2)
  words(dd,x,y,h,sz,INK,'brush',6,True)
  seal(dd,x-94,y+dh-47,vol[n],29)
  return shade(im)
 right=(kind=='right')
 im=art(i,SIZE,pal,pos,rand.uniform(1,1.15))
 im.paste(paper(),(0,0),grad(830,1420,True) if right else grad(1090,508,True))
 dd=ImageDraw.Draw(im,'RGBA')
 x=1490 if right else 388; y=417
 words(dd,x+83,y,h,min(114,607//len(h)),INK,'brush',6,True)
 if q:
  words(dd,x-63,434,q,min(46,577//len(q)),INK,'serif',4,True)
  dd.line((x+4,145,x+4,724),TAN,1)
 else:
  words(dd,x-56,y,book,38,INK,'serif',10,True)
 seal(dd,x-170,y+196,vol[n],33)
 return shade(im)

def excerpt(n,d,j,i,pos):
 im=art(i,SIZE,night,pos)
 im=glow(im,470,436,508,464)
 dd=ImageDraw.Draw(im,'RGBA')
 k,h,q,st=script(n)[j-1]
 ch,b=map(int,k.split('.'))
 s=src[ch][b].replace(' ','').replace('\n','')
 x=s.find(q)
 left=max(0,x-34);right=min(len(s),left+98);left=max(0,right-98)
 text=s[left:right]
 if left:text='…'+text[1:]
 if right<len(s):text=text[:-1]+'…'
 panel=paper().crop((0,0,794,718))
 pd=ImageDraw.Draw(panel)
 pd.rectangle((27,24,765,694),outline=TAN,width=2)
 pd.rectangle((37,36,754,684),outline=TAN,width=1)
 for c in range(7):
  xx=678-c*99
  for rr,cc in enumerate(text[c*14:(c+1)*14]):
   yy=78+rr*44
   hit=x<=left+c*14+rr<x+len(q)
   if hit:pd.rectangle((xx-23,yy-22,xx+23,yy+22),fill='#0a5735')
   words(pd,xx,yy,cc,37,WARM if hit else INK,'serif')
 im.paste(panel,(948,82))
 badge(dd,n,470,222,True)
 line(dd,470,282,163,INK)
 words(dd,470,418,h,min(114,725//len(h)),INK,'brush',3)
 words(dd,470,575,'原文节选  ·  第'+nums[ch]+'章',33,INK,'serif',4)
 seal(dd,470,704,'金华',34)
 return shade(im)

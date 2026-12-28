from book import *
from PIL import Image, ImageDraw, ImageFont,ImageOps,ImageFilter
import cv2, math, random, numpy as np, json,sys
from functools import lru_cache
cv2.setNumThreads(3)
W,H=1920,1080
SIZE=(W,H)
INK='#142f2e';GOLD='#f7d99b';WARM='#fff5d7';RED='#ac3828';TAN='#a97a3b'
@lru_cache(maxsize=85)
def font(size,face='serif'):
 p='assets/'+face+'.ttf' if face!='sans' else 'C:/Windows/Fonts/msyhbd.ttc'
 f=ImageFont.truetype(p,size)
 if face=='serif':f.set_variation_by_axes([600])
 return f
def words(d,x,y,s,sz,ink,face='serif',gap=0,v=False):
 f=font(sz,face)
 for i,c in enumerate(s):
  delta=(i-(len(s)-1)*.5)*(sz+gap);a=x+(0 if v else delta);b=y+(delta if v else 0)
  l,u,r,t=f.getbbox(c)
  d.text((round(a-(l+r)*.5),round(b-(u+t)*.5)),c,ink,f)
def seal(d,x,y,s='圭旨',z=31):
 w=int(z*.72);h=int(1.24*z);d.rounded_rectangle((x-w,y-h,x+w,y+h),radius=6,fill=RED)
 d.rounded_rectangle((x-w+3,y-h+3,x+w-3,y+h-3),radius=4,outline='#f2d1a6',width=1)
 words(d,x,y,s,z,'#fff0cf','brush',gap=-2,v=True)
def line(d,x,y,l,c,w=2):
 d.line((x-l,y,x+l,y),c,w)
 for p in (x-l,x+l):d.polygon([(p-6,y),(p,y+5),(p+6,y),(p,y-5)],c)
def ramp(clrs):
 return np.uint8(np.stack([np.interp(np.arange(256),[a[0] for a in clrs],[a[1][i] for a in clrs])for i in range(3)],axis=-1))
night=ramp([(0,[4,18,23]),(65,[8,32,35]),(135,[19,55,57]),(183,[29,72,74]),(211,[56,92,88]),(244,[96,126,113]),(255,[153,153,108])])
jade=ramp([(0,[6,24,28]),(65,[18,45,49]),(130,[46,83,80]),(167,[94,128,118]),(204,[194,191,156]),(225,[239,223,182]),(255,[255,248,219])])
rust=ramp([(0,[19,25,27]),(95,[58,64,58]),(155,[124,99,68]),(195,[200,169,121]),(225,[248,228,185]),(255,[255,250,226])])
arts=[18,32,47,8,67,0,145,38,93,141,39,48,50,69,83,95,97,102,103,138,144,146,147,44,40,6,30,104,104,177,211,180,7,182,110,49]
heroart=[0,18,47,32,8,141,69,93,144,38,146,48,18]
@lru_cache(maxsize=3)
def raw(i):
 img=cv2.imread('assets/%03d.jpg'%i)
 if img is None:img=cv2.imread('assets/018.jpg')
 h,w=img.shape[:2]
 l,r,t,b={104:(.03,.9,.03,.96),182:(.5,.94,.02,.95),110:(.055,.955,.03,.96),49:(.08,.936,.05,.95),0:(.06,.95,.06,.89),180:(.14,.90,.04,.86),177:(.14,.94,.12,.87),211:(.11,.90,.04,.90)}.get(i,(.045,.928,.056,.87))
 return img[int(h*t):int(h*b),int(w*l):int(w*r)].copy()
def art(i,wh,pal,pos=(.5,.5),zoom=1):
 a=raw(i);w,h=wh
 k=min(a.shape[1]/w,a.shape[0]/h)/zoom;u=round(w*k);v=round(h*k)
 x=round((a.shape[1]-u)*pos[0]);y=round((a.shape[0]-v)*pos[1]);a=cv2.resize(a[y:y+v,x:x+u],wh,interpolation=cv2.INTER_LINEAR)
 g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); g=cv2.LUT(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),pal.reshape(256,1,3))
 if pal is not night:g=cv2.addWeighted(g,.72,cv2.cvtColor(a,cv2.COLOR_BGR2RGB),.28,0)
 return Image.fromarray(g)
@lru_cache(1)
def paper():
 rng=np.random.default_rng(2011)
 a=cv2.resize(rng.normal(0,3,(59,108)).astype('f'),SIZE,interpolation=cv2.INTER_CUBIC)+rng.normal(0,3.1,(H,W)).astype('f')
 a+=np.linspace(3,-7,H)[:,None]
 return Image.fromarray(np.uint8(np.clip(a[:,:,None]+np.array([242,231,203],'f'),0,255)))
def mask(x,start,end):
 u=np.clip((x-start)/(end-start),0,1)
 return np.uint8(255*u*u*(3-2*u))
def grad(start,end,side=False,cap=1):
 a=np.arange(W if side else H)
 y=mask(a,start,end)
 return Image.fromarray(np.uint8((y[None,:] if side else y[:,None])*cap)).resize(SIZE)
fade=grad(739,1094,cap=.97)
def shade(bg):
 bg.paste((5,19,23),(0,0,W,H),fade)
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
 c=GOLD if light else '#81522e'
 words(d,x,y,vol[n]+'  '+f'第{nums[n]}集',30,c,'serif',6)
def section(n):
 return ['','大道说   性命说','死生说   邪正说','太极图   丹道图说'][n] if n<4 else '第'+nums[n-3]+'节口诀'
def footer(d,n,light=False):
 words(d,956,826,'性 命 圭 旨',26,GOLD if light else INK,'serif',5)
def title(n,ending=False):
 i=heroart[n];im=art(i,SIZE,night,(.55,.54))
 im=Image.blend(im,Image.new('RGB',SIZE,'#031819'),.28)
 d=ImageDraw.Draw(im,'RGBA')
 astro(d,960,470,374,(245,208,137,107))
 ring(d,960,470,321,(251,220,167,45),1)
 if not ending:
  words(d,960,266,'全 书 白 话 讲 读',34,GOLD,'serif',4)
  for x in [638,1282]:line(d,x,268,85,GOLD,1)
  words(d,950,455,'性命圭旨',229,WARM,'brush',24)
  seal(d,1502,498,vol[n],40)
  words(d,960,644,'第'+nums[n]+'集  '+titles[n],51,GOLD,'serif',5)
  return shade(im)
 words(d,960,228,'性命圭旨',112,WARM,'brush',14);seal(d,1244,240,vol[n],27)
 line(d,960,345,273,GOLD)
 for j,(caption,sz) in enumerate([('底本   殆知阁藏外道书   《性命圭旨》',33),('图版   柏林国家图书馆藏一山房刻本',33),('画作   克利夫兰艺术博物馆开放馆藏',33),('普通话合成解说    原创古风配乐',31)]):
  d.text((960,425+j*73),caption,fill=WARM,font=font(sz),anchor='mm')
 d.text((960,818),'古籍中的修炼与医理属传统说法，请勿据此自行服药或强行调息。',fill=GOLD,font=font(29),anchor='mm')
 d.text((960,936),('下集  ·  '+titles[n+1] if n<12 else '全  书  终'),fill=WARM,font=font(42),anchor='mm')
 return im
def cover(n):
 return title(n)
source=Path('source.md').read_text(encoding='utf8').splitlines()
def quote(n,d,j):
 r=d['rows'];i=r[j][0];k=r[j+1][0] if j+1<len(r) else starts[n+1]
 if i<0:return ''
 tx=''.join(source[i:k])
 parts=re.split(r'[，、。；：？！“”《》、〔〕（）\s]+',tx)
 cand=[]
 for p in parts:
  if 5<=len(p)<=13 and re.fullmatch('[一-龥]+',p) and p[-1] not in '曰云者及与为或乃有也而以但则如于自即须其之' and not re.search('乾干|干道|无题|囹|○|当归|丸药|[服吞咽闭吸憋肛尿屎死杀泄药淫血精刺吊鄙脏]|得病|毒|一百|必然|小便|女人|为诀|口诀|真人云|长生不|长生久|永生|割|[？！]',p) and not p.startswith(('若','故','但','其','如','夫','盖','欲','以','乃','然','又','是故','所以','只','谓','而','即','则','且','或','那','此谓','况','彼','所谓','只是','要','须','若夫','当','莫','今','令','不知','故曰','随','前','就','至','言')):
   cand.append((len(set(p)&set(r[j][2]))+int(len(p) in [5,7])*2,p))
 return max(cand,default=(0,''))[1]
def illuminated(i):
 p=Path('pages/%03d.jpg'%i)
 if not p.exists():return None
 a=cv2.imread(str(p),0);h,w=a.shape
 y=int(h*.18);x=int(w*.054)
 if i in (7,):return Image.open(p).convert('RGB')
 z=a[y:int(h*.91),x:int(w*.935)]
 # Flatten uneven lighting and darken the character strokes.
 g=cv2.resize(cv2.GaussianBlur(cv2.resize(z,(140,180)),(13,13),3),(z.shape[1],z.shape[0]))
 z=cv2.divide(z,np.maximum(g,140),scale=225)
 a=cv2.LUT(z,np.uint8(np.clip((np.arange(256)-126)*2.4,0,255)))
 return ImageOps.colorize(Image.fromarray(a),'#192423','#f5e7c6')
def paint(n,d,j,kind,i,rand,scan=0,q=''):
 h=d['rows'][j][1];pos=(rand.random(),rand.uniform(.13,.88))
 if j==0:return title(n)
 if j<0:return title(n,True)
 if j==1:kind='open';h=titles[n]
 pal=jade if rand.random()<.65 else rust
 if kind in ('open','dark','plate','orb'):
  im=art(i,SIZE,night,pos,1.055)
  im=Image.blend(im,Image.new('RGB',SIZE,'#021517'),.41)
  dd=ImageDraw.Draw(im,'RGBA')
  if kind=='orb':
   x=960;y=449
   astro(dd,x,y,361,(253,215,146,189))
   ring(dd,x,y,310,(245,213,149,130))
   words(dd,x,y-165,vol[n],36,GOLD,'serif',16)
   words(dd,x,y,h,min(128,1180//len(h)),WARM,'brush',9)
   seal(dd,x,y+168,'圭旨',30)
  else:
   x=1335;y=446;r=346
   if kind=='plate':
    orig=illuminated(scan)
    if orig is not None:
     orig.thumbnail((802,801),Image.Resampling.LANCZOS)
     w,a=orig.size
     for dx in [9,16]:dd.rectangle((x-w//2-dx,y-a//2-dx,x+w//2+dx,y+a//2+dx),outline=(247,215,162,175),width=2 if dx==9 else 1)
     im.paste(orig,(x-w//2,y-a//2))
     words(dd,round(x-w*.5)-58,430,'一山房刻本',27,GOLD,'serif',9,True)
   else:
    roundart(im,x,y,r,i,pal,pos)
    astro(dd,x,y,r+54,(240,204,139,176))
    ring(dd,x,y,r+6,GOLD)
   xx=519;yy=434
   badge(dd,n,xx,204,True)
   line(dd,xx,265,167,GOLD,1)
   words(dd,xx,411,h,min(124,810//len(h)),WARM,'brush',2)
   seal(dd,xx,643,vol[n],33)
   lab=section(n) if j!=1 else (sub[n] if n>=4 else section(n))
   dd.text((xx,552),lab,fill=GOLD,font=font(38),anchor='mm')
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
  words(dd,1309,440,q or '性命双修万神圭旨',min(50,590//max(9,len(q))),INK,'serif',5,True)
  seal(dd,1187,672,vol[n],35)
  return shade(im)
 if kind=='wide':
  im=art(i,SIZE,pal,pos,1.045)
  x=1560 if rand.random()<.5 else 348
  y=412
  dd=ImageDraw.Draw(im,'RGBA')
  sz=min(102,604//len(h));dh=int((sz+6)*len(h)*.5)+46
  dd.rectangle((x-91,y-dh,x+91,y+dh),fill=(249,238,207,227))
  dd.rectangle((x-83,y-dh+8,x+83,y+dh-8),outline=(100,68,29,196),width=2)
  words(dd,x,y,h,sz,INK,'brush',6,True)
  seal(dd,x-94,y+dh-47,vol[n],29)
  return shade(im)
 right=(kind=='right')
 im=art(i,SIZE,pal,pos,rand.uniform(1,1.15))
 im.paste(paper(),(0,0),grad(870,1540,True) if right else grad(1050,386,True))
 dd=ImageDraw.Draw(im,'RGBA')
 x=1490 if right else 388; y=417
 words(dd,x+83,y,h,min(114,607//len(h)),INK,'brush',6,True)
 if q:
  words(dd,x-63,434,q,min(46,577//len(q)),INK,'serif',4,True)
  dd.line((x+4,145,x+4,724),TAN,1)
 else:
  words(dd,x-56,y,'性命圭旨',38,INK,'serif',10,True)
 seal(dd,x-170,y+196,vol[n],33)
 return shade(im)

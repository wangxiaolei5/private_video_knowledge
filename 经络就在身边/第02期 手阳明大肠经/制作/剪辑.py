from pathlib import Path
import sys,os,ast,bisect
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'第01期 手太阴肺经'/'制作'))
import 画台 as g
from 画台 import *
from 节奏 import *
from PIL import ImageFilter
d=D
subs=json.loads(read('字幕.json'))
a0='FCF3DA';rust='A33422'
assets={11:'两屏并排_一侧二十穴',12:'两指夹鼻翼',13:'人偶_上下两线',14:'人偶_上下微亮',17:'人偶_胸腹起墨',18:'侧后窗景',19:'前臂三点_肺经',20:'双线并置_同臂两色',21:'叠加_下期钩子_透明',22:'叠加_内与外_右侧竖排',23:'叠加_相表里_天头单行',24:'叠加条_停下来去医院',25:'她的鼻梁指认',26:'字卡一_这些情况不要按',27:'字卡二_这些人不自己按',28:'局部并排_合谷迎香',29:'手_手背向上',30:'手_手背向上_朱砂线',31:'手_掌心向上',32:'手_掌心向上_线',33:'拇指按腕',34:'桌面_地图线',35:'桌面全景_淡彩',36:'环_十二经首尾相接',37:'缺盆_过路口',38:'进度条_十二经已走两段',39:'钥匙_各留一把',41:'题字_已走过与下期'}
files={i:D/'画面'/(n+'.png') for i,n in assets.items()}
files.update({1:next(D.glob('直版_屏一_*png')),2:next(D.glob('直版_屏二_*png')),3:next(g.art.glob('04_*png')),4:next((out/'素材').glob('直版_屏一*')),5:next((out/'素材').glob('直版_屏二*'))})
table=read('大肠经图_直版.py')
points={int(i):(name,four,(x/3.2,y/3.2)) for v in ['S1','S2'] for i,name,four,(x,y),q in ast.literal_eval(table.split(v+' = ')[1].split(']')[0]+']')}
@cache(10)
def plate(n):
 if n==90:im=Image.open(files[33]).filter(ImageFilter.GaussianBlur(15))
 elif n==91:
  # Register the dorsal illustration to the same hand as the palm view.
  im=Image.open(files[30]).convert('RGB').transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  m=cv2.getRotationMatrix2D((714,1312),-65,1.03)
  m[:,2]+=[-252,62]
  ar=cv2.warpAffine(np.array(im),m,(1152,2047),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
  im=Image.fromarray(ar)
 elif n==32:
  im=Image.open(files[32]).convert('RGB')
  im.paste(Image.open(files[31]).crop((0,0,1152,975)),(0,0))
 elif n==92:
  im=Image.open(files[19]).convert('RGB')
  clean=Image.open(files[17]).convert('RGB')
  im.paste(clean.crop((0,580,346,1009)),(0,580))
 elif n==93:
  im=Image.open(files[14]).convert('RGB')
  clean=Image.open(files[17]).convert('RGB')
  im.paste(clean.crop((0,555,210,775)),(0,555))
 else:im=Image.open(files[n])
 if n in (21,22,23,24):
  return sk.Image.fromarray(np.array(im.convert('RGBA')),colorType=sk.ColorType.kRGBA_8888_ColorType)
 ar=cv2.cvtColor(np.array(im.convert('RGB')),cv2.COLOR_RGB2BGRA)
 return sk.Image.fromarray(ar,colorType=sk.ColorType.kBGRA_8888_ColorType,alphaType=sk.AlphaType.kOpaque_AlphaType)
def put(n,x,y,w,h,a=1):
 if a>.001:g.C.drawImageRect(plate(n),sk.Rect.MakeXYWH(x,y,w,h),g.sample,pen(light,a))
def crop(n,k=1,x=180,y=320,u=180,v=320,a=1):
 dx=max(360-360*k,min(0,u-x*k));dy=max(640-640*k,min(0,v-y*k))
 put(n,dx,dy,360*k,640*k,a)
 return lambda i,j:(dx+i*k,dy+j*k)
def mask(x,y,w,h):
 g.C.save();g.C.clipRect(sk.Rect.MakeXYWH(x,y,w,h))
def soften(y=160,c=paper):
 box(0,0,360,y,grad(0,27,0,y,c,.96,0))
def head(j,t):
 f=ease(t/.75) if j==1 else 1
 box(0,0,360,83,grad(0,52 if 14<=j<=21 or j in [29,36,41] else 20,0,83,paper,.99,0),f)
 seal(29,32,'经络',9.7,f);txt(46,32,'经 络 就 在 身 边',11.6,ink,'r',f,-1)
 txt(337,32,'02    /    手 阳 明 大 肠 经',11,ink,'r',f,1)
 ln(22,51,338,51,brown,.54,.58*f)
def caption(j,t):
 start=478
 if j in [32,49,50]:start=493
 if j in [38,39]:start=458
 box(0,start,360,640-start,grad(0,start,0,523,paper,0,1))
 for a,b,s,i in subs:
  if a<=t<b:
   z=min(18.7,309/max(len(s),1))
   txt(180,534,s,z,ink,'b');break
 if j>=37:
  txt(335,589,'本片只讲日常缓解，不能代替诊疗',11.55,rust,'r',align=1)
 if j in (12,14,15,16,17,18,19,20,21,36,41,42) or 22<=j<=32:
  txt(180,565,'循行示意图 · 不作取穴与诊疗依据',11.1,ink,'r')
 elif j<37:
  txt(180,571,'经 络 就 在 身 边    ·    第 二 期',10.5,brown,'f',b=.18)
def mark(x,y,h,s='',a=1,z=26):
 if s:txt(x,y-29,s,12,rust,'r',a)
 txt(x,y,h,z,ink,'k',a,b=.63)
def card(x,y,h,w=248,z=19,a=1):
 box(x-w/2,y-18,w,36,paper,.94*a,2)
 txt(x,y,h,z,ink,a=a,b=.48)
def glint(x,y,u,r=3.15):
 a=ease(u/.32)
 if a<=0:return
 pt(x,y,a,r)
 if u<1:dot(x,y,r+3+ease(u)*17,rust,.8*a*(1-u),1.05)
def sweep(pts,p,c,w=1.6,alpha=1,dash=False):
 if p<=.001:return
 linepath(pts,p,'FFECBC',w+1.4,.57*alpha,dash)
 linepath(pts,p,c,w,alpha,dash)
 pa=sk.Path();pa.moveTo(*pts[0])
 for q in pts[1:]:
  if len(q)==2:pa.lineTo(*q)
  else:pa.cubicTo(*q)
 m=sk.PathMeasure(pa,False)
 (x,y),_=m.getPosTan(m.getLength()*sat(p))
 glow(x,y,14,'FFC665',.86*alpha);dot(x,y,2.2,light,alpha)
def page(j,t,e,u):
 if j==1:
  crop(35,1+.055*u)
  soften(243)
  mark(180,126,'一只手翻过来','手太阴   ·   手阳明',ease(e/.55),28)
  txt(180,167,'就是另一条经',29,rust,a=ease((e-.47)/.65),b=.68)
 elif j in [2,22]:
  v=crop(91,1.64+.1*u,230,220,165,270)
  glint(*v(232,224),e,4)
  if j==2:
   a=1-ease((e-1.86)/.48)
   box(235,73,98,133,paper,a,1.8);put(3,239,77,90,119,a)
   txt(284,207,'前集 · 少商',11,ink,'r',a)
  else:
   soften(170);mark(180,112,'从食指到鼻旁','手阳明大肠经',1,24)
 elif j==3:
  crop(35,2.08,174,333-32*u)
  box(87,130,61,265,paper,.86,1.5)
  vtext(117,164,'大肠手阳明之脉',24,ink,sp=1.22)
  vtext(117,164,'大肠',24,rust,a=ease(e/.65),sp=1.22)
  linepath([(137,149),(138,210)],ease(e/.65),red,1.3)
 elif j==4:
  crop(25,1.96+.1*u,155,235,180,283);soften(180)
  mark(180,116,'为什么叫大肠？','一根手指上的线',1,25)
 elif j==5:
  crop(35,1.41,183,312);soften(210)
  mask(0,76,360*ease((e-.03)/2.12),78);put(23,0,48,360,640);pop()
  txt(180,155,'第 01 期接续',12,brown,'r')
 elif j in (6,7,8):
  k=1.47-.47*ease(u) if j==6 else 1+.08*((t-T[6])/(T[8]-T[6]))
  v=crop(31,k,167,324)
  if j!=6:
   crop(32,k,167,324,a=ease(e/1.66) if j==7 else 1)
   pts=[v(181,237),(*v(169,268),*v(123,287),*v(109,343)),(*v(94,399),*v(96,425),*v(78,454))]
   sweep(pts,ease(e/3.1) if j==7 else 1,'CC8B30',1.55)
   soften(184);mark(180,113,'手太阴肺经','掌心向上  ·  手臂内侧',1,26)
   if j==8:label(240,441,'内侧 · 靠拇指',15)
 elif j==9:
  crop(33,1.65,179,208);soften()
  mark(180,105,'现在，翻过来','',1,23)
 elif j in (10,11,13):
  a=ease((u-.34)/.32) if j==10 else (1 if j==11 else 1-ease((u-.4)/.24))
  k=(1.03+.07*(1-u)) if j==11 else (1.1 if j==10 else 1.1+.05*u)
  if a<1:crop(32,1.08,167,324)
  v=crop(91,k,174,300,180,300,a)
  if a>.01:
   pts=[v(232,224),(*v(214,240),*v(191,270),*v(161,297)),(*v(129,348),*v(137,367),*v(99,422)),v(72,467)]
   sweep(pts,ease(e/2.65) if j==11 else 1,red,1.66,a*.94)
  box(0,0,360,196,grad(0,92,0,196,paper,.99,0))
  mark(180,111,'手太阴肺经','内侧  ·  阴',sat(1-a*2))
  mark(180,111,'手阳明大肠经','外侧  ·  阳',sat(a*2-1))
  if j==11:card(180,458,'食指 · 手背 · 臂外侧 · 肩',244,17,ease((e-1.38)/.7))
 elif j==12:
  crop(20,1.27,223,223,180,288)
  box(274,157,70,232,paper,.92,2)
  put(22,1,-32,360,640)
  card(180,453,'同一条手臂，一里一表',230,18)
def render(j,t,sc=3):
 ar=np.empty((640*sc,360*sc,4),np.uint8)
 s=sk.Surface(ar,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 g.C=s.getCanvas();g.C.scale(sc,sc);g.C.clear(col(paper))
 e=t-T[j-1];u=sat(e/(T[j]-T[j-1]))
 if j<14 or j==22:page(j,t,e,u)
 elif j<22 or j in (29,36):body(j,t,e,u)
 elif j<=32:chart(j,t,e,u)
 else:finale(j,t,e,u)
 head(j,t);caption(j,t)
 return ar
def samples(ids,n='样张',cols=4):
 sheet=Image.new('RGB',(cols*300,534*((len(ids)+cols-1)//cols)), '#f7efdb')
 for idx,j in enumerate(ids):
  t=mix(T[j-1],T[j],.68)
  im=Image.fromarray(cv2.cvtColor(render(j,t,2),cv2.COLOR_BGRA2RGB))
  sheet.paste(im.resize((300,534),Image.Resampling.LANCZOS),(idx%cols*300,idx//cols*534))
 sheet.save(d/(n+'.jpg'),quality=93)

def body(j,t,e,u):
 if j==18:
  crop(17)
  mask(0,0,360,380)
  crop(39,a=ease(e/1.7));pop()
  mask(0,380,360,150)
  crop(39,a=ease((e-2.1)/.89));pop()
  return
 if j==14:
  v=crop(17,1+.14*u,180,222,180,252)
 elif j in (15,16,17):
  v=crop(93 if j==17 else 13,1.15+.02*(j-15+u),180,222,180,262)
 elif j in (19,20):
  v=crop(93,1.89+.23*u,180,180 if j==19 else 277,180,258)
 elif j==29:v=crop(13,1.42+.12*u,180,191,180,258)
 elif j==36:v=crop(93,1.43+.1*u,180,205,180,291)
 else:v=crop(13,1.56-.56*ease(u),180,222,180,259)
 upper=v(180,181);lower=v(180,267)
 if j in (14,19,20,21,36,29):
  for h,(x,y) in enumerate([upper,lower]):
   if j==19 and h==1 or j==20 and h==0:continue
   glow(x,y,64 if j in (19,20) else 41,'F4B956',.12+.38*ease((e-h*.48)/1.3))
  if j in (19,20):
   x,y=upper if j==19 else lower
   vtext(50,141,'相傅之官' if j==19 else '传导之官',20,ink)
   vtext(50,255,'治节出焉' if j==19 else '变化出焉',20,ink)
   label(274,445,'肺 · 主气' if j==19 else '大肠 · 传导',16)
   sweep([(x+12,y-28),(x+11,y+55)],ease(e/3.7),brown,.95,.78)
  if j==14:card(180,443,'往身体里面看',196,20,ease(e/1.1))
  if j==21:
   sweep([upper,lower],ease(e/2.1),brown,1.15)
   card(180,415,'上面送得下，下面才推得动',286,19,ease((e-1)/.8))
   txt(180,455,'中医理论示意  ·  表里指经脉关系',12.3,ink,'r')
  if j==29:
   seq=[v(145,145),(*v(147,165),*v(175,174),*v(177,195)),v(174,224),(*v(177,250),*v(197,273),*v(181,294))]
   sweep(seq,ease((u-.04)/.92),jade,1.26)
   for i,(x,y,h) in enumerate([(115,175,'络肺'),(256,293,'下膈'),(115,398,'属大肠')]):
    label(x,y,h,17,ease((e-.6-i*1.31)/.5))
  if j==36:
   sweep([upper,lower],ease(e/4),brown,1.2)
   card(180,414,'秋燥伤肺' if e<6.68 else '说出不舒服的部位',217,21)
   txt(180,454,'后世说法  ·  季节提醒不作诊断',13,ink,'r')
 if j in (15,16,17):
  for m,s in enumerate(['属肺，络大肠','属大肠，络肺']):
   x=[44,316][m];a=1 if (j==15+m or j==17) else .0
   if a==0:continue
   box(x-20,101,40,227,paper,.94,2)
   vtext(x,122,['肺经','大肠经'][m],14,rust)
   for q,c in enumerate(s):
    txt(x,185+q*24,c,19.5,ink,a=ease((e-.28*q)/.46),b=.56)
   path=[v(183,191),(*v(178,223),*v(199,248),*v(186,281))] if not m else [v(169,280),(*v(158,248),*v(154,210),*v(171,194))]
   sweep(path,ease((e-.2)/2.96),brown if not m else jade,1.45,.9,j==17)
  card(180,435,'《灵枢·经脉》经义简述' if j!=17 else '一属一络，彼此联系',228,17)
def station(i,x,y,e,w=17):
 name,idiom,xy=points[i]
 a=ease((e-.22)/.45)
 box(x-5,y-13,108,46,paper,.85*a,2)
 txt(x,y,f'{i:02d}',12,brown,'g',a,-1)
 txt(x+24,y,name,w,ink,'k',a,-1,.55)
 txt(x+24,y+20,idiom,13,jade,'k',a,-1,.3)
def chart(j,t,e,u):
 if j==32:
  crop(11)
  for i in range(1,21):
   x,y=points[i][-1]
   x=x*.382+(12.5 if i<11 else 162.5);y=y*.382+147
   glint(x,y,e-.12,1.85)
  return
 if j==28:
  crop(37);x,y=152.2,324.3
  seq=[(x+37*cos(v),y+37*sin(v)) for v in np.linspace(-1.58,4.709,134)]
  linepath(seq,ease(e/1.35),rust,1.32,1,True)
  return
 if j==23:
  # Show the entire scroll above the subtitle line.
  box(0,0,360,640,a0)
  k=.674+.034*u
  x=177-180*k;y=57
  put(1,x,y,360*k,640*k)
  a,b=points[1][-1];glint(x+k*a,y+k*b,e-.12,3.8)
  vtext(26,150,'手与前臂',17,ink)
  vtext(331,269,'起于商阳',16,rust,a=ease(e/.54))
  return
 if j==26 and e<2.04:
  v=crop(4,1.48,107,255-91*u,125,274)
  ids=range(6,11)
  for idx,i in enumerate(ids):
   x,y=v(*points[i][-1]);age=e-.26*idx
   glint(x,y,age);label(x+92,y,points[i][0],14,ease((age-.13)/.2))
  linepath([v(*points[i][-1]) for i in [5,*ids]],ease(e/1.56),brown,1.35)
  box(0,0,360,640,paper,ease((e-1.91)/.13))
  return
 if j in (24,25,26,27):
  if j==24:
   v=crop(4,2.03,109,515,125,300);ids=[1,2,3,4];ages=[3,e,e-.57,e-1.17]
   tags=[(2,227,318),(3,230,235),(4,224,160)]
   title='手背 · 拇指与食指之间';tail='合谷  ·  一名虎口'
  if j==25:
   v=crop(4,2.54,96,409,119,252);ids=[3,4,5];ages=[3,3,e-.24]
   tags=[(5,206,202)];title='腕背 · 拇指一侧';tail='阳溪  ·  解剖鼻烟窝'
  if j==26:
   v=crop(5,1.85,115,428,131,266);ids=[11,12,13];ages=[e-2.14,e-2.7,e-3.14]
   tags=[(11,207,313),(12,207,227),(13,207,150)];title='肘外侧 · 屈肘看横纹';tail='曲池  ·  肘横纹外侧端'
  if j==27:
   v=crop(5,1.78+.12*u,134,177,124,269);ids=[14,15,16];ages=[e,e-.83,e-2.17]
   tags=[(14,211,323),(15,216,230),(16,218,156)];title='上臂外侧 · 肩头';tail='肩髃  ·  肩头前方凹陷'
  route=[v(*points[i][-1]) for i in (range(1,7) if j<26 else range(11,17))]
  linepath(route,1,brown,1.21,.76)
  for i,age in zip(ids,ages):
   x,y=v(*points[i][-1]);glint(x,y,age,3.8)
  for i,tx,ty in tags:
   x,y=v(*points[i][-1]);age=ages[ids.index(i)]
   ln(x+5,y,tx-7,ty+4,ink,.62,ease((age-.13)/.39)*.8)
   station(i,tx,ty,age,19.6)
  soften(147);txt(180,96,title,16.8,ink,'k',b=.36)
  card(180,446,tail,244,18)
  if j==26:box(0,0,360,640,paper,1-ease((e-2.04)/.13))
  return
 if j in (30,31):
  box(0,0,360,640,a0)
  k=2.32+1.86*ease(e/4.25) if j==30 else 4.18
  put(5,0,68,360*k,640*k)
  box(0,57,360,78,grad(0,69,0,131,a0,1,0))
  v=lambda x,y:(x*k,68+y*k)
  p=[v(107,106),v(103,84),(*v(95,68),*v(66,51),*v(53,43)),v(47,40),(*v(40,40),*v(52,36),*v(43,34)),v(41.25,29.4),v(42.8,22.5)]
  if j==30:
   sweep(p[:-1],ease(e/5.92),rust,1.8)
   if e<2.34:
    for i in (17,18):
     x,y=v(*points[i][-1]);glint(x,y,e-.34*(i-16),2.9)
     label(x-49,y+7,points[i][0],14,ease((e-.31*(i-16))/.28)*ease((2.34-e)/.44))
   if e>5.54:glint(*v(*points[19][-1]),e-5.54,2.45)
   if e<3.81:
    card(180,442,'从缺盆上颈，贯颊，入下齿中',296,18)
    glint(*v(47,40),e-2.51)
   else:
    # Frontal line drawing makes the contralateral crossing explicit.
    box(26,295,308,191,paper,.955,3)
    txt(180,321,'人中交叉 · 左右换边',17,ink,b=.37)
    for sign in (1,-1):
     def q(x,y):return 180+x*sign,y
     linepath([q(17,346),(*q(18,366),*q(43,377),*q(23,384)),(*q(14,383),*q(9,385),*q(0,386))],1,brown,1.23)
     linepath([q(0,421),(*q(10,413),*q(22,425),*q(46,425)),(*q(21,426),*q(18,443),*q(0,440))],1,brown,1)
    for sign in [-1,1]:
     linepath([(180+sign*66,451), (180+sign*55,416,180-sign*26,410,180-sign*37,377)],ease((e-4.1)/2.29),rust if sign==1 else jade,1.8)
  else:
   linepath(p,1,rust,1.35)
   glint(*v(42.8,22.5),e,4)
   glint(*v(*points[19][-1]),1.2,2.25)
   station(20,216,179,e)
   z=ease((e-.3)/.56);x=382-138*z
   clip(x,352,82);put(25,x-150*1.53,352-269*1.53,360*1.53,640*1.53);pop()
   dot(x,352,82,brown,.87,1)
   label(94,440,'鼻翼外缘旁',16)

def finale(j,t,e,u):
 if j in (33,35,37):
  if j==33:
   crop(18,1+.081*u)
   soften(182);mark(180,112,'秋冬，为什么讲这一对？','时令与起居',1,22)
  if j==35:
   crop(18,1.13+.085*u,172,345)
   box(0,0,360,184,grad(0,104,0,184,paper,.97,0));mark(180,112,'动得少，喝得少','秋冬起居',1,24)
   card(180,431,'别忘了喝水、起身走动',251,18,ease((e-.85)/.7))
  if j==37:
   crop(18,1.14,161,302)
   soften(191);mark(180,110,'先说清楚，再说怎么按','按揉前须知',1,23)
 elif j in (34,40):
  if j==34:
   crop(25,1.04+.105*u,158,251)
   card(180,450,'鼻塞  ·  咳嗽',177,19)
  else:
   crop(25,1.31,157,383)
   card(180,411,'日常缓解 ≠ 治疗',228,23)
   card(180,458,'嗓子突然发紧、呼吸困难，立即急救',303,15)
 elif j in (38,39):
  crop(26 if j==38 else 27)
  if j==38:txt(180,428,'胸痛、呼吸困难，请立即呼叫急救',14.5,rust,'r')
 elif j==41:
  v=crop(92,2.68+.1*u,102,258,157,247)
  soften(169);mark(180,108,'肺经上的三个点','位置示意',1,23)
  dots=[(95.2,241,'尺泽',218,171,4.83),(78.8,299.5,'列缺',54,291,3.28),(75.4,317.7,'太渊',209,368,4.14)]
  linepath([v(103,219),(*v(95,244),*v(90,263),*v(75,317))],ease(e/2.71),jade,1.45)
  for x,y,h,xx,yy,at in dots:
   X,Y=v(x,y);alpha=ease((e-.36)/.72)
   ln(X,Y,xx,yy,ink,.83,.86*alpha)
   label(xx,yy,h,17,alpha)
   dot(X,Y,3.5,brown,.87*alpha);dot(X,Y,2.3,gold,alpha)
   glint(X,Y,e-at,4.1)
   if h=='列缺':txt(xx,yy+27,'络穴',13,ink,'r',alpha)
  card(180,465,'轻触即可，避开腕部搏动处',247,15.5)
 elif j==42:
  v=crop(28,1+.035*u)
  mark(180,126,'大肠经上的两个点','鼻塞  ·  日常缓解',1,23)
  for i,(x,y,name) in enumerate([(100,315.6,'合谷'),(253.5,259.8,'迎香')]):
   X,Y=v(x,y);glint(X,Y,e-2.96-i*.91,5)
   a,b=v(100+160*i,433)
   box(a-33,b-15,66,29,a0,.99)
   txt(a,b,name,17,rust,b=.53)
 elif j==43:
  v=crop(33,1+.055*u)
  soften(190)
  mark(180,100,'拇指指腹轻按','',1,24)
  for i,s0 in enumerate(['半分钟到一分钟','微微酸胀就够','别按到疼']):
   a=ease((e-i*1.72-.78)/.5)
   label(263,150+i*34,s0,15,a,rust if i==2 else ink)
  x,y=v(128,369)
  a=ease(e/.6)
  dot(x,y,21,brown,.76*a,1.1)
  pt(x+21*cos(e*3.65),y+21*sin(e*3.65),a,2.85)
  card(180,461,'不追求酸痛  ·  不适就停',234,15.5)
 elif j==44:
  crop(12,1+.035*u,172,316)
  box(0,0,360,173,grad(0,95,0,173,paper,.91,0))
  mark(180,98,'鼻翼两旁轻轻上下搓','',1,21)
  a=ease((e-1.75)/.51)
  box(253,362,82,70,paper,.94*a,3)
  txt(284,386,'20',26,rust,'g',a)
  txt(311,390,'下',14,rust,'k',a)
  txt(294,415,'动作示意',12.6,ink,'r',a)
  for x in [107,171]:
   ln(x,318,x,356,brown,.9,.75*a)
   pt(x,337+14*sin(6.72*e),a,2.48)
  card(180,461,'动作要轻，不要堵住鼻孔',251,16)
 elif j==45:
  crop(90);box(0,0,360,640,paper,.56)
  box(121,124,119,292,paper,.89,2)
  vtext(208,164,'两侧都做',25,ink,sp=1.54)
  vtext(153,191,'早晚各一次',24,rust,sp=1.49)
  ln(181,150,181,386,brown,.54,.71)
 elif j==46:
  crop(35,1.63-.17*u,208,386,175,305)
  put(24,31,368,298,95)
  soften(152)
  mark(180,107,'不适加重，及时就医','',1,22)
 elif j==47:
  v=crop(34,1.43-.43*ease(u),170,311)
  soften(183);mark(180,116,'这条线是地图，不是药','',1,22)
 elif j==48:
  crop(35,1.47,147,269)
  soften(213);mark(180,125,'难受的时候，手有地方放','',1,21)
 elif j==49:
  box(0,0,360,640,a0)
  k=.758
  put(38,44,13,360*k,640*k)
  x=mix(112,245,ease((e-1.17)/2.43))
  box(43,427,274,47,a0,1,3)
  ln(112,449,245,449,brown,.66)
  pt(x,449,1,3.7)
  txt(84,449,'食指',13,ink,b=.44);txt(275,449,'鼻旁',13,rust,b=.44)
 elif j==50:
  box(0,0,360,640,a0)
  k=.913+.059*u;x=180-180*k
  put(36,x,0,360*k,640*k)
  path=[(180+k*111*cos(v),k*(306+111*sin(v))) for v in np.linspace(-pi/2,1.5*pi,190)]
  linepath(path,ease(u*1.23),jade,1.15,.65)
  for i in [1,2]:glint(180+k*111*sin(i*pi/6),k*(306-111*cos(i*pi/6)),e-.48*i,3.12)
 elif j==51:
  crop(35,1.12)
  a=ease(e/.68)
  box(0,0,360,640,paper,.3*a)
  w=291*max(.015,a)
  mask(180-w/2,95,w,386)
  put(41,34,44,292,518)
  box(40,102,280,370,brown,.7,1.5,.8)
  box(45,107,270,360,brown,.54,1.3,.47)
  pop()
  if e<1.36:
   h=(1-ease((e-1.05)/.29))*a
   box(48,114,264,342,a0,1-ease((e-1.25)/.11))
   put(21,-75,-341,510,907,h)
  else:
   seal(180,178,'经络',12,ease((e-1.36)/.41))


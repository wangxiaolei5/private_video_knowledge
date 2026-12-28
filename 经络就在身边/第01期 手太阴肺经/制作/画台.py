from 分镜 import *
import sys,math,functools,subprocess as sp,time
from math import pi,sin,cos
dll=os.add_dll_directory("C:/Program Files/Blender Foundation/Blender 5.3/blender.crt")
sys.path.insert(0,str(out.parent/'序章 补气与山河·淡彩成片/制作/lib'))
import skia as sk,numpy as np,cv2,imageio_ffmpeg as ff
from PIL import Image
cv2.setNumThreads(1)
cache=functools.lru_cache
ink='143D3D';jade='216F66';red='AF3725';gold='FFDB8D';brown='93663D';paper='FCF6E8';light='FFFDF5'
fps=24
def sat(t):return min(1.,max(0.,t))
def ease(t):
 t=sat(t);return t*t*(3-2*t)
def mix(a,b,v):return a+(b-a)*v
def col(c,a=1):return (round(sat(a)*255)<<24)+int(c,16)
def pen(c,a=1,w=0):
 p=sk.Paint(AntiAlias=True)
 if isinstance(c,str):p.setColor(col(c,a))
 else:p.setShader(c);p.setAlphaf(sat(a))
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def grad(x,y,u,v,c,a,b):return sk.GradientShader.MakeLinear([(x,y),(u,v)],[col(c,a),col(c,b)])
def box(x,y,w,h,c=paper,a=1,r=0,st=0):C.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r,pen(c,a,st))
def dot(x,y,r,c,a=1,w=0):C.drawCircle(x,y,r,pen(c,a,w))
def ln(x,y,u,v,c,w=1,a=1):C.drawLine(x,y,u,v,pen(c,a,w))
def push(x=0,y=0,k=1,r=0):C.save();C.translate(x,y);C.rotate(r);C.scale(k,k)
def pop():C.restore()
def glow(x,y,r,c,a):
 if a>0:dot(x,y,r,sk.GradientShader.MakeRadial((x,y),r,[col(c,a),col(c,0)]))
def pt(x,y,a=1,r=3):
 if a<=.001:return
 glow(x,y,r*4.6,'FFB842',a*.7);dot(x,y,r+1.9,brown,a*.75);dot(x,y,r+1,gold,a);dot(x,y,r*.64,light,a);dot(x,y,r+4,gold,a*.79,.57)
def clip(x,y,r):
 C.save();p=sk.Path();p.addCircle(x,y,r);C.clipPath(p,doAntiAlias=True)
types={k:sk.Typeface.MakeFromFile('C:/Windows/Fonts/'+n) for k,n in dict(k='simkai.ttf',f='simfang.ttf',r='msyh.ttc',b='msyhbd.ttc',g='georgia.ttf',s='simsun.ttc').items()}
@cache(500)
def font(k,z):
 t=sk.Font(types[k],z);t.setSubpixel(True);t.setHinting(sk.FontHinting.kNone);return t
def txt(x,y,s,z=18,c=ink,k='k',a=1,align=0,b=.0):
 if a<=0 or not s:return
 f=font(k,z);x-=f.measureText(s)*(align+1)*.5;y+=.34*z
 C.drawString(s,x,y,f,pen(c,a))
 if b:C.drawString(s,x,y,f,pen(c,a,b))
def vtext(x,y,s,z=20,c=ink,k='k',a=1,sp=1.19):
 for j,h in enumerate(s):txt(x,y+j*z*sp,h,z,c,k,a,b=.37)
def seal(x,y,s='经络',z=10,a=1):
 box(x-z*.77,y-z*1.33,z*1.54,z*2.66,red,a,1.5)
 box(x-z*.77+1.4,y-z*1.33+1.4,z*1.54-2.8,z*2.66-2.8,paper,a*.93,1,.45)
 vtext(x,y-z*.54,s,z*.93,paper,'k',a)
def label(x,y,s,z=16,a=1,c=ink,fill=paper):
 w=font('k',z).measureText(s)+16
 box(x-w/2,y-z*.84,w,z*1.68,fill,a*.95,2.3);txt(x,y,s,z,c,a=a,b=.42)
def call(x,y,u,v,s,a=1,z=16,c=ink,mark=True):
 if a<=0:return
 w=font('k',z).measureText(s)+13;side=1 if u>x else -1
 ln(x,y,u-side*w*.45,v,c,.85,a);label(u,v,s,z,a,c)
 if mark:pt(x,y,a,2.6)
 else:dot(x,y,1.55,c,a)
def lead(s,h='',a=1,y=103,z=29):
 if h:txt(180,y-32,h,12,red,'f',a,b=.24)
 txt(180,y+5*(1-a),s,z,ink,'k',a,b=.72)
def linepath(seq,p=1,c=ink,w=2,a=1,dash=False,end=False):
 if p<=0 or a<=0:return
 pa=sk.Path();pa.moveTo(*seq[0])
 for t in seq[1:]:
  if len(t)==2:pa.lineTo(*t)
  elif len(t)==4:pa.quadTo(*t)
  else:pa.cubicTo(*t)
 m=sk.PathMeasure(pa,False);l=m.getLength()*sat(p)
 if l<=0:return
 q=sk.Path();m.getSegment(0,l,q,True)
 pp=pen(c,a,w)
 if dash:pp.setPathEffect(sk.DashPathEffect.Make([w*2.7,w*2.45],0))
 C.drawPath(q,pp)
 if end:
  (x,y),(dx,dy)=m.getPosTan(l)
  for b in (-1,1):ln(x,y,x-w*(dx*3+b*dy*1.6),y-w*(dy*3-b*dx*1.6),c,w,a)
def imgof(n):
 p=next(art.glob(f'{n:02}_*.png'));i=Image.open(p).convert('RGBA')
 if n==13:i=i.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 if n==14:return i
 if n in (31,33):
  back=Image.new('RGB',i.size,'#f9f2e3');back.paste(i,(0,0),i.getchannel('A'));i=back
 if n==31:i=i.crop((52,46,1099,1993)).resize((1152,2047))
 im=np.asarray(i.convert('RGB')).copy()
 mask=np.zeros(im.shape[:2],np.uint8)
 def wipe(pts,thick):
  cv2.polylines(mask,[np.int32(np.array(pts)*3.2)],False,255,round(thick*3.2))
 if n==10:
  wipe([(181,141),(181,208),(176,243),(159,272),(161,300),(176,311),(195,293),(195,267)],12)
  wipe([(194,269),(195,271)],21)
 if n==11:wipe([(185,204),(205,184),(219,184),(228,196),(233,229),(245,255),(262,320),(267,333),(280,343),(285,354)],11)
 if n==13:
  wipe([(198,155),(200,155)],16);wipe([(187,198),(188,198)],16)
  wipe([(232,161),(238,204),(253,247),(264,289),(275,326),(300,345)],10)
  wipe([(273,325),(276,346),(300,377)],9)
 if n==20:
  wipe([(126,358),(169,328),(211,299),(234,290)],9)
  wipe([(123,395),(151,265),(177,214),(220,166),(251,151),(265,84)],.01) if False else None
 if n in (23,25):
  wipe([(169,104),(183,106),(191,118),(194,143),(229,150),(247,158),(258,218),(270,257),(287,319),(301,336),(312,378)],10)
  if n==23:wipe([(166,106),(161,114),(176,120),(182,107)],10)
  else:wipe([(191,204),(206,182),(227,171),(238,181),(247,224),(267,271),(282,332),(309,350)],11)
 if n==29:
  wipe([(183,382),(181,383)],17);wipe([(251,352),(253,366)],21)
 if n in (23,25):
  # Source plates 09, 23, 25 share the same camera.
  clean=np.array(Image.open(next(art.glob('09_*.png'))).convert('RGB'))
  m=np.zeros_like(mask);m[:420,:]=255;m[:1300,756:]=255
  cv2.rectangle(m,(490,285),(980,675),255,-1)
  blend=cv2.GaussianBlur(m,(51,51),11).astype('float32')[:,:,None]/255
  im=np.uint8(clean*blend+im*(1-blend))
  return Image.fromarray(im)
 if n==13:
  mask[:]=0
  for x,y in [(198,155),(188,198),(232,161),(239,201),(255,221),(252,246),(257,271),(267,259),(264,289),(267,312),(276,308),(277,346),(300,346)]:
   cv2.circle(mask,(round(x*3.2),round(y*3.2)),13,255,-1)
  wipe([(232,160),(239,202),(252,246),(257,271),(263,290),(270,313),(275,329),(292,338),(301,347)],3)
  wipe([(274,326),(277,347),(294,360),(301,377)],3)
 if n in (10,11,13,20,23,25,29):
  if n in (10,11):mask=cv2.dilate(mask,np.ones((11,11),np.uint8))
  if n==11:mask[1005:]=0
  if n==13:
   mask[1085:]=0
   wipe([(277,346),(277,346)],6)
   wipe([(300,346),(300,346)],4.5)
  im=cv2.inpaint(im,mask,6,cv2.INPAINT_TELEA)
  blend=cv2.GaussianBlur(mask,(31,31),6).astype('float32')[:,:,None]/255
  im=np.uint8(im*(1-blend)+cv2.GaussianBlur(im,(41,41),9)*blend)
 if n==13:
  g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)
  im=cv2.addWeighted(cv2.cvtColor(g,cv2.COLOR_GRAY2RGB),.75,im,.25,0)
 return Image.fromarray(im)
@cache(8)
def img(n):
 i=imgof(n)
 if n==14:return sk.Image.fromarray(np.array(i),colorType=sk.ColorType.kRGBA_8888_ColorType)
 ar=cv2.cvtColor(np.asarray(i),cv2.COLOR_RGB2BGRA)
 return sk.Image.fromarray(ar,colorType=sk.ColorType.kBGRA_8888_ColorType,alphaType=sk.AlphaType.kOpaque_AlphaType)
sample=sk.SamplingOptions(sk.FilterMode.kLinear)
def pic(n,x=180,y=320,k=1,u=180,v=320,a=1):
 im=img(n);r=sk.Rect.MakeXYWH(u-x*k,v-y*k,360*k,640*k)
 if a>.999:C.drawImageRect(im,r,sample)
 elif a>0:C.drawImageRect(im,r,sample,pen(light,a))
def view(n,x,y,k,u=180,v=300):
 dx=min(0,max(360-360*k,u-x*k));dy=min(0,max(640-640*k,v-y*k))
 pic(n,0,0,k,dx,dy);return lambda x,y:(dx+x*k,dy+y*k)
def disc(n,x,y,k,u,v,r):
 clip(u,v,r);pic(n,x,y,k,u,v);pop();dot(u,v,r,brown,.79,.7);dot(u,v,r+4,brown,.5,.52)
def wash(a=.93):
 box(0,0,360,202,grad(0,35,0,202,'FAF4E8',a,0))
def note(s,y=472,c=ink):
 label(180,y,s,13,1,c)
def mark(tag):
 w=font('r',10.8).measureText(tag)+18;box(339-w,60,w,20,ink,.91,10);txt(339-w/2,70,tag,10.8,paper,'r')
def banner(n):
 box(0,0,360,73,grad(0,25,0,73,paper,.92,0))
 seal(29,32,'经络',9.7);txt(46,32,'经 络 就 在 身 边',11.6,ink,'r',align=-1)
 txt(337,32,'01    /    手 太 阴 肺 经',10.9,ink,'r',align=1)
 ln(22,51,338,51,brown,.53,.58)
 if n in [3,4,6,7,8,9]:
  txt(180,588,'中医文化图解   ·   示意图不作取穴依据',10.2,ink,'r')
def bottom(n):
 box(0,458,360,182,grad(0,458,0,582,'FBF5E9',0,.96))
 box(0,582,360,58,'FBF5E9',.96)
def book(n,rows,src,pr,accent='',foot='',z=25):
 pic(n,180,320,1.05+pr*.037)
 box(0,0,360,640,ink,.16)
 h=max(len(s) for s in rows);w=268
 top=119;bottom=459
 box(50,125,w,340,ink,.19,3);box(46,119,w,340,paper,.943,2)
 box(55,128,250,322,brown,.68,.8,.65)
 ln(263,128,263,450,brown,.77,.62)
 vtext(284,155,src,15,red,'k')
 seal(282,419,'节选',12)
 j=0;N=sum(map(len,rows))
 for i,s in enumerate(rows):
  x=159+(len(rows)-1-2*i)*min(25,98/len(rows))
  for m,ch in enumerate(s):
   y=286+(m-(len(s)-1)*.5)*z*1.2
   a=.09+.91*ease(pr*(N+1)-j)
   if ch in accent:box(x-z*.56,y-z*.56,z*1.12,z*1.12,gold,a*.37,2)
   txt(x,y,ch,z,red if ch in accent else ink,a=a,b=.56)
   j+=1
 if foot:note(foot,481)
def render(j,t,sc=3):
 global C
 sh=shots[j];n=sh['scene'];a,b=sh['a'],sh['b'];e=t-a;dur=b-a;u=sat(e/dur)
 arr=np.empty((640*sc,360*sc,4),np.uint8)
 surf=sk.Surface(arr,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType);C=surf.getCanvas();C.scale(sc,sc)
 C.clear(col(paper))
 scene(j,e,u,t)
 bottom(n)
 if j!=71:banner(n)
 if j==1:box(0,0,360,640,paper,1-ease(e/.4))
 elif j==83:box(0,0,360,640,'000000',ease((e-3.03)/.86))
 if j>1 and shots[j-1]['scene']!=n:box(0,0,360,640,paper,1-ease(e/.36))
 if j<83 and shots[j+1]['scene']!=n:box(0,0,360,640,paper,1-ease((dur-e)/.32))
 return arr
def movie(n):
 st=time.time();f=d/f'场{n:02}.mp4'
 cmd=[ff.get_ffmpeg_exe(),'-y','-nostdin','-loglevel','error','-f','rawvideo','-s','1080x1920','-pix_fmt','bgra','-r',str(fps),'-i','-','-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','veryfast','-crf','16','-threads','3','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-video_track_timescale','24000',str(f)]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for sh in shots[1:]:
  if sh['scene']!=n:continue
  for i in range(round(sh['a']*fps),round(sh['b']*fps)):
   p.stdin.write(memoryview(render(sh['j'],i/fps)))
  print(n,sh['j'],round(time.time()-st,1),flush=True)
 p.stdin.close();assert p.wait()==0
def preview(start,stop,cols=5,frac=.79):
 g=Image.new('RGB',(cols*234,math.ceil((stop-start+1)/cols)*416),'#EEE5D4')
 for k,j in enumerate(range(start,stop+1)):
  sh=shots[j];a=render(j,mix(sh['a'],sh['b'],frac),2)
  g.paste(Image.fromarray(cv2.cvtColor(cv2.resize(a,(234,416),interpolation=cv2.INTER_AREA),cv2.COLOR_BGRA2RGB)),(234*(k%cols),416*(k//cols)))
 g.save(d/f'{start}.jpg',quality=93)
def scene(j,e,u,t):
 f=lambda wait=0,d=.62:ease((e-wait)/d)
 p=ease(u)
 if j==1:
  pic(1,205,260,1.02+p*.055,205,260)
  txt(27,92,'第 01 期',13,red,'f',f(.1),-1,.22)
  txt(23,134,'手太阴肺经',37,ink,'k',f(.35),-1,.88)
  txt(24,173,'肺气通于鼻，',18,ink,'k',f(2.25),-1,.35)
  txt(24,200,'为什么鼻旁没有肺经穴？',16,ink,'k',f(3.16),-1,.35)
  if e>4:label(255,464,'经络就在身边',16,f(4),paper,ink)
 elif j==2:view(1,213,267,2.23+.12*p)
 elif j==3 or j==70:
  view(2,154,212,1.26+.06*p,170,254)
  if j==3:
   label(154,407,'鼻旁   0   个肺经穴',22,f(.45),paper,ink)
 elif j in [4,65]:
  view(30,194,238,(1.65 if j==4 else 1.29)+.065*p,184,267);wash()
  lead('穴位都在哪儿？' if j==4 else '那肺经和鼻子呢？','',f(.05),106,25)
 elif j==5:
  v=view(3,174+31*p,273+27*p,1.65,167,297)
  linepath([v(159,216),v(185,221),v(189,266),v(207,318)],f(.16,3.7),ink,1.62)
  wash();lead('从胸前到拇指','沿 线 看',f(),99,23)
 elif j==6:
  v=view(4,173,270,1.85+.15*p,180,300)
  call(*v(174,270),251,193,'少商',f(.36),20,ink,False)
  note('拇指桡侧 · 指甲根角旁')
 elif j==7:
  pic(28);disc(2,149,204,1.05,93,263,71);disc(4,174,270,1.05,267,263,71)
  txt(93,366,'鼻翼旁',19);txt(267,366,'拇指端',19)
  ln(151,320,174,320,brown,.8);ln(186,320,209,320,brown,.8)
  txt(180,132,'肺气通于鼻',32,ink,a=f(.12),b=.81)
  box(0,190,360,220,paper,.46*f(5.1))
  txt(180,436,'两套话',35,red,a=f(5.8),b=.87)
 elif j==8:view(5,192,240,1.03+.078*p,185,246)
 elif j in [9,12,13,47]:
  pic({9:6,12:7,13:7,47:21}[j],180,320,1.045)
  box(0,0,360,640,paper,.18)
  dot(180,278,122,paper,.94);dot(180,278,116,brown,.58,.62)
  push();C.clipRect(sk.Rect.MakeXYWH(113,201,134,125*(1 if j==13 else f(.08,.97))))
  txt(180,260,'窍' if j==9 else '支' if j==47 else '路',90,ink,b=1.2);pop()
  if j in (12,13):
   linepath([(91,341),(129,304,164,364,208,335),(232,318,251,322,266,316)],1 if j==13 else f(.66,2.7),jade,1.8)
   if j==13:
    for k,(x,y) in enumerate([(91,341),(151,334),(208,335),(266,316)]):pt(x,y,f(.06+.43*k))
  if j==9:
   txt(180,338,'肺  →  鼻',20,red,'k',f(1),b=.65);label(180,444,'《素问》 在窍为鼻',16,f(1.3))
  elif j!=47:label(180,444,'经脉走向  ·  经穴归属',16,1 if j==13 else f(1.3))
 elif j==10:book(6,['肺气通于鼻','鼻和则知香臭矣'],'难经·三十七难',f(.18,3.3),'鼻')
 elif j==11:
  view(2,158,218,1.27,180,277);view(1,206,255,1.81,180,239) if e>2.15 else None
  wash();lead('讲的是功能联系','肺 与 鼻',f(.45),115,24)
 elif j==14:
  v=view(8,118,211,1.27+.39*p,183,238)
  x,y=v(119,185)
  dot(x,y,13+5*sin(pi*u),red,.46*(1-f(5)),.72)
  label(x+53,y-6,'？',30,f(.18)*(1-f(5.3)),red)
  label(180,432,'这条路，为什么不上脸？',21,f(3.27))
 elif 15<=j<=19:
  if j==15:v=view(9,180,320,1.003+.09*p)
  elif j==16:v=view(9,180,mix(320,231,p),mix(1.093,2.56,p),180,300)
  else:v=view(10,180,{17:231+10*p,18:241-18*p,19:223}[j],2.26)
  x,y=v(188,240)
  a=f(.18,1.4) if j==15 else 1
  for l in range(8):glow(x+19*sin(l*2.9),y+11*cos(l*4.6),a*(39+14*sin(l)),jade,.13*a)
  if j==16:call(x,y,88,307,'中焦',f(.44),20,ink,False)
  if j>=17:
   path1=[v(189,236),(*v(196,267),*v(200,302),*v(174,305)),(*v(152,301),*v(157,267),*v(170,251))]
   linepath(path1,f(0,2) if j==17 else 1,ink,2.7)
   if j==17:call(*v(188,299),269,385,'大肠',f(.71),17,ink,False)
   if j>=18:
    a=f(0,2.76) if j==18 else 1
    linepath([v(170,251),(*v(182,225),*v(169,205),*v(184,189))],a,ink,2.7)
    if j==18:
     linepath([v(148,211),(*v(180,199),*v(216,211))],f(1),brown,1,.9,True)
     call(*v(170,250),77,388,'胃口',f(.1),17,ink,False);label(294,310,'膈',16,f(1.2))
    if j==19:
     glow(*v(184,189),64+14*sin(pi*u),jade,.57);call(*v(184,189),89,201,'肺',f(),20,ink,False)
  wash();lead(['起于中焦','中焦是一片范围','下络大肠','还循胃口，上膈','属肺'][j-15],'《灵枢 · 经脉》',1,109,23)
  mark('左');note('体内循行示意 · 中焦为功能范围')
 elif 20<=j<=22:
  v=view(11,198+18*p if j==20 else 216,188 if j==20 else 215+43*p if j==21 else 278+18*p,2.08 if j==20 else 1.81 if j==21 else 2.01,159,274)
  path1=[v(184,185),(*v(194,153),*v(234,166),*v(231,196)),v(246,248),v(264,319),v(269,330),v(279,337),v(284,350)]
  linepath(path1,[.28*f(.6,2.7),.28+.25*p,.53+.47*f(.22,7.6)][j-20],ink,2.5)
  wash();lead(['从肺系横出腋下','沿上臂内侧下行','入寸口，出大指之端'][j-20],'手 太 阴 肺 经',1,111,23)
  if j==20:call(*v(231,196),268,206,'腋下',f(2),15,ink,False)
  if j==21:call(*v(237,220),105,259,'臑  nào',f(2),19,ink,False)
  if j==22:
   call(*v(246,247),125,205,'肘中',f(.2),15,ink,False)
   call(*v(264,319),167,374,'寸口',f(2.6),17,ink,False)
  mark('左')
 elif j==23:
  pic(12);wash();mark('左 · 掌面');lead('拇指根下的隆起','循 鱼 际',1,117,22)
  linepath([(259,464),(186,439,190,334,255,317),(309,303,342,383,299,436),(285,456,273,461,259,464)],f(.08,1.61),gold,2.2)
  call(250,376,111,387,'手鱼',f(1.1),20,ink,False)
 elif j==24:
  v=view(4,178,253,1.67+.09*p,184,262);wash();mark('左 · 手背')
  lead('出大指之端','手 太 阴 肺 经',1,114,25)
  call(*v(174,270),259,221,'少商',f(.54),18,ink,False)
 elif 25<=j<=32:
  z,x,y={25:(1.6,202,239),26:(3.22,210,181),27:(2.92,243,220),28:(3.2,260,286),29:(3.48,272,318),30:(1.64,218,242),31:(1.21-.21*p,180,320),32:(1,180,320)}[j]
  v=view(13,x,y,z,164,284)
  lu=[(209,178),(213,159),(236,196),(241,214),(252,247),(263,286),(270,307),(273,316),(275,325),(288,337),(300,346)]
  names='中府 云门 天府 侠白 尺泽 孔最 列缺 经渠 太渊 鱼际 少商'.split()
  # Keep header outside the arm study
  end=[1,2,5,8,10,11,11,11][j-25]
  start=[0,0,2,5,8,10,11,11][j-25]
  path1=[v(*lu[0]),v(*lu[1]),(*v(230,160),*v(*lu[2]))]+[v(*q) for q in lu[3:]]
  linepath(path1,f(0,1.7) if j==25 else 1,ink,1.94)
  moments={26:[.25,1.33],27:[.15,.85,1.86],28:[.13,.7,1.39],29:[.11,1.25]}
  anchors={26:[(81,318),(249,173)],27:[(89,182),(271,251),(101,387)],28:[(81,225),(254,284),(100,395)],29:[(100,243),(174,419)]}
  for m,(xx,yy) in enumerate(lu[:end]):
   x0,y0=v(xx,yy)
   a=1 if m<start else f(moments.get(j,[.16])[m-start],.38)
   if j in anchors and start<=m:
    call(x0,y0,*anchors[j][m-start],names[m]+'  LU'+str(m+1),a,14)
   elif 40<y0<480:pt(x0,y0,a,2.15 if j>=30 else 2.55)
  if j<=30:
   wash();mark('左')
   lead(['一侧十一穴','胸前 · 两穴','上臂与肘窝','前臂 · 三穴','手腕与手掌','从胸前到拇指'][j-25],'手 太 阴 肺 经',1,111,24)
   if j==26:label(89,357,'肺之募穴',14,f(2.32),red)
   if j==28:label(254,314,'络穴',13,f(1.19),red)
   if j==30:
    call(*v(*lu[10]),224,442,'少商  LU11',f(.2),14)
    box(308,161,34,174,paper,f(1.48)*.9,2);vtext(325,183,'一侧十一穴',24,red,a=f(1.48))
    for point in lu:glow(*v(*point),10,gold,.7*sin(pi*f(1.8,1.3)))
  else:
   if j==32:box(0,0,360,166,grad(0,118,0,165,ink,.56,0),f(0,1.1))
   mark('左')
   clip(70,129,42);box(26,85,88,88,paper)
   C.drawImageRect(img(14),sk.Rect.MakeXYWH(4,36,132,176),sample);pop()
   dot(70,129,42,brown,.7,.7);label(74,203,'鼻旁无肺经穴',13)
   label(180,462,'手太阴 · 体表段',16)
 elif 33<=j<=37:
  pic(15,180,320,1.08);box(0,0,360,640,ink,.19)
  for side,x in enumerate([94,266]):
   box(x-76,143,152,276,paper,.97,2);box(x-70,149,140,264,brown,.54,1,.68)
   a=0 if j<34+side else f() if j==34+side else 1
   txt(x,187,['起于中焦','肺出于少商'][side],22,ink,a=a,b=.52)
   if side==0 and a:
    clip(94,285,60);pic(9,180,216,.68,94,285,a);glow(97,302,24,jade,.8*a);pop()
   if side==1:
    for k in range(5):
     x0=250+7*k;y0=229+27*k
     if k:ln(x0-7,y0-27,x0,y0,jade,1.2,a)
     pt(x0,y0,a)
    txt(302,228,'拇指',12,ink,a=a);txt(300,343,'肘',12,ink,a=a)
   txt(x,383,('问脉' if not side else '问气') if j==37 else ('《经脉》' if not side else '《本输》'),20 if j==37 else 15,red,a=a,b=.34)
  seal(180,272,'灵枢',11)
  if j>=36:label(180,99,'同一条经，两个开头？',22+2*sin(pi*f(.2,2.4)) if j==36 else 22,f() if j==36 else 1)
  if j==37:label(180,466,'脉从哪起   ·   气从哪出',18,f(.74))
 elif j==38:
  pic(28);pic(16,180,320,.785,180,273);lead('五输穴','',1,80,23)
  for k,(name,typ) in enumerate(zip(['少商','鱼际','太渊','经渠','尺泽'],'井荥输经合')):
   y=119+76.22*k;a=f(.16+.61*k,.51)
   txt(151,y,name,23,ink,a=a,align=-1,b=.52);txt(232,y,typ,24,red,a=f(3.3+.28*k,.44),b=.5)
   if k==1:txt(285,y,'xíng',13,ink,'r',f(4.11))
 elif j==39:
  view(17,193,210,1.14+.08*p,208,270)
  label(105,246,'少商',21,f(.25));label(105,293,'井',28,f(.93),paper,red)
  label(180,439,'《灵枢》所出为井',17,f(1.84))
 elif j==40:book(6,['手之三阴','从藏走手'],'灵枢·逆顺肥瘦',f(.3,4),'手')
 elif j in (41,42):
  pic(9,180,222,1.21,155,245)
  if j==41:
   for k in range(3):
    x=269+6*k
    linepath([(183+6*k,210+11*k),(230,151+k*18,238+6*k,266,249+5*k,300),(x,376),(x+3+4*k,425-4*k)],f(.24+.15*k,3.92),ink,1.75,1,False,True)
   disc(18,180,307,.35,66,241,33)
  else:
   for k in range(3):
    x=296-7*k
    linepath([(x,423),(x-21,316),(x-47,148,197,193,178+7*k,143),(157+7*k,101)],f(.1+.1*k,3.15),red,1.88,1,False,True)
  label(64,116,'手三阴' if j==41 else '手三阳',19);label(64,150,'从藏走手' if j==41 else '从手走头',17,1,red);mark('左')
  note('只示方向 · 不作具体路线')
 elif j==43:book(6,['人头者','诸阳之会也'],'难经·四十七难',f(.2,3),'阳')
 elif j==44:
  view(19,179,160,1.71,180,225);wash();lead('至颈、胸中而还','《难经 · 四十七难》',1,108,22);mark('左')
  for k in range(3):
   x=156+25*k;linepath([(x,351),(x-24,170+18*k,x+19,186+k*18),(x+22,202+k*18)],f(.1,1.67),ink,1.86,1,False,True)
 elif j==45:
  pic(31);lead('两种走向','《难经》中的概括',1,126,27)
  for k in range(2):
   x=94+172*k;disc(9,181,115,.81,x,273,74)
   a=f(.06+.32*k,1.66)
   linepath([(x+45,318),(x+46,294,x+15,302,x+14,284),(x+11,266,x+10,250)] if k else [(x+46,327),(x+38,277,x+8,286,x+4,314)],a,red if k else ink,2,1,False,True)
   txt(x,389,'手阳经' if k else '手阴经',22,red if k else ink,b=.63)
   txt(x,429,'上行头面' if k else '向手走',16,ink)
  mark('左')
 elif j in (46,49,50,54):
  v=view(20,180,302,1.06+.032*p,180,307)
  arm=[v(167,446),v(180,397),(*v(195,343),*v(238,312)),v(254,277),v(273,218)]
  branch=[v(166,462),(*v(177,395),*v(194,324),*v(202,282)),(*v(213,240),*v(200,153),*v(192,132))]
  if j!=54:
   if j==46:glow(*v(273,218),15,gold,.65*f(1.65))
   else:
    linepath(branch,.54*p if j==49 else .54+.46*p,jade,2.65,1,True)
    call(*v(166,462),80,432,'腕后分支',f(.2),14,ink,False)
    if j==50:
     pt(*v(192,132),f(3.02),3.1);call(*v(192,132),269,129,'食指',f(2.91),15,ink,False)
   if j==46:
    label(174,427,'只看手三阴与手三阳的方向',14,1-f(2.62))
    call(*v(274,218),280,161,'拇指端',f(3.21),15,ink,False)
   if j==49:label(80,145,'支脉',21,f(.4))
  else:
   x,y=v(194,199);C.drawOval(sk.Rect.MakeXYWH(x-34,y-97,67,190),pen(gold,.95,2.25));label(109,357,'次指＝食指',19,f(.12))
  mark('左 · 掌面')
 elif j==48:book(21,['其支者','从腕后直出','次指内廉出其端'],'灵枢·经脉',f(.07,2.6),'次指')
 elif j in (51,79):
  pic(31)
  lead('支脉与络脉' if j==51 else '鼻旁为什么没有肺经穴？','分 开 来 看' if j==51 else '回 到 开 头',1,128,24)
  ln(181,188,181,442,brown,.8,.58)
  for i,x in enumerate([95,264]):
   a=f(.21+.46*i)
   txt(x,242,('支络' if j==51 else '窍路')[i],66,[ink,red][i],a=a,b=1.1)
   if j==51:linepath([(x-48,324),(x+48,324)],a,[jade,red][i],2,1,i==0)
   txt(x,379 if j==51 else 345,(['腕后分支','络脉'] if j==51 else ['讲功能联系','讲循行走向'])[i],18,ink,a=a,b=.39)
  if j==51:note('两个概念，分别理解',466)
 elif j==52:
  pic(21,180,320,1+.045*p);label(180,198,'翻到《经脉》下一段',19,f(.65))
 elif j==53:book(21,['大肠手阳明之脉','起于大指次指之端'],'灵枢·经脉',f(.12,2.44),'大指次',z=23)
 elif j==55:
  pic(22);wash();mark('左 · 指端')
  lead('交在食指尖','换 经',1,111,26)
  glow(99,311,29,gold,.5*f(0,1))
  linepath([(99,311),(175,282)],f(1.03,1.26),red,1.25)
  glow(99,311,22,gold,.7*sin(pi*f(.83,1.48)))
  label(101,415,'手太阴',17,1,paper,ink);label(248,415,'手阳明',17,f(1.22),paper,red)
 elif j==56:book(6,['阳明与太阴','为表里','是为手之阴阳也'],'素问·血气形志',f(.1,3.02),'表里','手阳明 · 手太阴',23)
 elif j in (57,58,59,61,62):
  if j==57:v=view(23,186,215,1.36+.13*p,157,287)
  elif j in (58,59):v=view(23,174,112,3.86+.12*p,168,267)
  elif j==61:v=view(25,180,268,1.012+.075*p,180,296)
  else:v=view(25,287,347-8*p,2.04+1.22*p,180,220)
  route=[v(305,378),v(297,345),v(288,323),v(269,248),(*v(252,205),*v(264,154),*v(219,150)),v(205,150)]
  neck=[v(205,150),(*v(191,148),*v(192,132),*v(192,116)),(*v(191,105),*v(177,116),*v(169,120))]
  lip=[v(169,120),(*v(158,117),*v(175,113),*v(165,107)),v(159,103)]
  if j in (61,62):
   a=f(.2,1.89) if j==61 else 1
   linepath([v(208,174),v(212,157),(*v(228,171),*v(234,203),*v(252,249)),v(281,321),v(293,338),v(309,348)],a,ink,2.43)
   linepath([v(276,308),v(291,339),v(305,378)],f(1.88,1) if j==61 else 1,ink,2.38,1,True)
  linepath(route,f(.14,3.47) if j==57 else f(2.79,1.76) if j==61 else 1,red,2.48)
  if j!=57:linepath(neck,f(.05,1.67) if j==58 else f(4.52,.64) if j==61 else 1,red,2.25)
  if j in (59,61,62):linepath(lip,f(.1,1.5) if j==59 else f(5.1,.48) if j==61 else 1,red,2.16)
  if j==57:
   call(*v(205,150),79,198,'缺盆',f(3.4),16,red,False);label(107,405,'食指 → 肩',16)
  if j==58:call(*v(169,120),87,330,'下齿',f(1.05),16,red,False)
  if j==59:label(180,436,'还出挟口，交人中',18,f(.24))
  if j in (61,62):
   label(90,422,'手太阴肺经',15,1,paper,ink);label(264,422,'手阳明大肠经',15,f(2.7) if j==61 else 1,paper,red)
   note('两经相接的示意 · 功能联系另说',470)
  else:
   wash();lead(['循臂外侧上肩','上颈，贯颊，入下齿','挟口，交人中'][j-57],'手 阳 明 大 肠 经',1,108,22)
  mark('左侧起 · 面部交叉' if j in (59,61) else '左')
 elif j in [60,64]:
  v=view(24,164,204,1.5+.12*p,175,266)
  x,y=v(161,178)
  wash();lead('上挟鼻孔' if j==60 else '迎香属大肠经','手 阳 明 大 肠 经',1,108,23)
  call(x,y,78,310,'迎香',f(.92 if j==60 else .16),19,red,False)
  label(86,351,'手阳明  LI20',14,f(2.14 if j==60 else .36),paper,red)
  if j==60:note('两侧在口鼻之间交叉',456)
 elif j==63:
  pic(5,180,320,1.09+.04*p)
  wash();lead('看穴位落在哪条经上','看 线 认 穴',f(.16),115,22)
  for i,(x,y,name) in enumerate([(199,252,'手太阴肺经'),(142,212,'手阳明大肠经')]):
   a=f(1.58+i*2.14,1.2)
   call(x,y,[273,84][i],[326,266][i],name,a,14,[ink,red][i])
  label(180,418,'以经穴的归属为例',15,f(6.6))
 elif j==66:
  book(26,['鼻塞不知香臭','迎香上星风门'],'针灸大成·卷七',f(.06,3.73),'迎香上星风门','古籍记载 · 不作治疗建议',25)
 elif j==67:
  pic(26);box(0,0,360,640,ink,.25)
  box(33,107,294,307,paper,.96,2)
  txt(180,144,'《针灸大成》卷七',15,red);txt(180,204,'鼻流清涕',27,ink,b=.64)
  for i,name in enumerate(['神庭','肺俞','太渊','三里']):txt(83+64*i,252,name,20,red if i==2 else ink,a=f(.3+i*.34),b=.5)
  disc(29,243,364,1.38,180,364,68);glow(192,366,18,gold,f(1.81))
  note('古籍记载 · 不作治疗建议',465)
 elif j==68:
  book(27,['肚腹三里留','腰背委中求','头项寻列缺','面口合谷收'],'四总穴歌',f(.02,1.38),'头项寻列缺','《针灸大成》卷四',22)
  C.drawOval(sk.Rect.MakeXYWH(117,204,36,164),pen(red,f(1.1),1.2))
 elif j==69:
  v=view(13,259,302,2.96,169,300)
  linepath([v(243,216),v(254,247),v(264,288),v(270,307),v(275,325),v(288,337),v(300,346)],1,ink,2)
  call(*v(270,307),105,263,'列缺',f(),18)
  call(*v(275,325),271,324,'太渊',f(.7),18)
  wash();lead('列缺 · 肺经的络穴','古 籍 中 的 联 系',1,110,21)
  mark('左');note('传统理论表述 · 不代表疗效',461)
  linepath([v(300,346),v(288,337),v(275,325),v(270,307),v(264,288),v(254,247),v(243,216)],f(2.7,2.4),gold,1.27)
 elif j==71:
  pic(28)
  txt(180,249,'长期鼻塞 · 单侧加重 · 带血',23,ink,a=f(.02),b=.52)
  txt(180,305,'脸胀发热，先去医院查因',24,red,a=f(.55),b=.68)
 elif j==72:
  view(2,153,217,1.26,170,250);box(0,0,360,640,paper,f(.25,1.27))
  if e>1.45:txt(180,286,'先查明原因',27,ink,a=f(1.45),b=.54)
 elif j in (73,77):
  v=view(30,94,425,(1.61+.09*p if j==73 else 1.48-.45*p),162,355)
  if j==77:glow(*v(131,441),21,gold,.65*sin(pi*f(.8,3)))
  mark('右 · 掌面')
  if j==73:label(108,146,'掌心向上，看手腕',20,f(.34))
  else:label(73,161,'只看，不按',20,f(.7))
 elif j==74:book(6,['肺朝百脉','气口成寸以决死生'],'素问·经脉别论',f(.06,2.98),'脉寸',z=22)
 elif j in (75,76):
  push(360,0);C.scale(-1,1)
  v=view(29,207,330,1.64+.05*p if j==75 else 2.05+.08*p,197,280)
  pop()
  def wrist(x,y):
   a,b=v(x,y);return 360-a,b
  a,b=wrist(244,355);x,y=wrist(267,382)
  linepath([wrist(307,433),(x,y),(a,b),wrist(219,324)],1,ink,1.7,.91)
  glow(a,b,28,gold,.61+.26*sin(pi*p))
  call(a,b,216,260,'太渊',f(.2) if j==75 else 1,17)
  if j==75:call(x,y,135,427,'经渠',f(1.34),17)
  else:label(219,299,'脉会',15,f(.32),red)
  wash();lead('寸口','手 太 阴 肺 经',1,117,28);mark('右 · 掌面')
  note('腕部范围示意 · 只看不按',472)
 elif j==78:
  pic(28);lead('鼻旁为什么没有肺经穴？','回 到 开 头',f(.14),130,23)
  disc(8,118,185,1.24,93,286,73)
  push(360,0);C.scale(-1,1);disc(29,244,355,1.48,93,286,73);pop()
  glow(267,286,30,gold,f(.74));pt(267,286,f(.77))
  txt(93,398,'鼻旁',20);txt(267,398,'寸口',20)
  mark('右 · 掌面')
 elif j==80:
  pic(32,180,320,1.03+.03*p)
  box(0,0,360,441,grad(0,88,0,405,paper,.95,0))
  for i,(k,s) in enumerate([('窍','讲联系'),('路','讲走向'),('穴','跟着线走')]):
   y=111+54*i;a=f(.77+1.12*i)
   txt(54,y,k,30,red,a=a,b=.81);ln(79,y,98,y,brown,.8,a)
   txt(112,y,s,24,ink,'k',a,-1,.61)
 elif j==81:
  pic(32,131,278,1.98,171,281);pic(24,161,178,1.64,171,281,p)
  glow(171,281,32,gold,.35+.55*sin(pi*u))
  label(180,437,'从食指开始',20,f(.69))
 elif j==82:
  pic(22);wash()
  lead('手阳明大肠经','下 一 期',f(.14),118,31)
  linepath([(100,312),(167,291,212,237,239,194)],f(.71,2.93),red,1.84,1,True,True)
  label(180,435,'食指   →   下牙   →   鼻旁',17,f(1.3))
 elif j==83:
  pic(33)
  txt(27,129,'第 01 期',14,red,'f',1,-1,.24)
  txt(21,173,'手太阴肺经',33,ink,'k',1,-1,.78)
  txt(25,217,'先看线，再说话。',18,ink,'k',f(.45),-1,.3)
 else:raise ValueError(j)


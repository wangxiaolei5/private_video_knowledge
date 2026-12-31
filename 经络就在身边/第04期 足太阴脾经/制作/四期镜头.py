import 四期绘图 as g
from 四期绘图 import *
from PIL import ImageFilter
import bisect

from 四期时间 import *
names='体内_属脾络胃 体内_支者注心中 内外两线并置 内踝_三阴交段 双线交叉_八寸 复用_人偶_胸腹起墨 大腿内侧底图 字卡_三阴交足三阴之会 字卡_下一期心经 字卡_二十一穴 字卡_各写一半 字卡_属脾络胃 字卡_心在窍为舌 字卡_怀孕不要自己按 字卡_脾之大络名曰大包 字卡_连舌本散舌下 小腿内侧底图 手按内踝 手贴侧胸 提示条_怀孕不要自己按 洗脚盆抬脚 热粥_白气 胸胁_五穴 胸胁一片_大包 腹段_五穴 膝股_三穴 足内侧_四穴 足内侧底图 镜前伸舌'.split()
a0='FCF3DA';rust='9C3121';tan='936A3F'
@cache(9)
def plate(n):
 im=Image.open(arts/(names[n]+'.png')).convert('RGBA')
 return sk.Image.fromarray(np.asarray(im),colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
def put(n,x,y,w,h,a=1):
 if a>.001:g.C.drawImageRect(plate(n),sk.Rect.MakeXYWH(x,y,w,h),sample,pen(light,a))
def crop(n,k=1,x=180,y=320,u=180,v=320,a=1):
 dx=max(360-360*k,min(0,u-x*k));dy=max(640-640*k,min(0,v-y*k))
 put(n,dx,dy,360*k,640*k,a)
 return lambda i,j:(dx+i*k/3.2,dy+j*k/3.2)
def piece(n,rect,x,y,w,h,a=1):
 x1,y1,x2,y2=rect
 g.C.drawImageRect(plate(n),sk.Rect.MakeLTRB(x1,y1,x2,y2),sk.Rect.MakeXYWH(x,y,w,h),sample,pen(light,a))
 return lambda i,j:(x+(i-x1)*w/(x2-x1),y+(j-y1)*h/(y2-y1))
def framebg():
 box(0,0,360,640,a0)
 box(17,62,326,423,tan,.46,.8,.65)
 box(20,65,320,417,tan,.21,.8,.5)
def soft(y=174):
 box(0,0,360,y,grad(0,52,0,y,paper,.95,0))
def title(s,h='',y=115,z=25,a=1):
 if h:txt(180,y-29,h,12,rust,'r',a)
 txt(180,y,s,z,ink,'k',a,b=.65)
def note(s,y=446,z=15,c=ink,a=1):
 w=font('k',z).measureText(s)+27
 box(180-w/2,y-16,w,32,paper,.945*a,2);txt(180,y,s,z,c,'k',a,b=.45)
def spark(x,y,age,r=3.4,steady=.14):
 a=ease(age/.35)
 dot(x,y,r+.8,tan,steady);dot(x,y,r,gold,steady)
 pt(x,y,a,r)
 if 0<age<1:dot(x,y,r+4+ease(age)*14,rust,.77*math.sin(pi*age),1)
def tag(x,y,s,age,z=16):
 a=ease((age-.08)/.32)
 w=font('k',z).measureText(s)+13
 box(x-w/2,y-13,w,26,paper,.95*a,2)
 txt(x,y,s,z,ink,a=a,b=.46)
def nameat(x,y,xx,yy,name,age,r=3.3,z=16):
 a=ease((age-.06)/.33)
 offset=(1 if xx>x else -1)*(z*len(name)*.5+6)
 if abs(xx-x)>abs(offset)+8:
  ln(x,y,xx-offset,yy,tan,.67,.88*a)
 tag(xx,yy,name,age,z);spark(x,y,age,r)
def steam(cx,cy,t,mag=1):
 for i in range(8):
  p=(t*.255+i*.128)%1;y=cy-p*155*mag
  x=cx+(sin(p*6.4+2.3*i)+.5*cos(p*11+t))*13*mag
  glow(x,y,(15+29*p)*mag,'FFFFF6',.265*math.sin(p*pi))
 for i in range(3):
  p=(t*.245+i/3)%1
  path=[(cx+mag*(sin(z*.065+t*1.5+i*2)*9+7*(i-1)),cy-z*mag) for z in np.linspace(10+92*p,54+92*p,34)]
  linepath(path,1,light,2.1*mag,.17*math.sin(p*pi))

def chrome(j,t):
 box(0,0,360,75,grad(0,34,0,75,paper,.99,0))
 seal(29,32,'经络',9.6);txt(46,32,'经 络 就 在 身 边',11.5,ink,'r',align=-1)
 txt(337,32,'04    /    足 太 阴 脾 经',11.15,ink,'r',align=1)
 ln(22,51,338,51,tan,.53,.62)
 box(0,475,360,165,grad(0,475,0,518,paper,0,1))
 for a,b,s,i in subs:
  if a<=t<b:
   txt(180,534,s,min(18.7,315/len(s)),ink,'b')
   break
 if 9<=j<=42 or j in [44,46]:
  txt(337,578,'循行示意图 · 不作取穴与诊疗依据',11.6,ink,'r',align=1)
 else:txt(180,578,'经 络 就 在 身 边    ·    第 四 期',11,tan,'f',b=.23)
 if j>=16 and j!=44:put(19,324,222,28,165,ease((200-t)/.68))
 ln(23,606,337,606,brown,.58,.26);ln(23,606,23+t/200*314,606,jade,1,.76)
 dot(23+t/200*314,606,1.75,rust)
def card(j,e):
 framebg()
 if j==4:
  piece(15,(146,641,1006,979),27,171,306,120)
  txt(180,343,'足太阴脾经',18,rust,b=.5)
  seal(180,417,'经脉',12)
 elif j==5:
  title('连舌本，散舌下','《灵枢·经脉》',135,24)
  ln(92,186,268,186,brown,.64,.6)
  piece(12,(154,650,998,1090),32,215,296,154)
  txt(180,421,'循行与开窍，讲的是两件事',16,rust,b=.35)
 elif j==17:
  piece(7,(132,640,1020,1030),31,121,298,131)
  for i,h in enumerate(['肝经','脾经','肾经']):
   x=98+i*74
   dot(x,321,27,tan,.5,.85);txt(x,321,h,17,rust if i==1 else ink,b=.51)
  txt(180,414,'三经交会 · 归属脾经',18,rust,b=.47)
 elif j==23:
  title('各写一半','《灵枢·经脉》',135,25)
  piece(10,(149,646,1003,1039),26,190,290,134)
  ln(119,337,241,337,brown,.58,.68)
  txt(180,393,'“八寸”写在肝经这一句里',17,rust,b=.49)
 elif j==34:
  title('一表一里','《灵枢·经脉》',139,25)
  piece(11,(165,643,987,1192),49,196,262,175)
  txt(180,424,'“属”和“络”的对象正好互换',16,rust,b=.41)
 elif j==44:
  box(0,53,360,430,ink,.91)
  put(19,54,121,48,284)
  txt(215,189,'三阴交',28,paper,b=.84)
  txt(215,253,'不是“万能穴”',20,paper,b=.49)
  ln(139,298,292,298,gold,.65,.75)
  txt(215,345,'怀孕的人不要自己按',17,gold,b=.48)
 elif j==45:
  piece(8,(154,643,998,1111),34,130,292,162)
  txt(180,361,'从心中，走到小指',19,rust,b=.38)
  seal(180,425,'待续',11)
def life(j,e,u,t):
 if j in [1,2,3,4,6,41,46]:
  k={1:1+.06*u,2:1.06+.82*ease(u),3:1.88-.66*ease(u),4:1.47,6:1.36,41:1.08,46:1.4-.4*ease(u)}[j]
  v=crop(28,k,139,280,157,268)
  if j==1:
   soft(204);title('足太阴脾经','从大脚趾，走到舌头底下',143,31)
   glow(*v(777,655),82,light,.28*sin(pi*u))
  elif j in [2,3]:
   note('舌下的青线通常是静脉',445,16,rust,ease((t-4.26)/.55))
  elif j==4:note('连舌本，散舌下',444,18)
  elif j==6:note('舌下静脉不能用来判断经络通畅',447,15,rust)
  elif j==41:soft(184);title('有两件事要说清','回到镜子前',128,24)
  elif j==46:
   soft(200);title('从大脚趾，走到舌头底下','足太阴脾经',134,22)
   box(0,0,360,640,paper,.88*ease((e-5.32)/.68))
 elif j in [7,8]:
  v=crop(20,1+.15*u if j==7 else 1.73+.12*u,136,425,152,328)
  steam(*v(389,1483),t,.86 if j==7 else 1.13)
  if j==8:note('起于大指之端',443,18)
 elif j==28:
  crop(6,1.55,153,381-128*ease(u),176,302)
  soft(181);title('沿大腿内侧上行','膝股段',119,24)
  linepath([(105,410),(109,316,125,220)],ease(u),tan,1.38,.78,True)
 elif j==43:
  v=crop(21,1+.1*u,190,366);steam(*v(633,1288),t,1.24)
  soft(204);title('把饭化成气血','中医所说的运化',128,25)
def render(j,t,sc=3):
 ar=np.empty((640*sc,360*sc,4),np.uint8)
 surf=sk.Surface(ar,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 g.C=surf.getCanvas();g.C.scale(sc,sc);g.C.clear(col(paper))
 e=t-T[j-1];u=sat(e/(T[j]-T[j-1]))
 if j in [5,17,23,34,44,45] or (j==4 and e<2.2):card(j,e)
 elif j<=8 or j in [28,41,43,46]:life(j,e,u,t)
 elif j<=14:foot(j,e,u,t)
 elif j<=30:leg(j,e,u,t)
 else:torso(j,e,u,t)
 chrome(j,t)
 return ar
def show(ids,w=225,cols=5):
 h=w*16//9;sheet=Image.new('RGB',(cols*(w+2),math.ceil(len(ids)/cols)*(h+2)))
 for i,n in enumerate(ids):
  j,k=n if isinstance(n,tuple) else (n,.76)
  im=Image.fromarray(cv2.cvtColor(render(j,mix(T[j-1],T[j],k),2),cv2.COLOR_BGRA2RGB))
  sheet.paste(im.resize((w,h),Image.Resampling.LANCZOS),(i%cols*(w+2),i//cols*(h+2)))
 sheet.save(work/'样.jpg',quality=95)


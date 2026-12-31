import 三期绘图 as g
from 三期绘图 import *
from PIL import ImageFilter
import bisect
nms={j:b['images'][0][:-4] for j,b in enumerate(board[1:],1)}
nms.update({101:'面部点位底图',102:'复用_人偶_胸腹起墨',103:'小腿足背底图',104:'颈前底图_三穴'})
a0='FCF3DA';rust='9C3121';tan='936A3F'
@cache(8)
def plate(n):
 im=Image.open(arts/(nms[n]+'.png')).convert('RGB')
 # Replace the preprinted point layers with registered marks on the supplied source art.
 if n in (7,9,10,8):
  face=Image.open(arts/'面部点位底图.png').convert('RGB')
  if n==8:im=face
  else:
   box1,xy,dim={7:((430,900,700,1250),(144,384),(864,1120)),9:((436,1230,862,1512),(75,500),(1001,662)),10:((640,520,950,1120),(111,70),(930,1800))}[n]
   im.paste(face.crop(box1).resize(dim,Image.Resampling.LANCZOS),xy)
 if n in (11,12):
  im.paste(Image.open(arts/'颈前底图_三穴.png').crop((424,743,825,1390)),(424,743))
 if n in (13,14,15,16,17,21,22):
  clean=Image.open(arts/'复用_人偶_胸腹起墨.png').convert('RGB')
  rect=(380,310,925,1530)
  im.paste(clean.crop(rect),rect[:2])
 if n in (23,24,36):
  rect=(403,501,850,1667)
  im.paste(Image.open(arts/'小腿足背底图.png').crop(rect),rect[:2])
 if n==25:
  im.paste(Image.open(arts/'小腿足背底图.png').crop((120,1540,620,1880)).resize((1125,765),Image.Resampling.LANCZOS),(13,560))
 ar=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGRA)
 return sk.Image.fromarray(ar,colorType=sk.ColorType.kBGRA_8888_ColorType,alphaType=sk.AlphaType.kOpaque_AlphaType)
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
def caption(j,t):
 box(0,0,360,73,grad(0,35,0,73,paper,.99,0))
 seal(29,32,'经络',9.6);txt(46,32,'经 络 就 在 身 边',11.5,ink,'r',align=-1)
 txt(337,32,'03    /    足 阳 明 胃 经',11.15,ink,'r',align=1)
 ln(22,51,338,51,tan,.53,.62)
 box(0,474,360,166,grad(0,474,0,520,paper,0,1))
 for a,b,s,i in subs:
  if a<=t<b:
   z=min(18.9,313/len(s));txt(180,534,s,z,ink,'b')
   break
 if j in [5,6,7,8,9,10,11,12,13,14,15,16,17,19,21,22,23,24,25,27,36]:
  txt(337,577,'循行示意图 · 不作取穴与诊疗依据',11.4,ink,'r',align=1)
 elif j==30:txt(180,577,'本片不作诊断与治疗依据',12.2,rust,'r')
 else:txt(180,577,'经 络 就 在 身 边    ·    第 三 期',10.9,tan,'f',b=.2)
 ln(23,605,337,605,brown,.58,.24);ln(23,605,23+t/204*314,605,jade,.97,.76)
 dot(23+t/204*314,605,1.74,rust,.87)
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
def leaf(v,u):
 # A folded paper corner moves along the outer edge. The foreground hand stays still.
 p=math.sin(pi*ease(u));a=v(334,929);b=v(1020,554);c=v(1071,796)
 f=mix(.995,.22,p)
 x,y=(mix(a[0],b[0],f),mix(a[1],b[1],f))
 q=sk.Path();q.moveTo(*b);q.lineTo(*c);q.quadTo(x+38*p,y+76*p,x,y);q.close()
 if p>.002:
  g.C.drawPath(q,pen(grad(x,y,b[0],b[1],paper,.2,.98),p))
  linepath([(x,y),(x+38*p,y+76*p,*c)],1,tan,.8,.42*p)
def life(j,e,u,t):
 if j==1:
  v=crop(1,1+.083*u,219,354)
  steam(*v(733,992),t,.49)
  box(0,0,360,247,grad(0,96,0,247,paper,.95,0))
  txt(180,108,'足阳明胃经',34,ink,b=.9)
  txt(180,157,'从眼睛下面，走到第二个脚趾',20.5,rust,'k',ease((e-.22)/.63),b=.48)
 elif j==2:
  crop(j,1.035+.126*ease(u),150,273,175,275)
 elif j==3:
  crop(j,1.06+.14*u,185,337)
  note('“胃经堵了”？',438,23,rust,ease((e-2.29)/.6))
 elif j in [4,26,28]:
  v=crop(j,1+.07*u if j==4 else 1.31-.25*u if j==26 else 1.49+.1*u,194,327)
  if j!=28:leaf(v,e/1.67 if j==4 else .48*ease(u))
  soft(210)
  if j==4:title('翻开《灵枢·经脉》','',117,24,ease(e/.8))
  if j==26:
   title('有三件事，得说清','读图之后',123,25)
   for i,c in enumerate('一二三'):seal(142+i*38,180,c+'问',12,ease((e-.32-i*.51)/.45))
  if j==28:
   title('经络不是管子','第二件事',116,24)
   note('按着酸，不能据此判断有病',434,16,rust,ease((e-3.25)/.55))
 elif j==18:
  crop(j,1.06+.12*u,177,360)
  note('只作部位示意，不按揉',456,15)
 elif j in [20,35]:
  crop(j,1.24-.14*u,177,282+97*u)
  soft(169);title('大腿前侧' if j==20 else '从大腿到脚趾','下肢段' if j==20 else '再看一遍',113,24,ease(e/.48))
 elif j==29:
  crop(j,1.31-.16*u,164,267)
  soft(169);title('症状可能另有原因','第三件事',106,22)
 elif j in [31,33,34]:
  v=crop(j,(1+.1*u) if j==31 else (1.05+.08*u if j==33 else 1.13+.33*ease(u)),190,366)
  steam(*v(633,1288),t,1.32 if j!=34 else 1.4+u)
  if j==31:
   soft(221);title('五脏者，皆禀气于胃','《素问·玉机真脏论》',134,24,ease((e-2.16)/.78))
  if j==33:
   soft(214);title('脾胃为后天之本','《医宗必读》',130,24,ease(e/.71))
  if j==34:
   box(0,0,360,640,paper,.68*ease((u-.28)/.72))
   glow(180,259,279,light,ease(u)*.84)
   txt(180,241,'把饭化成气',31,ink,a=ease((e-3.37)/.62),b=.86)
   txt(180,289,'中医对水谷化生气血的说法',13,rust,'r',ease((e-3.8)/.68))
def cards(j,e,u):
 framebg()
 if j==5:
  piece(5,(132,660,1020,1078),36,148,288,136)
  txt(180,322,'頞  è   ·   鼻根',16,rust,'r')
  seal(180,396,'灵枢',12)
 if j==6:
  piece(6,(174,627,978,794),42,82,276,57)
  title('一侧四十五穴','',160,18)
  for i,(name,count,where) in enumerate([('头面','八','承泣 至 头维'),('颈部','三','人迎 至 气舍'),('胸部','七','缺盆 至 乳根'),('腹部','十二','不容 至 气冲'),('下肢','十五','髀关 至 厉兑')]):
   y=217+52*i;a=.65+.35*ease((e-.52*i)/.46)
   ln(54,y-25,306,y-25,brown,.52,.42)
   txt(80,y,name,18,ink,a=a,b=.45);txt(141,y,count,18,rust,a=a,b=.42);txt(240,y,where,15,ink,'k',a,b=.23)
  ln(54,451,306,451,brown,.52,.42)
 if j==27:
  seal(180,136,'其一',13)
  piece(27,(160,685,992,1020),32,183,296,119)
  ln(123,324,237,324,brown,.56,.7)
  txt(180,369,'脐上四寸 · 前正中线',17,rust,b=.4)
 if j==30:
  piece(30,(144,657,1008,1140),34,155,292,164)
  box(0,0,360,510,ink,.085)
  note('症状持续或加重，请及时就医',380,17,rust)
  txt(180,432,'突发剧痛、呕血或黑便，立即就医',13.5,ink,'r')
 if j==32:
  piece(32,(146,637,1006,1172),29,128,302,188)
  ln(118,344,242,344,brown,.75,.6)
  txt(180,380,'古代脉诊语境',17,rust,b=.35)
  txt(180,412,'不能凭食欲或胃部不适判断病情轻重',12.8,ink,'r')
 if j==37:
  piece(37,(167,651,985,1177),30,123,300,193)
  txt(180,345,'从大脚趾到舌根',20,rust,b=.54)
  seal(180,418,'待续',11.3)

def render(j,t,sc=3):
 ar=np.empty((640*sc,360*sc,4),np.uint8)
 surf=sk.Surface(ar,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 g.C=surf.getCanvas();g.C.scale(sc,sc);g.C.clear(col(paper))
 b=board[j];e=t-b['start'];u=sat(e/(b['end']-b['start']))
 if j in (6,27,30,32,37) or (j==5 and e<2.2):cards(j,e,u)
 elif j in (5,7,8,9,10,11,12):face(j,e,u)
 elif j in (13,14,15,16,17,19):torso(j,e,u)
 elif j in (21,22,23,24,25,36):leg(j,e,u)
 else:life(j,e,u,t)
 caption(j,t)
 return ar
def samples(ids,k='核对/样.jpg',w=243,n=5):
 h=w*16//9;sheet=Image.new('RGB',(n*(w+2),((len(ids)+n-1)//n)*(h+2)))
 for i,item in enumerate(ids):
  j,u=item if isinstance(item,tuple) else (item,.87)
  t=mix(board[j]['start'],board[j]['end'],u)
  im=Image.fromarray(cv2.cvtColor(render(j,t,2),cv2.COLOR_BGRA2RGB))
  sheet.paste(im.resize((w,h),Image.Resampling.LANCZOS),(i%n*(w+2),i//n*(h+2)))
 sheet.save(k,quality=94)


def inset(n,rect,y,w,h,k=1):
 x=180-w/2
 box(x-3,y-3,w+6,h+6,tan,.48,0,.52)
 g.C.save();g.C.clipRect(sk.Rect.MakeXYWH(x,y,w,h))
 v=piece(n,rect,x-w*(k-1)/2,y-h*(k-1)/2,w*k,h*k)
 g.C.restore()
 return v
def face(j,e,u):
 if j in [5,7]:
  framebg()
  title('眼下的第一穴' if j==5 else '从眼下，向鼻翼','头面八穴',116,23)
  v=inset(7,(145,385,1007,1503),148,226,293,1+.045*u)
  for k,(y,name,pos,start) in enumerate([(1005,'承泣',(286,218),.25),(1056,'四白',(286,283),2.41),(1198,'巨髎',(286,401),3.85)]):
   if j==5 and k>0:break
   nameat(*v(643,384+(y-900)*3.2),*pos,name,(e-2.95) if j==5 else e-start)
  txt(180,463,'眼周只看位置，不按压',12,rust,'r')
 if j==8:
  v=crop(j,1.49,184,321,169,271)
  soft(148);txt(33,94,'从眼下到口角',21,ink,align=-1,b=.52)
  q=[(586,1005),(586,1056),(586,1198),(558,1307),(704,1406),(757,1347),(842,1050),(712,665)]
  pts=[v(*p) for p in q]
  path=[pts[0],(*v(503,1162),*v(522,1229)),(*v(544,1260),*pts[3])]
  linepath(path,ease(e/3.8),tan,1.18,.72*(1-ease((e-4)/.8)),True)
  for k,p in enumerate(pts):
   if k==3:nameat(*p,96,448,'地仓',e-3.8)
   else:spark(*p,e-[0,.1,.88,4,4.38,4.63,4.92,5.1][k],2.15,.3)
 if j==9:
  framebg();title('口角与下颌','头面八穴',123,24)
  v=inset(j,(76,501,1075,1161),178,302,200)
  for x,y,xx,yy,name,start in [(558,1307,56,157,'地仓',-.4),(704,1406,143,399,'大迎',.26),(757,1347,300,282,'颊车',2.3)]:
   nameat(*v(75+(x-436)*2.35,500+(y-1230)*2.35),xx,yy,name,e-start)
  txt(180,449,'颊车在咬肌隆起处',16,ink,b=.32)
 if j==10:
  framebg()
  z=ease((u-.15)/.63)
  v=inset(j,(112,71,1040,1869),96-14*z,194,376,1)
  p=v(756,1654);q=v(327,505)
  nameat(*p,295,379,'下关',e-.26)
  nameat(*q,60,168,'头维',e-2.17)
  for i,(char,y) in enumerate([('耳',308),('前',327),('至',346),('额',365),('角',384)]):txt(49,y,char,15,rust,a=.66+.34*z)
  if 1<e<4.5:glow(mix(*[p[0],q[0]],z),mix(p[1],q[1],z),40,gold,.47*sin(pi*z))
 if j in [11,12]:
  k=1.065 if j==11 else 1.065+.95*ease(u)
  v=crop(j,k,202,318,202,318)
  soft(187)
  if j==11:
   title('为什么叫胃经？' if e<2.42 else '循颈前下行','颈部三穴',119,22)
  else:title('锁骨上窝','从颈部到胸部',117,23)
  for i,(x,y,ss) in enumerate([(598,881,'人迎'),(582,988,'水突'),(552,1094,'气舍')]):
   p=v(x,y)
   if j==11:nameat(*p,278,272+47*i,ss,e-(3.24+i*.82))
   else:spark(*p,8,2.65)
  note('颈部只看位置，不按压',452,15,rust)


def model(j,k,x,y,head,sub=''):
 v=crop(j,k,x/3.2,y/3.2,180,292)
 box(0,0,360,161,grad(0,49,0,161,paper,.87,0))
 note(head,95,21)
 if sub:note(sub,135,14,rust)
 return v
def torso(j,e,u):
 if j==19:
  crop(j,1.46+.08*ease(u),178,232,180,318)
  f=ease(e/.55)*ease((4-e)/.48)
  box(0,195,360,163,grad(0,195,0,358,paper,0,.94),f)
  box(0,358,360,92,grad(0,358,0,450,paper,.94,0),f)
  txt(180,312,'胃不和，则卧不安',27,ink,a=f,b=.84)
  txt(180,357,'《素问·逆调论》',14,rust,'r',f)
  return
 if j==13:
  v=model(j,2.14+.05*u,568,660,'从缺盆，入里','《灵枢·经脉》所述循行')
  points=[(648,470),(635,576),(618,681),(611,735),(647,777),(701,818)]
  a,b,c,d,h,f=[v(*p) for p in points]
  trace=[a,(*b,*c),(*d,*h),(*v(676,779),*f)]
  p=ease((e-.3)/3.8)
  linepath(trace,p,brown,3.35,.91)
  linepath(trace,p,gold,1.8,.98)
  spark(*a,e,3.25)
  for pt,xx,yy,n,st in [(c,84,309,'下膈',2.13),(h,104,388,'属胃',2.88),(f,312,422,'络脾',3.48)]:
   nameat(*pt,xx,yy,n,e-st,3.7,18)
  note('中医经脉循行示意',471,13,rust)
  return
 ch=[(559,469),(558,497),(555,531),(553,565),(551,599),(550,633),(549,667)]
 ab=[(546,714+i*24.7) for i in range(12)]
 if j==14:v=model(j,1.69,557,701,'胸腹两列','胸部旁开四寸，腹部旁开两寸')
 elif j==15:v=model(j,3.37+.49*ease(u),559,569,'胸部','从缺盆到乳根')
 elif j==16:v=model(j,4.22,546,776,'上腹六穴','前正中线旁开两寸')
 else:v=model(j,4.29,546,892+48*ease(u),'从脐旁到腹股沟')
 for i,(cx,y) in enumerate(ch+ab):
  if j==15 and i>6 or j==16 and not 7<=i<=12 or j==17 and i<13:continue
  off=83 if i<7 else 41.5
  if j==14:age=e-(.31+.1*i if i<7 else 2.37+.12*(i-7));r=1.66
  if j==15:age=e-[.1,2.46,3.11,3.73,4.41,4.92,5.39][i];r=3.07
  if j==16:age=e-[1.22,1.65,2.04,2.43,2.84,3.26][i-7];r=3.25
  if j==17:age=e-(i-13)*.68;r=3
  l=v(cx-off,y);p=v(cx+off,y)
  ss='缺盆 气户 库房 屋翳 膺窗 乳中 乳根 不容 承满 梁门 关门 太乙 滑肉门 天枢 外陵 大巨 水道 归来 气冲'.split()[i]
  if j==15 or j==16 or j==17 and i in [13,18]:
   nameat(*p,315 if j==15 else 301,p[1],ss,age,r,15)
  else:spark(*p,age,r)
  spark(*l,age,r)
 if j==16:
  y=v(546,776)[1];x=v(546,776)[0]
  linepath([(x,y-92),(x,y+99)],1,ink,.81,.62,True)
  note('“寸”按身体比例折算',449,14,rust)
 if j==17:
  x,y=v(546,862)
  ln(x,y,x+50,y,tan,.94,.94);tag(180,y-24,'脐',e+.5,14)


def leg(j,e,u):
 if j in (21,22):
  v=model(j,2.26+.26*u if j==21 else 3.12,678,1236 if j==21 else 1345,'大腿前侧' if j==21 else '膝盖外上方')
  for i,(x,y,n) in enumerate([(691,1049,'髀关'),(694,1242,'伏兔'),(696,1318,'阴市'),(697,1344,'梁丘'),(704,1426,'犊鼻')]):
   p=v(x,y)
   if p[1]<133:continue
   age=(e-[.2,1.24,3.3,3.76,4.25][i]) if j==21 else e-(.35 if i==3 else -.6)
   if j==21 and i<2 or j==22 and i in [2,3,4]:
    nameat(*p,280 if i!=2 else 83,p[1]-(14 if i==2 else 0),n,age,3.32 if i in (0,1,3) else 2.2)
   else:spark(*p,age,1.92)
  if j==22:note('梁丘 · 髌底上二寸',446,15,rust)
 elif j==25:
  framebg();title('足背到第二趾','下肢十五穴',114,24)
  v=inset(j,(14,561,1137,1324),164,317,216)
  for i,(x,y,xx,yy,n) in enumerate([(436,1652,278,168,'冲阳'),(361,1717,266,239,'陷谷'),(312,1788,245,307,'内庭'),(246,1853,155,405,'厉兑')]):
   nameat(*v(13+(x-120)*2.25,560+(y-1540)*2.25),xx,yy,n,e-[.13,.57,1.05,2.6][i],2.7)
  txt(180,451,'厉兑在第二趾外侧甲角旁',15,rust,b=.28)
 else:
  if j==23:v=crop(j,1.56+.12*u,203,274+31*ease(u),180,316)
  if j==24:v=crop(j,1.41,187,357,180,285)
  if j==36:v=crop(j,1.55,202-33*u,289+131*ease(u),180,278)
  soft(156)
  title({23:'从膝眼往下',24:'从小腿到脚腕',36:'足阳明胃经'}[j],'',95,23)
  for i,(x,y,n) in enumerate([(686,635,'犊鼻'),(670,792,'足三里'),(637,944,'上巨虚'),(602,1047,'条口'),(587,1098,'下巨虚'),(685,1047,'丰隆'),(494,1441,'解溪')]):
   if j==23 and i>4 or j==24 and i<5:continue
   p=v(x,y)
   if j==36:
    if 121<p[1]<475:spark(*p,min(e-i*.4,(p[1]-121)*.014,(475-p[1])*.014),2.72,0)
   elif 125<p[1]<479:
    yy=p[1]+(9 if i==4 else 0)
    age=e-([.22,1.37,3.24,4.02,4.88][i] if j==23 else (.2 if i==5 else 3.09))
    nameat(*p,282 if i in [0,2,4,5,6] else 77,yy,n,age,3.1)
  if j==36:note('从眼下到第二趾',453,17,rust)


from 胃经镜头 import *
from 附片编排 import *
nms.update({201:'附_推腿_轻推',202:'大腿段底图',203:'字卡_附_不能按的人',204:'字卡_附_立刻就医'})
def subtitle(t):
 for a,b,s,i in sub:
  if a<=t<b:
   arr=s.splitlines()
   for k,l in enumerate(arr):
    z=min(18.5,314/len(l));txt(180,533+25*(k-(len(arr)-1)/2),l,z,ink,'b')
   break
def chrome(j,t):
 box(0,0,360,79,grad(0,31,0,79,paper,1,0))
 seal(28,31,'经络',9.5)
 txt(46,31,'经 络 就 在 身 边',11.5,ink,'r',align=-1)
 txt(337,31,'03  附  /  足 阳 明 胃 经',11.2,ink,'r',align=1)
 ln(22,51,338,51,tan,.56,.6)
 box(0,466,360,174,grad(0,466,0,508,paper,0,1))
 subtitle(t)
 txt(337,581,'本片只讲日常缓解，不能代替诊疗',12,rust,'r',1-ease((t-89.5)*2),align=1)
 p=t
 if 20<=t<22:p=20
 if 30<=t<32:p=30
 if 7<=t<11:p=7
 ln(23,604,337,604,tan,.67,.35);ln(23,604,23+p/90*314,604,jade,1,.78)
 dot(23+p/90*314,604,1.8,rust)
def banner(s,y,z=18,c=ink,a=1):
 w=font('k',z).measureText(s)+31
 box(180-w/2,y-17,w,34,paper,.95*a,3.5)
 txt(180,y,s,z,c,'k',a,b=.54)
def intro(e,cover=False):
 # The opening uses the supplied relaxed hand. Location markers are confined to two inset crops.
 crop(201,1.26,214,262,180,300)
 box(0,0,360,236,grad(0,93,0,236,paper,1,0))
 txt(180,104,'胃胀、反酸那几天',34,ink,b=1)
 txt(180,154,'手上能做的几件小事' if cover else '有三个地方，可以试试',21,rust,b=.48)
 for i,(num,cx,cy,k,lab) in enumerate([(22,697,1344,1.22,'梁丘'),(23,670,792,.52,'足三里')]):
  x=62;y=252+122*i
  dot(x,y,42,paper,.95)
  clip(x,y,39)
  put(num,x-cx*k/3.2,y-cy*k/3.2,k*360,k*640)
  pop()
  dot(x,y,39.5,tan,.81,.8)
  pt(x,y,1,3.2+.34*sin(3*e-i))
  label(x,y+48,lab,14)
 if not cover:
  banner('先看哪些情况不能按',463,16,rust,ease((e-4.83)/.54))
def rulecard(j,e):
 framebg()
 if j==2:
  txt(180,255,'先说什么人不能按',23,ink,b=.62)
  ln(158,293,202,293,tan,.8,.78)
 elif j in (3,4):
  n=200+j
  # Keep the artwork's title, call to action and seal. Typeset the list in four rows.
  piece(n,(160,530,992,655),16+25,86,278,42)
  if j==3:
   for i,(name,delay) in enumerate([('孕妇 · 儿童',-.45),('皮肤破损 · 正在出血',1.19),('服抗凝药者',3.18),('胃溃疡发作期 · 近期手术',4.65)]):
    y=167+49*i;a=.22+.78*ease((e-delay)/.42)
    dot(51,y,2.35,rust,a)
    txt(66,y,name,19.5,rust,'k',a,align=-1,b=.44)
    ln(48,y+24,312,y+24,brown,.49,.27)
   piece(n,(154,1159,998,1323),39,365,282,55,ease((e-7.3)/.44))
   txt(158,438,'先咨询医生，避免自行按揉',13,ink,'r',ease((e-7.58)/.48))
  else:
   for i,(name,delay) in enumerate([('呕血 · 黑便 · 剧痛不止',-.45),('体重骤降 · 吞咽困难 · 发热',2.43)]):
    y=175+i*95;a=.22+.78*ease((e-delay)/.4)
    txt(180,y,name,19.2,rust,'k',a,b=.46)
    txt(180,y+34,['立即急诊，必要时拨打 120','停止按揉，尽快就医'][i],14,ink,'r',a)
    ln(48,y+56,312,y+56,brown,.52,.35)
   piece(n,(154,1024,998,1196),39,345,282,58,ease((e-5.18)/.51))
   txt(158,437,'不要靠按穴位拖着观察',13,ink,'r',ease((e-5.49)/.54))
  piece(n,(936,1795,1045,1906),285,420,31,32)
 elif j==9:
  piece(27,(162,694,990,1015),36,83,288,112)
  for x,name,color in [(117,'任脉',jade),(243,'胃经',tan)]:
   ln(x,242,x,405,color,1.25,.83)
   txt(x,215,name,16,color,b=.32)
  dot(117,365,2.8,ink);tag(89,365,'脐',4,14)
  pt(117,263,1,3.2);tag(83,262,'中脘',4,15)
  pt(243,365,1,3.2);tag(278,365,'天枢',4,15)
  linepath([(128,365),(230,365)],1,tan,.94,.85,True)
  txt(180,346,'旁开两寸',13,tan,'r')
  tag(149,312,'上四寸',4,14)
  txt(180,445,'位置示意 · 非等比例',12,tan,'r')
 else:
  txt(180,242,'可以试的一件小事',22,ink,b=.6)
  ln(140,274,220,274,tan,.8,.6)
  txt(180,314,'不能替代诊断和治疗',26,rust,b=.8)
def book(e):
 crop(4,1.55,187,264,180,247)
 box(0,0,360,640,paper,.41)
 box(22,78,316,398,paper,.69,2)
 box(26,82,308,390,tan,.42,0,.68)
 txt(180,149,'肚腹三里留',32,ink,'k',ease((e+.25)/.8),b=.85)
 txt(180,199,'《针灸大成·四总穴歌》',14,rust,'r',ease((e+.15)/.8))
 ln(66,239,294,239,tan,.76,.62)
 for i,(h,l) in enumerate([('取穴','针 · 灸'),('按揉','后世日常做法')]):
  x=106+148*i;a=ease((e-[2.26,4.98][i])/.6)
  txt(x,305,h,26,ink,'k',a,b=.8)
  txt(x,355,l,16,rust,'k',a,b=.45)
 ln(180,275,180,378,tan,.67,ease((e-4.82)/.65)*.68)
 txt(180,427,'歌诀提示取穴，不说明按揉效果',13,ink,'r',ease((e-6.62)/.6))
def locations(j,e,u):
 item=j-6
 num,x,y,start,end,offset,head,name,eng,subt=[
 (23,670,792,1.03,1.98,18,'第一处','足三里','ST 36','外膝眼下三寸 · 胫骨外侧一横指'),
 (22,697,1344,1.72,3.44,43,'第二处','梁丘','ST 34','膝盖骨外上缘 · 向上两寸'),
 (17,587.5,862.2,1.93,3.21,36,'第三处','天枢','ST 25','肚脐旁开两寸')][item]
 prog=ease((e-7)/5.27) if j==6 else ease(u*1.3)
 k=mix(start,end,prog)
 ox=mix(180+offset,180,prog)
 v=crop(num,k,x/3.2,y/3.2,ox,295)
 box(0,0,360,640,'FFF1CE',.055)
 box(0,0,360,233,grad(0,98,0,233,paper,.97,0))
 box(0,365,360,148,grad(0,365,0,487,paper,0,1))
 txt(180,88,head+'    /    '+eng,13,rust,'r')
 txt(180,129,name,32,ink,b=.88)
 banner(subt,176,16)
 px,py=v(x,y)
 if j==8:
  mx,my=v(546,862.2)
  linepath([(mx,my-60),(mx,my+59)],1,jade,.7,.71,True)
  ln(mx,my,px,py,brown,.95,.85)
  dot(mx,my,2.15,ink)
  tag(mx-23,my,'脐',4,14)
  # Only the illustrated side is highlighted.
  tag(mx,my-76,'前正中线',4,13)
 if j==6:
  kx,ky=v(686,635)
  if ky>194:call(kx,ky,97,ky+18,'外膝眼',ease((ky-194)/9),14,ink,False)
 nameat(px,py,294,py-29,name,e+.28,4.7,16)
 dot(px,py,13+3.4*sin(2.53*e),rust,.48,.85)
 if j==6:
  banner('拇指轻按 · 一分钟以内',421,19,rust)
  txt(180,462,'酸胀即止，疼痛就停',14,ink,'r',ease((e-6.92)/.65))
 elif j==7:
  banner('膝外侧',413,16)
  txt(180,458,'突发胃痛，先别按，及时就医',16,rust,'r',ease((e-3.31)/.48))
 else:
  banner('掌心轻贴 · 不往下压',415,20,rust)
  txt(180,459,'这里只示意位置',14,ink,'r')
def ending(e):
 crop(4,1.18,194,314,180,322)
 box(0,0,360,322,grad(0,101,0,322,paper,.94,0))
 txt(180,143,'按到酸，只说明按到了',23,ink,b=.59)
 txt(180,204,'不等于经络通了',26,rust,b=.71)
 box(0,0,360,640,paper,ease((e-5.5)/.5)*.86)
def render(j,t,sc=3):
 ar=np.empty((640*sc,360*sc,4),np.uint8)
 surf=sk.Surface(ar,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 g.C=surf.getCanvas();g.C.scale(sc,sc);g.C.clear(col(paper))
 e=t-T[j-1];u=sat(e/(T[j]-T[j-1]))
 if j==1:intro(e)
 elif j in [2,3,4,9,12]:rulecard(j,e)
 elif j==5:book(e)
 elif j in [6,7,8]:locations(j,e,u)
 elif j==10:hand(e)
 elif j==11:ending(e)
 chrome(j,t)
 if t>=89.65:box(0,0,360,640,'000000',ease((t-89.65)/.29))
 return ar
def show(ts,name='附片预览',w=270,cols=4):
 h=w*16//9;sheet=Image.new('RGB',(cols*(w+2),math.ceil(len(ts)/cols)*(h+2)))
 for i,t in enumerate(ts):
  j=bisect.bisect_right(T,t)
  im=Image.fromarray(cv2.cvtColor(render(j,t,2),cv2.COLOR_BGRA2RGB))
  sheet.paste(im.resize((w,h),Image.Resampling.LANCZOS),(i%cols*(w+2),i//cols*(h+2)))
 sheet.save(work/(name+'.jpg'),quality=93)


@cache(1)
def layer():
 # Mask the existing hand and sleeve. Separate shadows soften the contact with the stationary leg.
 img=Image.open(arts/'附_推腿_轻推.png').convert('RGB')
 poly=np.array([(475,0),(476,41),(475,82),(471,124),(465,157),(458,184),(448,201),(443,226),(424,245),(421,261),(404,277),(387,294),(376,306),(361,314),(348,318),(327,333),(312,343),(293,366),(280,378),(273,394),(260,409),(265,415),(277,414),(290,405),(308,385),(301,405),(291,421),(274,440),(263,461),(252,478),(244,492),(244,501),(249,506),(257,502),(271,485),(292,459),(268,494),(255,513),(253,523),(256,529),(265,529),(274,523),(298,497),(324,465),(299,500),(278,520),(276,528),(282,531),(292,528),(307,516),(337,487),(357,458),(361,455),(349,482),(332,508),(330,515),(335,520),(343,517),(358,502),(375,479),(395,454),(403,438),(421,408),(428,387),(439,365),(452,351),(467,335),(486,355),(503,368),(532,380),(555,387),(567,381),(576,363),(576,0)],np.int32)*2
 mask=cv2.fillPoly(np.zeros((2048,1152),np.uint8),[poly],255,lineType=cv2.LINE_AA)
 a=Image.fromarray(mask).filter(ImageFilter.GaussianBlur(1.4))
 shadow=Image.new('RGBA',img.size,(70,34,12,0))
 shadow.putalpha(a.filter(ImageFilter.GaussianBlur(13)).point(lambda p:round(p*.29)))
 img.putalpha(a)
 both=Image.new('RGBA',img.size,(0,0,0,0))
 both.alpha_composite(shadow,(9,18));both.alpha_composite(img)
 return sk.Image.fromarray(np.asarray(both),colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
def hand(e):
 u=ease((e-.31)/4.94)
 y=-20-48*u
 put(202,-10,y,380,675.56)
 y0=y-15+143*u
 g.C.drawImageRect(layer(),sk.Rect.MakeXYWH(0,y0,371,659.56),sample)
 if y0>0:g.C.drawImageRect(layer(),sk.Rect.MakeLTRB(0,0,1152,5),sk.Rect.MakeXYWH(0,0,371,y0+1),sample)
 box(0,0,360,230,grad(0,81,0,230,paper,1,0))
 txt(180,100,'从上往下，轻推',26,ink,b=.81)
 txt(180,144,'不刮 · 不掐',17,rust,b=.54)
 # A direction cue in the margin, outside the leg.
 ln(48,206,48,395,tan,.83,.38)
 linepath([(48,206),(48,395)],max(.07,u),jade,1.89,.92,False,True)
 dot(48,206,3,rust)
 banner('掌根放松，手指自然伸展',463,15)


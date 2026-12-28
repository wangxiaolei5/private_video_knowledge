from people import *
@lru_cache(10)
def phone(n):
 a=Image.new('RGBA',(404,654));d=ImageDraw.Draw(a)
 def rect(box,r,c):d.rounded_rectangle(box,r,fill='#'+c)
 rect((8,8,399,650),52,'582f1d99');rect((3,2,390,636),49,'1e2927');rect((4,0,389,627),48,'b59e7c');rect((7,2,387,624),46,'202c2a')
 rect((17,15,377,611),35,'354c4c' if n else '253132')
 rect((142,22,253,37),8,'101918')
 if n:
  d.text((195,97),'08:30' if n<=3 else '18:30',font=font(54),fill='#fcf3dc',anchor='mm')
  for j,msg in enumerate(['能帮个忙吗？','替我顶一下吧','这事就靠你了','忙完回个电话'][max(0,n-3):n]):
   y=168+j*119
   rect((32,y,361,y+104),20,'fff7df')
   d.ellipse((48,y+23,104,y+79),fill=['#547f77','#ae6436','#646e88'][j])
   d.ellipse((69,y+34,83,y+48),fill='#fdeac5');rect((61,y+50,91,y+65),7,'fdeac5')
   d.text((120,y+49),msg,font=font(32),anchor='lm',fill='#203634')
  rect((120,577,267,583),3,'ebdec1')
 return np.asarray(a)
def cup(im,x,y,t):
 x,y=round(x),round(y)
 def E(a,b,w,h,c,deg=0,d=-1):ell(im,x+a,y+b,w,h,c,deg,d)
 E(31,146,219,57,'633e28',-4)
 E(0,132,211,59,'36514b');E(0,122,212,61,'eff0cb');E(0,122,206,57,'88a593');E(0,126,164,43,'577869')
 E(0,127,86,29,'3f645b');E(0,119,87,27,'d9dfbb')
 for k in range(133):
  w=155-74*(k/132)**2
  E(0,1+k,w,46-k*.18,mix('93b3a2','41675e',k/132))
  E(-23,k,w*.72,43-k*.18,mix('e9eac6','86aa92',k/132))
  E(-61+k*.18,k,w*.25,40-k*.19,mix('fcf6d9','adc5aa',k/132))
 E(0,0,158,52,'50645a');E(0,-3,157,51,'fcf4cd');E(0,-3,149,45,'789281')
 E(0,4,144,38,'784520');E(0,9,138,31,'b76c21');E(-24,13,98,22,'d9952b')
 E(-61,14,29,4,'ffe795',7);E(-12,15,8,3,'ffe795')
 for u in [-1,1]:
  E(21+u*20+7*sin(t),5+5*u,22,5,'575c30',u*23)
 for j in range(2):
  pts=[]
  for i in range(55):
   u=i/54
   px=x-36+j*70+u*34*sin(u*6+2.1*t+j*4)+u*19
   py=y-25-u*215
   pts.append((px-x+175,py-y+260))
  steam=np.zeros((270,350,4),'uint8')
  path(steam,pts,(255,249,227,135),7)
  steam[:,:,3]=cv2.GaussianBlur(steam[:,:,3],(25,25),6)
  steam[:,:,:3]=(255,250,218)
  overlay(im,steam,x,y-125,.76+.22*sin(2*t+j))
def desk(t):
 back=t>60
 s=t-110 if back else t
 move=ease((s-11.7)/2.8) if back else 0
 offset=round(95+57*sin(s*.22))
 im=prop('table')[:,offset:offset+1080].copy()
 x=295+224*move+14*sin(.22*s)
 cup(im,x,885-23*move,t)
 times=[.72,2.47,4.61] if not back else [.1,2.36,5.1,7.25]
 n=bisect.bisect_right(times,s)
 hit=0 if not n else s-times[n-1]
 dx=13*sin(44*hit)*exp(-6*hit)
 motion(im,phone(n),759+dx+576*move,1014+99*move,1,-12-9*move)
 if n and hit<.53:
  for i in range(3):
   ln(im,952+29*i,698+37*i,963+32*i,668+37*i,'ffe7a0',6)
 if back:
  if move>.05:
   motion(im,prop('orange'),-300+471*move,1128,.81,13)
  op=window(s,-1,11.8)
  row(im,'随叫随到',279,108,op)
  row(im,'留点「没用」给自己',277,79,ease((s-12)/.7))
 else:
  row(im,'谁喊他都应',268,103,window(t,-2,9.93))
  row(im,'他上次歇下来',216,89,window(t,9.91,14.58))
  row(im,'是什么时候？',357,89,window(t,10.83,14.58),c='943719')
 return push(im,460,730,1+.062*ease(s/12))
def twig(im,x,y,t,flip=1,fruit=True):
 r=random.Random(142)
 def p(u):return x+flip*u*1080,y-257*u-62*sin(4*u)+u**2*7*sin(t*2)
 for n in range(50):
  u=n/50;a,b=p(u);h,j=p(u+.02)
  ln(im,a,b,h,j,'473223',67*(1-u)**1.6+4);ln(im,a,b-9*(1-u),h,j-9*(1-u),'775437',18*(1-u)+2)
  if n%4==2:
   X=a+r.randint(-53,47);Y=b+r.choice([-145,129])
   ln(im,a,b,X,Y,'563c23',8)
   for k in range(15):
    px=X+r.randint(-88,80);py=Y+r.randint(-69,64)+7*sin(k+2*t)
    ln(im,X,Y,px,py,'5a4c2e',2)
    angle=math.atan2(py-Y,px-X)
    ell(im,px,py,42,14,r.choice(['385849','24403c','6a7b44','3b643d','829249']),angle*57.3)
    ln(im,px-38*cos(angle),py-38*sin(angle),px+27*cos(angle),py+27*sin(angle),'b8b078',1)
    if not fruit and k%2:
     for m in range(6):ell(im,px+11*cos(m*4),py+7*sin(m*4),6,6,'ffce68')
 if fruit:
  for j in range(5):
   a,b=p(.2+j*.166)
   u=max(0,t-67.01-[1.52,.64,1.9,0,1.04][j])
   if u<1.36:
    ln(im,a,b,a,b+67,'51452c',6)
    motion(im,prop('orange'),a+66*u*(-1)**j,b+112+1017*u*u,.51+j*.047,6*sin(t+j)+91*u)
def stump(im,x,y,z=1):
 for j in range(248):
  ell(im,x,y-j*z,(276-.21*j)*z,86*z,mix('493221','835331',j/248))
 for i in range(65):
  dx=i*7.8-248
  ln(im,x+dx*z,y+(71-dx**2/1265)*z,x+dx*z*.83,y-249*z,mix('513727','ac7640',.39+.36*sin(i*53)),z*(3+i%7))
 ell(im,x,y-250*z,231*z,86*z,'34271c')
 for k in range(21,0,-1):
  ell(im,x+(21-k)*1.5*z,y-250*z,k*10*z,k*3.72*z,'e7bb79' if k%2 else 'c48546')
 path(im,[(x+188*z,y-287*z),(x+71*z,y-270*z),(x+90*z,y-261*z),(x+23*z,y-252*z)],'4b341c',6*z)
def trunk(im,t,cut):
 poly(im,[(283,-50),(648,-50),(706,661),(684,978),(830,1550),(191,1600),(319,1000),(279,620)],'523921')
 for k in range(64):
  x=287+k*5.66
  path(im,[(x+sin(j*.6+k*.09)*20+j*1.9,57*j) for j in range(28)],mix('392e25','b5864f',.45+.31*sin(39*k)+.18*sin(.08*k)),3+k%6)
 if cut:
  for j in range(3):
   y=640+j*150
   path(im,[(344,y),(537,y+62),(668,y-3)],'39291c',36)
   path(im,[(347,y-4),(537,y+58),(668,y-7)],'e1ae66',17)
   u=((t*.54+j*.21)%1)**2
   ell(im,535,y+65+151*u,12,22,'e7a040');ell(im,530,y+61+151*u,4,8,'ffe8ad')
 else:
  poly(im,[(260,842),(531,959),(278,1012)],'efc286')
  poly(im,[(269,976),(531,959),(278,1012)],'c7874e')
  path(im,[(875,1243),(610,1011),(475,878)],'4a291d',48)
  path(im,[(870,1236),(605,1004),(470,871)],'ab723b',32)
  poly(im,[(416,894),(461,818),(649,830),(625,886),(608,941),(597,998),(495,944)],'374441')
  poly(im,[(416,894),(461,818),(493,838),(450,913)],'b9c6b9')
def study(im,k,s):
 # Five ink illustrations from the carpenter's list.
 if k==0:
  ar=prop('boat0')
  motion(im,ar,499,871+213*ease(s),.83,-14*ease(s))
  for i in range(3):ring(im,492,1090+i*26,365-i*31,s,'677e71')
 elif k==1:
  poly(im,[(113,781),(617,711),(892,803),(822,1069),(253,1151),(133,1031)],'654027')
  poly(im,[(113,781),(374,871),(892,803),(617,711)],'b9854e')
  poly(im,[(374,871),(892,803),(931,873),(870,887),(822,1069),(387,1127)],'4b3225')
  path(im,[(111,838),(380,951),(931,873)],'c38d4e',12)
  for i in range(23):
   x=424+(i*173)%379
   ell(im,x,1003-(x-424)*.12+44*sin(i),i%14+6,9+i%15,'292b20' if i%3 else '747142')
 elif k==2:
  for j in range(224):ell(im,515,1087-j,129+183*sin(j/144),63,'8e4f2b' if j%32 else 'ae743a')
  ell(im,515,864,319,83,'d7ad6b');ell(im,515,863,304,71,'4f3222')
  poly(im,[(545,939),(627,1003),(552,1027),(606,1123),(521,1021),(587,997),(511,942)],'382615')
  path(im,[(520,943),(601,1001),(539,1026),(592,1109)],'f6daa9',6)
 elif k==3:
  for j in range(6):
   x=263+j*86
   poly(im,[(x,638),(x+80,638),(x+80,1200),(x,1200)],'774128' if j%2 else '924d29')
  for y in (654,1125):ln(im,260,y,780,y,'4b3423',41)
  for x in (449,576):ell(im,x,866,28,33,'f1bc60',0,8)
  for j in range(5):
   x=319+117*j;y=739+114*sin(j*2)+101*s
   ell(im,x,y,11,20,'f8b440');ln(im,x,y,x,y-51*s,'f8b440',5)
 else:
  for x in range(370,662):ln(im,x,571,x,1240,mix('4f2e1c','c59058',.43+.29*sin((x-370)/55)+.16*sin(x)),3)
  for j in range(23):
   x=389+(j*173)%248;y=629+(99*j)%505
   ell(im,x,y,16,21,'c49b66');ell(im,x,y,13,19,'382517')
   if j%6==0:path(im,[(x,y),(x+16,y+7),(x+17+6*sin(s*4+j),y+29)],'ead7a4',9)


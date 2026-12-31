from sequence import *
def oval(p,x,y,w,h,c,n=3):
 p.move(x,y);p.c.scale(1,h/w);p.c.drawCircle(0,0,w,style(c,n));p.pop()
def ripple(p,t,x,y,z=1):
 for j in range(3):
  u=(j/3+t*.39)%1
  oval(p,x,y,(55+369*u)*z,(10+73*u)*z,(int(163*sin(pi*u)*(1-u)**.4)<<24)+0xfff5bc,3+3*u)
def frog(p,t,x,y,z,face='joy',air=0,flip=1,talk=0):
 p.move(x,y,z,-4*air,flip)
 E,L,P=p.e,p.l,p.p
 c='133c34';sun='ffdf7e';jade='68ac53'
 breath=sin(3.7*t)*5+3*sin(2*t)
 for f in (-1,1):
  p.move(0,0,1,0,f)
  p.move(95,-39,1,air*61)
  E(3,-3,52,80,lineg(-33,-55,47,44,'87b844','297e53','104737'),28)
  P('338058',(-34,-3),(8,36,82,28,99,44),(45,54,5,48,-25,43))
  for j in range(3):
   L('8ebe5d',8,(48,38),(64,34+j*3,94+j*13,41+j*5))
   E(94+j*13,41+j*5,7,5,'e9bd4f')
  for j in range(3):E(26+j*5,-46+j*17,8,5,'345e31',-36)
  p.pop();p.pop()
 p.move(0,breath*.53)
 E(0,-94,114,102,lineg(-120,-160,84,0,'b1d148','4d9951','11544c'))
 E(3,-78,86,81+breath*.65+talk*8,rad(-36,-110,144,'fff8c2','ffe59b','d29642'))
 for f in [-1,1]:
  p.move(0,0,1,0,f)
  p.move(79,-119,1,-air*106)
  P(lineg(-17,0,21,4,'eaca5a','97c742','3b8640'),(-13,0),(-36,25,-30,89,-14,117),(1,127,8,122,7,111),(-1,42,37,49,24,0))
  for j in range(3):
   X=-43+23*j;Y=121+10*(j%2)
   L('a3bb40',8,(-6,111),(X*.47,106,X,Y));E(X,Y,9,7,'f9bc4b')
  p.pop();p.pop()
 p.move(0,-156+breath,-0+1,2.2*sin(t*1.8)+(-7 if face=='ask' else 0))
 for f in [-1,1]:
  E(f*84,-83,58,61,lineg(0,-141,0,-61,'beda56','58ac4c','167254'))
 P(lineg(-34,-118,0,75,'b6d942','58af41','17855d','275f43'),(-158,-15),(-154,-106,-72,-119,0,-111),(101,-118,160,-74,162,-6),(172,89,-164,101,-158,-15),ink=c,w=2)
 P(lineg(0,8,0,74,'fff2a2','edb352'),(-143,12),(-59,38,76,29,147,7),(109,83,-81,94,-143,12))
 for j in range(5):
  E(-33+j*15,-91+(j%2)*12,5,3,'6e9c39')
 for f in [-1,1]:
  p.move(f*87,-82)
  E(0,0,49,49,'294d2c');E(-3,-1,46,46,rad(-9,-12,56,'fff4b6','ffc64d','ae5920'))
  shut=sat(1-abs(t%4.48-3.5)*8)
  if face=='happy':shut=max(shut,.5+.5*sin(t*3.3))
  if shut<.91:
   p.move(0,0);p.c.scale(1,1-shut)
   X=9*sin(t*1.7)+5;Y=-9+7*cos(t*1.93)
   E(X,Y,31,31 if face=='shock' else 26,'0b2220')
   E(X-9,Y-12,9,8,'fffbd8');E(X+13,Y+7,4,4,'e3eaaf')
   p.pop()
  else:L(c,5,(-32,6),(-4,-16,32,6))
  p.pop()
  E(f*113,-9,27,11,'caef8a48',-10*f);E(f*20,-25,4,6,'395c23',23*f)
  for j in range(3):E(f*(106+j*14),-26-(j%2)*4,3,3,'ddf38e')
 if face=='shock':E(0,27,17,18+3*sin(4*t),'572820')
 else:
  v=27+talk*26
  P('69371e',(-94,6),(-50,v,49,v,94,6),(47,v+talk*46,-45,v+talk*46,-94,6))
  L('533021',3.7,(-94,6),(-50,v,49,v,94,6))
  if talk>.53:E(0,v*.9,24,6*talk,'f59067')
 L('c8f48d',4,(-138,-106),(-126,-141,-96,-139,-76,-138))
 p.pop();p.pop();p.pop()
def turtle(p,t,x,y,z,reach=0,flip=1):
 p.move(x,y,z,2*sin(1.7*t),flip)
 E,P,L=p.e,p.p,p.l
 for j in [-1,1]:
  p.move(125+j*121,64,1,28+23*j+reach*41)
  P(lineg(-43,7,72,12,'193739','508985','968b56'),(-74,-24),(-126,82,-70,179,-157,267),(-31,270,113,103,79,16))
  for n in range(9):E(-31+32*(n%3)-7*n,45+19*n,13,8,'21474b',-22)
  for n in range(3):L('e2bd6f',7,(-122+n*32,235-n*7),(-164+n*32,269-9*n))
  p.pop()
 E(129,0,390,172,lineg(0,-63,0,164,'234640','b89966','ebc776'))
 P(lineg(0,-260,0,74,'6e9784','275755','142f38'),(-265,39),(-151,-389,410,-314,527,34),(287,97,-146,76,-265,39),ink='d9ab65',w=6)
 for i in range(21):
  a=i*2.4;r=math.sqrt(i/21)
  X=141+306*r*sin(a);Y=-63+106*r*cos(a)
  E(X,Y,24,16,'315f58',-14);oval(p,X,Y,23,16,'a79860',2.6)
 L('bba766',5,(-183,-84),(-16,-279,220,-265,357,-185))
 p.move(-174,12,1,-9+reach*-18+sin(t*2)*3)
 P(lineg(0,-138,0,118,'8db09b','377069','2e5655','e5c789'),(121,-49),(-82,14,-129,-131,-261,-114),(-356,-109,-351,-38,-424,-24),(-471,-23,-481,17,-414,19),(-368,23,-364,75,-259,71),(-196,66,-101,161,108,124))
 P('eacc85',(-400,22),(-348,32,-273,41,-210,24),(-140,74,-33,103,85,112),(-142,153,-310,61,-363,51))
 E(72,24,69,77,rad(72,24,77,'be3f7068','00275755'))
 L('233f37',4,(-401,21),(-306,38,-283,34,-243,18))
 E(-443,-7,8,5,'142a2a');E(-305,-46,30,30,'142a2a')
 E(-305,-46,25,24,'f4b443')
 E(-311,-43,16,17*max(.06,min(1,abs(t%4.9-2.3)*7)),'142526')
 E(-314,-50,5,5,'ffebc8')
 L('eac87d',5,(-350,-54),(-309,-107,-257,-70))
 for j in range(11):
  E(-236+16*j,-36+18*sin(4*j)+j*4,8+j%6,6,'193f3d');E(-232+16*j,-33+18*sin(4*j)+j*4,4,3,'9aa66a')
 p.pop();p.pop()
def pad(p,x,y,z,a,t):
 p.move(x,y+5*sin(t*2+y),z,a+1.7*sin(t+y))
 p.e(0,9,179,45,'133e39')
 p.p(lineg(-115,-44,36,48,'d6d354','6a993a','187353'),(119,29),(-77,83,-230,12,-162,-24),(-38,-87,200,-36,176,14),(11,0))
 for j in range(10):
  r=(j+.7)*.58;p.l('70dddc69',2,(0,0),(83*cos(r),16*sin(r),158*cos(r),40*sin(r)))
 p.e(-74,-9,15,8,'c3eaaf');p.e(-77,-12,7,3,'ffffda')
 p.pop()
def lotus(p,t,x,y,z):
 p.move(x,y,z,4*sin(t*1.3))
 p.l('456a38',9,(0,0),(17,47,0,135))
 for j in [-3,3,-1,1,0,-2,2]:
  p.move(0,0,.72 if abs(j)==2 else 1,23*j)
  p.p(lineg(0,-170,0,0,'b8373c','f39675','ffefb9'),(0,0),(-60,-42,-29,-107,0,-161),(26,-107,63,-52,0,0),ink='fff1b4',w=2)
  p.l('9ffff0c1',2,(0,0),(-13,-60,0,-141));p.pop()
 p.pop()
def grass(p,t,x,y,z):
 p.move(x,y,z)
 for j in range(11):
  h=128+93*sin(j*31)+41*cos(j*27);a=(j-5)*34+22*sin(t*2+j/4)
  p.p(lineg(0,0,0,-h,'143b34','418050','9bab41'),(-16,0),(a/3,-h*.85,a,-h),(a*.42,-h*.64,15,0))
 p.pop()
@lru_cache(4)
def wall(n):
 p=Pen();r=random.Random(7)
 p.rect(0,0,1080,1920,lineg(0,0,0,1900,'0b202a','184140','082938'))
 for i in range(11):
  for j in range(6):
   x=j*286-250+i%2*139;y=137*i-21
   col=r.choice(('3c6857','3a6559','547462','4c7663','52665a'))
   p.rect(x,y,277,131,lineg(x,y,x+54,y+148,col,'163e43','132f34'),15)
   p.l('5ebacd84',4,(x+22,y+4),(x+251,y+5))
   for k in range(9):
    p.e(x+r.randrange(243),y+r.randrange(19,120),r.uniform(3,18),r.uniform(2,7),'25122024')
   for k in range(6):
    p.e(x+r.randrange(103),y+r.randrange(0,12),r.uniform(12,27),r.uniform(4,17),r.choice(['466d31','718c32','255336']))
 p.rect(0,0,1080,1920,rad(580,741,990,'0035353a','6a122530','ee081c21'))
 if n==0:
  p.e(522,195,644,357,lineg(0,20,0,553,'548488','fce5a2'))
  oval(p,522,195,648,365,'112e2f',31);oval(p,522,195,662,391,'7b9858',10)
  p.e(394,226,103,103,'fff6bc')
  p.glow(402,273,563,'ffce68',.6)
 else:
  p.e(530,334,620,388,'7deeb671');p.glow(486,412,760,'ffe994',.32)
  p.rect(0,0,1080,960,lineg(0,0,0,960,'ed081e2b','7e09242b','00102228'))
 for j in range(12):
  x=j*101+12;h=250+r.randrange(190)
  if 160<x<957:continue
  p.l('617639',5,(x,0),(x-126,252,x,h+235))
  for i in range(16):
   u=i/16;px=x-252*(1-u)*u;py=u*(h+225)
   p.e(px+(-1)**i*16,py,17,43,r.choice(('274e38','547834','809340')),(-1)**i*-42)
 p.rect(0,1200,1080,720,lineg(0,1200,0,1910,'689476','297073','13484f','071e28'))
 p.rect(0,1200,1080,720,lineg(0,1200,0,1900,'00fdd680','41122835','88081c23'))
 for j in range(360):
  x=r.randrange(1080);y=r.randrange(1200,1920)
  p.l(r.choice(('26112c34','34fff6ae')),r.uniform(1,5),(x,y),(x+r.randrange(8,143),y))
 return p.buf
def pond(p,t,n=0):
 p.buf[:]=wall(n)
 for i in range(5):
  x=318+i*85+43*sin(.72*t+i)
  p.p(lineg(468,337,781,1330,'28fff9bd','03fffdb6'),(x,260),(x+37+i*6,299),(x+231+151*i,1470),(x+109*i,1470))
 for i in range(28):
  x=(t*12+i*677)%1149-42;y=1211+(i*737)%540
  p.l('90ffdb84',2.5,(x,y),(x+31+27*sin(t*2.47+i),y))
 grass(p,t,24,1217,1.74);grass(p,t,1044,1226,1.46)
 pad(p,68,1242,1.1,3,t);lotus(p,t,122,1151,.84)
 pad(p,974,1315,1.15,-3,t)
def rock(p,x,y,z):
 p.move(x,y,z)
 p.p(lineg(-17,-42,0,147,'a5a463','335846','19343c'),(-289,91),(-239,-7,-136,-66,198,-51),(251,-37,279,53,303,83),(152,137,-109,133,-289,91))
 p.e(4,-12,225,48,lineg(0,-58,0,16,'dfbe6e','83a13a','556f37'))
 for j in range(25):p.e(-216+18*j,19+15*cos(j*4.4),19,8+6*cos(2*j),'567437' if j%3 else '9cb044')
 p.pop()
def crab(p,t,x,y,z):
 p.move(x,y,z,3*sin(t*7))
 for f in [-1,1]:
  p.move(0,0,1,0,f)
  for j in range(3):
   a=sin(t*11+j*2)*11
   p.l('ca5526',9,(36,12),(79-j*6+a,4+j*11),(93-j*8,45+a))
  p.l('d95a21',12,(42,1),(86,-15),(103,-44))
  p.move(101,-51,1,12*sin(5*t))
  p.p('fe953b',(-33,-55),(-63,27,24,50,36,-40),(3,-17),(-33,-55));p.pop()
  p.l('f59a3b',10,(26,-7),(26,-38));p.e(26,-42,11,13,'203538');p.e(24,-48,4,4,'ffedb9')
  p.pop()
 p.e(0,0,63,32,lineg(0,-30,0,30,'ffb448','e0531c','953024'))
 p.l('622425',3,(-14,2),(0,16,14,2));p.pop()
def tadpoles(p,t,y):
 for j in range(7):
  a=t*1.38+j*.85
  p.move(508+390*cos(a),y+91*sin(a),.69+.13*(j%3),math.degrees(math.atan2(.31*cos(a),-sin(a))))
  b=27*cos(t*9+j)
  p.p('0e2830',(0,-9),(-65,b,-73,-b,-124,-4),(-73,12-b,-55,b+29,0,10))
  p.e(0,0,25,18,'172c30');p.e(7,-6,5,5,'ffe68f')
  p.pop()
def rim(p,y,front):
 p.move(540,y)
 for j in range(8):
  a=pi*j/8+(0 if front else pi);b=a+.387
  r=lambda u,w,h:(w*cos(u),h*sin(u))
  col=['71846b','909375','8d8965','b3a17a'][j%4]
  p.p(lineg(0,-300,0,390,col,'2b5353','1b3135'),r(a,560,241),r(b,560,241),(560*cos(b),241*sin(b)+201),(560*cos(a),241*sin(a)+201),ink='1e3636',w=4)
  p.p(lineg(0,-170,0,350,'f2d292',col),r(a,579,241),r(b,579,241),r(b,375,137),r(a,375,137),ink='574f3b',w=3)
  p.l('ffda85',3,r(a,566,240),r(b,566,240))
 p.pop()
def well(p,t,m,u,k):
 v=ease(u)
 if m in ('edge','jam','above','listen'):
  shore(p,t,1 if m=='listen' else 0)
  branch(p,1101,19,1.13,t,-1,True)
  if m=='listen':actor(p,t,732,683+139*v,.75,0,look=-10-17*v,lean=-4*v,pose='offer',a=.62+.27*v)
  p.e(540,1063,541,204,'102731');rim(p,1063,False)
  if m=='listen':
   p.rect(356,1400,724,536,lineg(0,1396,0,1900,'233e40','0e2830'))
  elif m!='above':
   g=1-v if k in (29,36) else v if m=='edge' else .93+.07*sin(t*7)
   turtle(p,t,893-g*91,604+g*138,1.03,g)
  else:
   p.glow(507,966,526,'ffcd69',.66)
   frog(p,t,509,1171,.53,'ask')
  if m=='listen':p.rect(0,1190,1080,750,lineg(0,1190,0,1900,'233e40','0e2830'))
  rim(p,1063,True)
  if m in ('edge','jam'):
   p.move(828-72*g,680+158*g,1,10*sin(t)*g)
   p.p(lineg(-91,0,51,4,'143e49','497973','a7965c'),(-9,-52),(-131,121,43,226,-88,275),(-171,305,-219,340,-211,391),(-131,396,-13,377,38,310),(116,159,42,67,104,-25))
   for j in range(3):
    p.l('f9d797',9,(-164+j*41,370-11*j),(-182+j*41,405-13*j))
   for j in range(12):
    p.e(-43+44*(j%3)-6*j,143+j*17,11,8,'26524d',-18)
   p.l('c0ba76',4,(-28,35),(-73,148,-5,218,-87,263))
   p.pop()
   if g>.78:
    for j in range(3):
     x=698+j*51
     p.l('ffde83',5,(x,1276),(x+16*j-16,1303+16*sin(8*t+j)))
  if m!='above':frog(p,t,259,1199,.65,'ask')
  grass(p,t,35,1550,1.29);grass(p,t,980,1604,1.7)
  leaves(p,t,True,9)
  return
 n=int(m in ('title','end','last','recess','reflect','hook'))
 pond(p,t,n)
 if k==23 or k==51:p.glow(857,715,1001,'ffba4b',.37)
 if m=='meet':turtle(p,t,826,218+37*sin(t*1.17),.79,.58)
 if m=='pond':
  rock(p,534,1074,1.26);crab(p,t,431+135*cos(4*u),1011,1.55)
  tadpoles(p,t,1237);butterfly(p,t,302+420*v,720+88*sin(t*3),.51)
 elif m=='leap':
  rock(p,196,1215,.72);rock(p,870,993,.78)
  j=sat((u-.11)/.71);q=4*j*(1-j)
  frog(p,t,186+660*j,1195-228*j-412*q,.97,'joy',q)
  ripple(p,t,214,1282,.77)
 elif m=='recess':
  p.e(493,921,436,283,'102c2c')
  rock(p,509,1179,1.8)
  frog(p,t,499+80*sin(pi*u),1150+34*v,1.32-.24*v,'ask')
  rock(p,448,488,1.88);grass(p,t,134,1132,1.26)
 elif m in ('float','mud'):
  if m=='float':
   d=1-ease(u*3.3) if k!=25 else 0
   frog(p,t,516+78*sin(t),1338+18*sin(3*t)-520*d,1.41,'happy',d)
   p.rect(0,1224,1080,272,lineg(0,1224,0,1496,'dc438580','fe236869','0025544c'))
   if .2<u<.55 and k!=25:
    j=(u-.2)/.35
    for a in range(18):
     x=530+(183+319*j)*(-1)**a*sin(a*12)
     p.e(x,1220-4*j*(1-j)*(66+148*sin(a)**2),6,17,'b5f7ba',x/5)
  else:
   p.e(542,1233,469,95,lineg(0,1158,0,1300,'a08648','583c2b'))
   frog(p,t,517,1192+54*v,1.24)
   p.e(537,1246,253,30,'715435')
  ripple(p,t,537,1253,1.24)
 else:
  z={'hook':1.54,'shock':2.14,'near':1.88,'sing':1.83,'king':1.03,'invite':1.32,'happy':1.94,'meet':.96,'reflect':1.02,'title':1.21,'end':1.22,'last':1.22}.get(m,1.44)
  z*=1+.044*v
  y=1198+6*sin(t*2.2);x=530+41*sin(t*.92)
  ripple(p,t,x,1274,z*.87)
  pad(p,x,y+27,z*1.63,1.7,t)
  mood={'shock':'shock','happy':'happy','near':'ask','reflect':'ask','meet':'ask','invite':'ask'}.get(m,'joy')
  frog(p,t,x,y,z,mood,talk=(.5+.5*sin(t*12)) if m in ('invite','sing') else 0)
  if m in ('end','last','title','king','reflect','happy','near','smile'):
   lotus(p,t,947,1195,1.2)
   butterfly(p,t,459+277*sin(.98*t),728+49*cos(1.9*t),.39,-16)
  if m=='shock':
   for i in (-1,1):p.l('ffdf88',7,(525+i*371,739),(531+i*447,691+11*sin(t*8)))
  if m=='king':tadpoles(p,t,1333)
 pad(p,179,1712,2.05,-7,t);lotus(p,t,123,1691,1.6)
 pad(p,935,1798,2.12,-6,t);grass(p,t,990,1964,2.1)
 leaves(p,t,True,8)

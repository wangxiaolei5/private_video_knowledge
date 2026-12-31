from portrait import *
colors=[('52242a','9e3720','d95e29','ec9b51','53644c'),('152839','205457','458178','98af7a','264749'),('152739','324b54','718782','a4bb95','213543'),('6c3629','bc4c22','ed8d35','ffd66f','703b2a'),('30353d','4a4a51','989684','d7c18e','373036')]
@lru_cache(3)
def letters(size):
 f=sk.Typeface.MakeFromData(sk.Data.MakeWithCopy((fonts/'kai.ttf').read_bytes()))
 return sk.Font(f,size)
def copytext(p,lines,x,y,step,z,sy=1):
 p.move(x,y)
 p.c.scale(1,sy)
 for j,row in enumerate(lines):
  for i,ch in enumerate(row):p.c.drawString(ch,-step*j,(z+2)*i,letters(z),style("633b28"))
 p.pop()
def fingers(p,x,y,a,grip=False,cupped=0):
 p.move(x,y,1,a)
 P,E,L=p.p,p.e,p.l
 if grip:
  P(lineg(-60,-45,14,24,'ffe1a1','e99858'),(81,-30),(37,-31,9,-50,-23,-52),(-73,-54,-86,-28,-76,-9),(-79,32,-17,43,68,33),ink='945339',w=2)
  for i in range(4):
   E(-63+i*6,-23+16*i,27-i,11,'9f5637',-12)
   E(-61+i*6,-25+16*i,26-i,10,'ffcd84',-14)
  P('efae6c',(0,-37),(-24,-58,-63,-39,-75,-18),(-89,-1,-66,6,-54,-3),(-40,-15,-20,-14,-12,-7))
 else:
  P(lineg(-30,-61,24,24,'ffe9af','f0ab6d'),(75,-30),(34,-31,4,-35,-47,-45),(-60,-47,-89,-72,-109,-66),(-122,-63,-100,-47,-97,-43),(-79,-26,-69,-9,-52,-4),(-22,12,12,20,63,28),ink='955433',w=1.7)
  for i in range(4):
   a=-104-(0,25,44,32)[i];b=-41+12*i+cupped*i*6
   P(lineg(-120,-57,-87,38,'ffe4a5','ffd08c','efab6f'),(9,-18+i*6),(-27,-32+i*10,-52,-42+i*13,-86,b),(a-17,b,a-24,b+8,a,b+14),(a+42,b+16,-45,33,-23,34),(17,44,40,28,64,30))
   L('b36c42',1.8,(a+42,b+1),(a-13,b-8,a-19,b+8,a,b+14),(a+40,b+18,-76,15+i*6,-30,26+i*3))
  L('8f5835',1.6,(-30,34),(3,41,9,32,47,32))
 p.pop()
def sleeve(p,k,x,y,u,v,angle,side=1,grip=False,t=0):
 # Drape between elbow and wrist. Orientation follows the hand.
 A,B,C,D,_=colors[k];P,L=p.p,p.l
 x0,y0=(216,65) if side==1 else (-276,65)
 ex,ey=u+58*cos(angle*pi/180),v+58*sin(angle*pi/180)
 fold=sin(t*1.48)*13
 fingers(p,u,v,angle,grip)
 p.move(u,v,1,angle)
 P('fff0bb',(12,-46),(112,-68),(115,71),(13,52))
 L('c8974f',3,(21,-48),(25,52))
 p.pop()
 # bezier outer hanging sleeve
 high=min(y-51,ey-44)
 P(lineg(x0-20,40,ex-95,y+182,C,B,A),(x0,60),(x0+192,54,x+138,y-200,x+118,y+31),(x+106,y+175,x-8,y+248,ex+fold,ey+234),(ex-32,ey+161,ex-45,ey+28,ex-18,ey-70),(ex+4,ey-116,x-107,y-128,x-96,y-138),(x-120,y-210,x0-82,61,x0,60),ink=A,w=2.3)
 P(lineg(ex,ey,x,y+142,C,B,A),(ex-14,ey-72),(ex+61,ey-109,x+14,y-126,x+68,y-36),(x+10,y-65,ex+75,ey-41,ex+8,ey+104))
 if side>0 and x>80:P(C,(x0,63),(x0+127,66,x+98,y-231,x+114,y-6),(x+77,y-162,x0+98,135,x0,63))
 P('55182028',(x+28,y-86),(x+14,y,ex+90,ey+90,ex+14,ey+203),(ex+199,ey+110,x+44,y+191,x+68,y+47),(x+3,y+93,x+37,y-45,x+28,y-86))
 for j in (0,9,30,40):
  L(D if j!=30 else 'e1a75a',4 if j==30 else 1.8,(ex-10+j,ey-82),(ex-41+j,ey+45,ex-21+j,ey+143,ex+9+fold+j,ey+230))
 if side>0:
  for j in range(3 if x>155 else 0):
   L('72ffe199',2.3,(x0+54+j*3,105+j*16),(x0+70,240+j*27,x+81,237+j*45,x+86,329+j*26))
  for j in range(8):
   E=ex+52+j*13
   L('568a5736',2,(E,ey+29),(E-14,ey+76,E+12,ey+180))
  p.move(ex+70,ey+95,.76,-24)
  L(D,2,(11,82),(-22,-4,30,-39,97,-49))
  for j in range(4):
   p.e(18+j*11,37-j*19,6,18,D,50)
  flower(p,62,-39,1.09,11,D);flower(p,29,-12,.66,89,'ffcc76')
  p.pop()
def lower(p,t,k,walk,phase):
 A,B,C,D,skirt=colors[k];P,L=p.p,p.l
 for j in [1,0]:
  v=(phase+.5*j)%1
  dx=(v*1320-330 if v<.5 else 330-660*ease(v*2-1))*walk+(j*2-1)*78
  z=2320-118*walk*max(0,-sin(2*pi*v))
  L(A,142,(22,1264),(-100+.56*dx,1832),(dx,z-78))
  L('c7be90',90,(dx,z-160),(dx,z))
  P('162028',(dx+87,z-26),(dx+102,z+14),(dx-155,z+12),(dx-192,z-46,dx-131,z-47,dx-75,z-60),(dx-32,z-95,dx+41,z-72,dx+87,z-26))
  L(D,12,(dx+95,z+4),(dx-48,z+7,dx-168,z+4))
 u=sin(phase*2*pi);drift=49*sin(1.7*t)+u*86*walk
 P(lineg(-425,1911,346,1710,C,skirt,A),(-267,644),(-348,912,-272,1122,-533+drift,2125),(-327,2218,253,2271,519+drift,2157),(303,1673,387,1210,243,644))
 for i in range(7):
  x=i*72-214;d=drift*(i+1)/8
  P('4921373a',(x,815),(x+15,1256,x*1.4+72+d,1809,x*2+d-31,2170),(x*2+d+28,2160),(x*1.52+d+88,1775,x,1127,x,815))
 L(D,14,(-512+drift,2080),(-322,2183,270,2224,502+drift,2112))
def actor(p,t,x,y,z=1,k=0,look=0,lean=0,shut=0,smile=0,gaze=0,walk=0,pose='rest',a=0,flip=1,wind=1,breath=1,phase=0,desk=False):
 # Pivot at base of neck, ground 2330 local units below.
 A,B,C,D,skirt=colors[k];P,L,E=p.p,p.l,p.e
 cycle=t*.76+phase;swing=sin(cycle*2*pi)*walk
 rise=sin(t*1.52+k)*breath*9+walk*(15*cos(cycle*4*pi)-10)
 p.move(x,y,z,0,flip)
 lower(p,t,k,walk,cycle%1)
 p.move(0,711,1,lean);p.move(0,-711+rise)
 # Back sleeve, held behind the torso
 farx=-269-110*swing;fary=893-walk*47
 if pose in ('write','read','restdesk'):farx=-190;fary=970
 if pose in ('walk','rest','heart','wake','sad'):farx=-207+175*swing;fary=882
 sleeve(p,k,-235+swing*86,559,farx,fary,-61 if fary>800 else 2,-1,False,t)
 P(lineg(-334,174,351,404,D,C,B,A),(-129,18),(-391,57,-380,16,-410,334),(-393,575,-243,654,-317,952),(-149,1007,134,1008,309,981),(279,654,405,375,356,114),(341,46,289,35,79,12),ink=A,w=2)
 P(lineg(-188,183,69,595,'fff0c0' if k in [0,3] else 'ead7a0','c6ab77' if k==0 else C,B),(-95,-19),(-298,48,-313,69,-303,212),(-315,470,-187,539,-236,773),(123,802),(228,548,189,112,94,-23))
 P('70232328',(-300,413),(-252,523,-129,586,85,517),(-69,601,-132,626,-247,622))
 # throat and fluttering hair
 face(p,t,k,look,shut,gaze,smile,wind)
 # crossing collars
 P('ffe7b2',(-120,-9),(-67,-17),(-46,112,32,129,72,205),(34,264),(-127,123,-143,65,-120,-9))
 P(lineg(-53,25,36,325,'ffefc2','e8c48e'),(63,-26),(102,-10),(78,227,-108,265,-229,598),(-244,552),(-139,287,70,146,63,-26))
 P(B,(101,-21),(171,11),(145,136,-33,341,-238,598),(25,206,95,125,101,-21))
 L('edbb66',4,(119,-10),(99,207,-142,359,-238,595))
 L(A,2,(-113,-4),(-110,91,-47,124,-29,169))
 P(A,(-284,630),(17,667,174,627,265,586),(281,729),(-1,782,-119,760,-296,737))
 L('d79850',11,(-276,671),(6,713,224,653,271,636))
 E(-150,694,41,49,'b97435');E(-150,694,33,42,'eed07a');E(-150,696,25,33,skirt)
 L('d3b061',4,(-154,720),(-201,799,-112+swing*58,906,-155+sin(t)*41,1034))
 E(-155+sin(t)*41,1026,18,22,'bd4f2c')
 if desk:
  p.rect(-1270,663,2400,580,lineg(0,660,0,1010,'c58447','6b3729','311e21'))
  for j in range(16):p.rect(-1128+(j*423)%1490,674+(139*j)%143,328,2,'65733b21')
  if pose=='write':
   P('ffdda1',(-708,675),(-89,675),(41,821),(-845,821))
   copytext(p,["昔者庄周梦为","胡蝶栩栩然","胡蝶也自喻","适志与不知","周也"],-395,702,44,34,.54)
   wx=-246+23*cos(t*1.68)+12*sin(t*7)
   for j in range(9):
    u=t-.024*j
    qx=-246+23*cos(u*1.68)+12*sin(u*7)-45-220*sin(math.radians(9+4*cos(u*1.68)))
    qy=517+15*sin(u*5)-2+220*cos(math.radians(9+4*cos(u*1.68)))
    if j and a<.28:L('492920',3.8,(lx,ly),(qx,qy))
    lx=qx;ly=qy
  p.rect(-1300,842,2400,1810,lineg(0,840,0,1250,'4a2423','1c1b23'))
  for i in (855,885,946):p.rect(-1240,i,2400,6,'a3522c')
 # hand gestures and brush
 wx=-85-swing*355;wy=893-walk*52;ang=-71+19*swing;ex=299-swing*163;ey=596
 grip=False
 if pose=='write':
  wx=-246+23*cos(t*1.68)+12*sin(t*7);wy=517-118*a+15*sin(t*5);ex=188+42*cos(t*1.68);ey=596;ang=18;grip=True
 elif pose=='read':
  wx=-303-19*wind;wy=531-273*a;ex=191;ey=532;ang=16;grip=True
 elif pose=='offer':
  wx=-32-497*a;wy=731-460*a;ex=264-327*a;ey=540-99*a;ang=8+21*a
 elif pose=='heart':
  wx=-87-22*a;wy=727-492*a;ex=269;ey=519+54*a;ang=-5+61*a
 elif pose=='restdesk':
  wx=-132-123*a;wy=671-14*a;ex=241;ey=537;ang=1
 elif pose=='sad':
  wx=-64-85*a;wy=733-732*a;ex=206-143*a;ey=524-108*a;ang=14+49*a
 elif pose=='wake':
  wx=-54-210*a;wy=756-550*a;ex=236-151*a;ey=589-124*a;ang=22+41*a
 if pose=='write':
  p.move(wx-45,wy-2,1,9+4*cos(t*1.68))
  L('49201a',21,(0,-312),(0,166));L('f8bc6d',4,(-6,-310),(-6,170))
  p.rect(-11,115,22,48,'c49852')
  P('17242a',(-12,151),(13,151),(19,191,-8,196,-3,220),(-14,206,-22,175,-12,151));p.pop()
 if pose=='read':
  p.move(wx-17,wy-25,1,13+3*wind)
  p.rect(-259,-156,296,342,'d49451',5);p.rect(-255,-153,287,331,'ffe6aa',4)
  p.l('a84f34',6,(-215,-113),(1,-113),(1,141),(-215,141),(-215,-113))
  copytext(p,['昔者庄周梦为','胡蝶栩栩然','胡蝶也自喻','适志与不知','周也'],-49,-72,38,29)
  p.rect(-206,56,34,51,'c5492b');p.pop()
 sleeve(p,k,ex,ey,wx,wy,ang,1,grip,t)
 p.pop();p.pop();p.pop()


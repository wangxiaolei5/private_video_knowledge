from pen import *
# teal silk, terracotta linen, pale ink, saffron, slate, grey
robe=[('18303e','286366','5f9991','b9d5b1'),('3e2431','92483a','c8784d','f2be7b'),('192b40','3e5863','7c918d','e7d9ad'),('673331','bc542b','ec9442','ffe091'),('21223a','474565','827491','e8ba88'),('202b37','43515b','9fa8aa','e7e0c0')]
black='111827';dark='39202a';skin='e6a072';light='ffe1a5';gold='e5ad55'
def blossom(p,x,y,z,c='fecea0'):
 p.move(x,y,z)
 for j in range(5):
  p.c.rotate(72);p.e(0,-6,3.7,6,c);p.e(-.7,-4,1,3,'e18354')
 p.e(0,0,2.6,2.6,'fdea96');p.pop()
def head(p,t,k,down=0,close=0,mood=0,gaze=0,wind=1):
 E,L,P=p.e,p.l,p.p
 girl=k in (0,4);eld=k==5;young=k==3;sage=k==2
 p.move(0,0,1,down)
 ink='343246' if not eld else '8b8682'
 base='101827' if not eld else '5c5860'
 rim='f1bb70'
 h=sin(2.02*t)*wind
 # neck, ear and lower hair
 P(lineg(-10,-20,19,49,'743b34','b76848','efa770'),(-32,-49),(22,-16),(14,29,27,42),(3,68),(-35,36),(-24,0,-32,-49))
 E(-8,-81,74,77,base)
 if girl or sage:
  for j in range(3):
   a=-93-18*j+21*h
   P([base,ink,base][j],(-59,-110),(-96,-38,-58,42,a,107),(a-46,179,a+46,207,a-13,255),(a+38,228,a+15,167,a+32,126),(-36,65,-21,40,-12,-58))
   L('766255',.66,(-61,-73),(a+34,12,a+1,28,a-3,125),(a-8,153,a+4,182,a-3,218))
 # chignon
 hx=-39 if girl else -23
 E(hx,-160,32 if not young else 23,33,base,-15)
 E(hx-6,-164,25,22,ink)
 E(hx+1,-160,24,24,base)
 for j in range(3):L('ac8962',.85,(hx-21,-162+j*3),(hx-16,-186,hx+4,-192,hx+20,-178+j*2))
 if young:E(12,-142,24,23,base)
 P(lineg(-66,-146,6,-154,'923623',gold,'a04425'),(hx-26,-143),(hx-29,-151),(hx+26,-151),(hx+29,-141))
 if not young:
  L('f1cd7e',3,(-96,-137),(20,-161))
  E(-94,-136,8,4,gold,-12)
  if girl:
   blossom(p,-65,-142,1.22);blossom(p,-83,-128,.72,'eee2a7')
   sway=6*sin(t*2.7)+down*.13
   L('e9b75b',1,(-83,-129),(-89+sway,-88))
   E(-89+sway,-87,3,5,'ffdf82')
 # face
 P(lineg(-29,21,76,-72,'a95c50','dc8765','fbc78e','ffe5b3'),(-29,-109),(5,-151,57,-123,68,-99),(74,-81,68,-68,69,-56),(71,-50,83,-43,81,-40),(79,-37,72,-36,71,-35),(70,-27,72,-26,70,-23),(70,-17,66,-14,66,-10),(63,3,59,11,49,10),(25,7,2,-7,-13,-25),(-34,-45,-41,-78,-29,-109),ink='603836',w=1.05)
 L('ffefbd',1.7,(67,-100),(74,-86,67,-71,69,-56),(71,-50,82,-44,81,-40))
 P('b361494c',(56,-57),(58,-43),(71,-38),(59,-37))
 L('9e5b40',.85,(57,-38),(60,-40,63,-38))
 E(23,-37,25,15,rad(23,-37,25,'6af57357','00ff9474'))
 # eyes and blinks
 bl=max(close,1-win((t+.08*k)%4.67,.08,4.61,.12),win((t+.47)%7.2,1.7,1.99,.105))
 for j in [1,0]:
  p.move(62 if j else 32,-62 if j else -58,1)
  p.c.scale(.42 if j else 1,1)
  b=-14+4*mood
  P(base,(-20,b-3),(-9,b-9,6,b-5,14,-13+3*mood),(0,b-2,-9,b-5,-20,b-3))
  if bl<.96:
   p.move();p.c.scale(1,max(.03,(1-bl)*(.83 if not young else 1.12)))
   P('fff2ce',(-15,-3),(-4,-12,8,-7,12,0),(5,6,-7,6,-15,-3))
   dx=1+gaze*3
   E(dx,-1,5.6,6.1,'532b23');E(dx+.6,-2,4.1,4.9,'101927')
   E(dx+2,-4,1.55,1.55,'fff4c9');E(dx-.5,2,2,.82,'cc8447')
   p.pop()
  a=bl*11-8
  P(base,(-20,-6+bl*4),(-12,-3+bl*4,0,a-6,13,0),(3,a+1,-9,a+3,-14,-1+bl*4))
  L('692e2b',1.3,(-15,-2+bl*3),(-6,a-1,6,a+2,13,0))
  if eld:L('995a46',.9,(-19,3),(-13,7,-6,8))
  p.pop()
 # mouth
 L('853531',1.5,(45,-21+3*mood),(53,-18,60,-22,68,-22))
 L('ffdf9d',1.25,(55,-16),(61,-16))
 if sage or eld:
  P(base,(32,-17),(28,-3,47,-6,62,-8),(72,-5,60,33,25+4*h,56),(33,38,29,31,18,21),(8,3,-1,-8,-7,-29),(4,-17,24,-2,32,-17))
  P(base,(62,-29),(53,-30,36,-30,31,-17),(41,-22,56,-24,62,-29),(64,-26,74,-24,77,-15),(78,-25,73,-30,62,-29))
  for j in range(4):L('c49e6d' if eld else '73604c',.76,(j*9+12,-4),(18+j*10,18,43+j*4,14,29+5*h+j*3,45-j*4))
 # hairline and cheek
 P(lineg(-66,-134,-14,-47,ink,base),(-74,-56),(-101,-85,-76,-153,-23,-154),(30,-164,75,-133,72,-86),(53,-99,36,-107,20,-123),(8,-99,-25,-95,-18,-52),(-22,-24,-34,-16,-37,-16))
 E(-20,-46,11,17,'dc9167',-21)
 L('a45037',1.5,(-24,-42),(-30,-61,-14,-56,-18,-44),(-25,-48,-18,-38))
 if girl:
  E(-16,-29,3.1,3.1,gold);L('eab662',.9,(-16,-28),(-15+2*h,-15));E(-15+2*h,-13,3.2,6,'a9c9a1')
  P(base,(25,-130),(17,-102,-22,-74,-5,-18),(-26,-47,-12,-95,25,-130))
  L(ink,1.45,(14,-106),(-11,-80,-1,-32,9+h*5,-15))
 else:
  P(base,(-24,-84),(-6,-89,-8,-59,-6,-22),(-10,-24,-15,-43,-20,-54))
 L('edba70',1.45,(-8,-152),(37,-155,70,-123,71,-97))
 for j in range(5):
  L('5b5251' if not eld else 'b1ac99',.89,(-67+j*7,-88),(-56,-124,-21,-115,16,-138+j*5))
 L('c29769',.76,(8,-141),(50,-116,63,-125,82,-88))
 if girl:
  L('332635',1.3,(39,-124),(89,-74,44,-68,36+h*7,-44))
  L('583833',.86,(39,-124),(96,-73,44,-64,48+h*7,-34))
 p.pop()
def hand(p,x,y,a=0,grip=False,side=False):
 p.move(x,y,1,a)
 if side:p.c.scale(1,-1)
 P,L=p.p,p.l
 if not grip:
  P(lineg(-6,12,39,-8,'a95542',skin,'ffdb9c'),(-18,-15),(12,-17),(37,-26,50,-15,68,-13),(82,-6,61,-7,51,-9),(76,-3,82,6,67,3),(58,11,52,5,44,10),(28,18,9,19,-18,13),ink='793f32',w=1.34)
  L('ae6044',1.2,(24,-9),(43,-13,61,1))
  L('b56747',1.35,(32,-3),(39,-4,63,5))
  L('ae6445',1,(38,5),(43,7,53,8))
  P('f9be86',(8,-11),(14,-18,29,-34,41,-34),(47,-34,43,-30,29,-15))
 else:
  P(skin,(-24,-12),(8,-14,11,-34,30,-28),(41,-23,47,-16,39,6),(33,21,0,17,-24,8))
  for j in range(4):
   p.e(28-j*3,-17+j*8,14-j,5.4,'884937',11)
   p.e(27-j*3,-18+j*8,14-j,5.1,'ffd19a',11)
  p.e(14,-9,16,6,'e59064',-33)
 p.pop()
def arm(p,k,shoulder,elbow,wrist,t,ang=32,grip=False,far=False,fold=0):
 # Forearm and upper arm share a loose, gravity-draped sleeve.
 a,b=shoulder;c,d=elbow;x,y=wrist
 sh,mid,lit,edge=robe[k]
 s=34 if far else 48
 q=65+fold+6*sin(t*2)
 P,L=p.p,p.l
 hand(p,x,y,ang,grip)
 p.move(x,y,1,ang)
 p.rect(-43,-25,46,52,'efce95',5)
 p.rect(-10,-24,3,49,'9a5e43')
 p.pop()
 u=x-19;v=y-17
 P(lineg(c,d+q,x,y-45,sh,mid,lit), (a-30,b-10),(a-57,b+20,c-40,d+17,c-43,d+q*.57),(c-19,d+q+43,u-85,y+q+111,u+1,y+q),(u+20,y+40,u+6,v-7),(u-40,v-12,c+57,d-17,c+21,d-39),(a+46,b+16,a+14,b-22,a-30,b-10),ink=sh,w=1.7)
 P(sh,(a-22,b+21),(a-12,b+70,c+17,d+3,c+8,d+24),(u-47,y+63,u-20,y+45,u-5,y+44),(u-18,y+83,c+26,d+q+43,c-9,d+q-3),(c+7,d+24,c-30,d-19,a-22,b+21))
 P(lit,(c-12,d-3),(c+9,d-30,x-48,y-22,u+5,v-2),(x-55,y-9,c+27,d-17,c-12,d-3))
 L(edge,6,(u+2,v-4),(u+19,y+48,u-5,y+q))
 L(gold,1.5,(u-6,v-5),(u+13,y+50,u-12,y+q+1))
 L('9dffffff',1,(c+11,d-20),(c+55,d-32,u-33,y-23,u,y-24))
def person(p,t,x,y,k=0,z=1,flip=1,walk=0,lean=0,nod=0,shut=0,mood=0,gaze=0,pose='rest',reach=0,breathe=1,phase=0,headzoom=1):
 # y is the nape anchor. Nominal ground lies 780 units below.
 ph=2*pi*(t*.82+phase)
 bob=walk*(6*cos(ph*2)+4)
 swing=walk*sin(ph)
 breath=4.7*sin(t*1.64+.6*k)*breathe
 sh,mid,lit,edge=robe[k];P,L,E=p.p,p.l,p.e
 p.move(x,y,z,0,flip)
 for j in range(2):
  step=((t*.82+phase+.5*j)%1)
  xx=(99-396*step if step<.5 else -99+198*ease(step*2-1))*walk+(j*2-1)*27
  yy=760-32*walk*max(0,-sin(2*pi*step))
  knee=xx*.48+22
  L(sh,48,(-7,417),(knee,584),(xx,yy-20))
  L(edge,29,(xx,yy-30),(xx,yy))
  E(xx+18,yy+5,42,14,black);L('d0ab74',5,(xx-19,yy+14),(xx+47,yy+14))
 wind=9*sin(t*2.12)+swing*20
 # layered skirt
 P(lineg(-152,640,132,466,sh,mid,sh,lit),(-73,228),(-94,412,-130,563,-165+wind,704),(-71,739,93,748,149+wind,700),(121+swing*28,553,86,364,67,230))
 P(sh,(-55,272),(-52,454,-48,596,-89+wind,719),(-23+wind,727),(-18,581,-42,439,-55,272))
 P(mid,(37,242),(27,471,12+wind,624,9+wind,727),(70+wind,725),(63+wind,513,52,426,37,242))
 L(edge,8,(-162+wind,693),(-73,729,93,737,147+wind,692))
 L(gold,2,(-159+wind,682),(-67,718,91,726,145+wind,682))
 p.move(0,238+bob,1,lean)
 p.move(0,-238+breath)
 far=(103+65*swing,338-38*walk)
 if pose in ['write','letter']:far=(271,211)
 if pose=='heart':far=(121,241)
 arm(p,k,(34,73),(81+swing*34,225),far,t,54,False,True)
 # robe and collar
 P(lineg(-99,124,101,99,sh,mid,lit),(-84,255),(-61,210,-103,97,-75,61),(-62,40,-32,30,-21,24),(13,24),(76,50,85,115,61,184),(51,212,87,243,83,289),(7,310,-72,284,-84,255),ink=sh,w=2)
 P(lit,(21,44),(90,127,60,166,50,227),(43,189,45,125,21,44))
 P(sh,(-75,115),(-47,144,-50,218,42,220),(-17,195,-47,162,-75,115))
 # 竖领、交领
 P(edge,(-32,24),(-19,19),(47,107),(40,136),(-31,50))
 P(sh,(29,29),(53,65),(37,139,-11,211,-62,252),(-72,234),(32,112,36,74,29,29))
 L(edge,12,(21,25),(55,65,3,157,-70,221))
 L(gold,2,(31,32),(65,82,5,164,-62,225))
 P('352331',(-77,222),(53,218),(75,252),(-78,260))
 L('c58043',5,(-74,234),(66,231))
 E(38,238,13,17,'d59a53');E(40,237,9,12,sh);E(42,235,4,6,edge)
 L('edbf72',2,(40,248),(58,301,39+wind,352))
 E(39+wind,348,8,14,'80afa3')
 for j in range(4):L('ca7642',2,(39+wind,361),(46+wind,377,39+wind+j*3,403))
 head(p,t,k,nod,shut,mood,gaze)
 # hanging strands and ties move independently
 if k in [0,2,4]:
  for j in range(2):
   xx=-85-j*13;u=33*sin(t*1.74+j*.83)+wind*.7
   P(gold if j else '953f2b',(-66,-132),(xx-37,-32,xx-3,32,xx-59+u,64),(xx-102+u,107,xx-43+u,135,xx-95+u,180),(xx-41+u,156,xx-66+u,106,xx-43+u,70),(xx+7,15,xx-24,-70,-60,-131))
 sx=-57;sy=76
 wx,wy=29-swing*113,323-24*walk;ex,ey=-62-swing*62,222;ang=66-19*swing
 grip=False
 if pose=='heart':
  wx=interp(reach,24,52);wy=interp(reach,313,124);ex=-44;ey=interp(reach,212,239);ang=interp(reach,61,-61)
 elif pose=='offer':
  wx=interp(reach,54,277);wy=interp(reach,301,92);ex=interp(reach,-55,79);ey=interp(reach,219,177);ang=interp(reach,62,-15)
 elif pose=='write':
  wx=167+39*sin(t*1.64)+10*sin(t*7.3);wy=161+8*sin(6*t)-34*reach
  ex=-24+12*sin(t*1.64);ey=218;ang=-19;grip=True
 elif pose=='letter':
  wx=135+15*reach;wy=170-98*reach;ex=-42;ey=201;ang=-28;grip=True
 elif pose=='tired':
  wx=interp(reach,59,103);wy=interp(reach,225,-35);ex=interp(reach,-38,34);ey=interp(reach,241,144);ang=interp(reach,-5,-123)
 elif pose=='lap':wx=121;wy=267;ex=-59;ey=197;ang=15
 elif pose=='lean':wx=155;wy=208;ex=-25;ey=207;ang=0
 if pose=='letter':
  p.move(wx+28,wy,1,-9)
  p.rect(-8,-89,132,154,'eed6a3',2);p.rect(-3,-84,122,144,'b9935d',2);p.rect(0,-81,116,138,'ffebbc')
  for i in range(5):
   for j in range(6-(1 if i==4 else 0)):L('927344',1.8,(91-17*i,-63+16*j),(86-17*i,-59+16*j,93-17*i,-55+16*j))
  p.pop()
 if pose=='write':
  p.move(wx+20,wy-10,1,-6+8*sin(t*1.64))
  L('4b2118',9,(0,-124),(0,88));L('b07432',3,(2,-120),(2,85));L('d4aa62',11,(0,67),(0,79))
  P('30252a',(-6,81),(7,81),(11,95,1,103,-1,114),(-8,106,-10,96,-6,81))
  p.pop()
 arm(p,k,(sx,sy),(ex,ey),(wx,wy),t,ang,grip)
 p.pop();p.pop();p.pop()


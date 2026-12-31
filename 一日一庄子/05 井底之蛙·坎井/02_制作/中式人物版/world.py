from people import *
def lamp(p,x,y,z,t,cord=345):
 p.move(x,y,z,3.4*sin(t*1.78+x))
 p.l('783b1d',4,(0,-86),(0,-cord))
 p.glow(0,0,326,'ffa82a',.45+.11*cos(t*4.5))
 p.e(0,0,69,99,rad(4,9,104,'fff49f','f89026','b42e16'))
 for dx in [-64,-42,-21,21,42,64]:
  p.l('80552819',1.6,(0,-97),(dx*1.35,-91,dx*1.35,91,0,97))
 for i in [-1,1]:
  p.rect(-36,i*92-9,72,19,'56261b',4);p.rect(-34,i*92,68,4,'ce903f')
 p.l('c85d2a',5,(0,94),(0,133));p.e(0,126,9,14,'f3ae41')
 for i in range(7):p.l('a93518',2,(0,138),((i-3)*1.5,172,(i-3)*3+sin(t*2)*10,208))
 p.pop()
def eaves(p,x,y,z,c,h,lit=True):
 p.move(x,y,z)
 p.rect(-126,16,252,149,c)
 for i in range(-5,6):
  if lit and i%3!=0:p.rect(i*21-7,54,12,48,lineg(0,54,0,107,'cf7433','fed68a'))
 for j in (0,18):p.rect(-132,26+j,264,6,h)
 for side in [-1,1]:
  p.move(0,0,1,0,side)
  p.p(c,(-1,-54),(58,-20,121,-5,193,-42),(160,-1,131,25,112,25),(-2,29))
  p.l(h,5,(0,-54),(59,-19,135,-2,193,-42))
  p.l(h,2,(0,23),(83,26,143,23,187,-35))
  for j in range(8):p.l('44f6cca4',1.4,(j*15,-47+4*j),(j*18,18))
  p.pop()
 p.pop()
def peaks(p,y,n,z,c):
 rand=random.Random(n*119)
 pts=[(0,2060),(0,y)]
 for i in range(27):
  x=55*i;v=y+sin(i*.55+3*n)*z+sin(i*1.31+n)*z*.22+rand.uniform(-z*.2,z*.2)
  pts.append((x-15,v+4,x,v))
 pts.append((1490,2060))
 p.p(c,*pts)
def pine(p,x,y,z,seed,c):
 p.move(x,y,z)
 r=random.Random(seed)
 p.p(c,(-18,5),(15,-161,-84,-224,37,-429),(-13,-296,-9,-141,14,4))
 for i in range(12):
  X=r.uniform(74,155)*(-1 if i%2 else 1);Y=-330+i*19
  p.l(c,7,(3,Y+56),(.6*X,Y+48,X,Y))
  for j in range(24):
   u=r.uniform(-48,56);v=r.uniform(-17,16)
   p.e(X+u,Y+v+abs(u)*.41,r.uniform(11,39),r.uniform(7,19),c,-22 if u>0 else 27)
 p.pop()
@lru_cache(6)
def land(d):
 p=Pen(1440,2100)
 pal=[('bc5f36','ffb745','ffe6a0','c4743c','a35130','473032','202333'),('163345','628180','ebbf77','8b7960','436365','254549','172938'),('061325','1c3a4c','51777c','304e59','19364a','102738','0b1a2a')][d]
 p.rect(0,0,1440,2100,lineg(0,75,0,1300,*pal[:3]))
 if d==2:p.tex(image('星河'),0,-280,1440,2100,.59)
 x,y=[(418,590),(1016,631),(933,520)][d]
 p.glow(x,y,630,'ffce65',.65);p.e(x,y,122,122,'fff1b0')
 for i in range(4):
  peaks(p,931+i*137,i+17,172+i*37,lineg(0,780+i*113,0,1320+i*113,pal[3+i],pal[1]))
  if i==1:
   for j in range(5):
    eaves(p,1020,1060-j*63,.56-.057*j,pal[5],pal[3])
   p.l(pal[5],4,(1020,815),(1020,687))
  p.rect(0,800+i*132,1440,490,lineg(0,805+i*132,0,1290+i*132,'00edc27d','20ffd98d','00ffd98d'))
 r=random.Random(98)
 for i in range(12):pine(p,r.randrange(0,1440),1366+r.randrange(0,100),r.uniform(.25,.68),i+81,pal[6])
 p.rect(0,1373,1440,739,lineg(0,1373,0,1976,pal[2],pal[4],pal[6]))
 for j in range(900):
  w=r.uniform(9,126);x1=r.uniform(0,1440);y1=r.uniform(1376,2010)
  p.l('38ffebad' if j%3==0 else '1d123a38',r.uniform(1,4),(x1,y1),(x1+w,y1))
 return p.buf
def shore(p,t,d=1,dx=0,slide=0):
 left=163-dx-49*sin(t*.14);top=90-slide
 l=int(left);a=left-l
 ar=land(d)[top:top+1920]
 cv2.addWeighted(ar[:,l:l+1080],1-a,ar[:,l+1:l+1081],a,0,p.buf)
 for j in range(56):
  v=1302+(j*283%385)+slide;u=(j*191+t*15+sin(2*t+j)*19)%1160
  p.l('84ffe5a2',2,(u,v),(u+29+26*sin(t*2+j),v))
 for j in range(5):
  x=(t*45+112*j+213)%1749-362;y=551+j*34+29*sin(t*.85+j*.31)+slide
  h=sin(t*4.03+j*.34)*24
  p.p('2b3640',(x-31,y+h),(x-12,y+h*.65-7,x,y-3),(x+9,y+h*.6-8,x+25,y+h),(x+8,y+h*.63-2,x,y+2),(x-9,y+h*.5,x-31,y+h))
def branch(p,x,y,z,t,flip=1,pink=False):
 p.move(x,y,z,2*sin(t*.83),flip)
 c='2f242a'
 p.p(c,(-66,-5),(88,22,200,97,254,203),(299,272,416,223,594,369),(391,250,289,319,232,232),(142,72,105,114,-66,68))
 r=random.Random(513)
 for j in range(9):
  xx=42+j*55;yy=50+j*33;dx=93+j*5;dy=141*(-1)**j
  p.l(c,5,(xx,yy),(xx+84,yy+dy*.28,xx+dx,yy+dy))
  for i in range(7):
   q=i/8;px=xx+dx*q;py=yy+dy*q*q
   ax=px+75*r.choice([-1,1]);ay=py+24*r.uniform(-2,2)
   p.l(c,2,(px,py),(ax,ay))
   p.move(ax,ay,1,sin(t*2+i+.1*ax)*9+36*(i%4))
   p.p(r.choice(['244447','566043','946532','af7631']),(0,0),(21,3,33,15,58,48),(23,37,5,31,0,0))
   p.l('b28d51',1,(0,0),(23,23,35,26))
   p.pop()
   if pink and i%2==1:flower(p,ax,ay,1.07+r.random(),i*12,'ffb388' if j%3 else 'f6e5bd')
 p.pop()
def leaves(p,t,pink=False,n=12):
 for i in range(n):
  f=(t*(.073+.0008*i)+i*.31831)%1
  x=((i*239+f*596)%1540)-168+94*sin(7*f+i*8)
  y=2210*f-130
  p.move(x,y,.57+(i%4)*.42,174*sin(t*1.53+i))
  p.c.scale(1,.2+.8*abs(cos(t*2.7+i)))
  p.p(lineg(-12,-10,16,12,*(['f48970','fff0cb'] if pink else ['b55218','ffcc63'])),(-18,-9),(22,-14,16,0,16,11),(-1,10,-15,7,-18,-9))
  p.pop()
@lru_cache(2)
def backroom(d):
 p=Pen();t=4.6;shift=0
 shore(p,t,d,shift*.27,-65)
 # carved circular moon window
 p.move(608+shift,812)
 ink='282029' if d else '4b2822'
 path=sk.Path();path.addCircle(0,0,608);path.setFillType(sk.PathFillType.kInverseEvenOdd)
 p.c.drawPath(path,style(lineg(0,-730,0,982,'1b1f2b' if d else '522a26','653a2c' if d else 'ac5930',ink)))
 for i in range(5):p.c.drawCircle(0,0,609+9*i,style([ink,'995031','6d3526','ca8843',ink][i],10))
 for side in [-1,1]:
  p.move(0,0,1,0,side)
  for j in [0,22,59,86]:
   x=487+j;h=math.sqrt(609**2-x*x)
   p.rect(x,-h,10,h*2,ink)
  for j in range(-2,3):p.rect(491,j*106,108-16*abs(j),11,ink)
  p.pop()
 p.pop()
 for x in (32+shift,974+shift):
  p.rect(x,0,80,1920,lineg(x,0,x+80,0,'452324','904225','291b23'))
  p.rect(x+7,0,4,1920,'93603d')

 p.rect(0,1332,1080,588,lineg(0,1332,0,1930,'7d3c29','3e2323','151f2c'))
 for j in range(12):p.rect(0,1333+54*j,1080,3,'351c21')
 return p.buf
def room(p,t,d=0,shift=0):
 p.buf[:]=backroom(d)
 lamp(p,915,353,1.37,t)
 for j in range(4):
  X=(t*43+164*j)%1820-410
  if 135<X<986:
   y=571+47*j; h=sin(t*4.71+j*.3)*19
   p.p('a7323539',(X-28,y+h),(X-8,y+h*.74-6,X,y-4),(X+11,y+h*.61-5,X+27,y+h),(X+7,y+h*.63-2,X,y+1),(X-7,y+h*.4,X-28,y+h))
def table(p,t,x,y,z,writing=True):
 p.move(x,y,z)
 p.rect(-1270,678,2400,321,lineg(0,680,0,992,'bb6937','784327','392023'))
 for j in range(26):p.rect(-1128+(j*423)%1490,699+(139*j)%212,328,2,'65733b21')
 if writing:
  p.p('ebcc8b',(-722,688),(295,688),(346,817),(-822,817))
  p.p('ffe1a0',(-725,688),(287,688),(333,803),(-812,803))
  for i in range(7):
   a=-333+i*41
   for j in range(4):
    u=a-3*j;v=710+j*17
    p.l('513626',2.9,(u,v),(u-22,v+10,u+19,v+2,u-11,v+10))
  p.e(-620,753,82,29,'302a27');p.e(-621,741,83,27,'473e34');p.e(-617,739,62,21,'171d1e')
 p.pop()
def fronttable(p,t,x,y,z):
 p.move(x,y,z)
 p.rect(-1320,842,2400,432,lineg(0,835,0,1258,'452122','251d22','1b1e2b'))
 for i in (855,885,946):p.rect(-1240,i,2400,6,'a3522c')
 p.pop()
def tea(p,t,x,y,z):
 p.move(x,y,z)
 p.e(0,2,114,17,'391e1b');p.e(0,-2,106,18,'c68b51');p.e(0,-7,96,15,'5b7868')
 p.rect(-39,-37,78,32,'2b493f',8)
 p.p(lineg(-66,0,67,0,'154043','7fa591','e0d194'),(-88,-106),(-80,12,78,5,88,-106))
 p.e(0,-106,89,15,'fff0b5');p.e(0,-106,81,11,'924319')
 for j in range(3):
  a=22*sin(2.26*t+j*1.34)
  p.l('5cfff2cc',5,(-29+j*26,-123),(a+39,-185,-40+a,-174,2+a,-251),(43-a,-302,7-a,-319,-4-j*15,-347))
 p.pop()
def terrace(p,t,move=0):
 p.rect(0,1395,1080,526,lineg(0,1390,0,1872,'bc7941','381e28'))
 for j in range(16):p.rect(0,1396+j**2*3,1080,3,'6b3824')
 for j in range(6):
  x=(j*280+move)%1680-273
  p.rect(x,1126,36,280,'3e2322');p.rect(x-7,1126,51,24,'ab5a2a',4)
  p.e(x+18,1111,21,24,'945230');p.e(x+18,1097,10,13,'e3a04a')
 p.rect(0,1161,1080,29,'623023');p.rect(0,1161,1080,7,'d18844');p.rect(0,1295,1080,14,'4b2723')
def butterfly(p,t,x,y,z,heading=0,phase=None):
 # articulated fore- and hindwings, with two sides seen in perspective
 p.glow(x,y,230*z,'ffc944',.42)
 p.move(x,y,z,heading)
 f=t*13+1.28*sin(t*3) if phase is None else phase
 for j in (-1,1):
  a=.19+.81*(.5+.5*cos(f+.19*j))
  p.move(0,0,1,-9*j*sin(f),j);p.c.scale(a,1)
  p.p(lineg(22,0,109,83,'fae098','ee9437','86401c'),(1,3),(51,-24,123,19,106,59),(95,80,77,68,82,89),(58,89,36,86,27,67),(14,53,9,32,1,3),ink='ffd982',w=3)
  p.p(lineg(16,0,140,-102,'fff0b2','ffcc62','e78024','734328'),(0,13),(19,-33,85,-133,150,-118),(166,-68,122,-3,103,11),(81,21,29,10,0,13),ink='ffe0a2',w=3)
  for n in range(6):
   p.l('a7a44a1d',1.57,(6,6),(40,-7,95-n*3,-10-17*n,112+n*6,-12-17*n))
   p.e(122+n*6,-18-15*n,4,6,'ffe4a2',19)
   p.l('c680431e',1.3,(8,7),(41,11,41+n*9,34,41+n*12,73-n*5))
   p.e(41+n*11,70-n*6,4,4,'fff2b8')
  p.pop()
 p.e(0,3,6,51,'562c1b');p.e(0,-36,8,9,'291d1d')
 for j in [-1,1]:p.l('9d622b',1.7,(0,-37),(10*j,-64,12*j,-73,32*j,-83))
 p.pop()


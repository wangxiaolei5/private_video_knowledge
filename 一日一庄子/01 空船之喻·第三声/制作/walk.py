from hills import *
# pedestrian, coordinates measured from the pavement under the pelvis
def walker(im,x,y,z,t,turn=0):
 def p(a,b):return (x+a*z,y+b*z)
 def disk(a,b,w,h,c,deg=0):ell(im,*p(a,b),w*z,h*z,c,deg)
 def shape(c,*q):poly(im,[p(*a) for a in q],c)
 def line(c,w,*q):path(im,[p(*a) for a in q],c,w*z)
 ink='203033';skin='dca475';light='f8c994';coat='39655d'
 phase=(t*.93)%1;hip=-137+3.6*cos(4*pi*phase)
 disk(-12,3,73,7,'687366');disk(-10,2,45,4,'526055')
 for j in (0,1):
  r=(phase+j*.5)%1;u=(r-.5)*2
  fx=44-176*r if r<.5 else -44+88*u*u*(3-2*u)-9*sin(2*pi*u)
  fy=-10 if r<.5 else -10-21*sin(u*pi)**1.6
  # bend the knee forward as the foot swings through
  hy=hip-2;hx=5-10*j
  L=math.hypot(fx-hx,fy-hy)
  k=math.sqrt(max(9,68**2-.25*L*L))
  kx=(hx+fx)/2+(fy-hy)/L*k;ky=(hy+fy)/2-(fx-hx)/L*k
  c='38484b' if j else '223336'
  line(c,31,(hx,hy),(kx,ky));line(c,23,(kx,ky),(fx,fy-8))
  shape(c,(hx-21,hy),(hx+14,hy-3),(kx+16,ky),(fx+12,fy-1),(fx-12,fy-4),(kx-17,ky+4))
  line('1c3435',2,(hx-13,hy),(kx-11,ky+3),(fx-9,fy-7))
  line('54605c',4,(fx-12,fy-6),(fx+12,fy-6))
  disk(fx+7,fy+5,19,6,'172b2b');disk(fx+1,fy,12,7,'253436')
  line('eed3a0',3,(fx-11,fy+9),(fx+24,fy+9))
 h=hip;dx=-sin(phase*2*pi+1.27)
 # distant sleeve
 line('2a4946',19,(25,h-85),(31+dx*15,h-40),(40+dx*32,h-12))
 disk(42+dx*32,h-5,7,11,skin,16)
 shape(ink,(-36,h+2),(-29,h-89),(-9,h-105),(25,h-100),(38,h-88),(32,h+2),(0,h+6))
 shape(coat,(-34,h),(-27,h-88),(-6,h-103),(25,h-99),(36,h-85),(30,h-26),(32,h),(3,h+2))
 shape('51796a',(-19,h-86),(23,h-99),(33,h-85),(4,h-63),(-20,h-30))
 line('83a185',2,(11,h-98),(27,h-94),(34,h-83))
 line('234441',3,(29,h-27),(22,h-16),(32,h-10))
 # hair in profile, turned away
 disk(9,h-104,13,19,skin)
 if turn<=.1:
  disk(12,h-127,23,28,light)
  shape(skin,(8,h-118),(35,h-122),(31,h-104),(24,h-101),(10,h-105))
  shape(light,(29,h-133),(39,h-118),(31,h-117))
  disk(6,h-134,26,25,ink,-12)
  shape(ink,(-20,h-131),(-14,h-109),(8,h-107),(18,h-117),(27,h-128),(31,h-141),(40,h-143),(28,h-158),(15,h-157),(22,h-164),(-7,h-156),(-24,h-137))
  line('405251',3,(-14,h-142),(1,h-153),(22,h-155))
  disk(19,h-120,5,7,skin,-8)
  line('382f24',1.8,(29,h-128),(33,h-129))
  disk(32,h-125,1.15,1.75,ink)
 if turn>.1:
  # head turns over the near shoulder
  h-=7*turn
  left=turn
  disk(12-7*left,h-132,26,29,ink)
  cx=19-21*left
  disk(cx,h-125,20,24,light)
  disk(cx-18,h-122,6,7,skin)
  disk(cx+17,h-122,5,7,skin)
  disk(cx,h-146,22,10,ink,-6)
  shape(ink,(cx-22,h-144),(cx+15,h-146),(cx+7,h-137),(cx+4,h-141),(cx-14,h-131),(cx-17,h-121))
  for j in [-1,1]:
   m=cx+8*j-3*left
   line(ink,1.6,(m-3,h-125),(m,h-127),(m+3,h-125))
   disk(m+2*j,h-119,4,2,'eea574')
  line('8c4b31',2,(cx-8,h-114),(cx-3,h-111),(cx+3,h-113))
  disk(cx+18,h-120,4,4,'fff8de')

  line('fff8de',3,(cx+18,h-119),(cx+19,h-110))
  h+=7*turn
 shape('2a504b',(-23,h-96),(-8,h-111),(22,h-101),(28,h-92),(0,h-83))
 line('89a582',2,(-17,h-100),(-5,h-106),(18,h-99),(22,h-94))
 # ochre canvas pack
 line('553d28',12,(-21,h-76),(7,h-95),(21,h-85),(25,h-54))
 line('b9884f',7,(-21,h-76),(7,h-95),(21,h-85),(25,h-54))
 shape('573929',(-45,h-12),(-48,h-52),(-36,h-88),(-23,h-95),(0,h-91),(4,h-64),(-4,h-13),(-14,h-9))
 shape('b16634',(-43,h-16),(-45,h-56),(-34,h-86),(-23,h-92),(-2,h-88),(-5,h-36),(-9,h-15))
 shape('d28d47',(-45,h-58),(-34,h-87),(-6,h-86),(-10,h-56),(-27,h-50))
 line('f2bb6b',2,(-41,h-60),(-27,h-54),(-12,h-57))
 line('65472f',5,(-25,h-64),(-25,h-46))
 shape('98552f',(-44,h-42),(-14,h-41),(-17,h-22),(-43,h-23))
 line('df9552',2,(-42,h-39),(-17,h-38))
 # near sleeve
 ex=8-18*dx;wx=17-37*dx
 disk(wx+2,h-3,7,12,light,dx*18)
 line('203e3a',26,(8,h-78),(ex,h-40),(wx,h-15))
 line('447467',22,(8,h-78),(ex,h-40),(wx,h-15))
 line('72947b',3,(14,h-84),(ex+9,h-41),(wx+8,h-15))
 line('25443f',5,(wx-9,h-8),(wx+10,h-10))
def stall(im,x,y,z,look):
 def P(a,b):return (x+a*z,y+b*z)
 def L(c,w,*q):path(im,[P(*a) for a in q],c,w*z)
 def E(a,b,w,h,c):ell(im,*P(a,b),w*z,h*z,c)
 def Q(c,*q):poly(im,[P(*a) for a in q],c)
 ink='32403c';tan='b7743a'
 E(-19,1,155,8,'626d5d')
 L(ink,9,(-115,-300),(-115,-23))
 L(ink,9,(113,-300),(113,-25))
 # stall keeper, grey hair, linen shirt and blue apron
 E(3,-139,43,57,'e6d3a3')
 Q('365559',(-22,-180),(24,-181),(35,-115),(-34,-115))
 L('283c3e',6,(-18,-196),(-15,-173),(18,-173),(21,-196))
 a=12-13*look;b=-218-7*look
 E(a,b+28,13,16,'cf8d62')
 E(a,b,25,28,'c3baa0');E(a,b+5,23,25,'e2a772')
 E(a-22,b+7,5,8,'dc9861');E(a+22,b+6,5,7,'dc9861')
 E(a,b-13,24,12,'c6c2ac');E(a-10,b-16,14,11,'ded7bd')
 for j in (-1,1):
  u=a+j*10+9*(1-look);L('5c594f',3,(u-4,b+1),(u+3,b-1));E(u,b+7,2,2,ink)
 L('985b3c',2,(a-5,b+18),(a+2,b+19),(a+8,b+16))
 if look>.1:
  for j in range(3):
   u=39+j*10
   L('ffd08a',4,(u,b-9+j*10),(u+17*look,b-22+j*16))
 for cx in [-87,87]:
  E(cx,-31,32,32,ink);E(cx,-31,24,24,'a69776')
  for i in range(10):L(ink,2,(cx,-31),(cx+24*cos(.628*i),-31+24*sin(.628*i)))
  E(cx,-31,6,6,ink)
 for j in range(3):
  xx=-136+91*j
  Q('754832',(xx,-127),(xx+89,-127),(xx+86,-64),(xx+3,-64))
  for k in range(3):
   for i in range(5-k):
    a=xx+11+17*i+8*k;b=-121-k*13-(i%2)*3
    E(a,b,10,10,['eea22a','b84524','899746'][j]);E(a-3,b-4,3,2,'ffd681')
  for k in [0,1]:L(tan,18,(xx+4,-81-k*23),(xx+85,-81-k*23))
  L('e5a65e',2,(xx+5,-114),(xx+85,-114))
 L(ink,10,(-149,-63),(152,-63))
 for j in range(9):
  c='bb4b2e' if not j%2 else 'f6dfad';a=j*36-162;b=j*29-130
  Q(c,(a,-271),(a+36,-271),(b+29,-315),(b,-315));E(a+18,-271,18,12,c)
 L('6a4d33',4,(-129,-315),(130,-315))


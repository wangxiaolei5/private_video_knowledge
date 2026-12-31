from layout import *
# Coordinates in the supplied 1152 x 2047 paintings. Spines run from nose to tail.
fish={
8:[((598,821),(876,797),[(596,820),(610,805),(649,791),(692,783),(717,770),(742,764),(772,783),(782,793),(798,791),(853,759),(883,754),(875,777),(852,802),(879,819),(886,831),(848,827),(796,813),(766,829),(782,847),(756,848),(737,844),(703,848),(718,863),(720,877),(695,871),(667,852),(641,849),(611,843),(598,832)])],
10:[((808,1759),(942,1801),[(807,1760),(810,1755),(824,1754),(850,1760),(864,1758),(880,1765),(875,1770),(896,1782),(902,1783),(946,1778),(927,1797),(946,1820),(905,1809),(887,1802),(887,1816),(860,1802),(845,1796),(848,1812),(836,1807),(825,1783),(812,1777)])],
7:[((716,1604),(554,1632),[(717,1603),(697,1596),(671,1595),(641,1591),(625,1596),(625,1607),(600,1622),(591,1622),(550,1608),(572,1631),(554,1661),(590,1640),(617,1643),(617,1653),(639,1641),(660,1636),(657,1650),(680,1634),(707,1620)])],
4:[((851,1245),(721,1189),[(851,1245),(839,1231),(813,1217),(797,1202),(802,1210),(763,1197),(722,1171),(730,1194),(715,1201),(750,1205),(794,1237),(781,1250),(814,1247),(840,1254)]),
((877,1220),(972,1326),[(875,1218),(892,1218),(929,1234),(955,1244),(938,1244),(960,1293),(989,1323),(967,1315),(970,1340),(947,1299),(933,1291),(931,1300),(918,1282),(895,1264),(890,1281),(889,1255)]),
((847,1599),(677,1515),[(848,1599),(840,1584),(823,1568),(814,1550),(818,1565),(776,1539),(752,1534),(715,1525),(671,1494),(688,1522),(658,1527),(709,1535),(732,1554),(723,1562),(741,1563),(776,1588),(753,1597),(788,1600),(794,1594),(838,1609)]),
((967,1669),(1148,1650),[(963,1669),(982,1653),(1012,1641),(1062,1624),(1053,1634),(1118,1640),(1152,1635),(1152,1678),(1118,1663),(1098,1666),(1112,1673),(1094,1671),(1043,1681),(1054,1699),(1024,1681),(1001,1681),(993,1675),(971,1675)]),
((704,1819),(831,1721),[(701,1819),(717,1784),(728,1763),(732,1777),(754,1757),(774,1735),(774,1741),(806,1727),(840,1687),(831,1713),(851,1720),(812,1731),(792,1768),(807,1762),(789,1779),(773,1800),(797,1801),(763,1815),(743,1814),(715,1829)])]}
@lru_cache(3)
def scene(k):
 im=np.array(Image.open(art[k-1]).convert('RGB'))
 pieces=[]
 for head,tail,outline in fish.get(k,[]):
  mat=np.int32(outline);x,y,w,h=cv2.boundingRect(mat)
  l=max(0,x-18);r=min(1152,x+w+18);u=y-18;b=y+h+18
  cut=im[u:b,l:r];alpha=np.zeros(cut.shape[:2],'uint8')
  cv2.fillPoly(alpha,[mat-np.int32([l,u])],255,cv2.LINE_AA)
  a=cv2.GaussianBlur(cv2.dilate(alpha,np.ones((3,3),'uint8')),(7,7),1.45)
  layer=np.dstack([cut,a])
  mask=cv2.dilate(alpha,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
  clean=cv2.inpaint(cut,mask,7,cv2.INPAINT_TELEA)
  # Softly restore paper fibres where a swimmer was lifted.
  blur=cv2.GaussianBlur(clean,(27,27),7)
  tex=np.random.default_rng(k).normal(0,2.05,a.shape).astype('float32')
  opacity=cv2.GaussianBlur(mask,(15,15),4)[:,:,None]/255.
  cut[:]=np.clip(cut*(1-opacity)+(blur+tex[:,:,None])*opacity,0,255)
  if k==8:
   # Texture the wake with broken strokes sampled from neighbouring water.
   rgen=np.random.default_rng(197)
   for m in range(145):
    xx=int(rgen.integers(606,849));yy=int(rgen.integers(786,855))
    if a[yy-u,xx-l]<25:continue
    rgb=tuple(int(v) for v in np.clip(im[yy,xx].astype(float)+rgen.normal(0,13),0,255))
    cv2.ellipse(im,(xx,yy),(int(rgen.integers(2,16)),int(rgen.integers(1,4))),-7,0,360,rgb,-1,cv2.LINE_AA)
  hx,hy=head;dx=tail[0]-hx;dy=tail[1]-hy
  L=math.hypot(dx,dy)
  pieces.append((layer,hx-l,hy-u,hx,hy,dx/L,dy/L,L))
 return im,pieces
@lru_cache(20)
def mesh(size):
 y,x=np.mgrid[-size:size,-size:size].astype('float32')
 return x,y
def animate(im,k,t):
 for j,(layer,ox,oy,x,y,a,b,L) in enumerate(scene(k)[1]):
  phase=t*4.8+j*2
  if k==8:
   d=t-65.58
   if t>100:d=t-103.2+5.6
   run=15*d-95+19*sin(d*.38)
   turn=.19*sin(.48*d)-.03
   side=58*sin(d*.24-.97)
  elif k==10:
   d=t-113.3;run=18.5*d-43+6*sin(d*.93)
   side=31*sin(d*.48-.92)
   turn=.35*cos(d*.48-.92)
  elif k==7:
   d=t-57.7;run=22*d-86;side=24*sin(.5*d);turn=.18*cos(d*.5)
  else:
   d=t-28.2
   if t>60:d=t-81
   run=(d-3.9)*[14,12,14,12,10][j]+[0,0,0,65,0][j]
   side=9*sin(.68*d+j)
   turn=.145*sin(d*.71+j)
  hx=x-a*run-b*side;hy=y-b*run+a*side
  if k==4 and j==3:run=0;turn=.023*sin(d*1.2);side=5*sin(d)
  A=a*cos(turn)-b*sin(turn);B=b*cos(turn)+a*sin(turn)
  radius=round(.65*L+18)
  cx=round(hx+.5*L*A);cy=round(hy+.5*L*B)
  X,Y=mesh(radius)
  xx=X+(cx-hx);yy=Y+(cy-hy)
  s=xx*A+yy*B;v=yy*A-xx*B
  u=np.clip(s/L,0,1)
  # A travelling bend grows towards the caudal fin, with a stable head.
  v-=(.007+.081*u*u*u)*L*np.sin(phase-u*4.42)
  mx=ox+s*a-v*b;my=oy+s*b+v*a
  piece=cv2.remap(layer,mx,my,cv2.INTER_LINEAR)
  over(im,piece,cx,cy)
  if k in (8,10,7):
   for i in range(2):
    f=(t*.37+.5*i)%1
    rx=round(L*(.34+.34*f));ry=round(rx*.33)
    shift=L*.12
    center=(round(hx+A*shift),round(hy+B*shift))
    for angle in [30,185]:
     cv2.ellipse(im,center,(rx,ry),-6,angle+int(25*f),angle+int(25*f)+29,(226,217,180),1,cv2.LINE_AA)
# Light bands are confined to the water polygons.
water={2:[(0,1070),(500,1030),(685,1220),(601,1568),(0,1390)],
3:[(0,1142),(1151,1153),(1151,2047),(0,2047),(0,1580),(513,1593),(187,1255)],
4:[(709,978),(1151,967),(1151,1884),(807,1888),(702,1771),(616,1488)],
5:[(542,1590),(1030,1682),(1150,1802),(1130,2047),(828,2030)],
6:[(886,1410),(1151,1402),(1151,1637),(713,1630)],
7:[(401,1270),(801,1247),(963,1400),(1151,1440),(1148,1622),(677,1721),(303,1547)],
8:[(0,294),(1055,370),(963,919),(900,1256),(46,1479)],
10:[(407,1398),(821,1318),(1145,1550),(919,1960),(648,1970),(404,1736)]}
@lru_cache(3)
def lightmap(k):
 mask=np.zeros((2047,1152),np.uint8);cv2.fillPoly(mask,[np.int32(water[k])],255)
 rng=np.random.default_rng(120+k);dots=[]
 for n in range(300 if k in [3,4,7,8,10] else 120):
  x=round(rng.normal({2:740,3:794,4:850,5:720,6:1010,7:658,8:729,10:787}[k],149))
  y=rng.integers(300,2040)
  if 0<x<1150 and mask[y,x]:
   dots.append((x,y,rng.uniform(3,26),rng.uniform(0,2*pi),rng.uniform(1.24,2.85)))
 return dots
def light(im,k,t):
 if k not in water:return
 for x,y,w,p,speed in lightmap(k):
  q=sin(t*speed+p)
  if q<.23:continue
  a=round(x+17*cos(t*.74+p));b=round(y+2*sin(t*1.15+p));z=round(w*q)
  target=im[b-1:b+2,max(0,a-z):a+z]
  if target.size:cv2.add(target,(int(52*q*q),int(42*q*q),int(23*q*q)),target)
def steam(im,t):
 # Fresh filaments rise from the tea and dissipate.
 for j in range(3):
  pts=[]
  for i in range(63):
   u=i/62
   x=706+u*78+(8+19*u)*sin(9*u-1.65*t+j*.7)+7*cos(15*u+1.1*t)
   y=1259-284*u
   pts.append((x-615,y-944))
  a=np.zeros((322,310),'uint8')
  cv2.polylines(a,[np.int32(pts)],False,53,8+j*2,cv2.LINE_AA)
  a=cv2.GaussianBlur(a,(25,25),6)
  a=np.uint8(a*np.clip(np.linspace(0,3,322),0,1)[:,None])
  over(im,np.dstack([np.full(a.shape,v,np.uint8) for v in (255,250,230)]+[a]),770,1105)


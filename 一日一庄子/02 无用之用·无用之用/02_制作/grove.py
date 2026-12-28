from hills import *
from ink import imread,overlay,motion
r=random.Random(87);rand=r.uniform
rng=np.random.default_rng(12)
def noise(w,h,s,scale=1):
 return cv2.resize(rng.normal(0,1,(max(2,round(h/s)),max(2,round(w/s*scale)))).astype('f'),(w,h),interpolation=cv2.INTER_CUBIC)
def tint(im,amt=1):
 h,w=im.shape[:2]
 grain=3*noise(w,h,3)+6*noise(w,h,25)+3*noise(w,h,9)+2*noise(w,h,1.2)
 im[:,:,:3]=rgb(im[:,:,:3].astype('f')+amt*grain[:,:,None])
def leaf(im,x,y,z,a,c):
 u=z*cos(a);v=z*sin(a)
 poly(im,[(x-u,y-v),(x-.27*u+.45*v,y-.27*v-.45*u),(x+.38*u+.32*v,y+.38*v-.32*u),(x+u,y+v),(x+.22*u-.31*v,y+.22*v+.31*u),(x-.4*u-.33*v,y-.4*v+.33*u)],c)
def branch(im,points,widths,shade='413d2f',lit='b38953',ink='292d26',moss=True):
 # Repeated tapering strokes along a spine form the bark
 pts=np.asarray(points,float)
 n=len(points);L=(n-1)*12+1
 a=np.linspace(0,n-1,L);idx=np.minimum(a.astype(int),n-2);f=(a-idx)[:,None];pad=np.vstack((pts[0],pts,pts[-1]))
 h,j,k,l=[pad[idx+q] for q in range(4)]
 pos=.5*((2*j)+(-h+k)*f+(2*h-5*j+4*k-l)*f*f+(-h+3*j-3*k+l)*f*f*f)
 norm=np.gradient(pos,axis=0)[:,::-1]*[-1,1]
 norm/=np.maximum(.01,np.linalg.norm(norm,axis=1,keepdims=True))
 rad=np.interp(a,np.arange(n),widths)[:,None]*.5
 dr=norm*rad
 v=1+np.interp(a,np.linspace(0,n-1,n*7),rng.normal(0,.055,n*7))[:,None]
 poly(im,np.vstack((pos+dr*v,(pos-dr*v)[::-1])),ink)
 for jx in range(9):
  x0=-.94+.215*jx;x1=x0+.29
  u=dr*(.93*v+.04)
  q=mix(shade,lit,(jx/9)**2*.87)
  poly(im,np.vstack((pos+u*x0,(pos+u*x1)[::-1])),q)
 for z in range(max(7,int(max(widths)*.9))):
  j=r.randrange(0,L-5);k=min(L,j+r.randint(5,max(L//2,8)))
  shift=rand(-.91,.94)
  pts=pos[j:k]+dr[j:k]*(shift+.073*np.sin(a[j:k]*rand(1,5)+z))[:,None]
  c=mix(shade,lit,rand(.38,1)) if z%3 else ink
  if shift<0 and z%3:c=mix(shade,ink,rand(.15,.88))
  path(im,pts,c,rand(.8,1+float(rad[j,0])*.091))
  if z%4==0 and moss:
   for m in range(6):
    xx,yy=pts[r.randrange(len(pts))]+rng.normal(0,3,2)
    ell(im,xx,yy,rand(1,6),rand(.7,3),r.choice(['a4a55e','73804f','46513c']),-30)
def foliage(im,x,y,rx,ry,tone):
 a,b,c=tone
 for i in range(21):
  h=rand(0,pi*2);d=rand(.14,.95)
  px=x+rx*cos(h)*d;py=y+ry*sin(h)*d
  z=rand(.22,.61)
  col=mix(a,b,max(0,min(1,.42-.51*sin(h)*d+rand(-.18,.16))))
  ell(im,px,py,rx*z,ry*z,col,rand(-20,20))
  for j in range(37):
   h0=rand(0,2*pi);d0=rand(.59,1.2)
   sx=px+rx*z*d0*cos(h0);sy=py+ry*z*d0*sin(h0)
   cc=mix(col,c,rand(.04,.50) if sin(h0)<-.32 else rand(.01,.15))
   ell(im,sx,sy,rand(3,15),rand(3,10),cc,rand(0,180))
 for i in range(480):
  h=rand(0,2*pi);d=rand(.06,1.47);px=x+rx*d*cos(h);py=y+ry*d*sin(h)
  col=mix(a,b,rand(.1,1))
  if i%5==0 or py<y-ry*.76:col=mix(b,c,rand(.19,.94))
  leaf(im,px,py,rand(3,13),rand(-1.8,1.8),col)
def tree():
 w,h=2048,1620
 bg='f9edcf';im=np.zeros((h,w,4),np.uint8)
 # draw on a chroma plate, then give the outer fringe a translucent edge
 im=np.full((h,w,3),C(bg),'uint8')
 levels=[('28483c','587253','adb06a'),('233e34','63743a','c3b867'),('304e3d','6f8a51','d0b965'),('1a3934','486748','869445')]
 lobes=[(347,666,179,79),(477,482,203,115),(678,463,212,156),(969,362,261,166),(1274,418,215,138),(1522,478,170,102),(1648,631,181,90),(1175,551,234,130),(907,531,198,122),(633,681,198,104),(1411,706,174,85),(1203,726,186,67),(555,802,157,49)]
 for x,y,z,q in lobes:foliage(im,x,y,z,q,r.choice(levels))
 branches=[[(1013,1032),(875,883),(686,830),(596,669),(432,618),(363,505)],[(871,870),(742,824),(524,826),(372,730),(216,687)],[(918,885),(1061,727),(1004,610),(1113,494),(1167,294)],[(1057,1079),(1127,894),(1350,858),(1494,686),(1612,651),(1758,550)],[(1108,917),(1286,769),(1274,626),(1431,476),(1543,403)],[(980,777),(858,583),(642,530),(547,378)],[(1330,867),(1525,851),(1649,771),(1792,745)],[(1076,698),(1248,624),(1438,634),(1598,592)]]
 for n,pts in enumerate(branches):
  branch(im,pts,np.linspace(117 if n in (0,2,3) else 71,5,len(pts)))
  for j,(x,y) in enumerate(pts[1:]):
   for _ in range(3):
    u=rand(-140,146);v=-rand(41,130)
    branch(im,[(x,y),(x+u*.41,y+v*.22),(x+u*.64,y+v*.73),(x+u,y+v)],[rand(9,26),12,6,1],moss=False)
    if r.random()<.53:foliage(im,x+u,y+v,rand(37,76),rand(23,41),r.choice(levels))
 branch(im,[(1029,1359),(1023,1195),(1071,1043),(962,893),(1010,756),(927,674),(975,571),(884,410)],[381,241,224,178,127,92,66,12],'42382d','9f875a')
 for i in range(15):
  side=(-1)**i;dx=side*rand(135,457);yy=rand(1323,1413)
  branch(im,[(1025+side*rand(17,80),rand(1068,1231)),(1029+dx*.34,1288),(1029+dx*.66,yy-16),(1029+dx,yy)],[rand(14,56),rand(51,102),rand(24,51),.4])
 for x,y,z in [(1063,1091,28),(960,922,32),(1034,1153,10),(961,1204,17)]:
  for j in range(8):ell(im,x,y,z-j*z/8,(z-j*z/8)*1.9,r.choice(['282925','766247','4b3c30','564c33']) if j<5 else '252b25',-18)
 for x,y,z,q in [(241,654,116,50),(540,529,141,69),(820,407,199,118),(1043,257,175,78),(1252,355,145,105),(1448,473,154,56),(1520,641,124,64),(1761,568,91,42),(891,605,109,53),(1074,520,126,72),(685,678,106,46),(454,772,75,34),(1289,667,85,51),(1629,764,90,46),(1784,709,83,45),(297,762,53,19)]:
  foliage(im,x,y,z,q,r.choice(levels[:3]))
 for j in range(62):
  x=r.choice([rand(366,733),rand(1180,1572)]);y=rand(562,765);length=rand(67,180)
  path(im,[(x+5*sin(j+n*.3),y+n*length/13) for n in range(14)],'35372c',1.4)
  if j%5==0:
   a=j%4*11
   path(im,[(x,y+length),(x+1,y+length+31),(x+9,y+length+61+a),(x+6,y+length+83+a)],'a03722',5)
   ln(im,x-2,y+length+19,x+4,y+length+19,'ffd36f',3)
 for j in range(13):
  x=rand(558,1490);y=rand(477,722)
  if not 835<x<1222:foliage(im,x,y,rand(22,54),rand(19,37),levels[0])
 # red votive cord around bark
 path(im,[(945,1089),(996,1107),(1084,1114),(1161,1104)],'8c281a',10)
 path(im,[(945,1087),(996,1105),(1084,1112),(1161,1102)],'d05b2b',3)
 for k in range(2):
  path(im,[(1108,1108),(1112+6*k,1146),(1099+26*k,1192),(1104+29*k,1228-21*k)],'b6371d',11)
  ell(im,1103+k*14,1109,13,8,'c74b21',k*57)
 alpha=np.where(np.min(im,axis=2)<189,255,0).astype('uint8')
 tint(im,.98)
 im=cv2.merge((*cv2.split(im),alpha))
 sav(im,'oak')
def shore(k):
 w,h=1800,2200
 a=cv2.resize(imread('land%d'%k),(w,h))
 y,x=np.mgrid[0:h,0:w].astype('f')
 ny=1190+35*np.cos(x/219)+76*np.sin(x/662)+noise(w,h,14)*4
 night=k==4
 colors=['abb184','687d56','c7b479','a58d5e','3d503c','263e35'] if not night else ['425358','29464c','626b64','475952','233f46','102831']
 if k==7:colors=['cfb372','9f844d','e6b166','b78142','694e35','362e2b']
 field=gradient(h,w,[(1100,colors[0]),(1310,colors[1]),(1590,colors[4]),(2070,colors[5])])
 pathx=618+269*np.sin((y-1311)/151)+.63*(y-1388)
 bl=15+(y-1190)*.41-abs(x-pathx)+noise(w,h,18,.22)*26
 paint(field,colors[2],np.clip(bl/23,0,1)*np.clip((y-1200)/278,.18,1))
 noisea=noise(w,h,42,.22)*7+noise(w,h,6,.31)*6+noise(w,h,3)*4
 b=rgb(field+noisea[:,:,None])
 a=np.ascontiguousarray(np.where((y>ny)[:,:,None],b,a))
 for j in range(3200):
  x0=r.randint(0,w-1);y0=ny[0,x0]+r.expovariate(.0028)
  if y0>2177 or y0<1217:continue
  ln(a,x0,y0,x0+rand(-6,6),y0-rand(2,16),mix(colors[1],r.choice(colors),.8),rand(1,4))
  if j%4==0:ell(a,x0,y0,rand(2,33),rand(1,3),r.choice(colors))
 ell(a,941,1365,614,41,colors[4])
 for j in range(90):
  ell(a,rand(490,1341),rand(1344,1390),rand(11,120),rand(4,17),r.choice(colors[4:]))
 sav(a,'valley%d'%k)
if __name__=='__main__':
 tree()
 for k in [3,4,7]:shore(k)

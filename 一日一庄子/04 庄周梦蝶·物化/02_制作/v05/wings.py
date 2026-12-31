from layout import *
# Hinge and thorax in the source paintings. The two wings share one flight path.
plates={
5:((430,913),(443,897),(405,954),
 [(430,921),(381,960),(366,968),(341,957),(315,977),(305,973),(316,961),(335,950),(327,936),(330,912),(345,897),(372,896),(341,884),(327,855),(330,834),(325,801),(327,782),(339,782),(367,796),(396,823),(416,856),(428,885),(431,900),(430,913)],
 [(436,908),(449,887),(469,864),(516,835),(530,831),(519,845),(483,878),(471,890),(446,904),(436,915)]),
7:((780,845),(765,822),(820,915),
 [(779,846),(735,796),(703,746),(679,689),(677,682),(688,685),(718,708),(749,747),(767,782),(769,811),(782,842)],
 [(778,835),(795,792),(831,739),(879,687),(913,659),(958,635),(980,632),(995,643),(995,660),(976,703),(965,743),(961,791),(946,804),(910,814),(944,832),(961,847),(953,875),(944,899),(964,920),(1002,936),(1001,951),(977,943),(941,917),(920,925),(897,936),(863,922),(818,884),(783,848)]),
10:((764,1519),(762,1509),(768,1533),
 [(765,1518),(745,1503),(720,1494),(725,1503),(742,1521),(750,1523),(744,1528),(751,1537),(762,1543),(766,1534)],
 [(762,1516),(767,1496),(781,1481),(794,1476),(793,1498),(786,1509),(775,1515),(789,1518),(789,1526),(795,1537),(785,1534),(778,1536),(764,1525)])}
@lru_cache(3)
def get(k):
 im=np.array(Image.open(art[k-1]).convert('RGB'))
 if k not in plates:return im,[]
 org,head,tail,left,right=plates[k]
 pts=np.int32(left+right)
 x,y,w,h=cv2.boundingRect(pts);p=32
 x-=p;y-=p;w+=p*2;h+=p*2
 section=im[y:y+h,x:x+w]
 mask=np.zeros((h,w),'uint8');layers=[]
 for j,points in enumerate((left,right,None)):
  a=np.zeros_like(mask)
  if points:cv2.fillPoly(a,[np.int32(points)-np.int32([x,y])],255,cv2.LINE_AA)
  else:
   def line(X,Y,width):
    cv2.line(a,(X[0]-x,X[1]-y),(Y[0]-x,Y[1]-y),255,width,cv2.LINE_AA)
   line(head,tail,{5:7,7:12,10:3}[k])
   if k==5:
    line(head,(434,852),2);line(head,(467,851),2)
   if k==7:
    line(head,(674,771),3);line(head,(796,738),3)
  mask=cv2.max(a,mask)
  alpha=cv2.GaussianBlur(a,(5,5),.85 if k==10 else 1.25)
  layers.append(np.dstack((section,alpha)))
 m=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
 if k==5:cv2.ellipse(m,(437-x,927-y),(35,47),28,0,360,255,-1)
 if k==7:cv2.ellipse(m,(769-x,873-y),(46,60),-16,0,360,255,-1)
 fill=cv2.inpaint(section,m,6,cv2.INPAINT_TELEA)
 blur=cv2.GaussianBlur(fill,(37,37),10)
 r=np.random.default_rng(k)
 s=cv2.GaussianBlur(m,(17,17),4)[:,:,None]/255.
 section[:]=np.clip(section*(1-s)+(blur+r.normal(0,2.35,(h,w,1)))*s,0,255)
 return im,(layers,np.float32([org[0]-x,org[1]-y]),np.float32(head)-np.float32(tail))
def flap(im,k,t,pose=None):
 layers,o,axis=get(k)[1]
 axis=axis/np.linalg.norm(axis)
 x,y=plates[k][0]
 if k==5:
  u=t-28
  if t>70:u=t-79+3
  x+=57*sin(.79*u)-35*sin(u*.35)
  y+=61*cos(.68*u)-28*sin(.31*u)-24
  roll=.14*sin(.82*u)+.075*sin(1.77*u)
  sc=1+.078*sin(u*1.08)
  f=u*11.2+1.6*sin(2.77*u)
  sweep=.38+.37*cos(f)
 elif k==7:
  u=t-55.8
  x+=27*sin(.69*u);y+=47*cos(u*.84)
  roll=.09*sin(.63*u)
  sc=1+.04*sin(.54*u);f=6.8*u+.48*sin(1.65*u)
  sweep=.22+.23*cos(f)
 else:
  u=t-119
  if t<100:u=t-13
  if u<0:u=0
  if t>110:
   z=ease((u-.2)/14.7)
   x+=154*sin(u*.6)*sin(pi*min(1,u/15.3))+92*z
   y-=z*796+65*sin(u*1.28)+12
   sc=1-.68*z
  else:
   x+=108*cos(.74*u);y+=76*sin(.97*u);sc=1
  roll=.37*cos(u*.75)+.13*sin(u*2)
  f=u*16.7+1.75*sin(u*2.09)
  sweep=.58+.49*sin(f)
 if pose is not None:x,y,sc,roll,f,sweep=pose
 y+=3.3*sc*sin(f)
 h,w=layers[0].shape[:2]
 R=np.array([[cos(roll),-sin(roll)],[sin(roll),cos(roll)]])*sc
 for j,layer in enumerate(layers):
  if j<2:
   # Perspective projection of the wing plane rotating around the body.
   a=sweep*(.92 if j==0 else 1.06)
   u,v=axis;ca=cos(a);sa=sin(a)*(-1 if j else 1)
   M=np.array([[ca+u*u*(1-ca),u*v*(1-ca),0],[u*v*(1-ca),ca+v*v*(1-ca),0],[-v*sa/(4*w),u*sa/(4*w),1]])
  else:M=np.eye(3)
  rot=np.eye(3);rot[:2,:2]=R;rot[:2,2]=[x,y]
  tr=np.eye(3);tr[:2,2]=-o
  mat=rot@M@tr
  rect=mat@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1]])
  rect=rect[:2]/rect[2]
  X,Y=np.floor(rect.min(1)).astype(int);E,F=np.ceil(rect.max(1)).astype(int)
  mat[:2]-=np.array([[X],[Y]])*mat[2]
  patch=cv2.warpPerspective(layer,mat,(int(E-X),int(F-Y)))
  over(im,patch,(X+E)/2,(Y+F)/2)
@lru_cache(10)
def mote(r):
 y,x=np.mgrid[-r:r,-r:r]/r
 s=(x*x+y*y)
 v=255*np.minimum(1,np.exp(-s*5)*.55+np.exp(-s*75))
 p=np.empty((*s.shape,4),np.uint8);p[:,:,:3]=[255,228,143];p[:,:,3]=v
 return p
def magic(im,k,t):
 if k in plates:flap(im,k,t)
 n={1:17,2:8,3:12,4:18,5:42,6:19,7:28,8:62,9:0,10:22}[k]
 for i in range(n):
  p=(.61803*i+t*.041)%1
  x=(134+i*289+58*sin(4*p+2*i)+p*364)%1152;y=2047*(1-p)
  if k==8:
   theta=(t-69)*.28+4.05*i
   x=601+(250+152*sin(i*78.72))*sin(theta)
   y=2030*(1-p)+64*cos(theta)
  elif k in [1,4,6] and x>858:continue
  a=win(p,.01,.99,.11)*(.52+.43*sin(t*1.33+i*51.3))
  if a>.06:over(im,mote([8,16,10,19,12][i%5]),x,y,a*(1 if k in [5,7,8] else .73))
 if k in (2,3,5,8,10):
  for j in range(5):
   u=(.202*j+t*.051)%1
   x=round((369*j+212*sin(3.63*u+7*j)+u*377)%1560)-196
   y=round(2051*u)
   if 0<x<1152 and y>245:
    cv2.ellipse(im,(x,y),(6+j,1+round(2*abs(cos(3*t+j)))),sin(j+2*t)*117,0,360,(206,171,111) if k!=5 else (255,238,215),-1,cv2.LINE_AA)


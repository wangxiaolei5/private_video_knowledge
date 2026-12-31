from wings import *
@lru_cache(6)
def pic(n):return np.array(Image.open(V/(n+'.png')))
def cam(src,x,y,z):
 m=np.array([[z,0,540-x*z],[0,z,960-y*z]])
 return cv2.warpAffine(src,m,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
@lru_cache(28)
def light(r,ray):
 yy,xx=np.mgrid[-r:r,-r:r].astype('f')/r
 d=xx**2+yy**2
 v=np.exp(-d*5)*.52+np.exp(-d*29)*.6+np.exp(-d*290)*1.1
 if ray:v+=np.exp(-np.abs(xx*yy)*460)*np.clip(1-np.sqrt(d),0,1)*.88
 c=np.float32([208,134,56])
 return np.uint8(np.minimum(255,v[:,:,None]*c))
def glow(im,x,y,r,alpha=1,ray=False):
 if alpha<.015:return
 u,v=round(x),round(y)
 x0=max(u-r,0);x1=min(u+r,1080);y0=max(v-r,0);y1=min(v+r,1920)
 if x1<=x0 or y1<=y0:return
 a=im[y0:y1,x0:x1]
 cv2.addWeighted(a,1,light(r,ray)[y0-v+r:y1-v+r,x0-u+r:x1-u+r],alpha,0,a)
def star(im,x,y,r,alpha=1):
 glow(im,x,y,r,alpha*.9,True)
 glow(im,x,y,round(r/4),alpha*1.45)
 if alpha>.52:cv2.circle(im,(round(x),round(y)),max(1,int(r*.048)),(255,255,237),-1,cv2.LINE_AA)
def twinkle(im,t,height=1920):
 for i in range(81):
  x=44+(i*1297)%992+18*sin(i+t*.34)
  y=32+(i*931)%height+24*cos(i+t*.42)
  a=.36+.34*cos(t*1.48+13*i)
  glow(im,x,y,11 if i%6 else 25,a,True)
def letter(im,t):
 p=ease((t-133.1)/8.4);z=.038+p*.88
 x=872-355*p+17*sin(t*.84);y=446+394*p+24*cos(t*1.75)
 ox,oy=420,280
 glow(im,x,y,319,p*.57)
 ar=pic('星信')
 a=cv2.getRotationMatrix2D((ox,oy),22*(1-p)-6+3*sin(.85*t),z)
 a[0,2]+=480-ox;a[1,2]+=330-oy
 w=cv2.warpAffine(ar,a,(960,660))
 over(im,w,x,y,win(t,132.61,144.91,.9))
 star(im,x+z*302,y-z*151,66,.87*win(t,132.3,144.8,1.54))
 for j in range(16):
  f=(t*.36+j*.081)%1
  glow(im,x+sin(j*55+t*.38)*470*z,y+339*z-731*f*z,14,sin(f*pi)*.85)
def backdrop(t):
 return cam(pic('星河'),638+66*sin(t*.13),1100+84*sin(t*.28),1.06+.061*sin(.34*t))
def shade(im,t):
 a=np.linspace(1,.15,1920,dtype='f')[:,None]
 a=np.uint8((1-.53*np.exp(-((np.arange(1920)-614)/324)**2))*255)
 mask=cv2.resize(cv2.merge([a,a,a]),(1080,1920))
 cv2.multiply(im,mask,im,scale=1/255)
def night(im):
 lut=np.uint8(np.clip(np.arange(256)[:,None]*[.195,.267,.334]+[4,16,25],0,255)).reshape(256,1,3)
 return cv2.LUT(im,lut)
def artshot(k,t,x,y,z,nighttime=0):
 a=get(k)[0].copy()
 magic(a,k,t)
 v=cam(a,x,y,z)
 if nighttime>0:v=cv2.addWeighted(v,1-nighttime,night(v),nighttime,0)
 return v
def butterfly(im,t,x,y,z,bright=1):
 phase=(t-240)*10.18+1.32*sin(t*3)
 sweep=.55+.52*cos(phase);ang=.23*sin(t*1.72)-.49
 glow(im,x,y,285,.51*bright*z)
 flap(im,5,t,(x,y,z,ang,phase,sweep))
 glow(im,x,y,114,.43*z*bright)
 for i in range(39):
  q=(t*.65+i*.141)%1
  xx=x+q*(149*sin(i*77)+51*cos(t*2))+z*32*sin(i*19)
  yy=y+q*257*z+26*sin(i*17)
  glow(im,xx,yy,9 if i%5 else 22,.92*(1-q)*bright)
@lru_cache(1)
def dust():
 rng=np.random.default_rng(13)
 a=np.zeros((620,620,3),np.uint8)
 flap(a,5,0,(310,320,1.53,-.43,pi,.04))
 y,x=np.where(a[:,:,0]>78);indices=rng.choice(len(x),1650,replace=False)
 x=x[indices]-310;y=y[indices]-320
 phase=rng.uniform(0,6.28,len(x))
 sp=rng.uniform(.26,1,len(x))
 return x,y,phase,sp
def scatter(im,t):
 q=ease((t-250.58)/4.65)
 x,y,ph,s=dust()
 X=np.int32(525+x*(1+2*q)+np.sin(ph)*q*s*590+q*22*np.cos(ph+t*2))
 Y=np.int32(823+y*(1+1.82*q)+np.cos(ph)*q*s*541-574*q*s)
 a=(.56+.43*np.sin(ph*14+t*3))*(1-q*.99)*ease((t-250.65)/.67)
 for j in range(0,1650,9):
  if 0<X[j]<1080 and 0<Y[j]<1920:glow(im,X[j],Y[j],12 if j%4 else 27,a[j]*1.31)
 keep=(X>2)&(X<1077)&(Y>2)&(Y<1917)
 ix=X[keep];iy=Y[keep];v=a[keep,None]
 for dx,dy in [(0,0),(1,0),(0,1),(1,1)]:
  im[iy+dy,ix+dx]=np.minimum(im[iy+dy,ix+dx]+np.float32([255,219,136])*v,255)
def flight(im,t):
 if t<246:
  p=ease((t-239.45)/7.25)
  x=339+266*p+91*sin(t*1.42)
  y=1212-436*p+42*cos(t*1.92)
  z=.78+.31*p+.12*sin(t*1.66)
 else:
  q=ease((t-246)/4.59);p=ease((t-239.45)/7.25)
  x=(339+266*p+91*sin(t*1.42))*(1-q)+525*q
  y=(1212-436*p+42*cos(t*1.92))*(1-q)+823*q
  z=(.78+.31*p+.12*sin(t*1.66))*(1-q)+1.53*q
 if t<251.67:
  base=im.copy() if t>250.65 else None
  butterfly(im,t,x,y,z)
  if base is not None:cv2.addWeighted(im,1-ease((t-250.65)/1.02),base,ease((t-250.65)/1.02),0,im)
 if t>250.51:
  scatter(im,t)
  glow(im,525,823,412,win(t,250.48,252.82,1.06)*.95)
  star(im,525,823,143,win(t,250.48,252.42,.72))
  star(im,525,823,125,ease((t-253.12)/1.74))
def landing(t):
 a=ease((t-255.6)/4.79)
 im=backdrop(t)
 if t>255.74:
  w=cam(pic('灯火'),640,1090,1.03)
  w=cv2.resize(cv2.GaussianBlur(cv2.resize(w,(216,384)),(17,17),4),(1080,1920))
  w=night(w)
  f=ease((t-255.74)/3.14)
  cv2.addWeighted(im,1-.83*f,w,.83*f,0,im)
 twinkle(im,t,1650)
 zoom=1+.12*ease((t-261.4)/7.76)
 if t>256.5:
  off=403*(1-ease((t-256.5)/3.96))
  ar=pic('手心')
  if zoom>1:
   trans=cv2.getRotationMatrix2D((640,1120),0,zoom)
   ar=cv2.warpAffine(ar,trans,(1280,2200))
  over(im,ar,540,960+off,ease((t-256.5)/2.94))
  glow(im,546,937,352,.7*a)
 p=ease((t-255.32)/5.63)
 x=525+138*sin(p*2*pi)*(1-p)+18*p
 y=823-231*sin(p*pi)+105*p
 if p<1:
  for j in range(32):
   u=max(0,p-.0031*j)
   glow(im,525+138*sin(u*2*pi)*(1-u)+18*u,823-231*sin(u*pi)+105*u,10,.34*(1-j/32)*sin(p*pi))
 star(im,x,y,125,1+.1*cos(t*3))
 if t>260.33:
  for j in range(26):
   f=((t-260.33)*.37+j*.28)%1
   glow(im,542+(sin(73*j)+.05)*(84+176*f),931-271*f+21*sin(9*j),12,.85*sin(f*pi)*ease((t-260.33)/1.8))
 return im
def sequence(k,t):
 if k in [11,12]:
  p=ease((t-131.5)/13.2)
  im=cam(pic('蓝星'),605+p*85,1187-141*p,1.025+p*.14)
  twinkle(im,t,871);letter(im,t)
 elif k in (13,26):
  im=backdrop(t)
  if k==26:
   city=cam(pic('灯火'),641,1112,1.0)
   m=np.uint8(np.clip((np.arange(1920)-745)/592,0,1)*255)
   m=cv2.resize(cv2.merge([m]*3),(1080,1920))
   cv2.multiply(im,cv2.bitwise_not(m),im,scale=1/255)
   cv2.add(im,cv2.multiply(city,m,scale=1/255),im)
  shade(im,t);twinkle(im,t,1320)
  star(im,521,909,56,.78+.15*sin(t*1.62))
 elif k==14:
  p=ease((t-149.4)/5.1)
  im=cam(pic('远星'),628+46*p,1122+65*p,.93+.16*p)
  twinkle(im,t,670)
 elif k==15:
  im=backdrop(t);twinkle(im,t)
  butterfly(im,t,497+119*sin(t*1.37),891+91*cos(t*1.16),1.42+.14*sin(t*2))
 elif k==16:
  im=artshot(1,t,446,1266,1.64-.28*ease((t-159)/5.84),.45)
  glow(im,370,1070,389,.62+.05*sin(t*3))
  twinkle(im,t,1840)
 elif k in [17,18,19,20]:
  if k==17:
   p=ease((t-218)/6.12)
   im=artshot(1,t,578,1027,1.135-.189*p)
  elif k==18:
   p=ease((t-223.2)/7.8)
   im=artshot(1,t,313+164*p,426+14*p,2.59-.19*p)
  elif k==19:
   p=ease((t-230.05)/4.8)
   im=artshot(5,t,303+76*p,1326-98*p,2.13-.39*p)
  else:
   p=ease((t-234)/7)
   im=artshot(5,t,385+4*p,1078-218*p,1.99+.31*p,.65*p)
   glow(im,454,871,352,.78*p)
 elif k==21:
  p=ease((t-240)/9.8)
  im=cam(pic('灯火'),640+68*sin(t*.36),1339-p*492,1.217+.13*p)
  twinkle(im,t,890);flight(im,t)
 elif k in (22,23,24):
  if t>=255.02:im=landing(t)
  else:
   im=backdrop(t);twinkle(im,t);flight(im,t)
 elif k==25:
  p=ease((t-269.75)/9.6)
  im=cam(pic('灯火'),689-73*p,1063,1.048+.075*p)
  twinkle(im,t,824)
 return im


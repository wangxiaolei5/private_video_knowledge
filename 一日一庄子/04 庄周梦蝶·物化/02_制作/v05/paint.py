from layout import *
from random import Random

W,H=1280,2200
Y,X=np.mgrid[:H,:W].astype('f')
r=Random(22);rng=np.random.default_rng(819)
def rgb(a):return np.uint8(np.clip(a,0,255))
def color(c):return tuple(bytes.fromhex(c)) if type(c)==str else c
def stain(a,c,m):
 m=np.clip(m,0,1)
 for j,v in enumerate(color(c)):a[:,:,j]+=(v-a[:,:,j])*m
def noise(z,a=1):
 return cv2.resize(rng.standard_normal((max(2,round(H/z)),max(2,round(W/z*a))),dtype='f'),(W,H),interpolation=cv2.INTER_CUBIC)
def silk(z=260,a=1):
 s=noise(z,a)
 for i in range(1,8):s+=noise(z*.5**i,a)*(.73**i)
 return s
def render(name,a):
 Image.fromarray(rgb(a)).save(V/(name+'.png'),compress_level=2)
def ellipse(im,x,y,w,h,c,ang=0):
 cv2.ellipse(im,(round(x),round(y)),(max(1,round(w)),max(1,round(h))),ang,0,360,color(c),-1,cv2.LINE_AA)
def path(im,ps,c,w=1):
 cv2.polylines(im,[np.int32(ps)],False,color(c),max(1,round(w)),cv2.LINE_AA)
def poly(im,ps,c):cv2.fillPoly(im,[np.int32(ps)],color(c),cv2.LINE_AA)
def sky():
 a=np.full((H,W,3),(13,25,45),dtype='f')
 n=silk();n2=silk(145);n3=silk(90)
 y=Y+73*n+120*np.sin(X/211)
 dist=(.75*X+y*.66-1250)
 band=np.exp(-(dist/248)**2)
 stain(a,'235361',np.clip(.39+.26*n+np.sin(Y/330)*.31,0,1))
 stain(a,'577e85',np.clip(.55+.3*n2,0,1)*np.exp(-(dist/580)**2))
 stain(a,'aec9b9',band*np.clip(.35+.3*n2+.19*n3,0,1))
 stain(a,'edbf90',np.exp(-((dist+54*n2)/114)**2)*(.38+.32*n3+.07*n))
 stain(a,'07192a',np.clip(.14+.1*n+.28*n3,0,.87)*np.exp(-(dist/350)**2))
 a+=((noise(1)*2.35+noise(6)*1.6+noise(23)*2)+r.uniform(1,3))[:,:,None]
 a=rgb(a)
 for i in range(59000):
  x=r.randrange(W);y=r.randrange(H)
  if i>4600 and abs(dist[y,x])>r.expovariate(.0056):continue
  strength=r.uniform(.18,1)**2
  p=a[y,x]
  c=tuple(rgb(p+(np.float32(r.choice([(255,220,163),(235,255,250),(244,199,144)]))-p)*strength).tolist())
  if i<1150:ellipse(a,x,y,1+i%11//10,1,c)
  else:a[y,x]=c
 render('星河',a)
def horizon():
 a=np.array(Image.open(V/'星河.png')).astype('f')
 x=X-691;y=Y-2986
 rad=np.sqrt(x*x+y*y);d=1770-rad
 stain(a,'68b5c5',.37*np.exp(-abs(d)/93))
 stain(a,'faecc0',.85*np.exp(-((X-372)/270)**2-abs(d)/158))
 blur=silk(55,.23);terrain=silk(188,.67)
 earth=np.full_like(a,(17,51,71))
 stain(earth,'387f91',.42+.08*terrain-.001*d)
 stain(earth,'658967',np.clip((terrain-.27)*4,0,1))
 stain(earth,'caad7f',np.clip((terrain-1.4)*2,0,.8))
 cloud=np.clip(.23+.32*blur+.2*np.sin(Y/42+np.sin(X/133+Y/73)*2.4+X/137)+.08*terrain,0,1)
 stain(earth,'e1e9dc',cloud*.92)
 z=np.clip(d/760+.17+(X/1540)*.73+.04*terrain,0,1)
 stain(earth,'07182c',z*.96)
 stain(earth,'6499ad',np.exp(-abs(d)/78)*.82)
 stain(earth,'b5e7e9',np.exp(-abs(d)/12))
 for j in range(220):
  tx=r.randint(0,W-1);ty=r.randint(1220,2115)
  if terrain[ty,tx]<.49 or d[ty,tx]<80:continue
  for _ in range(58):
   xx=round(tx+r.gauss(0,14));yy=round(ty+r.gauss(0,7))
   if 0<=xx<W and 0<=yy<H:
    earth[yy,xx]=[235,167,93]
    if r.random()<.1:ellipse(earth,xx,yy,1,1,(241,173,92))
 stain(a,earth.transpose(2,0,1),np.clip(d+1,0,1))
 stain(a,'ffd48f',.83*np.exp(-((X-372)/134)**2-((d+2)/82)**2))
 stain(a,'fffdec',np.exp(-abs(d)/3)+np.exp(-((X-372)/61)**2-((d+2)/33)**2))
 render('蓝星',a)
def planet():
 a=np.array(Image.open(V/'星河.png')).astype('f')
 xx=X-675;yy=Y-1030;u=.917*xx-.399*yy;v=.399*xx+.917*yy
 rr=np.sqrt(u*u+(v*4.8)**2)
 ring=np.clip((rr-315)*.35,0,1)*np.clip((583-rr)*.29,0,1)*(.5+.37*np.sin(rr*1.21)+.1*np.sin(rr*3))
 ring*=np.where((rr>461)&(rr<486),.1,1.)
 rr2=np.hypot(xx,yy)
 stain(a,'edd6a6',ring)
 stain(a,'e3a774',.36*np.exp(-abs(rr2-267)/32))
 z=np.sqrt(np.maximum(0,267**2-rr2**2))
 light=(z*.07-xx*.49-yy*.78)/267
 wash=np.full_like(a,(20,31,45))
 s=v+26*sin(.64)+np.sin(u/114)*9+4*noise(25)+2*noise(4)
 stain(wash,'e9ab6f',.8+np.cos(s/18)*.19+.19*np.cos(s/6)+.1*np.cos(s))
 stain(wash,'fce2ab',np.maximum(light,0)**2)
 stain(wash,'101829',np.clip(.55-light*2,0,.965))
 stain(wash,'efcd99',np.exp(-abs(rr2-267)/5)*np.clip(.46+light,0,1))
 stain(a,wash.transpose(2,0,1),np.clip(267-rr2,0,1))
 stain(a,'f4d594',ring*(v>0)*.98)
 render('远星',a)
def city():
 a=np.array(Image.open(V/'星河.png')).astype('f')
 f=silk(155,.36)
 stain(a,'517687',np.exp(-((Y-1090+18*f)/377)**2)*.91)
 stain(a,'d9a175',np.exp(-((Y-1303+30*f)/206)**2)*.92)
 stain(a,'ffeeab',.83*np.exp(-((X-944)**2+(Y-767)**2)/290**2))
 stain(a,'fff3c4',(131-np.hypot(X-944,Y-767)+noise(9)*.55)*.74)
 for i in range(5):
  e=1170+i*93+np.sin(X/165+i*3.44)*111+np.sin(X/77+i)*37+silk(124)*19-abs(X-695)*.18
  stain(a,['62777a','536a75','344f5f','263f54','172e42'][i],np.clip((Y-e)/5,0,1)*(.82+.045*f))
  stain(a,'ffcf9b',.17*np.exp(-((Y-e-89+f*19)/67)**2))
 a=rgb(a)
 def roof(x,y,z,c):
  for side in [-1,1]:
   path1=[(x+side*z*n,y+z*(12*(1-(1-n/44)**2)-9*(n/44)**6))for n in range(0,45,2)]
   poly(a,path1+[(x+z*33*side,y+z*17),(x,y+17*z)],c)
   path(a,path1,'9b8e75',.62*z)
   for n in range(4,45,7):
    ex,ey=path1[n//2];path(a,[(ex,ey),(ex-3*z*side,ey+z*4)],'43515b',.7*z)
 def home(x,y,z,tower=False):
  h=27 if tower else 33
  c='152635' if z<1.8 else '101f2e'
  poly(a,[(x-32*z,y),(x-32*z,y-h*z),(x+32*z,y-h*z),(x+32*z,y)],'293443')
  for i in range(-5,6):
   if not tower and r.random()<.42:continue
   u=x+i*z*5
   path(a,[(u,y-5*z),(u,y-13*z)],r.choice(['fac478','ffc672','f29245','ffa851','804830']),2*z)
  roof(x,y-h*z,z,c)
 for j in range(12):
  z=.41+j**1.57*.082
  y=1350+35*j+5.5*j*j
  ridge=lambda xv: y+47*cos(xv/262+j*.49)+25*sin(xv/97+j*.57)+19*cos(xv/75+2*j)
  poly(a,[(0,2200)]+[(x,ridge(x)-14*z) for x in range(0,1291,10)]+[(1290,2200)],r.choice(["1c303d","203542","142637"]))
  for x in np.arange(-60,1390,57*z):
   home(x+r.uniform(-11,11)*z,ridge(x)+r.uniform(-10,13)*z,z*r.uniform(.75,1.12))
  if j==4:
   for h in range(6):
    home(390,1556-h*46,1.96-.154*h,True)
   path(a,[(390,1316),(390,1230)],'1f3040',4)
   for n in range(6):ellipse(a,390,1245+6*n,4,2,'ac8860')
 # scattered reflecting window light
 light=rgb(np.maximum(0,a[:,:,0].astype('f')-111)*(Y>1200))
 gl=cv2.resize(cv2.GaussianBlur(cv2.resize(light,(320,550)),(11,11),1.85),(W,H))
 a=rgb(a.astype('f')+gl[:,:,None]*[3.6,1.6,.4]+noise(2)[:,:,None]*2.2)
 render('灯火',a)
if __name__=='__main__':
 for fn in [sky,horizon,planet,city]:
  fn();print(fn.__name__,flush=True)


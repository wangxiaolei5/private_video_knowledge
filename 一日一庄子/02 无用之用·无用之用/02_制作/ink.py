from hills import *
import json,time,bisect,math
T,seq,subs=json.loads((D/'时轴.json').read_text('utf8'))
out=D.parent/'03_成片'
fps=24

def sat(x):return max(0.,min(x,1.))
def ease(x):
 q=sat(x);return q*q*(3-2*q)
def blend(a,b,t):return cv2.addWeighted(a,1-t,b,t,0)
def imread(name):return np.asarray(Image.open(A/(name+'.png')))
P=imread('paper');grain=cv2.merge([P]*3)
@lru_cache(8)
def art(k):
 a=imread('land%d'%k);b=imread('mirror%d'%k)
 return a,b
@lru_cache(120)
def font(sz,style='serif',wt=640):
 f=ImageFont.truetype(str(D.parents[2]/'xmfilm/assets'/(style+'.ttf')),sz)
 if style=='serif':f.set_variation_by_axes([wt])
 return f
@lru_cache(180)
def lettering(s,sz,c,style='serif',wt=640,gap=0,vertical=False,shadow=False):
 f=font(sz,style,wt);count=len(s);span=(count-1)*(sz+gap)
 w,h=([sz,sz+span] if vertical else [sz+span,sz]);img=Image.new('RGBA',(int(w+sz*.82),int(h+sz*.82)))
 d=ImageDraw.Draw(img);x0=img.width*.5;y0=img.height*.5
 for i,ch in enumerate(s):
  dx=(i-(count-1)/2)*(sz+gap)
  x=x0+(0 if vertical else dx);y=y0+(dx if vertical else 0)
  l,u,r,b=f.getbbox(ch)
  if ch=='「':x+=sz*.23
  if ch=='」':x-=sz*.23
  if ch in '，。？！、；：“”《》' and not vertical:y+=(sz*.28 if ch in '，。、' else -.29*sz if ch in '“”' else 0)
  pos=(round(x-(l+r)/2),round(y-(u+b)/2))
  if shadow:d.text((pos[0],pos[1]+3),ch,font=f,fill=(17,26,28,166),stroke_width=3,stroke_fill=(17,26,28,125))
  d.text(pos,ch,font=f,fill=C(c),stroke_width=1 if shadow else 0,stroke_fill=(14,30,32,180))
 return np.asarray(img)
def overlay(im,layer,x,y,op=1):
 if op<.002:return
 h,w=layer.shape[:2];x=round(x-w/2);y=round(y-h/2);l=max(x,0);u=max(y,0);r=min(x+w,im.shape[1]);b=min(y+h,im.shape[0])
 if l>=r or u>=b:return
 a=layer[u-y:b-y,l-x:r-x];z=im[u:b,l:r];alpha=cv2.convertScaleAbs(a[:,:,3],alpha=op)
 mask=cv2.merge([alpha]*3)
 cv2.multiply(z,cv2.bitwise_not(mask),z,scale=1/255)
 cv2.add(z,cv2.multiply(cv2.cvtColor(a,cv2.COLOR_RGBA2RGB),mask,scale=1/255),z)
def text(im,s,x,y,sz,c='253f41',style='serif',wt=640,gap=0,v=False,op=1,shadow=False):
 overlay(im,lettering(s,sz,c,style,wt,gap,v,shadow),x,y,op)
@lru_cache(12)
def sign(s,z):
 randoms=random.Random(27);im=Image.new('RGBA',(z+10,2*z+10));d=ImageDraw.Draw(im)
 d.rounded_rectangle((3,2,z+6,2*z+6),radius=6,fill='#aa3925')
 d.rounded_rectangle((6,5,z+3,2*z+3),radius=4,outline='#f3d1a0',width=1)
 for i,a in enumerate(s):
  f=font(int(.87*z),'brush');l,u,r,b=f.getbbox(a);d.text((z*.5+5-(l+r)/2,z*(.5+i)+4-(u+b)/2),a,font=f,fill='#fff3d6')
 for i in range(z*2):d.point((randoms.randint(2,z+6),randoms.randint(2,2*z+4)),fill=(200,128,99,130))
 return np.array(im)
def seal(im,x,y,s='山木',sz=40,op=1):overlay(im,sign(s,sz),x,y,op)
def fadeShade(im,start=1180,depth=.74):
 p=im[start:];n=len(p)
 y=np.linspace(0,1,n,dtype='f')
 alpha=1-(1-np.cos(y*pi))*.5*depth
 cv2.multiply(p,cv2.resize(cv2.merge([alpha]*3),(im.shape[1],n)),p,dtype=cv2.CV_8U)
def motion(im,ar,cx,cy,z=1,angle=0,center=None):
 h,w=ar.shape[:2];ox,oy=center or (w*.5,h*.5)
 M=cv2.getRotationMatrix2D((ox,oy),angle,z)
 M[0,2]+=cx-ox;M[1,2]+=cy-oy
 rect=M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]])
 left,top=map(math.floor,rect.min(axis=1));right,bottom=map(math.ceil,rect.max(axis=1))
 M[0,2]-=left;M[1,2]-=top
 u=cv2.warpAffine(ar,M,(right-left,bottom-top))
 overlay(im,u,(left+right)/2,(top+bottom)/2)
def glow(im,x,y,n,v=1):
 a,b=round(x),round(y);x0=max(0,a-n);y0=max(0,b-n);x1=min(im.shape[1],a+n);y1=min(im.shape[0],b+n)
 if x1<=x0 or y1<=y0:return
 l=im[y0:y1,x0:x1]
 z=flare(n)[y0-b+n:y1-b+n,x0-a+n:x1-a+n]
 cv2.addWeighted(l,1,z,v,0,l)
@lru_cache(16)
def flare(n):
 y,x=np.mgrid[-n:n,-n:n].astype('f');r=(x*x+y*y)/n**2
 return rgb((np.exp(-5*r)+.85*np.exp(-30*r))[:,:,None]*[92,48,9])
r=random.Random(83777)
grid=np.arange(1080,dtype='f')
sy=np.arange(H-S,dtype='f')
ux=np.tile(grid,(H-S,1))
def water(a,mirror,t,x,k):
 y=sy;src=a[S:]
 d=(np.sin(y*.126+1.6*t)+sin(t*.73)*np.sin(y*.31+1.12*t)+np.sin(y*.63-1.12*t)+.57*np.cos(y*1.1+2.4*t))*(2+.076*y)
 idx=(y*.9+4.4*np.sin(.72*y+t*1.5)+1.42*np.sin(2.5*y-t*1.3)+.034*y*np.cos(y*1.3+t*1.83)).astype('f')
 my=np.broadcast_to(idx[:,None],ux.shape).copy()
 mx=ux+x+d[:,None]
 refl=cv2.remap(mirror,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
 strength=np.clip(.58*np.exp(-y/279)+.20*np.exp(-y/23)+.023*np.sin(2.3*y+t),0,.84)
 mask=cv2.merge([np.uint8(strength*255)]*3)
 mask=cv2.resize(mask,(1080,len(src)))
 cv2.multiply(src,cv2.bitwise_not(mask),src,scale=1/255)
 cv2.add(src,cv2.multiply(refl,mask,scale=1/255),src)
 sunx=pal[k][6+1]-x
 for i in range(125):
  yy=S+8+(i*519.73)%526
  l=(yy-S)*.05
  xx=(4531*i+39*cos(i*6.24+t*.4)+t*9)%1179-65
  color=mix(pal[k][3],pal[k][4],min(.97,l/22))
  w=5+l*.7+i%23+7*cos(2*t+i*4)
  ln(a,xx,yy+2*sin(t+i),xx+w,yy+2*sin(t+i),color,1 if i%3 else 2)
 for i in range(104):
  f=(1+sin(i*271+t*1.7))*.5
  yy=S+3+i**1.26+2.3*sin(3*t+10*i);xx=sunx+(26+.81*i)*sin(35.91*i)+18*cos(t*1.3+i*.71)
  leng=(11+33*f)*(.63+i*.007)
  c=mix(pal[k][3],'fce3a9' if k!=4 else 'd5e4dd',f*.89)
  ln(a,xx-leng*.5,yy,xx+leng*.5,yy,c,1+round(f))
def bird(im,x,y,s,ph,c):
 def p(dx,dy):return (x+dx*s,y+dy*s)
 h=sin(ph)*16
 poly(im,[p(-23,h),p(-8,h*.71-4),p(0,0),p(8,h*.6-6),p(22,h*.88),p(9,h*.55-3),p(0,4),p(-8,h*.71-1)],c)
 ln(im,x,y,x+4*s,y+2*s,c,3*s)
def around(im,k,t,x):
 if k in (4,5):return
 y0=[386,451,378,643,260,665,500,476][k]
 z=1 if k in (1,3,6) else -1
 for j in range(6):
  cx=500+z*((t*39+203*k+420)%1580-790)-z*j*72
  cy=y0+38*abs(j-2.8)-30*cos(t*.4+j*.61)
  if k==0:cx=560-j*69-42*t;cy=311+12*j+30*sin(t*.5+j)
  if k==7:cy=764+39*cos(.5*t+j*.8)
  if k in (1,2,3):cy+=90
  bird(im,cx,cy,(1.15-j*.1),t*3.8+j*6.81,'374440')
@lru_cache(9)
def boat(k,flip):
 a=imread('boat%d'%k);return np.ascontiguousarray(a[:,::-1] if flip else a)
def ring(im,x,y,size,t,c,alpha=1):
 if alpha<.02:return
 w=int(size);h=int(size*.138)
 for z in [0,1]:
  radius=max(2,w-z*14);ht=max(1,h-z*3)
  cv2.ellipse(im,pt(x,y),(radius,ht),0,10+z*23,169-z*8,C(c),2 if alpha>.55 else 1,cv2.LINE_AA)
  cv2.ellipse(im,pt(x,y),(radius,ht),0,191+z*14,345-z*29,C(c),1,cv2.LINE_AA)
def barge(im,k,x,y,z,t,flip=False,rot=0,oar=False,strength=.53):
 ff=-1 if flip else 1
 xx=x;yy=y+z*3.4*sin(2*t+x*.001)
 roll=rot+sin(t*1.27+.85*k)*.85
 ar=boat(k,flip)
 w,h=round(640*z),round(280*z)
 center=(600,430);m=cv2.getRotationMatrix2D(center,roll,.5*z)
 m[0,2]+=w/2-600;m[1,2]+=h-22*z-430
 g=cv2.warpAffine(ar,m,(w,h),flags=cv2.INTER_LINEAR)
 if oar:
  # rocking sweep down to the water
  ang=sin(1.7*t);dx=ff*(118+95*ang);ax=w/2+ff*27*z;ay=h-78*z
  ln(g,ax-dx*z*.33,ay-24*z,ax+dx*z,ay+64*z,(51,42,33,255),7*z)
  ln(g,ax+dx*z*.68,ay+43*z,ax+dx*z,ay+64*z,(92,55,32,255),12*z)
 for j in range(3):
  ell(im,xx+13*j,yy+8+j*6,247*z-j*16,7*z+j,'31484b',0,1)
 overlay(im,g,xx,yy-h/2+22*z)
 hh=min(h,round(195*z));i=np.arange(hh,dtype='f')
 shifts=np.int32((np.sin(i*.37+t*2.35)+np.sin(i*1.29+t*3.1)+.86*np.sin(i*.17+t*1.6))*(2+.123*i))
 yy0=np.int32(np.clip(h-21*z-1-i*1.22+4*np.sin(.39*i+t*1.7),0,h-1))
 ref=g[yy0[:,None],(np.arange(w)-shifts[:,None])%w]
 ref[:,:,3]=np.uint8(ref[:,:,3]*(strength*(1-i[:,None]/hh)**1.46))
 overlay(im,ref,xx,yy+hh/2)
 if k:
  dx=ff*(154 if k==1 else 102)*z;dy=(-132 if k==1 else -110)*z
  gx=xx+dx+dy*roll*.01745;gy=yy+dy-dx*roll*.01745
  glow(im,gx,gy,101 if z<1 else 162,.8+.09*sin(8*t))
  for j in range(11):
   wx=gx+sin(j*91+t*1.8)*9*z;wy=yy+(21+8*j+2*sin(j+t))*z
   ln(im,wx,wy,wx+z*(17+10*sin(7*j+t*2)),wy,'e5ae65',2)
 for j in range(31):
  px=xx+((j*183.88+20*sin(j+t*1.4))%620-347)*z;py=yy+(7+j%9*4+4*cos(3*j+t*2))*z
  ln(im,px,py,px+z*(22+18*sin(j*11+t*2)),py,'d0cda8' if k!=2 else 'd3ad7e',1.3)
def shotbase(k,t,x):
 src,mir=art(k);x=round(x)
 im=src[:,x:x+1080].copy();water(im,mir,t,x,k)
 around(im,k,t,x)
 return im
def tag(im,x,y,txt,c='264442',s=66,op=1):
 text(im,txt,x,y,s,c,'brush',640,9,True,op)
@lru_cache(10)
def wash(x,y,w,h,c):
 x0,x1=max(x-w,0),min(x+w,1080);y0,y1=max(0,y-h),min(1920,y+h)
 b,a=np.mgrid[y0:y1,x0:x1].astype('f');r=((a-x)/w)**2+((b-y)/h)**2
 aa=np.uint8(np.clip((1-r)*1.32,0,1)*255)
 ar=np.empty((*aa.shape,4),'uint8');ar[:,:,:3]=C(c);ar[:,:,3]=aa
 return ar,(x0+x1)/2,(y0+y1)/2
def veil(im,x,y,w,h,c,op):overlay(im,*wash(x,y,w,h,c),op)
def willow(im,t,flip=1,low=0):
 # pointed ink leaves on long drooping twigs
 a=0 if flip>0 else 1080
 c='263e3b';d='405749'
 for j in range(10):
  xx=a+flip*(12+26*j);y0=-21-14*j+low
  q=374+153*cos(j*7.8)+33*sin(j*36)
  pts=[]
  for n in range(21):
   u=n*.05;z=xx+flip*(u*38+sin(t*1.34+j*.12+u*1.75)*u*u*52+sin(n*.31+j)*12)
   yy=y0+q*u
   pts.append((z,yy))
   if n%2==1:
    side=1 if (n//2+j)%2==0 else -1
    l=14+17*(1+sin(j*21+n*13))*.5
    dx=side*l*.6+flip*sin(t*1.4+j*.19+n*.1)*9
    poly(im,[(z,yy),(z+dx*.4-side*3,yy+l*.76),(z+dx,yy+l*1.95),(z+dx*.7+side*4,yy+l*.79)],c if j%3 else d)
  path(im,pts,c,1.6)
def reeds(im,t,side=1,h=1640):
 for j in range(17):
  x=(0 if side==1 else 1080)+side*((j*97)%295-60)
  y=h+74+(j%6)*46
  amp=(88+42*sin(j*184.6))+sin(1.64*t+j*.11)*27
  length=300+124*sin(j*123.42)
  s=-1 if j%5==0 else 1
  c='122f31' if j%3 else '26413c'
  def p(u):return (x+amp*u**1.52*s*side,y-length*u)
  path(im,[p(k/12) for k in range(13)],c,2.75)
  for k in range(3):
   xp,yp=p(.14+k*.178);sign=(-1)**(k+j);l=84+sin(j*k+3)*26
   poly(im,[(xp,yp),(xp+sign*38,yp-l*.73),(xp+sign*88,yp-l),(xp+sign*39,yp-l*.51)],c)
  if j%3==0:
   xp,yp=p(1)
   for k in range(14):
    ln(im,xp,yp,xp+side*s*(10+2*k)+11*sin(k),yp-18-3.8*k,c,2)
def flight(im,t,xx=0):
 for j in range(9):
  u=(t*.13+j*.227)%1
  x=xx+1100*u+48*sin(j*23+t*.8);y=193+872*((u+j*.23)%1)+22*sin(t*2+j)
  if x<0 or x>1080:continue
  ell(im,x,y,7+j%4,2.4,'af512e',115*sin(t*1.8+j))
@lru_cache(8)
def prop(name):return imread(name)
def window(t,start,end,span=.39):return ease((t-start)/span)*ease((end-t)/span)
def row(im,s,y,z=79,op=1,x=516,c='243f3c',style='brush',gap=6):
 text(im,s,x,y,z,c,style,660,gap,False,op)
def push(im,x,y,z):
 if z<=1.0001:return im
 m=cv2.getRotationMatrix2D((x,y),0,z)
 return cv2.warpAffine(im,m,(1080,1920),borderMode=cv2.BORDER_REFLECT)

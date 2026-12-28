from hills import *
import json,time,bisect,math
T,seq,subs=json.loads((D/'时轴.json').read_text('utf8'))
out=D.parent/'成片'
fps=24
hit=seq[7][1]-.92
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
def posterTitle(im,x,y,z=1,op=1):
 text(im,'空船之喻',x,y,round(154*z),'203435','brush',640,round(10*z),True,op)
 text(im,'一日一庄子',x-round(127*z),y-round(167*z),round(34*z),'324b46','serif',580,round(12*z),True,op)
 seal(im,x-round(127*z),y+round(27*z),'山木',round(41*z),op)
def tag(im,x,y,txt,c='264442',s=66,op=1):
 text(im,txt,x,y,s,c,'brush',640,9,True,op)
def night(im,t):
 # Warm lamp, dark timbers. A slow rack through the open window.
 u=(t-52.45)/21.1;dx=int(-38*u)
 p=-29+dx
 for x in [p+22,p+124,p+1110]:
  ln(im,x,0,x,1440,'0e1d24',47);ln(im,x+21,0,x+21,1440,'634631',5)
 for y in (102,170,1178,1273):
  ln(im,0,y,1080,y,'101e24',40);ln(im,0,y+19,1080,y+19,'775035',3)
 for j in range(10):
  x=p+j*117
  ln(im,x,102,x+56,170,'0b1f26',13);ln(im,x+56,170,x+117,102,'0b1f26',13)
 for j in range(5):ln(im,0,203+j*168,p+111,203+j*168,'0d2027',16)
 poly(im,[(0,1291),(1080,1291),(1080,1920),(0,1920)],'102027')
 for j in range(17):ln(im,0,1304+j*11,1080,1304+j*12,'1d2d31' if j%3 else '372e25',1)
 x=291+dx;theta=4*sin(1.54*t)+1.65*sin(t*2.17)
 motion(im,imread_lamp(),x,182,.83,theta,(160,0))
 glow(im,x+theta*4.43,439,306,1.35+.09*sin(7*t))
 glow(im,x+theta*4.43,439,173,.4)
 for j in range(14):
  px=x+159*sin(j*3.7+t*.35);py=(101*j-t*14)%603+252
  ell(im,px,py,1+int(j%3==0),1+int(j%3==0),'e4b66b')
@lru_cache(1)
def imread_lamp():return imread('lamp')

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
def splash(im,t,x,y,n=1):
 if not 0<=t<1.21:return
 for j in range(40):
  u=t-(j%6)*.014
  if u<0:continue
  xv=cos(89*j)*n*196;yv=-n*(228+150*sin(82*j))
  a=x+xv*u;b=y+u*(yv+461*u)
  if b>y+44:continue
  ln(im,a,b,a+.016*xv,b+.018*(yv+922*u),'fff4da',3.4 if j%3 else 5)
 for j in range(3):
  if t>j*.18:ring(im,x,y+53,(t-j*.18)*151,t,'e7d8a1',1-t)
@lru_cache(8)
def prop(name):return imread(name)
def saying(im,t,op):
 veil(im,539,535,485,598,'fbf2dc',.7*op)
 text(im,'人能虚己以游世',620,515,97,'1d3e3e','brush',670,10,True,op)
 text(im,'其孰能害之',470,472,94,'1d3e3e','brush',650,11,True,op*ease((t-95.11)/.48))
 text(im,'庄子·山木',322,618,33,'5d4933','serif',600,6,True,op)
 seal(im,321,821,'虚己',35,op)
def window(t,start,end,span=.39):return ease((t-start)/span)*ease((end-t)/span)
def row(im,s,y,z=79,op=1,x=516,c='243f3c',style='brush',gap=6):
 text(im,s,x,y,z,c,style,660,gap,False,op)
def seated(im,x,y,t):
 # distant seated boatman with a rush hat
 yy=y+3*sin(2*t+x*.001)
 def p(a,b):return (x+a,yy+b)
 poly(im,[p(-24,-42),p(-18,-76),p(-7,-87),p(3,-87),p(15,-79),p(29,-44),p(39,-32),p(0,-34),p(-16,-36)],'203836')
 ell(im,*p(-3,-91),10,13,'352b22')
 poly(im,[p(-33,-93),p(-1,-110),p(25,-93),p(4,-90)],'70512d')
 poly(im,[p(-33,-94),p(-1,-111),p(1,-95)],'c39a58')
 ln(im,*p(3,-79),*p(13,-53),'495650',4)
 ln(im,*p(-12,-75),*p(-31,-55),'1b3330',10)
def contact(ts,ncol=4,w=288,f='shots.jpg'):
 h=round(w*16/9);s=Image.new('RGB',(w*ncol,h*math.ceil(len(ts)/ncol)))
 for j,t in enumerate(ts):
  im=Image.fromarray(render(t)).resize((w,h),Image.Resampling.LANCZOS)
  s.paste(im,(w*(j%ncol),h*(j//ncol)))
 s.save(D/f,quality=94)
from walk import walker,stall
def push(im,x,y,z):
 if z<=1.0001:return im
 m=cv2.getRotationMatrix2D((x,y),0,z)
 return cv2.warpAffine(im,m,(1080,1920),borderMode=cv2.BORDER_REFLECT)
def call(im,s,y,t1,t2,t,z=88,rust=False,x=514):
 a=window(t,t1,t2,.28)
 if a:row(im,s,y,z,a,x,'973922' if rust else '233d38')
def road(x,t,shop=None):
 im=prop('lane')[:,round(x):round(x)+1080].copy()
 if shop is not None:stall(im,shop-x,1154,1.33,ease((t-13.53)/.54))
 flight(im,t)
 return im
def onstreet(t):
 x=332+174*t
 cam=125*t+max(0,t-5)*29-105*ease((t-10.35)/3.5)-360*ease((t-14.9)/5.1)
 im=road(cam,t,2377)
 if x-cam<1240:walker(im,x-cam,1259,1.067,t)
 if t>17:
  im=push(im,495,1010,1+.14*ease((t-17)/7.7))
  b=ease((t-17.4)/3)
  if b:
   blurred=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(216,384)),(7,7),1.7),(1080,1920))
   im=blend(im,blurred,.76*b)
 if t<6.79:
  row(im,'喊了两声',187,77,1-ease((t-3.04)/.38))
  call(im,'他没回头',316,.78,3.42,t,109,True)
  call(im,'换成你',180,3.35,6.79,t,73)
  call(im,'还会喊第三声吗？',313,4.28,6.79,t,88,True)
  seal(im,846,186,'寓言',35,1-ease((t-3.02)/.33))
 elif t<17.45:
  call(im,'第一声',216,6.79,10.79,t,92)
  call(im,'离得远，没听见吧',337,8.49,10.79,t,63)
  call(im,'第二声',229,10.8,16.96,t,93,True)
  if 13.6<t<16.87:
   call(im,'大爷都回头了',353,13.61,16.87,t,64)
 elif t>18.86:
  veil(im,523,472,610,543,'fff1d5',.76*ease((t-18.86)/.6))
  call(im,'他能没听见？',315,21.82,25.67,t,78)
  call(im,'瞧不起我？',452,23.48,25.67,t,117,True)
  call(im,'有点尴尬',338,18.87,21.8,t,83)
 return im
def bamboo(im,t,a,b):
 u=ease((t-30.71)/.53);r=ease((t-31.61)/.92)
 if not u:return
 # push at the empty boat's bow and withdraw
 base=(a+54,1137);tip=(b-139,1147)
 def pos(q):
  f=(q-.65*r)*u
  return (base[0]+(tip[0]-base[0])*f,base[1]+(tip[1]-base[1])*f-214*sin(pi*u)*q-129*r*q)
 for w,c in [(12,'342721'),(7,'b5894b'),(2,'eecc8c')]:ln(im,*pos(-.48),*pos(1.04),c,w)
 for j in range(4):ln(im,*pos(-.3+j*.37),*pos(-.28+j*.37),'724725',11)
def river(im,t):
 q=sat((t-26.8)/(hit-26.8));u=max(0,t-hit)
 recoil=ease(u/.72)*38+ease((t-31.43)/1.77)*255
 a=163+206*q-.29*recoil;b=1000-226*q+.86*recoil
 rock=sin(u*15)*exp(-3*u)*6
 barge(im,1,a,1206,.73,t,False,rock,True)
 barge(im,0,b,1203,.705,t,True,-rock*1.3)
 splash(im,t-hit,574,1138)
 bamboo(im,t,a,b)
def second(im,t):
 q=ease((t-33.5)/8.97)
 barge(im,1,94+174*q,1191,.817,t)
 x=980-204*q
 seated(im,x-38,1187,t)
 barge(im,2,x,1185,.775,t,True,0,False)
 for s in [35.8,36.53,41.46]:
  if s<t<s+1.55:ring(im,323+130*q,1198,48+(t-s)*138,t,'fff1cd',1-(t-s)*.64)
def take(k,t):
 if k==0:
  im=onstreet(t)
 elif k==1:
  im=shotbase(0,t,32+7*(t-25));river(im,t);reeds(im,t,1,1628)
  op=window(t,25.52,33.58,.5)
  veil(im,793,463,285,558,'fcf2de',.75*op)
  posterTitle(im,798,475,.9,op)
  text(im,'据庄子山木篇改编',684,676,24,'38483d','serif',600,4,True,op)
  im=push(im,546,1110,1+.087*ease((t-28.1)/2.74))
 elif k==2:
  im=shotbase(2,t,220-8*(t-33));second(im,t);reeds(im,t,-1,1671)
  if t<43.03:
   for s,e,words in [(33.64,35.52,'船上有人'),(35.52,38.49,'让一让'),(38.51,41.41,'第三声'),(41.42,43.02,'你故意的吧')]:
    if s<t<e:
     a=window(t,s,e,.21);veil(im,753,398,210,376,'ffefcc',.73*a);tag(im,753,398,words,'8e311b' if s>39 else '46372b',87,a)
  else:
   a=window(t,43.05,50.67,.57)
   veil(im,510,345,609,457,'fff0cc',.87*a)
   row(im,'空船撞上了',252,56,a,347,style='serif')
   row(im,'没生气',252,85,a*ease((t-45.04)/.41),758)
   b=a*ease((t-46.38)/.57)
   row(im,'还没撞上',406,55,b,311,style='serif')
   row(im,'先发火',406,85,b*ease((t-48.68)/.45),758,'993520')
 elif k==3:
  u=t-50.55;pa=ease((t-52.75)/2.85)
  v=max(0,t-54.47)
  f=u-v+.4*(1-exp(-v/.4))
  cam=2730+155*f+115*pa
  im=road(cam,t)
  walker(im,597+19*f-115*pa,1259,1.067,52.72+f,ease((t-55.46)/.4))
  im=push(im,577,1170,1+.68*pa)
  call(im,'再看那位熟人',223,50.79,52.98,t,76)
 elif k==4:
  off=round(21+157*ease((t-56.3)/10.9))
  im=prop('table')[:,off:off+1080].copy()
  q=ease((t-56.51)/.88)
  motion(im,prop('phones'),1137-587*q-(off-43)*.32,215+820*q,.708,7+35*(1-q))
  call(im,'原来他戴着耳机',260,57.03,58.98,t,76)
  call(im,'哎呀，是你啊！',197,58.94,62.09,t,78)
  call(im,'好久不见！',325,60.18,62.09,t,89,True)
  call(im,'那口气',188,62.17,67.24,t,69)
  call(im,'怎么就消了？',319,64.12,67.24,t,98,True)
 elif k==5:
  im=shotbase(3,t,80+6*(t-67));flight(im,t)
  barge(im,0,846-32*(t-67),1182,.975,t,True)
  reeds(im,t,1,1670)
  a=window(t,69.26,83.99,.45)
  veil(im,459,443,417,504,'f9f0d9',.72*a)
  tag(im,595,377,'他没回头',s=89,op=a)
  seal(im,595,646,'事实',44,a*ease((t-72.13)/.34))
  b=a*ease((t-75.79)/.4)
  tag(im,336,331,'他不想理我','883820',89,b)
  seal(im,336,646,'猜测',44,b*ease((t-78.88)/.36))
  if t>81.44:
   q=window(t,81.56,84.02)
   text(im,'是你替他说的',466,789,50,'883820','serif',650,6,False,q)
 elif k==6:
  im=shotbase(4,t,55+6*(t-84))
  barge(im,1,1012-65*(t-84),1128,.48,t,True)
  night(im,t)
  a=window(t,84.25,91.86,.68)
  tag(im,756,555,'他没听见','fff0c6',68,a)
  tag(im,640,611,'他在想事情','fff0c6',68,a*ease((t-85.75)/.57))
  tag(im,512,610,'他不想理我','ffbd7f',68,a*ease((t-87.91)/.53))
  seal(im,513,872,'猜测',41,a*ease((t-90.35)/.38))
 elif k==7:
  im=shotbase(5,t,102+5*(t-92))
  barge(im,0,358+28*(t-92),1198,.69,t)
  saying(im,t,window(t,92.52,99.17,.62))
 elif k==8:
  im=shotbase(6,t,45+5*(t-99));willow(im,t,-1)
  barge(im,1,119+35*(t-99),1180,.76,t,False,0,True)
  reeds(im,t,1,1740)
  a=window(t,99.32,107.61,.56)
  if a:
   veil(im,469,394,590,476,'fff4dc',.77*a)
   row(im,'他怎么看我？',277,87,a*ease((t-100.78)/.39),509)
   row(im,'他凭什么这样对我？',425,80,a*ease((t-102.4)/.44),508,'923b26')
   q=ease((t-104.15)/.74)
   row(im,'也许他真没听见',591,48,a*q,511,'465952','serif')
  b=window(t,107.53,111.86,.44)
  tag(im,735,354,'让一让',s=119,op=b)
  q=ease((t-113.22)/1.67);a=window(t,111.75,116.32,.43)
  veil(im,468,413,555,384,'fbf0d7',.67*a)
  row(im,'我',414,229,a,511-241*q,'9b3621')
  row(im,'让一让',413,115,a*ease((t-114.01)/.65),624)
 elif k==9:
  u=t-116.16;pa=ease((t-119.68)/4.26)
  im=road(316+151*u+281*pa,t)
  walker(im,557+23*u-281*pa,1259,1.067,t+.48)
  call(im,'第三声',233,120.55,123.56,t,107)
  call(im,'哎，等等我！',261,123.58,125.43,t,106,True)
  im=push(im,487,809,1+.113*pa)
 else:
  im=shotbase(7,t,111+4*(t-125));barge(im,1,412+38*(t-125),1188,.695,t)
  veil(im,539,331,628,444,'fff1d5',.59)
  row(im,'有时候，心里那个',246,62,1,463,'3c362a','serif',4)
  row(im,'我',242,102,1,787,'973922')
  row(im,'也得往旁边让一让',395,89,1,515,'80301f')
 return im
cuts=[0,25.47,33.53,50.48,56.28,67.11,83.92,91.91,99.02,116.03,125.24,T]
def render(t,caption=True):
 k=min(len(cuts)-2,bisect.bisect_right(cuts,t)-1);im=take(k,t)
 span=.61 if k in (1,5,6,7,8,9,10) else .39
 if k and t<cuts[k]+span:im=blend(take(k-1,t),im,ease((t-cuts[k])/span))
 fadeShade(im,1100,.86 if k in (0,3,9) else .76)
 cv2.addWeighted(im,1,grain,.84,-107.52,im)
 if t>125.34:
  a=ease((t-125.34)/.5)
  text(im,'一日一庄子',504,1430,49,'fff4d9','serif',630,8,False,a,True)
  text(im,'第一集    空船之喻',504,1506,35,'fff4d9','serif',580,4,False,a,True)
 if caption and t<125.32:
  for a,b,s,n in subs:
   if a<=t<b:
    s=s.replace('“','').replace('”','').rstrip('，。：')
    z=min(65,843//len(s)-3)
    if k in (0,3,9):veil(im,488,1433,678,140,'1b2825',.48)
    text(im,s,496,1433,z,'ffedb9' if n in (2,6,13,19,24,26,29,34,37) else 'fff9e9','serif',675,3,False,1,True)
    break
 if t>T-.54:im=cv2.convertScaleAbs(im,alpha=1-ease((t-T+.54)/.54))
 return im
if __name__=='__main__':
 contact([1,5,7.75,11.7,14.8,17.3,24.3,29.8,35,42,49.3,54.8,58,60.7,64.7,83,91,96.4,105,115.2,120,123.05,124.88,127],4,214)

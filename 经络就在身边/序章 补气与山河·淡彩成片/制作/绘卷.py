from pathlib import Path
import os,sys,math,re,json,subprocess as sp,functools
import numpy as np
D=Path(__file__).resolve().parent;os.chdir(D)
dll=os.add_dll_directory('C:/Program Files/Blender Foundation/Blender 5.3/blender.crt')
sys.path.insert(0,str(D/'lib'))
import skia as sk
from PIL import Image
import imageio_ffmpeg as ff
from math import sin,cos,pi
cache=functools.lru_cache
data=json.loads(Path('时间轴.json').read_text('utf8'))
L=[[0,0,'','']]+data['lines']; subs=data['subs'];total=data['total']
def T(i):return L[i][0]
ink='143D3D'; muted='426A63';pap='FAF1DA';red='B44127';tea='C98A4A';gold='FFCD80';jade='9FD6C4';white='FFF9E6';dark='092F32'
def clamp(x):return max(0,min(1,x))
def ease(x):
 x=clamp(x);return x*x*(3-2*x)
def step(t,d=.42):return ease((tm-t)/d)
def at(i,d=.42,delay=0):return step(T(i)+delay,d)
def span(i,j):return ease((tm-T(i))/(T(j)-T(i)))
def rhythm(i,j):return clamp((tm-T(i))/(T(j)-T(i)))
def mix(a,b,r):return a+(b-a)*r
def color(h,a=1):return (round(255*clamp(a))<<24)+int(h,16)
def paint(h,a=1,w=0):
 p=sk.Paint(AntiAlias=True)
 if type(h)==str:p.setColor(color(h,a))
 else:p.setShader(h);p.setAlphaf(clamp(a))
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def gradient(x,y,x1,y1,*cs):return sk.GradientShader.MakeLinear([(x,y),(x1,y1)],[color(c) for c in cs])
def glow(x,y,r,h,a):
 p=sk.Paint(AntiAlias=True);p.setShader(sk.GradientShader.MakeRadial((x,y),r,[color(h,a),color(h,a*.46),color(h,0)],[0,.45,1]));C.drawCircle(x,y,r,p)
def rect(x,y,w,h,c,a=1,r=0,sw=0):C.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r,paint(c,a,sw))
def dot(x,y,r,c,a=1,w=0):C.drawCircle(x,y,r,paint(c,a,w))
def oval(x,y,w,h,c,a=1,sw=0):C.drawOval(sk.Rect.MakeXYWH(x-w,y-h,2*w,2*h),paint(c,a,sw))
def line(x,y,u,v,h,w=1,a=1):C.drawLine(x,y,u,v,paint(h,a,w))
def push(x=0,y=0,s=1,rot=0):
 C.save();C.translate(x,y);C.rotate(rot);C.scale(s,s)
def pop():C.restore()
@cache(1024)
def path(seq):
 p=sk.Path()
 for g in re.findall('[MLQCZ][^MLQCZ]*',seq):
  args=[float(a) for a in g[1:].split()]
  dict(M=p.moveTo,L=p.lineTo,Q=p.quadTo,C=p.cubicTo,Z=p.close)[g[0]](*args)
 return p
def draw(seq,col,w=0,a=1,f=1):
 p=path(seq) if isinstance(seq,str) else seq
 if f<1:
  if f<=0:return
  m=sk.PathMeasure(p,False);p=sk.Path();m.getSegment(0,m.getLength()*f,p,True)
 C.drawPath(p,paint(col,a,w))
def pt(seq,f):
 m=sk.PathMeasure(path(seq),False);z=m.getPosTan(m.getLength()*clamp(f))[0];return z.x(),z.y()
faces={a:sk.Typeface.MakeFromFile('C:/Windows/Fonts/'+b) for a,b in dict(k='simkai.ttf',s='simsun.ttc',f='simfang.ttf',r='msyh.ttc',b='msyhbd.ttc',l='msyhl.ttc',g='georgia.ttf').items()}
@cache(320)
def font(n,z):
 f=sk.Font(faces[n],z);f.setSubpixel(True);f.setHinting(sk.FontHinting.kNone);return f
def txt(x,y,t,z,c=ink,n='r',a=1,align=0,maxw=0,bold=0):
 if a<=0 or not t:return
 f=font(n,z);w=f.measureText(t)
 if maxw and w>maxw:f=font(n,round(z*maxw/w,1));w=f.measureText(t)
 x=x-(align+1)*w/2
 y=y+f.getSize()*(.333 if n in 'rblg' else .342)
 C.drawString(t,x,y,f,paint(c,a))
 if bold:C.drawString(t,x,y,f,paint(c,a,bold))
def vert(x,y,s,z,c=ink,n='k',a=1):
 for j,k in enumerate(s):txt(x,y+j*z*1.18,k,z,c,n,a)
def seal(x,y,t='经络',sz=23):
 rect(x-sz*.74,y-sz*1.21,sz*1.48,sz*2.55,red,1,4)
 rect(x-sz*.74+3,y-sz*1.21+3,sz*1.48-6,sz*2.55-6,pap,.84,3,1)
 vert(x,y-sz*.55,t,sz*.91,white)
def sign(x,y,t,z=24,c=red):
 w=z*len(t)+36;rect(x-w/2,y-z*.87,w,z*1.74,c,1,4);txt(x,y-1,t,z,white,'b')
def birds(x,y,s=1):
 for j in range(3):
  push(x+40*j+7*tm%32,y+[0,-26,-13][j]+4*sin(tm+j),s*(1-.19*j))
  C.scale(1,1+.48*sin(tm*2.3+j))
  draw('M-24 -12 Q-6 -11 0 0 Q8 -13 24 -7 Q9 -7 0 5 Q-8 -6 -24 -12',ink,0,.82);pop()
def branch(x,y,scale=1):
 push(x,y,scale,1.8*sin(tm*1.15))
 draw('M0 0 Q100 38 179 158 Q96 49 0 20Z',ink,0,.65)
 for j,(a,b,r) in enumerate([(20,18,73),(46,31,55),(73,53,79),(73,53,-6),(100,76,46),(119,93,0),(140,116,65),(160,137,25)]):
  push(a,b,1-.033*j,r+3*sin(tm+j));draw('M0 0 Q18 -14 85 14 Q34 4 0 0',muted,0,.68);draw('M0 0 Q22 5 58 54 Q21 32 0 0',ink,0,.69);pop()
 pop()

def trace(seq,pct,sz=4,c=gold):
 if pct<=0:return
 for w,al in [(sz*5,.06),(sz*2.4,.16),(sz,.98),(sz*.36,.95)]:draw(seq,c if w>=sz else white,w,al,pct)
 x,y=pt(seq,pct);glow(x,y,sz*7,c,.7);dot(x,y,sz*1.44,white)
def pulse(x,y,r,c=gold):
 glow(x,y,1.8*r,c,.66)
 u=tm*.79%1;dot(x,y,(.5+.9*u)*r,c,1-u,2.1);dot(x,y,r*.43,c,.75,1.8);dot(x,y,4,white)
stone='265552';teal='236E69';mint='9DC4AC';sun='D85836';rice='FCF3DA';coffee='795A3C';bright='FFE4A3'
def fade(c1,c2,progress):
 return ''.join('%02x'%int(mix(int(c1[k:k+2],16),int(c2[k:k+2],16),progress)) for k in [0,2,4])
def label(x,y,t,z=30,c=ink,fc=rice,a=1):
 w=z*len(t)+35;rect(x-w*.5,y-z*.85,w,z*1.7,fc,a*.97,4)
 txt(x,y-1,t,z,c,'k',a,bold=1)
def leader(x,y,x1,y1,t,side=1,c=red,a=1):
 w=32*len(t)+16
 line(x,y,x1,y1,c,2,a);line(x1,y1,x1+w*side,y1,c,2,a);dot(x,y,5,c,a)
 txt(x1+w*.5*side,y1-28,t,30,c,'b',a)
def head(small,title,a=1,y=238,sub='',col=ink):
 txt(360,148,small,24,red,'f',a,bold=.6)
 line(65,148,147,148,tea,1.3,.72*a);line(573,148,655,148,tea,1.3,.72*a)
 txt(360,y+13*(1-a),title,59,col,'k',a,0,626,1.4)
 if sub:txt(360,y+71,sub,26,muted,'r',a)
def chop(x,y,t,col=ink):
 push(x,y);rect(-32,-66,64,133,rice,.93,3);rect(-30,-64,60,129,col,.9,2,1.7);vert(0,-26,t,40,col,'k');pop()
def pens(seq,c,w,v):
 draw(seq,c,w,.17)
def wave(i,delay=0,duration=1):return step(T(i)+delay,duration)
def disk(x,y,r,f,col=ink):
 dot(x,y,r+8,coffee,.53,1.5);dot(x,y,r,col)
 push(x,y);p=sk.Path();p.addCircle(0,0,r);C.clipPath(p,doAntiAlias=True);f();pop()
@cache(20)
def art(name):
 return sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(name+'.png'))
def plate(name,x=0,y=0,w=580,h=603):
 C.drawImageRect(art(name),sk.Rect.MakeXYWH(x,y,w,h),sk.SamplingOptions(sk.FilterMode.kLinear))
def arcframe(x=360,y=600,r=304):
 for m in (r,r+9):dot(x,y,m,coffee,.33,1.2)
 for j in range(60):
  a=pi*j/30
  line(x+r*sin(a),y+r*cos(a),x+(r-7*(2 if j%5==0 else 1))*sin(a),y+(r-7*(2 if j%5==0 else 1))*cos(a),tea,1,.63)
def cliprect(x,y,w,h):C.clipRect(sk.Rect.MakeXYWH(x,y,w,h),doAntiAlias=True)
def callout(x,y,a,b,name,side=1,code='',fadeIn=1):
 if fadeIn<=0:return
 fc=red
 w=82 if not code else 147
 line(x,y,a,b,ink,1.5,fadeIn);line(a,b,a+w*side,b,ink,1.6,fadeIn)
 dot(x,y,5,fc,fadeIn)
 cx=a+w*.5*side
 rect(cx-w/2-2,b-42,w+4,40,rice,.90*fadeIn,4)
 txt(cx-27 if code else cx,b-23,name,30,ink,'k',fadeIn,bold=.81)
 if code:txt(cx+38,b-21,code,19,red,'r',fadeIn)
lu=[(-1.24,4.63),(-1.27,4.9),(-1.91,4.14),(-1.96,3.85),(-2.32,2.44),(-2.57,1.61),(-2.93,.49),(-2.97,.32),(-3.05,.09),(-3.47,-.29),(-3.91,-.58)]
def bead(x,y,r=6,a=1):
 dot(x,y,r*1.42,ink,a);dot(x,y,r*1.17,bright,a);dot(x,y,r*.79,red,a);dot(x-r*.14,y-r*.18,r*.33,white,a)
def guide(x,y,scale,pr):
 seq='M-1.24 4.63 L-1.27 4.9 Q-1.74 4.88 -1.91 4.14 L-1.96 3.85 Q-2.1 3.3 -2.32 2.44 L-2.57 1.61 L-2.93 .49 L-2.97 .32 L-3.05 .09 Q-3.23 -.17 -3.47 -.29 L-3.91 -.58'
 push(x,y);C.scale(scale,-scale)
 for col,w in [(ink,7.5),(gold,4.6),('FFF8DB',1.3)]:draw(seq,col,w/scale,.97,pr)
 pop()
 for j,(xx,yy) in enumerate(lu[:10]):
  if j<=9 and pr>=[0,.039,.198,.243,.445,.58,.755,.795,.838,.928][j]:bead(x+xx*scale,y-yy*scale,6.7 if scale>120 else 4.6)
 if .01<pr<.999:
  xx,yy=pt(seq,pr);glow(x+xx*scale,y-yy*scale,20,'F9B749',.83)
def figure(mark=False):
 if not mark:
  f=1+.013*sin(.88*tm)
  plate('总览',360-175*f,621-319*f,350*f,638*f)
 else:
  sc=61.4
  left=358-sc*10.7*(1380/1620)/2
  push();cliprect(0,287,720,668)
  plate('单经',left,291,sc*10.7*1380/1620,sc*10.7)
  guide(358,291+(5.35+3.05)*sc,sc,at(47,1.53));pop()
def overview(mark=False):
 backdrop('paper')
 head('手太阴肺经   /   右侧示意' if mark else '中 医 经 络 图 解','胸前，肘窝，手腕' if mark else '内联脏腑，外达四肢')
 arcframe(360,617,279)
 figure(mark)
 if mark:
  for j,(a,b,s,k) in enumerate([(116,470,'胸前',0),(97,637,'肘窝',4),(266,811,'手腕',8)]):
   x,y=lu[k];callout(358+61.4*x,291+61.4*(8.40-y),a,b,s,-1 if k<8 else 1,fadeIn=at(47,.38,.73*j))
  label(437,915,'体表一段',25,muted,rice)
 else:label(360,985,'《灵枢·海论》意译',25,red,rice,at(31))
def armplate():
 backdrop('paper');head('手太阴肺经   /   右侧','胸前至肘窝')
 sc=170+4*at(58,2.8);x=356+1.24*sc;y=478+4.63*sc
 push();cliprect(0,297,720,665)
 plate('胸部',x-3.64*sc,y-5.99*sc,4.5*sc,4.5*sc)
 guide(x,y,sc,min(.456,.01+.446*at(58,2.36)))
 for j,(name,a,b,side) in enumerate([('中府',438,526,1),('云门',253,390,-1),('天府',160,565,-1),('侠白',364,689,1),('尺泽',169,886,-1)]):
  xx,yy=lu[j];callout(x+xx*sc,y-yy*sc,a,b,name,side,f'LU{j+1}',at(58,.3,[.1,.55,1.23,1.54,1.98][j]))
 pop()
 txt(360,989,'体表穴位示意  ·  非取穴定位图',22,muted,'r')
def wristplate():
 backdrop('paper');head('手太阴肺经   /   右侧掌面','前臂至手掌')
 sc=193+5*at(59,4);x=318+3.05*sc;y=719+.09*sc
 push();cliprect(0,301,720,665)
 push();cliprect(0,287,535,700);plate('腕部',x-(2.93+4.25*1100/2600)*sc,y-2.665*sc,sc*4.25*1100/1300,sc*4.25);pop()
 guide(x,y,sc,.442+.558*at(59,2.38))
 for j,(name,a,b,side) in enumerate([('孔最',451,387,1),('列缺',224,565,-1),('经渠',466,646,1),('太渊',453,762,1),('鱼际',372,878,1)]):
  xx,yy=lu[j+5];callout(x+xx*sc,y-yy*sc,a,b,name,side,f'LU{j+6}',at(59,.3,.16+.41*j))
 pop();txt(360,989,'体表穴位示意  ·  非取穴定位图',22,muted,'r')
def lu11():
 backdrop('paper');head('手太阴肺经   /   右拇指','少商穴')
 arcframe(354,638,280)
 z=1.21+.068*at(61,3)
 def detail():
  push(-578*z,-527*z,z)
  plate('拇指背',0,0,950,950)
  q='M614 571 Q609 555 631 542 Q645 536 662 547 Q699 575 710 606 Q705 625 677 626 Q641 614 614 571Z'
  draw(q,gradient(632,548,667,625,'D6B597','FDF0D7','EACEAF'),0,.72);draw(q,coffee,1.3,.65)
  draw('M619 566 Q627 551 643 549',white,2.1,.85);bead(627,531,8.6,at(61,.4));pop()
 disk(354,638,268,detail,'DCE4D2')
 callout(354+49*z,638+4*z,446,467,'少商',1,'LU11',at(61,.43))
 txt(360,965,'拇指桡侧  ·  指甲根角旁',30,ink,'k',at(61))
src=D.parent/'回传原图'
@cache(36)
def img(s):
 p=src/(s+'.png') if re.fullmatch('[ABCD]..',s) else D/(s+'.png')
 im=Image.open(p).convert('RGBA')
 return sk.Image.fromarray(np.asarray(im),colorType=sk.ColorType.kRGBA_8888_ColorType)
samp=sk.SamplingOptions(sk.FilterMode.kLinear)
def pic(s,cx,cy,w,a=1):
 if a<=0:return
 im=img(s);h=im.height()*w/im.width()
 C.drawImageRect(im,sk.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h),samp,paint(white,a))
def backdrop(which,zoom=1,x=0,y=0):
 pic({'paper':'C03','lake':'C01','night':'C05'}[which],360+x,640+y,720*zoom)
 if which=='paper':
  p=sk.GradientShader.MakeLinear([(0,888),(0,1280)],[color('F8F3EA',0),color('F8F3EA',.76),color('F8F3EA',.48),color('F8F3EA',0)],[0,.23,.6,1])
  rect(0,888,720,392,p)
def base():backdrop('night')
def medallion(s,x,y,r,z=1):
 disk(x,y,r,lambda:pic(s,0,0,r*2*z),rice)
 dot(x,y,r,bright if s.startswith('B') else coffee,.72,1.45)
def mist(x,y,scale=.8,c='FFFCF4',a=1):
 push(x,y,scale)
 for j in range(3):
  p=sk.Path()
  for k in range(47):
   f=k/46;xx=32*(j-1)+18*f+f*24*sin(5.8*f+1.9*tm+j*1.8)+8*sin(tm+j+9*f)
   if k:p.lineTo(xx,-f*188)
   else:p.moveTo(xx,0)
  for w,b in [(21,.042),(10,.072),(3,.14)]:
   pt0=paint(c,a*b,w);pt0.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,w/2))
   C.drawPath(p,pt0)
 pop()
def hero(y=652):
 z=1.04+.06*sin(tm*.55)
 medallion("B01",360,y,290,z);mist(362,y-36,1.12)
def riverboat():
 x=262-33*sin(tm*.43)
 y=876+2*sin(tm*1.45)
 pic('行舟',x,y,312)
 for j in range(4):
  u=(tm*.54+j/4)%1
  line(x-54+u*20,y+38+19*u,x+99-62*u,y+38+19*u,'588780',1.6,.64*(1-u))
 birds(135+32*sin(tm*.51),404+18*sin(tm*.41),.62)
def haze(a=1):
 for w,h,v in [(230,56,.45),(204,43,.48)]:
  f=paint('FCF5E6',v*a);f.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,41))
  C.drawOval(sk.Rect.MakeXYWH(224-w,284-h,w*2,h*2),f)
def lake():
 backdrop('lake',1.035+.021*sin(tm*.41),4*sin(tm*.14))
 riverboat();haze()
def teaLake():
 base()
 t=tm-T(8)+.42
 z=ease(t/5.12)
 R=269+27*span(4,8)+489*z
 push();p=sk.Path();p.addCircle(360,657,R);C.clipPath(p,doAntiAlias=True)
 pic('B04',360,657,R*2.30)
 v=1.03+.18*(1-z)
 pic('C01',360,640+60*(1-z),720*v,(.13+.24*span(4,8))+.63*ease(t/2.5))
 if z>.59:
  riverboat()
 if t>0:
  for j in range(6):
   b=t-j*.245;rr=8+159*b+21*b*b
   if b>=0:
    dot(360,655,rr,white,.74*clamp(1-b/4.25),2.3);dot(360,655,rr+5,ink,.23*clamp(1-b/4.25),2.1)
 pop()
 dot(360,657,R,bright,.86,3);dot(360,657,R+10,bright,.58,1.3)
 if -.055<=t:glow(360,655,175,gold,.6*clamp(1-t/.55))
 if tm>T(6) and t<0:
  u=clamp(1+t/3.55)
  push(360,350+277*u**2,.77)
  glow(0,0,74,gold,.61)
  draw('M0 -70 Q-6 -41 -31 -16 C-64 58 65 58 30 -17 Q7 -41 0 -70Z',gradient(-30,-7,22,40,'FFF4D9','F9BD6A','783916'))
  draw('M-24 -12 Q-31 2 -19 13',white,3.7)
  pop()
 if t<0:txt(360,223,'补的到底是什么？' if tm<T(6) else '气，怎么走遍全身？',62,rice,'k',bold=1.3)
 if t>2.39:
  haze(ease((t-2.39)/.75))
  txt(219,187,'一盏水',64,ink,'k',ease((t-2.39)/.91),bold=1.6)
  txt(219,269,'一幅山河',62,ink,'k',ease((t-2.91)/.95),bold=1.6)
mainriver='M512 98 C456 119 472 125 461 153 C443 184 403 164 383 197 C364 245 279 220 269 269 Q260 298 318 313 C375 330 367 411 264 404 Q193 402 176 437 C145 502 124 457 84 501'
flows=['M266 255 Q258 244 244 241 C232 237 250 219 220 216 C192 215 219 190 181 190 C153 190 167 165 148 155 L109 143','M352 338 C379 318 398 342 425 315 C451 300 457 328 480 297 Q487 287 519 286 L551 265','M182 419 Q167 412 153 401 Q146 396 131 399 Q110 401 111 381 L82 369','M284 409 C323 428 272 447 309 460 Q339 468 340 483 C389 495 356 499 406 531']
def atlas(mode):
 backdrop('paper');head('山 水 作 比','经脉与络脉' if tm<T(30) else '经脉 ＋ 络脉 ＝ 经络')
 medallion('C02',360,621,297,1.011)
 push(60,321)
 q=wave(27,-.12,4.3);b=wave(29,-.65,2.15)
 trace(mainriver,q,4.7,'FFC86B')
 for j,z in enumerate(flows):trace(z,clamp(b*1.72-j*.235),3.3,'FFB761')
 pop()
 if tm>T(27)+.85:label(285,442,'江河主干 · 经脉',29,ink,rice,at(27,.6,.86))
 if tm>T(29)-.25:label(509,727,'分支 · 络脉',29,ink,rice,at(29,.4,-.25))
def page(quote,src,i,n=0):
 backdrop('paper');branch(-33,103,.79)
 push(360,582+6*sin(tm*.55),1+.02*at(i,7),-.9+.45*sin(tm*.4))
 shadowpen=paint(ink,.25);shadowpen.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,14))
 C.drawRect(sk.Rect.MakeXYWH(-240,-329,512,695),shadowpen)
 pic('书页',13,1,626)
 for k in [-135,135]:line(k,-285,k,277,tea,1.1,.63)
 vert(163,-215,'黄帝内经',33,ink);vert(-166,-168,src,29,muted,'f')
 for j,s in enumerate(quote):
  x=(len(quote)-1)*44-j*88
  for k,char in enumerate(s):
   a=step(T(i)+j*(.65 if i==56 else 1.24)+k*(.13 if i==56 else .19)-.16,.37)
   txt(x,(k-(len(s)-1)*.5)*(73 if len(s)>6 else 82)+12*(1-a),char,61 if len(s)>6 else 65,red if char in '经隧' else ink,'k',a,bold=1.4)
 seal(-165,200,'节选',23)
 pop()
 txt(360,151,'原  文     /     '+src,28,ink,'f')
def ending(i):
 backdrop('paper')
 if i==55:
  head('下 一 期   /   肺 经','为什么会讲到肺？')
  arcframe(360,616,269);disk(360,616,248,nosepic,'EDDBB1')
  label(363,938,'鼻塞有多种可能原因',31,ink,rice)
 else:
  head('下一期   ·   手太阴肺经','从鼻子说起')
  txt(360,324,'一直讲到大拇指',57,ink,'k',bold=1.2)
  def smallnose():
   push(0,0,.55);nosepic();pop()
  def handside():
   push(3,-12,1.04);plate('手掌',-141,-152,290,353);pop()
  disk(184,634,138,smallnose,'FFF1D2')
  disk(532,634,138,handside,'D6E1CA')
  txt(360,642,'？',54,red,'k',at(63))
  txt(184,841,'鼻子',42,ink,'k');txt(532,841,'拇指端',42,ink,'k')
  seal(358,948,'待续',25)

def signs():
 backdrop('paper');head('经 络 就 在 身 边','十二正经，十二期')
 names=['肺','大肠','胃','脾','心','小肠','膀胱','肾','心包','三焦','胆','肝']
 for r in [208,216,272,280]:dot(360,605,r,coffee,.54,1.2)
 for j,w in enumerate(names):
  x=360+243*sin(j*pi/6);y=605-243*cos(j*pi/6)
  u=at(43,.48,j*.315-.07)
  dot(x,y,45,ink if j else red,u);txt(x,y,w,33,white,'k',u,bold=.9)
 txt(360,553,'第一期',39,red,'k',at(45))
 txt(360,643,'手太阴肺经',55,ink,'k',at(45,.5,.28),bold=1)
 txt(360,947,'读原文    找路线    认穴位',33,muted,'k',at(44))

def nosepic():
 pic('A09',0,0,526+5*sin(tm*.95))
 for k in range(3):
  push(-135+(tm*.38+k*.32)%1*13,54+k*13+2*sin(tm*1.7+k),.85)
  draw('M-4 0 Q16 -8 36 -2 Q58 6 72 -6',muted,1.74,.41)
  pop()
def cupHand(q):
 x=326-28*q;y=647-137*q+2*sin(tm*1.9);s=1.97+.12*q
 push(x,y,s,-1.7+1.8*q)
 pic('托杯',62,44,600)
 mist(0,-2,.58,white,.76);pop()
def teaScene(i):
 if i==32:cupHand(.32*at(32,2));return
 u=at(i,.21,2.48 if i==16 else 2.21)
 if i==39:u=1-u
 def teaArt():
  z=626+18*at(i,5)
  pic('A03',0,0,z);pic('A04',0,0,z,u)
  mist(-103,76-32*u,.44,white,.68)
 disk(360,678,287,teaArt,rice)
 dot(360,678,287,coffee,.67,1.4)
def window(n):
 if n:base()
 else:backdrop('paper')
 def view():
  if n:pic('A08',0,0,674+28*at(53,4.4))
  else:
   z=673+18*at(51,5.3)
   pic('A06',0,0,z);pic('A07',0,0,z,at(52,.18,.41))
 disk(360,585,309,view,rice)
 dot(360,585,309,bright if n else coffee,.74,1.5)
 txt(360,190,'入夜，鼻塞难眠' if n else '清晨，喷嚏连连',51,white if n else ink,'k',bold=1.1)
 txt(360,958,'反复鼻塞影响睡眠，建议就医',29,white if n else red,'r')
def story(i):
 if i==1:
  base();hero(658)
  txt(313,251,'人活一口',96,white,'k',bold=1.7);txt(552,251,'气',96,gold,'k',bold=1.7)
 elif i==2:
  base()
  if tm<5.22:
   medallion('B02',360,650,288,1.02+.08*at(2,2.5))
   txt(360,246,'喝黄芪水',73,rice,'k',bold=1.5)
  else:
   medallion('B03',360,650,288,1.01+.059*step(5.2,1.2))
   txt(360,246,'吃人参',73,rice,'k',bold=1.5)
 elif i==3:
  base();z=721+7*at(3,1.8)
  pic('A01',360,579,z);pic('A02',360,579,z,at(3,.49,.4))
  txt(360,151,'练八段锦',51,ink,'k',bold=1.65)
 elif i in (4,8):teaLake()
 elif i==10:
  lake();txt(235,195,'江河纵横',67,ink,'k',bold=1.6);txt(235,285,'滋养大地',67,ink,'k',at(10,.7,.41),bold=1.6)
 elif i==12:
  backdrop('paper');head('古 人 眼 中 的 身 体','一张联系全身的网')
  medallion('C02',194,579,143,1.03)
  disk(526,579,143,lambda:plate("斜面",-123,-139,246,304),'EFE0BB')
  txt(194,783,'大地有江河',35,muted,'k')
  txt(526,783,'人体有经络',35,muted,'k',at(13))
  txt(360,911,'经络',81,red,'k',at(13,.47,.5),bold=1.9)
 elif i==14:
  backdrop('paper');head('中 医 基 础','气')
  arcframe(360,611,267)
  figure(False)
  label(360,984,'维持生命活动的基本物质之一',33,ink,rice,at(15))
 elif i in [16,32,39]:
  backdrop('paper');branch(-45,116,.55)
  if i==16:
   head('中 医 基 础','补气，针对气虚')
   txt(360,332,'是否气虚，需由专业人员辨证',31,red,'r',at(17,.7,.57))
  if i==32:head('从 古 书 回 到 日 常','学经络，有什么用？')
  if i==39:head('古 人 如 何 理 解 身 体','气血怎样滋养双手？')
  teaScene(i)
 elif i==19:
  lake();txt(217,212,'以营气为例',54,red,'k',at(20),bold=1);txt(247,300,'气沿什么路走？',53,ink,'k',bold=1.2)
 elif i in (21,23):page(['行于经隧','常营无已','终而复始'],'灵枢·营气',21)
 elif i==25:page(['经脉十二者','外合于十二经水'],'灵枢·经水',25)
 elif i==27:atlas(2)
 elif i==33:page(['濡筋骨','利关节'],'灵枢·本藏',33)
 elif i==35:
  base()
  for j,w in enumerate(['弯肘','转腕','拇指扶杯']):
   txt([129,304,536][j],245,w,51,gold if j==2 else rice,'k',at(36,.42,j*.65-.1),bold=1.4)
  cupHand(span(35,37))
 elif i==41:
  base();hero(706)
  txt(360,215,'要补气？要通经络？',60,white,'k',at(41),bold=1)
  txt(360,333,'凭什么判断？',75,gold,'k',at(42,.51,.39),bold=1.4)
 elif i==43:signs()
 elif i in [46,49]:
  lake()
  txt(240,202,'一个身体小问题' if i==46 else '日常如何保健？',52,ink,'k',bold=1.2)
  txt(241,293,'从古书里找线索' if i==46 else '何时应该就医？',48,ink,'k',at(46 if i==46 else 50,.51,.2),bold=1.2)
 elif i in (51,53):window(i==53)
 elif i==56:page(['肺气通于鼻','肺和则鼻','能知臭香矣'],'灵枢·脉度',56)
def render(t,scale=1.5,still=False):
 global C,tm
 tm=t
 W,H=round(720*scale),round(1280*scale)
 arr=np.empty((H,W,4),np.uint8)
 screen=sk.Surface(arr,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 C=screen.getCanvas();C.scale(scale,scale)
 idx=max([1]+[j for j in [2,3,4,8,10,12,14,16,19,21,23,25,27,31,32,33,35,39,41,43,46,47,49,51,53,55,56,58,59,61,63] if t>=T(j)-.11])
 if idx==31 or idx==47:overview(idx==47)
 elif idx==55 or idx==63:ending(idx)
 elif idx==58:armplate()
 elif idx==59:wristplate()
 elif idx==61:lu11()
 else:story(idx)
 n=idx in [1,2,3,4,8,10,19,35,41,46,49,53]
 if idx in (3,8,10,19,46,49):
  p=sk.GradientShader.MakeLinear([(0,930),(0,1280)],[color(ink,0),color(ink,.79),color(ink,.92)],[0,.39,1])
  rect(0,930,720,350,p)
 darkTop=idx in [1,2,4,35,41,53] or (idx==8 and tm<T(8)+3.14)
 if idx==8 and tm>T(8)+1.38:rect(0,0,720,114,ink,step(T(8)+1.38,.38)*(1-step(T(8)+2.95,.34)))
 seal(60,71,'经络',20);txt(92,71,'经 络 就 在 身 边',23,ink if not darkTop else white,'r',1,-1)
 txt(659,71,'序 章   /   入 门',21,muted if not darkTop else rice,'r',1,1)
 line(46,110,669,110,coffee if not darkTop else rice,1,.42)
 if idx in [12,21,27,33,43,56,63]:
  u=step(T(idx)-.125,.29)
  if u<1:
   xx=770*u
   rect(xx,0,750,1280,rice,.95)
   rect(xx-35,0,35,1280,gradient(xx-35,0,xx,0,'D4C295','FEF7DC'),.78)
 if not still:
  push(0,103 if idx==3 else 0)
  for b,e,s in subs:
   if b-.012<=t<=e:
    txt(360,1052,s,42,ink if n else rice,'b',1,0,609,5)
    txt(360,1050,s,42,white if n else ink,'b',1,0,609);break
  rect(138,1111,444,44,ink if n else rice,.77,25)
  txt(360,1132,'中医文化科普   ·   示意图不作诊疗依据',20,white if n else ink,'r')
  pop()
  if tm>total-.75:rect(0,0,720,1280,ink,step(total-.75,.75))
 return arr
def sheet(nums,out='分镜预览.jpg',nc=5):
 grid=Image.new('RGB',(nc*252,math.ceil(len(nums)/nc)*448),'#ebe2ce')
 for j,t in enumerate(nums):
  a=render(t,.75)
  grid.paste(Image.fromarray(a[:,:,[2,1,0]]).resize((252,448),Image.Resampling.LANCZOS),(j%nc*252,j//nc*448))
 grid.save(out,quality=94,subsampling=0)


fps=25
N=round(total*fps)
parts=[0]+[int(T(i)*fps)-4 for i in [18,34,50]]+[N]
def movie(idx):
 import time
 out=f'段落{idx+1}.mp4'
 cmd=[ff.get_ffmpeg_exe(),'-nostdin','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgra','-r',str(fps),'-i','-','-an','-c:v','libx264','-crf','16','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-video_track_timescale','25000',out]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 ts=time.time()
 for j in range(parts[idx],parts[idx+1]):
  a=render(j/fps)
  p.stdin.write(memoryview(a))
  if j%250==0:print(idx+1,j,parts[idx+1],round(time.time()-ts,2),flush=True)
 p.stdin.close();assert p.wait()==0
 print('OK',out,round(time.time()-ts,2),flush=True)

def join():
 Path('片段.txt').write_text(''.join("file '段落%d.mp4'\n"%j for j in range(1,5)),'utf8')
 sp.run([ff.get_ffmpeg_exe(),'-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i','片段.txt','-map','0:v:0','-an','-c:v','copy','-movflags','+faststart','../序章 人活一口气，补的到底是什么·无声版.mp4'],check=True)
if __name__=='__main__':
 if 'join' in sys.argv:join()
 elif 'render' in sys.argv:
  import concurrent.futures as cf
  jobs=list(map(int,sys.argv[2:])) or [1,2,3,4]
  with cf.ProcessPoolExecutor(max_workers=4) as pool:list(pool.map(movie,[j-1 for j in jobs]))
  if len(jobs)==4:join()

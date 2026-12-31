from layout import *
sys.path.insert(0,str(V/'libs'))
import skia as sk
import random
@lru_cache(500)
def C(s):
 if s is None:return 0
 if type(s)!=str:return s
 return (0xff000000 if len(s)==6 else 0)|int(s,16)
def lineg(x,y,X,Y,*c):return sk.GradientShader.MakeLinear([(x,y),(X,Y)],[C(v) for v in c])
def rad(x,y,r,*c):return sk.GradientShader.MakeRadial((x,y),float(r),[C(v) for v in c])
def style(c,w=0):
 p=sk.Paint(AntiAlias=True)
 if isinstance(c,sk.Shader):p.setShader(c)
 else:p.setColor(C(c))
 if w:
  p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(sk.Paint.kRound_Join);p.setStrokeCap(sk.Paint.kRound_Cap)
 return p
def curve(a):
 p=sk.Path();p.moveTo(*a[0])
 for u in a[1:]:
  if len(u)==6:p.cubicTo(*u)
  elif len(u)==4:p.quadTo(*u)
  elif len(u)==2:p.lineTo(*u)
  else:p.close()
 return p
class Pen:
 def __init__(s,w=1080,h=1920):
  s.buf=np.zeros((h,w,4),'uint8');s.surf=sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(w,h,sk.kRGBA_8888_ColorType,sk.kPremul_AlphaType),s.buf)
  s.c=s.surf.getCanvas()
 def move(s,x=0,y=0,z=1,a=0,flip=1):
  s.c.save();s.c.translate(float(x),float(y));s.c.rotate(float(a));s.c.scale(z*flip,z)
 def pop(s):s.c.restore()
 def rect(s,x,y,w,h,c,r=0):
  s.c.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r,style(c))
 def e(s,x,y,w,h,c,a=0):
  if a:s.move(x,y,1,a);x=y=0
  s.c.drawOval(sk.Rect.MakeLTRB(x-w,y-h,x+w,y+h),style(c))
  if a:s.pop()
 def glow(s,x,y,r,cl='ffb948',a=.6):
  z=round(sat(a)*255)
  s.e(x,y,r,r,rad(x,y,r,z*16777216+C(cl)%16777216,round(z*.31)*16777216+C(cl)%16777216,0x00f89c45))
 def p(s,c,*a,ink=None,w=1):
  pt=curve(a);pt.close()
  s.c.drawPath(pt,style(c))
  if ink:s.c.drawPath(pt,style(ink,w))
 def l(s,c,w,*a):s.c.drawPath(curve(a),style(c,w))
 def tex(s,src,x=0,y=0,w=1080,h=1920,alpha=1):
  s.c.drawImageRect(src,sk.Rect.MakeXYWH(x,y,w,h),sk.SamplingOptions(sk.FilterMode.kLinear),sk.Paint(Alphaf=sat(alpha)))
 def end(s):return cv2.cvtColor(s.buf,cv2.COLOR_RGBA2RGB)
@lru_cache(5)
def image(n):
 return sk.Image.open(str(A/(n+'.png')))
def asimg(b):
 return sk.Image.fromarray(b.buf,colorType=sk.kRGBA_8888_ColorType,alphaType=sk.kPremul_AlphaType,copy=True)
def interp(x,a,b):return a+(b-a)*x
def keys(t,*nodes):
 if t<nodes[0][0]:return nodes[0][1]
 for (a,x),(b,y) in zip(nodes,nodes[1:]):
  if t<b:return interp(ease((t-a)/(b-a)),x,y)
 return nodes[-1][1]
def star(p,x,y,s,v=1):
 p.glow(x,y,6*s,'ffc470',v*.74)
 p.p((int(255*sat(v))<<24)+0xffefbe,(x,y-2*s),(x+s*.1,y-s*.1,x+1.4*s,y),(x+s*.15,y+.1*s,x,y+2*s),(x-.13*s,y+.1*s,x-1.4*s,y),(x-.13*s,y-.11*s,x,y-2*s))
def flecks(p,t,n=35,sky=False):
 for i in range(n):
  s=i*.61803;u=(s+t*(.023+.006*(i%3)))%1
  x=(s*1877+110*sin(4*u+i)+224*u)%1130-20
  y=1960-2020*u;v=(.54+.44*sin(t*1.71+i*7.1))*win(u,0,1,.13)
  if sky or i%6==1:star(p,x,y,1.5+i%5,v)
  else:p.e(x,y,1.4+i%3,1.4+i%3,(round(214*v)<<24)+0xffdf92)


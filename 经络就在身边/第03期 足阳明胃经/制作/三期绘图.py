from 三期台本 import *
import os
import sys,math,functools,subprocess as sp,time
from math import pi,sin,cos
dll=os.add_dll_directory("C:/Program Files/Blender Foundation/Blender 5.3/blender.crt")
sys.path.insert(0,str(out.parent/'序章 补气与山河·淡彩成片/制作/lib'))
import skia as sk,numpy as np,cv2,imageio_ffmpeg as ff
from PIL import Image
cv2.setNumThreads(1)
cache=functools.lru_cache
ink='143D3D';jade='216F66';red='AF3725';gold='FFDB8D';brown='93663D';paper='FCF6E8';light='FFFDF5'
fps=24
def sat(t):return min(1.,max(0.,t))
def ease(t):
 t=sat(t);return t*t*(3-2*t)
def mix(a,b,v):return a+(b-a)*v
def col(c,a=1):return (round(sat(a)*255)<<24)+int(c,16)
def pen(c,a=1,w=0):
 p=sk.Paint(AntiAlias=True)
 if isinstance(c,str):p.setColor(col(c,a))
 else:p.setShader(c);p.setAlphaf(sat(a))
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def grad(x,y,u,v,c,a,b):return sk.GradientShader.MakeLinear([(x,y),(u,v)],[col(c,a),col(c,b)])
def box(x,y,w,h,c=paper,a=1,r=0,st=0):C.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r,pen(c,a,st))
def dot(x,y,r,c,a=1,w=0):C.drawCircle(x,y,r,pen(c,a,w))
def ln(x,y,u,v,c,w=1,a=1):C.drawLine(x,y,u,v,pen(c,a,w))
def push(x=0,y=0,k=1,r=0):C.save();C.translate(x,y);C.rotate(r);C.scale(k,k)
def pop():C.restore()
def glow(x,y,r,c,a):
 if a>0:dot(x,y,r,sk.GradientShader.MakeRadial((x,y),r,[col(c,a),col(c,0)]))
def pt(x,y,a=1,r=3):
 if a<=.001:return
 glow(x,y,r*4.6,'FFB842',a*.7);dot(x,y,r+1.9,brown,a*.75);dot(x,y,r+1,gold,a);dot(x,y,r*.64,light,a);dot(x,y,r+4,gold,a*.79,.57)
def clip(x,y,r):
 C.save();p=sk.Path();p.addCircle(x,y,r);C.clipPath(p,doAntiAlias=True)
types={k:sk.Typeface.MakeFromFile('C:/Windows/Fonts/'+n) for k,n in dict(k='simkai.ttf',f='simfang.ttf',r='msyh.ttc',b='msyhbd.ttc',g='georgia.ttf',s='simsun.ttc').items()}
@cache(500)
def font(k,z):
 t=sk.Font(types[k],z);t.setSubpixel(True);t.setHinting(sk.FontHinting.kNone);return t
def txt(x,y,s,z=18,c=ink,k='k',a=1,align=0,b=.0):
 if a<=0 or not s:return
 f=font(k,z);x-=f.measureText(s)*(align+1)*.5;y+=.34*z
 C.drawString(s,x,y,f,pen(c,a))
 if b:C.drawString(s,x,y,f,pen(c,a,b))
def vtext(x,y,s,z=20,c=ink,k='k',a=1,sp=1.19):
 for j,h in enumerate(s):txt(x,y+j*z*sp,h,z,c,k,a,b=.37)
def seal(x,y,s='经络',z=10,a=1):
 box(x-z*.77,y-z*1.33,z*1.54,z*2.66,red,a,1.5)
 box(x-z*.77+1.4,y-z*1.33+1.4,z*1.54-2.8,z*2.66-2.8,paper,a*.93,1,.45)
 vtext(x,y-z*.54,s,z*.93,paper,'k',a)
def label(x,y,s,z=16,a=1,c=ink,fill=paper):
 w=font('k',z).measureText(s)+16
 box(x-w/2,y-z*.84,w,z*1.68,fill,a*.95,2.3);txt(x,y,s,z,c,a=a,b=.42)
def call(x,y,u,v,s,a=1,z=16,c=ink,mark=True):
 if a<=0:return
 w=font('k',z).measureText(s)+13;side=1 if u>x else -1
 ln(x,y,u-side*w*.45,v,c,.85,a);label(u,v,s,z,a,c)
 if mark:pt(x,y,a,2.6)
 else:dot(x,y,1.55,c,a)
def lead(s,h='',a=1,y=103,z=29):
 if h:txt(180,y-32,h,12,red,'f',a,b=.24)
 txt(180,y+5*(1-a),s,z,ink,'k',a,b=.72)
def linepath(seq,p=1,c=ink,w=2,a=1,dash=False,end=False):
 if p<=0 or a<=0:return
 pa=sk.Path();pa.moveTo(*seq[0])
 for t in seq[1:]:
  if len(t)==2:pa.lineTo(*t)
  elif len(t)==4:pa.quadTo(*t)
  else:pa.cubicTo(*t)
 m=sk.PathMeasure(pa,False);l=m.getLength()*sat(p)
 if l<=0:return
 q=sk.Path();m.getSegment(0,l,q,True)
 pp=pen(c,a,w)
 if dash:pp.setPathEffect(sk.DashPathEffect.Make([w*2.7,w*2.45],0))
 C.drawPath(q,pp)
 if end:
  (x,y),(dx,dy)=m.getPosTan(l)
  for b in (-1,1):ln(x,y,x-w*(dx*3+b*dy*1.6),y-w*(dy*3-b*dx*1.6),c,w,a)

sample=sk.SamplingOptions(sk.FilterMode.kLinear)

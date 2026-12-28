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
def header(darkmode):
 c=white if darkmode else ink
 seal(59,72,'经络',21);txt(92,73,'经 络 就 在 身 边',25,c,'r',.96,-1)
 txt(661,73,'第 一 集   /   肩',22,gold if darkmode else muted,'r',1,1)
 line(45,117,675,117,c,1,.32)
def horizon(Y,seed,color1,color2,amp):
 rng=np.random.default_rng(seed);q=rng.uniform(0,6,7)
 def top(x):return Y+amp*(sum([math.sin(q[i]+x*.009*(2**i))/(2**(.94*i)) for i in range(7)])*.57+.22*math.sin(x/50))
 p=sk.Path();p.moveTo(-4,1290)
 for x in range(-4,730,2):p.lineTo(x,top(x))
 p.lineTo(730,1290);p.close()
 draw(p,gradient(0,Y-amp,0,Y+amp*1.6,color1,color2))
 for j in range(180):
  x=rng.uniform(0,725);y=top(x);h=rng.uniform(2,17)
  line(x,y,x+2,y+h,color2,1.2,.19)
@cache(4)
def bg(mode):
 global C
 cv=C;w=1080;h=1920
 surf=sk.Surface(w,h);C=surf.getCanvas();C.scale(1.5,1.5)
 isd=mode==1
 rect(0,0,720,1280,gradient(0,0,100,1280,*(['0A3237','165052','103B3F','082A31'] if isd else ['F0E3C8','FFF7E3','FBF0DB','ECDDBD'])))
 if isd:
  for r in range(240,510,22):dot(354,545,r,'8BBAB0',.058,1)
  horizon(932,3,'245854','123D42',116);horizon(1097,6,'174747','0D3436',105);horizon(1213,12,'0B3036','0C2B31',120)
 else:
  horizon(930,2,'D3D7BE','F7EED7',101);horizon(1035,7,'AEC1AD','E6E6CA',106);horizon(1160,4,'78A295','D1D9BF',111);horizon(1251,6,'3C746C','87A392',105)
 rng=np.random.default_rng(42)
 for j in range(5300):
  x,y=rng.uniform(0,720),rng.uniform(0,1280);r=rng.uniform(.18,1.1);dot(x,y,r,white if j%2 else dark,.052)
 im=surf.makeImageSnapshot();C=cv;return im
def sky(mode):
 C.drawImageRect(bg(mode),sk.Rect.MakeWH(720,1280))
 c=gold if mode else tea
 for j in range(18):
  x=(137*j+tm*6+8*sin(tm*.6+j))%744-10;y=(469*j-tm*9)%1230
  dot(x,y,1.35+(j%4)*.4,c,.18+.12*sin(tm+j))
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
def cap():
 for k,(b,e,s) in enumerate(subs):
  if b-.015<=tm<=e:
   a=.92+.08*step(b,.06);y=1051
   txt(360,y+2,s,42,'092324' if night else pap,'b',a,0,620,4)
   txt(360,y,s,42,white if night else dark,'b',a,0,620)
   break
 if not night:rect(169,1105,382,46,pap,.72,23)
 txt(360,1128,'中医文化科普    ·    不能替代诊疗',21,jade if night else ink,'r',.98)


def trace(seq,pct,sz=4,c=gold):
 if pct<=0:return
 for w,al in [(sz*5,.06),(sz*2.4,.16),(sz,.98),(sz*.36,.95)]:draw(seq,c if w>=sz else white,w,al,pct)
 x,y=pt(seq,pct);glow(x,y,sz*7,c,.7);dot(x,y,sz*1.44,white)
def pulse(x,y,r,c=gold):
 glow(x,y,1.8*r,c,.66)
 u=tm*.79%1;dot(x,y,(.5+.9*u)*r,c,1-u,2.1);dot(x,y,r*.43,c,.75,1.8);dot(x,y,4,white)
def figure(back=True,skeleton=True):
 # posterior and anterior views. Local shoulder centred at 121,166
 main='M0 1 C36 1 55 24 51 66 Q61 56 57 78 Q54 94 46 90 Q44 102 33 112 L34 128 C37 139 100 153 128 159 C166 165 166 196 170 226 Q174 269 182 300 Q191 333 188 351 Q188 374 201 434 L210 460 Q212 470 205 490 L201 504 Q196 509 195 502 L198 480 L193 515 Q188 524 184 516 L184 491 L181 519 Q176 525 173 517 L172 488 L168 510 Q163 516 161 506 L160 472 L154 487 Q148 494 145 485 L156 445 Q161 434 158 423 C149 379 132 348 132 320 Q132 302 124 280 L109 240 Q112 282 101 320 Q93 354 101 399 L116 474 L110 554 L0 554Z'
 for v in [-1,1]:
  push();C.scale(v,1)
  draw(main,gradient(0,90,161,348,'BCD2BD','7DAA9E','45827F','286567'))
  draw(main,'C4E2CF',1.6,.97)
  draw('M28 123 Q43 150 124 159 Q81 158 85 178 Q62 157 32 150Z','E6EFD5',0,.31)
  draw('M121 160 Q103 165 100 189 Q111 188 123 224 Q150 216 163 223 Q172 158 121 160Z','C9DCC2',0,.32)
  draw('M158 181 Q174 239 145 286 L134 308 L128 270 Q120 242 109 228 Q116 233 128 227 Q161 219 158 181Z',ink,0,.26)
  draw('M109 232 Q100 196 121 172 M115 232 Q127 247 128 266 M131 311 Q149 320 171 301 M141 356 Q151 378 170 413 M171 389 Q179 417 177 439 M160 441 Q173 437 200 432',ink,1.4,.65)
  draw('M108 240 Q87 282 76 294 Q83 355 90 382 L99 399 Q94 337 105 298Z',dark,0,.25)
  draw('M199 478 L201 462 M185 492 L188 469 M172 492 L172 470 M160 481 L163 455',dark,1.25,.7)
  draw('M37 114 Q34 134 60 164 M48 68 Q51 60 55 69 L51 82',ink,1.6,.76)
  if back:
   draw('M19 102 Q16 147 105 161 Q35 175 10 255 L4 168Z','D6E7CD',0,.26)
   draw('M8 111 Q12 155 76 161 M3 151 Q18 204 11 263 M99 214 Q68 250 61 261 Q52 272 46 252 M50 333 Q41 359 8 380',ink,1.45,.54)
   draw('M85 240 Q66 295 5 354 L9 302 Q47 274 85 240Z','95C9B1',0,.24)
   if skeleton:
    bone='M27 179 Q39 178 62 185 L100 165 Q116 157 125 165 Q110 170 107 182 L98 209 Q79 224 60 246 Q52 254 46 238 Q34 211 27 179Z'
    draw(bone,'E5ECD1',0,.54);draw(bone,'D5E5CD',1.7)
    draw('M31 194 Q54 200 91 177 Q110 164 122 165 Q108 172 100 179 Q60 210 31 194',white,0,.72)
    draw('M31 194 Q57 204 99 179 M62 239 Q66 218 97 205',muted,1.1,.75)
  else:
   draw('M32 106 L36 133 Q16 159 8 178 Q21 142 32 106',ink,0,.51)
   draw('M0 178 Q15 170 34 170 Q80 169 102 163 Q115 160 124 164 L101 169 Q63 182 38 178 Q21 174 0 184Z',white,0,.54)
   draw('M6 179 Q14 176 32 177 Q68 178 96 167 M7 187 L4 232 M7 244 Q38 257 85 237 Q100 230 104 208',ink,1.9,.51)
   draw('M43 66 Q33 59 16 66 M15 72 Q26 78 37 71',ink,1.75,.87)
   draw('M45 85 Q43 105 18 122 Q9 128 0 128 L0 134 Q33 136 36 125Z',ink,0,.55)
  pop()
 if back:
  draw('M0 140 L0 364',muted,4,.4)
  for j in range(17):rect(-3,125+j*12,6,8,'CDE0C6',.54,2)
  draw('M-50 70 Q-70 2 -12 -3 C40 -12 66 25 50 70 L44 69 C43 98 28 91 26 109 Q0 105 -28 109 Q-43 90 -44 69Z','163F42')
  for j in range(8):draw(f'M{-46+j*4} {57-j*5} Q0 {7+j*2} {43-j*2} {40+j*5}','80AC9F',1.2,.28)
 else:
  draw('M-50 70 Q-66 16 -28 4 Q47 -23 54 35 L50 70 L44 66 Q42 36 30 28 C20 40 -2 34 -22 29 Q-39 34 -43 69Z',dark)
  draw('M-35 26 Q-13 38 23 18 M-30 16 Q4 27 15 16','779D90',1.5,.58)
  draw('M-4 74 L-7 90 Q2 94 8 90 M-13 104 Q1 108 13 104 M-14 119 Q1 128 14 119',ink,1.8,.84)
  line(0,136,0,171,muted,2,.36)
def area(front=False):
 if front:
  glow(-131,179,48,'FF994E',.93);glow(-145,231,52,'EF7241',.97)
  draw('M-114 172 Q-142 171 -143 203 L-150 265','F9965D',23,.35)
  pulse(-128,179,25)
 else:pulse(58,207,36)
route='M201 503 Q207 480 193 439 Q176 363 161 329 Q152 300 149 260 Q147 221 129 198 C115 191 107 207 91 221 Q77 233 58 244 C44 238 34 201 37 183 Q67 170 107 162'
def stick(x,y,X,Y,text,right=True,alpha=1):
 w=len(text)*27+24;direction=1 if right else -1
 line(x,y,X,Y,gold,1.8,alpha);line(X,Y,X+direction*w,Y,gold,1.8,alpha)
 txt(X+direction*w/2,Y-28,text,27,gold,'b',alpha)
def plate(front,zoom=1,fl=0,fy=0):
 push(360+fl,388+fy,zoom);figure(not front);area(front);pop()
def circleclip(x,y,r):
 p=sk.Path();p.addCircle(x,y,r);C.clipPath(p,doAntiAlias=True)
def medallion(x,y,r,front,c=ink):
 dot(x,y,r+9,c,.6,1.3);dot(x,y,r+3,gold,.8,1.9)
 push(x,y,r/150);circleclip(0,0,150)
 rect(-150,-150,300,300,gradient(0,-160,0,150,'226266','113C3E'))
 push(42 if front else -14,-181,1.13);figure(not front);area(front);pop();pop()
def book(cx,cy,scale,quote,progress):
 push(cx,cy,scale)
 for j in range(6,0,-1):
  rect(-245+j*2,-253+3*j,493,530,'D7BE96' if j%2 else 'C6A677',1,5)
 rect(-248,-254,496,530,gradient(-250,0,250,0,'DACA9F','FFF8DF','F8E7C2'),1,4)
 rect(-218,-220,436,458,tea,.76,0,2);rect(-212,-214,424,446,ink,.74,0,1)
 for j in range(4):
  line(-232,-177+j*120,-232,-57+j*120,ink,2.6);dot(-232,-177+j*120,4,ink)
  line(-247,-177+j*120,-232,-177+j*120,ink,2)
 for x in [-143,-72,72,143]:line(x,-214,x,232,tea,1.1,.57)
 for x,s in [(175,'大肠手阳明之脉'),(109,'是主津液所生病者'),(-108,'大指次指痛不用'),(-178,'灵枢经脉第十')]:vert(x,-154,s,29,ink,'f',.9)
 for j,k in enumerate(quote):
  a=ease((progress*4.9-j)/1.35)
  txt(0,-146+j*101+12*(1-a),k,84,red if j==2 else ink,'k',a,bold=1.4)
 if progress>.6:draw('M-36 16 C-69 70 -35 108 15 99 C65 94 67 19 14 12 Q-12 6 -40 22',red,3,.9,ease((progress-.6)/.4))
 pop()


def person(girl,active,focus=1):
 hair='193B3B' if girl else '435756';skin='F1BF90';shadow='D78C68';blush='D77856'
 push(0,3*sin(tm*2.8),1,(-2.8 if girl else 3)+focus*2.8*sin(tm*3.4))
 if girl:
  oval(-43,-89,47,48,hair);oval(-53,-87,38,43,hair)
  draw('M-76 -67 Q-98 -150 -23 -113 M-62 -71 Q-86 -99 -49 -124','55716A',2.7,.72)
  draw('M-79 -65 Q-47 -85 -13 -62',red,9)
  draw('M-78 -67 Q-58 -80 -12 -60',gold,2)
  draw('M-81 -24 Q-95 52 -52 109 L-68 74 Q-29 124 40 78 L55 -44Z',hair)
 else:
  draw('M-64 15 Q-104 -95 -11 -99 Q65 -110 71 -50 Q80 -6 55 36 L-36 48Z',hair)
  draw('M-75 -16 Q-87 -65 -44 -90 Q-78 -52 -54 -11Z','B1B593')
  draw('M-63 -41 Q-58 -87 0 -95 Q-44 -76 -44 -37Z','83948A')
 draw('M-37 34 L-35 87 L-84 113 Q-35 181 51 129 L25 78 L24 34Z',skin)
 draw('M-35 48 Q-21 75 22 68 L23 95 Q-13 92 -35 64',shadow)
 draw('M-37 79 Q-10 112 21 89 L25 78 Q94 105 122 146 L141 220 L-148 220 L-139 148 Q-124 106 -37 79',gradient(-130,80,110,179,*(['C55230','E38953','B54430'] if girl else ['21434A','336765','204448'])))
 if girl:
  draw('M-41 80 Q7 122 26 78 L40 87 Q18 129 -3 127 Q-47 122 -59 88Z',white)
  draw('M-48 69 Q6 118 28 71 L31 83 Q11 133 -49 86Z','F3D6A2')
  draw('M2 113 L-24 199 M-91 129 Q-62 157 -86 191',red,2)
 else:
  draw('M-32 73 L-4 100 L21 78 L10 138Z',white)
  draw('M-40 72 L-3 103 L-25 125 L-62 87Z M-2 103 L27 73 L41 95 L25 120Z','53847C')
  draw('M-3 108 L-4 191 M67 138 L98 146','89B29D',2.5,.82)
  dot(3,135,3,pap)
 draw('M-58 -32 Q-48 -77 22 -65 Q65 -60 61 -7 Q60 10 74 22 Q78 27 62 30 Q60 72 31 76 Q-20 81 -40 41 Q-71 42 -71 13 Q-71 0 -52 6Z',skin)
 draw('M-60 4 Q-42 0 -35 18 Q-28 66 32 76 Q-22 85 -45 41 Q-62 43 -68 30Z',shadow,0,.62)
 draw('M-60 16 Q-47 9 -49 29 M54 -4 Q56 13 67 21 Q71 26 58 25',blush,2.4,.85)
 if girl:
  draw('M-60 0 C-115 -85 21 -129 61 -65 Q74 -50 69 -7 Q43 -23 30 -60 Q4 -16 -36 -18 L-44 24 L-56 4Z',hair)
  draw('M-70 -17 Q-58 -99 19 -78 M-35 -29 Q-5 -31 16 -63 M42 -63 L58 -31','4D6962',2.3)
  dot(-53,41,5,gold);line(-53,45,-55,57,gold,1.8);oval(-55,62,4,7,white)
 else:
  draw('M-55 3 Q-61 -72 -35 -72 Q55 -119 71 -71 Q74 -36 29 -46 Q-16 -61 -25 -36 Q-41 -22 -39 9 L-44 22 L-50 6Z',hair)
  draw('M-35 -39 Q-47 -6 -43 23 L-55 5 L-61 -21Z','A4AC9C')
  draw('M-36 -61 Q25 -105 61 -66 Q45 -84 19 -67 Q-9 -56 -36 -61','899889')
  draw('M-10 -66 Q27 -73 37 -83 M-6 -54 Q25 -40 54 -57','CBD1B9',2,.72)
 blink=1-.94*max(0,cos((tm+girl*1.4)*2.38))**95
 for j,x in enumerate([5,48]):
  push(x,3,.83 if j else 1)
  draw('M-12 -15 Q-1 -22 12 -15',hair,3 if girl else 4.6)
  oval(3,3,4.9,7.8*blink,hair)
  draw('M-9 2 Q-1 -3 9 0' if blink>.45 else 'M-8 2 Q0 5 8 2',hair,2)
  if blink>.5:dot(4,0,1.45,white)
  if not girl:draw('M-10 12 Q-3 16 6 13',shadow,1.35)
  pop()
 if not girl:
  draw('M-17 -6 L22 -6 Q24 23 3 23 Q-18 22 -17 -6 M34 -5 L63 -5 Q66 17 52 19 Q33 20 34 -5 M22 -1 Q29 -7 34 -1 M-17 -5 L-50 -2',ink,3)
  draw('M11 38 Q27 24 48 36 Q30 35 11 38 M13 59 Q28 65 48 60 Q35 86 13 59',hair,0,.9)
 else:oval(1,25,14,6,'E18868',.44)
 if active:
  y=1+abs(sin(tm*13.2)*sin(tm*7.4))*10
  oval(34,45,11,y,'903F31')
  if y>4:oval(35,48,7,y*.34,'E6785C')
 else:draw('M20 43 Q34 50 45 42','983E2E',2.9)
 pop()
def portrait(x,y,r,girl,speaking,flip=False):
 push(x,y,r/151)
 for j in range(3):
  if speaking:dot(0,0,157+((tm*31+12*j)%35),tea,.46*(1-((tm*31+12*j)%35)/35),1.7)
 dot(0,0,158,ink,.6,1);dot(0,0,150,'DBBE87' if not girl else 'F3CF97')
 circleclip(0,0,150);dot(-69,-97,118,pap,.32)
 if flip:C.scale(-1,1)
 person(girl,speaking,1 if speaking else .22);pop()
def speaks(g):
 return any(b<=tm<=e and role==g for b,e,role,t in L)
def opening():
 branch(-35,117,.91)
 dot(562,272,104,'D96A43',.83)
 birds(459,406,.62)
 txt(338,237,'肩膀疼',82,ink,'k',bold=1.85)
 txt(362,332,'你指的是哪儿？',61,ink,'k',bold=1.2)
 line(268,405,448,405,tea,1.7)
 dot(358,405,5,red)
 g=at(2,.4,-.22)-at(3,.48,-.2)
 portrait(195+10*g,627+14*g,143-9*g,False,speaks('爸'))
 portrait(522-8*g,652-29*g,131+16*g,True,speaks('女'),True)
 txt(194,826,'爸 爸',28,ink,'r')
 txt(523,826,'女 儿',28,ink,'r')
 for j in range(3):
  s=5+4*sin(tm*8+j*1.37)**2;dot(331+j*29,871,s,red if g>.5 else ink,.84)
 txt(360,948,'家庭小剧场',22,muted,'r')
def dual():
 txt(360,230,'同样是肩疼',64,white,'k',bold=1.4)
 txt(360,315,'指的位置，可能差得很远',30,jade,'r')
 for j in range(2):
  v=at(6,.48,1.55 if j else -.1)
  x=199+319*j
  medallion(x,570+9*sin(.88*tm+j),134+6*v,not j,jade)
  txt(x,784,['肩前','肩胛周围'][j],38,gold if v else white,'k',bold=1)
 if tm>T(7)-.12:
  a=at(7,.44,-.12);line(146,851,574,851,jade,1,.48*a)
  txt(360,910+12*(1-a),'到底该通哪条经？',44,gold,'b',a)
def front():
 txt(359,200,'手阳明大肠经',46,white,'k',bold=1.2)
 txt(360,280,'肩 前 臑 痛',51,gold,'k',bold=1)
 txt(398,239,'nào',22,jade,'g',1-at(11,.5))
 v=at(10,.66,-.13);u=at(12,2.4)
 push();C.clipRect(sk.Rect.MakeXYWH(0,318,720,578))
 push(365+u*35,358-22*u,1.51+.12*u)
 figure(False)
 glow(-144,222,67,'FF974E',.8)
 draw('M-151 207 Q-142 247 -154 295','FF9B57',31,.47,v)
 if tm>T(11)-.14:area(True)
 pop();pop()
 y=683-7*u
 line(92,626,92,828,gold,2,v);line(84,626,102,626,gold,2,v);line(84,828,102,828,gold,2,v)
 txt(58,690,'上',28,gold,'b',v);txt(58,731,'臂',28,gold,'b',v)
 stick(172+u*21,628,156,501,'肩前',False,at(11,.4))
 line(54,896,666,896,jade,1.3,.4);txt(360,947,'病候  ·  古书描述的疼痛部位',25,jade,'r')
def posterior():
 v=at(15,1.5,-.2)
 txt(360,202,'手太阳小肠经',48,white,'k',bold=1.4)
 if tm<T(16):
  txt(360,282,'从小指，沿手臂到肩背',29,jade,'r')
 else:
  txt(348,285,'绕',68,gold,'k',bold=1.3,align=1)
  txt(369,289,'肩胛',46,white,'k',at(17,.4,-.13),-1)
 scale=mix(1.04,2.59,v);x=mix(317,144,v);y=mix(362,80,v)
 push();C.clipRect(sk.Rect.MakeXYWH(0,345,720,579))
 push(x,y,scale)
 figure(True)
 proc=at(14,2.55,-.25)*.666+at(16,3.1,-.26)*.334
 if proc>0:trace(route,proc,3.4)
 else:pulse(201,504,19)
 pop();pop()
 if v<.9:stick(527,888,461,846,'小指',False,1-v)
 if v>.95:stick(300,603,223,772,'肩胛骨',False,v*at(15,1.2,.35))
 txt(360,966,'《灵枢·经脉》  /  传统循行节选示意',23,jade,'r')


def compare():
 txt(360,232,'两句话，两层意思',54,ink,'k',bold=1.4)
 for j in range(2):
  a=at(18,.54,.18*j-.12);v=at(19+j,.48,-.08)
  y=460+j*316;x=188
  medallion(x,y,106+v*6,j==0)
  txt(347,y-47,['肩前臑痛','绕肩胛'][j],53,ink,'k',a,-1,bold=1)
  line(345,y+6,588,y+6,tea,1.4,a)
  txt(349,y+57+14*(1-v),['说的是哪里疼','说的是怎么走'][j],32,red,'b',v,-1)
 if tm>=T(21)-.14:
  v=at(21,.43,-.14)
  rect(57,939,606*v,2,red,v)
  txt(360,909,'疼痛位置不能单独作为诊断依据',27,red,'b',v)
def describe():
 a=at(24,.74,-.28)
 txt(360,224,'看懂图，说清楚',56,ink,'k',bold=1.4)
 txt(360,315,'把「肩膀疼」说得更具体',30,muted,'r')
 if tm<T(25)-.3:
  dot(360,647,238,muted,.62,1.45)
  medallion(360,647,210+15*a,False)
  txt(360,947,'背面  /  右侧肩胛骨周围',25,ink,'r')
 else:
  portrait(165,514,97,False,speaks('爸'))
  medallion(493,512,115,False)
  for j,(n,s) in enumerate([('位置','右侧肩胛骨旁边'),('时间','昨天开始'),('动作','穿外套时最明显')]):
   y=713+98*j;v=step([T(25)-.1,T(26)-.1,T(26)+1.27][j],.41)
   hot=step(T(27)+[0,.66,1.34][j],.41)
   line(103,y+43,617,y+43,ink,1,.33*v)
   txt(114,y,n,28,red,'b',v,-1)
   txt(242,y,s,34,ink,'r',v,-1)
   dot(590,y,12,muted,hot)
   draw(f'M584 {y} L589 {y+5} L597 {y-6}',white,2.4,hot)
def warning():
 txt(360,221,'摔伤后抬不起胳膊？',47,white,'b')
 y=542
 dot(360,y,219,gold,.22,1.6);dot(360,y,228,gold,.38,1.3)
 push(360,y);circleclip(0,0,209);push(44,-227,1.32);figure(False);area(True);pop();pop()
 dot(504,675,55,red);dot(504,675,50,white,1,2)
 txt(504,676,'!',72,white,'g',1,0,0,1.5)
 a=at(30,.48,-.3)
 txt(360,849,'先别揉，尽快就医',52,gold,'b',max(.7,a))
 txt(360,939,'别强行抬手，也别用力按压',28,jade,'r')
def end():
 branch(-35,119,.99);birds(456,245,.78)
 sign(360,228,'下一集',25)
 txt(360,370,'一按就疼',77,ink,'k',bold=2)
 txt(360,485,'说明按对了吗？',61,ink,'k',bold=1.4)
 dot(362,728,165,'DF733F',.79)
 push(360,738,.92,-7+at(32,1.6)*6)
 for j in range(4,-1,-1):rect(-177+j*1.7,-105+j*5,354,218,'EEE0BF',1,4,0);rect(-177+j*1.7,-105+j*5,354,218,ink,.67,4,1)
 rect(-178,-110,356,219,ink,1,4)
 for j in range(5):
  y=-88+j*43;line(-176,y,-147,y,pap,2.5);dot(-147,y,3,white)
 line(-147,-88,-147,84,pap,2.1)
 rect(89,-90,61,177,pap);rect(93,-86,53,169,tea,1,0,1.5);vert(119,-31,'素问',48,ink)
 vert(47,-58,'举痛论',26,pap,'f')
 pop()
 txt(360,965,'《黄帝内经·素问》第三十九篇',25,ink,'r')
def render(t,scale=1.5):
 global tm,C,night
 tm=t;W,H=round(720*scale),round(1280*scale);surf=sk.Surface(W,H);C=surf.getCanvas();C.scale(scale,scale)
 idx=0
 cuts=[5,8,10,13,18,23,25,29,31]
 for j in cuts:
  if t>=T(j)-.13:idx=j
 night=idx in (5,10,13,29)
 sky(int(night))
 if not idx:opening()
 elif idx==5:dual()
 elif idx==8:
  txt(360,210,'《灵枢·经脉》',53,ink,'k',bold=1)
  txt(360,294,'手 阳 明 大 肠 经',24,muted,'r')
  book(356,649,1.01+.028*(t-T(8)),'肩前臑痛',at(8,2.4,1.12))
 elif idx==10:front()
 elif idx==13:posterior()
 elif idx==18:compare()
 elif idx in [23,25]:describe()
 elif idx==29:warning()
 else:end()
 header(night)
 if idx in [8,13,18,23,31]:
  u=step(T(idx)-.13,.32)
  if u<1:
   x=740*u;rect(x,0,750,1280,pap);rect(x-69,0,70,1280,gradient(0,0,70,0,'EFDFBE','FFF8E5'),.83)
 cap()
 if tm>total-.66:rect(0,0,720,1280,dark,step(total-.66,.66))
 return surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
def sheet():
 ts=[1.2,3.6,12.1,16.2,21.9,24.6,29.1,36.5,39.1,43.4,49.8,53.1,58.6,67.6,72.5,79.8,85.3,87]
 grid=Image.new('RGB',(6*288,3*512))
 for j,t in enumerate(ts):
  im=Image.fromarray(render(t,.6)).convert('RGB').resize((288,512),Image.Resampling.LANCZOS);grid.paste(im,(j%6*288,j//6*512))
 grid.save('分镜检查.jpg',quality=93)
if __name__=='__main__':
 if 'test' in sys.argv:sheet()
 elif 'movie' in sys.argv:
  fps=25;N=round(total*fps)
  cmd=[ff.get_ffmpeg_exe(),'-nostdin','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgba','-r',str(fps),'-i','-','-i','混音.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','16','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-ar','48000','-b:a','144k','-af','loudnorm=I=-16:TP=-1.7:LRA=8','-movflags','+faststart','../01 肩疼，你指的是哪儿.mp4']
  p=sp.Popen(cmd,stdin=sp.PIPE)
  for j in range(N):
   p.stdin.write(memoryview(render(j/fps)))
   if j%250==0:print(j,flush=True)
  p.stdin.close();assert p.wait()==0

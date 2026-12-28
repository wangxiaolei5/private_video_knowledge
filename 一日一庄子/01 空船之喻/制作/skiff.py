from hills import *
sys.path.insert(0,str(D.parents[2]/'空舟渡/工程/vendor'))
import resvg_py,io
def svg(a,w,h):
 x=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*2}" height="{h*2}" viewBox="0 0 {w} {h}">{a}</svg>'
 return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=x,skip_system_fonts=True))).convert('RGBA')
def p(d,f,s='none',w=0,al=1):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-linejoin="round" stroke-linecap="round" stroke-width="{w}" opacity="{al}"/>'
def q(d,c,w=1,al=1):return p(d,'none',c,w,al)
def ov(x,y,a,b,c,al=1):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" opacity="{al}"/>'
def grad(n,*cl):
 return f'<linearGradient id="{n}" x1="0%" x2="8%" y1="0%" y2="100%">'+''.join(f'<stop offset="{i/(len(cl)-1)}" stop-color="#{v}"/>' for i,v in enumerate(cl))+'</linearGradient>'
K='#18282a';Y='#e4bd7d';B='#89512e';T='#f5d2a1';R='#a8341c'
def asset(k):
 # waterline at 215. Stern left, prow right.
 a='<defs>'+grad('hull','a0633d','463027','192729')+grad('woven','c59357','90613b','443229','392f28')+grad('slat','493c2e','995932','c9945d')+'</defs>'
 a+=p('M17 137 Q56 139 104 151 Q350 170 568 128 Q519 177 467 186 L98 195Z','url(#slat)',K,3)
 a+=q('M29 141 Q239 185 561 131',Y,4)
 a+=p('M60 150 L126 171 L470 166 L554 135 L503 167 L119 199 Z','#3f3027')
 for x in range(85,510,61):a+=q(f'M{x} {153-((x-220)/83)**2} l24 22 l-8 4',K,6)+q(f'M{x-1} {151-((x-220)/83)**2} l24 22',Y,2)
 a+=q('M67 145 Q236 178 544 137','#2c2a25',2)
 if k==1:
  a+=p('M77 174 Q79 41 167 65 L342 64 L373 164 L355 183Z',K)
  a+=p('M74 171 Q78 57 137 56 L340 58 Q286 72 292 181 L90 177Z','url(#woven)',K,3)
  for j in range(26):
   h=j*4;left=134-57*(1-(1-j/26)**3)
   a+=q(f'M{left} {61+h} l211 {j*.2:.1f}',Y,.85 if j%3 else 1.55,.43)
  for j in range(6):
   x=j*41
   a+=q(f'M{81+x} 176 q1 -116 56 -117',K,6)+q(f'M{83+x} 171 q1 -104 48 -112',Y,1.4)
  a+=p('M292 179 Q293 55 338 58 Q386 60 385 176Z','#131f1f',K,4)
  a+=p('M309 176 Q308 105 333 84 Q325 146 349 167Z','#593923')
  a+=q('M287 177 Q294 55 337 58 Q386 60 385 170',K,8)+q('M290 170 Q295 56 337 58 Q385 60 384 162',Y,2.5)
  a+=q('M85 165 L288 171 M79 149 L290 154','#b08755',3)
  a+=q('M411 169 L408 25 M387 38 L477 36 M411 68 L439 37',K,6)+q('M413 146 L410 28 M388 37 L473 35',Y,1.3)
  a+=q('M454 37 V61',K,2)+q('M389 110 L559 130',K,2)
  a+=p('M409 43 Q384 34 359 43 L370 37 L357 30 Q383 38 407 30Z',R)
  a+=p('M413 42 Q391 62 370 50 Q397 55 410 36Z',R)
 if k==2:
  a+=q('M365 174 L359 71 L420 68 M359 98 L393 69',K,6)+q('M402 68 L402 87',K,2)
  a+=q('M359 86 L353 89 L360 85',R,6)
 if k:
  x,y=(454,83) if k==1 else (402,106)
  a+=ov(x,y,17,23,'#8f361a')+ov(x,y,14,22,'#ef6d22')+ov(x,y,9,21,'#ffbb45')+ov(x,y,5,20,'#ffdf80')
  for d in [-23,23]:a+=q(f'M{x-8} {y+d} h16',K,5)
  a+=q(f'M{x} {y+26} v17',R,4)
 a+=p('M13 133 Q118 191 373 168 Q509 159 583 120 Q563 156 521 184 Q488 205 428 213 Q244 221 107 210 Q40 195 13 133Z','url(#hull)',K,4)
 a+=p('M22 148 Q154 209 445 171 Q530 159 575 130 Q542 170 396 189 Q109 219 22 148',K)
 a+=q('M15 134 Q118 193 380 168 Q498 163 582 120',K,8)+q('M20 134 Q118 190 380 166 Q500 157 582 119',Y,2.8)
 a+=q('M28 157 Q139 230 473 184 M374 199 Q522 192 563 147','#c69152',1.5)
 for x in range(110,485,43):a+=ov(x,181-((x-227)/64)**2,2,2,Y)
 a+=p('M527 145 L548 136 L545 152 L534 168 L521 174Z',R)
 a+=ov(541,148,4,5,'#fbe0a1')+ov(542,149,2,3,K)
 a+=q('M91 152 L84 167 M80 148 L72 162 M493 154 L490 164',K,6)
 svg(a,600,230).save(A/('boat%d.png'%k))
def lantern():
 a='<defs>'+grad('red','9d321b','dc6634','ba401e','6a2618')+'</defs>'
 a+=q('M80 0 L80 98',K,4)+p('M60 92 Q80 66 100 92Z',K)
 a+=ov(80,155,70,63,K)+ov(80,155,68,61,'url(#red)')+ov(80,157,54,59,'#ed893b')+ov(80,157,35,59,'#ffd47b')+ov(80,157,13,59,'#fff6c1')
 for dx in [-73,-36,0,36,73]:
  a+=q(f'M80 95 q{dx*1.28} 9 {dx*.88} 72 Q{80+dx*.72} 210 80 215','#963b1c',1.7,.68)
 for y in (95,216):a+=q(f'M59 {y} H101',K,13)+q(f'M59 {y-3} H101',Y,1.4)
 a+=q('M80 221 L80 251',K,4)+ov(80,241,7,7,Y)+p('M76 250 L71 320 L87 323 L84 250Z',R)+q('M81 252 L82 318',Y,2)
 svg(a,160,330).save(A/'lamp.png')
if __name__=='__main__':
 for k in range(3):asset(k)
 lantern()


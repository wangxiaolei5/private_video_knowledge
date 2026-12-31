from portrait import *
@lru_cache(3)
def letters(size):
 f=sk.Typeface.MakeFromData(sk.Data.MakeWithCopy((fonts/'kai.ttf').read_bytes()))
 return sk.Font(f,size)
def copytext(p,lines,x,y,step,z,sy=1):
 p.move(x,y)
 p.c.scale(1,sy)
 for j,row in enumerate(lines):
  for i,ch in enumerate(row):p.c.drawString(ch,-step*j,(z+2)*i,letters(z),style("633b28"))
 p.pop()
def fingers(p,x,y,a,grip=False,cupped=0):
 p.move(x,y,1,a)
 P,E,L=p.p,p.e,p.l
 if grip:
  P(lineg(-60,-45,14,24,'ffe1a1','e99858'),(81,-30),(37,-31,9,-50,-23,-52),(-73,-54,-86,-28,-76,-9),(-79,32,-17,43,68,33),ink='945339',w=2)
  for i in range(4):
   E(-63+i*6,-23+16*i,27-i,11,'9f5637',-12)
   E(-61+i*6,-25+16*i,26-i,10,'ffcd84',-14)
  P('efae6c',(0,-37),(-24,-58,-63,-39,-75,-18),(-89,-1,-66,6,-54,-3),(-40,-15,-20,-14,-12,-7))
 else:
  P(lineg(-30,-61,24,24,'ffe9af','f0ab6d'),(75,-30),(34,-31,4,-35,-47,-45),(-60,-47,-89,-72,-109,-66),(-122,-63,-100,-47,-97,-43),(-79,-26,-69,-9,-52,-4),(-22,12,12,20,63,28),ink='955433',w=1.7)
  for i in range(4):
   a=-104-(0,25,44,32)[i];b=-41+12*i+cupped*i*6
   P(lineg(-120,-57,-87,38,'ffe4a5','ffd08c','efab6f'),(9,-18+i*6),(-27,-32+i*10,-52,-42+i*13,-86,b),(a-17,b,a-24,b+8,a,b+14),(a+42,b+16,-45,33,-23,34),(17,44,40,28,64,30))
   L('b36c42',1.8,(a+42,b+1),(a-13,b-8,a-19,b+8,a,b+14),(a+40,b+18,-76,15+i*6,-30,26+i*3))
  L('8f5835',1.6,(-30,34),(3,41,9,32,47,32))
 p.pop()

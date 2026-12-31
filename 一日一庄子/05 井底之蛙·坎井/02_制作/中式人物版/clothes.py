from details import *
# Lining, dyed cotton, light, facing, trousers
colors=[
 ('a1453d','dc6750','ed8867','f4c79d','b6423c'),
 ('335556','659786','91b9a1','ebe4be','374749'),
 ('245457','458580','79b09e','f6e8bc','304b50'),
 ('973b2d','dc5133','f1784b','ffdc97','365452'),
 ('67412e','b48045','daac6f','f8dfab','403a34'),
 ('1b4248','3c7675','64988a','c7ddc1','1f3840'),
 ('6b382c','aa5433','cf7140','ebc785','473834')]
skins=['ffdbc0','f1b787','efba89','ffd2b4','edb282','d89362','e9a370']
ink='2d201d'
def rosette(p,x,y,z,base='e75030'):
 p.move(x,y,z)
 for i in range(5):
  p.c.rotate(72);p.e(0,-17,15,19,base)
 p.e(0,0,9,9,'ffd46f');p.pop()
def buckle(p,x,y,angle,c,size=1):
 p.move(x,y,size,angle)
 p.l(c,6,(-34,-3),(-46,-18,-6,-7,0,0),(-4,7,-51,22,-34,-3))
 p.l(c,6,(8,0),(52,-17,49,19,8,0))
 p.e(2,0,10,10,c);p.e(0,-2,5,5,'f5d79d')
 p.pop()

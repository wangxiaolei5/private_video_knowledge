from pen import *
# Coordinates used for the portrait are at double the line-art scale.
# 0=a young woman, 1=young man, 2=Zhuang Zhou, 3=child, 4=elder
def flower(p,x,y,r,angle=0,petal='ffeac3'):
 p.move(x,y,r,angle)
 for i in range(5):
  p.c.rotate(72)
  p.p(lineg(0,0,0,-19,'c47339',petal),(0,0),(-19,-12,-8,-26,-1,-22),(6,-29,19,-12,0,0))
  p.l('cfaa56',.85,(0,0),(1,-12))
 p.e(0,0,4.1,4.1,'ad4b2b');p.e(-1,-1,2.8,2.8,'ffde69')
 p.pop()

from make import *
def gallery():
 W=1440;H=1580;p=Pen(W,H)
 p.rect(0,0,W,H,'f9edd6')
 p.rect(0,0,W,140,'214944')
 p.rect(0,140,W,5,'cca262')
 for i,k in enumerate([5,4,6,1,2,0,3]):
  row=(i//4);col=i%4
  x=180+col*360 if not row else 298+col*422
  y=713+row*696
  z=.235 if k!=3 else .216
  p.e(x,y-286,136,136,'e8d2ab')
  p.rect(x-136,y-309,272,308,'e8d2ab',55)
  p.e(x,y+4,115,12,'cdaa7a')
  actor(p,2.22+.53*i,x,y-z*(1360 if k==3 else 1716),z,k,look=[-7,4,-4,1,6,-5,3][i],pose=['rest','heart','rest','heart','offer','offer','heart'][i],a=[0,.57,0,.71,.51,.48,.4][i],smile=.6,flip=-1 if k in (0,5) else 1)
 im=p.end()
 label(im,720,71,'井底之蛙    ·    人物设定',65,8,'#fff1cd',1,'serif')
 for i,text in enumerate(['鱼摊师傅','修鞋师傅','瓦工','街坊','庄子','讲述者','孩子']):
  row=i//4;col=i%4;x=180+col*360 if not row else 298+col*422
  label(im,x,776+row*696,text,39,4,'#5a392b',1,'serif')
 Image.fromarray(im).save(V/'中式人物全身图.jpg',quality=98,subsampling=0)
 Image.fromarray(im).resize((720,790),Image.Resampling.LANCZOS).save(V/'人物小图.jpg',quality=96)
if __name__=='__main__':gallery()

from make import *
def cast():
 b=Image.new('RGB',(1680,720),'#f9edd5')
 for i,k in enumerate((5,4,6,0,3,1,2)):
  p=Pen(600,1632)
  p.rect(0,0,600,1632,'f9edd5')
  p.e(303,1478,239,27,'dbcaab')
  actor(p,2.31,298,1477-.59*(1360 if k==3 else 1716),.59,k,pose='rest',a=.36,smile=.33)
  im=p.end()
  label(im,300,1560,['讲述者','街坊','庄子','孩子','修鞋师傅','鱼摊师傅','瓦工'][k],45,4,'#704329',1,'serif')
  b.paste(Image.fromarray(cv2.resize(im,(240,653),interpolation=3)),(i*240,30))
 b.save(V/'人物设定.jpg',quality=96,subsampling=0)
if __name__=='__main__':cast()

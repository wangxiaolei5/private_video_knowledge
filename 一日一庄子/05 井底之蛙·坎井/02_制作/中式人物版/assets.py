from people import *
def save():
 folder=V/'角色立绘';folder.mkdir(exist_ok=True)
 for k,name in enumerate(['讲述者','街坊','庄子','孩子','修鞋师傅','鱼摊师傅','瓦工']):
  p=Pen(1100,2720)
  actor(p,2.22+.53*k,550,2620-(1360 if k==3 else 1716),1,k,look=[3,0,5,2,4,-6,1][k],pose='rest',smile=.4)
  arr=p.buf.copy()
  a=arr[:,:,3]
  mask=(a>0)&(a<255)
  arr[mask,:3]=np.minimum(255,arr[mask,:3].astype('f')*255/a[mask,None]).round().astype('uint8')
  img=Image.fromarray(arr)
  x,y,r,b=img.getbbox()
  assert x>0 and y>0 and r<1100 and b<2720,(name,(x,y,r,b))
  f=folder/(name+'.png')
  img.crop((x-16,y-16,r+16,b+16)).save(f)
  with Image.open(f) as result:
   assert result.mode=='RGBA'
   print(name,result.size)
if __name__=='__main__':save()

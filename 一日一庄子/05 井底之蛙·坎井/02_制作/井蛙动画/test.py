from make import *
def sheet(ids,name):
 w=207;h=368;b=Image.new('RGB',(w*5,h*((len(ids)+4)//5)))
 for j,i in enumerate(ids):
  n=pos[i]+round(.54*(pos[i+1]-pos[i]))
  a=draw(i,n);typeframe(a,n)
  b.paste(Image.fromarray(cv2.resize(a,(w,h),interpolation=3)),(j%5*w,j//5*h))
 b.save(V/(name+'.jpg'),quality=95)
if __name__=='__main__':sheet([int(i) for i in sys.argv[2:]],sys.argv[1])

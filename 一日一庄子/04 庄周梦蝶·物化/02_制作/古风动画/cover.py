from film import *
p=Pen()
shore(p,1.5,0)
actor(p,1.5,610,1170,.925,0,look=5,shut=1,smile=.3,pose='heart',a=.81,wind=.47)
butterfly(p,1.44,239,1023,.84,-20,phase=0)
leaves(p,1.5,True,7)
im=tint(p.end(),0)
label(im,540,235,'一日一庄子  ·  第四集',41,6,'#63302b',1,'serif')
label(im,540,394,'庄周梦蝶',162,14,'#172e30')
label(im,540,537,'你们那里，也会做梦吗？',50,4,'#622f29',1,'serif')
for kind,arr in [('3x4',im[126:1566]),('9x16',im)]:
 c=Image.fromarray(arr)
 c.save(D.parent/'04_封面'/('04 庄周梦蝶_古风动画_'+kind+'.jpg'),quality=97,subsampling=0)
 c.resize((450,round(c.height*450/1080)),Image.Resampling.LANCZOS).save(V/(kind+'.jpg'),quality=95)


from artframe import *
from zipfile import ZipFile, ZIP_STORED
v=dest/'分集竖封面 3比4'
v.mkdir(exist_ok=True)
sheet=Image.new('RGB',(1140,766),'#efe5d2')
for n in range(1,9):
 im=title(n,form='v')
 im.save(v/(fn(n)+'.jpg'),quality=96,subsampling=0,optimize=True)
 sheet.paste(im.resize((270,360),Image.Resampling.LANCZOS),(12+(n-1)%4*282,16+(n-1)//4*375))
sheet.save(dest/'八集竖封面预览.jpg',quality=95)
im=title(4,form='s')
im.save(dest/'太乙金华宗旨·合集封面.jpg',quality=96,subsampling=0)
im.resize((440,440)).save('album.jpg',quality=95)
with ZipFile(dest/'八集竖封面-1080x1440.zip','w',ZIP_STORED) as z:
 for p in sorted(v.glob('*.jpg')):z.write(p,p.name)


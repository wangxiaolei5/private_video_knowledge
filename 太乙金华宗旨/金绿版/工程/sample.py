from motion import *
import io
def frame(n,sec,width,original=False):
 file=(Path('../../成片') if original else dest)/(fn(n)+'.mp4')
 data=sp.check_output([ff,'-v','error','-ss',str(sec),'-i',str(file),'-frames:v','1','-vf',f'scale={width}:-1:flags=lanczos','-f','image2pipe','-vcodec','png','-'])
 return Image.open(io.BytesIO(data)).convert('RGB')
if __name__=='__main__':
 sels=[(1,3.5),(1,32),(1,138.6),(1,174)]
 ims=Image.new('RGB',(1288,728),'#ffda71')
 for i,(n,t) in enumerate(sels):
  ims.paste(frame(n,t,640),(648*(i%2),368*(i//2)))
 ims.save(dest/'金绿版画面预览.jpg',quality=96,subsampling=0)
 cmp=Image.new('RGB',(1296,1180),'#fff0bb')
 d=ImageDraw.Draw(cmp)
 for col,z in enumerate(['原版','金绿版']):
  words(d,324+648*col,35,z,36,INK,'serif',5)
  for row,(n,t) in enumerate(sels[:3]):
   cmp.paste(frame(n,t,640,col==0),(4+648*col,76+368*row))
 cmp.save('../新旧配色对照.jpg',quality=95)


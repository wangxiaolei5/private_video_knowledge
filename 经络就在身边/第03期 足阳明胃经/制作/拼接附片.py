from 渲染附片 import *
def join():
 names=[]
 for j in range(1,13):
  p=work/(slug(j)+'.mp4')
  v=cv2.VideoCapture(str(p))
  assert v.isOpened() and v.get(7)==(T[j]-T[j-1])*24 and v.get(5)==24,(j,v.get(7))
  v.release()
  names.append("file '"+p.name+"'")
 save(work/'清单.txt','\n'.join(names)+'\n',False)
 sp.run([F,'-loglevel','error','-y','-f','concat','-safe','0','-i',str(work/'清单.txt'),'-map','0:v','-an','-c:v','copy','-movflags','+faststart',str(video)],check=True)
def check():
 r=sp.run([F,'-hide_banner','-xerror','-i',str(video),'-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode('utf8','replace')
 save(work/'解码记录.txt',r)
 assert 'Audio:' not in r and '1080x1920' in r and '00:01:30.00' in r and re.search(r'frame=\s*2160',r)
 v=cv2.VideoCapture(str(video))
 assert v.get(7)==2160 and v.get(5)==24
 def frame(fi):
  v.set(1,fi)
  ok,ar=v.read()
  assert ok
  return cv2.resize(ar,(252,448),interpolation=cv2.INTER_AREA)
 for start in (20,30):
  before=frame(start*24);after=frame((start+2)*24-1)
  d=cv2.absdiff(before,after).mean()
  assert d<1,d
  print('Static hold',start,d)
 assert frame(2159).mean()<2
 grid=Image.new('RGB',(4*256,3*478),'#faf1db')
 for i,t in enumerate([5.75,9.5,19.1,29,40.2,47,61.4,67.9,72.9,78.9,85,88.4]):
  fi=round(t*24);pic=frame(fi)
  ref=cv2.resize(render(i+1,fi/24)[:,:,:3],(252,448),interpolation=cv2.INTER_AREA)
  d=cv2.absdiff(pic,ref).mean()
  print(i+1,round(d,2))
  assert d<4
  cell=np.full((478,256,3),(219,241,250),np.uint8)
  cell[2:450,2:254]=pic
  cv2.putText(cell,f'{i+1:02}    '+stamp(T[i])[3:8]+' - '+stamp(T[i+1])[3:8],(23,470),cv2.FONT_HERSHEY_SIMPLEX,.50,(53,60,26),1,cv2.LINE_AA)
  grid.paste(Image.fromarray(cell[:,:,::-1]),(i%4*256,i//4*478))
 v.release()
 grid.save(dest/'附片·12镜预览.jpg',quality=94)
 print('OK',video,video.stat().st_size)
if __name__=='__main__':join();check()

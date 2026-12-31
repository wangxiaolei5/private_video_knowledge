from 渲染三期 import *
import re
video=out/'第03期 足阳明胃经·无声字幕版.mp4'
def cat():
 rows=[]
 for j,b in enumerate(board[1:],1):
  n=slug(j)+'.mp4'
  p=chunks/n
  assert p.exists(),p
  vc=cv2.VideoCapture(str(p))
  assert vc.isOpened() and vc.get(7)==24*(b['end']-b['start']),n
  vc.release()
  rows.append("file '"+n+"'")
 save(chunks/'合并.txt','\n'.join(rows)+'\n',False)
 sp.run([F,'-loglevel','error','-y','-f','concat','-safe','0','-i',str(chunks/'合并.txt'),'-map','0:v','-an','-c:v','copy','-movflags','+faststart',str(video)],check=True)
def test():
 data=sp.run([F,'-hide_banner','-xerror','-i',str(video),'-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode('utf-8','replace')
 print(data[-1450:])
 assert 'Audio:' not in data and '1080x1920' in data and '00:03:24.00' in data and re.search(r'frame=\s*4896',data)
 save(D/'核对/解码结果.txt',data)
 vc=cv2.VideoCapture(str(video))
 assert vc.get(7)==4896 and vc.get(5)==24
 ids=[1,2,3,4,5,5]+list(range(6,38))
 grid=Image.new('RGB',(5*202,8*376),'#f6f0de')
 for r,j in enumerate(ids):
  b=board[j]
  tm=mix(b['start'],b['end'],.25 if r==4 else .91 if j in (8,11,15,23) else .72)
  fi=int(tm*24)
  vc.set(1,fi)
  ok,ar=vc.read()
  assert ok
  pic=cv2.resize(ar,(198,352),interpolation=cv2.INTER_AREA)
  ref=cv2.resize(render(j,fi/24)[:,:,:3],(198,352),interpolation=cv2.INTER_AREA)
  err=cv2.absdiff(pic,ref).mean()
  assert err<4,(j,err)
  cell=np.full((376,202,3),(222,240,246),np.uint8)
  cell[2:354,2:200]=pic
  cv2.putText(cell,slug(j)+'   '+stamp(b['start'])[3:8],(16,371),cv2.FONT_HERSHEY_SIMPLEX,.49,(52,62,22),1,cv2.LINE_AA)
  grid.paste(Image.fromarray(cell[:,:,::-1]),(r%5*202,r//5*376))
 vc.release()
 grid.save(D/'核对/逐镜审片.jpg',quality=93)
 grid.resize((810,2406)).save(D/'核对/小样.jpg',quality=87)
 print('全部镜头抽检通过',video.stat().st_size)
if __name__=='__main__':cat();test()

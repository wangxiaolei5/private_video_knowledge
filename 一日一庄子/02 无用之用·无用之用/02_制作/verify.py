from build import *
import re
source=next((D.parent/'01_脚本').glob('*口播稿_v01.md')).read_text('utf8').split('## 口播正文')[1].split('---')[0]
st=name.with_suffix('.srt').read_text('utf-8-sig').strip().split('\n\n')
assert re.sub(r'\s','',source)==''.join(a.splitlines()[2] for a in st)
assert len(st)==78 and all(a[1]<=b[0] for a,b in zip(subs,subs[1:]))
print('source / captions: match',len(st))
def verify(v,w):
 cap=cv2.VideoCapture(str(v))
 print(v.name,v.stat().st_size,[cap.get(i) for i in [3,4,5,7]])
 assert [int(cap.get(i)) for i in [3,4,5,7]]==[w,w*16//9,24,3336]
 b=Image.new('RGB',(6*198,2*352))
 for j,t in enumerate([3.5,20.4,38.1,45.5,57.5,62.4,67.4,90.2,103.0,114.4,134.1,137.2]):
  cap.set(1,round(t*24));ok,a=cap.read()
  assert ok
  b.paste(Image.fromarray(cv2.resize(a,(198,352),interpolation=cv2.INTER_AREA)[:,:,::-1]),(198*(j%6),352*(j//6)))
 b.save('decoded%d.jpg'%w,quality=94)
 cap.release()
 r=sp.run([ff,'-hide_banner','-nostats','-xerror','-i',str(v),'-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 info=r.stderr.decode('utf8','replace')
 print('\n'.join(i for i in info.splitlines() if 'Duration:' in i or 'Audio:' in i or 'Video:' in i or 'LUFS' in i or 'dBFS' in i))
if __name__=='__main__':
 verify(name,1080)
 verify(out/'手机试看·无用之用.mp4',540)

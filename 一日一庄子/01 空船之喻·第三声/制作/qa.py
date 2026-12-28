from pathlib import Path
import cv2,numpy as np,subprocess as sp,imageio_ffmpeg as fm, json,re
from PIL import Image
d=Path(__file__).resolve().parent
root=d.parent;out=root/'成片'
T,seq,subs=json.loads((d/'时轴.json').read_text('utf8'))
assert all(0<=s<e<=T for s,e,*_ in subs) and all(a[1]<=b[0] for a,b in zip(subs,subs[1:]))
assert ''.join(x[2] for x in subs)==''.join(s.split('|')[1].replace('/','') for s in (d/'旁白.txt').read_text('utf8').splitlines())
body=re.sub(r'\s','',''.join((root/'01 空船之喻·旁白.md').read_text('utf8').split('## 口播正文')[1].split('---')[0]))
assert body==''.join(x[2] for x in subs)
rec=[f'{len(subs)} captions match the script, no overlaps',f'End margin {T-subs[-1][1]:.2f}s']
for v in (out/'01 空船之喻.mp4',root/'手机试看·空船之喻.mp4'):
 cap=cv2.VideoCapture(str(v));n=round(cap.get(7));f=cap.get(5)
 assert f==24 and n==T*24
 rec.append(f'{v.name} {v.stat().st_size} bytes {int(cap.get(3))}x{int(cap.get(4))} {n} frames {f}fps')
 if cap.get(3)>720:
  img=Image.new('RGB',(1080,1920))
  for i,t in enumerate((1.25,5.6,14.8,24.4,29.88,41.95,49.45,56.04,61.1,83,91.06,96.7,105.3,115.15,124.5,127.45)):
   cap.set(1,round(t*f));ok,a=cap.read();assert ok and np.std(a)>14
   img.paste(Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB)).resize((270,480),Image.Resampling.LANCZOS),(270*(i%4),480*(i//4)))
  img.save(d/'成片抽帧.jpg',quality=94)
 cap.release()
 res=sp.run([fm.get_ffmpeg_exe(),'-nostdin','-hide_banner','-nostats','-v','info','-xerror','-i',str(v),'-map','0:v:0','-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 log=res.stderr.decode('utf8','replace')
 rec+= [q.strip() for q in log.splitlines() if any(key in q for key in ('Duration:','Stream #0:0','Stream #0:1','Peak:','I:','frame='))][:12]
print('\n'.join(rec));(d/'文件检查.txt').write_text('\n'.join(rec),'utf8')


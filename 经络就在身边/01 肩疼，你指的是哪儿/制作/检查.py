from pathlib import Path
import os
dll=os.add_dll_directory("C:/Program Files/Blender Foundation/Blender 5.3/blender.crt")
import cv2, imageio_ffmpeg as ff, json, re
import subprocess as sp, numpy as np
from PIL import Image
D=Path(__file__).resolve().parent;os.chdir(D)
vid=Path('../01 肩疼，你指的是哪儿.mp4')
F=ff.get_ffmpeg_exe()
m=json.loads(Path('时间轴.json').read_text('utf8'))
info=sp.run([F,'-v','info','-nostdin','-xerror','-i',str(vid),'-map','0:v:0','-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,encoding='utf8',errors='replace')
assert info.returncode==0,info.stderr[-1200:]
log=info.stderr
res='\n'.join(s for s in log.splitlines() if 'Stream #0:' in s or 'Duration:' in s or 'frame=' in s)[-1080:]+'\n'+log[log.rfind('Summary:'):]
print(res)
assert len(m['subs'])==43 and all(0<=b<e<=m['total'] for b,e,s in m['subs'])
assert all(u[1]<=v[0]+.0001 for u,v in zip(m['subs'],m['subs'][1:]))
cap=cv2.VideoCapture(str(vid))
w,h,n,fps=[cap.get(i) for i in [cv2.CAP_PROP_FRAME_WIDTH,cv2.CAP_PROP_FRAME_HEIGHT,cv2.CAP_PROP_FRAME_COUNT,cv2.CAP_PROP_FPS]]
assert (w,h)==(1080,1920) and abs(n/fps-m['total'])<.05
grid=Image.new('RGB',(1200,3*426))
for j,t in enumerate([.97,3.8,15.9,21.98,24.2,28.9,35.8,39.8,44,50.1,58,66.6,72,79.6,86.4]):
 cap.set(cv2.CAP_PROP_POS_FRAMES,round(t*fps));ok,im=cap.read()
 assert ok and im.std()>18
 pic=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).resize((240,426),Image.Resampling.LANCZOS)
 grid.paste(pic,(240*(j%5),426*(j//5)))
cap.release()
grid.save('成片抽帧.jpg',quality=94)
res+=f'\n{n} frames / {fps}fps. Full decode and subtitle timing checks OK. {vid.stat().st_size} bytes.'
Path('视频检查.txt').write_text(res,'utf8')
print(res.splitlines()[-1])

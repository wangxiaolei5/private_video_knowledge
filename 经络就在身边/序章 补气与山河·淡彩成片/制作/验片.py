from pathlib import Path
import os,sys
dll=os.add_dll_directory('C:/Program Files/Blender Foundation/Blender 5.3/blender.crt')
import imageio_ffmpeg as ff,subprocess as sp,cv2,json,re
from PIL import Image
import numpy as np
out=Path('..')
v=out/'序章 人活一口气，补的到底是什么·无声版.mp4'
s=sp.run([ff.get_ffmpeg_exe(),'-nostdin','-nostats','-xerror','-v','info','-i',str(v),'-map','0','-f','null','-'],capture_output=True,encoding='utf8',errors='replace')
print(s.stderr[-1100:])
assert s.returncode==0 and 'Audio:' not in s.stderr and 'Video: h264' in s.stderr and '1080x1920' in s.stderr
assert re.search(r'frame=\s*4264',s.stderr)
a=cv2.VideoCapture(str(v))
assert (a.get(7),a.get(5))==(4264,25)
for t in [0,1,4,5.7,7.7,12,19,22,29,35.5,41.8,47,51,61,74,78,82,86.5,95,100,109,116,120,125,128,132,135,139,143,147,151,156,159,166,169]:
 a.set(1,round(t*25));ok,im=a.read();assert ok and im.std()>16,t
a.release()
m=json.loads(Path('时间轴.json').read_text('utf8'))
assert len(m['subs'])==77 and all(0<=b<e<=170.56 for b,e,s in m['subs'])
assert (out/'序章 人活一口气，补的到底是什么.srt').read_text('utf-8-sig').strip().splitlines()[2::4]==[s[2] for s in m['subs']]
Path("验片结果.txt").write_text(s.stderr+'\n全片解码通过。视频无音轨，4264 帧，25 帧每秒，77 条字幕。','utf-8')
print('Passed.',v.stat().st_size)

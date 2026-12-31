from 四期镜头 import *
d=D
T=[b['start'] for b in board[1:]]+[200]
def slug(j):return f'SH{j:02d}'
from concurrent.futures import ProcessPoolExecutor
chunks=d/'成片工程'
chunks.mkdir(exist_ok=True)
F=ff.get_ffmpeg_exe()
def encode(j):
 p=chunks/(slug(j)+'.mp4')
 cmd=[F,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgra','-r','24','-i','-','-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-video_track_timescale','24000',str(p)]
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 st=time.time();prev=-1
 for n in range(round(T[j-1]*24),round(T[j]*24)):
  t=n/24
  key=n if j not in [4,5,6,17,23,34,44,45] else (next(x for x,y,s,i in subs if x<=t<y),t>=13.2)
  if prev!=key:buf=render(j,t);prev=key
  proc.stdin.write(memoryview(buf))
 proc.stdin.close()
 assert proc.wait()==0
 print('镜',j,'完成',round(time.time()-st,1),flush=True)
if __name__=='__main__':
 ids=[]
 for q in sys.argv[1:]:
  a,b=(q.split('-') if '-' in q else [q,q])
  ids+=list(range(int(a),int(b)+1))
 with ProcessPoolExecutor(3) as pool:list(pool.map(encode,ids))

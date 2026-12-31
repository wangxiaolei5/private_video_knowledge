from pond import *
import concurrent.futures as fu,imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
dest=V/'分段';dest.mkdir(exist_ok=True)
saves=[out/(title+'·无字净版.mp4'),out/(title+'·字幕版.mp4')]
mobile=out/(title+'·手机试看.mp4')
ponds=set('hook title meet sing leap recess float mud pond smile king invite edge jam shock reflect happy above listen near last end'.split())
@lru_cache(1)
def texture():
 r=np.random.default_rng(56)
 a=r.normal(0,2.4,(1920,1080)).astype('f')
 for n,m in [(4,1.57),(19,1.6),(57,1.37),(115,1.62)]:
  a+=cv2.resize(r.standard_normal((1920//n,1080//n),dtype='f')*m,(1080,1920),interpolation=cv2.INTER_CUBIC)
 yy,xx=np.mgrid[-1:1:1920j,-1:1:1080j].astype('f')
 a-=19*(.71*xx**2+.8*yy**2)**2+35*np.clip(yy-.4,0,1)
 return cv2.merge([np.uint8(np.clip(a+126,0,255))]*3)
def scene(i,n):
 a,m,k=shots[i];t=n/fps;u=sat((n-a)/(pos[i+1]-a));p=Pen()
 if m in ponds:well(p,t,m,u,k)
 else:
  from work import jobs
  jobs(p,t,m,u,k)
 flecks(p,t,21)
 if k==23 or m=='jam':
  # Track the leap during the translation and reframe the moment of contact.
  if m=='leap':fx=180+667*sat((u-.11)/.71);fy=901;z=1.47
  elif m=='jam':fx=488;fy=1045;z=1.08+.08*ease(u) if k==27 else 1.16+.06*ease(u)
  else:
   fx=395 if m=='pond' else 475+85*ease(u);fy=958 if m=='recess' else 1088;z=1.32+.23*ease(u)
  x=max(0,min(1080-1080/z,fx-540/z));y=max(0,min(1920-1920/z,fy-960/z))
  b=Pen();b.tex(asimg(p),-x*z,-y*z,1080*z,1920*z)
  p=b
 im=p.end()
 cv2.addWeighted(im,1,texture(),1,-126,im)
 return im
def draw(i,n):
 a,m,k=shots[i]
 q=scene(i,n)
 dt=n-a
 if i:
  prev=shots[i-1][1]
  length=17 if m in ('title','end','reflect','deep','ocean','last','family','happy','near','window','inward') else 7
  if prev==m:length=0
  if dt<length:
   v=ease(dt/length)
   cv2.addWeighted(scene(i-1,n),1-v,q,v,11*sin(v*pi) if length>9 else 0,q)
 return q
def render(i):
 w=[subprocess.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-r','30','-pix_fmt','rgb24','-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',str(dest/f'{i:02}_{j}.mp4')],stdin=subprocess.PIPE) for j in range(2)]
 try:
  for n in range(pos[i],pos[i+1]):
   q=draw(i,n)
   w[0].stdin.write(q.data)
   typeframe(q,n)
   w[1].stdin.write(q.data)
 finally:
  for a in w:a.stdin.close()
  for a in w:assert a.wait()==0
 print('done',i,flush=True)
def join():
 for j,v in enumerate(saves):
  f=dest/f'list{j}.txt'
  f.write_text(''.join(f"file '{i:02}_{j}.mp4'\nduration {(round(pos[i+1]*1000000/fps)-round(pos[i]*1000000/fps))/1000000:.6f}\n" for i in range(len(shots)-1)))
  subprocess.run([ff,'-y','-v','error','-f','concat','-safe','0','-i',str(f),'-map','0:v:0','-an','-c','copy','-metadata','title=一日一庄子 · 井底之蛙','-movflags','+faststart',str(v)],check=True)
 print('HD finished',flush=True)
 subprocess.run([ff,'-y','-v','error','-xerror','-i',str(saves[1]),'-an','-vf','scale=540:960:flags=lanczos','-c:v','libx264','-crf','20','-threads','6','-preset','veryfast','-movflags','+faststart',str(mobile)],check=True)
if __name__=='__main__':
 mode=sys.argv[1]
 batch=[i for i,(a,m,k) in enumerate(shots[:-1]) if m in ponds and (not i or shots[i-1][1] in ponds)]
 if mode=='join':join()
 else:
  ids=batch if mode=='pond' else [i for i in range(len(shots)-1) if i not in batch] if mode=='rest' else list(map(int,sys.argv[1:]))
  print(ids)
  with fu.ProcessPoolExecutor(int(os.environ.get("JOBS",4))) as pool:list(pool.map(render,ids))

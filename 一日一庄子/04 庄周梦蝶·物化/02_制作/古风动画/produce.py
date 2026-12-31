from film import *
import concurrent.futures as fu,imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
saves=[out/(title+'·无字净版.mp4'),out/(title+'·字幕版.mp4')]
mobile=out/(title+'·手机试看.mp4')
temp=V/'渲染';temp.mkdir(exist_ok=True)
def encode(f):
 return subprocess.Popen([ff,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-framerate',str(fps),'-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','2','-g','60','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',str(f)],stdin=subprocess.PIPE)
def run(job):
 i,a,b=job
 paths=[temp/f'p{i:02}_{j}.mp4' for j in range(2)]
 workers=[encode(f) for f in paths]
 try:
  for n in range(a,b):
   im=draw(n/fps)
   workers[0].stdin.write(im.data)
   typeframe(im,n)
   workers[1].stdin.write(im.data)
 finally:
  for p in workers:p.stdin.close()
  for p in workers:assert p.wait()==0
 print('finished',i,flush=True)
 return paths
def finish(jobs):
 for j,v in enumerate(saves):
  file=temp/f'index{j}.txt'
  file.write_text(''.join(f"file 'p{k:02}_{j}.mp4'\n" for k,_,_ in jobs),'utf8')
  subprocess.run([ff,'-y','-v','error','-f','concat','-safe','0','-i',str(file),'-map','0:v:0','-an','-c:v','copy','-metadata','title=一日一庄子 · 庄周梦蝶','-movflags','+faststart',str(v)],check=True)
 print('HD ready',flush=True)
 subprocess.run([ff,'-y','-v','error','-xerror','-i',str(saves[1]),'-an','-vf','scale=540:960:flags=lanczos','-c:v','libx264','-crf','20','-threads','6','-preset','veryfast','-movflags','+faststart',str(mobile)],check=True)
if __name__=='__main__':
 write()
 start=time.time()
 v=list(range(0,round(T*fps),300))+[round(T*fps)]
 jobs=[(i,a,b) for i,(a,b) in enumerate(zip(v,v[1:]))]
 if 'fix' in sys.argv:
  with fu.ProcessPoolExecutor(3) as pool:
   list(pool.map(run,[jobs[i] for i in [0,1,3,4,10,11,14,15]]))
  sys.exit()
 if 'join' not in sys.argv:
  with fu.ProcessPoolExecutor(4) as pool:
   list(pool.map(run,[j for j in jobs if int(sys.argv[1])<=j[0]<int(sys.argv[2])]))
  if len(sys.argv)>3:sys.exit()
 finish(jobs)
 print('elapsed',time.time()-start,flush=True)

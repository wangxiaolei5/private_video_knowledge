from film import *
import imageio_ffmpeg,subprocess as sp,concurrent.futures as futures
ff=imageio_ffmpeg.get_ffmpeg_exe()
name=out/'02 无用之用.mp4'
def make(job):
 j,start,end=job
 target=D/f'分段{j}.mp4'
 cmd=[ff,'-y','-loglevel','error','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-framerate',str(fps),'-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-vcodec','libx264','-threads','3','-crf','17','-preset','veryfast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','48',str(target)]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for n in range(start,end):
  im=render(n/fps)
  p.stdin.write(im.data)
  if n%240==0:print('clip',j,'t=',n/fps,flush=True)
 p.stdin.close()
 if p.wait():raise Exception(j)
 print('done',j,flush=True)
 return target
def finish(parts,outname=name,wav='旁白.wav'):
 Path('list.txt').write_text(''.join("file '"+x.name+"'\n" for x in parts),'utf8')
 sp.run([ff,'-y','-loglevel','error','-f','concat','-safe','0','-i','list.txt','-i',wav,'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','loudnorm=I=-15:TP=-2:LRA=9','-ac','2','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-metadata','title=一日一庄子 · 无用之用','-shortest',str(outname)],check=True)
if __name__=='__main__':
 if 'test' in sys.argv:
  parts=[make((-1,0,60))];finish(parts,D/'短样.mp4')
 else:
  r=time.time()
  v=list(range(0,T,12))+[T]
  with futures.ProcessPoolExecutor(3) as pool:
   parts=list(pool.map(make,[(i,a*fps,b*fps) for i,(a,b) in enumerate(zip(v,v[1:]))]))
  finish(parts)
  print('out',name,name.stat().st_size,'elapsed',time.time()-r,flush=True)


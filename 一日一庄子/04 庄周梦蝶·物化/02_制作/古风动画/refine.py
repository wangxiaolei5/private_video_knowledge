from produce import *
repaint=[(8.32,12.63),(34.36,38.94),(47.23,53.75),(118.84,125.65),(159.27,164.43),(168.03,171.77)]
def refine(i):
  caps=[cv2.VideoCapture(str(temp/f'p{i:02}_{j}.mp4'),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,1]) for j in range(2)]
  assert all(u.isOpened() for u in caps)
  dest=[temp/f'refine{i:02}_{j}.mp4' for j in range(2)]
  writers=[encode(f) for f in dest]
  for n in range(i*300,(i+1)*300):
   t=logical(n/fps)
   for c in caps:assert c.grab()
   if any(a<t<b for a,b in repaint):
    buf=draw(n/fps)
    writers[0].stdin.write(buf.data)
    typeframe(buf,n)
    writers[1].stdin.write(buf.data)
   else:
    for c,w in zip(caps,writers):
     ok,q=c.retrieve();assert ok
     w.stdin.write(cv2.cvtColor(q,cv2.COLOR_BGR2RGB).data)
  for c in caps:c.release()
  for w in writers:w.stdin.close()
  for w in writers:assert w.wait()==0
  print('refine',i,flush=True)
if __name__=='__main__':
 parts=[0,1,3,4,10,11,14,15]
 if 'join' not in sys.argv:
  with fu.ProcessPoolExecutor(2) as pool:
   list(pool.map(refine,parts))
 for i,v in enumerate(saves):
  with (temp/f'cut{i}.txt').open('w') as f:
   for q in range(28):
    name='refine' if q in parts else 'p'
    f.write(f"file '{name}{q:02}_{i}.mp4'\n")
  subprocess.run([ff,'-y','-v','error','-f','concat','-safe','0','-i',str(temp/f'cut{i}.txt'),'-map','0:v:0','-an','-c:v','copy','-metadata','title=一日一庄子 · 庄周梦蝶（古风动画）','-movflags','+faststart',str(v)],check=True)
 print('HD finished',flush=True)
 subprocess.run([ff,'-y','-v','error','-xerror','-i',str(saves[1]),'-an','-vf','scale=540:960:flags=lanczos','-c:v','libx264','-crf','20','-threads','6','-preset','veryfast','-movflags','+faststart',str(mobile)],check=True)


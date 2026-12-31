from make import *
def integrity():
 assert len(subs)==161 and len(shots)==93 and pos[-1]==9720
 blocks=(out/(title+'.srt')).read_text('utf-8-sig').strip().split('\n\n')
 assert len(blocks)==len(subs)
 for j,(b,(a,c,s,q)) in enumerate(zip(blocks,subs)):
  assert b.splitlines()==[str(j+1),stamp(a)+' --> '+stamp(c),s]
  assert a<c and (not j or subs[j-1][1]<=a)
 assert ''.join(b.splitlines()[2] for b in blocks)==re.sub(r'\s','',script)
 assert (out/(title+'·配音原文.txt')).read_text('utf-8-sig').strip()==script
 print(len(blocks), 'subtitles', min(b-a for a,b,_,_ in subs), 'frames shortest', max(len(s) for a,b,s,q in subs), 'chars max')
 for j in (0,1):
  for i in range(92):
   f=dest/f'{i:02}_{j}.mp4'
   assert f.exists(),f
   c=cv2.VideoCapture(str(f),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,1])
   assert c.isOpened() and c.get(7)==pos[i+1]-pos[i],(i,c.get(7),pos[i+1]-pos[i])
   c.release()
 print('184 clips ok',flush=True)
def verify(file):
 c=cv2.VideoCapture(str(file))
 assert c.isOpened()
 size=[int(c.get(n)) for n in (3,4,5,7)]
 assert size==([540,960,30,9720] if file==mobile else [1080,1920,30,9720]),size
 c.release()
 p=subprocess.run([ff,'-hide_banner','-nostats','-v','info','-xerror','-threads','4','-i',str(file),'-vf','vfrdet','-f','null','-'],capture_output=True,check=True)
 txt=p.stderr.decode('utf8','replace')
 assert 'Audio:' not in txt and 'VFR:0.000000' in txt,txt[-780:]
 print(file.name,size,file.stat().st_size,flush=True)
def frames(file,times,name,w=207,h=368,cols=5):
 c=cv2.VideoCapture(str(file),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,2])
 b=Image.new('RGB',((w+6)*cols-6,(h+6)*math.ceil(len(times)/cols)-6),'#122738')
 for j,t in enumerate(times):
  c.set(1,int(t*fps));ok,a=c.read();assert ok
  b.paste(Image.fromarray(cv2.resize(a,(w,h),interpolation=3)[:,:,::-1]),(j%cols*(w+6),j//cols*(h+6)))
 c.release()
 b.save(V/name,quality=95,subsampling=0)
if __name__=='__main__':
 integrity()
 if 'join' in sys.argv:join()
 frames(mobile,[2.65,18.8,41,61.5,101.92,115.2,159.8,172.1,226.8,322.2],'成片预览.jpg')
 frames(saves[0],[2.65,7.4,77.9,162,322.2],'净版检查.jpg')
 for v in [mobile]+saves:verify(v)

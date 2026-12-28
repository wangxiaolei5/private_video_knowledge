from motion import *
import traceback
def check(n):
 p=dest/(fn(n)+'.mp4');d=json.loads(Path('render/%02d.json'%n).read_bytes())
 v=cv2.VideoCapture(str(p))
 assert v.isOpened()
 rate=v.get(cv2.CAP_PROP_FPS);frames=v.get(cv2.CAP_PROP_FRAME_COUNT)
 assert rate==FR and abs(frames/rate-d['end'])<.09
 s=scenes(n,d)
 out=Image.new('RGB',(4*384,216*3))
 for i,j in enumerate([0,1,2,4,int(.14*len(s)),int(.31*len(s)),int(.45*len(s)),int(.55*len(s)),int(.77*len(s)),int(.89*len(s)),len(s)-2,len(s)-1]):
  t=int((s[j][0]+s[j][1])*.5)
  v.set(cv2.CAP_PROP_POS_FRAMES,t);ok,a=v.read();assert ok
  assert a.shape==(1080,1920,3) and a.std()>12
  out.paste(Image.fromarray(cv2.resize(a,(384,216),interpolation=cv2.INTER_AREA)[:,:,::-1]),(384*(i%4),i//4*216))
 v.release()
 out.save('render/%02d-check.jpg'%n,quality=90)
 test=sp.run([ff,'-hide_banner','-nostats','-xerror','-i',str(p),'-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True)
 e=test.stderr.decode('utf8','replace')
 assert test.returncode==0 and 'Video: h264' in e and 'Audio: aac' in e,e[-1000:]
 loud=float(re.findall(r'I:\s+(-?[\d\.]+) LUFS',e)[-1])
 peak=float(re.findall(r'Peak:\s+(-?[\d\.]+) dBFS',e)[-1])
 m=re.findall(r'time=(\d+):(\d+):([\d\.]+)',e)
 val=m[-1];ad=int(val[0])*3600+int(val[1])*60+float(val[2])
 assert abs(ad-d['end'])<.12
 print(n,round(frames/rate,3),ad,loud,peak,p.stat().st_size)
 assert -19<loud<-12 and peak<0
 assert len(re.findall('-->',p.with_suffix('.srt').read_text(encoding='utf-8-sig')))==len(d['cues'])
 result={'frames':frames,'fps':rate,'sec':d['end'],'audio':ad,'lufs':loud,'peak':peak,'bytes':p.stat().st_size}
 Path('render/%02d-qa.json'%n).write_text(json.dumps(result))
if __name__=='__main__':
 done=set()
 while len(done)<12:
  for n in range(1,13):
   if n in done:continue
   p=dest/(fn(n)+'.mp4')
   if not p.exists() or p.stat().st_size<20000000 or time.time()-p.stat().st_mtime<6:continue
   try:check(n)
   except Exception:traceback.print_exc()
   done.add(n)
  if len(done)<12:time.sleep(14)

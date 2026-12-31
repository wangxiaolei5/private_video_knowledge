from produce import *
def check(v):
 cap=cv2.VideoCapture(str(v))
 assert cap.isOpened()
 f=cap.get(5);n=cap.get(7);w=cap.get(3);h=cap.get(4)
 assert f==fps and n==round(fps*T) and w*16==h*9
 cap.release()
 p=subprocess.run([ff,'-hide_banner','-nostats','-xerror','-i',str(v),'-vf','vfrdet','-f','null','-'],capture_output=True,check=True)
 info=p.stderr.decode('utf8','replace')
 assert 'Audio:' not in info and 'VFR:0.000000' in info
 print(v.name,v.stat().st_size,n,f,w,h,n/f,flush=True)
def sheet():
 b=Image.new('RGB',(960,2*284))
 for j,v in enumerate(saves):
  cap=cv2.VideoCapture(str(v))
  for i,t in enumerate([.4,26.25,34,73.3,119.4,132.4]):
   cap.set(1,round(t*fps));ok,a=cap.read();assert ok
   b.paste(Image.fromarray(cv2.resize(a,(160,284),interpolation=cv2.INTER_AREA)[:,:,::-1]),(160*i,284*j))
  cap.release()
 b.save('v03/输出检查.jpg',quality=95)
if __name__=='__main__':
 st=(out/(title+'.srt')).read_text('utf-8-sig').strip().split('\n\n')
 assert re.sub(r'\s','',script)==''.join(x.splitlines()[2] for x in st)
 assert all(b==u for (_,b,*_),(u,*_) in zip(subs,subs[1:]))
 sheet()
 with fu.ThreadPoolExecutor(2) as pool:list(pool.map(check,saves+[mobile]))


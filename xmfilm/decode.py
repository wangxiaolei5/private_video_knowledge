from motion import *
for n in range(1,13):
 for k in range(200):
  if Path('render/%02d-qa.json'%n).exists():break
  time.sleep(8)
 f=dest/(fn(n)+'.mp4')
 st=time.time()
 p=sp.run([ff,'-v','error','-xerror','-progress','pipe:1','-hwaccel','cuda','-hwaccel_output_format','cuda','-i',str(f),'-an','-f','null','-'],stdout=sp.PIPE)
 result=p.stdout.decode().splitlines()
 frames=int([s.split('=')[-1] for s in result if s.startswith('frame=')][-1])
 expected=json.loads(Path('render/%02d-qa.json'%n).read_bytes())['frames']
 print(n,frames,expected,round(time.time()-st,1),'OK' if frames==expected and p.returncode==0 else 'FAIL')

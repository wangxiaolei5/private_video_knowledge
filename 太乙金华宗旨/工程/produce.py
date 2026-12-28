import subprocess as sp,time,sys,json,traceback
from pathlib import Path
from timeline import *
from score import synth
from motion import render,ff
def make(n):
 done=Path('render/%02d.done'%n)
 if done.exists():return
 a=time.time()
 while not ready(n):
  if time.time()-a>2100:raise RuntimeError('配音未就绪')
  time.sleep(4)
 d=make_timeline(n)
 print(n,'配乐',flush=True)
 synth(n,d)
 render(n)
 file=dest/(fn(n)+'.mp4')
 sp.run([ff,'-v','error','-xerror','-threads','4','-i',str(file),'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
 done.write_text(str(file.stat().st_size))
 print(n,'DECODE OK',flush=True)
from timeline import make as make_timeline
for n in map(int,sys.argv[1:]):
 try:make(n)
 except Exception:traceback.print_exc()


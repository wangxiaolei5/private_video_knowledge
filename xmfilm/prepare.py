import time, traceback
from score import *
while True:
 allready=True
 for n in range(1,13):
  done=Path('render/%02d.ok'%n)
  if done.exists():continue
  if not ready(n):
   allready=False;continue
  try:
   d=make(n)
   if n!=1 or not Path('render/01mix.wav').exists():synth(n,d)
   done.write_text(str(d['end']));print(n,'song done')
  except Exception:
   traceback.print_exc();allready=False
 if allready:break
 time.sleep(8)

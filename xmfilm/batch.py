from motion import *
import traceback,gc
for a in sys.argv[1:]:
 n=int(a)
 try:
  if n>=4:
   before=time.time()
   while not Path('pages/%03d.jpg'%(pg[n]-1)).exists() and time.time()-before<1500:time.sleep(6)
  render(n)
  gc.collect()
 except Exception as e:traceback.print_exc();print('FAIL',n,repr(e))

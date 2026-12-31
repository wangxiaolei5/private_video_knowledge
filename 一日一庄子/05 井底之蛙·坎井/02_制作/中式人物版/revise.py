from check import *
import shutil
original=V.parent/'井蛙动画'/'分段'
changed={'woman','child','man','market','blade','carve','scale','weigh','eye','cobbler','heel','street','sew','mason','hammer','tile','wire','read','talk','inward','sage','listen','cook','family'}
ids=[i for i,(a,m,k) in enumerate(shots[:-1]) if m in changed or (i>0 and shots[i-1][1] in changed)]
def full():
 write()
 print('Changed shots including cuts',ids,flush=True)
 for i in range(len(shots)-1):
  if i not in ids:
   for j in [0,1]:
    name=f'{i:02}_{j}.mp4'
    shutil.copyfile(original/name,dest/name)
 sequence=[9,10,11,12,13,14,18,23,74,87]+[i for i in ids if i not in (9,10,11,12,13,14,18,23,74,87,4,5,6,7,16,17)]
 if 'all' in sys.argv:sequence.extend([4,5,6,7,16,17])
 with fu.ProcessPoolExecutor(4) as pool:list(pool.map(render,sequence))
 integrity()
 join()
if __name__=='__main__': full()

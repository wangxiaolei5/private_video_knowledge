from book import *
import sys,os,json,re,math,difflib
sys.path.insert(0,'deps')
import numpy as np,soundfile as sf
sr=24000
def clock(t):
 ms=round(1000*t);return '%02d:%02d:%02d,%03d'%(ms//3600000,ms//60000%60,ms//1000%60,ms%1000)
def clean(t):
 return ''.join(x for x in t if x.isalnum())
def lines(text):
 # Use punctuation to suggest breaks. Cost penalizes cuts through a phrase.
 out=[]
 for v in re.findall('.+?[。！？][”」』]?|.+$',text):
  v=v.strip()
  if not v: continue
  N=len(v)
  best={N:(0,[])}
  for i in range(N-1,-1,-1):
   best[i]=(1e9,[])
   for k in range(i+1,min(i+25,N)+1):
    last=v[k-1]
    cost=(max(0,9-k+i)**2)*.6+(max(0,k-i-18)**2)*.23+5
    if k<N:
     cost+=0 if last in '，。？：；！' else 5 if last in '、”》' else 10 if last in '的和是就把要让' else 17
     if v[k] in '，。、“”《》！？：；' or last in '《“': cost+=200
    if not clean(v[i:k]):cost+=999
    if best[k][0]+cost<best[i][0]:best[i]=(best[k][0]+cost,[v[i:k]]+best[k][1])
  out+=best[0][1]
 return out
def ready(n):
 return Path(f'{n:02d}.txt').exists() and all(Path(key(n,b)+'.json').exists() for b in chunks(n))
def make(n):
 out=Path('render/%02d'%n)
 q=chunks(n); r=rows(n)
 cues=[];pts=[];markers=[];edits=0
 with sf.SoundFile(str(out)+'voice.wav','w',sr,1,subtype='PCM_16') as f:
  def gap(x):f.write(np.zeros(round(x*sr),np.float32))
  gap(2.1)
  for l,b in enumerate(q):
   name=key(n,b)
   y,hz=sf.read(name+'.mp3',dtype='float32')
   w=json.loads(Path(name+'.json').read_bytes());assert hz==sr
   a=clean(spoken(''.join(x[1] for x in b))); z=''; times=[]
   for text,start,length in w:
    text=clean(text)
    z+=text
    times.extend([(start+i/len(text)*length,start+(i+1)/len(text)*length) for i in range(len(text))])
   if a!=z:
    map1=[-1,len(a)];map2=[-1,len(z)]
    for i,j,s in difflib.SequenceMatcher(None,a,z,autojunk=False).get_matching_blocks():
     for k in range(s):map1.insert(-1,i+k);map2.insert(-1,j+k)
    miss=len(a)-len(map1)+2;edits+=miss
    if miss>2:print('check',n,l,miss,[(a[i:k],z[j:h]) for op,i,k,j,h in difflib.SequenceMatcher(None,a,z,autojunk=False).get_opcodes() if op!='equal'][:12])
    assert miss<max(6,len(a)*.05)
    times=[times[max(0,min(len(z)-1,int(round(i))))] for i in np.interp(np.arange(len(a)),map1,map2)]
   assert times[-1][1]<=len(y)/sr+.16
   off=f.tell()/sr;idx=0
   for j,line in b:
    for v in lines(line):
     cnt=len(clean(v))
     if cnt<1:continue
     start=times[idx][0]+off;end=times[idx+cnt-1][1]+off
     if not cues or cues[-1][2]!=j: markers.append(round(start-.1,4))
     cues.append([round(start-.07,4),round(end+.2,4),j,v]);idx+=cnt
   assert idx==len(times)
   tail=min(len(y),round((times[-1][1]+.36)*sr))
   y=y[:tail];y[-240:]*=np.linspace(1.,0.,240,dtype=np.float32)
   f.write(y)
   if l==0: gap(1.15)
   elif l==1:gap(.5)
   elif l+1<len(q):gap(.37 if b[-1][0]!=q[l+1][0][0] else .18)
  stop=f.tell()/sr
  gap(9.5)
  duration=f.tell()/sr
 assert len(markers)==len(r)
 for l in range(len(cues)-1):
  cues[l][1]=round(min(cues[l+1][0]-.012,max(cues[l][0]+.65,cues[l][1])),4)
 assert all(e>s for s,e,j,v in cues)
 d={'end':duration,'stop':stop,'marks':markers,'rows':r,'cues':cues}
 out.with_suffix('.json').write_text(json.dumps(d,ensure_ascii=False),encoding='utf8')
 (dest/'独立字幕'/(fn(n)+'.srt')).write_text('\n\n'.join(f'{i+1}\n{clock(s)} --> {clock(e)}\n{v}' for i,(s,e,j,v) in enumerate(cues))+'\n',encoding='utf-8-sig')
 print(f'{n} {duration:.2f}s  {len(cues)} cues, {edits} chars mapped, min={min(e-s for s,e,j,v in cues):.2f}')
 return d
if __name__=='__main__':
 for n in list(map(int,sys.argv[1:])) or range(1,9):
  if ready(n):make(n)
  elif Path(f'{n:02d}.txt').exists():print(n,'pending',[i for i,b in enumerate(chunks(n)) if not Path(key(n,b)+'.json').exists()][:8])

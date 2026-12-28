from voice import *
import re,numpy as np,math
from scipy.signal import butter,sosfilt
R=24000;out=D.parent/'03_成片'
def han(s):return re.sub(r'[^\u4e00-\u9fff]','',s)
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
marks=[];seq=[];subs=[];clips=[]
start=.22
for i,r,t,s,v,p,pitch in lines:
 data=json.loads(p.with_suffix('.json').read_text('utf8'))
 assert han(''.join(w for w,_,_ in data))==han(s) and len(han(s))==len(han(t)),(i,data,s)
 x,sr=sf.read(p);assert sr==R
 act=np.where(abs(x)>.0024)[0];begin=max(0,act[0]-int(.056*R))
 x=x[begin:act[-1]+int(.063*R)];x=sosfilt(butter(2,[78,10300],fs=R,btype='bandpass',output='sos'),x)
 x=.74*np.tanh(x*.113/(np.sqrt(np.mean(x*x))*.74))
 x[:300]*=np.linspace(0,1,300);x[-650:]*=np.linspace(1,0,650)
 end=start+len(x)/R
 clips.append((start,x));seq.append([start,end])
 pts=[]
 for w,o,d in data:
  pts.extend(start+o+j*d/len(w)-begin/R for j in range(len(w)))
 parts=t.split('/');beg=start-.063;k=0
 for j,part in enumerate(parts):
  k+=len(han(part))
  stop=pts[k]-.04 if j<len(parts)-1 else end+.128
  subs.append([beg,stop,part,i]);beg=stop
 print(i,'%.2f–%.2f'%(start,end),t)
 pause=[.45,.28,.38,.72,.56,.28,.28,.35,.45,.24,.37,.24,.24,.33,.74,.46,.38,.34,.39,.51,.83,.38,.59,.55,.33,.66,.75,.46,.28,.59,.55,.47][i-1] if i<33 else .3
 start=end+pause
T=math.ceil(end+3.7)
print(T,len(subs))
assert all(a[1]<=b[0]+1e-5 for a,b in zip(subs,subs[1:]))
print('tight',[(s,round(b-a,1))for a,b,s,n in subs if b-a<.86 or len(han(s))>6.6*(b-a)])
(D/'时轴.json').write_text(json.dumps([T,seq,subs],ensure_ascii=False),'utf8')
(out/'02 无用之用.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{s}' for i,(a,b,s,n) in enumerate(subs)),encoding='utf-8-sig')
track=np.zeros(T*R,'f')
for st,x in clips:
 p=round(st*R);track[p:p+len(x)]=x
sf.write(D/'旁白.wav',track,R,subtype='PCM_24')


from 节奏 import *
import numpy as np,scipy.signal as sig,subprocess as sp,soundfile as sf,imageio_ffmpeg
R=48000
F=imageio_ffmpeg.get_ffmpeg_exe()
vo=np.zeros(230*R)
def take(i):return {11:D/'读音备选3.wav',25:D/'读音25.wav'}.get(i,D/f'分句/S{i:02}.wav')
cues=[]
timed={}
def flat(x):return re.sub('[^一-龥]','',x)
def split(l):
 if len(l)<=14:return [l]
 candidates=[i+1 for i,x in enumerate(l) if x in "，。；：？！、" and 4<=i<=14 and len(l)-1-i>=4]
 if not candidates:return [l]
 i=min(candidates,key=lambda k:abs(k-min(12,len(l)*.5))+(3 if l[k-1]=='、' else 0))
 return [l[:i]]+split(l[i:])
for j,r in enumerate(board,1):
 a,b=T[j-1:j+1]
 ids=[int(i) for i in re.findall('S(\\d+)',r[4])]
 if j==35:continue
 if j==34:b=T[35]
 gap=.18
 ds=[sf.info(take(i)).duration for i in ids]
 avail=b-a-(2.02 if j in (38,39) else 0)
 dur=avail-(len(ids)-1)*gap
 use=min(dur-.16,sum(ds)*1.045)
 start=a+min(.43,(dur-use)*.45)
 for i,ss in zip(ids,ds):
  n=use*ss/sum(ds);end=start+n
  y=np.frombuffer(sp.check_output([F,'-loglevel','error','-i',str(take(i)),'-af',f'atempo={ss/n:.6f},highpass=f=67','-ar',str(R),'-f','f32le','-']),'<f4').astype(float)[:round(n*R)]
  y[:480]*=np.linspace(0,1,480);y[-720:]*=np.linspace(1,0,720)
  y*=.137/np.sqrt(np.mean(y*y));y=.92*np.tanh(y/.92)
  vo[round(start*R):round(start*R)+len(y)]=y
  timed[i]=(start,end)
  l=lines[i-1].replace('"','').replace('——','，')
  blocks=split(l)
  if i==38:blocks=l.split('；')
  if i==47:blocks=['每个点，用拇指指腹轻按','慢慢揉半分钟到一分钟','微微酸胀就够，别按到疼']
  if i==45:blocks=['现在说能做的','咳嗽、嗓子发紧','肺经上三个点','列缺、太渊、尺泽']
  if i==53:blocks=['上一期停在食指','这一期停在鼻旁','下一期胃经，从鼻旁接着走']
  weights=np.array([len(flat(q))+.9*len(re.findall('[，。；：？！、]',q))+.4 for q in blocks])
  energy=np.sqrt(np.mean(y[:len(y)//480*480].reshape(-1,480)**2,1))
  e=np.convolve(energy,np.ones(8)/8,mode='same')
  times=[quant(start)]
  for f in np.cumsum(weights)[:-1]/sum(weights):
   dist=np.arange(len(e))-len(e)*f
   ix=np.argmin(np.log(.001+e)+.00235*dist**2)
   times.append(quant(start+ix*.01))
  times.append(quant(min(end+.08,b-(2 if j in (38,39) else .01))))
  for k,q in enumerate(blocks):
   cues.append([times[k],times[k+1],q.strip('，。；：、'),i])
  print(i,round(ss/n,2),[round(t,2) for t in times],'/'.join(blocks))
  start=end+gap
assert flat(''.join(lines))==flat(''.join(q[2] for q in cues))
sf.write(out/'02 手阳明大肠经·纯人声.wav',vo,R,subtype='PCM_24')
(D/'字幕.json').write_text(json.dumps(cues,ensure_ascii=False),'utf8')
save('02 手阳明大肠经.srt','\n\n'.join(f'{k}\n{stamp(a)} --> {stamp(b)}\n{s}' for k,(a,b,s,i) in enumerate(cues,1))+'\n')
save('02 手阳明大肠经·配音稿.txt','\n'.join(lines)+'\n')

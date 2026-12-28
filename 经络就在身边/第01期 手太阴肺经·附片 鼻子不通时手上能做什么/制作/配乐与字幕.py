import subprocess as sp, json,re
import numpy as np,soundfile as sf,scipy.signal as sig,imageio_ffmpeg
from pathlib import Path
d=Path(__file__).resolve().parent;out=d.parent
ff=imageio_ffmpeg.get_ffmpeg_exe()
R=48000
vo=np.zeros(90*R)
A=[(.22,5.72),(6.35,10.65),(11.14,17.91),(20.13,27.94),(30.20,35.26),(35.5,40.87),(41.1,50.19),(50.39,53.86),(54.14,61.82),(62.38,66.62),(67.19,72.85),(73.12,77.9),(78.23,83.42),(83.82,88.76)]
texts="""鼻子堵，流清涕，闻不到味？/有两处，可以试着轻揉
先说清楚，哪些人不能按/比怎么按更重要
孕妇、儿童/皮肤破损或正在出血的人/服用抗凝药的人，都别自己按
两三天不见好，要去看医生/要是越按越堵、出血、脸胀发热/立即停下，就医
这里要分清楚/古书写的是取穴/用的是针和灸
咱们说的按揉/是后来的日常做法/跟针灸是两回事
第一个，迎香/在鼻翼外缘旁的鼻唇沟里/用食指指腹轻轻打圈/三十秒到一分钟，两边都做
力度以不痛为准/别掐出红印
第二个，合谷/拇指食指并拢/虎口最高处稍偏食指一侧/用拇指轻按三十秒
《针灸大成》里有一句歌诀/面口合谷收
一个在鼻旁，一个在虎口/两个穴都在手阳明大肠经上
这是中医经络理论里的联系/不能据此保证效果
每个人不一样/别把揉通了，当成经脉通了的证据
这是一个可以试的小动作/不能替代诊断和治疗""".splitlines()
raw=(d/'讲稿.txt').read_text('utf-8-sig')
assert re.sub('[^一-龥]','',''.join(texts))==re.sub('[^一-龥]','',raw)
cues=[]
for i,(s,(a,b)) in enumerate(zip(texts,A),1):
 p=d/f'F{i:02}.wav';rate=sf.info(p).duration/(b-a)
 y=np.frombuffer(sp.check_output([ff,'-loglevel','error','-i',str(p),'-af',f'atempo={rate:.6f},highpass=f=67','-ar','48000','-f','f32le','-']),'<f4').astype(float)
 y=y[:round((b-a)*R)]
 y[:600]*=np.linspace(0,1,600);y[-850:]*=np.linspace(1,0,850)
 y*=.148/np.sqrt(np.mean(y*y))
 y=.92*np.tanh(y/.92)
 vo[round(a*R):round(a*R)+len(y)]=y
 energy=np.sqrt(np.mean(y[:len(y)//480*480].reshape(-1,480)**2,1))
 blocks=s.split('/');weights=[len(re.sub('[《》]','',q))+1.2 for q in blocks];starts=[round(a*24)/24]
 for k,f in enumerate(np.cumsum(weights)[:-1]/sum(weights)):
  e=np.convolve(energy,np.ones(9)/9,mode='same')
  dist=np.arange(len(e))-len(e)*f
  ix=np.argmin(np.log(.001+e)+.0025*dist**2)
  starts.append(round((a+ix*.01)*24)/24)
 starts.append(round((b+.05)*24)/24)
 for j,q in enumerate(blocks):
  cues.append([starts[j],starts[j+1],q])
 print(i,[round(t,2) for t in starts],round(max(abs(y)),3))
def clock(a):
 m=round(a*1000)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
(d/'字幕.json').write_text(json.dumps(cues,ensure_ascii=False),'utf8')
(out/'鼻子不通时手上能做什么.srt').write_text('\n\n'.join(f'{j}\n{clock(a)} --> {clock(b)}\n{s}' for j,(a,b,s) in enumerate(cues,1))+'\n','utf-8-sig')
sf.write(out/'科普旁白·纯人声.wav',vo,R,subtype='PCM_24')
rng=np.random.default_rng(345)
bed=np.zeros((len(vo),2))
def add(start,y,pan=0):
 a=round(R*start)
 bed[a:a+len(y)]+=y[:,None]*np.array([1-pan,1+pan])
def mist(t,lo,hi):
 x=sig.sosfilt(sig.butter(2,[lo,hi],fs=R,btype='bandpass',output='sos'),rng.normal(size=len(t)))
 return x/x.std()
def env(t,attack,release):return np.minimum(1,t/attack)*np.minimum(1,(t[-1]-t)/release)
def air(s,f,d,amp,pan):
 t=np.arange(round(d*R))/R
 phase=np.cumsum(2*np.pi*f/R*(1+.0024*np.sin(t*30)-.015*np.exp(-t*12)))
 x=np.sin(phase)+.15*np.sin(phase*2)+.047*np.sin(phase*3)+.039*mist(t,900,4200)
 add(s,x*env(t,.39,.8)**1.5*amp,pan)
for s,f,dur,pan in [(.02,392,2.5,-.18),(1.97,440,1.92,.12),(3.42,329.63,2.56,-.12),(79.2,293.66,3.4,.17),(82.1,392,2.7,-.17),(84.4,329.63,1.8,0),(85.68,293.66,3.28,.05)]:
 air(s,f,dur,.019,pan)
for s,f,amp in [(6,146.83,.026),(11,146.83,.014),(20,130.81,.016),(54.27,587.33,.014)]:
 t=np.arange(2*R)/R
 add(s,amp*(np.sin(t*2*np.pi*f)+.33*np.sin(t*2*np.pi*f*2.007))*np.exp(-t*3.5)*env(t,.035,.3))
for s in [30,62]:
 t=np.arange(round(.56*R))/R
 add(s,mist(t,350,4700)*env(t,.18,.38)**1.8*(.008+.003*np.cos(t*56)),.24)
for j in range(4):
 t=np.arange(round(.56*R))/R
 add(45.25+j*.8,mist(t,900,2800)*env(t,.23,.33)**1.8*.0016)
for j,(f,pan) in enumerate([(146.83,-.34),(220,.34),(293.66,.1)]):
 t=np.arange(R*11)/R
 for det in [-.45,.48]:
  ph=(f+det)*2*np.pi*t+.065*np.sin(t*30+j)
  add(67,np.sin(np.pi*t/11)**1.3*.0048*(np.sin(ph)+.27*np.sin(2*ph)+.12*np.sin(ph*3)),pan)
for a,b in [(0,6),(78,89)]:
 t=np.arange((b-a)*R)/R
 add(a,mist(t,110,650)*env(t,.4,.9)*.0019)
mix=bed+vo[:,None]
for a,b in [(18,20),(28,30),(89,90)]:assert np.max(abs(mix[R*a:R*b]))==0
sf.write(d/'混音.wav',mix,R,subtype='PCM_24')

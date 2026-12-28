import os,sys
from pathlib import Path
D=Path(__file__).resolve().parent
os.chdir(D)
dll=os.add_dll_directory('C:/Program Files/Blender Foundation/Blender 5.3/blender.crt')
import numpy as np, soundfile as sf, subprocess as sp, imageio_ffmpeg as ff, json,re
import scipy.signal as sig
sr=24000
F=ff.get_ffmpeg_exe()
lines=Path('台词.txt').read_text('utf-8-sig').strip().splitlines()
voc=[]; tl=[];subs=[]
time=.32
def rms(x):return np.sqrt(np.mean(x*x))
def stamp(s):
 h,r=divmod(round(s*1000),3600000);m,r=divmod(r,60000);z,v=divmod(r,1000);return f'{h:02}:{m:02}:{z:02},{v:03}'
for i,line in enumerate(lines,1):
 role,txt,d=line.split('|')
 speed=1.08 if role=='讲' else 1.03
 x=np.frombuffer(sp.check_output([F,'-v','error','-i',f'分句/{i:02}.wav','-af',f'atempo={speed},highpass=f=68','-f','f32le','-']),np.float32).copy()
 x[:120]*=np.linspace(0,1,120);x[-250:]*=np.linspace(1,0,250)
 x=x*.135/rms(x)
 x=np.tanh(x*1.2)*.85
 start=time;end=start+len(x)/sr
 voc.append((start,x));tl.append([start,end,role,txt])
 time=end+float(d)
 s=txt.rstrip('，。！')
 s=s.replace('，','  ').replace('！','  ')
 cut={6:'前面',8:'《灵枢》',10:'字',12:'疼痛',15:'背后',17:'绕肩胛',24:'说',26:'的',27:'时间',28:'说清楚',32:'下一集'}
 chunks=[(start,end,s)]
 if i in cut:
  k=s.index(cut[i])+len(cut[i]);n=round(len(x)*k/len(s));a=np.arange(max(n-9200,3200),min(n+9200,len(x)-2200),240)
  cost=[rms(x[j-500:j+500])+.009*abs(j-n)/9200 for j in a]
  m=start+a[np.argmin(cost)]/sr
  chunks=[(start,m,s[:k].strip()),(m,end,s[k:].strip())]
 for b,e,sub in chunks:
  if sub:subs.append((float(b),float(e+(min(.13,float(d)) if e==end else 0)),sub))
total=time+.45
N=int(total*sr)
voice=np.zeros(N);music=np.zeros(N);fx=np.zeros(N)
rng=np.random.default_rng(125)
def add(track,t,x):
 j=int(t*sr);track[j:j+len(x)]+=x[:max(0,min(len(x),len(track)-j))]
for t,x in voc:add(voice,t,x)
def note(t,midi,amp=.06,dec=1,glass=False):
 f=440*2**((midi-69)/12)
 u=np.arange(round(sr*dec*4))/sr
 x=np.zeros_like(u)
 for j,(a,q) in enumerate(zip([1,.42,.24,.105,.055,.045,.02],[1,2.005,3.011,4.04,5.088,6.123,7.18] if not glass else [1,2.007,2.698,4.89,5.4,6.11,7.01])):
  x+=a*np.exp(-u*(1+j*.59)/dec)*np.sin(2*np.pi*f*q*(u+.00016*(1-np.exp(-u*51)))+j*.81)
 x*=np.minimum(1,u*190)
 add(music,t,x*amp)
def whoosh(t,d=.4,a=.045,cut=2800):
 u=np.arange(round(sr*d))/sr
 w=sig.sosfilt(sig.butter(2,[360,cut],fs=sr,btype='band',output='sos'),rng.normal(size=len(u)))
 add(fx,t,a*w*np.sin(np.pi*u/d)**2)
for i in range(0,30):
 t=0.08+3.4*i
 if t>total: break
 p=[(50,57,64,69),(45,52,59,64),(47,54,62,69),(43,50,59,62),(50,57,62,66),(47,54,62,64)][i%6]
 note(t,p[0],.057,1.17)
 note(t+.11,p[1],.032,1.32)
 if i%5!=3:note(t+.84,p[2],.032,.74)
 if i%4 in [0,1]:note(t+1.72,p[3],.035,.96)
 if i%4==0:note(t+2.55,p[2],.021,.82)
for i in [1,5,7,8,9,11,13,16,18,21,23,25,27,29,31]:
 t=tl[i-1][0]
 note(t-.14, [74,76,78,81][i%4],.035,.93,True)
 if i in [8,13,18,23,31]:
  whoosh(t-.33,.37,.032,4200);whoosh(t-.22,.36,.015,6600)
for i in [2,3,4,19,20,27,28,30]:
 t=tl[i-1][0]
 note(t-.08,69,.04,.24)
for k,m in enumerate([62,69,74,78]):note(tl[-1][1]-.98+.22*k,m,.038,1.35)
amb=music.copy()
for lag,fac in [(.16,.165),(.34,.12),(.49,.082),(.67,.071),(.8,.045),(.98,.035)]:
 add(amb,lag,music*fac)
amb*=np.minimum(1,np.linspace(total,0,N)/1.6)
mix=voice+amb+fx
sf.write('旁白.wav',voice,sr,subtype='PCM_24')
sf.write('配乐与拟音.wav',amb+fx,sr,subtype='PCM_24')
sf.write('混音.wav',mix/max(np.max(abs(mix)),1)*.93,sr,subtype='PCM_24')
Path('时间轴.json').write_text(json.dumps(dict(total=total,lines=tl,subs=subs),ensure_ascii=False,indent=1),'utf8')
Path('../01 肩疼，你指的是哪儿.srt').write_text(''.join(f'{i}\n{stamp(b)} --> {stamp(e)}\n{s}\n\n' for i,(b,e,s) in enumerate(subs,1)),'utf-8-sig')
for i,(t,e,r,x) in enumerate(tl,1):print(i,round(t,1),x)
print(total,rms(voice),rms(amb),max((len(s),s) for _,_,s in subs))

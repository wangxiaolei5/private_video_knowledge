from timeline import *
import random,functools,math
from scipy import signal
from functools import lru_cache
def synth(n,d):
 secs=d['end'];stop=d['stop']
 root=[0,48,50,43,46,50,48,45,50,48,46,45,50][n]
 seed=np.random.default_rng(36673+n)
 R=random.Random(1729+n)
 scale=[0,2,4,7,9]
 def pitch(k):
  return 440*2**((root+scale[k%5]+12*(k//5)-69)/12)
 @lru_cache(maxsize=120)
 def note(kind,k,bend):
  f=pitch(k);length=[5,4.5,7.5,3,5][kind]
  t=np.arange(round(length*sr),dtype=np.float32)/sr
  if kind in (0,1):
   # Plucked silk strings, with a slow left-hand slide and uneven partial decay.
   freq=f*(1+.006*np.exp(-t*19)+.0018*np.sin((4.3+.1*k)*np.pi*2*t)*np.minimum(1,t*2))
   if bend:freq*=1+(pitch(k+bend)/f-1)*.5*(1+np.tanh((t-.63)*6))
   ph=(np.cumsum(freq,dtype='float64')*(2*np.pi/sr)).astype(np.float32)
   y=t*0
   for i in range(1,15 if not kind else 10):
    tau=(1.52 if kind==0 else 2.1)/(1+.16*i+.017*i*i)
    y+=(np.sin(i*ph*np.sqrt(1+.000057*i*i)+i*.32)*np.exp(-t/tau)*np.sin(i*1.18)/(i**.98)).astype('f')
   y+=.13*np.sin(2*ph*1.001)*np.exp(-t*1.2)
   y+=seed.normal(0,.12 if not kind else .065,len(t))*np.exp(-t*92)
   y*=np.minimum(t*420,1)
  elif kind==2:
   y=sum((np.sin(2*np.pi*f*k*t)*np.exp(-t*d)*v).astype('f') for k,d,v in [(1,.59,1),(1.003,.66,.37),(2.72,.93,.19),(4.25,1.8,.08),(6.8,3,.03)])*np.minimum(t*130,1)
  else:
   noise=seed.standard_normal(len(t)).astype('f')
   lfo=np.sin(2*np.pi*(4.7+.09*(k%3))*t)
   freq=f*(1-.026*np.exp(-t*25)+lfo*.0043*np.minimum(1,t*1.7)+.0017*np.sin(t*4.4))
   ph=(np.cumsum(freq,dtype='float64')*(2*np.pi/sr)).astype(np.float32)
   air=signal.sosfilt(signal.butter(2,[700,3200],fs=sr,btype='bandpass',output='sos'),noise)
   y=(np.sin(ph)+.18*np.sin(ph*2+.6)+.037*np.sin(ph*3)+.055*air)*np.minimum(1,t*4)*np.maximum(0,1-t/length)**1.1*(.92+.07*lfo)
  y*=np.minimum(1,(t[-1]-t)*4)
  return (y/np.max(abs(y))).astype('f')
 events=[]
 def add(t,kind,k,v,b=0):
  pan=[-.28,.34,0,.24,-.22][kind]+R.uniform(-.1,.1)
  events.append((t,kind,k,v,b,pan))
 beat=[0,1.17,1.10,1.26,1.19,1.15,1.23,1.19,1.09,1.28,1.15,1.24,1.07][n]
 phrases=[[3,6,5,3,2,3,0],[3,5,7,8,7,5,3],[5,3,2,3,5,6,5],[0,2,3,5,7,5,3],[3,4,5,6,5,3,0],[7,6,5,3,1,3,0],[2,3,5,6,8,7,5],[8,7,5,6,3,2,0],[5,6,7,6,5,2,3],[0,3,4,6,5,3,0],[5,4,3,2,1,3,0],[7,5,6,3,2,3,5]]
 add(.1,2,7,.125);add(.22,0,0,.32);add(1.05,0,4,.24);add(1.76,1,7,.21);add(3.2,3,8,.084);add(5.5,0,2,.12,1)
 i=0;start=7.6
 while start<stop-12:
  p=phrases[(n-1) if i%4==0 else R.randrange(12)]
  rootnote=R.choice([0,0,-2,-5,-2,-3])
  div=R.choice([[0,2,3,4,6,7.5,8],[0,1.5,2,4,5,6,8],[0,1,2.5,3,5,8,9],[0,2.5,3,4,6,8.5,9],[0,1,3,4.5,5,7,8]])
  gain=R.uniform(.65,1.08)
  add(start,0,rootnote,.14*gain)
  add(start+4*beat,0,rootnote+R.choice([0,3,5]),.09*gain)
  if i%4==1:add(start+7*beat,2,8,.045)
  for j,k in enumerate(p):
   if i%5==4 and j not in (0,3,6):continue
   time=start+(.49+div[j])*beat+R.uniform(-.055,.055)
   if i%3==1 and j in (0,3,5):
    add(time,3,k+5,.037*gain)
   else:
    if R.random()<.09 and j!=0:add(time-.14,1,k-1,.05*gain)
    add(time,R.choice([0,1]) if j>0 else 1,k,.102*R.uniform(.76,1.12)*gain,R.choice([-1,1]) if j in (1,4) and R.random()<.25 else 0)
   if j==6 and i%4==0:add(time+.26,1,k+5,.065)
  i+=1;start+=beat*R.choice([12,12,14,16])
 for off,k,amp in [(-2,0,.18),(.3,5,.25),(1.6,7,.19),(2.25,6,.19),(3,3,.18),(4.5,0,.23),(4.8,5,.12)]:
  add(stop+off,0,k,amp)
 add(stop+.26,2,10,.094)
 events.sort()
 # Stereo room reflections and fine diffuse decay.
 irs=[]
 for c in range(2):
  t=np.arange(sr*3,dtype=np.float32)/sr
  ir=(seed.normal(0,1,len(t))*np.exp(-2.8*t)*(1-np.exp(-22*t))).astype('f')
  ir=signal.sosfilt(signal.butter(2,2900,fs=sr,output='sos'),ir).astype('f');ir*=.39/np.linalg.norm(ir)
  for echo,vol in [(.087,.18),(.216,.105),(.412,.08),(.625,.055)]:ir[int((echo+c*.028)*sr)]+=vol
  ir[0]=1.;irs.append(ir)
 N=round(secs*sr);step=36*sr;over=3*sr
 tail=np.zeros((over,2),'f')
 path='render/%02d'%n
 with sf.SoundFile(path+'voice.wav') as vo, sf.SoundFile(path+'mus.wav','w',sr,2,subtype='PCM_16') as music,sf.SoundFile(path+'mix.wav','w',sr,2,subtype='PCM_16') as mix:
  for base in range(0,N,step):
   size=min(step,N-base);s=np.zeros((size+over,2),'f')
   for ts,kind,k,v,b,pan in events:
    j=round(ts*sr)-base
    if j>=size:break
    if j<-sr*8:continue
    a=note(kind,k,b)
    if j+len(a)<=0:continue
    x=a[max(0,-j):min(len(a),size-j)]*v
    s[max(0,j):max(0,j)+len(x),0]+=x*(1-pan)
    s[max(0,j):max(0,j)+len(x),1]+=x*(1+pan)
   for c in range(2):s[:-1,c]=signal.oaconvolve(s[:size,c],irs[c])
   s[:over]+=tail;tail=s[size:].copy();s=s[:size]
   t=np.arange(base,base+size,dtype=np.float64)/sr
   fade=np.clip((secs-t)*.35,0,1)
   s*=fade[:,None]
   music.write(s)
   amt=(.62+.29*np.clip((2.6-t),0,1)+.19*np.clip((t-stop)*.7,0,1))[:,None]
   v=vo.read(size,dtype='float32')
   v=signal.sosfilt(signal.butter(2,78,btype='highpass',fs=sr,output='sos'),v)
   y=(v[:,None]*2.49+s*amt)
   mix.write((.88*np.tanh(y/.88)).astype('f'))
 note.cache_clear()
if __name__=='__main__':
 for n in list(map(int,sys.argv[1:])) or [1]:
  synth(n,json.loads(Path('render/%02d.json'%n).read_bytes()))
  print(n,'done')

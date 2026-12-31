from 节奏 import *
import numpy as np, soundfile as sf,scipy.signal as ss
R=48000
v,rate=sf.read(out/'02 手阳明大肠经·纯人声.wav',dtype='float32')
assert rate==R and len(v)==230*R
mix=np.zeros((len(v),2),np.float32)
rand=np.random.default_rng(23553)
def tfor(d):return np.arange(round(d*R))/R
def send(t,x,pan=0):
 start=round(t*R)
 mix[start:start+len(x)]+=x[:,None]*[1-pan,1+pan]
def env(t,a,b):return np.clip(t/a,0,1)*np.clip((t[-1]-t)/b,0,1)
def noise(t,lo,hi):
 x=ss.sosfilt(ss.butter(2,[lo,hi],fs=R,btype='bandpass',output='sos'),rand.normal(size=t.size))
 return x/x.std()
def bamboo(start,d,f,pan,amp=.015):
 t=tfor(d)
 ph=np.cumsum((2*np.pi*f/R)*(1-.017*np.exp(-20*t)+.0021*np.sin(2*np.pi*4.54*t)))
 x=(np.sin(ph)+.11*np.sin(2*ph+.3)+.049*np.sin(ph*3)+.052*noise(t,760,5000))
 x*=amp*env(t,.36,.89)**1.45*(1+.08*np.sin(t*3.33))
 send(start,x,pan)
for j,(t0,dur,freq) in enumerate([(0,3.81,293.66),(3.19,2.82,440),(5.64,3.73,392),(12.2,3.28,329.63),(45,2.88,293.66),(47.22,4.08,220),(126.6,3.21,329.63),(129.15,3.67,392),(132.46,5.55,293.66),(200.48,3.12,220),(202.76,4.57,293.66),(210.81,4.65,261.63),(215.58,4.15,329.63),(219.37,3.52,392),(225.61,4.31,293.66)]):bamboo(t0,dur,freq,.19*(-1)**j)
def string(start,d,f,amp=.0038):
 t=tfor(d)
 for n in range(3):
  ph=(f+[.38,-.25,0][n])*2*np.pi*t+.094*np.sin(t*25+n)
  x=amp*(np.sin(ph)+.28*np.sin(ph*2.001)+.105*np.sin(ph*3))*np.sin(np.pi*t/d)**1.45
  send(start,x,.33*(n-1))
for a,dur,f in [(18.48,10.45,146.83),(22.25,6.34,220),(36.25,9.75,196),(39.9,7.5,146.83),(51.6,16,146.83),(55,12.74,220),(62.6,5.5,293.66),(82.91,5.1,130.81),(114.75,4.5,164.81),(145.1,12.5,130.81),(148.54,11,196),(221.6,7.55,146.83),(222.1,6.1,220)]:string(a,dur,f)
def bell(at,f=659.25):
 t=tfor(1.31)
 y=.019*env(t,.019,.32)*np.exp(-3.96*t)*(np.sin(f*2*np.pi*t)+.22*np.sin(f*4.03*np.pi*t))
 send(at,y)
for a in [3.09,23.9,24.68,34.64,36.93,38.9,62.65,63.16,88.18,92,95.34,95.91,96.52,98.79,108.48,109.75,121.74,124.71,126.62,129.31,182.21,182.93,183.47,187.04,188]:bell(a)
for a in [160,167]:
 t=tfor(1.15);send(a,.045*np.sin(2*np.pi*(98*t-.81*np.exp(-t*18)))*env(t,.024,.42)*np.exp(-5.6*t))
for a,i in [(0,1),(6.45,1),(12.23,1),(14.9,0),(27.37,0),(55.23,1),(58.91,1),(112.21,1),(141.74,0),(157.36,1),(189.04,0),(196.8,0),(197.24,0),(197.72,0),(207.48,1),(227.04,1)]:
 t=tfor(.54 if i else .62)
 x=noise(t,430 if i else 110,4600 if i else 1850)*env(t,.16,.42)**1.5*(.0068 if i else .0023)
 send(a,x*(1+.28*np.sin(t*54)),.16)
t=tfor(1);send(227.18,.052*np.sin(t*2*np.pi*110)*env(t,.013,.3)*np.exp(-t*14))
for a,dur in [(0,16),(132.65,9.94),(207.35,8.0)]:
 t=tfor(dur);send(a,noise(t,94,579)*env(t,.48,1.64)*.00145,-.2)
mix+=v[:,None]
for a,b in [(165,167),(172,174)]:
 assert np.max(abs(mix[a*R:b*R]))==0
print('peak',np.max(abs(mix)),flush=True)
sf.write(D/'整混.wav',mix,R,subtype='PCM_24')

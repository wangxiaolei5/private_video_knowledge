import numpy as np, soundfile as sf, json
from pathlib import Path
from scipy.signal import resample_poly
dest=Path('试听')
old=Path('../空舟渡/工程/国漫/声画重剪')
meta=json.loads((old/'对白时码.json').read_text('utf8'))
x,r=sf.read(old/'对白分轨.wav')
def clip(v):
 x=v.astype(float)
 ys=np.where(np.abs(x)>.004)[0]
 x=x[max(0,ys[0]-2250):ys[-1]+4400].copy()
 x[:160]*=np.linspace(0,1,160);x[-320:]*=np.linspace(1,0,320)
 x*=.105/np.sqrt(np.mean(x**2))
 return .92*np.tanh(x/.92)
a=[];b=[]
for ref,ix in zip(['01_低落','02_焦急','03_愤怒','04_惊讶','05_悲伤'],[1,5,10,54,67]):
 f=dest/(ref+'.wav')
 if not f.exists() and ix==67:
  y,rs=sf.read('test1.wav');sf.write(f,clip(y),rs)
 y,rs=sf.read(f)
 y=clip(resample_poly(y,r,rs))
 wav=clip(x[round(meta['a'][ix]*r):round(meta['b'][ix]*r)].mean(1))
 a.extend([np.zeros(round(.48*r)),y])
 b.extend([np.zeros(round(.92*r)),wav,np.zeros(round(.4*r)),y])
for n,t in [('空舟渡·五句情绪试听.wav',a),('空舟渡·逐句对比（先旧后新）.wav',b)]:
 y=np.concatenate(t+[np.zeros(r//3)])
 sf.write(dest/n,y,r)
 print(n,len(y)/r,np.max(abs(y)))

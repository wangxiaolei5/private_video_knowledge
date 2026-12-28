import os
from pathlib import Path
D=Path(__file__).resolve().parent
os.chdir(D.parents[2])
from pathlib import Path
import os,sys
root=Path('AI配音/Kokoro中文').resolve()
os.chdir(root/'kokoro-multi-lang-v1_1')
dlls=[os.add_dll_directory(str(p)) for p in [Path('C:/Program Files/Blender Foundation/Blender 5.3/blender.crt'),root/'lib/bin'] if p.exists()]
sys.path.insert(0,str(root/'lib'))
import sherpa_onnx as so
import soundfile as sf,numpy as np
cfg=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig('model.onnx','voices.bin','tokens.txt','lexicon-zh.txt','espeak-ng-data',lang='zh'),num_threads=4,debug=False))
model=so.OfflineTts(cfg)
print('speakers',model.num_speakers,flush=True)
for i in [100,99,95,88,80,72,62,55,48,102,93,83,76,70,60,54]:
 a=model.generate('你看，同样是肩膀疼。',sid=i,speed=1.)
 x=np.array(a.samples);fs=a.sample_rate
 sf.write(D/f'声线{i}.wav',x,fs)
 pp=[]
 for j in range(0,len(x)-1300,360):
  seg=x[j:j+1300]
  if np.std(seg)<.025: continue
  r=np.correlate(seg,seg,'full')[1299:]
  m=65+np.argmax(r[65:336])
  if r[m]>.32*r[0]: pp.append(fs/m)
 print(i,len(x)/fs,np.percentile(pp or [0],[20,50,80]).round(),flush=True)

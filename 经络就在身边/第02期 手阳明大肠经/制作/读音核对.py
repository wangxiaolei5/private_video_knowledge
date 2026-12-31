from pathlib import Path
import os,sys
D=Path(__file__).resolve().parent
lines=(D/'口播底稿.txt').read_text('utf-8-sig').strip().splitlines()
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


clips=[]
for i,l in enumerate(['起于，食指指尖。指甲角旁，商阳。','起于食指，指尖，指甲角旁，商阳。','起于食指指尖，指甲角旁，商阳。','从食指，指尖起，过手背、前臂、上毕，到肩，到锁骨。']):
 a=model.generate(l,sid=100,speed=[1.,1.06,1.15,1.09][i])
 y=np.array(a.samples)
 ix=np.flatnonzero(abs(y)>.006)
 y=y[max(0,ix[0]-1100):ix[-1]+2200]
 clips.extend([y,np.zeros(6000)])
 sf.write(D/f'读音备选{i}.wav',y,a.sample_rate,subtype='PCM_24')
sf.write(D/'临时审听.wav',np.concatenate(clips),a.sample_rate)

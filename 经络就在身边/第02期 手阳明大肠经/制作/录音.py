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

for i,l in enumerate(lines,1):
 p=D/'分句'/f'S{i:02}.wav'
 if len(sys.argv)>1 and str(i) not in sys.argv[1:]: continue
 text=l.replace('《','').replace('》','')
 text=text.replace('"','').replace('肩髃','肩鱼').replace('曲池','区池').replace('下膈','下格').replace('合谷','合谷').replace('上臂','上毕').replace('——','，').replace('一侧','一侧')
 if i in [11,25]:text=text.replace('食指','十指')
 if i in [26,27,47]:text=text.replace('拇指','母指')
 a=model.generate(text,sid=100,speed=1.08 if i in [2,6,8,13,32,33,42,43,45,47,48,53] else 1.045)
 y=np.array(a.samples)
 ix=np.flatnonzero(abs(y)>.006)
 y=y[max(0,ix[0]-1100):ix[-1]+2200]
 sf.write(p,y,a.sample_rate,subtype='PCM_24')
 print(i,round(len(y)/a.sample_rate,2),l,flush=True)

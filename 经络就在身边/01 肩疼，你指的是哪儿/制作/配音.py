from pathlib import Path
import os,sys
D=Path(__file__).resolve().parent
lines=(D/'台词.txt').read_text('utf-8-sig').strip().splitlines()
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

(D/'分句').mkdir(exist_ok=True)
for i,l in enumerate(lines,1):
 role,txt,delay=l.split('|')
 path=D/'分句'/f'{i:02}.wav'
 if len(sys.argv)>1 and str(i) not in sys.argv[1:]:continue
 if len(sys.argv)==1 and path.exists():continue
 text=txt.replace('《','').replace('》','').replace('臑','闹').replace('灵枢','灵书').replace('上臂','上毕').replace('肩胛','肩甲')
 text={8:'咱们翻开灵书，先看这四个字。',9:'肩前闹痛。',10:'这个闹字，指的是肩和肘之间的上臂。'}.get(i,text)
 sid,speed={'爸':(72,1.00),'女':(45,1.03),'讲':(100,1.05)}[role]
 a=model.generate(text,sid=sid,speed=speed)
 y=np.array(a.samples)
 ix=np.flatnonzero(abs(y)>.006)
 y=y[max(0,ix[0]-1300):ix[-1]+2600]
 sf.write(path,y,a.sample_rate,subtype='PCM_24')
 print(i,round(len(y)/a.sample_rate,2),txt,flush=True)


from engine import *
import soundfile as sf
dest=ROOT/'试听'
dest.mkdir(exist_ok=True)
m=engine()
cases=[('七年前，我爹死在这条江上。','低落',.69,320),('让开！快让开！','焦急',.92,369),('别碰！','愤怒',.75,552),('你见过他？他在哪儿？','惊讶',.74,35)]
for n,(text,style,level,seed) in enumerate(cases,1):
 f=dest/f'0{n}_{style}.wav'
 if f.exists():continue
 sr,x=say(m,'音色/voice_11.wav',text,style,level,seed)
 sf.write(f,x*.88,sr)
 print('done',f,flush=True)

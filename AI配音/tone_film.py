import sys, pathlib as p;sys.path.insert(0,'../xmfilm/deps');import soundfile as sf, numpy as np,os;sys.path.insert(0,'../空舟渡/工程/国漫/声画重剪/packages');d=os.add_dll_directory('C:/Program Files/Blender Foundation/Blender 5.3/blender.crt');import parselmouth as pm
from pathlib import Path
D=Path('../空舟渡/工程/国漫/情绪配音')
for f in [*Path('音色').glob('*.wav'),*(D/'分句').glob('*.wav')]:
 x,r=sf.read(f);a=pm.Sound(x.mean(1) if x.ndim==2 else x,r).to_pitch(pitch_floor=73,pitch_ceiling=530).selected_array['frequency'];print(f.name,round(len(x)/r,2),np.round(np.percentile(a[a>0],[10,50,90])).astype(int) if (a>0).any() else 'silent')
 if f.name in ('voice_05.wav','voice_09.wav','voice_12.wav'):print([round(20*np.log10(np.std(z)+1e-8)) for z in np.array_split(x,round(len(x)*5/r))])

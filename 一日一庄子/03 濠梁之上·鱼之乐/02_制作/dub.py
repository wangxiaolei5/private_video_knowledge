# -*- coding: utf-8 -*-
"""第3集配音对齐：按固定时间槽落位，裁切静音、做音色处理，输出旁白.wav。"""
import re, json, sys, math, subprocess, tempfile, os
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
import imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
D=Path(__file__).resolve().parent
sys.path.append(str(D.parents[2]/'xmfilm/deps'))
R=24000; T=128.5
cfg=json.loads((D/'配音配置.json').read_text('utf8'))
def han(s): return re.sub(r'[^\u4e00-\u9fff]','',s)

starts=[c[1] for c in cfg]
ends=starts[1:]+[125.25]
clips=[]; seq=[]; report=[]
for c,slot_end in zip(cfg,ends):
    i,a,t,s,r,pc,v,name=c
    marks=json.loads((D/'分句'/Path(name).with_suffix('.json')).read_text('utf8'))
    hm=han(''.join(w for w,_,_ in marks)); hs=han(s)
    assert hm==hs, (i,hm,hs)
    x,sr=sf.read(D/'分句'/name); assert sr==R
    act=np.where(abs(x)>.0024)[0]
    begin=max(0,act[0]-int(.056*R))
    x=x[begin:act[-1]+int(.063*R)]
    x=sosfilt(butter(2,[78,10300],fs=R,btype='bandpass',output='sos'),x)
    x=.74*np.tanh(x*.113/(np.sqrt(np.mean(x*x))*.74))
    x[:300]*=np.linspace(0,1,300); x[-650:]*=np.linspace(1,0,650)
    dur=len(x)/R
    end=a+dur
    over=end-slot_end
    if over>0.10:  # 轻微变速压回槽内
        tempo=dur/(slot_end-a-0.12)
        tmp=Path(tempfile.mkdtemp())/'c.wav'
        sf.write(tmp,x,R,subtype='PCM_24')
        out=tmp.with_name('c2.wav')
        subprocess.run([ff,'-y','-loglevel','error','-i',str(tmp),'-filter:a',f'atempo={tempo:.3f}',str(out)],check=True)
        x,sr=sf.read(out); dur=len(x)/R; end=a+dur; over=end-slot_end
    report.append((i,round(a,2),round(end,2),round(slot_end,2),round(dur,2),round(over,2),s))
    clips.append((a,x)); seq.append([a,end])

for row in report:
    flag='OVER' if row[5]>0.10 else ''
    print(f"{row[0]:2d} {row[1]:7.2f}-{row[2]:7.2f} slotEnd={row[3]:7.2f} dur={row[4]:5.2f} over={row[5]:+5.2f} {flag}  {row[6]}")

track=np.zeros(math.ceil(T*R),'f')
for st,x in clips:
    p=round(st*R); track[p:p+len(x)]=x
sf.write(D/'旁白.wav',track,R,subtype='PCM_24')
(D/'时轴.json').write_text(json.dumps([T,seq,[[a,b,t] for _,a,b,t,*_ in cfg]],ensure_ascii=False),'utf8')
print('written 旁白.wav', len(track)/R)

# -*- coding: utf-8 -*-
"""第五集 v01 配音对齐：按时间表槽位落位，裁切静音、音色处理、溢出变速，输出旁白.wav。"""
import re, json, sys, math, subprocess, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
import imageio_ffmpeg

ff = imageio_ffmpeg.get_ffmpeg_exe()
D = Path(__file__).resolve().parent
sys.path.append(r'D:\wxl\视频分析\xmfilm\deps')
R = 24000
T = 324.00  # 视频总时长，片尾题字无口播

cfg = json.loads((D / '配音配置.json').read_text('utf8'))

def han(s):
    return re.sub(r'[^\u4e00-\u9fff]', '', s)

clips = []
seq = []
report = []
for c in cfg:
    i, a, b, text, spoken, rate, pitch, voice, name = c
    marks = json.loads((D / '分句' / Path(name).with_suffix('.json')).read_text('utf8'))
    hm = han(''.join(w for w, _, _ in marks))
    hs = han(spoken)
    assert hm == hs, (i, hm, hs)
    x, sr = sf.read(D / '分句' / name)
    assert sr == R
    act = np.where(abs(x) > .0024)[0]
    begin = max(0, act[0] - int(.056 * R))
    x = x[begin:act[-1] + int(.063 * R)]
    x = sosfilt(butter(2, [78, 10300], fs=R, btype='bandpass', output='sos'), x)
    x = .74 * np.tanh(x * .113 / (np.sqrt(np.mean(x * x)) * .74))
    x[:300] *= np.linspace(0, 1, 300)
    x[-650:] *= np.linspace(1, 0, 650)
    dur = len(x) / R
    end = a + dur
    over = end - b
    if over > 0.10:  # 残余溢出用 atempo 轻微压回槽内
        tempo = dur / (b - a - 0.12)
        tmp = Path(tempfile.mkdtemp()) / 'c.wav'
        sf.write(tmp, x, R, subtype='PCM_24')
        out = tmp.with_name('c2.wav')
        subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(tmp),
                        '-filter:a', f'atempo={tempo:.3f}', str(out)], check=True)
        x, sr = sf.read(out)
        dur = len(x) / R
        end = a + dur
        over = end - b
    n = len(hs)
    cps = n / dur if dur > 0 else 0
    report.append((i, round(a, 2), round(end, 2), round(b, 2), round(dur, 2),
                   round(over, 2), round(cps, 2), spoken))
    clips.append((a, x))
    seq.append([a, end])

for row in report:
    flag = 'OVER' if row[5] > 0.10 else ''
    print(f"{row[0]:2d} {row[1]:7.2f}-{row[2]:7.2f} slotEnd={row[3]:7.2f} dur={row[4]:5.2f} "
          f"cps={row[6]:4.2f} over={row[5]:+5.2f} {flag}  {row[7][:26]}")

cps_all = [r[6] for r in report]
print('cps min/median/max:', round(min(cps_all), 2), round(float(np.median(cps_all)), 2), round(max(cps_all), 2))

track = np.zeros(math.ceil(T * R), 'f')
for st, x in clips:
    p = round(st * R)
    track[p:p + len(x)] = x
sf.write(D / '旁白.wav', track, R, subtype='PCM_24')
(D / '时轴.json').write_text(
    json.dumps([T, seq, [[a, b, text] for _, a, b, text, *_ in cfg]], ensure_ascii=False), 'utf8')
print('written 旁白.wav', len(track) / R)

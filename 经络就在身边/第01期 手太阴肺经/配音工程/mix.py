# -*- coding: utf-8 -*-
"""按 segments.json 把 17 段配音贴进 358.5s 时间轴，输出整轨配音 WAV。"""
import json, os, subprocess, wave
import numpy as np
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.abspath(__file__))
SR = 48000
TOTAL = 358.50
GAP = 0.02          # 每段目标留 2% 呼吸
proc_dir = os.path.join(ROOT, 'clips_proc')
os.makedirs(proc_dir, exist_ok=True)

segs = json.load(open(os.path.join(ROOT, 'segments.json'), encoding='utf-8'))


def read_wav(path):
    w = wave.open(path, 'rb')
    n, ch, sw, sr = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
    raw = w.readframes(n)
    w.close()
    assert sw == 2, sw
    a = np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    if sr != SR:
        tmp = path + '.48k.wav'
        subprocess.run([FF, '-y', '-loglevel', 'error', '-i', path, '-ar', str(SR), '-ac', '1', tmp], check=True)
        return read_wav(tmp)
    return a


def trim_silence(a, lead=0.06, tail=0.12, thr_db=-45.0):
    thr = 10 ** (thr_db / 20.0)
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s, e = idx[0], idx[-1] + 1
    s = max(0, s - int(lead * SR))
    e = min(len(a), e + int(tail * SR))
    return a[s:e]


report = []
track = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)

for s in segs:
    i = s['seg']
    src = os.path.join(ROOT, 'clips', 'seg%02d.wav' % i)
    a = trim_silence(read_wav(src))
    dur = len(a) / SR
    target = min(dur, s['dur'] * (1 - GAP))
    tempo = dur / target if dur > target else 1.0
    out = os.path.join(proc_dir, 'seg%02d.wav' % i)
    if tempo > 1.001:
        subprocess.run([FF, '-y', '-loglevel', 'error', '-i', src,
                        '-filter:a', 'atempo=%.4f' % tempo, '-ar', str(SR), '-ac', '1',
                        out], check=True)
        a = trim_silence(read_wav(out))
    else:
        a = a
    # 统一响度：段内 RMS 对齐 0.10，再限峰
    rms = float(np.sqrt(np.mean(a ** 2)))
    if rms > 1e-6:
        a = a * (0.10 / rms)
    pk = float(np.max(np.abs(a)))
    if pk > 0.89:
        a = a * (0.89 / pk)
    start = int(round(s['start'] * SR))
    end = start + len(a)
    track[start:end] += a
    report.append((i, s['start'], s['dur'], dur, tempo, len(a) / SR, rms, pk))

track = track[:int(TOTAL * SR)]
# 首尾淡入淡出
f = int(0.08 * SR)
track[:f] *= np.linspace(0, 1, f)
track[-f:] *= np.linspace(1, 0, f)
pk = float(np.max(np.abs(track)))
if pk > 0.95:
    track *= 0.95 / pk

outwav = os.path.join(ROOT, '旁白配音_第01期.wav')
with wave.open(outwav, 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((track * 32767).clip(-32768, 32767).astype('<i2').tobytes())

print('seg  start   slot   raw    tempo  final  rms    peak')
for r in report:
    print('%02d  %6.2f %6.2f %6.2f  %.3f  %6.2f %.3f  %.3f' % r)
print('total %.2fs -> %s' % (len(track) / SR, outwav))

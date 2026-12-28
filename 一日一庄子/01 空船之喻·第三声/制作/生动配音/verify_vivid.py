# -*- coding: utf-8 -*-
from pathlib import Path
import json
import subprocess
import sys

import cv2
import imageio_ffmpeg
import soundfile as sf

OUT = Path(__file__).resolve().parent
MAKE = OUT.parent
EP = MAKE.parent
T, seq_new, subs = json.loads((OUT / '新字幕时轴.json').read_text('utf-8'))
ff = imageio_ffmpeg.get_ffmpeg_exe()

results = [f'时长 {T:.3f}s，字幕 {len(subs)} 条，新时间轴 {len(seq_new)} 段']
for name in ['成片/01 空船之喻·生动配音.mp4', '手机试看·生动配音.mp4']:
    path = EP / name
    cap = cv2.VideoCapture(str(path))
    frames = round(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    ok, frame = cap.read()
    cap.release()
    res = subprocess.run([ff, '-hide_banner', '-i', str(path), '-f', 'null', '-'], capture_output=True, check=False)
    log = res.stderr.decode('utf8', 'replace')
    audio = 'Audio:' in log
    results.append(f'{path.name}: {path.stat().st_size} bytes, {w}x{h}, {frames} frames, {fps:.2f}fps, audio={audio}, sample_read={ok and frame is not None}')

mix = OUT / '混音_vivid.wav'
voice = OUT / '人声_vivid.wav'
for p in (mix, voice):
    data, sr = sf.read(p)
    results.append(f'{p.name}: {len(data) / sr:.3f}s, {sr}Hz, {data.shape if data.ndim > 1 else "mono"}, peak={abs(data).max():.4f}')

subprocess.run([ff, '-hide_banner', '-i', str(EP / '成片' / '01 空船之喻·生动配音.mp4'), '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, check=False)
print('\n'.join(results))

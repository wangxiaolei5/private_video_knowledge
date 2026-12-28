# -*- coding: utf-8 -*-
"""沿用原动画素材和场景节奏，仅用新旁白对应的字幕节奏重绘成片。"""
from pathlib import Path
import json
import math
import os
import subprocess
import sys
import time

import imageio_ffmpeg

OUT = Path(__file__).resolve().parent
MAKE = OUT.parent
EP = MAKE.parent
DEP = MAKE.parents[2] / 'xmfilm' / 'deps'
if not DEP.exists():
    DEP = Path(r'D:\wxl\视频分析\xmfilm\deps')

sys.path.insert(0, str(MAKE))
sys.path.insert(0, str(DEP))
os.chdir(MAKE)

import film  # noqa: E402

T, _, new_subs = json.loads((OUT / '新字幕时轴.json').read_text('utf-8'))
film.subs = new_subs

ff = imageio_ffmpeg.get_ffmpeg_exe()
mixed = OUT / '混音_vivid.wav'
final = EP / '成片' / '01 空船之喻·生动配音.mp4'
preview = EP / '手机试看·生动配音.mp4'
tmp = OUT / '渲染临时.mp4'

cmd = [
    ff, '-y', '-loglevel', 'error',
    '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-framerate', '24',
    '-i', 'pipe:0', '-i', str(mixed),
    '-map', '0:v:0', '-map', '1:a:0',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
    '-c:v', 'libx264', '-threads', '3', '-crf', '17', '-preset', 'veryfast',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-g', '48',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest',
    '-metadata', 'title=一日一庄子 · 空船之喻（第三声·生动配音版）',
    str(tmp),
]

p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
fps = 24
frames = math.ceil(T * fps)
t0 = time.time()
for n in range(frames):
    im = film.render(n / fps)
    p.stdin.write(im.data)
    if n % 240 == 0:
        print(f'frame {n}/{frames}', flush=True)

p.stdin.close()
if p.wait():
    raise SystemExit('video render failed')

subprocess.run([
    ff, '-y', '-loglevel', 'error', '-i', str(tmp),
    '-c:v', 'copy', '-c:a', 'copy', str(final),
], check=True)

subprocess.run([
    ff, '-y', '-loglevel', 'error', '-i', str(final),
    '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23',
    '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-movflags', '+faststart',
    str(preview),
], check=True)

print('final', final.stat().st_size, 'preview', preview.stat().st_size, 'elapsed', round(time.time() - t0, 1), flush=True)

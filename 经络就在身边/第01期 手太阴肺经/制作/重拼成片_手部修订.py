# 用重渲后的场11 重拼成片，并挂回旁白，出「手部修订预览」版
import os, subprocess as sp
from pathlib import Path
import imageio_ffmpeg as ff

d = Path(r'D:\wxl\视频分析\经络就在身边\第01期 手太阴肺经')
work = d / '制作'
F = ff.get_ffmpeg_exe()
def run(args):
    return sp.run([F, '-nostdin', '-hide_banner', *args], capture_output=True, encoding='utf8', errors='replace', check=True).stderr

os.chdir(work)
(work / '片段.txt').write_text(''.join(f"file '场{n:02}.mp4'\n" for n in range(1, 13)), 'utf8')
silent = work / '_无声_手部修订.mp4'
run(['-y', '-f', 'concat', '-safe', '0', '-i', '片段.txt', '-map', '0:v', '-c:v', 'copy', '-an',
     '-movflags', '+faststart', str(silent)])
print('silent', silent.stat().st_size, flush=True)

wav = d / '配音工程' / '旁白配音_第01期.wav'
out = d / '01 手太阴肺经·配音成片·手部修订预览.mp4'
run(['-y', '-i', str(silent), '-i', str(wav), '-map', '0:v', '-map', '1:a',
     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
     '-shortest', '-movflags', '+faststart', str(out)])
print('out', out.stat().st_size, flush=True)

r = run(['-xerror', '-nostats', '-i', str(out), '-map', '0', '-f', 'null', '-'])
print(r[-700:], flush=True)
(work / '验片_手部修订.txt').write_text(r, 'utf8')

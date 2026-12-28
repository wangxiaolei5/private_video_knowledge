# -*- coding: utf-8 -*-
"""压一版抖音上传用的副本（源为手部修订预览版）：1080x1920 保持，H.264 两遍，总码率压在 64MiB 以内。"""
import subprocess, os, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = r'D:\wxl\视频分析\经络就在身边\第01期 手太阴肺经'
src = os.path.join(ROOT, '01 手太阴肺经·配音成片·手部修订预览.mp4')
out = os.path.join(ROOT, '01 手太阴肺经·配音成片·抖音版.mp4')
log = os.path.join(ROOT, '配音工程', 'x264pass_v2.log')

common = ['-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-level', '4.0',
          '-pix_fmt', 'yuv420p', '-b:v', '1250k', '-maxrate', '1600k', '-bufsize', '3200k',
          '-x264-params', 'keyint=48:min-keyint=24:scenecut=40', '-r', '24']

p1 = [FF, '-y', '-hide_banner', '-loglevel', 'error', '-i', src,
      '-an', *common, '-pass', '1', '-passlogfile', log, '-f', 'mp4', 'NUL']
p2 = [FF, '-y', '-hide_banner', '-loglevel', 'error', '-i', src,
      *common, '-pass', '2', '-passlogfile', log,
      '-c:a', 'aac', '-b:a', '128k', '-ac', '1', '-ar', '48000',
      '-movflags', '+faststart', out]
subprocess.run(p1, check=True)
subprocess.run(p2, check=True)

mb = os.path.getsize(out) / 1048576
print('输出 %.2f MiB  限额 64.00 MiB' % mb)
r = subprocess.run([FF, '-hide_banner', '-i', out], capture_output=True, text=True).stderr
for line in r.splitlines():
    if 'Duration' in line or 'Stream #' in line:
        print(line.strip())

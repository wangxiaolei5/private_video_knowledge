# -*- coding: utf-8 -*-
from pathlib import Path
import subprocess
import imageio_ffmpeg

OUT = Path(__file__).resolve().parent
EP = OUT.parent.parent
src = EP / '成片' / '01 空船之喻·生动配音.mp4'
dst = OUT / '抖音上传版.mp4'
ff = imageio_ffmpeg.get_ffmpeg_exe()

subprocess.run([
    ff, '-y', '-loglevel', 'error',
    '-i', str(src),
    '-vf', 'scale=720:1280',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '128k', '-ar', '48000',
    '-movflags', '+faststart', '-shortest',
    str(dst),
], check=True)

print(dst, dst.stat().st_size)

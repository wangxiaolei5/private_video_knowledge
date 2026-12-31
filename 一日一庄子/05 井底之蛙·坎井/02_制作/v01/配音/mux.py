# -*- coding: utf-8 -*-
"""第五集 v01 混流：旁白.wav 混入两套成片（中式人物版 / 古风动画）的字幕版与净版，并出手机试看副本。"""
import subprocess, sys, imageio_ffmpeg
from pathlib import Path

ff = imageio_ffmpeg.get_ffmpeg_exe()
D = Path(__file__).resolve().parent
out = D.parents[2] / '03_成片'
voice = D / '旁白.wav'
AF = 'loudnorm=I=-15:TP=-2:LRA=9'

def run(args):
    subprocess.run([ff, '-y', '-loglevel', 'error', '-xerror', *args], check=True)

variants = ['中式人物版', '古风动画']
for v in variants:
    subs = out / f'05 井底之蛙_{v}·字幕版.mp4'
    clean = out / f'05 井底之蛙_{v}·无字净版.mp4'
    hd_sub = out / f'05 井底之蛙_{v}·字幕版·配音.mp4'
    hd_clean = out / f'05 井底之蛙_{v}·无字净版·配音.mp4'
    mobile = out / f'05 井底之蛙_{v}·手机试看·配音.mp4'

    # 高清字幕版
    run(['-i', str(subs), '-i', str(voice), '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-af', AF, '-ac', '2', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k',
         '-movflags', '+faststart', '-metadata', 'title=一日一庄子 · 井底之蛙', '-shortest', str(hd_sub)])
    print(f'{v} HD subtitle dubbed', flush=True)

    # 高清净版
    run(['-i', str(clean), '-i', str(voice), '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-af', AF, '-ac', '2', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k',
         '-movflags', '+faststart', '-metadata', 'title=一日一庄子 · 井底之蛙', '-shortest', str(hd_clean)])
    print(f'{v} HD clean dubbed', flush=True)

    # 手机试看 540x960
    run(['-i', str(hd_sub), '-vf', 'scale=540:960:flags=lanczos', '-c:v', 'libx264', '-threads', '6',
         '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '112k', '-ar', '48000',
         '-movflags', '+faststart', str(mobile)])
    print(f'{v} mobile dubbed', flush=True)

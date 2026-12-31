# -*- coding: utf-8 -*-
"""第02期 手阳明大肠经 · 按 55 句 SRT 逐句配音并落位到 230s 时间轴。

引擎：Kokoro 中文离线 TTS（sid=100），与本系列第 01 期一致。
策略：先按 speed=1.0 生成，超出槽位就按比例提速重生成（上限 1.42），
残余用 ffmpeg atempo 压最后一档；缓存按 (文本, speed) 存盘，重跑跳过。
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
import soundfile as sf

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经")
SRT = BASE / "配音交接" / "配音稿·逐句定时.srt"
WORK = BASE / "配音工程"
CLIPS = WORK / "clips"
CLIPS.mkdir(parents=True, exist_ok=True)
SR = 48000
TOTAL = 230.0
SID = 100
MAX_SPEED = 1.34
BREATH = 0.06

FF = r"C:\Users\yy\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"

# ---- 模型
ROOT = Path(r"D:\wxl\视频分析\AI配音\Kokoro中文").resolve()
os.chdir(ROOT / "kokoro-multi-lang-v1_1")
for p in [Path("C:/Program Files/Blender Foundation/Blender 5.3/blender.crt"), ROOT / "lib/bin"]:
    if p.exists():
        os.add_dll_directory(str(p))
sys.path.insert(0, str(ROOT / "lib"))
import sherpa_onnx as so  # noqa: E402

cfg = so.OfflineTtsConfig(
    model=so.OfflineTtsModelConfig(
        kokoro=so.OfflineTtsKokoroModelConfig(
            "model.onnx", "voices.bin", "tokens.txt", "lexicon-zh.txt", "espeak-ng-data", lang="zh"
        ),
        num_threads=4, debug=False,
    )
)
model = so.OfflineTts(cfg)


def t(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def parse_srt():
    raw = SRT.read_text("utf-8-sig")
    out = []
    for b in [x.strip() for x in raw.strip().split("\n\n") if x.strip()]:
        lines = b.splitlines()
        i = int(re.match(r"(\d+)", lines[0]).group(1))
        st, en = lines[1].split(" --> ")
        out.append({"i": i, "start": round(t(st), 3), "end": round(t(en), 3),
                    "text": " ".join(lines[2:]).strip()})
    return out


def clean(s):
    s = s.replace('"', "").replace("“", "").replace("”", "")
    s = s.replace("肩髃", "肩俞")          # 保读音 jiān yú，字幕仍写肩髃
    # 保留句内逗号，气口留在；顿号、分号、破折号本来就短，换空格
    for ch in ("、", "；", "——", "—", ";", "…"):
        s = s.replace(ch, " ")
    s = " ".join(s.split())
    return s.strip()


def gen(text, speed):
    a = model.generate(text, sid=SID, speed=speed)
    y = np.array(a.samples, dtype=np.float32)
    ix = np.flatnonzero(np.abs(y) > 0.006)
    if len(ix):
        y = y[max(0, ix[0] - 1100): ix[-1] + 2200]
    return y, a.sample_rate


def cache_path(text, speed):
    h = hashlib.md5(f"{text}|{speed:.3f}".encode("utf-8")).hexdigest()[:10]
    return CLIPS / f"t{h}.wav"


def get(text, speed):
    p = cache_path(text, speed)
    if p.exists():
        y, sr = sf.read(str(p), dtype="float32")
        return y, sr
    y, sr = gen(text, speed)
    sf.write(str(p), y, sr, subtype="PCM_16")
    return y, sr


def to48(y, sr):
    if sr == SR:
        return y
    from scipy.signal import resample_poly
    g = np.gcd(SR, sr)
    return resample_poly(y, SR // g, sr // g).astype(np.float32)


def fade(y, ms=18):
    n = int(SR * ms / 1000)
    if len(y) < 2 * n:
        return y
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    return y


def atempo(src_wav, tempo, dst_wav):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(src_wav),
                    "-filter:a", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", str(dst_wav)],
                   check=True)
    y, _ = sf.read(str(dst_wav), dtype="float32")
    return y


cues = parse_srt()
track = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)
report = []

for c in cues:
    text = clean(c["text"])
    slot = c["end"] - c["start"] - BREATH
    speed = 1.0
    y, sr = get(text, speed)
    y48 = to48(y, sr)
    dur = len(y48) / SR
    tries = 0
    while dur > slot and speed < MAX_SPEED and tries < 4:
        speed = min(MAX_SPEED, round(speed * (dur / slot) * 1.02, 3))
        y, sr = get(text, speed)
        y48 = to48(y, sr)
        dur = len(y48) / SR
        tries += 1
    tempo = 1.0
    if dur > slot:
        tempo = min(1.12, dur / slot)
        src = cache_path(text, speed)
        dst = CLIPS / f"a{c['i']:02d}.wav"
        y48 = atempo(src, tempo, dst)
        dur = len(y48) / SR
    # 响度
    rms = float(np.sqrt(np.mean(y48 ** 2))) if len(y48) else 0
    if rms > 1e-6:
        y48 = y48 * (0.09 / rms)
    pk = float(np.max(np.abs(y48))) if len(y48) else 0
    if pk > 0.86:
        y48 = y48 * (0.86 / pk)
    y48 = fade(y48)
    st = int(round((c["start"] + 0.05) * SR))
    en = st + len(y48)
    if en > len(track):
        track = np.concatenate([track, np.zeros(en - len(track) + SR, dtype=np.float32)])
    track[st:en] += y48
    report.append((c["i"], c["start"], slot, dur, speed, tempo, rms))

track = track[: int(TOTAL * SR)]
pk = float(np.max(np.abs(track)))
if pk > 0.95:
    track *= 0.95 / pk

outwav = WORK / "旁白配音_第02期.wav"
sf.write(str(outwav), track, SR, subtype="PCM_24")

print("句 起  槽   实长  speed tempo rms")
for r in report:
    flag = "  超" if r[3] > r[2] + 0.005 else ""
    print("%02d %6.2f %5.2f %5.2f %5.3f %5.2f %.3f%s" % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], flag))
print("总长 %.2fs -> %s" % (len(track) / SR, outwav))
(WORK / "dub_report.json").write_text(
    json.dumps([{"i": r[0], "start": r[1], "slot": r[2], "dur": r[3],
                 "speed": r[4], "tempo": r[5]} for r in report], ensure_ascii=False, indent=1),
    "utf-8")


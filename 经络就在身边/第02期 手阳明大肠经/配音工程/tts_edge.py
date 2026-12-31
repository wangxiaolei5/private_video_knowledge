# -*- coding: utf-8 -*-
"""第02期 · edge-tts（晓晓）自然断句配音，落到 257.58s 慢放时间轴。

为什么换引擎：Kokoro 中文的标点停顿是机械的、字与字之间几乎无连读，听感"一词一顿"；
edge-tts 走的是同一套中文韵律模型，连读、语气、停顿轻重都是自然的，标点原样送入即可。

落位策略：句子按原标点整句生成（rate 0%），超槽只用 atempo 线性压缩（上限 1.26），
不改标点、不插空格，避免把停顿切碎。句末留 0.12–0.22s 呼吸。
"""
import asyncio
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经")
SRT = BASE / "配音交接" / "配音稿·逐句定时.srt"
WORK = BASE / "配音工程"
CLIPS = WORK / "clips_edge"
CLIPS.mkdir(parents=True, exist_ok=True)
SR = 48000
SCALE = 1.12
TOTAL = 257.58
VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+0%"
MAX_TEMPO = 1.26
BREATH = 0.14

FF = r"C:\Users\yy\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"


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
        out.append({"i": i, "start": round(t(st) * SCALE, 3), "end": round(t(en) * SCALE, 3),
                    "text": " ".join(lines[2:]).strip()})
    return out


def tts_text(s):
    # 只处理读音：肩髃 -> 肩俞；其余标点、逗号、顿号全部原样保留，交给引擎自然断
    return s.replace("肩髃", "肩俞")


def key(text, rate):
    return hashlib.md5(f"{VOICE}|{rate}|{text}".encode("utf-8")).hexdigest()[:10]


async def synth(text, mp3, tries=4):
    import edge_tts
    for k in range(tries):
        try:
            await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(mp3))
            if mp3.exists() and mp3.stat().st_size > 2000:
                return True
        except Exception as e:  # noqa: BLE001
            print("  重试", k + 1, type(e).__name__)
        await asyncio.sleep(1.2 + k * 1.5)
    return False


def mp3_to_wav(mp3, wav):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(mp3),
                    "-ar", str(SR), "-ac", "1", str(wav)], check=True)
    y, _ = sf.read(str(wav), dtype="float32")
    ix = np.flatnonzero(np.abs(y) > 0.006)
    if len(ix):
        y = y[max(0, ix[0] - 1200): ix[-1] + 2400]
    return y


def atempo(src_wav, tempo, dst_wav):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(src_wav),
                    "-filter:a", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", str(dst_wav)],
                   check=True)
    y, _ = sf.read(str(dst_wav), dtype="float32")
    return y


def fade(y, ms=18):
    n = int(SR * ms / 1000)
    if len(y) < 2 * n:
        return y
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    return y


cues = parse_srt()


async def build_clips():
    for c in cues:
        txt = tts_text(c["text"])
        mp3 = CLIPS / f"{key(txt, RATE)}.mp3"
        wav = CLIPS / f"{key(txt, RATE)}.wav"
        if wav.exists():
            continue
        ok = await synth(txt, mp3)
        if not ok:
            print("失败", c["i"], txt)
        else:
            mp3_to_wav(mp3, wav)
        await asyncio.sleep(0.45)


asyncio.run(build_clips())

track = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)
report = []
for c in cues:
    txt = tts_text(c["text"])
    wav = CLIPS / f"{key(txt, RATE)}.wav"
    if not wav.exists():
        report.append((c["i"], c["start"], 0, 0, 0.0, 0.0))
        continue
    y = mp3_to_wav(CLIPS / f"{key(txt, RATE)}.mp3", wav) if False else sf.read(str(wav), dtype="float32")[0]
    y = y.astype(np.float32)
    slot = c["end"] - c["start"] - BREATH
    dur = len(y) / SR
    tempo = 1.0
    if dur > slot:
        tempo = min(MAX_TEMPO, dur / slot)
        if tempo > 1.001:
            dst = CLIPS / f"a{c['i']:02d}.wav"
            y = atempo(wav, tempo, dst)
            dur = len(y) / SR
    rms = float(np.sqrt(np.mean(y ** 2))) if len(y) else 0
    if rms > 1e-6:
        y = y * (0.09 / rms)
    pk = float(np.max(np.abs(y))) if len(y) else 0
    if pk > 0.86:
        y = y * (0.86 / pk)
    y = fade(y)
    st = int(round((c["start"] + 0.03) * SR))
    en = st + len(y)
    if en > len(track):
        track = np.concatenate([track, np.zeros(en - len(track) + SR, dtype=np.float32)])
    track[st:en] += y
    report.append((c["i"], c["start"], slot, dur, tempo, dur))

track = track[: int(TOTAL * SR)]
pk = float(np.max(np.abs(track)))
if pk > 0.95:
    track *= 0.95 / pk

outwav = WORK / "旁白配音_第02期_edge.wav"
sf.write(str(outwav), track, SR, subtype="PCM_24")

tp = [r[4] for r in report if r[4]]
print("句 起  槽   实长 tempo")
for r in report:
    print("%02d %6.2f %5.2f %5.2f %5.3f" % (r[0], r[1], r[2], r[3], r[4]))
print("tempo 均值 %.3f  顶格 %d 句  1.0 的 %d 句" % (
    sum(tp) / len(tp), sum(1 for x in tp if x >= MAX_TEMPO - 1e-3), sum(1 for x in tp if x <= 1.001)))
print("总长 %.2fs -> %s" % (len(track) / SR, outwav))
(WORK / "dub_report_edge.json").write_text(
    json.dumps([{"i": r[0], "start": r[1], "slot": r[2], "dur": r[3], "tempo": r[4]} for r in report],
               ensure_ascii=False, indent=1), "utf-8")

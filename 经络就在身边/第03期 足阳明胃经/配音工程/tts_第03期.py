# -*- coding: utf-8 -*-
"""第03期 足阳明胃经 · 按配音交接的逐句定时 SRT 生成配音

步骤：
  python tts_第03期.py gen      # 逐句生成 wav 并报时长/超槽
  python tts_第03期.py align    # 按槽位拼接整轨 旁白_第03期.wav
"""
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经")
JOB = BASE / "配音工程"
SRT = BASE / "配音交接" / "配音稿·逐句定时.srt"
CLIPS = JOB / "clips"
CLIPS.mkdir(parents=True, exist_ok=True)
FFMPEG = Path(r"C:\Users\yy\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe")

VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+0%"
TAIL = 0.15          # 句末至少留的呼吸
MAX_ATEMPO = 1.18    # 变速上限，超过则接受压缩到上限

# 同音替换：只换多音/易错字，字幕仍是原字
FIX = {
    "髀关": "必关",
    "厉兑": "历对",
    "屋翳": "屋义",
    "膺窗": "英窗",
    "犊鼻": "独鼻",
    "巨髎": "巨辽",
    "中脘": "中晚",
    "禀气": "丙气",
}


def parse_srt(p):
    txt = p.read_text(encoding="utf-8-sig")
    out = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        idx = int(lines[0])
        m = re.match(r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)", lines[1])
        s = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
        e = int(m.group(5)) * 3600 + int(m.group(6)) * 60 + int(m.group(7)) + int(m.group(8)) / 1000
        text = "".join(lines[2:]).strip()
        out.append({"i": idx, "start": round(s, 3), "end": round(e, 3), "text": text})
    return out


def clean(t):
    t = t.replace("“", "").replace("”", "").replace("「", "").replace("」", "")
    t = t.replace("《", "").replace("》", "")
    for a, b in FIX.items():
        t = t.replace(a, b)
    return t


def to_wav(mp3, wav):
    subprocess.run([str(FFMPEG), "-y", "-loglevel", "error", "-i", str(mp3),
                    "-ar", "48000", "-ac", "1", str(wav)], check=True)


async def one(sem, item):
    sem_ok = item["text"]
    mp3 = CLIPS / f"{item['i']:02d}.mp3"
    wav = CLIPS / f"{item['i']:02d}.wav"
    if wav.exists() and wav.stat().st_size > 1000:
        return
    import edge_tts
    async with sem:
        for attempt in range(4):
            try:
                c = edge_tts.Communicate(clean(sem_ok), VOICE, rate=RATE)
                await c.save(str(mp3))
                to_wav(mp3, wav)
                return
            except Exception as ex:
                if attempt == 3:
                    raise
                await asyncio.sleep(2 + attempt * 3)


async def gen(items):
    sem = asyncio.Semaphore(3)
    await asyncio.gather(*[one(sem, it) for it in items])
    rows = []
    for it in items:
        d, sr = sf.read(str(CLIPS / f"{it['i']:02d}.wav"))
        dur = len(d) / sr
        slot = it["end"] - it["start"]
        over = dur + TAIL - slot
        rows.append({"i": it["i"], "start": it["start"], "end": it["end"],
                     "slot": round(slot, 3), "dur": round(dur, 3), "over": round(over, 3),
                     "text": it["text"]})
    (JOB / "时长.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'#':>3} {'slot':>6} {'dur':>6} {'over':>6}  text")
    for r in rows:
        flag = " <<" if r["over"] > 0 else ""
        print(f"{r['i']:>3} {r['slot']:>6.2f} {r['dur']:>6.2f} {r['over']:>6.2f}  {r['text'][:26]}{flag}")
    bad = [r for r in rows if r["over"] > 0]
    print(f"\n超槽 {len(bad)} 句；总字速 {sum(len(r['text']) for r in rows)/204:.2f} 字/秒")


def stretch(x, ratio):
    """线性重采样做本地轻微变速（不改变音高的简单拉伸仅用于兜底，此处用 ffmpeg atempo 更稳）"""
    n = int(len(x) / ratio)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


def atempo_file(src, dst, tempo):
    subprocess.run([str(FFMPEG), "-y", "-loglevel", "error", "-i", str(src),
                    "-filter:a", f"atempo={tempo:.4f}", "-ar", "48000", "-ac", "1", str(dst)], check=True)


def align(items):
    rows = json.loads((JOB / "时长.json").read_text(encoding="utf-8"))
    total = 204.0
    sr = 48000
    track = np.zeros(int(total * sr) + sr, dtype=np.float32)
    fixed = JOB / "clips_fix"
    fixed.mkdir(exist_ok=True)
    report = []
    for r in rows:
        slot = r["end"] - r["start"]
        wav = CLIPS / f"{r['i']:02d}.wav"
        d, _ = sf.read(str(wav))
        dur = len(d) / sr
        need = dur + TAIL - slot
        tempo = 1.0
        if need > 0:
            tempo = min(MAX_ATEMPO, dur / max(0.4, slot - TAIL))
            out = fixed / f"{r['i']:02d}.wav"
            atempo_file(wav, out, tempo)
            d, _ = sf.read(str(out))
            dur = len(d) / sr
        # 归一化到 -3dBFS 峰值附近，避免句子响度差
        peak = float(np.max(np.abs(d))) or 1.0
        d = d * min(1.0, 0.85 / peak)
        # 首尾 8ms 淡入淡出
        n = min(int(0.008 * sr), len(d) // 4)
        d[:n] *= np.linspace(0, 1, n)
        d[-n:] *= np.linspace(1, 0, n)
        pos = int(r["start"] * sr)
        end = min(len(track), pos + len(d))
        track[pos:end] += d[:end - pos]
        report.append({"i": r["i"], "start": r["start"], "slot": slot, "final": round(dur, 3),
                       "tempo": round(tempo, 3), "still_over": round(dur + TAIL - slot, 3)})
    track = track[:int(total * sr)]
    sf.write(str(JOB / "旁白_第03期.wav"), track, sr, subtype="PCM_16")
    (JOB / "对齐报告.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    over = [x for x in report if x["still_over"] > 0.02]
    print("句数", len(report), "仍溢出", len(over))
    for x in over:
        print(" 溢出", x)
    print("变速句", [x["i"] for x in report if x["tempo"] > 1.0])
    print("峰值", float(np.max(np.abs(track))), "时长", len(track) / sr)


if __name__ == "__main__":
    items = parse_srt(SRT)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "gen"
    if cmd == "gen":
        asyncio.run(gen(items))
    elif cmd == "align":
        align(items)

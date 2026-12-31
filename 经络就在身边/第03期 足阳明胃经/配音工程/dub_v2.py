# -*- coding: utf-8 -*-
"""第03期 · 统一语速配音（v2）

原则：
  全片一个目标字速，句子内部语速一致；宽度富余的句子说完就停（字幕节奏决定停顿），
  只有字数/槽位实在放不下的个别句才单独提速，且提速幅度逐级试探。
  时间仍严格取「配音稿·逐句定时.srt」，片尾三句用绝对秒。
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
CLIPS = JOB / "clips_v2"
CLIPS.mkdir(parents=True, exist_ok=True)
FF = Path(r"C:\Users\yy\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe")

VOICE = "zh-CN-XiaoxiaoNeural"
TARGET_CPS = 5.00      # 全片目标字速（字/秒）
MAX_CPS = 6.20         # 个别句允许的上限
GAP_NEXT = 0.10        # 句尾到下一句起点之间至少留的空
SR = 48000
EXTEND = 3.0
TAILSLOT = {50: (199.000, 200.300), 51: (200.300, 202.900), 52: (202.900, 206.200)}

FIX = {"髀关": "必关", "厉兑": "历对", "屋翳": "屋义", "膺窗": "英窗",
       "犊鼻": "独鼻", "巨髎": "巨辽", "中脘": "中晚", "禀气": "丙气"}


def parse_srt(p):
    txt = p.read_text(encoding="utf-8-sig")
    out = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        m = re.match(r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)", lines[1])
        s = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
        e = int(m.group(5)) * 3600 + int(m.group(6)) * 60 + int(m.group(7)) + int(m.group(8)) / 1000
        out.append({"i": int(lines[0]), "start": round(s, 3), "end": round(e, 3),
                    "text": "".join(lines[2:]).strip()})
    for it in out:
        if it["i"] in TAILSLOT:
            it["start"], it["end"] = TAILSLOT[it["i"]]
    for k in range(len(out) - 1):
        assert out[k + 1]["start"] > out[k]["start"], "时间乱序"
        assert out[k + 1]["start"] >= out[k]["end"] - 0.01, f"时间重叠 S{out[k]['i']}"
    return out


def clean(t):
    t = t.replace("“", "").replace("”", "").replace("「", "").replace("」", "")
    t = t.replace("《", "").replace("》", "")
    for a, b in FIX.items():
        t = t.replace(a, b)
    return t


def nchar(t):
    return len(re.findall(r"[\u4e00-\u9fff]", t))


def to_wav(mp3, wav):
    subprocess.run([str(FF), "-y", "-loglevel", "error", "-i", str(mp3),
                    "-ar", str(SR), "-ac", "1", str(wav)], check=True)


async def speak(text, rate, tag, sem):
    mp3 = CLIPS / f"{tag}.mp3"
    wav = CLIPS / f"{tag}.wav"
    if wav.exists():
        d, _ = sf.read(str(wav))
        return len(d) / SR
    import edge_tts
    async with sem:
        for k in range(8):
            try:
                c = edge_tts.Communicate(text, VOICE, rate=f"{rate:+d}%")
                await c.save(str(mp3))
                to_wav(mp3, wav)
                d, _ = sf.read(str(wav))
                return len(d) / SR
            except Exception as ex:
                if k == 7:
                    raise
                await asyncio.sleep(8 + 6 * k)


async def run_all(items):
    sem = asyncio.Semaphore(1)
    for k, it in enumerate(items):
        nxt = items[k + 1]["start"] if k + 1 < len(items) else it["end"]
        it["avail"] = round(nxt - it["start"] - GAP_NEXT, 3)
        it["chars"] = nchar(it["text"])

    base_rate = max(0, int(round((TARGET_CPS / 4.12 - 1) * 100)))
    print("基准 rate", base_rate, flush=True)

    state = {}
    for it in items:
        d = await speak(clean(it["text"]), base_rate, f"{it['i']:02d}_r{base_rate}", sem)
        state[it["i"]] = {"rate": base_rate, "dur": round(d, 3), "cps": round(it["chars"] / d, 2)}
        print(f"  base S{it['i']:02d} {d:.2f}s cps={it['chars']/d:.2f}", flush=True)

    # 每句可向后侵占的空余：看下一句自己是否宽裕
    slack = {}
    for k, it in enumerate(items):
        nroom = 0.0
        if k + 1 < len(items):
            nx = items[k + 1]
            nroom = nx["avail"] - state[nx["i"]]["dur"]
        slack[it["i"]] = 0.28 if nroom > 0.45 else 0.05

    for rnd in range(3):
        jobs = []
        for it in items:
            s = state[it["i"]]
            lo = 4.30 if it["avail"] >= it["chars"] / 4.30 else 4.95
            hi = 5.05
            target = 4.65 if it["chars"] <= 9 else 4.85
            if s["cps"] < lo - 0.04 and s["rate"] < 62:
                nr = int(min(62, s["rate"] + round((target / s["cps"] - 1) * 100)))
                if nr > s["rate"]:
                    jobs.append((it, nr, "up"))
            elif s["cps"] > hi + 0.04:
                nr = int(max(0, s["rate"] + round((target / s["cps"] - 1) * 100)))
                if nr < s["rate"] and it["chars"] / target <= it["avail"] + slack[it["i"]]:
                    jobs.append((it, nr, "down"))
        if not jobs:
            break
        print(f"第{rnd + 1}轮调整 {len(jobs)} 句", flush=True)
        for it, nr, dirn in jobs:
            d = await speak(clean(it["text"]), nr, f"{it['i']:02d}_r{nr}", sem)
            s = state[it["i"]]
            ok = d <= it["avail"] + slack[it["i"]] + 0.02
            print(f"  S{it['i']:02d} r{nr} {d:.2f}s cps={it['chars']/d:.2f} {dirn} {'√' if ok else '×'}", flush=True)
            if ok:
                s.update(rate=nr, dur=round(d, 3), cps=round(it["chars"] / d, 2))

    plan = []
    for it in items:
        s = state[it["i"]]
        plan.append({"i": it["i"], "start": it["start"], "end": it["end"], "text": it["text"],
                     "chars": it["chars"], "rate": s["rate"], "dur": s["dur"],
                     "cps": s["cps"], "avail": it["avail"], "slack": slack[it["i"]],
                     "ok": s["dur"] <= it["avail"] + slack[it["i"]] + 0.02})
    (JOB / "统一语速计划.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'#':>3} {'start':>7} {'字':>4} {'dur':>6} {'avail':>6} {'字/秒':>5} {'rate':>4}")
    for p in plan:
        print(f"{p['i']:>3} {p['start']:>7.2f} {p['chars']:>4} {p['dur']:>6.2f} {p['avail']:>6.2f} "
              f"{p['cps']:>5.2f} {p['rate']:>4}{'' if p['ok'] else ' <<超出'}")
    cps = [p["cps"] for p in plan]
    print("字速 最小/中位/最大", min(cps), round(float(np.median(cps)), 2), max(cps))
    first = [p["cps"] for p in plan if p["start"] < 60]
    print("前60秒字速 最小/中位/最大", min(first), round(float(np.median(first)), 2), max(first))


def align2():
    plan = json.loads((JOB / "统一语速计划.json").read_text(encoding="utf-8"))
    total = 204.0 + EXTEND
    track = np.zeros(int(total * SR) + SR // 2, dtype=np.float32)
    rep = []
    hard = []

    def trim(d):
        amp = np.abs(d)
        thr = max(0.006, float(amp.max()) * 0.02)
        idx = np.where(amp > thr)[0]
        if len(idx) > 10:
            a = max(0, idx[0] - int(0.02 * SR))
            b = min(len(d), idx[-1] + int(0.06 * SR))
            return d[a:b]
        return d

    for k, p in enumerate(plan):
        src = CLIPS / f"{p['i']:02d}_r{p['rate']}.wav"
        d, _ = sf.read(str(src))
        d = trim(d)
        dur = len(d) / SR
        # 硬上限：不越过下一句起点，也尽量不越过 avail+slack
        nxt = plan[k + 1]["start"] if k + 1 < len(plan) else p["end"]
        limit = min(nxt - 0.02, p["start"] + p["avail"] + p["slack"]) - p["start"]
        tempo = 1.0
        if dur > limit + 0.01:
            tempo = dur / max(0.35, limit - 0.02)
            if tempo > 1.20:
                hard.append((p["i"], round(tempo, 3)))
            tempo = min(tempo, 1.35)
            out = CLIPS / f"{p['i']:02d}_fix.wav"
            subprocess.run([str(FF), "-y", "-loglevel", "error", "-i", str(src),
                            "-filter:a", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", str(out)], check=True)
            d2, _ = sf.read(str(out))
            d = trim(d2)
            dur = len(d) / SR
        peak = float(np.max(np.abs(d))) or 1.0
        d = d * min(1.0, 0.82 / peak)
        n = min(int(0.008 * SR), len(d) // 4)
        d[:n] *= np.linspace(0, 1, n)
        d[-n:] *= np.linspace(1, 0, n)
        pos = int(p["start"] * SR)
        end = min(len(track), pos + len(d))
        track[pos:end] += d[:end - pos]
        rep.append({"i": p["i"], "start": p["start"], "dur": round(dur, 3),
                    "cps": round(p["chars"] / dur, 2), "tempo": round(tempo, 3)})
    track = track[:int(total * SR)]
    pk = float(np.max(np.abs(track))) or 1.0
    track = track * (0.70 / pk)
    sf.write(str(JOB / "旁白_第03期_v2.wav"), track, SR, subtype="PCM_16")
    (JOB / "对齐报告_v2.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    cps = [r["cps"] for r in rep]
    print("时长", round(len(track) / SR, 2))
    print("字速 最小/中位/最大", min(cps), round(float(np.median(cps)), 2), max(cps))
    first = [r["cps"] for r in rep if r["start"] < 60]
    print("前60秒 最小/中位/最大", min(first), round(float(np.median(first)), 2), max(first))
    print("变速句", [(r["i"], r["tempo"]) for r in rep if r["tempo"] > 1.0])
    print("超1.20硬压", hard)
    bad = 0
    for k in range(len(rep) - 1):
        e = rep[k]["start"] + rep[k]["dur"]
        if e > rep[k + 1]["start"] + 0.005:
            print(f"  重叠 S{rep[k]['i']:02d} 末 {e:.3f} > S{rep[k+1]['i']:02d} 起 {rep[k+1]['start']:.3f}")
            bad += 1
    print("重叠对数", bad)


def mux2():
    vid = JOB / "底片_延长.mp4"
    aud = JOB / "旁白_第03期_v2.wav"
    out = BASE / "第03期 足阳明胃经·从眼睛下面，走到第二个脚趾·配音成片v2.mp4"
    subprocess.run([str(FF), "-y", "-hide_banner", "-loglevel", "error",
                    "-i", str(vid), "-i", str(aud),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-2:LRA=8",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                    "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print("成片", out.name, round(out.stat().st_size / 1048576, 2), "MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    items = parse_srt(SRT)
    if cmd in ("gen", "all"):
        asyncio.run(run_all(items))
    if cmd in ("align", "all"):
        align2()
    if cmd in ("mux", "all"):
        mux2()

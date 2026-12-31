# -*- coding: utf-8 -*-
"""第03期附片 · 统一语速配音（14 句 / 90 秒）

原则沿用正片 dub_v2：
  全片一个目标字速，句子内部匀速；宽度富余的句子说完就停，只有放不下的句子才单独提速。
  句式硬边界取 min(本句末, 下一句起点)——20–22、30–32 两处 2 秒静场不许被侵占。
  不配乐。
"""
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\附片 胃胀反酸那几天")
JOB = BASE / "配音工程"
SRT = BASE / "配音交接" / "配音稿·14句定时.srt"
VID = BASE / "附｜胃胀反酸那几天，手上能做的几件小事·无声字幕版.mp4"
OUT = BASE / "附｜胃胀反酸那几天，手上能做的几件小事·配音成片.mp4"
CLIPS = JOB / "clips"
CLIPS.mkdir(parents=True, exist_ok=True)
FF = Path(r"C:\Users\yy\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe")

VOICE = "zh-CN-XiaoxiaoNeural"
TARGET_CPS = 5.15      # 全片目标字速
SLOW_LO = 4.45         # 低于此值且槽位富余，则略提
FAST_HI = 5.60         # 高于此值且放得下，则回降
MAX_CPS = 6.60
GAP_NEXT = 0.08
SR = 48000
TOTAL = 90.00

# 同音替换：只改读音，不改画面字幕
FIX = {"嗳气": "爱气", "中脘": "中晚"}
# 断句保护：只补标点，不加字
PUNCT = {"这几类别自己按": "这几类，别自己按"}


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
    for k, it in enumerate(out):
        bound = it["end"]
        if k + 1 < len(out):
            bound = min(bound, out[k + 1]["start"])
        it["bound"] = bound
        it["avail"] = round(bound - it["start"] - GAP_NEXT, 3)
        assert out[k + 1]["start"] >= out[k]["end"] - 0.01 if k + 1 < len(out) else True, "时间重叠"
    return out


def clean(t):
    t = t.replace("“", "").replace("”", "").replace("「", "").replace("」", "")
    t = t.replace("《", "").replace("》", "")
    for a, b in PUNCT.items():
        t = t.replace(a, b)
    for a, b in FIX.items():
        t = t.replace(a, b)
    return t


def nchar(t):
    return len(re.findall(r"[\u4e00-\u9fff]", t))


def to_wav(mp3, wav):
    subprocess.run([str(FF), "-y", "-loglevel", "error", "-i", str(mp3),
                    "-ar", str(SR), "-ac", "1", str(wav)], check=True)


def trim_sil(d):
    amp = np.abs(d)
    thr = max(0.006, float(amp.max()) * 0.02)
    idx = np.where(amp > thr)[0]
    if len(idx) > 10:
        a = max(0, idx[0] - int(0.02 * SR))
        b = min(len(d), idx[-1] + int(0.05 * SR))
        return d[a:b]
    return d


async def speak(text, rate, tag, sem):
    mp3 = CLIPS / f"{tag}.mp3"
    wav = CLIPS / f"{tag}.wav"
    if wav.exists():
        d, _ = sf.read(str(wav))
        return len(trim_sil(d)) / SR
    import edge_tts
    async with sem:
        for k in range(8):
            try:
                c = edge_tts.Communicate(text, VOICE, rate=f"{rate:+d}%")
                await c.save(str(mp3))
                to_wav(mp3, wav)
                d, _ = sf.read(str(wav))
                return len(trim_sil(d)) / SR
            except Exception:
                if k == 7:
                    raise
                await asyncio.sleep(8 + 6 * k)


async def gen():
    items = parse_srt(SRT)
    sem = asyncio.Semaphore(1)
    base = max(0, int(round((TARGET_CPS / 4.12 - 1) * 100)))
    print("基准 rate", base, "%  目标字速", TARGET_CPS, flush=True)

    state = {}
    for it in items:
        it["chars"] = nchar(it["text"])
        d = await speak(clean(it["text"]), base, f"{it['i']:02d}_r{base}", sem)
        state[it["i"]] = {"rate": base, "dur": round(d, 3),
                          "cps": round(it["chars"] / d, 2)}
        flag = "" if d <= it["avail"] + 0.02 else " 超槽"
        print(f"  S{it['i']:02d} {d:5.2f}s avail={it['avail']:5.2f} cps={it['chars']/d:4.2f}{flag}", flush=True)

    # 上下限回调，最多 4 轮；超槽句每轮 +6% 逐级试探
    for rnd in range(4):
        jobs = []
        for it in items:
            s = state[it["i"]]
            over = s["dur"] > it["avail"] + 0.02
            if over:
                nr = int(min(100, s["rate"] + 6))
                if nr > s["rate"]:
                    jobs.append((it, nr, "超槽提速"))
            elif s["cps"] > FAST_HI + 0.05 and it["chars"] / FAST_HI <= it["avail"]:
                nr = int(max(0, s["rate"] - 4))
                if nr < s["rate"]:
                    jobs.append((it, nr, "回降"))
            elif s["cps"] < SLOW_LO - 0.05 and s["rate"] < 45:
                nr = int(min(45, s["rate"] + round((TARGET_CPS / s["cps"] - 1) * 100)))
                if nr > s["rate"]:
                    jobs.append((it, nr, "提齐"))
        if not jobs:
            break
        print(f"第{rnd+1}轮调整 {len(jobs)} 句", flush=True)
        for it, nr, why in jobs:
            d = await speak(clean(it["text"]), nr, f"{it['i']:02d}_r{nr}", sem)
            s = state[it["i"]]
            ok = d <= it["avail"] + 0.02
            print(f"  S{it['i']:02d} r{nr:>3} {d:5.2f}s cps={it['chars']/d:4.2f} {why} {'√' if ok else '×'}", flush=True)
            if ok or why == "超槽提速":
                s.update(rate=nr, dur=round(d, 3), cps=round(it["chars"] / d, 2))

    plan = []
    for it in items:
        s = state[it["i"]]
        plan.append({"i": it["i"], "start": it["start"], "end": it["end"], "bound": it["bound"],
                     "text": it["text"], "chars": it["chars"], "rate": s["rate"],
                     "dur": s["dur"], "cps": s["cps"], "avail": it["avail"],
                     "ok": s["dur"] <= it["avail"] + 0.02})
    (JOB / "配音计划.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"\n{'#':>3} {'start':>7} {'bound':>7} {'字':>4} {'dur':>6} {'avail':>6} {'字/秒':>5} {'rate':>4}")
    for p in plan:
        print(f"{p['i']:>3} {p['start']:>7.2f} {p['bound']:>7.2f} {p['chars']:>4} {p['dur']:>6.2f} "
              f"{p['avail']:>6.2f} {p['cps']:>5.2f} {p['rate']:>4}{'' if p['ok'] else '  <<仍超'}")
    cps = [p["cps"] for p in plan]
    print("字速 最小/中位/最大", min(cps), round(float(np.median(cps)), 2), max(cps))
    print("标为超槽", [p["i"] for p in plan if not p["ok"]])


def align():
    plan = json.loads((JOB / "配音计划.json").read_text(encoding="utf-8"))
    track = np.zeros(int(TOTAL * SR) + SR // 2, dtype=np.float32)
    rep, hard = [], []
    for k, p in enumerate(plan):
        src = CLIPS / f"{p['i']:02d}_r{p['rate']}.wav"
        d, _ = sf.read(str(src))
        d = trim_sil(d)
        dur = len(d) / SR
        limit = p["avail"] - 0.00
        tempo = 1.0
        if dur > limit + 0.01:
            tempo = dur / max(0.30, limit - 0.02)
            if tempo > 1.15:
                hard.append((p["i"], round(tempo, 3)))
            tempo = min(tempo, 1.30)
            out = CLIPS / f"{p['i']:02d}_fix.wav"
            subprocess.run([str(FF), "-y", "-loglevel", "error", "-i", str(src),
                            "-filter:a", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", str(out)],
                           check=True)
            d2, _ = sf.read(str(out))
            d = trim_sil(d2)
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
                    "cps": round(p["chars"] / dur, 2), "tempo": round(tempo, 3),
                    "end": round(p["start"] + dur, 3)})
    track = track[:int(TOTAL * SR)]
    pk = float(np.max(np.abs(track))) or 1.0
    track = track * (0.70 / pk)
    sf.write(str(JOB / "旁白_附片.wav"), track, SR, subtype="PCM_16")
    (JOB / "对齐报告.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")

    cps = [r["cps"] for r in rep]
    print("时长", round(len(track) / SR, 2))
    print("字速 最小/中位/最大", min(cps), round(float(np.median(cps)), 2), max(cps))
    print("变速句", [(r["i"], r["tempo"]) for r in rep if r["tempo"] > 1.0])
    print("超1.15硬压", hard)
    bad = 0
    for k in range(len(rep) - 1):
        if rep[k]["end"] > rep[k + 1]["start"] + 0.005:
            print(f"  重叠 S{rep[k]['i']:02d} 末 {rep[k]['end']:.3f} > S{rep[k+1]['i']:02d} 起 {rep[k+1]['start']:.3f}")
            bad += 1
    print("重叠对数", bad)

    # 两处静场必须无音
    for a, b in ((20.0, 22.0), (30.0, 32.0)):
        seg = track[int(a * SR):int(b * SR)]
        print(f"静场 {a:.0f}–{b:.0f}s 峰值 {float(np.max(np.abs(seg))):.5f}")


def mux():
    subprocess.run([str(FF), "-y", "-hide_banner", "-loglevel", "error",
                    "-i", str(VID), "-i", str(JOB / "旁白_附片.wav"),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-2:LRA=8",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                    "-shortest", "-movflags", "+faststart", str(OUT)], check=True)
    print("成片", OUT.name, round(OUT.stat().st_size / 1048576, 2), "MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("gen", "all"):
        asyncio.run(gen())
    if cmd in ("align", "all"):
        align()
    if cmd in ("mux", "all"):
        mux()

# -*- coding: utf-8 -*-
"""第03期 · 全流程配音构建
1) 需精简标点的句子先按 +0% 生成，测基准时长
2) 逐句算所需 rate（上限 +32%），带 rate 重生成
3) 按槽位拼接（残余 atempo 兜底 ≤1.15）
4) 视频末镜延长 4.0s 给片尾三句留位置（字卡静止，无损观感）
5) 混流出片
用法：python build_第03期.py [audio|video|all]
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
FF = Path(r"C:\Users\yy\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe")

VOICE = "zh-CN-XiaoxiaoNeural"
MAX_RATE = 0.45
TAIL = 0.12
MAX_TEMPO = 1.20
OVERRIDE = {24: 46, 35: 42, 50: 70, 51: 45}
EXTEND = 3.0
SR = 48000

FIX = {"髀关": "必关", "厉兑": "历对", "屋翳": "屋义", "膺窗": "英窗",
       "犊鼻": "独鼻", "巨髎": "巨辽", "中脘": "中晚", "禀气": "丙气"}
SOFT = {
    23: "过了乳根进肚子：不容承满梁门关门太乙滑肉门。",
    24: "都旁开两寸，一穴一寸像门槛。",
    32: "上巨虚条口下巨虚，一路往下排。",
    34: "冲阳陷谷内庭，最后在第二趾外侧的厉兑收尾。",
    35: "一条线从眼睛下面，走到脚趾。",
}
# 片尾三句重排（视频末镜延长后），其余沿用交接 SRT
TAILSLOT = {50: (199.000, 200.300), 51: (200.300, 202.900), 52: (202.900, 206.200)}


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
    return out


def clean(t):
    t = t.replace("“", "").replace("”", "").replace("「", "").replace("」", "")
    t = t.replace("《", "").replace("》", "")
    for a, b in FIX.items():
        t = t.replace(a, b)
    return t


def speak_text(it):
    return clean(SOFT.get(it["i"], it["text"]))


def to_wav(mp3, wav):
    subprocess.run([str(FF), "-y", "-loglevel", "error", "-i", str(mp3),
                    "-ar", str(SR), "-ac", "1", str(wav)], check=True)


async def tts(text, rate_pct, mp3, wav, sem):
    import edge_tts
    async with sem:
        for k in range(4):
            try:
                c = edge_tts.Communicate(text, VOICE, rate=f"{rate_pct:+d}%")
                await c.save(str(mp3))
                to_wav(mp3, wav)
                return
            except Exception:
                if k == 3:
                    raise
                await asyncio.sleep(2 + 3 * k)


def dur_of(wav):
    d, sr = sf.read(str(wav))
    return len(d) / sr


def build_audio():
    items = parse_srt(SRT)
    sem = asyncio.Semaphore(3)

    # 1) 精简文本句先出基准
    base_jobs = []
    for it in items:
        if it["i"] in SOFT:
            base_jobs.append(tts(speak_text(it), 0, CLIPS / f"{it['i']:02d}_b.mp3",
                                 CLIPS / f"{it['i']:02d}_b.wav", sem))
    asyncio.run(asyncio.gather(*asyncio.ensure_future(c) if False else _all(base_jobs)))


async def _all(coros):
    return await asyncio.gather(*coros)


def plan_rates():
    items = parse_srt(SRT)
    rows = []
    for it in items:
        i = it["i"]
        wav = CLIPS / (f"{i:02d}_b.wav" if i in SOFT else f"{i:02d}.wav")
        if not wav.exists():
            wav = CLIPS / f"{i:02d}.wav"
        base = dur_of(wav)
        target = max(0.5, (it["end"] - it["start"]) - TAIL)
        need = base / target - 1
        rate = int(min(MAX_RATE, max(0.0, need)) * 100)
        if i in OVERRIDE:
            rate = max(rate, OVERRIDE[i])
        rows.append({"i": i, "start": it["start"], "end": it["end"], "base": round(base, 3),
                     "target": round(target, 3), "rate": rate, "text": speak_text(it)})
    (JOB / "配音计划.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return rows


def regen():
    old = {}
    pj = JOB / "配音计划.json"
    if pj.exists():
        old = {r["i"]: r.get("rate") for r in json.loads(pj.read_text(encoding="utf-8"))}
    rows = plan_rates()
    todo = [r for r in rows if r["rate"] > 2 and (old.get(r["i"]) != r["rate"]
            or not (CLIPS / f"{r['i']:02d}_r.wav").exists())]
    print("需提速句", len(todo), [r["i"] for r in todo])

    async def run():
        sem = asyncio.Semaphore(3)
        await asyncio.gather(*[
            tts(r["text"], r["rate"], CLIPS / f"{r['i']:02d}_r.mp3", CLIPS / f"{r['i']:02d}_r.wav", sem)
            for r in todo])
    asyncio.run(run())
    out = []
    for r in rows:
        i = r["i"]
        use = CLIPS / f"{i:02d}_r.wav" if (CLIPS / f"{i:02d}_r.wav").exists() else (
            CLIPS / f"{i:02d}_b.wav" if (CLIPS / f"{i:02d}_b.wav").exists() else CLIPS / f"{i:02d}.wav")
        r["final_base"] = round(dur_of(use), 3)
        r["file"] = use.name
        out.append(r)
    (JOB / "配音计划.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'#':>3} {'slot':>5} {'base':>5} {'rate':>4} {'fin':>5} {'over':>6}")
    for r in out:
        over = r["final_base"] + TAIL - (r["end"] - r["start"])
        print(f"{r['i']:>3} {r['end']-r['start']:>5.2f} {r['base']:>5.2f} {r['rate']:>4} "
              f"{r['final_base']:>5.2f} {over:>6.2f}{' <<' if over>0.05 else ''}")


def align():
    rows = json.loads((JOB / "配音计划.json").read_text(encoding="utf-8"))
    # 硬校验：起点必须递增，且不能早于前一句结束（防止把时间抄错导致两句叠在一条轨道上）
    for k in range(1, len(rows)):
        if rows[k]["start"] < rows[k - 1]["start"]:
            raise SystemExit(f"时间乱序：S{rows[k]['i']:02d} 起 {rows[k]['start']} 早于前句")
        if rows[k]["start"] < rows[k - 1]["end"] - 0.01:
            raise SystemExit(f"时间重叠：S{rows[k]['i']:02d} 起 {rows[k]['start']} < 前句末 {rows[k-1]['end']}")
    total = 204.0 + EXTEND
    track = np.zeros(int(total * SR) + SR // 2, dtype=np.float32)
    fixed = JOB / "clips_fix"
    fixed.mkdir(exist_ok=True)
    rep = []
    for r in rows:
        src = CLIPS / r["file"]
        d, _ = sf.read(str(src))
        # 裁掉 TTS 自带的首尾静音（保留 20ms 头 / 60ms 尾），让发声正好落在槽位起点
        amp = np.abs(d)
        thr = max(0.006, float(amp.max()) * 0.02)
        idx = np.where(amp > thr)[0]
        if len(idx) > 10:
            d = d[max(0, idx[0] - int(0.02 * SR)): min(len(d), idx[-1] + int(0.06 * SR))]
        slot = r["end"] - r["start"]
        dur = len(d) / SR
        tempo = 1.0
        if dur + TAIL > slot:
            tempo = min(MAX_TEMPO, max(1.0, dur / max(0.5, slot - TAIL)))
            out = fixed / f"{r['i']:02d}.wav"
            subprocess.run([str(FF), "-y", "-loglevel", "error", "-i", str(src),
                            "-filter:a", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", str(out)], check=True)
            d, _ = sf.read(str(out))
            dur = len(d) / SR
        peak = float(np.max(np.abs(d))) or 1.0
        d = d * min(1.0, 0.82 / peak)
        n = int(0.008 * SR)
        n = min(n, len(d) // 4)
        d[:n] *= np.linspace(0, 1, n)
        d[-n:] *= np.linspace(1, 0, n)
        pos = int(r["start"] * SR)
        end = min(len(track), pos + len(d))
        track[pos:end] += d[:end - pos]
        rep.append({"i": r["i"], "start": r["start"], "dur": round(dur, 3), "tempo": round(tempo, 3),
                    "over": round(dur + TAIL - slot, 3)})
    track = track[:int(total * SR)]
    # 整体峰值归一到 -3dBFS
    pk = float(np.max(np.abs(track))) or 1.0
    track = track * (0.70 / pk)
    sf.write(str(JOB / "旁白_第03期.wav"), track, SR, subtype="PCM_16")
    (JOB / "对齐报告.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [x for x in rep if x["over"] > 0.05]
    print("句数", len(rep), "仍溢出", len(bad), [x["i"] for x in bad])
    print("变速句", [(x["i"], x["tempo"]) for x in rep if x["tempo"] > 1.0])
    print("时长", round(len(track) / SR, 2), "峰值", round(float(np.max(np.abs(track))), 3))


def extend_video():
    src = BASE / "第03期 足阳明胃经·无声字幕版.mp4"
    dst = JOB / "底片_延长.mp4"
    if dst.exists():
        print("已存在", dst.name)
        return
    subprocess.run([str(FF), "-y", "-hide_banner", "-loglevel", "error", "-i", str(src),
                    "-vf", f"tpad=stop_mode=clone:stop_duration={EXTEND}",
                    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                    "-pix_fmt", "yuv420p", "-r", "24", "-an", str(dst)], check=True)
    print("延长完成", dst.stat().st_size)


def mux():
    vid = JOB / "底片_延长.mp4"
    aud = JOB / "旁白_第03期.wav"
    out = BASE / "第03期 足阳明胃经·从眼睛下面，走到第二个脚趾·配音成片v1.mp4"
    subprocess.run([str(FF), "-y", "-hide_banner", "-loglevel", "error",
                    "-i", str(vid), "-i", str(aud),
                    "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-2:LRA=8",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                    "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print("成片", out.name, round(out.stat().st_size / 1048576, 2), "MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("base", "all"):
        items = parse_srt(SRT)
        jobs = [it for it in items if it["i"] in SOFT]
        async def go():
            sem = asyncio.Semaphore(3)
            await asyncio.gather(*[tts(speak_text(it), 0, CLIPS / f"{it['i']:02d}_b.mp3",
                                       CLIPS / f"{it['i']:02d}_b.wav", sem) for it in jobs])
        asyncio.run(go())
        print("基准句完成", len(jobs))
    if cmd in ("regen", "all"):
        regen()
    if cmd in ("audio", "all"):
        align()
    if cmd in ("video", "all"):
        extend_video()
        mux()



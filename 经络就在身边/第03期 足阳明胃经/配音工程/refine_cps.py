# -*- coding: utf-8 -*-
"""以「裁剪静音后的发音时长」为准，把每句字速收到 5.3–6.0（短句 4.6–6.2）。"""
import asyncio
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

JOB = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\配音工程")
CLIPS = JOB / "clips_v2"
sys.path.insert(0, str(JOB))
from dub_v2 import clean, speak, SR  # noqa

plan = json.loads((JOB / "统一语速计划.json").read_text(encoding="utf-8"))


def trim(d):
    amp = np.abs(d)
    thr = max(0.006, float(amp.max()) * 0.02)
    idx = np.where(amp > thr)[0]
    if len(idx) > 10:
        a = max(0, idx[0] - int(0.02 * SR))
        b = min(len(d), idx[-1] + int(0.06 * SR))
        return d[a:b]
    return d


def measure(i, rate):
    d, _ = sf.read(str(CLIPS / f"{i:02d}_r{rate}.wav"))
    t = trim(d)
    return len(t) / SR


async def main():
    sem = asyncio.Semaphore(1)
    for p in plan:
        lo, hi = (4.55, 6.20) if p["chars"] <= 9 else (5.30, 6.00)
        limit = p["avail"] + p["slack"]
        for rnd in range(3):
            dur = measure(p["i"], p["rate"])
            cps = p["chars"] / dur
            if lo - 0.03 <= cps <= hi + 0.03:
                break
            target = 5.65
            nr = int(round((1 + p["rate"] / 100) * target / cps * 100 - 100))
            nr = max(0, min(100, nr))
            if nr == p["rate"]:
                break
            d = await speak(clean(p["text"]), nr, f"{p['i']:02d}_r{nr}", sem)
            td = measure(p["i"], nr)
            print(f"S{p['i']:02d} r{p['rate']}->{nr} cps {cps:.2f}->{p['chars']/td:.2f} "
                  f"dur={td:.2f} limit={limit:.2f}", flush=True)
            if td > limit + 0.02:
                print("   放下不了，回退", flush=True)
                break
            p["rate"] = nr
            p["dur"] = round(d, 3)
            p["cps"] = round(p["chars"] / d, 2)
        p["cps_trim"] = round(p["chars"] / measure(p["i"], p["rate"]), 2)
    (JOB / "统一语速计划.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    v = [p["cps_trim"] for p in plan]
    print("发音字速 最小/中位/最大", min(v), round(float(np.median(v)), 2), max(v))
    f = [p["cps_trim"] for p in plan if p["start"] < 60]
    print("前60秒 最小/中位/最大", min(f), round(float(np.median(f)), 2), max(f))
    print("偏界", [(p["i"], p["cps_trim"]) for p in plan if p["cps_trim"] > 6.3 or p["cps_trim"] < 4.4])


asyncio.run(main())

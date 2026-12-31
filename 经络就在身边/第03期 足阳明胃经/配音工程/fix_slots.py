# -*- coding: utf-8 -*-
"""把仍超槽的句子单独再提速，直到落进可用区间（rate 上限 100%）。"""
import asyncio
import json
from pathlib import Path

import numpy as np
import soundfile as sf

JOB = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\配音工程")
CLIPS = JOB / "clips_v2"
import sys
sys.path.insert(0, str(JOB))
from dub_v2 import clean, speak, SR  # noqa

plan = json.loads((JOB / "统一语速计划.json").read_text(encoding="utf-8"))


async def main():
    sem = asyncio.Semaphore(1)
    for p in plan:
        limit = p["avail"] + p["slack"]
        if p["dur"] <= limit + 0.02:
            continue
        need = p["chars"] / limit
        cur = p["cps"]
        guess = int(min(100, p["rate"] + round((need / cur - 1) * 100) + 6))
        for r in [guess, guess + 10, 100]:
            if r < p["rate"]:
                continue
            d = await speak(clean(p["text"]), r, f"{p['i']:02d}_r{r}", sem)
            print(f"S{p['i']:02d} r{r} {d:.2f}s cps={p['chars']/d:.2f} limit={limit:.2f}", flush=True)
            if d <= limit + 0.02:
                p["rate"], p["dur"], p["cps"] = r, round(d, 3), round(p["chars"] / d, 2)
                break
            p["rate"], p["dur"], p["cps"] = r, round(d, 3), round(p["chars"] / d, 2)  # 取最后一档
        p["ok"] = p["dur"] <= limit + 0.02
    (JOB / "统一语速计划.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    cps = [p["cps"] for p in plan]
    print("字速 最小/中位/最大", min(cps), round(float(np.median(cps)), 2), max(cps))
    print("仍超", [(p["i"], p["dur"], round(p["avail"] + p["slack"], 2)) for p in plan if not p["ok"]])


asyncio.run(main())

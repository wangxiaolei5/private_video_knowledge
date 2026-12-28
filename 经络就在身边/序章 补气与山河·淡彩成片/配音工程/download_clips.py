# -*- coding: utf-8 -*-
import json, urllib.request, wave, os
from pathlib import Path

BASE = Path(r"D:\wxl\视频分析\经络就在身边\序章 补气与山河·淡彩成片")
WORK = BASE / "配音工程"
CLIPS = WORK / "clips"
CLIPS.mkdir(exist_ok=True)

urls = {
    1: "https://aka.doubaocdn.com/s/lUWKiPZrUa",
    2: "https://aka.doubaocdn.com/s/OwrQsMYNnE",
    3: "https://aka.doubaocdn.com/s/y0wZULcMe3",
    4: "https://aka.doubaocdn.com/s/HrpSIgRLHV",
    5: "https://aka.doubaocdn.com/s/VqPLL3j7dV",
    6: "https://aka.doubaocdn.com/s/VnH6WeaacL",
    7: "https://aka.doubaocdn.com/s/ihX5si8B1O",
    8: "https://aka.doubaocdn.com/s/scJY48mV6E",
    9: "https://aka.doubaocdn.com/s/b2IupVE8Tz",
    10: "https://aka.doubaocdn.com/s/22mKIhwVmm",
    11: "https://aka.doubaocdn.com/s/nGZj2lXAag",
    12: "https://aka.doubaocdn.com/s/VV6bePT07S",
    13: "https://aka.doubaocdn.com/s/I3OUvyVKdU",
    14: "https://aka.doubaocdn.com/s/UCwkUIVVvD",
    15: "https://aka.doubaocdn.com/s/24ZuVDVoMr",
    16: "https://aka.doubaocdn.com/s/IfSRFMsUv9",
    17: "https://aka.doubaocdn.com/s/PMglYNuWcl",
    18: "https://aka.doubaocdn.com/s/CQLQOTvjhT",
    19: "https://aka.doubaocdn.com/s/KpVrhLtFL0",
    20: "https://aka.doubaocdn.com/s/VOCThTNe4x",
    21: "https://aka.doubaocdn.com/s/0Q54D6AsNB",
    22: "https://aka.doubaocdn.com/s/fvCp3LVKIY",
}

segs = json.loads((WORK / "segments.json").read_text("utf-8"))
info = {}
for s in segs:
    k = s["seg"]
    dest = CLIPS / f"seg{k:02d}.wav"
    if not dest.exists():
        urllib.request.urlretrieve(urls[k], dest)
    with wave.open(str(dest)) as w:
        dur = w.getnframes() / w.getframerate()
    over = dur - s["dur"]
    flag = "超槽" if over > 0.15 else ("偏长" if over > 0 else "OK")
    info[k] = {"start": s["start"], "slot": s["dur"], "dur": round(dur, 3),
               "over": round(over, 3), "flag": flag}
    print(f"seg{k:02d} 槽 {s['dur']:5.2f} 实 {dur:5.2f} 差 {over:+5.2f} {flag}")

(WORK / "clip_report.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), "utf-8")
print("saved", len(info), "clips")

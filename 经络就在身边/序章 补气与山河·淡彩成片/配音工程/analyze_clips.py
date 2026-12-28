# -*- coding: utf-8 -*-
import json, re, wave
from pathlib import Path

BASE = Path(r"D:\wxl\视频分析\经络就在身边\序章 补气与山河·淡彩成片")
WORK = BASE / "配音工程"
segs = json.loads((WORK / "segments.json").read_text("utf-8"))
report = json.loads((WORK / "clip_report.json").read_text("utf-8"))

total_slot = total_actual = total_chars = 0
regen = []
for s in segs:
    k = s["seg"]; r = report[str(k)]
    chars = len(re.findall(r"[一-鿿]", s["text"]))
    total_chars += chars
    total_slot += s["dur"]; total_actual += r["dur"]
    ratio = r["dur"] / s["dur"] if s["dur"] > 0 else 1
    cps_slot = chars / s["dur"]
    cps_act = chars / r["dur"]
    plan = min(ratio, 1.20)
    flag = "重生成" if ratio > 1.20 else ("提速" if ratio > 1.10 else "直用")
    if flag == "重生成":
        regen.append(k)
    print(f"seg{k:02d} 字{chars:2d} 槽{s['dur']:5.2f} 实{r['dur']:5.2f} 倍{ratio:4.2f} 目标{cps_slot:4.1f}字/秒 实{cps_act:4.1f} 计划atempo{plan:4.2f} {flag}")

print(f"\n总槽 {total_slot:.2f} 总实 {total_actual:.2f} 总差 {total_actual-total_slot:+.2f} 总字 {total_chars}")
print("重生成段:", regen)

# -*- coding: utf-8 -*-
import re, json
from pathlib import Path

BASE = Path(r"D:\wxl\视频分析\经络就在身边\序章 补气与山河·淡彩成片")
srt = (BASE / "配音稿·逐句定时.srt").read_text("utf-8-sig")

def t(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

blocks = [b.strip() for b in srt.strip().split("\n\n") if b.strip()]
cues = []
for b in blocks:
    lines = b.splitlines()
    m = re.match(r"(\d+)", lines[0])
    st, en = lines[1].split(" --> ")
    cues.append({"i": int(m.group(1)), "start": round(t(st), 3),
                 "end": round(t(en), 3), "text": " ".join(lines[2:]).strip()})

# 22 段边界（与制作时间轴一致）
ss = [1, 2, 4, 6, 8, 10, 13, 14, 19, 23, 25, 27, 30, 32, 35, 39, 43, 46, 51, 55, 59, 63, 65]
segs = []
for k, (a, b) in enumerate(zip(ss, ss[1:]), 1):
    cs = [c for c in cues if a <= c["i"] < b]
    segs.append({"seg": k, "start": cs[0]["start"], "end": cs[-1]["end"],
                 "text": " ".join(c["text"] for c in cs), "lines": [c["i"] for c in cs]})

for s in segs:
    s["dur"] = round(s["end"] - s["start"], 3)
    print(f"{s['seg']:02d} {s['start']:7.3f} {s['end']:7.3f} 槽 {s['dur']:5.2f}  {s['text'][:36]}")

(BASE / "配音工程" / "segments.json").write_text(
    json.dumps(segs, ensure_ascii=False, indent=1), "utf-8")
print("total cues", len(cues), "segments", len(segs), "last end", cues[-1]["end"])

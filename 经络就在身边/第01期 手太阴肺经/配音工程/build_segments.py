# -*- coding: utf-8 -*-
"""第01期 手太阴肺经 · 配音分段：按逐句定时 srt 切段，段边界只落在句末与场次交界。"""
import re, json
from pathlib import Path

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第01期 手太阴肺经")
WORK = BASE / "配音工程"
WORK.mkdir(exist_ok=True)
srt = (BASE / "配音稿·逐句定时.srt").read_text("utf-8-sig")

def t(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

blocks = [b.strip() for b in srt.strip().split("\n\n") if b.strip()]
cues = []
for b in blocks:
    lines = b.splitlines()
    i = int(re.match(r"(\d+)", lines[0]).group(1))
    st, en = lines[1].split(" --> ")
    cues.append({"i": i, "start": round(t(st), 3), "end": round(t(en), 3),
                 "text": " ".join(lines[2:]).strip()})

# 场次交界（从 配音稿·分镜与读音.txt 的 E01Sxx 段头取）
scene_txt = (BASE / "配音稿·分镜与读音.txt").read_text("utf-8-sig")
scene_starts = []
for line in scene_txt.splitlines():
    m = re.match(r"E01S(\d+)-SHOT001\s+(\d+):(\d+),(\d+)", line.strip())
    if m:
        scene_starts.append(int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000)
scene_starts = sorted(set(round(x, 3) for x in scene_starts))

def cn(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))

# 分段：以场次为骨架；单场超过 26 秒的，在句末处再切成两段（贴近 15 秒）
MAXSEG = 26.0
segs = []
cur = []
def flush():
    global cur
    if cur:
        segs.append(cur)
        cur = []

boundaries = set(scene_starts)
for c in cues:
    cur.append(c)
    span = cur[-1]["end"] - cur[0]["start"]
    nxt_scene = any(abs((c["end"]) - b) < 0.01 for b in boundaries)
    if nxt_scene or span >= MAXSEG:
        flush()
flush()

# 合并过短段（<4 秒）到前一段
merged = []
for cs in segs:
    span = cs[-1]["end"] - cs[0]["start"]
    if merged and span < 4.0:
        merged[-1] = merged[-1] + cs
    else:
        merged.append(list(cs))
segs = merged

out = []
for k, cs in enumerate(segs, 1):
    st, en = cs[0]["start"], cs[-1]["end"]
    txt = "".join(c["text"] for c in cs)
    out.append({"seg": k, "start": st, "end": en, "dur": round(en - st, 3),
                "chars": cn(txt), "cues": [c["i"] for c in cs], "text": txt})

tot_slot = sum(s["dur"] for s in out)
tot_ch = sum(s["chars"] for s in out)
for s in out:
    print(f"{s['seg']:02d} {s['start']:7.2f}-{s['end']:7.2f} 槽{s['dur']:5.1f}s 字{s['chars']:3d} "
          f"{s['chars']/s['dur']:4.1f}字/秒 句{s['cues'][0]:3d}-{s['cues'][-1]:3d} {s['text'][:22]}")
print(f"\n段数 {len(out)} 总槽 {tot_slot:.2f}s 总字 {tot_ch} 平均 {tot_ch/tot_slot:.2f}字/秒")
(WORK / "segments.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")


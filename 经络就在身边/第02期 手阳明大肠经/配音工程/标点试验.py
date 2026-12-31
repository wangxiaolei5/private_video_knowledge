# -*- coding: utf-8 -*-
"""标点停顿对时长的影响：同句三种标点策略各生成一次，比较实长与字/秒。"""
import os
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(r"D:\wxl\视频分析\AI配音\Kokoro中文").resolve()
os.chdir(ROOT / "kokoro-multi-lang-v1_1")
for p in [Path("C:/Program Files/Blender Foundation/Blender 5.3/blender.crt"), ROOT / "lib/bin"]:
    if p.exists():
        os.add_dll_directory(str(p))
sys.path.insert(0, str(ROOT / "lib"))
import sherpa_onnx as so

cfg = so.OfflineTtsConfig(
    model=so.OfflineTtsModelConfig(
        kokoro=so.OfflineTtsKokoroModelConfig(
            "model.onnx", "voices.bin", "tokens.txt", "lexicon-zh.txt", "espeak-ng-data", lang="zh"
        ),
        num_threads=4, debug=False,
    )
)
m = so.OfflineTts(cfg)

S = "我翻到下一页，另一条线，也从这根食指起。"
variants = {
    "原逗号": S,
    "空格": S.replace("，", " "),
    "顿号": S.replace("，", "、"),
    "逗号+句点": S.replace("，", ","),
}
OUT = Path(r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\配音工程\试音")
OUT.mkdir(parents=True, exist_ok=True)
n = len("".join(ch for ch in S if "\u4e00" <= ch <= "\u9fff"))
for k, t in variants.items():
    a = m.generate(t, sid=100, speed=1.0)
    y = np.array(a.samples, dtype=np.float32)
    ix = np.flatnonzero(np.abs(y) > 0.006)
    y = y[max(0, ix[0] - 1100): ix[-1] + 2200]
    d = len(y) / a.sample_rate
    sf.write(str(OUT / f"标点_{k}.wav"), y, a.sample_rate, subtype="PCM_16")
    print(f"{k:6s} {d:5.2f}s  {n/d:4.2f} 字/秒  {t}")

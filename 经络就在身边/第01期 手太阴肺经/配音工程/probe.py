# -*- coding: utf-8 -*-
"""音频体检：时长、峰值、RMS、首尾静音。"""
import sys, wave
import numpy as np

def load(f):
    w = wave.open(f)
    n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch == 2:
        a = a.reshape(-1, 2).mean(1)
    return a, sr

for f in sys.argv[1:]:
    a, sr = load(f)
    idx = np.where(np.abs(a) > 0.01)[0]
    lead = idx[0] / sr if len(idx) else -1
    tail = (len(a) - idx[-1]) / sr if len(idx) else -1
    print(f"{f}  dur {len(a)/sr:6.2f}s  peak {np.abs(a).max():.3f}  "
          f"rms {np.sqrt((a**2).mean()):.4f}  lead {lead:.2f}s  tail {tail:.2f}s")

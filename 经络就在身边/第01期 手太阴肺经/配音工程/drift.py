# -*- coding: utf-8 -*-
"""检查：每段配音按静音切出逐句起点，与 SRT 逐句起点比对，看压速后的句级漂移。"""
import json, os, wave, re
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
SR = 48000
SEG = json.load(open(os.path.join(ROOT, 'segments.json'), encoding='utf-8'))

# 解析逐句定时 srt
txt = open(os.path.join(ROOT, '..', '配音稿·逐句定时.srt'), encoding='utf-8-sig').read().replace('\r', '')
cues = {}
CUE_TEXT = {}
for b in [x for x in txt.split('\n\n') if x.strip()]:
    L = [y for y in b.split('\n') if y.strip()]
    if len(L) < 3:
        continue
    k = int(L[0])
    a, e = L[1].split(' --> ')
    def t2s(t):
        h, m, rest = t.split(':'); s, ms = rest.split(',')
        return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
    cues[k] = (t2s(a), t2s(e))
    CUE_TEXT[k] = ''.join(L[2:])


def read(path):
    w = wave.open(path, 'rb')
    n, ch, sw, sr = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
    raw = w.readframes(n); w.close()
    a = np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768.0
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    if sr != SR:
        idx = np.arange(int(len(a) * SR / sr)) * (sr / SR)
        a = np.interp(idx, np.arange(len(a)), a).astype(np.float32)
    return a


def silences(a, thr_db=-40.0, min_len=0.10):
    hop = int(0.01 * SR)
    m = len(a) // hop
    fr = a[:m * hop].reshape(m, hop)
    rms = np.sqrt((fr ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    quiet = db < thr_db
    out = []
    i = 0
    while i < m:
        if quiet[i]:
            j = i
            while j < m and quiet[j]:
                j += 1
            if (j - i) * 0.01 >= min_len:
                out.append(((i + j) / 2 * 0.01, (j - i) * 0.01))
            i = j
        else:
            i += 1
    return out


def pick(bounds, n, expect):
    """从候选静音中心里选 n 个，位置尽量接近 expect，且严格递增。"""
    import itertools
    cand = bounds
    if len(cand) < n:
        return None
    best, bestc = None, None
    idx = range(len(cand))
    for comb in itertools.combinations(idx, n):
        if any(cand[comb[i]] >= cand[comb[i + 1]] for i in range(n - 1)):
            continue
        c = sum(abs(cand[comb[i]][0] - expect[i]) for i in range(n))
        if best is None or c < best:
            best, bestc = c, comb
    return [cand[i][0] for i in bestc]


print('seg  n   tempo   max_late max_early  note')
worst = 0
for s in SEG:
    i = s['seg']
    a = read(os.path.join(ROOT, 'clips', 'seg%02d.wav' % i))
    n = len(s['cues'])
    dur = len(a) / SR
    tempo = dur / (s['dur'] * 0.98) if dur > s['dur'] * 0.98 else 1.0
    sil = silences(a)
    starts = [cues[c][0] - s['start'] for c in s['cues']]  # 句起点（相对段首）
    clen = [len(cues[c][1]) if False else 0 for c in s['cues']]
    # 期望：句间边界按累计字数占全段比例落在 clip 时长上
    clen = [len(CUE_TEXT[c]) for c in s['cues']]
    tot = float(sum(clen))
    cum, acc = [], 0
    for n_ in clen[:-1]:
        acc += n_
        cum.append(acc / tot * dur)
    expect = cum
    picked = pick(sil, n - 1, expect) if n > 1 else []
    if picked is None:
        print('%02d  %2d  %.3f  --- 静音不足（候选 %d / 需 %d）' % (i, n, tempo, len(sil), n - 1))
        continue
    drift = [picked[k] / tempo - starts[k + 1] for k in range(n - 1)]
    late = max(drift) if drift else 0
    early = max([-d for d in drift] + [0])
    worst = max(worst, late)
    print('%02d  %2d  %.3f  %+6.2f  %+6.2f' % (i, n, tempo, late, -early))
print('最大滞后 %.2fs' % worst)

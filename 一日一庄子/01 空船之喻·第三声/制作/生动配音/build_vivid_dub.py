# -*- coding: utf-8 -*-
"""复用上一版沉稳统一的叙述风格，为第三声版本重新生成旁白、字幕时间轴与混音。"""
from pathlib import Path
import asyncio
import hashlib
import json
import re
import subprocess
import sys

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfilt, resample_poly

D = Path(__file__).resolve().parent
MAKE = D.parent
EP = MAKE.parent
DEP = MAKE.parents[2] / 'xmfilm' / 'deps'
if not DEP.exists():
    DEP = Path(r'D:\wxl\视频分析\xmfilm\deps')
if str(DEP) not in sys.path:
    sys.path.insert(0, str(DEP))

import edge_tts  # noqa: E402
import imageio_ffmpeg  # noqa: E402

R = 24000
T, seq, subs = json.loads((MAKE / '时轴.json').read_text('utf-8'))
N = int(T * R)
OUT = D

# 全片由同一叙述者讲完：温暖、清晰、沉稳，不做夸张角色切换。
DEFAULT_VOICE = 'zh-CN-XiaoxiaoNeural'
VOICE = {}
# 从容、低回，保留哲理停顿；对白也只做语气微调，不切换角色音色。
STYLE = {
    1: (-3, 2), 2: (-5, 0), 3: (-4, 2), 4: (-8, -2),
    5: (-6, 3), 6: (-10, -2), 7: (-8, 0), 8: (-7, -1),
    9: (-4, 3), 10: (-8, -2), 11: (-6, -3), 12: (-6, 0),
    13: (-3, -1), 14: (-5, -3), 15: (-8, 0), 16: (-2, 2),
    17: (-10, -4), 18: (-9, 1), 19: (-7, 2), 20: (-12, -3),
    21: (-2, -2), 22: (-12, -4), 23: (-8, -1), 24: (-5, 1),
    25: (-7, 0), 26: (-2, 2), 27: (-11, -4), 28: (-12, -5),
    29: (-13, -4), 30: (-8, -1), 31: (-4, 2), 32: (-8, 0),
    33: (-10, -4), 34: (-13, -5), 35: (-8, 1), 36: (-10, -3),
    37: (-6, -1),
}


def spoken_text(text: str) -> str:
    s = text.replace('/', '').replace('《', '').replace('》', '')
    s = s.replace('其孰能害之', '其熟能害之')
    s = s.replace('竹篙', '竹高')
    # 仅调整念白停顿，字幕文本仍保留原稿。
    s = s.replace('第二声，你特意喊大了点。', '第二声，你特意喊大了点……')
    s = s.replace('“他能没听见？', '他能没听见……')
    s = s.replace('你连喊两声“让一让”，', '你连喊两声让一让……')
    s = s.replace('“你故意的吧？”', '你故意的吧……')
    s = s.replace('船上多了个人，', '船上多了个人……')
    s = s.replace('“哎呀，是你啊！', '哎呀，是你啊……')
    s = s.replace('他连一句对不起都没说，', '他连一句对不起都没说……')
    s = s.replace('“我听见了，', '我听见了……')
    s = s.replace('“我听见了，我就是不想理你。”', '我听见了……我就是不想理你。')
    s = s.replace('咱们怎么偏偏挑了', '咱们怎么偏偏挑了……')
    s = s.replace('“人能虚己以游世，', '人能虚己以游世……')
    s = s.replace('“他怎么看我”', '他怎么看我')
    s = s.replace('“他凭什么这样对我”', '他凭什么这样对我')
    s = s.replace('就连一句“也许他真没听见”', '就连一句也许他真没听见……')
    s = s.replace('有时候，心里那个“我”，', '有时候，心里那个我……')
    s = s.replace('“哎，等等我！”', '哎，等等我……')
    return s


def only(s: str) -> str:
    return re.sub('[^一-龥]', '', s)


def stamp(t: float) -> str:
    n = round(t * 1000)
    return f'00:{n // 60000:02}:{n // 1000 % 60:02},{n % 1000:03}'


def norm(a: np.ndarray) -> np.ndarray:
    return a / (np.sqrt(np.mean(a * a)) + 1e-6)


def band(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    sos = butter(2, [lo, hi], fs=R, btype='bandpass', output='sos')
    return sosfilt(sos, x).astype('f')


def clean_voice(x: np.ndarray) -> np.ndarray:
    x = x.astype('float32')
    if x.ndim > 1:
        x = x.mean(axis=1)
    x = band(x, 90, 11500)
    x = 0.64 * np.tanh(norm(x) * 0.112 / 0.64)
    fade_in = min(300, len(x))
    fade_out = min(600, len(x))
    x[:fade_in] *= np.linspace(0, 1, fade_in)
    x[-fade_out:] *= np.linspace(1, 0, fade_out)
    return x.astype('float32')


async def synth_once(text: str, voice: str, rate: int, pitch: int):
    data = bytearray()
    marks = []
    communicate = edge_tts.Communicate(
        text,
        voice=voice,
        rate=f'{int(rate):+d}%',
        pitch=f'{int(pitch):+d}Hz',
        boundary='WordBoundary',
    )
    async for chunk in communicate.stream():
        if chunk['type'] == 'audio':
            data.extend(chunk['data'])
        if chunk['type'] == 'WordBoundary':
            marks.append([
                chunk['text'],
                chunk['offset'] / 1e7,
                chunk['duration'] / 1e7,
            ])
    if len(data) <= 1150:
        raise RuntimeError('TTS audio is too short')
    return bytes(data), marks


async def make_clip(idx: int, text: str, target_samples: int):
    voice = VOICE.get(idx, DEFAULT_VOICE)
    rate, pitch = STYLE[idx]
    mp3 = None
    marks_raw = []
    last_error = None
    for attempt in range(3):
        try:
            mp3, marks_raw = await synth_once(text, voice, rate, pitch)
            break
        except Exception as e:
            last_error = e
            print(f'tts retry {idx}: {str(e)[:120]}', flush=True)
            await asyncio.sleep(1.4 + attempt)
    if mp3 is None:
        raise RuntimeError(f'line {idx}: TTS failed: {last_error}')

    cache = OUT / f'{idx:02}_{hashlib.sha1(f"{text}{voice}{rate}{pitch}".encode()).hexdigest()[:7]}.mp3'
    cache.write_bytes(mp3)
    x, sr = sf.read(cache)
    if sr != R:
        x = resample_poly(x, R, sr)
    x = x.astype('float32')
    if x.ndim > 1:
        x = x.mean(axis=1)
    active = np.where(np.abs(x) > 0.0025)[0]
    if len(active) == 0:
        raise RuntimeError(f'line {idx}: no active voice')
    begin = max(0, active[0] - int(0.056 * R))
    z = begin / R
    end = min(len(x), active[-1] + 1584)
    x = x[begin:end]
    marks = [[w, max(0, o - z), d] for w, o, d in marks_raw]
    print(f'line {idx:02d}: voice={voice} rate={rate:+d}% pitch={pitch:+d}Hz '
          f'target={target_samples / R:.3f}s actual={len(x) / R:.3f}s', flush=True)
    return clean_voice(x), len(x), rate, pitch, marks, voice


async def main():
    raw_lines = [ln.split('|') for ln in (MAKE / '旁白.txt').read_text('utf-8').splitlines() if ln.strip()]
    if len(raw_lines) != len(seq):
        raise RuntimeError(f'旁白行数 {len(raw_lines)} 与时间轴 {len(seq)} 不一致')

    clips = []
    seq_new = []
    new_subs = []
    for idx, (_, text) in enumerate(raw_lines, 1):
        spoken = spoken_text(text)
        target_samples = int(round((seq[idx - 1][1] - seq[idx - 1][0]) * R))
        x, actual_samples, _, _, marks, _ = await make_clip(idx, spoken, target_samples)
        clips.append(x)

        st = seq[idx - 1][0]
        new_end = st + actual_samples / R
        seq_new.append([st, new_end])

        segments = text.split('/')
        pts = []
        for w, o, d in marks:
            for q in range(len(w)):
                pts.append(st + o + (q * d / len(w) if len(w) else 0))
        j = 0
        beg = st - 0.058
        for n, part in enumerate(segments):
            j += len(only(part))
            if j < len(pts):
                end = pts[j] - 0.06 if n < len(segments) - 1 else new_end + 0.11
            else:
                end = new_end + 0.11 if n == len(segments) - 1 else beg + 0.3
            new_subs.append([beg, end, part, idx])
            beg = end

    (OUT / '新字幕时轴.json').write_text(
        json.dumps([T, seq_new, new_subs], ensure_ascii=False), 'utf-8')
    srt = '\n\n'.join(
        f'{i + 1}\n{stamp(a)} --> {stamp(b)}\n{t}'
        for i, (a, b, t, _) in enumerate(new_subs)
    )
    (OUT / '新字幕.srt').write_text(srt, encoding='utf-8-sig')

    V = np.zeros(N, dtype='float32')
    for idx, x in enumerate(clips, 1):
        st = seq[idx - 1][0]
        k = int(R * st)
        length = min(N - k, len(x))
        if length <= 0:
            continue
        V[k:k + length] += x[:length]
        for delay, gain in [(0.058, 0.037), (0.11, 0.019), (0.167, 0.012)]:
            k2 = int(R * (st + delay))
            length2 = min(N - k2, len(x))
            if length2 > 0:
                V[k2:k2 + length2] += x[:length2] * gain

    B, sr_b = sf.read(MAKE / '配乐.wav')
    W, sr_w = sf.read(MAKE / '环境.wav')
    if sr_b != R or sr_w != R:
        raise RuntimeError('原配乐或环境声采样率不是 24000')
    B = B.astype('float32')[:N]
    W = W.astype('float32')[:N]
    if len(B) < N:
        B = np.pad(B, (0, N - len(B)))
    if len(W) < N:
        W = np.pad(W, (0, N - len(W)))

    duck = 1 - 0.46 * np.clip(uniform_filter1d(np.abs(V), int(R * 0.32)) * 17, 0, 1)
    left = V + W + B * duck
    right = V + np.roll(W, 478) + np.roll(B, 166) * duck
    mix = np.stack([left, right], axis=-1)
    mix = np.tanh(mix * 1.58) * 0.955
    head = min(1700, len(mix))
    tail = min(int(R * 1.37), len(mix))
    mix[:head] *= np.linspace(0, 1, head)[:, None]
    mix[-tail:] *= np.linspace(1, 0, tail)[:, None]

    sf.write(OUT / '人声_vivid.wav', V, R, subtype='PCM_24')
    sf.write(OUT / '混音_vivid.wav', mix, R, subtype='PCM_24')

    ff = imageio_ffmpeg.get_ffmpeg_exe()
    original = EP / '成片' / '01 空船之喻.mp4'
    final_video = EP / '成片' / '01 空船之喻·生动配音.mp4'
    preview = EP / '手机试看·生动配音.mp4'
    mixed = OUT / '混音_vivid.wav'

    subprocess.run([
        ff, '-y', '-loglevel', 'error',
        '-i', str(original), '-i', str(mixed),
        '-map', '0:v:0', '-map', '1:a:0',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
        '-movflags', '+faststart', '-shortest',
        '-metadata', 'title=一日一庄子 · 空船之喻（第三声·生动配音版）',
        str(final_video),
    ], check=True)

    subprocess.run([
        ff, '-y', '-loglevel', 'error',
        '-i', str(final_video), '-vf', 'scale=540:960',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23',
        '-c:a', 'aac', '-b:a', '128k', '-ar', '48000',
        '-movflags', '+faststart', str(preview),
    ], check=True)

    print('final:', final_video, final_video.stat().st_size)
    print('preview:', preview, preview.stat().st_size)


if __name__ == '__main__':
    asyncio.run(main())

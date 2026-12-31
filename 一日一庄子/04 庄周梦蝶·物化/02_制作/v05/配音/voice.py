# -*- coding: utf-8 -*-
"""第四集《庄周梦蝶》v05 分句 TTS：edge-tts 云希，按配音时间表缓存生成。"""
from pathlib import Path
import os, asyncio, json, sys, re, hashlib
import soundfile as sf

D = Path(__file__).resolve().parent
os.chdir(D)
sys.path.append(r'D:\wxl\视频分析\xmfilm\deps')
import edge_tts

CACHE = D / '分句'
CACHE.mkdir(exist_ok=True)
SCHED = D.parents[2] / '03_成片' / '04 庄周梦蝶_v05·配音时间表.txt'

def tsec(s):
    h, m, rest = s.split(':')
    sec, ms = rest.split(',')
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

def clean(s):
    s = s.strip()
    for ch in '「」“”《》""':
        s = s.replace(ch, '')
    return s

# 解析时间表：跳过片头说明与片尾题字行
raw = []
for line in SCHED.read_text('utf8').splitlines():
    m = re.match(r'(\d\d:\d\d:\d\d,\d{3})\s*[–—-]\s*(\d\d:\d\d:\d\d,\d{3})\s+(.+)', line.strip())
    if not m:
        continue
    a, b, text = m.group(1), m.group(2), m.group(3)
    if '【' in text and '无口播' in text:
        continue
    raw.append((tsec(a), tsec(b), text))

# 语气分层：soft 放慢放暖；dense 略提速；其余默认沉静语速
soft = {4, 8, 17, 20, 21, 24, 25, 26, 29, 30, 33, 41, 43, 46, 47, 52, 53, 55, 57, 58, 59, 60}
dense = {2, 9, 10, 12, 13, 15, 19, 23, 28, 32, 36, 42, 48, 49, 51, 54, 56}
override = {45: (-3, -1)}  # 软段里略超槽位，单独提速

VOICE = 'zh-CN-YunxiNeural'
lines = []
for i, (a, b, text) in enumerate(raw, 1):
    spoken = clean(text)
    if i in override:
        rate, pitch = override[i]
    elif i in soft:
        rate, pitch = -9, -3
    elif i in dense:
        rate, pitch = 0, 0
    else:
        rate, pitch = -5, -1
    h = hashlib.sha1(f'{spoken}{VOICE}{rate}{pitch}'.encode()).hexdigest()[:7]
    p = CACHE / f'{i:02}_{h}.mp3'
    lines.append([i, a, b, text, spoken, rate, pitch, VOICE, p.name])

async def gen(row):
    i, a, b, text, spoken, rate, pitch, v, name = row
    p = CACHE / name
    if p.exists():
        return
    async with sem:
        for k in range(4):
            try:
                data = bytearray(); marks = []
                async for z in edge_tts.Communicate(
                        spoken, voice=v, rate=f'{int(rate):+d}%',
                        pitch=f'{pitch:+}Hz', boundary='WordBoundary').stream():
                    if z['type'] == 'audio':
                        data.extend(z['data'])
                    if z['type'] == 'WordBoundary':
                        marks.append([z['text'], z['offset'] / 1e7, z['duration'] / 1e7])
                assert len(data) > 1150 and marks, (i, len(data))
                p.with_suffix('.json').write_text(json.dumps(marks, ensure_ascii=False), 'utf8')
                p.write_bytes(data)
                print(i, round(sf.info(p).duration, 2), spoken, flush=True)
                return
            except Exception as e:
                print('ERR', i, str(e)[:120])
                await asyncio.sleep(1.4 + k)

async def main():
    global sem
    sem = asyncio.Semaphore(3)
    await asyncio.gather(*(gen(x) for x in lines))
    (D / '配音配置.json').write_text(json.dumps(lines, ensure_ascii=False), 'utf8')
    print('lines:', len(lines))

if __name__ == '__main__':
    asyncio.run(main())

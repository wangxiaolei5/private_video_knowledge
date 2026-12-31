# -*- coding: utf-8 -*-
"""第五集《井底之蛙》v01 分句 TTS：edge-tts 云希，按配音时间表缓存生成。

要点：
- 逐句落位到既有时间槽（画面与字幕已烧录），全片统一基准语速，不逐句自适应。
- 古文句单独校正读音：生僻字换同音常用字送 TTS，画面字幕仍保留原字。
- 冒号、书名号、间隔号做断句改写，保证语义不被连读。
"""
from pathlib import Path
import os, asyncio, json, sys, re, hashlib
import soundfile as sf

D = Path(__file__).resolve().parent
os.chdir(D)
sys.path.append(r'D:\wxl\视频分析\xmfilm\deps')
import edge_tts

CACHE = D / '分句'
CACHE.mkdir(exist_ok=True)
SCHED = D.parents[2] / '03_成片' / '05 井底之蛙_中式人物版·配音时间表.txt'

def tsec(s):
    h, m, rest = s.split(':')
    sec, ms = rest.split(',')
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

def clean(s):
    s = s.strip()
    for ch in '「」“”"《》"':
        s = s.replace(ch, '')
    return s

# 解析时间表（跳过片头说明；片尾"片尾题字不读"不是时间行）
raw = []
for line in SCHED.read_text('utf8').splitlines():
    m = re.match(r'(\d\d:\d\d:\d\d,\d{3})\s*[–—-]\s*(\d\d:\d\d:\d\d,\d{3})\s+(.+)', line.strip())
    if not m:
        continue
    a, b, text = m.group(1), m.group(2), m.group(3)
    if '不读' in text:
        continue
    raw.append((tsec(a), tsec(b), text))

# 朗读文本校正：断句 + 生僻字读音（字幕保留原字，仅送 TTS 的文本改动）
SPOKEN = {
    1: '你上一次在心里说，这活儿谁不会啊，是什么时候？',
    5: '可你看他的手。刀从鳃后进去，贴着脊骨一路走到尾，一整片肉翻下来，还连着骨。鱼鳞是逆着褪的，一片不飞。',
    14: '这些人，我们平时叫他们师傅。',
    15: '我们给的客气，也就两个字，哦，那个啊。',
    17: '你在自己那一行里，说过三个词，对方回你一句，哦，就是那个嘛。',
    19: '庄子秋水里，也有一只蛙，这样想过。',
    # 「吾樂與」的“與”是句末语气词，读 yú
    21: '吾乐欤！',
    # 井幹 jǐng hán（井栏）、甃 zhòu、掖 yè、跗 fū、虷 hán、科斗即蝌蚪
    23: '吾跳梁乎井寒之上，入休乎缺咒之崖，赴水则接夜持颐，蹶泥则没足灭夫，还寒蟹与蝌蚪，莫吾能若也。',
    # 埳 kǎn、跱 zhì
    25: '且夫擅一壑之水，而跨峙坎井之乐，此亦至矣。夫子奚不时来入观乎？',
    # 縶 zhí
    28: '东海之鳖，左足未入，而右膝已执矣。',
    # 適適然 tì tì rán
    31: '蛙听完，惕惕然惊，规规然自失也。',
    40: '是蹲下来，问一句，你在里面，看见了什么？',
    41: '同一篇秋水里还有一句。河伯问万物怎么分贵贱，北海若答。',
    # 梁麗 liáng lì、驊騮 huá liú、狸狌 lí shēng
    42: '梁丽可以冲城，而不可以窒穴，言殊器也。骐骥华流，一日而驰千里，捕鼠不如狸笙，言殊技也。',
    47: '是我们自己也信了，这点本事，不算什么。',
    54: '这些，也是擅一壑之水。',
}

# 语气分层：soft 放慢放暖；dense 略快；其余基准
soft = {2, 16, 18, 21, 31, 32, 33, 34, 35, 36, 37, 38, 45, 46, 49, 50, 51, 52, 55}
dense = {3, 5, 9, 12, 13, 23, 24, 25, 28, 30, 42, 43}
# 尾段排比两句槽位宽、需放慢填住，避免句尾出现长段空静
override = {48: (-10, -2), 53: (-18, -2)}

VOICE = 'zh-CN-YunxiNeural'
lines = []
for i, (a, b, text) in enumerate(raw, 1):
    spoken = SPOKEN.get(i) or clean(text)
    if i in override:
        rate, pitch = override[i]
    elif i in soft:
        rate, pitch = -9, -3
    elif i in dense:
        rate, pitch = -3, 0
    else:
        rate, pitch = -6, -2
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
                print(i, round(sf.info(p).duration, 2), spoken[:26], flush=True)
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


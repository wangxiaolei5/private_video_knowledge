# -*- coding: utf-8 -*-
"""第3集《濠梁之上》配音：分句 TTS 生成（edge-tts，沿用第2集音色/处理参数）。"""
from pathlib import Path
import os, asyncio, json, sys, hashlib, re
import soundfile as sf
D=Path(__file__).resolve().parent
os.chdir(D)
sys.path.append(str(D.parents[2]/'xmfilm/deps'))
import edge_tts

cache=D/'分句'; cache.mkdir(exist_ok=True)
def han(s): return re.sub(r'[^\u4e00-\u9fff]','',s)

# 节奏.txt 原始行（start, 字幕文本，/ 分段）
raw=[
(0.00,'你有没有过一句话到了嘴边，/又咽回去的时候？'),
(5.00,'不是不想解释，/是心里算了算：/说了，大概也没人懂。'),
(10.80,'那种"算了"的沉默，/其实比辩解还累。'),
(15.50,'我们总以为，被人理解，/得把自己剖开，/让对方一点点看清。'),
(20.25,'可旁人眼里的你，/和你自己心里的你，/常常是两个人。'),
(24.75,'两千多年前，/庄子和惠子在濠水桥上。'),
(28.50,'白儵鱼游来游去，/从容自在。'),
(31.40,'庄子看了一会儿，说：'),
(33.75,'「鯈鱼出游从容，/是鱼乐也。」'),
(36.75,'惠子马上反问：'),
(38.25,'「子非鱼，安知鱼之乐？」'),
(40.60,'你不是鱼，/怎么知道它快乐？'),
(43.25,'庄子回：'),
(44.25,'「子非我，/安知我不知鱼之乐？」'),
(47.50,'你不是我，/怎么知道我不知道？'),
(50.40,'惠子说：'),
(51.40,'「我非子，固不知子矣。/子固非鱼也，/子之不知鱼之乐，全矣！」'),
(58.00,'庄子没有再辩，只说：'),
(60.15,'「请循其本……/我知之濠上也。」'),
(63.25,'我是在这桥上知道的。'),
(66.00,'争到最后，/庄子其实也没能证明鱼快乐。'),
(69.90,'他只是把自己的从容，/映在了那条鱼身上。'),
(74.45,'你看，我们看见的世界，/往往是自己心境的样子。'),
(79.45,'心里紧绷的人，/看谁都像在硬撑；'),
(82.65,'心里松快的人，/连鱼游过都觉得自在。'),
(86.75,'你对一个人的判断，/有多少是他本来的样子，'),
(91.10,'又有多少，/是你心里的天气？'),
(94.15,'所以再看那些/旁人看不懂的选择：'),
(97.05,'他不结婚也好，/一个人住也好，'),
(99.55,'走了条让人觉得亏的路也好。'),
(102.10,'你看见的只是他的游姿，/他的心情与自在，/在桥这头看不全。'),
(107.10,'而你自己那份没被接住的/松弛、欢喜，或是委屈，/不必谁点头，/它也是真的。'),
(113.65,'濠梁上两人到最后也没说服谁。'),
(116.45,'可千年之后，/我们还记得那条从容的鱼。'),
(119.95,'有些懂得，不是证明出来的；'),
(122.50,'有些目光，照见的其实是自己。'),
]

# 每句语速 rate(%) 与音高 pitch(Hz)，依据时间槽密度与语气；24–32 为情绪段，放慢、放暖、留停顿
rate=[-3,-5,-7, 0, 0,-3,-3,-5,-3,-3,-5,-3,-7,-5,-3,-7, 4,-3,-5,-5,
      -3,-3,-3,-7,-9,-9,-8,-3, 0,-3, 4, 2, 0, 5, 0,-3]
pitch=[ 1, 0,-4,-3,-3,-4,-3,-4, 0,-3, 2,-2,-4, 0,-2,-4,-1,-4, 0,-4,
       -3,-5,-3,-1,-1,-2,-6,-3,-3,-3,-4,-7,-4,-5,-6,-7]

# 情绪段口播停顿（仅念白串加入，字幕仍用原文）
spoken_over={
24:'心里紧绷的人……看谁都像在硬撑；',
25:'心里松快的人……连鱼游过都觉得自在。',
26:'你对一个人的判断……有多少是他本来的样子，',
27:'又有多少……是你心里的天气？',
32:'而你自己那份没被接住的松弛、欢喜，或是委屈，不必谁点头……它也是真的。',
}

VOICE='zh-CN-YunxiNeural'
lines=[]
for i,((a,t),r,pc) in enumerate(zip(raw,rate,pitch),1):
    if i in spoken_over:
        s=spoken_over[i]
    else:
        s=t.replace('/','').replace('《','').replace('》','').replace('「','').replace('」','')
        s=s.replace('“','').replace('”','').replace(chr(34),'').replace(chr(39),'').replace('——','。')
        s=s.replace('儵','鲦').replace('鯈','鲦')  # 生僻鱼名按通行读音处理
    h=hashlib.sha1(f'{s}{VOICE}{r}{pc}'.encode()).hexdigest()[:7]
    p=cache/f'{i:02}_{h}.mp3'
    lines.append((i,a,t,s,r,pc,VOICE,p))

async def gen(row):
    i,a,t,s,r,pc,v,p=row
    if p.exists(): return
    async with sem:
        for k in range(4):
            try:
                data=bytearray(); marks=[]
                async for z in edge_tts.Communicate(s,voice=v,rate=f'{int(r):+d}%',
                        pitch=f'{pc:+}Hz',boundary='WordBoundary').stream():
                    if z['type']=='audio': data.extend(z['data'])
                    if z['type']=='WordBoundary': marks.append([z['text'],z['offset']/1e7,z['duration']/1e7])
                assert len(data)>1150 and marks, (i,len(data))
                p.with_suffix('.json').write_text(json.dumps(marks,ensure_ascii=False),'utf8')
                p.write_bytes(data)
                print(i,round(sf.info(p).duration,2),s,flush=True); return
            except Exception as e:
                print('ERR',i,str(e)[:120]); await asyncio.sleep(1.4+k)

async def main():
    global sem
    sem=asyncio.Semaphore(3)
    await asyncio.gather(*(gen(x) for x in lines))
    (D/'配音配置.json').write_text(json.dumps(
        [[i,a,t,s,r,pc,v,p.name] for i,a,t,s,r,pc,v,p in lines],ensure_ascii=False),'utf8')

if __name__=='__main__':
    asyncio.run(main())

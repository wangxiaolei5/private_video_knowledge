import json,zipfile,re
from pathlib import Path
m=json.loads(Path('时间轴.json').read_text('utf8'))
L=m['lines']
out=Path('..')
def time(t):
 u=round(t*1000)
 return f'00:{u//60000:02}:{u//1000%60:02},{u%1000:03}'
def timing(k,t):
 return f'{k}\n{time(t[0])} --> {time(t[1])}\n{t[3]}'
def save(n,s):
 (out/n).write_text(s+'\n',encoding='utf-8-sig')
ss=[1,2,4,6,8,10,13,14,19,23,25,27,30,32,35,39,43,46,51,55,59,63,65]
shots=json.loads(Path('镜头说明.json').read_text('utf8'))['shots']
parts=[];rows=[]
for j,(b,e) in enumerate(zip(ss,ss[1:])):
 txt=''.join(l[3] for l in L[b-1:e-1])
 parts.append(txt)
 t=L[b-1][0];u=L[e-2][1];v=L[e-1][0] if e<=64 else 4264/25
 rows.append(f'{j+1:02}　{shots[j]["title"]}　｜　{time(t)[3:]} → {time(u)[3:]}　｜　朗读约 {u-t:.2f} 秒，段后留 {v-u:.2f} 秒\n{txt}')
save('配音稿·纯文本.txt','\n\n'.join(parts))
save('配音稿·逐句定时.srt','\n\n'.join(timing(j,r) for j,r in enumerate(L,1)))
save('配音稿·分镜与停顿.txt','''经络就在身边　｜　序章配音指引
只朗读各段正文。若用软件直接合成整篇，请选「配音稿·纯文本.txt」。支持带时间码导入时，优先用「配音稿·逐句定时.srt」，共 64 句。配音软件的默认语速不同，建议按时间码分句对齐。画面里的字幕已排版，无需再叠加一层。

总时长 02:50.560。首句从 00:00.140 开始，最后一句在 02:48.366 左右收住，留约 2.19 秒余韵。
语气自然、像和朋友聊天。开场“人活一口气”说完略停。“补的到底是什么”“凭什么这样判断”保留好奇，古文逐字读清。鼻塞一段放轻语气。“一个都没有”后留白，再引出大拇指。最后一句语气收稳。
读音请留意　黄芪 huáng qí、人参 rén shēn、灵枢 líng shū、经隧 jīng suì、濡 rú、脏腑 zàng fǔ、鼻塞 bí sè、睡不着 shuì bù zháo、手太阴肺经 shǒu tài yīn fèi jīng。

'''+ '\n\n'.join(rows))
assert len(L)==64 and len(parts)==22
assert all(v[1]<=w[0] for v,w in zip(L,L[1:]))
def norm(t):return ''.join(re.findall('[一-鿿]',t))
assert norm(''.join(parts))==norm(''.join(i[2] for i in m['subs']))
files=[out/x for x in ['配音稿·纯文本.txt','配音稿·逐句定时.srt','配音稿·分镜与停顿.txt','序章 人活一口气，补的到底是什么.srt']]
with zipfile.ZipFile(out/'序章·配音资料.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.name)
with zipfile.ZipFile(out/'序章·配音资料.zip') as z:assert z.testzip() is None
print('64 lines match 77 captions, 22 shots',len(norm(''.join(parts))))

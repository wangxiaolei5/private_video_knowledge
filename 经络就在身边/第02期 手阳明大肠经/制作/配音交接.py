from 节奏 import *
import csv,shutil,zipfile
dest=out/'配音交接';aux=dest/'剪辑参考';parts=dest/'分段纯文本'
for q in [dest,aux,parts]:q.mkdir(exist_ok=True)
original=next((D.parents[2]/'创作知识库/05 项目/经络科普').glob('07 *v4.md')).read_text('utf-8-sig')
assert re.findall(r'^\*\*S\d+\*\*　(.+)$',original,re.M)==lines and len(lines)==55
cues=json.loads(read('字幕.json'))
assert len(cues)==103
cn=lambda t:re.sub(r'[^一-龥]','',t)
def write(p,t,bom=False):p.write_text(t.rstrip()+'\n',encoding='utf-8-sig' if bom else 'utf8')
def time(t):return stamp(t)[3:].replace(',','.')
tips={2:'“另一条线”轻轻带出',4:'疑问，稍停',6:'“表里”放慢半拍',8:'肘 zhǒu；腋下 yè xià',9:'像邀请观众一起做动作',11:'食指指尖 shí zhǐ zhǐ jiān；上臂 shàng bì',14:'收慢，留一点余韵',16:'属 shǔ；络 luò',17:'属 shǔ；络 luò',18:'属 shǔ；联络 lián luò',19:'钥匙 yào shi',23:'放慢半拍',25:'起于 qǐ yú，食指指尖 shí zhǐ zhǐ jiān；商阳 shāng yáng',26:'拇指 mǔ zhǐ；合谷 hé gǔ',27:'阳溪 yáng xī',28:'屈 qū；曲池 qū chí',29:'上臂 shàng bì；肩髃 jiān yú',30:'缺盆 quē pén',31:'络肺 luò fèi，下膈 xià gé，属大肠 shǔ dà cháng',32:'颈 jǐng；面颊 miàn jiá',33:'人中 rén zhōng；在破折号处短停',34:'迎香 yíng xiāng',35:'穴 xué',37:'秋燥 qiū zào',41:'转为平稳、郑重的语气',42:'最晚 02:45 停声，静至 02:47',43:'抗凝 kàng níng；最晚 02:52 停声，静至 02:54',45:'列缺 liè quē；太渊 tài yuān；尺泽 chǐ zé',46:'鼻塞 bí sè；头发沉读 tóu fā chén；合谷 hé gǔ；迎香 yíng xiāng',47:'指腹 zhǐ fù；酸胀 suān zhàng',48:'迎香 yíng xiāng；搓 cuō',51:'“地图”和“药”各稍作强调',54:'放慢半拍',55:'语气轻收，不补结束语'}
raw=[];sub=[];rows=[];prev=0
for i,line in enumerate(lines,1):
 cc=[(a,b,t) for a,b,t,n in cues if n==i]
 assert cn(''.join(x[2] for x in cc))==cn(line)
 a,b=cc[0][0],cc[-1][1]
 assert prev<=a<b<=230
 prev=b
 shots=[j for j,r in enumerate(board,1) if i in [int(z) for z in re.findall(r'S(\d+)',r[4])]]
 ids=' / '.join(slug(j) for j in shots)
 raw.append((a,b,line))
 sub.append(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}')
 rows.append([f'S{i:02d}',ids,time(a),time(b),round(b-a,3),line,tips.get(i,'')])
assert raw[41][1]<=165 and raw[42][0]>=167 and raw[42][1]<=172 and raw[43][0]>=174
write(dest/'配音稿·逐句定时.srt','\n\n'.join(sub),True)
write(dest/'配音稿·纯文本.txt','\n'.join(lines))
with (aux/'55句时间码与读音.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['句号','对应镜号','开始（分秒）','结束（分秒）','可用秒数','配音原文','读音与提示（不读）']);w.writerows(rows)
shutil.copyfile(out/'02 手阳明大肠经.srt',aux/'画面字幕·103条·仅核对.srt')
scene=['同一个指尖，另一条线','把手翻过来','各留一把钥匙','从食指到鼻旁','秋冬','按揉前的提醒与示意','日常照护','下一期']
doc=['第 02 期　手阳明大肠经｜录音参考，不导入朗读软件','时间与画面一致。中括号内为导演提示，无需朗读。','建议用自然的普通话科普讲述，像在桌前带观众边读边找。问句留一点悬念，穴名逐个念清。']
for j,r in enumerate(board,1):
 a,b=T[j-1:j+1]
 if slug(j).endswith('001'):doc.extend(['',scene[int(r[2][-1])-1]])
 doc.append(f'{slug(j)}  {stamp(a)[3:]} — {stamp(b)[3:]}')
 for i in map(int,re.findall(r'S(\d+)',r[4])):
  if j==35:doc.append('  [接 S38 后半句，整句只读一次]');continue
  doc.append('  S%02d  '%i+lines[i-1]+(f'  [{tips[i]}]' if i in tips else ''))
write(aux/'配音稿·分镜与读音.txt','\n'.join(doc),True)
ranges=[(1,6),(7,10),(11,14),(15,18),(19,23),(24,28),(29,31),(32,35),(36,38),(39,40),(41,42),(43,43),(44,46),(47,49),(50,52),(53,55)]
segments=[];timings=['各段使用成片绝对时间，起点从视频开头算。导入各段文件后对齐起点，不要把音频直接首尾拼接。','']
for k,(i,j) in enumerate(ranges,1):
 text=''.join(lines[i-1:j])
 a,b=raw[i-1][0],raw[j-1][1]
 name=f'{k:02d} S{i:02d}–S{j:02d}.txt' if i!=j else f'{k:02d} S{i:02d}.txt'
 write(parts/name,text)
 segments.append(dict(seg=k,start=round(a,3),end=round(b,3),dur=round(b-a,3),chars=len(cn(text)),cues=list(range(i,j+1)),text=text))
 timings.append(f'{name[:-4]:17}  {time(a)} — {time(b)}  （{b-a:.2f} 秒）')
assert ''.join(q['text'] for q in segments)==''.join(lines)
write(aux/'segments.json',json.dumps(segments,ensure_ascii=False,indent=1))
write(aux/'16段起止时间.txt','\n'.join(timings),True)
write(dest/'00 使用说明.txt','''《经络就在身边》 第 02 期  手阳明大肠经
一只手翻过来，就是另一条经

一、配音软件支持按 SRT 生成语音
先导入“配音稿·逐句定时.srt”，共 55 句。时间对应当前 03:50 成片。选择保留原时间轴和句间空白。关闭自动删除静音。若某句超时，单独调节该句语速。

二、配音软件只收文字
“配音稿·纯文本.txt”可以直接粘贴。每行一句，只有 v4 正文。生成整篇时软件可能自行改变节奏。需要准确对齐，可改用“分段纯文本”中的 16 个文件，按“剪辑参考”里的“16段起止时间.txt”摆放，再用逐句 SRT 对齐。

三、合成
导入“02 手阳明大肠经·无旁白底片.mp4”。画面已经带字幕，音轨只含原配乐和音效。把新配音放在独立音轨上，避免再叠加字幕和配乐。若需要单独调节底声，先静音视频，再铺“剪辑参考”中的配乐与音效 WAV。两者只选一个。

四、检查
02:45–02:47 和 02:52–02:54 各留两秒静场。最后一句“下一期，讲上牙。”结束后保留片尾。建议导出从 00:00 起、总长 03:50 的纯人声 WAV，48 kHz，不带背景声，文件名可用“旁白配音_第02期.wav”。
如需复核，参考“55句时间码与读音.csv”。“画面字幕·103条”按画面断行，仅供核对。''',True)
print('verified',len(raw),len(cues),len(segments),[time(raw[i-1][0]) for i in [42,43,44]])

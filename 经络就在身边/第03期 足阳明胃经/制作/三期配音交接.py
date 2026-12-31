from 三期台本 import *
import zipfile,io,csv
folder=out/'配音交接'
parts=folder/'分段纯文本'
refs=folder/'剪辑参考'
for f in [folder,parts,refs]:f.mkdir(exist_ok=True)
guide={
6:'脉 mài。书名与画面题字不读，頞读 è。',7:'穴 xué',9:'承泣 chéng qì',10:'四白 sì bái，眶下孔 kuàng xià kǒng，处 chù',11:'上齿 shàng chǐ',12:'地仓 dì cāng',13:'下颌角 xià hé jiǎo，颊车 jiá chē，腮 sāi',14:'耳屏 ěr píng，头维 tóu wéi，发际 fà jì',17:'人迎 rén yíng，水突 shuǐ tū，气舍 qì shè',18:'缺盆 quē pén，锁骨 suǒ gǔ',19:'膈 gé，属胃 shǔ wèi，络脾 luò pí',20:'属胃 shǔ wèi，络脾 luò pí',22:'屋翳 wū yì，膺窗 yīng chuāng，乳根 rǔ gēn',23:'承满 chéng mǎn，太乙 tài yǐ，滑肉门 huá ròu mén',25:'天枢 tiān shū，脐旁 qí páng，腹股沟 fù gǔ gōu',27:'和 hé，卧 wò',29:'髀关 bì guān，伏兔 fú tù',30:'梁丘 liáng qiū',31:'犊鼻 dú bí，膝 xī，足三里 zú sān lǐ',32:'上巨虚 shàng jù xū，条口 tiáo kǒu',33:'丰隆 fēng lóng，解溪 jiě xī',34:'冲阳 chōng yáng，陷谷 xiàn gǔ，内庭 nèi tíng，厉兑 lì duì',37:'中脘 zhōng wǎn，任脉 rèn mài',38:'解剖 jiě pōu',43:'五脏 wǔ zàng，禀 bǐng',44:'语气平稳，引用古语，不渲染危机。',45:'后天之本 hòu tiān zhī běn',49:'髀关 bì guān，厉兑 lì duì',50:'脾经 pí jīng',51:'注意紧凑，分句间只略停。',52:'收音干净，不拖尾。'}
spans=[(1,5,'清晨的疑问'),(6,8,'从哪儿开始'),(9,12,'眼下到口角'),(13,15,'下颌到额角'),(16,18,'颈前与缺盆'),(19,21,'属胃络脾'),(22,25,'胸腹两列'),(26,27,'腹胀与睡眠'),(28,30,'大腿与膝上'),(31,33,'从膝到踝'),(34,35,'足背到第二趾'),(36,39,'中脘与经络'),(40,41,'就医提示'),(42,44,'古人谈胃气'),(45,47,'后天之本'),(48,49,'回看下肢'),(50,52,'下期预告')]
def plain(i,j):return '\n'.join(words[k] for k in range(i,j+1))+'\n'
save(folder/'配音稿·纯文本.txt',plain(1,52),False)
save(folder/'配音稿·逐句定时.srt',srt(timed.values()))
save(refs/'画面字幕·80条.srt',srt(subs))
marks=[];inf=[];buf=io.StringIO(newline='');writer=csv.writer(buf)
writer.writerow(['音频段','镜号','句号','入点','出点','时长（秒）','汉字每秒','朗读内容','读音与提示（勿读）'])
for no,(first,last,title) in enumerate(spans,1):
 stem=f'{no:02d}_{title}'
 save(parts/(stem+'.txt'),plain(first,last),False)
 start=board[sn[first]]['start'];end=board[sn[last]]['end']
 inf.append(f'\n{no:02d}  {title}    {stamp(start)[3:8]} — {stamp(end)[3:8]}    {end-start} 秒')
 marks.append(dict(id=no,name=stem,start=start,end=end,lines=[]))
 for i in range(first,last+1):
  x,y,s=timed[i]
  inf.append(f'SH{sn[i]:02}  S{i:02}   {stamp(x)[3:]} — {stamp(y)[3:]}   {y-x:.2f} 秒\n{s}')
  if i in guide:inf.append('　　'+guide[i])
  writer.writerow([stem,f'SH{sn[i]:02}',f'S{i:02}',stamp(x),stamp(y),round(y-x,3),round(len(flat(s))/(y-x),1),s,guide.get(i,'')])
  marks[-1]['lines'].append(dict(id=i,shot=sn[i],startFrame=round(x*24),endFrame=round(y*24),text=s))
save(refs/'逐句时间与读音.csv',buf.getvalue())
save(refs/'segments.json',json.dumps(dict(fps=24,frames=4896,segments=marks),indent=2,ensure_ascii=False),False)
save(folder/'分镜与读音·勿直接朗读.txt','第 03 期  足阳明胃经  /  录音对照表\n时间为成片绝对时间。每段标题行是画面范围，句号行是建议发声范围。\n'+'\n'.join(inf)+'\n\n画面提示词补充  巨髎 jù liáo，阴市 yīn shì，頞 è，髌底 bìn dǐ。\n')
save(folder/'使用说明.txt','''经络就在身边  ·  第 03 期  足阳明胃经
从眼睛下面，走到第二个脚趾   /   03:24   /   24 帧每秒

首选导入「配音稿·逐句定时.srt」，选择普通话单人讲述，按每句的时间范围合成。时间码是根据分镜预排的，尚未用真人或合成声音校对。输出整轨时请保留片头 0.25 秒的留白，音频文件从视频零点对齐。

只能导入文字时，可以用「配音稿·纯文本.txt」试音，正式配音建议用「分段纯文本」内 17 份文稿分开生成。每段第一句按「分镜与读音」中的首句入点放置。序号、读音、引文出处、角标、说明都不需要念。剪辑参考中的表格可查逐句时长。画面已有字幕，80 条字幕文件仅供剪辑参考，请勿再叠加。

声音建议
温和、清晰，像在和身边人讲一次翻书的发现。开头给三个生活片段各留一点空隙，“胃经堵了”读出疑问。“胃，才是它的家”稍停再落音。讲穴位时把字念清，讲就医提示时语气平实。引用古语时避免夸张。普通话多音字请在软件的读音设置里调整。

时间重点
00:19–00:25、01:26–01:32、02:14–02:20 穴名密集。先试听，缩短句内的自动停顿，避免整轨加速。
03:19–03:24 片尾共三句，约每秒六字。可先将末段连读，保持原文。若仍然过快，可另选短收尾“下期讲脾经，和胃经一表一里。”短收尾未写进主稿，选用时需同步更换末镜字幕。
如软件支持，导出 48 kHz、单声道、WAV，关闭软件附加的音乐、提示音和自动片尾。分段交付时使用原文件序号便于排序。

版本
采用第 11 号分镜表的精简口播，按第 12 号表配图。S04 用疑问语气，S10 将固定距离改为“眶下孔处”。正片为中医循行示意，不作取穴与诊疗依据，发布前建议由中医针灸专业人员复核穴位及医学表述。
''')
assert len(subs)==80 and len(marks)==17
assert ''.join(p.read_text('utf8') for p in sorted(parts.glob('*.txt')))==plain(1,52)
assert all(flat(''.join(v for a,b,v,k in subs if k==i))==flat(words[i]) for i in timed)
for p,rows in [(folder/'配音稿·逐句定时.srt',timed.values()),(refs/'画面字幕·80条.srt',subs)]:
 entries=p.read_text('utf-8-sig').strip().split('\n\n')
 assert len(entries)==len(rows)
 prev=0
 for r,(block,(x,y,s,*_)) in enumerate(zip(entries,rows),1):
  assert block.splitlines()==[str(r),stamp(x)+' --> '+stamp(y),s] and x>=prev and y>x and y<=204
  prev=y
pack=out/'第03期 足阳明胃经·配音交接.zip'
with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(folder.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(folder))
with zipfile.ZipFile(pack) as z:
 assert z.testzip()==None
 print('校验通过',len(z.namelist()),'个文件')

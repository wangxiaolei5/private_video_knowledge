from split import *
from motion import *
import base64,io,html,zipfile
from datetime import timedelta
wik='https://zh.wikisource.org/zh-hans/太乙金華宗旨'
other='https://github.com/daizhige-org/daizhigev20/blob/data/道藏/藏外/太乙金华宗旨.md'
def stamp(t):
 x=round(t);return f'{x//60:02d}:{x%60:02d}'
def logo():
 im=Image.new('RGBA',(918,176));d=ImageDraw.Draw(im)
 words(d,459,87,book,145,'#052f21','brush',6)
 f=io.BytesIO();im.save(f,format='PNG')
 return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
chap=['','第一章','第二章','第三章','第四章','第五至七章','第八章','第九至十章','第十一至十三章']
intro='旧题吕洞宾。按十三章本编为八集，保留正文顺序。讲解按段意译，长段拆读，个别前后呼应的句子合讲。各集引子、收束、小标题和生活举例为本次讲读所加。'
notes='原文取维基文库简体显示本，参看殆知阁电子本。电子文本有讹字，未据刻本逐字校勘。原文栏保留底本用字，影片中的竖排页为重排节选。讲读中按文意把“百曰”读作“百日”，“干宫”读作“乾宫”，“六恨”按下文作“六根”。第十章夹注的“传送识”，解说沿用通常的“末那识”称谓。第八章“还辨见”相关讨论实见第十章。'.replace('第八章“还辨见”相关讨论实见第十章。','')
safe='书中关于人体、呼吸、丹药、证验与神异的表述属于传统文献观点，仅供文化阅读。请勿强行调息、闭气或据此替代诊疗。'
md=['# 《太乙金华宗旨》　原文与白话对照\n',intro+'\n',notes+'\n',safe+'\n',f'[维基文库](https://zh.wikisource.org/w/index.php?oldid=7367527)　[殆知阁]({other})\n']
measured=json.loads(Path('../抖音发布材料/核对/plan.json').read_bytes())['episodes']
data=[];play=['#EXTM3U'];used=set(heroart[1:]);entries=0
summary=[book+'　十三章白话讲读　金绿版','',intro,'打开同目录的《太乙金华宗旨·全书讲读.html》即可选集、连播、倍速、检索和点击段落定位。视频已带中文字幕，独立字幕供剪辑使用。移动播放页请保留同级 MP4 和同名 JPG。','']
for n in range(1,9):
 d=json.loads(Path(f'render/{n:02d}.json').read_bytes());ps=[];d['end']=measured[n-1]['seconds']
 assert [list(a) for a in rows(n)]==d['rows']
 ss=segments(n);items=script(n)
 assert len(ss)==len(items)==len(d['marks'])-1
 assert ''.join(ss)==''.join(p for ch in groups[n] for p in src[ch][1:])
 used.update(sc[4] for sc in scenes(n,d))
 md.append(f"## 第{nums[n]}集　{titles[n]}　{stamp(d['end'])}\n")
 last=0
 for i,((k,h,q,t),orig) in enumerate(zip(items,ss),1):
  sec=d['marks'][i]
  if k=='0':
   hint='讲读引子' if i==1 else '讲读收束'
  else:
   a,b=map(int,k.split('.'))
   hint=f'第{nums[a]}章　原文第{b}段'
   if a==10 and b==2:hint+='　见性与能见的辨析请与前后段连读'
   if last!=a:md.append('### '+src[a][0].replace('百曰','百日')+'\n')
   last=a;entries+=1
  md.append(f"#### {stamp(sec)}　{h}　·　{hint}\n")
  if orig:md.append('> '+orig.strip().replace('\n','  \n> ')+'\n')
  md.append(t+'\n')
  ps.append(dict(time=sec,head=h,txt=t,src=orig.strip(),note=hint))
 ep=dict(title=titles[n],num=nums[n],volume=chap[n],id=n,media=fn(n),total=stamp(d['end']),dur=d['end'],passages=ps,subtitle=subs[n],scan=wik+'#'+src[groups[n][0]][0].replace(' ','_'))
 data.append(ep)
 summary.append(f"{fn(n)}　{chap[n]}　{ep['total']}　{len(ps)-2}段正文")
 play.extend([f"#EXTINF:{round(d['end'])},{fn(n)}",fn(n)+'.mp4'])
total=sum(e['dur'] for e in data)
summary+=['',f'总时长 {timedelta(seconds=round(total))}　共 {entries} 段正文讲解，另有各集引子和收束。','',notes,wik,'https://zh.wikisource.org/w/index.php?oldid=7367527',other,safe,'','制作说明','金绿版保留原版旁白、配乐、字幕及分镜时间。片中山水以金黄、松绿重新设色。','全片 1920 × 1080，18 帧每秒，H.264 / AAC 立体声。原文竖排页为本次重排，非刻本影印。','普通话男声由 Microsoft Edge 语音 Yunxi 合成。五声音阶配乐为本系列程序创作，使用合成拨弦、箫与磬音色，并非历史曲谱复原。','题签用马善政毛笔楷书，正文为 Noto Serif SC，字幕使用微软雅黑。','画作来自克利夫兰艺术博物馆开放馆藏，使用局部裁切、调色、合成和镜头运动。','The Cleveland Museum of Art · Open Access · CC0','https://www.clevelandart.org/open-access','']
artset=json.loads((prev/'cma.json').read_bytes())['data']
for i in sorted(used):
 a=artset[i];assert a['share_license_status']=='CC0'
 summary.extend([(a.get('title_in_original_language') or '')+'　'+a['title'],'，'.join(x['description'] for x in a['creators'] if x.get('description'))+'　'+a['accession_number'],a['url'],''])
for file,ls in [('原文与白话对照.md',md),('图版与制作说明.txt',summary),('按序播放.m3u8',play)]:
 (dest/file).write_text('\n'.join(ls)+'\n',encoding='utf8' if file.endswith('m3u8') else 'utf-8-sig')
tpl=(prev/'guide.tpl').read_text(encoding='utf8')
tpl=tpl.replace('性命圭旨',book).replace('元 · 亨 · 利 · 贞','十 三 章 本').replace('十二集','八集').replace('四集十二讲　·　701','十三章八讲　·　'+str(entries)).replace('repeat(3,1fr)','repeat(2,1fr)').replace('width:187px','width:236px').replace('查看影印页','查看底本')
tpl=tpl.replace('太乙金华宗旨·一山房刻本影印.pdf" target="_blank">一山房刻本影印册','图版与制作说明.txt" target="_blank">查看图版来源')
tpl=tpl[:tpl.index('<p>从《元集')]+f'<p>{intro}</p><p>{notes}</p><p><a href="{wik}" target="_blank">维基文库</a>　<a href="{other}" target="_blank">殆知阁</a></p>\n'+tpl[tpl.index('<p>画作选自'):]
tpl=re.sub(r"\$\('scan'\).href=.*?;","$('scan').href=b.scan;",tpl)
tpl=tpl.replace("b.volume+' · 第'+b.num+'集'","'第'+b.num+'集'").replace("book[index].passages.length-1+","book[index].passages.length-2+").replace("b.volume+' · '+b.subtitle;$('scan')","b.volume+' · '+b.title;$('scan')")
tpl=tpl.replace('if(mode===0&&!p.src)return;','if(mode===0&&!p.src)return;')
for old,new in {'#193b36': '#073522', '#a43d2b': '#085738', '#d4cbb5': '#c9a650', '#626961': '#565937', '#f7f3e8': '#fff3ca', '#f2eee3': '#fff1c2', '#b57848': '#ad7906', '#fff5dd': '#ffec94', '#ac4126': '#104829', '#fed7ab': '#ffd045', '#b8ac90': '#b7902d', '#0b2726': '#062b19', '#b6ae91': '#cc9b23', '#eae5d6': '#f8df90', '#baad92': '#c79d28', '#fffcf3': '#ffe08b', '#664b2a': '#6b470f', '#f0d19b': '#ffc532', '#c5b997': '#b08c22', '#061e1cc9': '#042413c9'}.items():tpl=tpl.replace(old,new)
tpl=tpl.replace(' · 全书白话讲读</title>', ' · 金绿版全书白话讲读</title>')
tpl=tpl.replace('@BOOK@',json.dumps(data,ensure_ascii=False).replace('</','<\\/')).replace('@BRUSH@',logo())
assert not any(w in tpl for w in ('一山房','柏林','701 段','@SOURCE@','十二集目录','《元集'))
(dest/(book+'·全书讲读.html')).write_text(tpl,encoding='utf8')
Path('guide-check.js').write_text(tpl.split('<script>')[1].split('</script>')[0],encoding='utf8')
print(entries,len(used),summary[:16])

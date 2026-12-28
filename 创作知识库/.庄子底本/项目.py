from 入库 import *
view=work/'01 空船之喻·逐段定位.md'
short=films/'01 空船之喻·第三声'
vid=short/'成片'/'01 空船之喻.mp4'
assert vid.is_file()
def note(f,orig,desc):
 raw=orig.read_text('utf-8-sig')
 save(f,raw.rstrip()+'\n\n## 知识库关联\n\n'+desc+'　'+link(f,orig,'工作区原稿')+'　'+link(f,directory,'创作索引')+'\n')
note(first,short/'01 空船之喻·旁白.md',cite(first,20,2)+'　'+link(first,view,'逐段播放')+'　'+link(first,vid,'高清成片'))
note(second,films/'02 无用之木·口播剧本.md',cite(second,4,4)+'　'+cite(second,4,7)+'\n\n核对提示　原稿的“几千头牛”与参考译文相合。当前维基文库版本只写“其大蔽牛”，未给出具体数目。正文按原稿保留。')
s=f'# 《空船之喻》逐段定位\n\n{link(view,first,"完整口播")}　{cite(view,20,2)}　{page(view,"分段检索与播放","zzfilm")}\n\n'
subs=vid.with_suffix('.srt').read_text('utf-8-sig').strip().split('\n\n')
assert len(subs)==71
assert ''.join(t.splitlines()[2] for t in subs)==re.sub(r'\s','',''.join(first.read_text('utf8').split('## 口播正文')[1].split('---')[0]))
for n,(a,b,title) in enumerate(zip([1,15,30,39,54,63],[15,30,39,54,63,72],['街头喊了两声','庄子说空船','朋友摘下耳机','事实与猜测','虚己以游世','让一让与第三声']),1):
 t=subs[a-1].splitlines()[1].split(' ')[0];mm,ss=t[3:].split(':');at=60*int(mm)+float(ss.replace(',','.'))
 s+=f'### 第 1 集 · {n:02} {title}　{t[3:8]}\n\n'+link(view,vid,'视频定位','#t='+str(at))+'\n\n'+''.join(r.splitlines()[2] for r in subs[a-1:b-1])+'\n\n'
save(view,s)
old=work/'早期稿'
for nm in ['01 空船之喻·代入式口播稿.md','01 空船之喻·两分半口播稿.md','01 空船之喻·第二幕精简版.md']:
 note(old/nm,films/nm,'早期修订稿　'+link(old/nm,first,'查看成片旁白'))
for folder,t in [('01 空船之喻','初版'),('01 空船之喻·橘子版','橘子版')]:
 f=old/f'01 空船之喻·{t}.md'
 note(f,films/folder/'01 空船之喻·旁白.md',link(f,films/folder/'成片'/'01 空船之喻.mp4',t+'成片'))
plan=project/'庄子寓言·空舟渡·第一季十集规划.md'
report=root/'07 发布与复盘'/'庄子寓言·第一季观察.md'
oldscript=project/'02 无用之木·试拍剧本.md'
oldfirst=project/'空舟渡·归渡独立短片.md'
s='# 《一日一庄子》与《空舟渡》作品台账\n\n'+link(archive,directory,'创作索引')+'　'+link(archive,report,'旧版首集历史快照')+'\n\n按本地资料整理。是否发布与当前可见范围分开记录，未访问或修改平台。\n\n'
s+='| 系列 | 作品 | 本地证据与进度 | 平台记录 |\n|---|---|---|---|\n'
s+='| 一日一庄子 | '+link(archive,first,'01 空船之喻')+' | '+link(archive,vid,'成片 02:09')+'，'+link(archive,short/'抖音发布文案.md','发布文案')+' | 未找到发布凭证 |\n'
s+='| 一日一庄子 | '+link(archive,second,'02 无用之木')+' | 口播稿，493 字 | 未找到发布凭证 |\n'
s+='| 空舟渡 | '+link(archive,oldfirst,'01 归渡')+' | '+link(archive,report,'2026-12-17 早期数据')+' | [曾发布](https://www.douyin.com/video/7720218922837970226)，当前可见范围未核实 |\n'
s+='| 空舟渡 | '+link(archive,oldscript,'02 无用之木')+' | 旧版试拍稿 | 用户曾提及前两集已发布，未找到第二集独立作品链接，当前可见范围未核实 |\n\n'
s+='旧版工作区“空舟渡”目录在整理时已不在原路径，旧版项目关联采用知识库现存笔记。未将旧剧的播放数据计入新版讲读。\n'
save(archive,s)
f=directory
s='# 一日一庄子 · 创作索引\n\n'+link(f,guide,'33 篇原文与白话')+'　'+link(f,sl,'80 条选题')+'　'+link(f,archive,'作品与发布台账')+'　'+page(f,'在线下检索','zhuangzi')+'\n\n'
s+='## 当前讲读系列\n\n'+link(f,first,'第 1 集《空船之喻》')+'　'+link(f,view,'分段定位')+'　'+page(f,'从空船故事播放','zzfilm')+'　'+link(f,vid,'高清版')+'　'+link(f,short/'成片'/'01 空船之喻·生动配音.mp4','生动配音版')+'\n\n'
s+=cite(f,20,2)+'。街上喊了两声，耳机揭开误会，第三声改口喊“哎，等等我”。\n\n'
s+=link(f,second,'第 2 集《无用之木》')+'　'+cite(f,4,4)+'　'+cite(f,4,7)+'\n\n掰豆角和给妈妈夹鱼肉属于当代改编。故事在第 4 段，引用在第 7 段。'+link(f,stories[4,4]['f'],'查看版本差异')+'。\n\n'
s+='## 十集原规划与原文对应\n\n沿用'+link(f,plan,'早期十集规划')+'的题材顺序，后八集仅作选题参考。剧本进度以作品台账为准。\n\n| 顺序 | 旧题材 | 原文 | 讲读选题 |\n|---|---|---|---|\n'
for n,((i,j),t) in enumerate(zip([(20,2),(4,4),(17,12),(2,13),(17,9),(3,2),(6,3),(18,2),(7,6),(1,3)],'归渡 无用之木 濠梁之上 梦蝶 井底之月 庖丁解牛 相濡以沫 鼓盆而歌 浑沌之失 逍遥渡'.split()),1):
 d=stories.get((i,j),stories[1,1])
 s+=f'| {n:02} | {t} | {cite(f,i,j)} | '+link(f,d['f'],d['t'])+' |\n'
s+='\n第十集原提案取全篇逍遥之意，第 3 段供对读。另附鲲鹏远徙作为独立切口。\n\n## 第一集版本留档\n\n'
for x in sorted(old.glob('*.md')):s+='- '+link(f,x,x.stem)+'\n'
s+='\n## 国风短剧旧稿\n\n'+'　'.join(link(f,x,x.stem) for x in [oldfirst,oldscript,project/'后续故事修订与试拍.md',report])+'\n'
save(f,s.replace('在线下检索','离线检索').replace('从空船故事播放','选择片段播放'))
for f in [root/'00 从这里开始.md',root/'09 项目索引'/'已有项目.md']:
 t=f.read_text('utf-8-sig')
 if '## 《庄子》原文与讲读' not in t:
  pos=t.index('\n',t.index('# '))+1
  t=t[:pos]+'\n## 《庄子》原文与讲读\n\n'+page(f,'检索《庄子》','zhuangzi')+'　'+link(f,guide,'33 篇原文与白话')+'　'+link(f,sl,'80 条选题')+'　'+link(f,directory,'一日一庄子·剧本与成片')+'　'+link(f,archive,'作品台账')+'\n\n在检索页试搜“虚船”“栎社树”“濠梁之上”或段号 ZH-04-04。可从原文转到改编选题，再回原文核对。'+'\n\n## 其他资料\n'+t[pos:]
 if f.parent==directory.parent:
  for x in (plan,oldfirst):t=t.replace(']('+x.name+')',']('+Path(os.path.relpath(x,f.parent)).as_posix().replace(' ','%20')+')')
 save(f,t)
print('剧本已核对',len(subs),'字幕与正文一致')

from 校对 import *
import os,shutil,collections,csv
from urllib.parse import quote
vault=root
bookdir=root/'02 原文与出处'/'庄子'
storydir=root/'03 选题与改编'/'庄子寓言'
work=root/'05 项目'/'一日一庄子'
archive=root/'07 发布与复盘'/'一日一庄子·作品台账.md'
directory=root/'09 项目索引'/'一日一庄子·创作索引.md'
guide=bookdir/'00 庄子·全书导读.md'
sl=storydir/'00 庄子寓言·选题总表.md'
project=root/'05 项目'/'庄子寓言'
films=root.parent/'一日一庄子'
first=work/'01 空船之喻·第三声.md'
second=work/'02 无用之木·口播剧本.md'
backup=p/'入库前备份'
backup.mkdir(exist_ok=True)
for f in [root/'00 从这里开始.md',root/'刷新索引.py',root/'检索页模板.txt',root/'打开知识库.html',root/'09 项目索引'/'已有项目.md']:
 if not (backup/f.name).exists():shutil.copy2(f,backup/f.name)
def save(f,s):
 f.parent.mkdir(exist_ok=True,parents=True)
 if f.exists() and f.read_text('utf-8-sig')!=s:
  saveas=p/'生成前副本'/f.relative_to(root);saveas.parent.mkdir(exist_ok=True,parents=True)
  if not saveas.exists():shutil.copy2(f,saveas)
 f.write_text(s,'utf8')
def link(f,to,t,frag=''):
 return '['+t+']('+Path(os.path.relpath(to,f.parent)).as_posix().replace(' ','%20')+frag+')'
def page(f,t,h):return link(f,root/'打开知识库.html',t,'#'+h)
cs=json.loads((p/'分段.json').read_text('utf8'))
def para(i,j):return cs[i-1]['paragraphs'][j-1]
def boundary(i,j,key,right=False):
 a=para(i,j);b=para(i,j+1)
 s=a['translation']+b['translation'];pos=s.rindex(key) if right else s.index(key)
 a['translation']=s[:pos].strip();b['translation']=s[pos:].strip()
 assert a['translation'] and b['translation']
for i,j,k in [(1,6,'惠子又对庄子说'),(2,3,'用组成事物的要素'),(5,5,'惠子对庄子说'),(10,2,'所以我曾试图讨论这种情况，世俗的所谓'),(12,4,'尧的老师叫许由'),(12,5,'尧在华巡视'),(13,7,'先生说： 道，从大的方面'),(19,3,'颜渊问孔子说'),(22,11,'颜渊问孔子说'),(23,7,'羿精于射中'),(24,11,'齧缺遇见许由'),(25,1,'圣人通达于'),(25,3,'孔子到楚国去，住在蚁丘'),(28,7,'鲁君听说颜阖'),(31,1,'子贡回来，把跟渔父'),(32,6,'孔子说： 人心比山川'),(33,7,'以无形无为的道'),(33,8,'寂寞无形，变化无常'),(33,12,'南方有一个奇人')]:boundary(i,j,k,True)
a=para(2,11);t=a['translation'];a['translation']=t[t.index('什么叫调和'):t.index('忘掉死生')]+t[:t.index('什么叫调和')]+t[t.index('忘掉死生'):]
extra={(28,7):'据本段末句补译：僖侯赞叹说，教导我的人很多，却从没听过这样的话。子华子真懂得权衡轻重。',
(4,4):'版本提示　此版正文作“其大蔽牛”，未载具体数目。参考译文和第二集口播用了“数千头牛”的说法。若严格按此底本讲述，可说“树荫下能容下许多牛”。梦中反问是树对匠石说的，片尾引文见 ZH-04-07。',
(4,7):'引用提示　“人皆知有用之用，而莫知无用之用也”在篇末。匠石与栎社树的情节见 ZH-04-04，两段不要合成树的一句对白。',
(20,2):'改编提示　“方舟而济于河”以下是市南宜僚劝鲁侯所用的比喻。街头、耳机与第三声“哎，等等我”属于现代剧本。第一集在约 00:26 转入寓言。',
(17,12):'读法提示　注意“安知”的两种读法。可问如何知道，也能顺势引向在哪里知道。盲眼少年只见于早期改编构思。',
(14,4):'题名提示　原文称“其里之醜人”，并没有写出“东施”这个名字。东施效颦是便于检索的通行题名。',
(2,11):'对照提示　白话中有关调和声音的一句已按本底本的段内次序调整。',
(19,8):'对照提示　此段正文只说“为王养斗鸡”，译文对君王身份有所增补，引用时以原文为准。',
(20,1):'辨篇提示　这里有山木和不鸣之雁的对照。第二集托梦的社树出自《人间世》。另一个樗树故事见《逍遥游》末段。',
(26,8):'题名提示　通行说法为“得鱼忘筌”，所据原文写作“荃”。',
(18,2):'改编提示　读到“鼓盆而歌”时也保留庄子最初悲伤的自述，避免将寓言解读成要求旁人停止哀悼。'}
titles=(p/'段题.txt').read_text('utf8').replace('孔子困陈蔡·君子之交 孔子与子桑雩','孔子困陈蔡与意怠鸟 孔子与子桑雩·君子之交').replace('圣知与争利 斗斛权衡与窃钩','斗斛权衡与窃钩 绝圣弃知与含明').replace('富贵与六害 贪欲与知足','富贵与名声 贪欲与六害').replace('隋珠弹雀','随珠弹雀').replace('百年之木与五失','百年之木与性情').replace('射者与不射','射者与善射').splitlines()
def book(n):return bookdir/(f'{n:02} '+names[n-1]+'.md')
def code(i,j):return f'ZH-{i:02}-{j:02}'
def verse(i,j):return f'zz-{i:02}-{j:02}'
def cite(f,i,j):return link(f,book(i),f'《{names[i-1]}》第{j}段','#'+code(i,j)+'%20'+titles[i-1].split()[j-1])
stories={}
for fn in ['选题.psv','选题下.psv']:
 for ln in (p/fn).read_text('utf8').replace('|不鸣|','|不能鸣|').replace('|螳螂|','|螳蜋|').splitlines():
  k,t,kw,syn,meaning,life,hook=ln.split('|');i,j=map(int,k.split('.'))
  orig=para(i,j)['original']
  assert cut(kw) in cut(orig),(k,t,kw)
  assert (i,j) not in stories
  f=storydir/(f'{i:02}-{j:02} '+t+'.md')
  state={(20,2):'第 1 集 · 已成片',(4,4):'第 2 集 · 已写稿',(4,7):'第 2 集 · 引文',(17,12):'第 3 集 · 原计划'}.get((i,j),'备选')
  stories[i,j]=dict(f=f,t=t,kw=kw,state=state,hook=hook)
  h=f'# {t}\n\n**{code(i,j)}**　{cite(f,i,j)}　{state}　{page(f,"读原文与白话",verse(i,j))}\n\n'
  h+=f'## 故事提要\n\n{syn}\n\n## 哲理解读\n\n{meaning}\n\n## 生活场景\n\n{life}\n\n## 口播开头\n\n{hook}\n\n'
  if (i,j) in extra:h+='## 改编核对\n\n'+extra[i,j]+'\n\n'
  if (i,j) in [(4,4),(4,7),(20,2)]:h+=link(f,first if i==20 else second,'查看本集剧本')+'　'
  h+=link(f,sl,'选题总表')+'　'+link(f,directory,'创作索引')+'\n'
  save(f,h)
assert set(i for i,j in stories)==set(range(1,34))
allrows=[];refs=[];origall=''
for c,line in zip(cs,titles,strict=True):
 i=c['num'];f=book(i);nm=names[i-1]
 rev='https://zh.wikisource.org/w/index.php?oldid='+c['version']
 repo='https://github.com/NiuTrans/Classical-Modern/tree/main/双语数据/庄子/'+kind(i)+'/'+nm
 srcs=(p/f'{i:02}来源.txt').read_text('utf-8-sig').strip()
 refs.append(dict(chapter=nm,edition=rev,translation=url(i),sources=srcs))
 body=f'# 《庄子·{nm}》\n\n{kind(i)}　全书第 {i} 篇　{len(c["paragraphs"])} 段　{link(f,guide,"返回导读")}　{page(f,"本篇检索",verse(i,1))}\n\n'
 body+=f'[所据版本]({rev})　[白话对照与来源]({repo})　{link(f,root/"08 素材与授权"/"庄子·底本与白话来源.md","使用说明")}\n\n'
 body+='原文据维基文库贡献者整理本，按原段保留底本文字，略去浮动校注。题名为检索所加。白话据 NiuTrans 汇编语料按段整理，译文可能有增省，引用请核对原文。\n\n'
 for j,(a,t) in enumerate(zip(c['paragraphs'],line.split(),strict=True),1):
  orig=a['original'];trn=re.sub(r' +','',a['translation']).replace('他的的邻居','他的邻居').replace('直正的道','真正的道').replace('怎样样呢','怎样呢')
  assert orig and trn
  origall+=orig;d=stories.get((i,j));id=code(i,j)
  body+='### '+id+' '+t+'\n\n**原文**\n\n'+orig+'\n\n**参考白话**\n\n'+trn+'\n\n'
  if (i,j) in extra:body+='**编者按**　'+extra[i,j]+'\n\n'
  if d:body+='**选题**　'+link(f,d['f'],d['t'])+'　'+d['hook']+'\n\n'
  allrows.append([id,kind(i),nm,t,orig,trn,extra.get((i,j),''),rev,url(i)])
 save(f,body)
links=[link(guide,directory,'创作索引'),link(guide,sl,'寓言选题'),page(guide,'检索原文与白话','zhuangzi'),link(guide,root/'08 素材与授权'/'庄子·底本与白话来源.md','底本与使用说明')]
g='# 《庄子》全书导读\n\n'+'　'.join(links)+'\n\n内篇 7 篇、外篇 15 篇、杂篇 11 篇。每段以 ZH-篇号-段号定位，共 289 段。网页支持繁简检索。正文、白话、编者按与改编选题分开。这里以传世《庄子》为底本，未采用某一现代《庄子寓言》选本的编排。\n\n'
g+='## 从故事入手\n\n- 第一集　'+cite(guide,20,2)+'。在段内搜“虚船”，再读市南宜僚劝鲁侯的前文。\n- 第二集　'+cite(guide,4,4)+' 是栎社树托梦，'+cite(guide,4,7)+' 是篇末引文。对读 '+cite(guide,20,1)+'，看看为什么“无用”也不能处处套用。\n- 第三集原选题　'+cite(guide,17,12)+'。读完濠梁的争辩，再读 '+cite(guide,24,6)+'，看看庄子怎样想念惠子。\n\n'
for i,c in enumerate(cs,1):
 if i in [1,8,23]:g+='## '+kind(i)+'\n\n| 篇名 | 段数 | 选题入口 |\n|---|---:|---|\n'
 g+='| '+link(guide,book(i),f'{i:02} {names[i-1]}')+' | '+str(len(c['paragraphs']))+' | '+'、'.join(link(guide,d['f'],d['t']) for (n,j),d in stories.items() if n==i)+' |\n'
 if i in [7,22,33]:g+='\n'
save(guide,g)
s='# 庄子寓言 · 选题总表\n\n'+link(sl,guide,'全书原文与白话')+'　'+link(sl,directory,'剧本与成片')+'　'+page(sl,'网页浏览选题','zztopics')+'\n\n共 '+str(len(stories))+' 条，含寓言、对话和哲理譬喻。序号指向底本段落，不代表发布顺序。生活场景和开场语为创作示例。\n\n| 选题 | 原段 | 进度 | 开场 |\n|---|---|---|---|\n'
for (i,j),d in stories.items():s+='| '+link(sl,d['f'],d['t'])+' | '+cite(sl,i,j)+' | '+d['state']+' | '+d['hook']+' |\n'
save(sl,s)
sources=root/'08 素材与授权'/'庄子·底本与白话来源.md'
s='# 《庄子》底本与白话来源\n\n'+link(sources,guide,'全书导读')+'\n\n- 古籍正文采用传世三十三篇本。维基文库贡献者整理的文本按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hans) 标注，保留各篇固定版本链接。提取正文，去除界面、异文浮注与样式，未将异文拼入正文。简体按钮只作辅助阅读。\n- 白话来源为 [NiuTrans/Classical-Modern](https://github.com/NiuTrans/Classical-Modern) 的《庄子》平行语料，共 3,493 组。原库说明数据来自互联网，部分有缺译或错配。工具项目的 MIT 许可不能推定为所有现代译文的商业授权。本地供对照，发布时请核对底本，用自己的话改写。资料表保留上游所列来源，不代表已逐一核实这些网页。\n- 白话按原文相似度匹配到自然段，再调整跨段的起止句、段内次序及个别重字和空格。段落均有参考白话，不保证逐字全译。自补译和版本差异另列。分段号、题名、提要、解读、生活应用和口播切口为本库整理。\n- 本地快照与处理脚本保存在知识库根目录的 .庄子底本 中。原始句对、原始页面保留用于复查。日常只需运行根目录的刷新索引.py，不必重做导入。\n\n'
for i,r in enumerate(refs,1):
 s+=f'## {i:02} {r["chapter"]}\n\n[维基文库固定版本]({r["edition"]})　[古今句对]({r["translation"]})　[来源清单]({r["translation"].replace("bitext.txt","数据来源.txt")})\n\n'+r['sources'].replace('\n','  \n')+'\n\n'
save(sources,s)
(p/'篇目来源.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2),'utf8')
with (bookdir/'庄子·原文白话对照.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['编号','分部','篇名','段题','原文','参考白话','编者按','底本','译文来源']);w.writerows(allrows)
mapping={c:simple(c) for c in set(origall) if len(simple(c))==1 and c!=simple(c) and ord(c)<=65535 and ord(simple(c))<=65535}
mapping.update(dict(zip('爲於眞旣羣衆說棄爾劒鴈鼔衞','为于真既群众说弃尔剑雁鼓卫')))
save(bookdir/'检索字表.json',json.dumps(mapping,ensure_ascii=False,sort_keys=True))
print('原文',len(origall),'段落',len(allrows),'选题',len(stories),'检索字表',len(mapping))


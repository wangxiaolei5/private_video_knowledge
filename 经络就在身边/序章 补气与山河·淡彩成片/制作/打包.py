from pathlib import Path
import json,zipfile,html
out=Path('..')
assets=json.loads(Path('原画清单.json').read_text('utf8'))
shots=json.loads((out/'成片分镜.json').read_text('utf8'))['shots']
names={r[0]:r[1] for r in assets}
def time(t):
 n=round(t*10)
 return f'{n//600:02}:{n//10%60:02}.{n%10}'
for i,x in enumerate(shots,1):
 x['span']=f"{i:02}　{time(x['start'])}–{time(x['end'])}"
 x['art']=' · '.join(x['assets']+(['象牙白人偶'] if x['ivory'] else []))
def save(p,s):
 (out/p).write_text(s,'utf-8-sig')
save('22镜对照.txt','序章 · 淡彩成片　｜　时间为分镜范围，同一镜可含多个画面。\n\n'+'\n\n'.join(f"{x['span']}　{x['title']}\n素材　{x['art']}\n画面　{x['act']}\n口播　{x['text']}" for x in shots))
intro="""经络就在身边　／　序章　人活一口气，补的到底是什么？

先试 A03 端茶低望。把「用户参考原图.png」用作长相参考，「山水侧颜.png」用作衣色与画风参考，「茶盏.png」用作器物参考。只能传一张时先选山水侧颜。若软件不支持参考图，用正向提示词直接生图，再选同一张脸继续创作。
第一批共 8 张。端茶组 A03 → A04、A05。晨起组 A03 → A06 → A07、A08。晨练组 A01 → A02。成对镜头优先局部重绘，锁定背景和人物比例。
A09、B、C 已有画面可用，D 是可选封面。每次只生成一幅，按编号保存高清原图，如 A03.png。不要带字、边框、圆形蒙版或水印。无需生成经络人偶、穴位、经文、字幕和动态特效。"""
ref={'人物':['用户参考原图','山水侧颜'],'闭眼':['山水侧颜·闭眼'],'茶盏':['茶盏'],'山水':['山水'],'无':[]}
size={'9:16':'1440×2560','1:1':'2048×2048','3:2':'2400×1600','3:4':'1536×2048','16:9':'2560×1440'}
order='A03 A04 A05 A06 A07 A08 A01 A02'.split()
assets.sort(key=lambda r:order.index(r[0]) if r[0] in order else 99)
cards=[];lines=[]
for k,title,ratio,nums,refs,body,note in assets:
 pics=[];dep=[]
 for z in refs.split():
  if z in ref:pics+=ref[z]
  else:dep.append(z+' '+names[z]+'定稿')
 if k=='A01':pics=['山水侧颜']
 if k=='A03':pics=['山水侧颜','用户参考原图','茶盏']
 if k=='A08':pics=['山水侧颜']
 if k=='A06':pics=['用户参考原图']
 if k.startswith('D'):note=note.replace('1080×1440','1536×2048').replace('1920×1080','2560×1440').replace('1440×1440','2048×2048')
 r='、'.join(dep+[z+'.png' for z in pics]) or '无需参考图'
 span='　/　'.join(shots[int(n)-1]['span'] for n in nums.split() if n.isdigit()) or '封面备选'
 p=f'{ratio}，单幅画面。新中式水彩，细腻淡墨线条，薄层设色，温润纸感，青绿、米白、黛青与少量浅赭，明暗柔和。'
 neg='文字，数字，题款，水印，标志，拼贴，多格画，写实摄影，塑料质感，荧光色，经络线，穴位标记'
 if k in ('A01','A02'):
  p+='成年中国女性，乌黑头发高挽小髻，身材匀称，始终背对镜头。'
  neg+='，回头，正脸，双重轮廓，多余肢体，手指粘连，截断手脚'
 elif k=='A05':
  neg+='，左右手颠倒，手指增生，手腕折断，悬空杯子'
 elif k.startswith('A'):
  p+='沿用参考人物的长相，只画一位约三十岁的中国女性。柔和鹅蛋脸，细长自然眉，杏眼，额头饱满，山根轻收，鼻尖圆润，唇形自然，下颌线有柔和转折，暖象牙肤色，颈肩比例自然。'
  if k!='A08':p+='乌黑头发挽成松髻，鬓角留几丝碎发，浅青绿交领衣、米白内领。'
  neg+='，正面照，双人，过度磨皮，尖下巴，浓妆，多余手指，错位手腕，圆框，裁掉发顶'
 p+=body
 if k.startswith('A') and ratio=='1:1':p+='画满正方形，主要轮廓与关键动作收在居中、直径为画幅九成的圆形安全区内，四角自然延展，不画圆框。'
 p+='画面不含文字、印章、水印或医学标注。'
 full=p+'\n\n避免出现　'+neg+'。'
 text=f'{k}　{title}　｜　{ratio}　{size[ratio]} px　｜　保存为 {k}.png\n分镜　{span}\n参考　{r}\n{note}\n\n正向提示词\n{p}\n\n反向提示词\n{neg}'
 save('生图文案/'+k+'_'+title+'.txt',text);lines.append(text)
 cards.append(dict(k=k,t=title,s=ratio+'　'+size[ratio]+' px',ref=r,dep=dep,pics=pics,span=span,note=note,p=p,neg=neg,full=full,group=0 if k in order else 2 if k.startswith('D') else 1))
sep='\n\n'+'─'*34+'\n\n'
for f,rows in [('优先8张',lines[:8]),('全部生图提示词',lines)]:save(f+'.txt',sep.join([intro]+rows))
carddata=json.dumps(cards,ensure_ascii=False)
shotdata=json.dumps(shots,ensure_ascii=False)
save('生图文案.html',Path('生图页.tpl').read_text('utf8').replace('__CARDS__',carddata).replace('__SHOTS__',shotdata))
files=[out/f for f in ['生图文案.html','优先8张.txt','全部生图提示词.txt','22镜对照.txt','人偶入片.jpg']]+list((out/'生图文案').glob('*.txt'))+list((out/'风格参考').glob('*.png'))
pack=out/'序章·生图文案与参考图.zip'
with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files:z.write(f,f.relative_to(out))
with zipfile.ZipFile(pack) as z:
 assert z.testzip() is None and len(cards)==len(shots)==22
 assert all('风格参考/'+p+'.png' in z.namelist() for c in cards for p in c['pics'])
 assert all(x['art'] for x in shots)
 print('verified',len(z.namelist()),pack.stat().st_size)

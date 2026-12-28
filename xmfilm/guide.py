from book import *
import json,base64,io,html,itertools
from PIL import Image,ImageFont,ImageDraw
from datetime import timedelta
src=Path('source.md').read_text(encoding='utf-8').splitlines()
source='https://github.com/daizhige-org/daizhigev20/blob/data/道藏/藏外/性命圭旨.md'
museum='https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN3303598630&PHYSID=PHYS_'
def hms(t):
 t=round(t);return f'{t//60:02d}:{t%60:02d}'
def logo():
 a=Image.new('RGBA',(600,160));d=ImageDraw.Draw(a)
 f=ImageFont.truetype('assets/brush.ttf',150)
 for j,x in enumerate('性命圭旨'):d.text((70+151*j,80),x,anchor='mm',font=f,fill='#172f2c')
 z=io.BytesIO();a.save(z,format='PNG')
 return 'data:image/png;base64,'+base64.b64encode(z.getvalue()).decode()
def read(n):
 d=json.loads(Path('render/%02d.json'%n).read_bytes())
 rr=d['rows'];a=[];flat=[]
 for j,(i,h,t) in enumerate(rr):
  if j==0:continue
  if j==1:
   a.append(dict(time=d['marks'][1],head='引子',txt=t,src='',note='本集引言由讲述者撰写。'));continue
  k=rr[j+1][0] if j+1<len(rr) else starts[n+1]
  u=i if src[i].strip() else i-1
  ss='\n'.join(l.strip() for l in src[u:k] if l.strip())
  flat.extend(ii for ii in range(i,k) if src[ii].strip())
  note=''
  if u<i:note='承接上一段，共读同一段底本。'
  elif k<len(src) and not src[k].strip():note='原文较长，本段与下段接续讲解。'
  if i==236:note='底本在此重复四十八岁至六十四岁等段落。对照稿保留重文，解说合并讲述。'
  if i in (304,306):note='下文是作者列举并批评的做法，请勿仿效。'
  assert ss
  a.append(dict(time=d['marks'][j],head=h,txt=t,src=ss,note=note))
 assert flat==[q for q in range(starts[n],starts[n+1]) if src[q].strip()]
 return dict(title=titles[n],num=nums[n],volume=vol[n],id=n,media=fn(n),total=hms(d['end']),dur=d['end'],scan=museum+f'{[0,19,19,63,113,154,184,229,266,294,315,338,360][n]:04d}',passages=a,subtitle=['','大道说 · 性命说','死生说 · 邪正说','太极图至飞升说'][n] if n<=3 else '第'+nums[n-3]+'节口诀')
def write():
 data=[read(i) for i in range(1,13)]
 assert sum(len(x['passages'])-1 for x in data)==701
 template=Path('guide.tpl').read_text(encoding='utf8')
 data[1]['scan']=museum+'0040'
 out=template.replace('@BOOK@',json.dumps(data,ensure_ascii=False).replace('</','<\\/')).replace('@SOURCE@',source).replace('@BRUSH@',logo())
 (dest/'性命圭旨·全书讲读.html').write_text(out,encoding='utf8')
 md=['# 《性命圭旨》 · 十二集白话讲读\n','全书按元、亨、利、贞四集顺序编排。正文分成 701 个讲读段。时间以每集视频为准。','## 读本说明\n',f'原文采用[殆知阁《性命圭旨》电子底本]({source})。书页图取自[柏林国家图书馆一山房刻本]({museum}0007)。两者用字偶有不同。电子底本的讹脱、重文与异体字按原貌保留，白话依上下文处理。这份稿子供对读，未经逐字校勘。','白话侧重把段意、典故和比喻说清楚。相邻短引和重文有合讲，长段有分讲。每集引子和段标题为本次改编所加。篇首序跋不在本次正文范围内。古书有关人体、修法和神异的说法属于历史文献中的观点。请勿据此服药、闭气或替代医疗。\n']
 for d in data:
  md.append(f"## 第{d['num']}集　{d['volume']} · {d['title']}　{d['total']}\n")
  for j,x in enumerate(d['passages']):
   md.append(f"### {hms(x['time'])}　{x['head']}\n")
   if x['note']:md.append('*'+x['note']+'*\n')
   if x['src']:md.append('> '+'\n> \n> '.join(x['src'].splitlines())+'\n')
   md.append(x['txt']+'\n')
 (dest/'原文与白话对照.md').write_text('\n'.join(md),encoding='utf-8-sig')
 print('validated',len(data),len(md),sum(x['dur'] for x in data))
if __name__=='__main__':write()

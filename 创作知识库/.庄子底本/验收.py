from pathlib import Path
import re,json,csv,collections
from urllib.parse import unquote
from bs4 import BeautifulSoup as BS
p=Path(__file__).resolve().parent
r=p.parent
b=r/'02 原文与出处'/'庄子'
s=r/'03 选题与改编'/'庄子寓言'
w=r/'05 项目'/'一日一庄子'
def rows(f):return json.JSONDecoder().raw_decode(f.read_text('utf8').split('const rows=',1)[1])[0]
new=rows(r/'打开知识库.html');old=rows(p/'入库前备份'/'打开知识库.html')
out=[]
out.append((collections.Counter(x['cat'] for x in new),collections.Counter(x['cat'] for x in old)))
for key in ('道家原著','经络典籍','太乙金华宗旨','性命圭旨'):
 assert all(x in new for x in old if x['cat']==key),key
raw=list(csv.DictReader((b/'庄子·原文白话对照.csv').open(encoding='utf-8-sig',newline='')))
assert len(raw)==289==len(set(x['编号'] for x in raw))
assert len([x for x in new if x.get('book')=='庄子'])==289
for f in sorted(b.glob('[0-3][0-9] *.md')):
 if f.name.startswith('00'):continue
 sn=f.name[:2];doc=f.read_text('utf8')
 a=re.findall(r'(?m)^\*\*原文\*\*\n\n(.+)$',doc);d=re.findall(r'(?m)^\*\*参考白话\*\*\n\n(.+)$',doc)
 assert len(a)==len(d)>0, f
 source=re.search(r'oldid=(\d+)',doc)[1]
 orig=[k for k in p.glob('*.html') if '"wgRevisionId":'+source in k.read_text('utf8')]
 assert len(orig)==1
 page=BS(orig[0].read_text('utf8'),'html.parser')
 obj=max(page.select('.mw-parser-output'),key=lambda e:len(e.get_text()))
 for z in obj.select('style,link,.variant-tooltip,script'):z.decompose()
 assert a==[e.get_text(strip=True) for e in obj.find_all('p',recursive=False) if e.text.strip()],f
 items=[x for x in new if x.get('book')=='庄子' and x['ref'].startswith(sn+'-')]
 assert all(o in t['body'] and v in t['body'] for o,v,t in zip(a,d,items,strict=True))
 corpus=(p/f'{sn}句对.txt').read_text('utf-8-sig')
 base=''.join(re.findall(r'现代文：(.*)',corpus))
 def strip(t):return re.sub(r'\s','',t).replace('他的的邻居','他的邻居').replace('直正的道','真正的道').replace('怎样样呢','怎样呢')
 assert collections.Counter(strip(base))==collections.Counter(strip(''.join(d))),f
assert len(list(p.glob('??来源.txt')))==33
refs={x.get('anchor') for x in new}
files=list(b.glob('*.md'))+list(s.glob('*.md'))+list(w.rglob('*.md'))+[r/'07 发布与复盘'/'一日一庄子·作品台账.md',r/'09 项目索引'/'一日一庄子·创作索引.md',r/'08 素材与授权'/'庄子·底本与白话来源.md']
errors=[];n=0
for f in files:
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text('utf8')):
  if link.startswith('http'):continue
  n+=1
  rel,_,frag=unquote(link).partition('#');a=(f.parent/rel).resolve()
  if not a.is_file():errors.append((f.name,link));continue
  if a.suffix=='.md' and frag and '### '+frag not in a.read_text('utf8'):errors.append((f.name,frag))
  if a.suffix=='.html' and frag and frag not in refs|{'zzfilm','zhuangzi','zztopics'}:errors.append((f.name,frag))
for row in new:
 if row.get('anchor'):
  assert (r/unquote(row['doc'])).is_file()
  if row.get('video'):assert (r/unquote(row['video'])).is_file()
for k in ['01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','31','32','33']:assert any((x or '').startswith('idea-'+k+'-') for x in refs)
out.append((len(files),n,errors[:12]))
out.append([len(raw),sum(len(z['原文']) for z in raw),sum(len(z['参考白话']) for z in raw)])
print(out)
assert not errors
(p/'校验记录.txt').write_text(str(out),'utf8')

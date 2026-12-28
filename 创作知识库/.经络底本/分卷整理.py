from pathlib import Path
import requests,bs4,re,json,time,concurrent.futures
from urllib.parse import unquote,quote,urljoin
from bs4 import BeautifulSoup as Soup
root=Path("创作知识库/02 原文与出处/经络典籍")
cache=Path("创作知识库/.经络底本")
cache.mkdir(exist_ok=True)
def pull(k):
 p=cache/(k.replace('/','_')+'.html')
 if not p.exists():
  for i in range(3):
   try:
    r=requests.get('https://zh.wikisource.org/wiki/'+k,headers={'User-Agent':'MeridianCourse/1.0 (TCM textual research) requests'},timeout=17)
    r.raise_for_status()
    if len(r.content)<3000:raise ValueError(len(r.content))
    p.write_bytes(r.content);break
   except Exception as e:
    if i==2:raise
    time.sleep(2+i)
 a=Soup(p.read_bytes(),'html.parser',from_encoding='utf-8')
 b=max(a.select('.mw-parser-output'),key=lambda e:len(e.get_text()))
 for e in b.select('.mw-editsection,script,style,.noprint,.mw-empty-elt'):e.decompose()
 return a,b
books=['黃帝內經','鍼灸甲乙經','難經','奇經八脈考','針灸大成']
def links(b):
 return [unquote(t['href']).split('#')[0].replace('/wiki/','') for t in b.select('a[href]') if t['href'].startswith('/wiki/')]

def slist(k):return list(dict.fromkeys([l for l in links(pull(k)[1]) if l.startswith(k+'/')]))
def getall():return slist(books[0])+slist(books[1])+[books[2],books[3]+'/全覽']+slist(books[4])

import sys,collections
sys.path.insert(0,str(cache/'转换'))
from opencc import OpenCC
cc=OpenCC('t2s')
names=['黄帝内经·灵枢','黄帝内经·素问','针灸甲乙经','难经','奇经八脉考','针灸大成']
groups=[slist(books[0])[24:],slist(books[0])[:24],[books[1]]+slist(books[1]),[books[2]],[books[3],books[3]+'/全覽'],slist(books[4])]
assert list(map(len,groups))==[12,24,13,1,2,12]
def parts(k):
 a,b=pull(k)
 rev=re.search(r'"wgRevisionId":(\d+)',str(a))[1]
 sec=[]; intro=[]; pending=[]
 for e in b.find_all(recursive=False):
  if 'licenseContainer' in e.get('class',[]):continue
  h=e.select_one('h2,h3,h4,h5')
  s=re.sub(r'[ \t\u3000]+',' ',e.get_text().strip().replace('\r',''))
  if not s:continue
  if h:
   if s=='目錄':break
   sec.append([s,[]])
  elif e.name=='p' or sec:
   if s=='奇經八脈考' and not sec:continue
   if not sec:intro.append(s);continue
   if e.name=='table':
    s='\n'.join('　'.join(x.get_text(strip=True) for x in row.select('td,th')) for row in e.select('tr'))
   if k==books[2] and s.startswith('[1]浮'):sec.append(['校注',[]])
   sec[-1][1].append(s)
 if intro:sec.insert(0,['卷首',intro])
 result=[]
 for title,body in sec:
  if not body:pending.append(title);continue
  result.append((' · '.join(pending+[title]),'\n\n'.join(body)))
  pending=[]
 if pending:result[-1]=(result[-1][0],result[-1][1]+'\n\n'+' · '.join(pending))
 assert len(result)>0,k
 return rev,result
raw={};manifest=[]
chars=set()
for j,(book,ks) in enumerate(zip(names,groups),1):
 for n,k in enumerate(ks,1):
  rev,sec=parts(k)
  vol=cc.convert(k.split('/')[-1]) if '/' in k else ['','','序与序例','八十一难','总说',''][j-1]
  if j==5 and n==2:vol='八脉至释音'
  if j<=2:vol=vol[2:]
  label=book+' · '+vol
  rel=f'{j:02d} {book}/{n-1 if j==3 else n:02d} {vol}.md'
  url='https://zh.wikisource.org/wiki/'+k
  old='https://zh.wikisource.org/w/index.php?oldid='+rev
  src=f'[维基文库原页]({url})　[所据版本]({old})　[典籍目录](../00%20经络典籍导读.md)'
  note='维基文库贡献者整理，正文沿用底本文字，按篇分段。电子本可见异文、错讹及缺字，针灸和方药记载供文献研究。'
  if j==6:note='**校订提醒**　原站标注此书校订不足，仅供查找线索。卷次采用该电子本的分页，不据此断定古本卷次。'
  s=f'# {label}\n\n{src}\n\n{note}　[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)\n'
  for title,body in sec:
   s+=f'\n### {title}\n\n{body}\n'
   chars.update(title+body)
   assert 'Public domain' not in body
  raw[rel]=s
  manifest.append([book,vol,rel,len(sec),sum(len(b) for _,b in sec),[cc.convert(t) for t,b in sec]])
print([(book,sum(r[3] for r in manifest if r[0]==book),sum(r[4] for r in manifest if r[0]==book)) for book in names])
print([m[:4] for m in manifest if m[0] in names[:2] and m[3]>8])
print([m[1:3] for m in manifest if not m[4]])
print([m[5][:3] for m in manifest if m[0]==names[5]])
cv={c:cc.convert(c) for c in sorted(chars) if ord(c)>255 and cc.convert(c)!=c}
assert all(len(c)==1 for c in cv.values())
print(len(cv))
if 'COMMIT' in sys.argv:
 for rel,s in raw.items():
  path=root/rel
  path.parent.mkdir(exist_ok=True,parents=True)
  if path.exists():assert path.read_text('utf8')==s,path
  else:path.write_text(s,'utf8')
 (root/'检索字表.json').write_text(json.dumps(cv,ensure_ascii=False),'utf8')
 (cache/'清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1),'utf8')

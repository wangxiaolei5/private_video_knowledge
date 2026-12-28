"""只在知识库目录下更新搜索页。无需联网或第三方模块。"""
import json,re,html,os
from urllib.parse import quote,unquote
from pathlib import Path
p=Path(__file__).resolve().parent
rows=[]
def path(x):return quote(x.relative_to(p).as_posix())
def clean(s):
 s=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s)
 return re.sub(r'\n{3,}','\n\n',re.sub(r'(?m)^(?:#+ |>\s?)','',s.replace('**',''))).strip()
def read(f):
 for enc in ['utf-8-sig','gb18030']:
  try:return f.read_text(encoding=enc)
  except UnicodeError:pass
 raise ValueError('请将文件另存为 UTF-8 文本 '+str(f))
files=[p/'00 从这里开始.md']
for f in sorted(p.rglob('*')):
 if f.is_file() and f.suffix.lower() in ['.md','.txt'] and re.match(r'^0[1-9] ',f.relative_to(p).parts[0]) and len(f.relative_to(p).parts)>1:files.append(f)
classic=p/'02 原文与出处'/'经络典籍'
table=classic/'检索字表.json'
variants=json.loads(read(table)) if table.exists() else {}
dao=p/'02 原文与出处'/'道家原著'
dtable=dao/'检索字表.json'
if dtable.exists():
 for c,v in json.loads(read(dtable)).items():variants.setdefault(c,v)
pages=dao/'影印页码.json'
scan=json.loads(read(pages)) if pages.exists() else {}
zz=p/'02 原文与出处'/'庄子'
zt=p/'03 选题与改编'/'庄子寓言'
zmap=zz/'检索字表.json'
if zmap.is_file():
 for c,v in json.loads(read(zmap)).items():variants.setdefault(c,v)
simp=str.maketrans(variants)
for f in files:
 s=read(f)
 folder=f.relative_to(p).parts[0]
 category=folder[3:] if f.parent!=p else '使用说明'
 if f.parent==zz and '### ZH-' in s:
  n=int(f.stem[:2])
  src=re.search(r'\[所据版本\]\((https://[^)]+)\)',s)[1]
  trans=re.search(r'\[白话对照与来源\]\((https://[^)]+)\)',s)[1]
  vol='内篇' if n<8 else '外篇' if n<=22 else '杂篇'
  for part in re.split(r'(?m)^### ',s)[1:]:
   head,body=part.split('\n',1)
   no=head.split(' ',1)[0][3:]
   rows.append(dict(cat='道家原著',group='庄子 · '+vol+' · '+f.stem,book='庄子',title=head,rawtitle=head,body=clean(body),source=src,translation=trans,doc=path(f),original=True,traditional=True,anchor='zz-'+no,ref=no))
 elif f.parent==zt and re.match(r'^\d\d-\d\d ',f.name):
  no=f.name[:5]
  rows.append(dict(cat='庄子寓言选题',group='ZH-'+no,title=f.stem[6:],body=clean(s),doc=path(f),anchor='idea-'+no,ref=no))
 elif f.parent.name=='一日一庄子' and '[视频定位]' in s:
  for num,part in enumerate(re.split(r'(?m)^### ',s)[1:],1):
   head,body=part.split('\n',1)
   m=re.search(r'\[视频定位\]\((.*?)#t=(\d+(?:\.\d+)?)\)',body)
   if not m:continue
   movie=(f.parent/unquote(m[1])).resolve()
   href=quote(Path(os.path.relpath(movie,p)).as_posix()) if movie.exists() and movie.suffix.lower()=='.mp4' else ''
   rows.append(dict(cat='一日一庄子片段',group='空船之喻',title=head,body=clean(body.replace(m[0],'')),doc=path(f),video=href,time=float(m[2]),anchor='clip-'+str(num),ref='20-02'))
 elif f.parent.name=='一日一庄子' and '## 口播正文' in s:
  rows.append(dict(cat='一日一庄子剧本',group='讲读定稿' if f.name.startswith('01') else '口播稿',title=f.stem,body=clean(s),doc=path(f),anchor='script-'+f.name[:2],ref='20-02' if f.name.startswith('01') else '04-04'))
 elif f.parent==dao and '### ' in s and '[所据版本]' in s:
  book=f.stem[3:]
  src=re.search(r'\[所据版本\]\((https://[^)]+)\)',s)[1]
  taiyi=book=='太乙金华宗旨'
  vol='十三章本' if taiyi else ''
  pdf=dao/'性命圭旨·一山房刻本影印.pdf'
  for part in re.split(r'(?m)(?=^#{2,3} )',s)[1:]:
   if part.startswith('## '):
    vol=part.splitlines()[0][3:].strip()
    continue
   head,body=part[4:].split('\n',1)
   body=body.strip()
   label=head
   if head.endswith('节口诀'):label=head.replace('性命双修万神圭旨','')+'　'+body.splitlines()[0].strip()
   row=dict(cat='道家原著',group=book+' · '+vol,book=book,title=(label.translate(simp) if taiyi else label),rawtitle=label,body=body,doc=path(f),source=src,original=True,traditional=taiyi)
   if not taiyi and head in scan and pdf.exists():row['pdf']=path(pdf)+'#page='+str(scan[head])
   rows.append(row)
 elif f.parent.parent==classic and '### ' in s:
  book=f.parent.name[3:]
  vol=f.stem[3:]
  src=re.search(r'\[所据版本\]\((https://zh\.wikisource\.org/w/index\.php\?oldid=\d+)\)',s)
  for part in re.split(r'(?m)^### ',s)[1:]:
   head,body=part.split('\n',1)
   rows.append(dict(cat='经络典籍',group=book+' · '+vol,title=head.translate(simp),body=body.strip(),doc=path(f),rawtitle=head,source=src[1] if src else '',book=book))
 elif category=='原文与出处' and '### ' in s and '[视频定位]' in s:
  for part in re.split(r'(?m)^### ',s)[1:]:
   head,body=part.split('\n',1)
   m=re.search(r'\[视频定位\]\((.*?)#t=(\d+(?:\.\d+)?)\)',body)
   if not m:continue
   movie=(f.parent/unquote(m.group(1))).resolve()
   link=quote(Path(os.path.relpath(movie,p)).as_posix()) if movie.exists() and movie.suffix.lower()=='.mp4' else ''
   content=clean(body.replace(m.group(0),''))
   rows.append(dict(cat=f.parent.name,group=f.stem,title=head,body=content,doc=path(f),video=link,time=float(m.group(2))))
 else:
  rows.append(dict(cat=category,group='笔记',title=f.stem,body=clean(s),doc=path(f)))
clip=next((x for x in rows if x.get('anchor')=='clip-2'),None)
for row in rows:
 if row.get('anchor')=='zz-20-02' and clip and clip.get('video'):
  row.update(video=clip['video'],time=clip['time'],sample=True)
template=read(p/'检索页模板.txt')
data=json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
out=p/'打开知识库.html'
out.write_text(template.replace('/*VARIANTS*/',json.dumps(variants,ensure_ascii=False)).replace('/*RECORDS*/',data),encoding='utf8')
print('已更新',len(rows),'条，来源',len(files),'个文件。')
print(out)

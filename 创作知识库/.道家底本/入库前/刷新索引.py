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
simp=str.maketrans(variants)
for f in files:
 s=read(f)
 folder=f.relative_to(p).parts[0]
 category=folder[3:] if f.parent!=p else '使用说明'
 if f.parent.parent==classic and '### ' in s:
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
template=read(p/'检索页模板.txt')
data=json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
out=p/'打开知识库.html'
out.write_text(template.replace('/*VARIANTS*/',json.dumps(variants,ensure_ascii=False)).replace('/*RECORDS*/',data),encoding='utf8')
print('已更新',len(rows),'条，来源',len(files),'个文件。')
print(out)

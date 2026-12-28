from pathlib import Path
import re,json,os,urllib.parse as url
base=Path(__file__).resolve().parent
home=base.parent
def rel(folder,p):
 assert p.exists(),p
 return url.quote(Path(os.path.relpath(p,folder)).as_posix())
def write(f,s):
 f.parent.mkdir(parents=True,exist_ok=True)
 if not f.exists():f.write_text(s,encoding='utf8')
lines=['# 项目索引','', '点击对应的项目名称打开原有全书播放器。逐段笔记和播放器分别保存，成片链接指向原位置。','']
ix=base/'09 项目索引'
for book,code,folder,expected,record in [
 ('太乙金华宗旨','JH',home/'太乙金华宗旨/金绿版/成片',168,home/'太乙金华宗旨/金绿版/抖音发布记录/太乙金华宗旨-01'),
 ('性命圭旨','XM',home/'成片',701,home/'抖音发布记录/性命圭旨-20261216')]:
 player=folder/(book+'·全书讲读.html')
 entries=json.loads(player.read_text(encoding='utf8').split('const book=')[1].split(';\nconst $')[0])
 notes=base/'02 原文与出处'/book
 ref=folder/'原文与白话对照.md'
 expl=folder/'图版与制作说明.txt'
 lines+=[f'## [{book}]({rel(ix,player)})',f'[原文与白话]({rel(ix,ref)})　[制作说明与来源]({rel(ix,expl)})　[发布记录]({rel(ix,record)}/)','']
 if code=='JH':
  lines+=['[抖音合集管理详情](https://creator.douyin.com/creator-micro/content/collection/detail/7719861270417147938)　[金绿版封面]('+rel(ix,folder/'太乙金华宗旨·合集封面.jpg')+')','']
 count=0
 for n,ep in enumerate(entries,1):
  media=ep['media'];file=folder/(media+'.mp4'); note=notes/(media+'.md')
  data=[f'# 《{book}》{media}　{ep["total"]}',f'[原稿和版本说明]({rel(notes,ref)})　[素材来源]({rel(notes,expl)})　[横图]({rel(notes,folder/(media+".jpg"))})　[竖图]({rel(notes,folder/"分集竖封面 3比4"/(media+".jpg"))})','', '以下白话按既有视频稿整理。讲读举例、开场和结尾不作为古籍原句。请对照上下文阅读，古籍观点不作医疗建议。','']
  for j,q in enumerate(ep['passages']):
   s=q['time'];tm=f'{int(s)//60:02d}:{int(s)%60:02d}'
   orig=q['src'].strip()
   count+=int(bool(orig))
   tag='正文' if orig else '讲读补充'
   data+=[f'### {code}-{n:02d}-{j:03d}　{tm}　{q["head"]}　{tag}',f'[视频定位]({rel(notes,file)}#t={s:.3f})　{q["note"]}','']
   if orig:data+=['**原文**','','> '+orig.replace('\n','\n> '),'']
   data+=['**白话讲读**','',q['txt'],'']
  write(note,'\n'.join(data))
  lines.append(f'- [{media}]({rel(ix,note)})　{ep["total"]}　[成片]({rel(ix,file)})')
 lines.append('')
 print(book,len(entries),count)
 assert count==expected
write(ix/'已有项目.md','\n'.join(lines))
for f in base.rglob('*.csv'):
 data=f.read_bytes()
 if not data.startswith(b'\xef\xbb\xbf'):f.write_bytes(b'\xef\xbb\xbf'+data+b'\r\n')

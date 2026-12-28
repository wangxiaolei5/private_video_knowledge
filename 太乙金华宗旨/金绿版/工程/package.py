from book import *
import zipfile, shutil
from pathlib import Path
from PIL import Image
from datetime import timedelta
root=dest.parent
pub=root/'抖音发布材料'
def stamp(t):
 s=round(t)
 return f"{s//60:02}:{s%60:02}"
chapters=['太乙金华宗旨　全书导航','章节时间从本集开头算起，原文标题“百曰筑基”依正文作“百日筑基”。']
data=json.loads((pub/'核对/plan.json').read_bytes())
guide=(dest/(book+'·全书讲读.html')).read_text(encoding='utf8')
js=json.loads(guide.split("const book=")[1].split(";\nconst $")[0])
audit=json.loads(Path('audit.json').read_bytes())
assert len(js)==len(audit)==len(data['episodes'])==8 and not data['warnings']
total=0
stats=['《太乙金华宗旨》　金绿版成片核对','逐集核验音轨 SHA-256 和独立字幕文件，均与原版相同。八集均已通过 FFmpeg 视频及音频完整解码。分辨率 1920×1080，帧率 18 fps。','逐条比对字幕和原始解说稿，检查起止、顺序、字幕覆盖、音轨时长及选段画面。','下列音量为 FFmpeg volumedetect 计算的平均电平，单位 dBFS。','']
for n in range(1,9):
 j=js[n-1]
 plan=data['episodes'][n-1]
 assert j['media']==fn(n) and plan['no']==n
 assert ''.join((''.join(x['src'].split())) for x in j['passages'])==''.join(''.join(s.split()) for a in groups[n] for s in src[a][1:])
 assert all(o['time']<r['time'] for o,r in zip(j['passages'],j['passages'][1:]))
 assert plan['audio'] and plan['size']==[1920,1080] and abs(j['dur']-plan['seconds'])<.12
 assert plan['vertical_size']==[1080,1440] and plan['horizontal_size']==[1920,1080]
 assert Path(plan['video']).stem==Path(plan['horizontal']).stem==Path(plan['vertical']).stem==fn(n)
 total+=plan['seconds']
 chapters+=['',f"第{nums[n]}集　{titles[n]}　{stamp(j['dur'])}"]
 chapters.append('00:00　开篇')
 for ch in groups[n]:
  a=next(x for x in j['passages'] if x['note'].startswith('第'+nums[ch]+'章　'))
  chapters.append(stamp(a['time'])+'　'+src[ch][0].replace('百曰','百日'))
 if len(groups[n])==1:
  for row in j['passages'][5:-1:5]:chapters.append(stamp(row['time'])+'　'+row['head'])
 chapters.append(stamp(j['passages'][-1]['time'])+'　'+j['passages'][-1]['head'])
 stats.append(f"{fn(n)}　{stamp(plan['seconds'])}　{audit[n-1][2]} 条字幕　平均 {audit[n-1][3]} dBFS")
stats+=['',f"共 {timedelta(seconds=round(total))}，{sum(x[2] for x in audit)} 条字幕。","本文件仅记录本地检查，不代表平台审核结果。"]
(pub/'章节时间表.txt').write_text('\n'.join(chapters),encoding='utf-8-sig')
(pub/'成片核对.txt').write_text('\n'.join(stats),encoding='utf-8-sig')
shutil.copyfile('review.jpg',pub/'各集画面抽查.jpg')
assert Image.open(dest/'太乙金华宗旨·合集封面.jpg').size==(1080,1080)
with zipfile.ZipFile(dest/'八集竖封面-1080x1440.zip') as z:assert len(z.namelist())==8 and z.testzip() is None
package=root/'太乙金华宗旨·金绿版成片与抖音发布材料.zip'
with zipfile.ZipFile(package,'w',compression=zipfile.ZIP_STORED,allowZip64=True) as z:
 for directory in [dest,pub]:
  for p in sorted(directory.rglob('*')):
   if p.is_file() and p.name!='plan.json' and p.suffix!='.zip':
    z.write(p,p.relative_to(root))
with zipfile.ZipFile(package) as z:
 assert len([n for n in z.namelist() if n.endswith('.mp4')])==8
 assert z.testzip() is None
 print('ZIP',len(z.namelist()),package.stat().st_size)
print('\n'.join(stats))


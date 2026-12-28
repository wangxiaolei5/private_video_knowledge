from book import *
from PIL import Image,ImageOps
import zipfile,time,subprocess as sp
def call(*args):
 sp.run(args,check=True)
def command(name,*args):
 call(sys.executable,'-B',name,*args)
pub=Path('../抖音发布材料')
skill=Path.home()/'.codex/skills/douyin-series/scripts/series.py'
def ready(n):return Path(f'render/{n:02d}.done').is_file()
start=time.time()
while not all(ready(i) for i in range(1,9)):
 time.sleep(4)
 assert time.time()-start<720
 for log in ['odd.err','even.err']:
  if 'Traceback' in Path(log).read_text('utf8',errors='replace'):raise ValueError(log)
print('All files decoded. Verifying episode mapping.')
for n in range(1,9):
 assert Path(f'render/{n:02d}.sha').read_text().startswith('SHA256=')
 assert Path(f'render/{n:02d}.json').read_bytes()==Path(f'../../工程/render/{n:02d}.json').read_bytes()
sheet=Image.new('RGB',(1298,1470),'#ffdf8c')
coverpack=Path('../太乙金华宗旨·金绿版封面17张.zip')
with zipfile.ZipFile(coverpack,'w',zipfile.ZIP_STORED) as z:
 for k in range(8):
  art=dest/(fn(k+1)+'.jpg')
  vertical=dest/'分集竖封面 3比4'/art.name
  sheet.paste(Image.open(art).resize((640,360),Image.Resampling.LANCZOS),(6+646*(k%2),6+366*(k//2)))
  for file in [art,vertical]:z.write(file,file.relative_to(dest))
 album=dest/'太乙金华宗旨·合集封面.jpg'
 z.write(album,album.name)
with zipfile.ZipFile(coverpack) as z:assert len(z.namelist())==17 and z.testzip() is None
sheet.save(dest/'八集横封面预览.jpg',quality=94,subsampling=0)
command(str(skill),'check',str(pub/'发布清单.json'),'--out',str(pub/'核对'))
command('guide.py')
call('node','--check','guide-check.js')
command('audit.py')
command('package.py')
print('DONE')


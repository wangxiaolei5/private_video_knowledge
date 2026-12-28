from motion import *
def hashstream(f):
 return sp.check_output([ff,'-v','error','-i',str(f),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
for num in sys.argv[1:]:
 n=int(num)
 render(n)
 path=dest/(fn(n)+'.mp4')
 original=Path('../../成片')/path.name
 sp.run([ff,'-v','error','-xerror','-threads','3','-i',str(path),'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
 sig=hashstream(path)
 assert sig==hashstream(original)
 assert (dest/'独立字幕'/(fn(n)+'.srt')).read_bytes()==(original.parent/'独立字幕'/(fn(n)+'.srt')).read_bytes()
 Path(f'render/{n:02d}.sha').write_text(sig)
 Path(f'render/{n:02d}.done').write_text(str(path.stat().st_size))
 print('VERIFIED',n,sig,flush=True)


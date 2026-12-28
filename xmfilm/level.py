from motion import *
import shutil
n=12
v=dest/(fn(n)+'.mp4')
u=Path('render/12limited.mp4')
raw=Path('render/12mix.wav')
assert raw.exists()
sp.run([ff,'-hide_banner','-v','error','-y','-i',str(v),'-i',str(raw),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','144k','-ar','48000','-af','volume=-1.2dB,aresample=96000,alimiter=limit=0.62:attack=5:release=100:level=0:latency=1,aresample=48000','-movflags','+faststart',str(u)],check=True)
p=sp.run([ff,'-hide_banner','-nostats','-xerror','-i',str(u),'-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
e=p.stderr.decode('utf8','replace')
peak=float(re.findall(r'Peak:\s+(-?[\d\.]+) dBFS',e)[-1])
print(e[-820:])
assert peak<-.65
old=Path('render/12_unlimited.mp4')
assert not old.exists() and old.resolve().parent==Path('render').resolve() and v.resolve().parent==dest.resolve()
v.rename(old)
u.rename(v)
import audit
audit.check(n)

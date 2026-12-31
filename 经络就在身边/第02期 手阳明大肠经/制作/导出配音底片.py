from 节奏 import *
import subprocess as sp, imageio_ffmpeg
dest=out/'配音交接'
aux=dest/'剪辑参考'
aux.mkdir(parents=True,exist_ok=True)
src=next(out.glob('02 手阳明大肠经·一只手*.mp4'))
video=dest/'02 手阳明大肠经·无旁白底片.mp4'
audio=aux/'配乐与音效·无旁白.wav'
F=imageio_ffmpeg.get_ffmpeg_exe()
# Use the same deterministic score and foley up to the mix point, prior to voice addition.
code=read('混音.py')
assert code.count('mix+=v[:,None]')==1
exec(code.split('mix+=v[:,None]')[0])
assert np.max(abs(mix))<1
sf.write(audio,mix,R,subtype='PCM_24')
old=sf.read(D/'整混.wav',dtype='float32')[0]
err=np.max(abs((old-v[:,None])-mix))
print('Stem reconstruction max abs error',err,flush=True)
assert err<1.e-6
for a,b in [(165,167),(172,174)]:assert not np.any(mix[a*R:b*R])
sp.run([F,'-v','error','-xerror','-y','-i',str(src),'-i',str(audio),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-metadata','title=第02期 手阳明大肠经｜无旁白 · 含配乐与音效','-movflags','+faststart',str(video)],check=True)
def vhash(p):
 return sp.check_output([F,'-v','error','-i',str(p),'-map','0:v:0','-c:v','copy','-f','hash','-'])
assert vhash(src)==vhash(video)
r=sp.run([F,'-hide_banner','-nostats','-xerror','-i',str(video),'-f','null','-'],capture_output=True,check=True)
log=r.stderr.decode('utf8','ignore')
assert 'Duration: 00:03:50.00' in log and re.search(r'frame=\s*5520',log) and '1080x1920' in log
y=np.frombuffer(sp.check_output([F,'-v','error','-i',str(video),'-vn','-ac','1','-ar','48000','-f','f32le','-']),'float32')[:len(v)]
corr=np.corrcoef(y,mix.mean(axis=1))[0,1]
assert corr>.99
for a,b in [(165,167),(172,174)]:assert np.max(abs(y[a*R+600:b*R-600]))<1e-4
print(video.stat().st_size,audio.stat().st_size,round(corr,6),vhash(video))

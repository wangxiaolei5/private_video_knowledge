from 剪辑 import *
import soundfile as sf
movie=out/'02 手阳明大肠经·一只手翻过来，就是另一条经.mp4'
F=ff.get_ffmpeg_exe()
paths=[D/'成片工程'/(slug(j)+'.mp4') for j in range(1,52)]
def combine():
 for j,p in enumerate(paths):
  cap=cv2.VideoCapture(str(p))
  assert int(cap.get(cv2.CAP_PROP_FRAME_COUNT))==round((T[j+1]-T[j])*24),(j,p)
  cap.release()
 (d/'编排.txt').write_text(''.join("file '成片工程/"+p.name+"'\n" for p in paths),'utf8')
 sp.run([F,'-loglevel','error','-xerror','-y','-f','concat','-safe','0','-i',str(d/'编排.txt'),'-i',str(d/'整混.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-metadata','title=经络就在身边｜手阳明大肠经 · 一只手翻过来，就是另一条经',str(movie)],check=True)
 print(movie,movie.stat().st_size,flush=True)
def inspect():
 r=sp.run([F,'-hide_banner','-nostats','-xerror','-i',str(movie),'-filter:a','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 logs=r.stderr.decode('utf8','ignore');print(logs[-900:])
 assert '1080x1920' in logs and 'Duration: 00:03:50.00' in logs and '24 fps' in logs and re.search(r'frame=\s*5520',logs)
 aud=np.frombuffer(sp.check_output([F,'-v','error','-i',str(movie),'-vn','-ac','1','-ar','48000','-f','f32le','-']),'float32')
 assert abs(len(aud)/48000-230)<.04
 mix=sf.read(d/'整混.wav',dtype='float32')[0].mean(1)
 corr=np.corrcoef(mix,aud[:len(mix)])[0,1]
 print('audio corr',corr,flush=True)
 assert corr>.98
 for a,b in [(165,167),(172,174)]:
  assert np.max(abs(aud[48000*a+960:48000*b-960]))<.0005
 for a,b,s,i in subs:
  assert np.mean(aud[round(48000*a):round(48000*b)]**2)**.5>.02
 (d/'音画核验.txt').write_text(logs+f'\n母带相关系数 {corr}\n逐条字幕区间声音检测、警示两段静音通过。','utf8')
 cap=cv2.VideoCapture(str(movie));assert cap.isOpened()
 scale=168
 sheet=Image.new('RGB',(scale*9,299*6),'#fcf3da')
 def sample(t):
  cap.set(cv2.CAP_PROP_POS_FRAMES,round(t*24));ok,im=cap.read();assert ok
  return Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
 for j,p in enumerate(paths):
  tile=sample(mix_time(T[j],T[j+1],.74))
  sheet.paste(tile.resize((scale,299),Image.Resampling.LANCZOS),(scale*(j%9),299*(j//9)))
 sheet.save(d/'51镜抽检.jpg',quality=96)
 tiles=Image.new('RGB',(1080,1920))
 for j,t in enumerate([1.8,21,43,73,96.9,109,125.58,138.55,169.5]):
  tiles.paste(sample(t).resize((360,640),Image.Resampling.LANCZOS),(360*(j%3),640*(j//3)))
 tiles.save(out/'成片预览.jpg',quality=94)
 cap.release()
def mix_time(a,b,v):return a+v*(b-a)
if __name__=='__main__':
 combine()
 inspect()

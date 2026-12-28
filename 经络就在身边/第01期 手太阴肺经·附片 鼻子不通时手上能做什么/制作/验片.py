from 短片 import *
from scipy import signal
import soundfile as sf
p=out/'附片·鼻子不通时手上能做什么.mp4'
F=ff.get_ffmpeg_exe()
def run(args):
 return sp.run([F,'-hide_banner','-nostats','-xerror','-i',str(p),*args],stdout=sp.PIPE,stderr=sp.PIPE,check=True)
res=run(['-filter:a','ebur128=peak=true:framelog=verbose','-f','null','-'])
logs=res.stderr.decode('utf8','ignore')
print(logs[-1250:],flush=True)
assert '1080x1920' in logs and 'Duration: 00:01:30.00' in logs and '24 fps' in logs
assert re.search(r'frame=\s*2160',logs)
aud=np.frombuffer(run(['-vn','-ac','1','-ar','48000','-f','f32le','-']).stdout,'float32')
assert abs(len(aud)/48000-90)<.04
mix=sf.read(d/'混音.wav')[0].mean(1)
corr=np.corrcoef(mix,aud[:len(mix)])[0,1]
print('audio corr',corr,flush=True)
assert corr>.98
for a,b in [(18,20),(28,30),(89,90)]:
 y=aud[48000*a+960:48000*b-960];assert max(abs(y))<.0005
for a,b,s in captions:
 assert (np.mean(aud[round(48000*a):round(48000*b)]**2))**.5>.025
cap=cv2.VideoCapture(str(p));assert cap.isOpened()
sheet=Image.new('RGB',(1080,1920))
for j,t in enumerate([0.55,8,19,29,38,45.7,60,65.9,75.8,86,88.45,89.6]):
 cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*24))
 ok,im=cap.read();assert ok
 if j==11:assert np.max(im)<8
 else:assert im.mean()>70
 tile=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).resize((270,480),Image.Resampling.LANCZOS)
 sheet.paste(tile,(270*(j%4),480*(j//4)))
cap.release();sheet.crop((0,0,1080,1440)).save(d/'成片抽检.jpg',quality=95)
(d/'成片核验.txt').write_text(logs+'\n音轨与母带相关系数 '+str(corr)+'\n静场、片尾黑场和逐条字幕区间声音检测通过。','utf8')

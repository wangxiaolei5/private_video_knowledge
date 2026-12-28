from 短片 import *
import hashlib
original=out/'附片·鼻子不通时手上能做什么.mp4'
new=d/'待核对·收尾.mp4'
F=ff.get_ffmpeg_exe()
ref=art.parent/'第01期 手太阴肺经/制作/备份_手部修订/30_1-11_翻腕搭脉·修订.png'
assert ref.read_bytes()==next(art.glob('30_*.png')).read_bytes()
encode(9)
sp.run([F,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(d/'合并.txt'),'-i',str(original),'-map','0:v','-map','1:a','-map_metadata','1','-c','copy','-movflags','+faststart',str(new)],check=True)
def audio_digest(p):
 return sp.check_output([F,'-v','error','-i',str(p),'-map','0:a','-c','copy','-f','hash','-'])
assert audio_digest(original)==audio_digest(new)
def sample(p,t):
 cap=cv2.VideoCapture(str(p))
 assert cap.get(cv2.CAP_PROP_FRAME_COUNT)==2160 and cap.get(cv2.CAP_PROP_FPS)==24
 cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*24))
 ret,data=cap.read();cap.release();assert ret
 return data
for t in [1,49,77.875]:
 assert np.array_equal(sample(original,t),sample(new,t))
t=82.0
prev=sample(original,t); now=sample(new,t)
target=frame(t)[:,:,:3]
rect=np.s_[1210:1450,40:480]
for x in (prev,now):print('手部像素差',cv2.absdiff(x[rect],target[rect]).mean())
assert cv2.absdiff(now[rect],target[rect]).mean()<cv2.absdiff(prev[rect],target[rect]).mean()
cv2.imencode('.jpg',cv2.resize(now,(540,960),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,95])[1].tofile(str(d/'收尾预览.jpg'))
exec((d/'验片.py').read_text('utf-8-sig').replace("p=out/'附片·鼻子不通时手上能做什么.mp4'","p=new"))
new.replace(original)
print(original,original.stat().st_size)

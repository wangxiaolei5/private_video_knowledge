from 画台 import *
import zipfile
os.chdir(d)
v=out/'01 手太阴肺经.mp4'
F=ff.get_ffmpeg_exe()
def run(args):return sp.run([F,'-nostdin','-hide_banner',*args],capture_output=True,encoding='utf8',errors='replace',check=True).stderr
starts=[s['a'] for s in shots[1:] if s['id'].endswith('001')]+[358.5]
assert len(starts)==13
for i in range(12):
 c=cv2.VideoCapture(f'场{i+1:02}.mp4');assert c.get(7)==(starts[i+1]-starts[i])*fps,(i,c.get(7));c.release()
P('片段.txt').write_text(''.join(f"file '场{n:02}.mp4'\n" for n in range(1,13)),'utf8')
run(['-y','-f','concat','-safe','0','-i','片段.txt','-map','0:v','-c:v','copy','-an','-movflags','+faststart',str(v)])
print(v,v.stat().st_size,flush=True)
dat=[dict(n=n,a=cues[n][0],b=cues[n][1],tc=clock(cues[n][0])[3:8],sc=s['scene'],id=s['id'],text=lines[n],sub=wrap(n,lines[n])) for s in shots[1:] for n in s['nums']]
assert len(dat)==125 and all(x['b']==y['a'] for x,y in zip(dat,dat[1:]))
assert all(x['sub'].replace('\n','')==x['text'] for x in dat)
(out/'逐镜审片.html').write_text(P('审片.tpl').read_text('utf8').replace('__DATA__',json.dumps(dat,ensure_ascii=False)),'utf8')
r=run(['-xerror','-nostats','-i',str(v),'-map','0','-f','null','-'])
print(r[-740:],flush=True)
assert 'Audio:' not in r and '1080x1920' in r and '00:05:58.50' in r and re.search(r'frame=\s*8604',r)
P('验片.txt').write_text(r,'utf8')
cap=cv2.VideoCapture(str(v))
g=Image.new('RGB',(4*306,3*544),'#f7f0df')
m=Image.new('RGB',(10*144,9*256),'#f7f0df')
selected=[1,10,18,30,38,42,50,60,68,71,77,83]
for sh in shots[1:]:
 j=sh['j'];t=mix(sh['a'],sh['b'],.81 if j!=83 else .63)
 cap.set(1,round(t*fps));ok,im=cap.read();assert ok and im.std()>8,(j,t,im.std())
 pic=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
 if j in selected:
  i=selected.index(j);g.paste(pic.resize((306,544),Image.Resampling.LANCZOS),(i%4*306,i//4*544))
 m.paste(pic.resize((144,256),Image.Resampling.LANCZOS),((j-1)%10*144,(j-1)//10*256))
cap.set(1,8603);ok,last=cap.read();assert ok and last.mean()<3
cap.release();g.save(out/'成片抽帧.jpg',quality=94,subsampling=0);m.save('全镜.jpg',quality=92)
print('OK 83 shots, 125 cues, 8604 frames')

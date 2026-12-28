from motion import *
import io,struct
from PIL import ImageStat
import soundfile as sf
inspect=Image.new('RGB',(4*368,8*207))
report=[];count=0
for n in range(1,9):
 path=dest/(fn(n)+'.mp4')
 assert int(Path(f'render/{n:02d}.done').read_text())==path.stat().st_size
 d=json.loads(Path(f'render/{n:02d}.json').read_bytes())
 srt=(dest/'独立字幕'/(fn(n)+'.srt')).read_text(encoding='utf-8-sig')
 assert srt.count(' --> ')==len(d['cues'])
 assert all(0<=s<e<d['end'] and (not i or d['cues'][i-1][1]<=s) for i,(s,e,j,v) in enumerate(d['cues']))
 assert all(''.join(v for a,b,k,v in d['cues'] if k==j).strip()==r[2].strip() for j,r in enumerate(d['rows']))
 count+=len(d['cues'])
 with path.open('rb') as file:
  head=file.read(1000000)
 def trak(info):
  pos=head.index(info)
  start=head.rfind(b'mdhd',0,pos)
  hz,units=struct.unpack_from('>II',head,start+16)
  return units/hz
 video,audio=trak(b'vide'),trak(b'soun')
 assert abs(video-audio)<.15 and abs(audio-d['end'])<.15,(video,audio,d['end'])
 frames=round(video*FR)
 assert frames==round(d['end']*FR)==struct.unpack_from('>I',head,head.find(b'stsz')+12)[0]
 for idx,t in enumerate([3.8,d['marks'][2]+3,d['end']*.63,d['end']-4.5]):
  raw=sp.check_output([ff,'-loglevel','error','-ss',str(t),'-i',str(path),'-frames:v','1','-vf','scale=368:207','-f','image2pipe','-vcodec','png','-'])
  im=Image.open(io.BytesIO(raw))
  assert ImageStat.Stat(im.convert('L')).stddev[0]>8
  inspect.paste(im,(368*idx,(n-1)*207))
 z=sp.run([ff,'-hide_banner','-nostdin','-i',str(path),'-vn','-af','volumedetect','-f','null','-'],capture_output=True,check=True)
 vals=re.findall(r'(?:mean|max)_volume:\s*([-\d.]+) dB',z.stderr.decode('utf8','replace'))
 assert len(vals)==2 and -40<float(vals[0])<-10
 report.append([n,frames,len(d['cues']),*vals])
 print(report[-1],flush=True)
inspect.save('review.jpg',quality=95)
print(count)
Path('audit.json').write_text(json.dumps(report,indent=2))


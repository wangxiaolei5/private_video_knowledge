from pathlib import Path
import os,asyncio,json,sys,hashlib
import soundfile as sf
D=Path(__file__).resolve().parent
os.chdir(D)
sys.path.append(str(D.parents[2]/'xmfilm/deps'))
import edge_tts
cache=D/'分句';cache.mkdir(exist_ok=True)
lines=[]
for i,ln in enumerate(Path('旁白.txt').read_text('utf8').splitlines(),1):
 r,t=ln.split('|');v='zh-CN-YunxiNeural'
 s=t.replace('/','').replace('《','').replace('》','').replace('其孰能害之','其熟能害之').replace('虚己','虚己').replace('哎，让一让！','哎！让一让！')
 pitch={1:0,2:3,4:-2,6:5,10:1,12:-9,13:12,19:4,20:-4,24:-12,25:-10,26:-14,29:-12,34:-10,37:9}.get(i,-5)
 if i==19:v='zh-CN-YunyangNeural'
 s=s.replace('骨碌碌','咕噜噜').replace('竹篙','竹高')
 p=cache/(f'{i:02}_'+hashlib.sha1(f'{s}{v}{r}{pitch}'.encode()).hexdigest()[:7]+'.mp3')
 lines.append((i,r,t,s,v,p,pitch))
async def main():
 sem=asyncio.Semaphore(3)
 async def gen(row):
  i,r,t,s,v,p,pitch=row
  if p.exists():return
  async with sem:
   for k in range(4):
    try:
     data=bytearray();marks=[]
     async for z in edge_tts.Communicate(s,voice=v,rate=f'{int(r):+d}%',pitch=f'{pitch:+}Hz',boundary='WordBoundary').stream():
      if z['type']=='audio':data.extend(z['data'])
      if z['type']=='WordBoundary':marks.append([z['text'],z['offset']/1e7,z['duration']/1e7])
     assert len(data)>1150 and len(marks)>0
     p.with_suffix('.json').write_text(json.dumps(marks,ensure_ascii=False),'utf8')
     p.write_bytes(data);print(i,round(sf.info(p).duration,2),flush=True);return
    except Exception as e:print(str(e)[:120]);await asyncio.sleep(1.4+k)
 await asyncio.gather(*(gen(r) for r in lines))
if __name__=='__main__':asyncio.run(main())


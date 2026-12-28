from pathlib import Path
import os,asyncio,json,sys,hashlib
import soundfile as sf
D=Path(__file__).resolve().parent
os.chdir(D)
sys.path.append(str(D.parents[2]/'xmfilm/deps'))
import edge_tts
cache=D/'分句';cache.mkdir(exist_ok=True)
lines=[]
for i,ln in enumerate(Path('分句.txt').read_text('utf8').splitlines(),1):
 r,t=ln.split('|');v='zh-CN-YunxiNeural'
 s=t.replace('/','').replace('《','').replace('》','').replace(chr(34),'').replace(chr(39),'').replace('——','。')
 pitch={1:1,2:0,3:-5,4:-9,10:1,11:7,13:-13,14:-13,15:-13,16:-9,23:-11,26:-11,33:-8}.get(i,-5)
 if 17<=i<=21:v='zh-CN-YunyangNeural'; pitch=-14
 s=s.replace('栎社','立社').replace('曲辕','屈原').replace('楂梨','渣梨').replace('散木','伞木').replace('棺椁','棺果').replace('折断','哲断').replace('先应','先映')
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


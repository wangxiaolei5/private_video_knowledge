from book import *
import asyncio,edge_tts,json,time,sys,io,soundfile as sf
async def gen(n,i,b):
 name=key(n,b)
 if Path(name+'.json').exists():return
 t=spoken(''.join(line for j,line in b))
 for trial in range(7):
  try:
   buf=bytearray();w=[]
   async def run():
    async for e in edge_tts.Communicate(t,voice='zh-CN-YunxiNeural',rate='-6%',pitch='-4Hz',boundary='WordBoundary').stream():
     if e['type']=='audio':buf.extend(e['data'])
     else:w.append([e['text'],e['offset']/1e7,e['duration']/1e7])
   await asyncio.wait_for(run(),120)
   dur=sf.info(io.BytesIO(buf)).duration
   if not w or abs(w[-1][1]+w[-1][2]-dur)>1.7 or len(''.join(x[0] for x in w))<len(re.sub('[^一-鿿]','',t))*.95:raise ValueError((dur,w[-2:],t[-25:]))
   Path(name+'.mp3').write_bytes(buf)
   Path(name+'.json').write_text(json.dumps(w,ensure_ascii=False),encoding='utf8')
   print(n,i,name,len(t),round(dur,2),flush=True)
   return
  except Exception as e:
   print(n,i,trial,repr(e)[:245],flush=True);await asyncio.sleep(min(50,2**trial))
async def work():
 alln=[int(q) for q in sys.argv[1:]] or list(range(1,13))
 for loops in range(420):
  todo=[]
  for n in alln:
   f=Path(f'{n:02d}.txt')
   if not f.exists() or time.time()-f.stat().st_mtime<5:continue
   try:q=chunks(n)
   except Exception as e:print(n,'invalid',repr(e));continue
   for i,b in enumerate(q):
    if not Path(key(n,b)+'.json').exists():todo.append((n,i,b))
  if not todo:
   if all(Path(f'{n:02d}.txt').exists() for n in alln):break
   await asyncio.sleep(10)
  sem=asyncio.Semaphore(4)
  async def one(args):
   async with sem:
    await gen(*args)
    await asyncio.sleep(.8)
  await asyncio.gather(*(one(a) for a in todo))
asyncio.run(work())

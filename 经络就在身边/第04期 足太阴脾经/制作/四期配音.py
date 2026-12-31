from 四期台本 import *
import asyncio,edge_tts,numpy as np,soundfile as sf,subprocess as sp,imageio_ffmpeg as ff
sr=48000
def path(i):return voice/f'S{i:02d}.wav'
async def one(i,sem):
 if path(i).exists():return
 async with sem:
  for attempt in range(4):
   try:
    m=voice/f'S{i:02d}.mp3'
    c=edge_tts.Communicate(say(i),'zh-CN-XiaoxiaoNeural',rate='+23%',receive_timeout=25)
    await asyncio.wait_for(c.save(str(m)),40)
    x=np.frombuffer(sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-i',str(m),'-ac','1','-ar',str(sr),'-f','f32le','-']),np.float32)
    active=np.where(abs(x)>.004)[0]
    y=x[max(0,active[0]-2400):active[-1]+3700].copy()
    assert .55<len(y)/sr<12
    sf.write(str(path(i)),y,sr)
    print(i,round(len(y)/sr,2),flush=True);return
   except Exception as err:
    print(type(err),str(err)[:170],flush=True)
    if attempt==3:raise
    await asyncio.sleep(2+3*attempt)
async def batch():
 sem=asyncio.Semaphore(2)
 await asyncio.gather(*[one(i,sem) for i in words])
if __name__=='__main__':asyncio.run(batch())

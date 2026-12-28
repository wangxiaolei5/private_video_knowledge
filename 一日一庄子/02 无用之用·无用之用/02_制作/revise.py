from build import *
import build,film
V=D/'代入版'
duration,cues,words=json.loads((V/'时轴.json').read_text('utf8'))
delta=int((V/'shift.txt').read_text())
hd=out/'02 无用之用_v02.mp4'
sm=out/'手机试看·无用之用_v02.mp4'
def desk(t):
 back=t>60
 s=t-115 if back else t
 move=ease((s-1.6)/2.45) if back else 0
 offset=round(95+57*sin(s*.22))
 im=prop('table')[:,offset:offset+1080].copy()
 x=295+224*move+14*sin(.22*s)
 cup(im,x,885-23*move,t)
 times=[.32,1.84,4.48,8.18] if not back else [-4,-3,-2,-1]
 n=bisect.bisect_right(times,s)
 hit=0 if not n else s-times[n-1]
 dx=13*sin(44*hit)*exp(-6*hit)
 motion(im,phone(n if back else min(n,3)),759+dx+576*move,1014+99*move,1,-12-9*move)
 if n and hit<.53:
  for i in range(3):
   ln(im,952+29*i,698+37*i,963+32*i,668+37*i,'ffe7a0',6)
 if back:
  if move>.001:
   motion(im,prop('orange'),-300+471*move,1128,.81,13)
  row(im,'你可以很有用',267,93,window(s,-2,1.88))
  row(im,'不必时时刻刻都有用',277,78,ease((s-1.86)/.36))
 else:
  row(im,'你是不是这样的人？',261,86,window(t,-1,4.28))
  row(im,'总是先帮别人',258,103,window(t,4.23,8.21))
  row(im,'离了你可不行',258,101,window(t,8.14,11.04),c='8b3927')
  row(im,'上一次好好歇着',215,86,window(t,11.24,18.63))
  row(im,'是什么时候？',347,94,window(t,13.88,18.63),c='943719')
 return push(im,460,730,1+.079*ease(s/9)+.072*ease((s-10)/7))

def dusk(t):
 s=t-119.23
 im=shotbase(7,t,164-13*s)
 barge(im,1,325+s*56,1141,.78,t)
 reeds(im,t,-1,1664)
 for i,word in enumerate(['闲时','喜欢','喘息']):
  tag(im,702-190*i,309,word,'363829',85,ease((s-[.18,2.16,4.49][i])/.52))
 return im
def version(t):
 ot=t-delta/24
 if 18.37<=ot<109.72:return film.render(ot)
 if t<18.21:im=desk(t)
 elif t<25:
  im=take(1,14.25+(t-18.21)*.78)
  if t<19.01:im=blend(desk(t),im,ease((t-18.21)/.8))
  if ot>=17.8:im=blend(im,take(2,ot),ease((ot-17.8)/.4))
 elif t<119.23:
  im=desk(t)
  if ot<110.43:im=blend(take(23,ot),im,ease((ot-109.72)/.71))
 elif t<125.82:
  im=dusk(t)
  if t<119.96:im=blend(desk(t),im,ease((t-119.23)/.73))
 else:
  im=take(27,135.13+(t-125.82)*.625)
  if t<126.63:im=blend(dusk(t),im,ease((t-125.82)/.81))
 fadeShade(im,1070,.82)
 cv2.addWeighted(im,1,grain,.84,-107.52,im)
 if t>126.1:
  alpha=ease((t-126.1)/.7)
  veil(im,499,1453,621,195,'142523',.52*alpha)
  text(im,'一日一庄子',503,1416,49,'fff4d9','serif',630,8,False,alpha,True)
  text(im,'第二集    无用之用',503,1491,35,'fff4d9','serif',580,4,False,alpha,True)
 for a,b,s,n in words:
  if a<=t<b and n!=12:
   s=s.replace('"','').rstrip('，。；：—')
   z=min(65,843//len(s)-3)
   veil(im,494,1433,685,165,'152325',.54)
   text(im,s,496,1433,z,'fff9e9','serif',675,3,False,1,True)
   break
 if t>duration-.6:im=cv2.convertScaleAbs(im,alpha=1-ease((t-duration+.6)/.6))
 return im
build.render=version
if __name__=='__main__':
 jobs=[('新开头',0,12*24),('新开头二',12*24,24*24+delta),('新收尾',108*24+delta,122*24),('新片尾',122*24,duration*24)]
 with futures.ProcessPoolExecutor(3) as pool:
  clips=list(pool.map(make,jobs))
 parts=clips[:2]+[D/f'分段{i}.mp4' for i in range(2,9)]+clips[2:]
 build.Path('代入版/list.txt').write_text(''.join("file \'../"+x.name+"\'\n" for x in parts),'utf8')
 sp.run([ff,'-y','-loglevel','error','-f','concat','-safe','0','-i','代入版/list.txt','-i','代入版/旁白.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2:LRA=9','-ac','2','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-metadata','title=一日一庄子 · 无用之用','-shortest',str(hd)],check=True)
 print('HD ready',flush=True)
 sp.run([ff,'-y','-loglevel','error','-xerror','-i',str(hd),'-vf','scale=540:960:flags=lanczos','-c:v','libx264','-threads','6','-preset','veryfast','-crf','21','-c:a','aac','-b:a','112k','-movflags','+faststart',str(sm)],check=True)

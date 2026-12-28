from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'第01期 手太阴肺经'/'制作'))
import 画台 as g
from 画台 import *
d=D;out=d.parent
captions=json.loads((d/'字幕.json').read_text('utf8'))
starts=[0,6,11,20,30,41,54,62,67,78,90]
rust='9B3022'
# Original art stays untouched. Clean the old gold ring on the thumb.
rawimg=g.imgof
def cleaned(n):
 im=rawimg(n)
 if n!=35:return im
 pixels=np.array(im);mask=np.zeros(pixels.shape[:2],np.uint8)
 cv2.circle(mask,(529,966),75,255,11)
 return Image.fromarray(cv2.inpaint(pixels,mask,6,cv2.INPAINT_TELEA))
g.imgof=cleaned
def header(a=1):
 box(0,0,360,83,grad(0,21,0,83,paper,.96,0),a)
 seal(29,32,'经络',9.7,a);txt(46,32,'经 络 就 在 身 边',11.6,ink,'r',a,-1)
 txt(337,32,'01    /    手 太 阴 肺 经    ·    附 片',10.6,ink,'r',a,1)
 ln(22,51,338,51,brown,.53,.58*a)
def footer(t,i):
 a=1-ease((t-88)/.5)
 if i not in [1,2,3]:
  box(0,476,360,113,grad(0,476,0,578,paper,0,.96))
  box(0,589,360,51,paper,.96)
 # Keep caption cuts hard, for legibility at mobile size.
 for start,end,s in captions:
  if start<=t<end:
   z=min(18.2,309/len(s))
   txt(179,540,s,z,ink,'b')
   break
 txt(333,586,'本片只讲日常缓解，不能代替诊疗',11.65,rust,'r',a,1,.08)
def pin(x,y,u,v,s,t):
 side=1 if u>x else -1
 linepath([(x,y),(u-side*39,v),(u-side*19,v)],1,brown,.95)
 box(u-24,v-14,48,28,ink,.96,2.4)
 txt(u,v,s,17,light,b=.36)
 pt(x,y,1,4.6);dot(x,y,12+2*sin(t*3),brown,.75,.85)
def panel(y1,y2,n,x,y,k,u,v):
 g.C.save();g.C.clipRect(sk.Rect.MakeLTRB(0,y1,360,y2));pic(n,x,y,k,u,v);g.C.restore()
def intro(t):
 panel(0,314,2,170,182,1.37,194,216)
 panel(314,640,35,166,337,1.22,165,425)
 box(0,0,360,182,grad(0,72,0,182,paper,.91,0))
 box(0,311,360,6,paper)
 ln(0,314,360,314,brown,.55,.67)
 txt(180,98,'鼻子不通时',32,ink,b=.94)
 txt(180,138,'手上能做什么？',25,rust,b=.57)
 pin(194,216,79,263,'迎香',t)
 pin(165,425,274,380,'合谷',t)
def warning(i,t):
 pic(28);box(0,0,360,640,paper,.68)
 if i==1:
  txt(180,282,'先说什么人不能按',28,ink,b=.72)
  ln(135,319,225,319,red,.93)
  return
 a=i==2
 txt(37,124,'自行按揉前' if a else '出现这些情况',17,ink,'k',align=-1,b=.35)
 txt(322,124,'一   /   二' if a else '二   /   二',12,brown,'f',align=1)
 ln(37,149,321,149,brown,.6,.63)
 rows=['孕妇 · 儿童','皮肤破损 · 正在出血','服抗凝药者','以上不要自己按'] if a else ['按两三天不见好','越按越堵 · 出血 · 脸胀发热','停下来，去医院']
 for j,s in enumerate(rows):
  last=j==len(rows)-1
  y=391 if last else 193+59*j
  tt=([11,12.32,14.51,16.30] if a else [20,23.10,26.19])[j]
  v=ease((t-tt)/.37)
  if last:
   ln(37,351,321,351,red,.65,.27+.55*v)
   txt(36,y,s,29,rust,a=.28+.72*v,align=-1,b=.96)
  else:
   dot(41,y,2.5,red,.29+.71*v)
   txt(55,y,s,min(22.6,268/len(s)),rust,'k',.30+.70*v,-1,.66)
 if not a:
  txt(55,306,'症状加重，不必等两三天',15.3,rust,'r',.4+.6*ease((t-23)/.5),-1)
  txt(37,447,'突然闻不到气味，也应尽快就医',14,ink,'r',ease((t-26)/.7),-1)
def history(t):
 pic(26,180,320,1.08)
 box(0,0,360,640,ink,.105)
 a=ease((t-30)/.58);b=ease((t-35.32)/.6)
 box(20,142,320,284,paper,.94*a,2)
 ln(33,218,327,218,brown,.5,a*.65)
 txt(180,184,'古书与日常做法',23,ink,a=a,b=.64)
 ln(180,241,180,390,brown,.55,b*.67)
 for j,(x,h,k,f) in enumerate([(102,'取穴','针 · 灸','《针灸大成》卷七'),(258,'按揉','用指腹','后世日常做法')]):
  if not j:x=180-78*b
  v=a if not j else b
  txt(x,273,h,33,red if not j else ink,a=v,b=.95)
  txt(x,322,k,20,ink,a=v,b=.45)
  txt(x,370,f,13,brown,'r',v)
def point(t,i):
 nose=i==5
 k=1.86 if nose else 1.10+.26*ease((t-54)/6.1)
 x,y=(187,270) if nose else (180,284)
 if nose:pic(2,170,182,k,x,y)
 else:pic(35,166,337,k,x,y)
 box(0,0,360,200,grad(0,81,0,200,paper,.97,0))
 box(0,363,360,277,grad(0,363,0,504,paper,0,.98))
 txt(180,94,'迎 香' if nose else '合 谷',33,ink,b=.91)
 txt(180,139,'鼻翼外缘旁的鼻唇沟' if nose else '手背 · 第二掌骨中点靠拇指侧',15.4,ink,'r')
 # The dashed arc demonstrates direction and does not deform the face.
 pt(x,y,1,4.8)
 angle=2*pi*((t-41)/2.35) if nose else 0
 dot(x,y,24,brown,.78,1.02)
 dot(x,y,25.2,gold,.9,1.15)
 if nose:
  p=[(x+29*cos(v),y+29*sin(v)) for v in np.linspace(angle-4.53,angle,84)]
  linepath(p,1,light,3.4,.84)
  linepath(p,1,rust,1.8,1,end=True)
 else:
  dot(x,y,16+4*cos(t*3),light,.95,1.35)
  txt(285,374,'掌 背',13,ink,'f',b=.24)
 txt(180,430,'轻轻打圈  30–60 秒' if nose else '另一手拇指轻按  30 秒',21,rust,'k',b=.64)
 txt(180,467,'两侧都做   ·   以不痛为准' if nose else '位置示意   ·   不要用力掐',14.1,ink,'r')
def poem(t):
 pic(27)
 box(0,0,360,640,ink,.15)
 box(35,100,296,362,ink,.23,3);box(31,96,296,362,paper,.98,2)
 box(39,104,280,346,brown,.69,0,.66)
 txt(179,139,'四 总 穴 歌',20,ink,b=.54)
 ln(59,166,299,166,brown,.6,.69)
 for j,s in enumerate(['肚腹三里留','腰背委中求','头项寻列缺','面口合谷收']):
  x=267-58*j
  vtext(x,206,s,25.6,ink if j!=3 else rust,'k',.59 if j!=3 else 1,1.37)
 seq=[(93+25*cos(v),276+104*sin(v)) for v in np.linspace(-1.26,5.13,136)]
 linepath(seq,ease((t-64.14)/1.02),red,1.24)
 txt(178,415,'《针灸大成》卷四',14,brown,'f',b=.28)
def body(t):
 q=ease((t-67)/8.0);k=.73+.58*q
 dx=49-133*q;dy=52-35*q
 box(0,0,360,640,paper)
 # Extend the margins for the initial full-body view.
 pic(25,0,0,k,dx,dy)
 if dx>-48:
  box(0,0,dx+48,640,grad(dx,0,dx+48,0,paper,1,0))
 rw=dx+k*360
 if rw<402:
  box(rw-42,0,402-rw,640,grad(rw-42,0,rw,0,paper,0,1))
 v=lambda x,y:(dx+k*x,dy+k*y)
 route=[v(309,378),v(297,344),v(285,321),v(268,250),(*v(252,205),*v(263,154),*v(219,150)),v(205,150)]
 neck=[v(205,150),(*v(190,148),*v(197,127),*v(193,119)),(*v(191,107),*v(179,117),*v(169,120)),(*v(158,117),*v(175,113),*v(165,107)),v(159,103)]
 pr=ease((t-67.4)/3.94);pn=ease((t-71.33)/1.06)
 linepath(route,pr,'FFF0D0',2.7,.43)
 linepath(route,pr,'B22718',1.52)
 linepath(neck,pn,'B22718',1.37)
 if 0<pr<1:
  pa=sk.Path();pa.moveTo(*route[0])
  for b in route[1:]:
   if len(b)==2:pa.lineTo(*b)
   else:pa.cubicTo(*b)
  m=sk.PathMeasure(pa,False);xy,_=m.getPosTan(pr*m.getLength())
  glow(*xy,13,gold,.9);dot(*xy,1.9,light)
 for p,u,s in [(v(159,103),v(100,124),'迎香'),(v(297,344),v(219,326),'合谷')]:
  x,y=p;xx,yy=u
  ln(x,y,xx+16,yy,ink,.86)
  label(xx,yy,s,15)
  pt(x,y,1,3.5)
 box(0,0,360,61,grad(0,49,0,61,paper,1,0))
 lo=min(502,dy+640*k-3)
 box(0,lo-59,360,640-lo+59,grad(0,lo-59,0,lo,paper,0,1))
 label(83,261,'手阳明大肠经',16.5,1,ink,paper)
 txt(180,501,'经脉循行示意  ·  仅示一侧',12.5,ink,'r')
def close(t):
 pic(30)
 box(0,0,360,222,grad(0,140,0,222,paper,.88,0))
 txt(180,95,'可以试的一个小动作',22,ink,b=.6)
 txt(180,139,'不能替代诊断和治疗',26,rust,b=.82)
def frame(t,sc=3):
 arr=np.empty((640*sc,360*sc,4),np.uint8)
 surf=sk.Surface(arr,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 g.C=surf.getCanvas();g.C.scale(sc,sc);g.C.clear(col(paper))
 if t>=89:g.C.clear(col('000000'));return arr
 i=max(j for j,a in enumerate(starts) if a<=t)
 if i==0:intro(t)
 elif i<=3:warning(i,t)
 elif i==4:history(t)
 elif i<=6:point(t,i)
 elif i==7:poem(t)
 elif i==8:body(t)
 else:close(t)
 header();footer(t,i)
 if t>88.68:box(0,0,360,640,'000000',ease((t-88.68)/.32))
 return arr
def preview():
 sheet=Image.new('RGB',(360*4,640*3))
 for j,t in enumerate([1,7,17,27,38,46,58,66,67.4,73,76,82]):
  im=Image.fromarray(cv2.cvtColor(frame(t),cv2.COLOR_BGRA2RGB))
  sheet.paste(im.resize((360,640),Image.Resampling.LANCZOS),(j%4*360,j//4*640))
 sheet.save(d/'样张.jpg',quality=93)
if __name__=='__main__' and len(sys.argv)==1:preview()
def picture(t):
 return Image.fromarray(cv2.cvtColor(frame(t),cv2.COLOR_BGRA2RGB))
def encode(i):
 a,b=starts[i:i+2]
 dest=d/f'镜{i+1:02}.mp4'
 cmd=[ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgra','-r','24','-i','-','-an','-filter_threads','1','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-video_track_timescale','24000',str(dest)]
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 prev=None;st=time.time()
 for n in range(a*24,b*24):
  t=n/24
  active=i in (0,5,6,8) or i==2 and any(u<=t<=u+.5 for u in [11,12.32,14.51,16.3]) or i==3 and any(u<=t<=u+.85 for u in [20,23,26,26.19]) or i==4 and (t<=30.7 or 35.3<=t<=36) or i==7 and 64.1<=t<=65.3 or i==9 and t>=88
  key=n if active else next((s for a1,b1,s in captions if a1<=t<b1),'')
  if key!=prev:buf=frame(t);prev=key
  proc.stdin.write(memoryview(buf))
 proc.stdin.close();assert proc.wait()==0
 print(i+1,round(time.time()-st,1),flush=True)
def combine():
 (d/'合并.txt').write_text(''.join(f"file '镜{i+1:02}.mp4'\n" for i in range(10)),'utf8')
 dest=out/'附片·鼻子不通时手上能做什么.mp4'
 sp.run([ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(d/'合并.txt'),'-i',str(d/'混音.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-metadata','title=经络就在身边｜鼻子不通时手上能做什么？',str(dest)],check=True)
 print(dest,dest.stat().st_size)
if __name__=='__main__' and len(sys.argv)>1:
 from concurrent.futures import ProcessPoolExecutor
 if sys.argv[1]=='all':
  with ProcessPoolExecutor(3) as pool:list(pool.map(encode,[5,8,6,0,9,4,2,3,7,1]))
 elif sys.argv[1]!='mix':
  for i in sys.argv[1:]:encode(int(i)-1)
 combine()
 picture(.08).save(out/'封面.jpg',quality=96,subsampling=0)

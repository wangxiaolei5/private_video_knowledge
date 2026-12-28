from artframe import *
import bisect,time,subprocess as sp,os
sys.path.insert(0,str(prev/'encoder'))
import imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
FR=18
K=['left','moon','wide','right','dark','left','wide','orb','right','moon','wide','dark']
def pick(n,d,j):
 return script(n)[j-1][2] if j>=2 else ''
def scenes(n,d):
 rng=random.Random(n*643);order=arts[:];rng.shuffle(order)
 q=[];last=-2;used=0;carry=0
 a=d['marks']+[d['stop']+.48]
 # Subdivide long passages on phrase boundaries. Texture and text change together.
 for j,(ln,h,st) in enumerate(d['rows']):
  l=0 if not j else a[j];r=a[j+1]
  cuts=[l]
  if j>=2:
   dt=r-l
   pieces=max(1,int(dt/14+.45))
   for m in range(1,pieces):
    left=cuts[-1]
    possible=[s-.07 for s,e,jj,v in d['cues'] if jj==j and left+7<s<r-6]
    if possible:cuts.append(min(possible,key=lambda s:abs(s-(l+dt*m/pieces))))
  cuts.append(r)
  for k,(x,y) in enumerate(zip(cuts,cuts[1:])):
   idx=len(q)
   if used==len(order):rng.shuffle(order);used=0
   i=order[used];used+=1
   if i==last:i=arts[(arts.index(i)+4)%len(arts)]
   if j==0:i=heroart[n]
   if j==1:i=[0,8,18,141,145,47,48,69,0,67,32,144,146][n]
   last=i
   kind=K[(idx+n)%len(K)]
   s=0
   if j<2:kind=['title','open'][j]
   elif pick(n,d,j):
    if (j%4==2 and k==0) or (k==1 and j%3==0):kind='excerpt'
    elif d['rows'][j][1]=='日月相交' and not k:kind='lunar'
    elif d['rows'][j][1]=='坎离换爻' and not k:kind='gua'
   q.append((round(x*FR),round(y*FR),j,kind,i,rng.randrange(999999),s,pick(n,d,j)))
 q.append((q[-1][1],math.ceil(d['end']*FR),-1,'end',heroart[n],0,0,''))
 return q
def layout(n,d,scene):
 a,b,j,kind,i,seed,scan,q=scene
 bg=paint(n,d,j,'dark' if kind in ['gua','lunar'] else kind,i,random.Random(seed),scan,q)
 if kind in ['gua','lunar']:
  dd=ImageDraw.Draw(bg);dd.ellipse((989,100,1681,792),fill='#063f29')
  if kind=='gua':
   for x,l in [(1176,'坎'),(1494,'离')]:words(dd,x,680,l,51,WARM,'brush')
  else: words(dd,1335,677,'月有盈亏',39,WARM,'serif',8)
 return np.asarray(bg).copy()
def subtitle(t):
 t=t.strip('，。、；： ')
 f=font(56,'sans')
 x,y,w,h=f.getbbox(t)
 assert w<1680,(t,w)
 # Anti-aliased type with a hand-trimmed translucent shadow.
 a=Image.new('L',(w+40,104));d=ImageDraw.Draw(a)
 d.text((20-x,51-(y+h)/2),t,font=f,fill=255)
 z=np.asarray(a)
 edge=cv2.dilate(z,np.ones((5,5),np.uint8))
 back=cv2.GaussianBlur(edge,(21,21),4)
 alpha=cv2.addWeighted(edge,.69,back,.6,0)
 alpha=cv2.max(alpha,z)
 return cv2.merge([255-alpha]*3),cv2.merge([z,cv2.convertScaleAbs(z,alpha=.945),cv2.convertScaleAbs(z,alpha=.725)])
def addtext(im,obj):
 alpha,col=obj;h,w=alpha.shape[:2];x=(W-w)//2;y=908
 slot=im[y:y+h,x:x+w]
 cv2.multiply(slot,alpha,dst=slot,scale=1/255)
 cv2.add(slot,col,dst=slot)
def ease(k):
 k=max(0,min(1,k));return k*k*(3-2*k)
def decorate(im,scene,t,pr):
 a,b,j,kind,i,seed,scan,q=scene
 if kind in ('end','excerpt'):return
 dark=kind in ['title','orb','plate','open','dark','gua','lunar']
 if kind in ('title','orb','open','moon','dark','gua','lunar'):
  cx,cy,r={'title':(960,470,373),'orb':(960,449,360),'moon':(585,476,386)}.get(kind,(1335,446,399))
  ang=t*.086+seed*.13
  if kind=='title':ang=1.31+pr*.63
  for k in range(2):
   theta=ang+math.pi*k;pt=(cx+int(math.cos(theta)*r),cy+int(math.sin(theta)*r))
   if kind=='title' and k==1:continue
   color=(255,241,152) if dark else (19,86,44)
   cv2.ellipse(im,(cx,cy),(r,r),0,math.degrees(theta)-18,math.degrees(theta),color,2,cv2.LINE_AA)
   cv2.circle(im,pt,6,color,-1,cv2.LINE_AA)
   cv2.circle(im,pt,12,color,1,cv2.LINE_AA)
 if kind=='gua':
  # Move only the middle line between the two trigrams.
  q=ease((pr-.32)*3.0)
  for ii,x in enumerate([1176,1494]):
   for u in [-1,0,1]:
    gap=int([26,0][ii] if u else [26*q,26*(1-q)][ii])
    color=(255,236,155) if u else (255,174,16)
    for l,r in [(-107,-gap),(gap,107)]:
     cv2.rectangle(im,(x+l,430+u*70-14),(x+r,430+u*70+14),color,-1)
  if q>.5:
   cv2.rectangle(im,(1110,632),(1570,716),(6,63,41),-1)
   im[636:716,1110:1570]=gua_text()
 if kind=='lunar':
  cut=math.cos(2*math.pi*pr)
  cv2.circle(im,(1335,417),163,(255,214,71),-1,cv2.LINE_AA)
  cv2.ellipse(im,(1335,417),(164,164),0,90 if pr<.5 else -90,270 if pr<.5 else 90,(6,63,41),-1,cv2.LINE_AA)
  cv2.ellipse(im,(1335,417),(round(163*abs(cut)),163),0,0,360,(6,63,41) if cut>0 else (255,214,71),-1,cv2.LINE_AA)
 if kind in ('wide','left','right') and seed%4!=0:
  side=1 if kind=='right' else -1
  for k in range(5):
   u=pr
   x=int(W*.5+side*((u-.5)*W*1.31-96*k))
   y=int(215+18*k+34*math.sin(t*.53+k*.6)+8*(k*k%7))
   if x<5 or x>1915:continue
   span=[16,12,20,13,11][k];flap=.42*math.sin(k*1.3+t*4.7)+.22
   for dx in [-span,span]:
    pts=np.array([[x,y],[x+dx*.45,y-abs(dx)*(.22+flap*.48)],[x+dx,y-abs(dx)*flap],[x+dx*.47,y-abs(dx)*(.1+flap*.42)]],np.int32)
    cv2.fillConvexPoly(im,pts,(2,46,29),cv2.LINE_AA)
 if dark:
  for k in range(27):
   x=int((seed*7+k*527+13*math.sin(k*3+t*.36)+t*6)%1920)
   y=int((seed+k*371-t*(11+k%11))%950)
   if 285<x<1600 and y<757:continue
   br=.5+.49*math.sin(t*.9+k)
   cv2.circle(im,(x,y),1+k%2,(int(155+br*100),int(115+br*125),int(15+br*112)),-1,cv2.LINE_AA)
@lru_cache(1)
def gua_text():
 b=Image.new('RGB',(460,80),'#063f29')
 for x,l in [(66,'坤'),(384,'乾')]:words(ImageDraw.Draw(b),x,42,l,51,WARM,'brush')
 return np.asarray(b)
def render(n,limit=0):
 d=json.loads(Path('render/%02d.json'%n).read_bytes());s=scenes(n,d)
 cues=d['cues'];ct=[e[0] for e in cues];dest.mkdir(exist_ok=True)
 sec=min(d['end'],limit) if limit else d['end']
 output=str(dest/(fn(n)+'.mp4')) if not limit else 'render/样片.mp4'
 ad=str(Path('../../成片')/(fn(n)+'.mp4'))
 cmd=[ff,'-v','error','-nostdin','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','yuv420p','-r',str(FR),'-i','-','-i',ad,'-map','0:v:0','-map','1:a:0',*(['-t',str(sec)] if limit else []),'-c:v','h264_nvenc','-preset','p4','-rc','vbr','-cq','24','-b:v','0','-maxrate','2650k','-bufsize','5300k','-g','60','-bf','2','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','-metadata','title=太乙金华宗旨 · '+fn(n),output]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 t0=time.time();last=None;cueidx=None;new=np.empty((H,W,3),'uint8');mat=np.empty((2,3),'f');mat.fill(0)
 buf=np.empty((3*H//2,W),'uint8')
 count=0
 try:
  for ix,sc in enumerate(s):
   a,b,j,kind,i,seed,scan,q=sc
   if a>=round(sec*FR):break
   bg=layout(n,d,sc)
   if ix==0 and not limit:Image.fromarray(bg).save(dest/(fn(n)+'.jpg'),quality=96,subsampling=0)
   if ix==0:bg=np.asarray(shade(Image.fromarray(bg)))
   kmax=min(round(sec*FR),b)
   for k in range(a,kmax):
    t=k/FR;u=(k-a)/(b-a);v=u if seed%2 else 1-u
    zoom=.019 if kind=='excerpt' else .043 if kind in ('wide','left','right','title') else .026
    z=1.002+zoom*(v*.68+.32*ease(v))
    mat[0,0]=mat[1,1]=z
    mat[0,2]=(1-z)*(500+(seed%900));mat[1,2]=(1-z)*(343+seed%304)
    cv2.warpAffine(bg,mat,SIZE,dst=new)
    decorate(new,sc,t,u)
    if k==b-1:lastim=new.copy()
    if last is not None and k-a<10:
     mix=ease((k-a+1)/11);cv2.addWeighted(new,mix,last,1-mix,0,dst=new)
    if k==0 or k<FR:cv2.convertScaleAbs(new,dst=new,alpha=ease((k+6)/(FR+6)))
    if k/FR>sec-1:cv2.convertScaleAbs(new,dst=new,alpha=ease((sec-t)))
    h=bisect.bisect_right(ct,t)-1
    if h>=0 and t<cues[h][1]:
     if cueidx!=h:caption=subtitle(cues[h][3]);cueidx=h
     addtext(new,caption)
    cv2.cvtColor(new,cv2.COLOR_RGB2YUV_I420,dst=buf)
    p.stdin.write(memoryview(buf));count+=1
   if kmax==b:last=lastim
   if ix%12==0:print(f'{n:02d} {ix+1}/{len(s)} {kmax/FR:.1f}s {count/(time.time()-t0):.1f}fps',flush=True)
 finally:
  p.stdin.close();rc=p.wait()
 assert rc==0 and count==round(sec*FR),(rc,count,sec)
 print('RENDERED',n,sec,count,round(time.time()-t0),flush=True)
if __name__=='__main__':
 render(int(sys.argv[1]),float(sys.argv[2]) if len(sys.argv)>2 else 0)


from book import *
def read(s):return (prev/s).read_text(encoding='utf8')
def save(s,t):Path(s).write_text(t,encoding='utf8')
a=read('artframe.py')
a=a[:a.index('def badge')].replace("'assets/'+face+'.ttf'","str(prev/'assets'/(face+'.ttf'))").replace("cv2.imread('assets/%03d.jpg'%i)","cv2.imread(str(prev/'assets'/('%03d.jpg'%i)))").replace("if img is None:img=cv2.imread('assets/018.jpg')","assert img is not None,i").replace('heroart=[0,18,47,32,8,141,69,93,144,38,146,48,18]','heroart=[0,47,8,145,18,144,69,38,141]')+'''
def badge(d,n,x,y,light=False):
 words(d,x,y,'太乙金华宗旨  ·  第'+nums[n]+'集',29,GOLD if light else TAN,'serif',5)
def flower(d,x,y,r,c):
 for k in range(12):
  a=k*math.pi/6
  points=[]
  for u in np.linspace(0,2*math.pi,95):
   length=r*(.5+.5*math.cos(u))
   angle=a+.34*math.sin(u)
   points.append((x+length*math.cos(angle),y+length*math.sin(angle)))
  d.line(points,fill=c,width=2)
def title(n,ending=False,form='h'):
 w,h={'h':SIZE,'v':(1080,1440),'s':(1080,1080)}[form]
 x=w//2;y=h//2
 im=art(heroart[n],(w,h),night,(.52,.59),1.035)
 im=Image.blend(im,Image.new('RGB',(w,h),'#031819'),.29)
 d=ImageDraw.Draw(im,'RGBA')
 if ending:
  words(d,x,194,book,113,WARM,'brush',11)
  line(d,x,308,274,GOLD)
  for j,s in enumerate(['十三章本    维基文库《太乙金华宗旨》','参校    殆知阁藏外道书','画作    克利夫兰艺术博物馆开放馆藏','普通话合成解说    原创古风配乐']):
   d.text((x,394+j*77),s,fill=WARM,font=font(35),anchor='mm')
  d.text((x,777),'古籍讲读，供文化欣赏。请勿强行调息、追逐异象或代替诊疗。',fill=GOLD,font=font(30),anchor='mm')
  d.text((x,905),('下集  ·  '+titles[n+1] if n<8 else '全  书  终'),fill=WARM,font=font(46),anchor='mm')
  return im
 if form=='h':y=470
 r=373 if form=='h' else 408
 astro(d,x,y,r,(245,206,130,150))
 flower(d,x,y,r-36,(248,202,131,62))
 ring(d,x,y,r-66,(240,199,128,79))
 main=176 if form=='h' else 133
 words(d,x,y-204,'全 书 白 话 讲 读',34,GOLD,'serif',3)
 for z in [-1,1]:line(d,x+z*304,y-204,79,GOLD,1)
 words(d,x-24,y-7,book,main,WARM,'brush',6)
 seal(d,x+int(main*3.39),y+14,vol[n] if form!='s' else '合集',36)
 if form!='s':
  words(d,x,y+180,'第'+nums[n]+'集  ·  '+titles[n],55,GOLD,'serif',4)
 else:
  words(d,x,y+161,'十 三 章 本',40,GOLD,'serif',8)
 return shade(im) if form=='h' else im
def illuminated(i):return None
'''
a+=read('artframe.py').split('def paint(')[1].join(['def paint(','']) if False else 'def paint('+read('artframe.py').split('def paint(')[1]
a=a.replace("lab=section(n) if j!=1 else (sub[n] if n>=4 else section(n))","lab=q or subs[n]").replace("'性命双修万神圭旨'","book").replace("'性命圭旨'","book").replace("'圭旨'","'金华'").replace("min(128,1180//len(h))","min(116,585//len(h))").replace("words(dd,x,y-165,vol[n],36","words(dd,x,y-165,'第'+nums[n]+'集',33")
a=a.replace("if j==0:return title(n)","if j==0:return title(n)\n if kind=='excerpt':return excerpt(n,d,j,i,pos)")
a+='''
def excerpt(n,d,j,i,pos):
 im=art(i,SIZE,night,pos)
 im=Image.blend(im,Image.new('RGB',SIZE,'#081717'),.29)
 dd=ImageDraw.Draw(im,'RGBA')
 k,h,q,st=script(n)[j-1]
 ch,b=map(int,k.split('.'))
 s=src[ch][b].replace(' ','').replace('\\n','')
 x=s.find(q)
 left=max(0,x-34);right=min(len(s),left+98);left=max(0,right-98)
 text=s[left:right]
 panel=paper().crop((0,0,794,718))
 pd=ImageDraw.Draw(panel)
 pd.rectangle((27,24,765,694),outline=TAN,width=2)
 pd.rectangle((37,36,754,684),outline=TAN,width=1)
 for c in range(7):
  xx=678-c*99
  for rr,cc in enumerate(text[c*14:(c+1)*14]):
   yy=78+rr*44
   if x<=left+c*14+rr<x+len(q):pd.rectangle((xx-23,yy-22,xx+23,yy+22),fill='#ebc38c')
   words(pd,xx,yy,cc,37,INK,'serif')
 im.paste(panel,(948,82))
 badge(dd,n,470,222,True)
 line(dd,470,282,163,GOLD)
 words(dd,470,418,h,min(114,725//len(h)),WARM,'brush',3)
 words(dd,470,575,'原文节选  ·  第'+nums[ch]+'章',33,GOLD,'serif',4)
 seal(dd,470,704,'金华',34)
 return shade(im)
'''
save('artframe.py',a)
m=read('motion.py')
m=m[:m.index('pc=')]+'''def pick(n,d,j):
 return script(n)[j-1][2] if j>=2 else ''
'''+m[m.index('def scenes'):]
m=m[:m.index('   if n==1 and j==3')]+'''   last=i
   kind=K[(idx+n)%len(K)]
   s=0
   if j<2:kind=['title','open'][j]
   elif pick(n,d,j):
    if (j%4==2 and k==0) or (k==1 and j%3==0):kind='excerpt'
    elif d['rows'][j][1]=='日月相交' and not k:kind='lunar'
    elif d['rows'][j][1]=='坎离换爻' and not k:kind='gua'
'''+m[m.index('   q.append((round'):]
m=m.replace('性命圭旨','太乙金华宗旨').replace("sys.path.insert(0,'encoder')","sys.path.insert(0,str(prev/'encoder'))").replace('FR=15','FR=18').replace("if kind=='plate'","if kind=='excerpt'").replace("if kind=='end':return","if kind in ('end','excerpt'):return")
save('motion.py',m)


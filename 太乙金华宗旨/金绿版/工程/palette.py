from pathlib import Path
base=Path('../../工程')
a=(base/'artframe.py').read_text('utf8')
a=a[:a.index("INK=")]+"""INK='#052f21';GOLD='#ffdd67';WARM='#ffefae';RED='#0a5935';TAN='#865413'
"""+a[a.index('@lru_cache'):]
a=a.replace('#f2d1a6','#ffcd4a').replace('#fff0cf','#ffeb8e')
a=a[:a.index('night=ramp')]+"""night,jade,rust=range(3)
"""+a[a.index('arts=['):]
a=a[:a.index('; g=cv2.LUT')]+"""
 p=np.percentile(g[::5,::5],[1,10,21,32,45,68,93,99.8])
 colors=[(4,36,23),(7,62,38),(21,99,57),(75,132,70),(184,145,48),(234,175,43),(255,209,78),(255,230,135),(255,245,188),(255,251,211)]
 if pal==jade:colors[2:6]=[(13,87,51),(44,125,72),(121,152,72),(225,173,53)]
 if pal==rust:colors[3:6]=[(84,122,54),(183,126,34),(240,167,34)]
 # Blend the image histogram with a regular scale so that mist retains soft transitions.
 levels=.87*np.r_[0,p,255]+.13*np.linspace(0,255,len(colors))
 lut=ramp(list(zip(levels,colors)))
 return Image.fromarray(cv2.LUT(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),lut.reshape(256,1,3)))
def glow(im,x,y,rx,ry,strength=.94):
 w,h=im.size
 Y,X=np.mgrid[0:h:6,0:w:6]
 v=np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2)
 u=np.clip((1.58-v)/.88,0,1)
 alpha=Image.fromarray(np.uint8(strength*255*u*u*(3-2*u))).resize(im.size,Image.Resampling.BILINEAR)
 bg=np.stack([255-16*v,231-47*v,142-87*v],2).clip(0,255).astype(np.uint8)
 im.paste(Image.fromarray(bg).resize(im.size),(0,0),alpha)
 return im
"""+a[a.index('@lru_cache(1)'):]
a=a.replace('[242,231,203]','[255,220,125]').replace('3,-7,H','10,-18,H').replace('739,1094,cap=.97','727,1010,cap=.98').replace('(5,19,23)','(2,39,25)')
a=a.replace("im=Image.blend(im,Image.new('RGB',(w,h),'#031819'),.29)","im=glow(im,x,544,740,615,.97) if ending else glow(im,x,470 if form=='h' else y,690 if form=='h' else 526,404 if form=='h' else 475)")
a=a.replace("im=Image.blend(im,Image.new('RGB',SIZE,'#021517'),.41)","im=glow(im,960,449,513,435) if kind=='orb' else glow(im,504,415,575,450)")
a=a.replace("im=Image.blend(im,Image.new('RGB',SIZE,'#081717'),.29)","im=glow(im,470,436,508,464)")
a=a[:a.index('def badge')]+a[a.index('def badge'):].replace('GOLD','INK').replace('WARM','INK')
for source,target in [('245,206,130,150','78,68,12,166'),('248,202,131,62','147,77,0,78'),('240,199,128,79','134,82,0,116'),('253,215,146,189','59,74,21,185'),('245,213,149,130','116,83,12,135'),('240,204,139,176','55,77,11,195'),('249,238,207,227','255,228,134,240'),('100,68,29,196','65,82,9,210')]:a=a.replace(source,target)
a=a.replace('if x<=left+c*14+rr<x+len(q):pd.rectangle','hit=x<=left+c*14+rr<x+len(q)\n   if hit:pd.rectangle').replace('#ebc38c','#0a5735').replace('cc,37,INK','cc,37,WARM if hit else INK')
a=a.replace("ring(dd,x,y,r+6,INK)","ring(dd,x,y,r+6,GOLD)").replace("return shade(im) if form=='h' else im","return im")
Path('artframe.py').write_text(a,encoding='utf8')
m=(base/'motion.py').read_text('utf8')
for src,dst in [('#143737','#063f29'),('(20,55,55)','(6,63,41)'),('alpha=.973','alpha=.945'),('alpha=.876','alpha=.725'),('(255,232,171) if dark else (168,58,31)','(255,241,152) if dark else (19,86,44)'),('(240,217,171)','(255,236,155)'),('(239,131,82)','(255,174,16)'),('(249,217,159)','(255,214,71)'),('(28,44,42)','(2,46,29)'),('90+br*153','155+br*100'),('95+br*101','115+br*125'),('90+br*36','15+br*112')]:m=m.replace(src,dst)
m=m.replace("ad='render/%02dmix.wav'%n","ad=str(Path('../../成片')/(fn(n)+'.mp4'))").replace("ad,'-t',str(sec),","ad,'-map','0:v:0','-map','1:a:0',*(['-t',str(sec)] if limit else []),")
m=m[:m.index("'-c:a','aac'")]+"'-c:a','copy',"+m[m.index("'-movflags'"):]
m=m.replace('math.ceil(sec*FR)','round(sec*FR)').replace('quality=94','quality=96,subsampling=0')
Path('motion.py').write_text(m,encoding='utf8')
Path('covers.py').write_text((base/'covers.py').read_text('utf8').replace('#efe5d2','#ffe39a'),encoding='utf8')


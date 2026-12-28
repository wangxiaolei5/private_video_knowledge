from objects import *
@lru_cache(3)
def valley(k):
 a=cv2.copyMakeBorder(prop('valley'+str(k)),1060,590,0,0,cv2.BORDER_REPLICATE)
 a[:1060]=cv2.resize(cv2.blur(a[1060:1140],(61,45)),(1800,1060))
 oak=prop('oak')
 if k==4:
  oak=oak.copy()
  for i,m in enumerate([.43,.62,.81]):oak[:,:,i]=cv2.convertScaleAbs(oak[:,:,i],alpha=m,beta=4)
  ell(a,1388,912,117,117,'ffefcc')
  glow(a,1388,912,385,.6)
  for j in range(194):ell(a,(j*353)%1800,(j*429)%1269,1,1,'b8b6a0')
 overlay(a,oak,932,1870)
 return a
def view(k,x,y,z):
 a=valley(k)
 m=np.array([[z,0,540-x*z],[0,z,960-(y+1060)*z]])
 return cv2.warpAffine(a,m,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
def grove(k,t,x,y,z,group=0):
 im=view(k,x,y,z)
 def loc(a,b):return 540+(a-x)*z,960+(b-y)*z
 def P(a,b,u,v,walk=False,face=1,gesture=0,offset=0):
  person(im,*loc(a,b),u*z,t+offset,v,walk,face,gesture)
 if group==1:
  dx=(t-17.75)*83
  P(320+dx,1509,.855,0,True)
  P(175+dx,1526,.855,1,True,offset=.37)
 if group==2:
  for j,(a,b,u,f) in enumerate([(398,1360,.78,1),(757,1381,.92,-1),(1136,1384,.95,1),(1392,1395,1,-1),(545,1450,1.1,-1),(920,1485,1.47,1),(1242,1491,.84,-1)]):
   ox(im,*loc(a,b),z*u,t+j*.47,f)
 if group==3:
  for j in range(15):
   a=263+j*89;b=1368+35*(j%3)
   P(a,b,.75+.028*(j%5),[4,2,3,2,4][j%5],False,1 if a<928 else -1,.45+.41*sin(j**2+t))
  a=356+124*(t-30.38)
  P(a,1540,1.27,0,True)
  P(a-230,1556,1.19,1,True,offset=.41)
 if group==4:
  a=min(779,603+(t-35.55)*116)
  P(a,1512,1.19,1,a<779,1,window(t,37,42.63)*(.78+.16*sin(5*t)),.35)
  P(1000,1514,1.24,0,False,-1,window(t,43,45.3,.26)*(.73+.24*cos(t*12.7)))
 if group==5:P(793,1460,1,0,False,1,.21)
 motes(im,t,k==4)
 return im
def headline(im,s,y=247,z=100):
 veil(im,520,y,608,236,'fef0ce',.83)
 row(im,s,y,z)
def quote(t,second):
 s=t-(98.22 if second else 83.01)
 im=shotbase(5,t,47+6*s)
 willow(im,t,-1)
 veil(im,507,714,520,846,'fff7de',.63)
 text(im,'庄子·人间世',257,493,44,'85391d','serif',600,10,True)
 seal(im,256,745,'庄子',54)
 a,b=('人皆知有用之用','而莫知无用之用也') if second else ('桂可食故伐之','漆可用故割之')
 for j,words in enumerate([a,b]):
  z=103 if second else 113
  start=((1.15,3.44) if second else (1.5,5.47))[j]
  for i,c in enumerate(words):
   yy=339+i*(z+6)+(34 if i>=3 and not second else 0)
   text(im,c,659-204*j,yy,z,'8a331c' if second and j==1 and i in (3,4) else '253d3a','brush',op=ease((s-start-i*.083)/.42))
 barge(im,0,301+21*s,1250,.43,t)
 reeds(im,t,1,1759)
 return im
cuts=[0,14.24,17.8,22.73,25.73,30.47,35.54,42.82,45.91,47.14,48.86,50.47,52.31,54.18,58.37,65.2,70.39,72.53,74.32,79.48,83.02,91.19,94.63,98.19,109.73,124.68,130.01,135.13,T]
def take(k,t):
 s=t-cuts[k];p=ease(s/(cuts[k+1]-cuts[k]))
 if k==0 or k==24:return desk(t)
 if k==1 or k==27:
  im=grove(3 if k==1 else 7,t,903,793,.619+.046*p)
  if k==1:
   row(im,'一日一庄子',181,43,style='serif',gap=18)
   row(im,'无用之用',327,135,x=500)
   seal(im,827,325,'庄子',49)
  else:
   row(im,'留点「没用」给自己',224,87)
   row(im,'才留得住自己',361,96,c='8e3922')

  return im
 if k==2:
  im=grove(3,t,557+s*61,1215-245*p,1.18-.32*p,1)
  headline(im,'曲辕　栎社树',244,80)
  ell(im,473,246,7,7,'a73e21')
  return im
 if k==3:return grove(3,t,729+s*98,1304,1.37-.11*p,2)
 if k==4:return grove(3,t,913,1198-527*p,1.57-.72*p)
 if k==5:return grove(3,t,618+49*s,1286,1.11+.12*p,3)
 if k in (6,7):
  z=1.91+.25*p if k==6 else 2.32+.2*p
  im=grove(3,t,817+65*ease(s/1.9) if k==6 else 962,1396,z,4)
  if k==7:
   a=ease((s-1.29)/.46)
   veil(im,493,329,442,262,'fff1ce',.87*a);row(im,'散木',328,142,a);seal(im,718,339,'栎社',41,a)
  return im
 if k in range(8,13):
  im=shotbase(5,t,110+5*s)
  study(im,k-8,p)
  row(im,['沉','烂','碎','渗脂','虫蛀'][k-8],330,174,c='8d351f')
  return push(im,519,902,1+.06*p)
 if k==13:
  im=grove(3,t,901,927,.92-.28*p,5)
  if p>.35:
   row(im,'无所可用',223,98,ease((p-.35)*4))
   row(im,'故能若是之寿',354,82,ease((p-.68)*4),c='8f3e23')
  return im
 if k==14:
  im=grove(4,t,901,854+81*p,.639+.23*p,5)
  tag(im,262,330,'夜半入梦','ffeac7',78,window(s,.27,4.42))
  return im
 if k==15:
  im=shotbase(5,t,98+11*s)
  twig(im,-62,919+92*ease((s-3.19)/1.7),t)
  row(im,'楂梨橘柚',287,107)
  motes(im,t)
  return push(im,469,832,1+.09*p)
 if k==16 or k==17:
  im=prop('valley7')[123:2043,360:1440].copy()
  if k==16:
   twig(im,-81,787+46*p,t)
   motion(im,prop('orange'),468,1219,.78,-41)
   motion(im,prop('orange'),702,1197,.69,35)
  else:
   stump(im,539,1235,1.22)
   motion(im,prop('orange'),195,1266,.57,82)
  motes(im,t)
  return push(im,517,958,1+.09*p)
 if k==18:return grove(4,t,864+55*p,1237-160*p,1.32-.32*p,5)
 if k==19:
  im=grove(4,t,919,1077-206*p,1-.37*p,5)
  return blend(im,grove(3,t,919,1077-206*p,1-.37*p,5),ease((s-1.41)/2.04))
 if k in [20,23]:return quote(t,k==23)
 if k in [21,22]:
  im=shotbase(5,t,96+14*s)
  trunk(im,t,k==22);twig(im,1168,535,t,-1,False)
  veil(im,190,327,234,308,'fef3d9',.91)
  tag(im,187,333,'桂树' if k==21 else '漆树','55331d',104)
  motes(im,t)
  return push(im,514,840,1+.1*p)
 if k==25:
  im=shotbase(7,t,164-13*s)
  barge(im,1,325+s*56,1141,.78,t)
  reeds(im,t,-1,1664)
  for i,word in enumerate(['闲时','喜好','喘息']):
   tag(im,702-190*i,309,word,'363829',85,ease((s-.18-1.59*i)/.52))
  return im
 if k==26:
  im=desk(t)
  return im
def render(t,caption=True):
 k=min(len(cuts)-2,bisect.bisect_right(cuts,t)-1)
 im=take(k,t)
 span=.18 if k in range(8,13) else .7 if k in (1,14,20,23,24,27) else .4
 if k and t<cuts[k]+span:im=blend(take(k-1,t),im,ease((t-cuts[k])/span))
 fadeShade(im,1070,.82)
 cv2.addWeighted(im,1,grain,.84,-107.52,im)
 if k==27:
  alpha=ease((t-135.39)/.6)
  veil(im,499,1453,621,195,'142523',.52*alpha)
  text(im,'一日一庄子',503,1416,49,'fff4d9','serif',630,8,False,alpha,True)
  text(im,'第二集    无用之用',503,1491,35,'fff4d9','serif',580,4,False,alpha,True)
 if caption:
  for a,b,s,n in subs:
   if a<=t<b:
    s=s.replace('"','').replace("'","").rstrip('，。；：—')
    z=min(65,843//len(s)-3)
    veil(im,494,1433,685,165,'152325',.54)
    text(im,s,496,1433,z,'ffedb9' if n in (11,13,14,15,17,18,19,20,21,23,26) else 'fff9e9','serif',675,3,False,1,True)
    break
 if t>T-.54:im=cv2.convertScaleAbs(im,alpha=1-ease((t-T+.54)/.54))
 return im
if __name__=='__main__':
 times=[1,6,13,16,19,22,24,29,32,39,45,46.78,48,49.8,51,53,57,61,66.5,71.6,73.7,77,82.6,90.6,93,97,103.6,106,118,124.52,129.8,133,137]
 for k in range(2):
  b=Image.new('RGB',(6*201,3*358))
  for j,t in enumerate(times[k*18:k*18+18]):
   im=render(t)
   b.paste(Image.fromarray(im).resize((201,358)),(j%6*201,j//6*358))
  b.save('samples%d.jpg'%k,quality=91)

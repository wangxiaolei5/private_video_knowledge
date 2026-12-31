from world import *
import cosmos
# Camera changes are motivated by actions. Character poses continue across cuts.
cuts=[0,5.2,8.38,12.2,16.32,20.22,23.22,26.76,30.11,34.43,38.54,42.36,47.33,53.33,57.38,63.47,68.17,71.0,76.14,80.77,84.37,87.64,91.8,95,98.33,101.64,105.1,108.56,113.76,118.91,122.44,125.21,129,131.52,137.34,144.04,149.31,153.6,159.32,164.04,168.11,171.27,176.09,181.22,186.7,192.65,198.43,202.15,205.23,211.97,218.04,222.85,229.99,233.94,239.77,248.73,269.93,278.25,286.33,291]
def sway(t):return sin(t*1.75)+.4*sin(t*3.43)
def haze(p,t,d):
 for j in range(5):
  x=330+586*sin(j*51+t*.17);y=900+j*90
  p.e(x,y,671,55,rad(x,y,721,'10ffdb8b','00f5d18c'))
def passing(p,t,y=1600,v=1):
 # independent pedestrians on the opposite bank
 for j in range(5):
  s=.15+.027*(j%3);x=(j*543+t*1003*s*v)%1530-195
  actor(p,t,x,y-2330*s,s,[1,4,3,0,1][j],look=-8,walk=1,flip=-v,phase=.45*j)
def lanterns(p,t,n=9):
 for j in range(n):
  f=(t*.042+j*.417)%1;cx=(133+j*441+74*sin(t*.45+j))%1073;cy=2050-2200*f
  p.move(cx,cy,.25+.051*(j%7),3*sin(t*1.48+j))
  p.glow(0,0,188,'ffb43e',.66)
  p.p(lineg(0,-59,0,71,'af3c20','fc772c','ffd471'),(-58,-46),(-52,-87,56,-82,58,-46),(40,61),(-41,61))
  p.e(0,61,41,8,'ffeb96')
  p.pop()
def blossomwind(p,t):
 for i in range(9):
  x=i*152-94;y=1831+88*sin(3*i)
  d=44*sin(t*1.51+i*.61)-42
  l=450+97*sin(i*11)
  p.l('244344',6,(x,y),(x+64,y-l*.67,x+d,y-l))
  for j in range(4):
   a=x+(j-2)*12;sg=(-1)**(j+i)
   p.p(['174244','3a6860','234441'][j%3],(a,y-76),(a+sg*39,y-129,a+sg*19,y-309,a+sg*143+d*.56,y-359-j*38),(a+sg*74,y-236,a+sg*60,y-93,a,y-76))
  flower(p,x+d,y-l,2.92+1.22*sin(i*765),i*168+d*.3)
def butterflytrail(p,t,x,y,z=1,b=0):
 butterfly(p,t,x,y,z,b)
 for i in range(23):
  u=(t*.62+i*.317)%1
  star(p,x+u*(145*sin(i*63)+66*cos(t*1.38)),y+u*(221+63*cos(i*391)),1.5+3.5*sin(i)**2,(1-u)*.73)
def study(p,t,k=0,mode='write',d=0,look=-11,a=0,lean=-1,mood=0,close=0,zoom=1):
 room(p,t,d,24*sin(t*.27))
 x=646+56*sin(t*.45);z=.78*zoom;y=744+24*cos(.37*t)
 actor(p,t,x,y,z,k,look=look+sway(t)*1.8,lean=lean,shut=close,smile=mood,gaze=-.58,pose=mode,a=a,wind=1.04,desk=True)
 tea(p,t,155,y+z*793,.89)
 p.glow(29,942,274,'ffc755',.19)
def branchscene(p,t,d=0):
 shore(p,t,d);branch(p,-29,66,1.38,t,1,d!=2);haze(p,t,d)
def quay(p,t,d=1,speed=0):
 shore(p,t,d);terrace(p,t,speed)
 for j in range(3):
  x=(295+j*588+speed)%1764-244
  p.rect(x-11,-16,26,1407,'392628')
  p.rect(x-7,0,3,1407,'a46742');lamp(p,x+104,197,.82,t)
  p.rect(x,50,139,21,'4c2720')
def closeup(p,t,k,x=552,y=969,angle=-3,shut=0,pose='heart',a=.8,z=1.18,mood=0,flip=1,lean=0):
 actor(p,t,x+13*sin(t*.84),y+10*cos(t*1.68),z,k,angle+sway(t)*1.35,lean,shut,mood,.4*sin(t),pose=pose,a=a,flip=flip,wind=1.2)
@lru_cache(1)
def skyframe():
 return cv2.cvtColor(cv2.resize(cosmos.pic('星河'),(1080,1920)),cv2.COLOR_RGB2RGBA)
def scene(i,t):
 start,end=cuts[i],cuts[i+1]
 u=sat((t-start)/(end-start));v=ease(u)
 cs={33:11,34:12,35:13,36:14,37:15,54:21,55:22,56:25,58:26}
 if i in cs:return cosmos.sequence(cs[i],t)
 p=Pen()
 if i==0:
  # child's reflection in the amber afternoon
  branchscene(p,t,0);leaves(p,t,False,9)
  closeup(p,t,3,681-77*v,1056,keys(t,(0,-16),(1.73,1),(2.7,9),(4,5),(5.2,9)),win(t,1.6,2.16,.19),'heart',keys(t,(0,.04),(1,.22),(2.7,.85),(4,.79),(5.35,.99)),1.19,.98)
  p.glow(133,751,278,'ffbb4c',.18)
 elif i==1:
  branchscene(p,t,0)
  actor(p,t,162,619,.61,0,look=-14+sway(t)*2,pose='offer',a=.36+.38*sin(u*pi),flip=-1)
  actor(p,t,808,973,.45,3,look=10+3*sin(3*u),smile=.87,pose='heart',a=.82)
  leaves(p,t,True)
 elif i==2:
  study(p,t,0,'write',0,-12+10*v,keys(t,(8,.12),(9.74,.18),(10.9,.99),(12.4,.91)))
 elif i==3:
  room(p,t,0);closeup(p,t,0,647,1036,-13+17*v,win(t,14.5,15.95,.5),'heart',.12+.85*v,1.32,-.31)
 elif i in (4,5,6):
  if i==4:
   branchscene(p,t)
   actor(p,t,202,696,.43,4,look=-14,pose='offer',a=.38+.37*v,flip=-1)
   actor(p,t,756,1031,.293,3,look=9-21*v,pose='heart',a=.81)
   blossomwind(p,t)
  elif i==5:
   shore(p,t,0)
   closeup(p,t,4,367,856,-10+4*cos(t*2),0,'offer',.35+.32*sin(pi*u),.91,0,-1)
  else:
   shore(p,t,0);closeup(p,t,3,627,972,8-27*v,.98*v,'heart',.85-.57*v,1.17,-.56)
  leaves(p,t)
 elif i==7:
  shore(p,t,1);terrace(p,t)
  actor(p,t,798-468*u,639,.56,1,look=-8+8*u,walk=1,pose='walk')
  leaves(p,t)
 elif i==8:
  quay(p,t,1)
  actor(p,t,222,606,.55,1,look=-18,pose='offer',a=.46+.21*sin(pi*u),flip=-1)
  actor(p,t,842,722,.48,4,look=-2-8*v,pose='heart',a=.83)
 elif i==9:
  study(p,t,1,'read',1,-1-13*v,.04+.91*v)
 elif i==10:
  shore(p,t,1);terrace(p,t,318*(t-38.54))
  actor(p,t,580-109*u,646,.442,0,look=-6+sway(t)*2,walk=1,pose='walk',lean=-3)
  leaves(p,t)
 elif i==11:
  quay(p,t,2,459*(t-38.54))
  actor(p,t,636+42*sin(1.45*t),863,.792,0,look=-11+7*sin(u*pi),walk=.92,pose='walk',lean=-3)
  leaves(p,t)
 elif i==12:
  study(p,t,1,'write',2,-12-6*v,keys(t,(47,0),(48,.13),(49,0),(50,.2),(52,.95),(54,.96)), -4,-.63,win(t,51.6,53.4,.41))
 elif i==13:
  room(p,t,2);closeup(p,t,1,541,910,-11-10*v,win(t,54.1,56.6,.42),'sad',keys(t,(53.3,.25),(54.3,.97),(55.8,1),(57.8,.18)),1.05,-.81)
 elif i==14:
  # repeated gates and strides frame the obligations
  shore(p,t,2);terrace(p,t,(t-57)*355)
  actor(p,t,523,658,.37,1,look=-11,pose='walk',walk=1)
  for j in range(3):
   x=(j*605+(t-57)*405)%1815-373
   p.rect(x,0,45,1813,lineg(x,0,x+45,0,'231b20','5c3229','151924'))
   lamp(p,x-89,424,.85,t,560)
  p.rect(0,1721,1080,199,'141a21')
 elif i==15:
  shore(p,t,2);branch(p,-320,-299,.94,t,1,True)
  actor(p,t,632,882,.681,2,look=keys(t,(63,2),(65,-3),(66,-9),(68,-14)),shut=v,pose='heart',a=.78-.49*v)
  leaves(p,t,True)
 elif i==16:
  shore(p,t,2)
  closeup(p,t,2,674,984,-8-9*v,1,'rest',0,1.16,.25)
  p.glow(372,1003,585,'ffdc74',.48*v)
 elif i in (17,18,19,20,21):
  d=1 if i in (17,21) else 0
  shore(p,t,d,81*sin(.51*t))
  branch(p,1171,31,1.38,t,-1,True)
  if i==18:
   actor(p,t,926,882,.713,2,look=2+5*v,pose='offer',a=.24+.56*v,smile=.71)
  if i==20:
   p.glow(524,764,1048,'fff1ae',.32)
  if i==21:
   lanterns(p,t,5)
  blossomwind(p,t)
  x=[490,325,523,534,531][i-17]+[216,105,249,88,275][i-17]*sin(t*1.31)
  y=931+117*cos(t*1.97)+82*sin(t*.78)
  if i==17:y+=241*(1-v)
  if i==21:y-=597*v
  butterflytrail(p,t,x,y,[1.21,.73,1.67,2.05,1.28][i-17]*(1-.24*v),24*cos(t*1.34))
  leaves(p,t,True)
 elif i in (22,23,24,25,26,27):
  shore(p,t,2 if i!=24 else 1)
  if i==22:
   closeup(p,t,2,568,980,-21+24*ease(u*2),1-ease(u*4), 'wake',.15+.78*ease(u*1.8),1.12)
  if i in [23,24]:
   f=0 if i==23 else 1
   actor(p,t,822-109*f,876,.8-f*.24,2,look=4+6*sin(1.4*t),pose='offer',a=.47+.23*sin(.73*t))
   butterflytrail(p,t,279+110*sin(2*t),716+126*sin(t*1.67),.73+f*.53,16*sin(t))
  if i==25:
   lanterns(p,t,10);butterflytrail(p,t,501+212*sin(t),931+143*sin(t*1.97),1.42,-23)
  if i==26:
   branch(p,-32,11,1.23,t,1,True)
   closeup(p,t,2,663,992,3-15*v,v,'heart',.8,1.08)
  if i==27:
   terrace(p,t);lanterns(p,t)
   actor(p,t,564,670,.411,2,look=4+4*v,pose='offer',a=.71-.45*v)
   butterflytrail(p,t,427+v*233+146*sin(t*2),752-573*v,.93-.58*v)
  leaves(p,t,True)
 elif i in (28,29):
  if i==28:
   quay(p,t,1,259*t)
   actor(p,t,590-85*v,668,.436,0,walk=1,pose='walk',look=3-14*v)
   leaves(p,t)
  else:study(p,t,1,'read',1,-6-13*v,.36+.55*v)
 elif i==30:study(p,t,0,'write',1,-12-2*v,.72-.62*v)
 elif i==31:
  room(p,t,2);closeup(p,t,0,621,1015,-14+22*v,win(t,125.8,127,.29),'heart',.31+.44*v,1.23,.25)
 elif i==32:
  p.buf[:]=skyframe()
  butterflytrail(p,t,463+v*192,1120-660*v,1.05-.91*v);flecks(p,t,37,True)
 else:return later(i,t,u,v)
 flecks(p,t,22)
 return tint(p.end(),t)
@lru_cache(1)
def grain():
 r=np.random.default_rng(142)
 a=r.standard_normal((1920,1080),dtype='f')*2.4
 for n,m in [(5,1.4),(21,1.35),(65,1.64),(117,1.52)]:
  a+=cv2.resize(r.standard_normal((1920//n,1080//n),dtype='f'),(1080,1920),interpolation=cv2.INTER_CUBIC)*m
 yy,xx=np.mgrid[-1:1:1920j,-1:1:1080j].astype('f')
 a-=15*(.74*xx**2+.75*yy**2)**2+32*sat(1)*np.clip((yy-.35)*2,0,1)**2
 return cv2.merge([np.uint8(np.clip(a+126,0,255))]*3)
def tint(im,t):
 cv2.addWeighted(im,1,grain(),1,-126,im)
 return im
def draw(real):
 t=logical(real);i=bisect.bisect_right(cuts,t)-1
 q=scene(i,t);dt=t-cuts[i]
 f=.76 if i in (1,7,14,15,17,21,26,27,28,32,33,38,41,45,50,53,54,56,57,58) else .31
 if i and dt<f:
  v=ease(dt/f)
  cv2.addWeighted(scene(i-1,t),1-v,q,v,13*sin(v*pi)**2 if i in (17,22,27,33,41,54) else 0,q)
 return q


from late import vessel,bamboo,water,curtain,nightboat
def later(i,t,u,v):
 p=Pen()
 if i==38:
  study(p,t,0,'write',2,-17+14*v,.82*ease((u-.61)*3),-3,.46)
  butterflytrail(p,t,200+133*sin(t*1.72),837+92*cos(t*1.79),.48,16)
 elif i==39:
  room(p,t,2)
  closeup(p,t,0,657,998,3-21*v,.84*v,'heart',.89,.99,-.45)
  p.rect(0,0,1080,1920,(round(v*82)<<24)+0x0a192d)
 elif i==40:
  shore(p,t,2);terrace(p,t,72*t);lanterns(p,t,4)
  actor(p,t,660,807,.74,1,look=-18+6*v,pose='read',a=.83-.62*v,shut=1-v)
  leaves(p,t)
 elif i==41:
  branchscene(p,t)
  actor(p,t,773,808,.73,3,look=-8+19*ease(u*2.11),smile=.99,pose='offer',a=keys(t,(171.4,.2),(172.3,.32),(174.5,.94),(176.4,.91)))
  butterflytrail(p,t,245+101*sin(t*1.81),921-319*v,.61,13)
  leaves(p,t,True)
 elif i==42:
  shore(p,t,1);blossomwind(p,t);branch(p,4,0,1.32,t,1,True)
  for j in range(3):
   butterflytrail(p,t+j*1.8,194+j*289+108*cos(t*1.73+j),1251-652*v+151*sin(t*2.21+j),.54+.146*j,-38+20*j)
  leaves(p,t,True)
 elif i==43:
  study(p,t,0,'restdesk',0,-14+19*v,.11+.65*v,0,.28,win(t,181.6,183,.48))
  leaves(p,t,True,5)
 elif i in (44,45,46,47):
  # A long inhale followed by a gradual release of the shoulders.
  if i in (44,45):room(p,t,0)
  else:branchscene(p,t,0)
  pose=keys(t,(186.7,.09),(189.7,.88),(192.15,.83),(194.28,.98),(197.1,.97),(202.5,.41),(204.3,.99))
  shift=keys(t,(186,0),(189,0),(191.4,24),(193,29),(197,0),(199.8,66),(201,66),(205,71))
  zz={44:1.03,45:1.47,46:1.1,47:1.35}[i]
  actor(p,t,572+32*sin(t*.45),947+shift,zz,0,look=keys(t,(186.55,4),(190,-12),(192.89,-11),(196,-15),(201.45,4),(205,6)),shut=win(t,189.45,205.75,1.08),pose='heart',a=pose,smile=.32*v,breath=2.11)
  if i>=46:leaves(p,t,True,7)
 elif i==48:
  room(p,t,2)
  actor(p,t,509,832,.91,1,look=keys(t,(205,-3),(208,-17),(210,-21),(211.9,-9)),shut=win(t,207.4,211.6,.65),smile=-.7,pose='heart',a=keys(t,(205,.13),(208,.81),(211,.73),(213,.68)),flip=-1)
  p.glow(854,934,311,'f8932a',.22+.03*sin(t*3))
 elif i==49:
  branchscene(p,t,0)
  actor(p,t,179,693,.53,0,look=-9-8*v,smile=.83,pose='offer',a=.3+.5*v,flip=-1)
  actor(p,t,851,1019,.37,3,look=17*v,pose='offer',a=.24+.59*v,smile=.92)
  butterflytrail(p,t,486+68*cos(t*1.37),881-142*sin(t*1.66),.46)
  leaves(p,t,True);blossomwind(p,t)
 elif i==50:
  room(p,t,1)
  curtain(p,t,-1);curtain(p,t,1)
  tea(p,t,441,1282,1.93)
  lamp(p,303,436,1.76,t)
  p.glow(424,1109,411,'ffcc67',.38)
 elif i==51:
  nightboat(p,t,176-441*v)
  branch(p,-21,-40,1.54,t,1,True)
  leaves(p,t,True,9)
 elif i==52:
  shore(p,t,1)
  closeup(p,t,0,624,1075,2+9*v,1,'heart',.81-.66*v,1.46,.41)
  leaves(p,t,True,22)
 elif i==53:
  shore(p,t,2)
  actor(p,t,836,992,.81,0,look=-10+24*v,shut=1-ease(3*u),smile=.35,pose='offer',a=.37+.45*v)
  butterflytrail(p,t,330+102*sin(1.97*t),1100-588*v+91*sin(1.5*t),.8,-12)
  leaves(p,t,True,9)
 elif i==57:
  # Come back to the same face from the beginning.
  branchscene(p,t,1)
  actor(p,t,604,990,1.06,0,look=-18+25*v,shut=1-ease((u-.16)*3),pose='heart',a=.92-.61*v,smile=v)
  leaves(p,t,True,14)
  butterflytrail(p,t,239+102*sin(1.68*t),1113-851*v+34*cos(t),.54+.24*v,9)
 else:raise ValueError(i)
 flecks(p,t,29)
 return tint(p.end(),t)

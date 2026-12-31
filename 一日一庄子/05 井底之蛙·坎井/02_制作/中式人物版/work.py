from craft import *
def jobs(p,t,m,u,k):
 v=ease(u)
 if m in 'market blade carve scale weigh eye cobbler heel sew mason hammer tile wire'.split():return market(p,t,m,u,k)
 if m in 'ocean deep rain sunset log horse cat'.split():
  from coast import story
  return story(p,t,m,u,k)
 if m=='street':
  shore(p,t,0 if k==8 else 1)
  for j in range(7):
   x=(j*345+183*t)%2415-537
   eaves(p,x,992+(j%2)*94,1.43,'383137','a96b45')
  terrace(p,t,214*t)
  for i in range(4):
   x=(t*164+i*438)%1800-345
   actor(p,t,x,1078 if i==3 else 1040,.239,[4,0,1,3][i],walk=1,flip=-1,phase=i*.25)
  actor(p,t,757-419*u,640,.572,1 if k==8 else 6 if k==12 else 4,look=-8+7*sin(u*4),walk=1,pose='walk',wind=1.5)
  leaves(p,t,False,11);return
 if m=='window':
  shore(p,t,2)
  for j in range(2):
   x=(-124+237*v) if not j else 1204-237*v
   p.move(x,0,1,0,1 if not j else -1)
   p.rect(-477,0,547,1920,'321d20')
   p.rect(-188,184,218,1425,'d48031')
   for i in range(12):p.rect(-184,207+124*i,233,14,'532527')
   for i in range(4):p.rect(-157+52*i,207,9,1428,'562127')
   p.rect(26,0,17,1920,'7a4226')
   p.pop()
  lamp(p,724,393,1.27,t)
  p.rect(0,1453,1080,469,lineg(0,1453,0,1850,'974d29','1c1822'))
  tea(p,t,418,1523,1.81);leaves(p,t,False,6);return
 if m=='family' or m=='talk':
  shore(p,t,0 if m=='family' else 1);terrace(p,t);branch(p,-51,28,1.29,t,1,True)
  actor(p,t,239,694,.544,0,look=-13+8*sin(4*u),smile=.73,pose='offer',a=.19+.52*sin(pi*u),flip=-1)
  actor(p,t,813,1022 if m=='family' else 698,.414 if m=='family' else .54,3 if m=='family' else 1,look=3+8*sin(u*6),smile=.85,pose='heart',a=.36+.36*v)
  leaves(p,t,True,13);return
 if m=='cook':
  room(p,t,1)
  actor(p,t,564,776,.79,1,look=-17+10*v,smile=.62,pose='restdesk',a=.5+sin(t*2)*.41,desk=True)
  p.e(482,1371,318,46,'44261e')
  p.p(lineg(140,1167,809,1394,'18393f','528585','c6c695'),(169,1183),(177,1441,788,1442,798,1183))
  p.e(482,1183,315,57,'f8e0a6');p.e(482,1183,294,44,'c26127')
  for j in range(20):p.e(479+242*sin(j*23),1182+28*cos(j*31),25,9,['ecad53','428050','fff3c8'][j%3],j*18)
  for i in range(6):
   x=291+79*i;dx=33*sin(2.77*t+i*1.37)
   p.l('83fff6cc',5,(x,1168),(x+dx,1093,x-54,1098,x,1032),(x+51,975,x+dx,972,x+dx,932))
  return
 if m=='read':
  room(p,t,1 if k==16 else 0);actor(p,t,650,784,.82,0 if k!=33 else 1,look=-10-9*v,pose='read',a=.36+.52*v,desk=True);tea(p,t,145,1392,.94);return
 if m=='sage':
  shore(p,t,1,61*sin(t*.33));branch(p,1119,21,1.33,t,-1,True)
  actor(p,t,585,938,1.08,2,look=-11+18*v,pose='offer' if k==43 else 'heart',a=.35+.55*v,wind=1.2,smile=.39)
  leaves(p,t,True,12);return
 a={'woman':0,'child':3,'inward':0 if k!=32 else 1,'man':1}[m]
 if k in [17,32,44,46,45]:room(p,t,1 if k!=46 else 2)
 else:shore(p,t,0 if k!=14 else 1);branch(p,-49,21,1.31,t,1,True)
 actor(p,t,606+35*sin(t*.94),957+38*v,1.04+.075*v,a,look=(2-20*v if m=='inward' else -10+16*v),shut=win(u,.34,.92,.21) if m=='inward' else 0,smile=.87 if a==3 else -.31 if m=='inward' else .21,pose='heart',a=.33+.55*v,flip=-1 if k in (44,48) else 1)
 leaves(p,t,True,7)

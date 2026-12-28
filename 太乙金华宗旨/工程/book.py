from pathlib import Path
import re,hashlib,json,sys
prev=Path(__file__).resolve().parents[2]/'xmfilm'
sys.path.insert(0,str(prev/'deps'))
dest=Path('../成片')
book='太乙金华宗旨'
nums='零 一 二 三 四 五 六 七 八 九 十 十一 十二 十三'.split()
titles='_ 天心 元神与识神 回光守中 回光调息 静中辨路 逍遥诀 性光与识光 周天与劝世歌'.split()
vol=['','天心','神识','守中','调息','活法','逍遥','性光','周天']
groups=[[],[1],[2],[3],[4],[5,6,7],[8],[9,10],[11,12,13]]
subs=['','光与主人翁','谁在做主','眼前与心中','心与气息','差谬  证验  活法','水中吹籁','百日筑基  性光识光','坎离  周天  劝世歌']
src=json.loads(Path('src.json').read_bytes())
def fn(n):return f'{n:02d} {titles[n]}'
def script(n):
 data=[line.strip().split('|') for line in Path('%02d.txt'%n).read_text(encoding='utf8').splitlines() if line.strip()]
 assert all(len(x)==4 and x[-1][-1] in '。！？' for x in data),[x for x in data if len(x)!=4 or x[-1][-1] not in '。！？']
 refs=[]
 for k,h,q,t in data:
  if k=='0':continue
  a,b=map(int,k.split('.'))
  assert q in src[a][b] and len(q)<=14,(k,q)
  if not refs or k!=refs[-1]:refs.append(k)
 expected=[f'{a}.{b}' for a in groups[n] for b in range(1,len(src[a]))]
 assert refs==expected,(refs,expected)
 return data
def rows(n):
 return [(-2,book,book+'。第'+nums[n]+'集，'+titles[n]+'。')]+[(j-1,h,t) for j,(k,h,q,t) in enumerate(script(n))]
def spoken(t):
 for a,b in [('乾','钱'),('吕祖','吕祖'),('调息','条息'),('调和','条和'),('调匀','条匀'),('凝神','凝神'),('一炁','一气'),('内观','内关'),('法身','法身'),('蜉蝣','浮游'),('太阿','太鹅'),('蜣螂','枪狼'),('长生','常生'),('还丹','环丹'),('还虚','环虚'),('一阳来复','一阳来复'),('子午','子午'),('交媾','交构'),('长养','掌养'),('金华','金花'),('黄庭','黄庭'),('着相','着像'),('坎离','砍离'),('昏沉','昏沉'),('调伏','条伏'),('楞严','棱严'),('吹籁','吹赖'),('为乐','为乐'),('巽','迅')]:
  t=t.replace(a,b)
 return t


def chunks(n):
 q=[];batch=[]
 for j,(i,h,t) in enumerate(rows(n)):
  for ss in re.findall('.+?[。！？][”」』]?|.+$',t):
   if batch and (sum(len(v) for _,v in batch)+len(ss)>270 or (batch[-1][0]<2 and j!=batch[-1][0])):
    q.append(batch);batch=[]
   batch.append([j,ss])
 if batch:q.append(batch)
 return q
def key(n,b):
 return 'vo/%02d_'%n+hashlib.md5(('yunxi-6-4'+spoken(''.join(l for j,l in b))).encode()).hexdigest()[:12]

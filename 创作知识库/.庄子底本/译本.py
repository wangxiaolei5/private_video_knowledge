from 取全书 import *
import json
names="逍遥游 齐物论 养生主 人间世 德充符 大宗师 应帝王 骈拇 马蹄 胠箧 在宥 天地 天道 天运 刻意 缮性 秋水 至乐 达生 山木 田子方 知北游 庚桑楚 徐无鬼 则阳 外物 寓言 让王 盗跖 说剑 渔父 列御寇 天下".split()
def kind(n):return '内篇' if n<8 else '外篇' if n<=22 else '杂篇'
base='https://raw.githubusercontent.com/NiuTrans/Classical-Modern/main/'
def url(n):return base+'双语数据/庄子/'+kind(n)+'/'+names[n-1]+'/bitext.txt'
def tr(n):
 f=p/(str(n).zfill(2)+'句对.txt')
 if not f.is_file():
  b=get(url(n),5)
  if '现代文：'.encode() in b:f.write_bytes(b)
  else:print(n,names[n-1],'failed',flush=True)
 if f.is_file():return f.read_text('utf-8-sig')
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:
  out=list(pool.map(tr,range(1,34)))
 for t in ['双语数据/庄子/数据来源.txt','LICENSE','README.md','statistic.md']:
  b=get(base+t)
  if b:(p/t.split('/')[-1]).write_bytes(b)
 print([len(x or '') for x in out])

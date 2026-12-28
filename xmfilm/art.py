import json,requests,concurrent.futures as cf
from pathlib import Path
from PIL import Image
d=json.load(open('cma.json',encoding='utf8'))['data']
def fetch(i):
 p=Path('assets/%03d.jpg'%i)
 if p.exists():return
 try:
  k=d[i]['images']['print'];u=k['url'];r=requests.get(u,timeout=60)
  if r.ok and r.content[:2]==b'\xff\xd8':
   p.write_bytes(r.content);print(i,d[i]['title'][:25],Image.open(p).size)
  else: print(i,r.status_code)
 except Exception as e: print(i,str(e)[:120])
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(fetch,[0,34,29,49,41,57,59,54,8,18,28,32,35,38,39,47,48,50,67,69,70,75,80,83,85,86,93,95,97,98,102,103,104,105,106,110,129,137,138,141,143,144,145,146,147,178,182,209,214,219,221,222,223,224,1,2,5,6,7,11,12,17,24,26,30,33,40,44,55,61,87,91,94,113,122,123,127,133,136,174,176,177,180,207,211]))

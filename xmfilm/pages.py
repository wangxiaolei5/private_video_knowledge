import requests,json,time,random,sys
from pathlib import Path
from PIL import Image
d=json.load(open('manifest.json',encoding='utf-8'))['sequences'][0]['canvases']
Q=[7,19,113,229,315,21,23,25,27,30,32,34,36,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104,106,108,115,155,185,231,267,295,317,339,361,377]
Q=list(dict.fromkeys(Q+[i for i in range(20,109)]+[i for i in range(115,379,4) if i not in range(225,229) and i not in range(311,315)]))
if len(sys.argv)>1: Q=list(map(int,sys.argv[1:]))
s=requests.Session()
for n in Q:
 p=Path('pages/%03d.jpg'%n)
 if p.exists():continue
 try:
  r=s.get(d[n-1]['images'][0]['resource']['@id'],timeout=30)
  if r.ok and r.content[:2]==b'\xff\xd8':
   p.write_bytes(r.content);print(n,len(r.content))
  else:
   print(n,r.status_code)
   if r.status_code==429:time.sleep(30)
 except Exception as e:print(n,str(e)[:100])
 time.sleep(1.2)

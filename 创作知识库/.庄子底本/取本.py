from pathlib import Path
from bs4 import BeautifulSoup as BS
import requests,re,time,concurrent.futures as cf
from urllib.parse import unquote
p=Path(__file__).resolve().parent
ua={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
def get(url,n=4):
 for i in range(n):
  try:
   r=requests.get(url,headers=ua,timeout=13)
   if r.status_code==200:return r.content
   if r.status_code in [404,403]:return b''
  except requests.RequestException:pass
  time.sleep(.45*(i+1))
 return b''
def ws(key):
 f=p/(key+'.html')
 if f.is_file():return BS(f.read_text('utf8'),'html.parser')
 for pre in ('wiki','zh','zh-hant','zh-tw','zh-hans'):
  url='https://zh.wikisource.org/'+pre+'/莊子'+('/'+key if key!='莊子' else '')
  b=get(url,3).decode('utf8')
  if 'mw-parser-output' in b and 'oldid=' in b and len(b)>10000:
   f.write_text(b,'utf8')
   return BS(b,'html.parser')
 print('missing',key)
if __name__=='__main__':
 a=ws('莊子')
 print([(x.text,unquote(x.get('href',''))) for x in a.select('.mw-parser-output a') if '/莊子/' in unquote(x.get('href',''))][:55])
 a=ws('逍遙遊')
 for x in a.select('.mw-parser-output > *'):print(x.name,x.get('class'),x.get_text(strip=True)[:35])

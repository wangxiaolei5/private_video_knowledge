from 取本 import *
keys=[unquote(x['href']).split('/')[-1] for x in ws('莊子').select('.mw-parser-output a[href]') if unquote(x['href']).startswith('/wiki/莊子/')]
assert len(keys)==33
if __name__=='__main__':
 def collect(k):
  a=ws(k)
  if a:print(k,len(a.select('.mw-parser-output > p')),flush=True)
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(collect,keys))

import requests,subprocess,sys,concurrent.futures as cf
from pathlib import Path
def load(pair):
 tag,url=pair
 try:
  r=requests.get(url,timeout=65);print(tag,r.status_code,len(r.content))
  if r.ok:Path("assets/"+tag).write_bytes(r.content)
 except Exception as e:print(str(e)[:180])
def packages():
 subprocess.run([sys.executable,'-m','pip','install','--disable-pip-version-check','-q','--target','encoder','imageio-ffmpeg==0.6.0','moderngl','fonttools','av==14.4.0'])
with cf.ThreadPoolExecutor(6) as pool:
 pool.submit(packages)
 list(pool.map(load,{'brush.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf','serif.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifsc/NotoSerifSC%5Bwght%5D.ttf','xing.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/liujianmaocao/LiuJianMaoCao-Regular.ttf','kai.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/zcoolxiaowei/ZCOOLXiaoWei-Regular.ttf','signature.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/zhimangxing/ZhiMangXing-Regular.ttf'}.items()))

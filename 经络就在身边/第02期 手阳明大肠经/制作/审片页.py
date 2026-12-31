from 节奏 import *
import html
m='02 手阳明大肠经·一只手翻过来，就是另一条经.mp4'
cues=json.loads(read('字幕.json'))
missing=[9,35,37,40,45,51]
subs=['同一个指尖，另一条线','把手翻过来','各留一把钥匙','从食指走到鼻旁','秋冬里的两条经','按揉前的提醒与示意','地图与日常照护','十二经相接']
rows=''
for j,(a,b,z,k,vo,snd) in enumerate(board,1):
 h=int(z[-1])
 if k.endswith('001'):rows+=f'<h2>0{h}　{subs[h-1]}</h2>'
 text=''.join(re.findall('{(.*?)}',vo))
 tag='　借用素材' if j in missing else ''
 rows+=f'<button data-t="{T[j-1]}"><small>{stamp(T[j-1])[3:8]}　{h} 场  {k[-2:]} 镜{tag}</small>{html.escape(text)}</button>'
page="""<!doctype html><html lang="zh-CN"><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1"><title>第02期 · 逐镜审片</title>
<style>*{box-sizing:border-box}body{margin:0;background:#faf5e9;color:#143d3d;font:16px/1.65 'Microsoft YaHei',sans-serif}main{max-width:1060px;margin:auto;display:grid;grid-template-columns:46% 54%;padding:30px;gap:20px}section{position:sticky;top:25px;align-self:start}video{display:block;margin:auto;max-height:89vh;width:100%;background:#161b19;border-radius:5px}h1,h2{font-family:KaiTi,serif}h1{font-size:29px}h2{font-size:22px;color:#9e3925;margin:28px 0 7px}small{display:block;color:#926738;font-size:12px}button{border:0;border-bottom:1px solid #d9d1bd;display:block;width:100%;padding:10px 14px;text-align:left;font:inherit;background:transparent;color:inherit;cursor:pointer}button:hover,button.active{background:#f4e4bf}p{font-size:14px}label{cursor:pointer}aside.filter button:not(.miss),aside.filter h2{display:none}@media(max-width:700px){main{display:block;padding:14px}section{top:0;background:#faf5e9}video{max-height:57vh}}</style><main>
<section><video controls preload="metadata" src="MOVIE"></video></section>
<aside><small>经络就在身边　/　正篇 02　手阳明大肠经</small><h1>一只手翻过来，就是另一条经</h1><p>03:50　·　8 场　·　51 镜　·　55 句<br>点击台词跳到对应画面。时间以成片为准。按 09 对照表用静图溶解和局部示意呈现动作，穴位图待专业审校。</p><label><input type="checkbox"> 只看借用素材的 6 镜</label>ROWS</aside></main>
<script>const v=document.querySelector('video'),b=[...document.querySelectorAll('button')];for(const a of b){a.classList.toggle('miss',a.innerText.includes('借用素材'));a.onclick=()=>{v.currentTime=Number(a.dataset.t)+.02;v.play()}}v.ontimeupdate=()=>b.forEach((a,i)=>a.classList.toggle('active',v.currentTime>=+a.dataset.t&&(!b[i+1]||v.currentTime<+b[i+1].dataset.t)));document.querySelector('input').onchange=e=>document.querySelector('aside').classList.toggle('filter',e.target.checked)</script></html>"""
save('逐镜审片.html',page.replace('MOVIE',m).replace('ROWS',rows))
assert rows.count('<button')==51 and (out/m).is_file()

<!doctype html><html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>经络就在身边 · 01 手太阴肺经</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f1e6;color:#183e3a;font:16px/1.7 "Microsoft YaHei",sans-serif}main{margin:auto;padding:3vh 22px;max-width:1170px;display:grid;grid-template-columns:auto 1fr;gap:36px}section{min-width:0}.viewer{position:relative;width:min(50vh,43vw);aspect-ratio:9/16;box-shadow:0 10px 38px #2a433328;border-radius:9px;overflow:hidden;background:#162e2b;container-type:inline-size}video{width:100%;display:block;height:100%}#sub{position:absolute;inset:82% 2% auto;transform:translateY(-50%);white-space:pre-line;font:700 5.05cqw/1.34 "Microsoft YaHei",sans-serif;text-align:center;color:#123b38;pointer-events:none;text-shadow:0 0 5px #fff7e6,1px 1px 3px #fff7e6}header{font:600 14px/1.6 SimSun;letter-spacing:3px;color:#a23b29}h1{margin:12px 0 0;font:700 clamp(24px,2.8vw,38px)/1.25 SimSun}p{margin:6px 0 15px}small{color:#52716b}nav,.links{display:flex;gap:8px;flex-wrap:wrap}button,a{font:inherit;cursor:pointer;color:inherit}button{background:#fffdf7;border:1px solid #c8d0bf;padding:5px 12px;font-size:14px;border-radius:6px}button.on,button:hover{background:#15443f;color:white}#rows{max-height:40vh;overflow:auto;border-block:1px solid #c7bcaa;margin:18px 0;padding:4px 0}#rows button{text-align:left;display:block;width:100%;border:0;line-height:1.65;font-size:16px;margin:3px 0;white-space:normal}#rows span{display:inline-block;font:13px Georgia;color:#a04426;min-width:90px}#rows button.on span,#rows button:hover span{color:#ffdb9d}.links{align-items:center;gap:14px;font-size:14px}label{cursor:pointer}a{color:#9a3920;text-underline-offset:4px}footer{font-size:13px;color:#66746b;margin-top:16px}b{color:#a23b29}
@media(max-width:760px){main{display:block;padding:8px 16px}.viewer{width:min(34vh,88vw);margin:0 auto 22px}header{font-size:12px}#rows{max-height:28vh}nav{flex-wrap:nowrap;overflow:auto}nav button{white-space:nowrap}}
</style><main><div class="viewer"><video id="film" playsinline poster="片头.jpg" controls preload="metadata" src="01 手太阴肺经.mp4"></video><div id="sub"></div></div>
<section><header>经络就在身边　 /　 第 01 期</header><h1>手太阴肺经</h1><p>肺气通于鼻，为什么鼻旁没有一个肺经穴？<br><small>05:58.5　·　12 场　·　83 镜　·　无声画面，配音另录</small></p><nav></nav>
<div id="rows"></div><div class="links"><label><input type="checkbox" checked id="toggle">显示字幕</label><button id="copy">复制本场口播</button><a href="配音稿·纯文本.txt">全文</a><a href="01 手太阴肺经.srt" download>下载字幕</a></div>
<footer><b id="code"></b>　点场名或台词跳转。时间码按分镜估算，录音后可微调。<br>经穴与走向仅为中医文化示意，未经针灸专业人员审校。<br><a href="制作与审校说明.txt">查看制作说明</a>　<a href="成片抽帧.jpg">十二场预览</a></footer></section></main>
<script>
const cues=__DATA__,names=['窗边','窍与路','中焦','十一穴','两个开头','走向','腕后支脉','食指交接','穴位归属','就医提示','寸口','下一期'];
const $=q=>document.querySelector(q),v=$('#film'),nav=$('nav'),rows=$('#rows');
let s=-1,n=-1;
function seek(q){v.currentTime=q.a;update(q.a)}
names.forEach((t,i)=>{let b=document.createElement('button');b.textContent=String(i+1).padStart(2,'0')+' '+t;b.onclick=()=>seek(cues.find(q=>q.sc===i+1));nav.append(b)});
function update(t){
let q=cues.find(c=>t>=c.a&&t<c.b);if(!q){$('#sub').textContent='';n=-1;return}
if(s!==q.sc){s=q.sc;Array.from(nav.children).forEach((b,i)=>b.classList.toggle('on',i+1===s));rows.replaceChildren();
cues.filter(c=>c.sc===s).forEach(c=>{let b=document.createElement('button');b.id='c'+c.n;b.innerHTML='<span>'+c.tc+'　S'+c.n+'</span>'+c.text;b.onclick=()=>seek(c);rows.append(b)})}
if(n!==q.n){n=q.n;rows.querySelector('.on')?.classList.remove('on');let b=$('#c'+n);b.classList.add('on');rows.scrollTop+=b.getBoundingClientRect().top-rows.getBoundingClientRect().top-rows.clientHeight*.35;$('#code').textContent=q.id}
$('#sub').textContent=$('#toggle').checked?q.sub:''}
v.ontimeupdate=()=>update(v.currentTime);$('#toggle').onchange=v.ontimeupdate;update(0);
$('#copy').onclick=async function(){const t=cues.filter(c=>c.sc===s).map(c=>c.text).join('');try{await navigator.clipboard.writeText(t)}catch{let el=document.createElement('textarea');document.body.append(el);el.value=t;el.select();if(!document.execCommand('copy'))return;el.remove()}this.textContent='已复制';setTimeout(()=>this.textContent='复制本场口播',1200)}
</script></html>

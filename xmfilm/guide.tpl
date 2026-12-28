<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<link rel="icon" href="data:,">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>性命圭旨 · 全书白话讲读</title>
<style>
:root{--ink:#193b36;--red:#a43d2b;--line:#d4cbb5;--quiet:#626961;--paper:#f7f3e8;--literary:"Songti SC","STSong","SimSun",serif;--kai:KaiTi,STKaiti,serif}
*{box-sizing:border-box}
body{color:var(--ink);margin:0;background:#f2eee3;font:15px/1.65 "Microsoft Yahei",sans-serif}
button,input,select{color:inherit;font:inherit}
button,a{touch-action:manipulation}
button,select{cursor:pointer}
button{background:none;border:none;padding:0}
button:hover,a:hover{color:var(--red)}
button:focus-visible,a:focus-visible,input:focus-visible{outline:2px solid #b57848;outline-offset:2px}
a{color:var(--ink);text-underline-offset:4px}
header{display:flex;align-items:center;padding:18px 0;border-bottom:1px solid var(--line);gap:14px}
header img{width:187px}
.stamp{background:var(--red);color:#fff5dd;font:16px/1.1 var(--kai);writing-mode:vertical-rl;border:1px solid #ac4126;box-shadow:inset 0 0 0 1px #fed7ab;padding:4px 2px}
header small{font-family:var(--literary);font-size:15px;letter-spacing:3px;margin:0 15px}
header button{margin-left:auto;border-bottom:1px solid #b8ac90;letter-spacing:1px}
#canvas{width:min(94%,1700px);margin:0 auto}
main{display:grid;grid-template-columns:minmax(0,1.33fr) minmax(0,1fr);gap:clamp(20px,3vw,64px);margin:26px auto 38px}
video{display:block;background:#0b2726;width:100%;aspect-ratio:16/9;outline:1px solid #b6ae91;outline-offset:3px}
h1{font:600 clamp(22px,2.3vw,34px) var(--literary);margin:0}
#bar{padding:19px 0 14px;display:flex;align-items:center;gap:16px;border-bottom:1px solid var(--line)}
#episode{color:var(--red);font-size:14px;letter-spacing:1px}
#bar label{margin-left:auto;font-size:14px}
input[type=checkbox]{accent-color:var(--ink)}
#bar select{background:transparent;border:0;font-size:14px}
#list{display:grid;grid-template-columns:repeat(3,1fr);column-gap:20px}
#list button{text-align:left;line-height:1.6;display:flex;align-items:center;padding:13px 4px;border-bottom:1px solid var(--line);font:600 17px var(--literary);min-width:0;gap:10px}
#list button.active{color:var(--red);box-shadow:0 2px var(--red)}
#list b{color:var(--red);font:normal 14px Georgia,serif}
#list small{margin-left:auto;color:var(--quiet);font:13px Georgia}
#reading{border-left:1px solid var(--line);padding-left:clamp(18px,2.6vw,46px);min-width:0;display:flex;flex-direction:column;height:clamp(570px,calc(100dvh - 153px),1020px)}
.top{display:flex;align-items:center;justify-content:space-between;gap:8px}
#bookpart{font:600 22px var(--literary);margin:0}
#scan{font-size:13px;line-height:2;white-space:nowrap}
.search{display:flex;align-items:center;background:#eae5d6;gap:10px;padding:9px 14px;margin-top:16px}
.search input{line-height:1.7;width:100%;background:none;border:0}
.search i{width:15px;height:15px;border:1.5px solid var(--quiet);display:inline-block;border-radius:50%;position:relative}
.search i:after{width:7px;height:1.5px;background:var(--quiet);transform:rotate(45deg);content:"";position:absolute;top:12px;left:10px}
.tabs{display:flex;gap:20px;align-items:center;border-bottom:1px solid var(--line)}
.tabs button{padding:14px 0 10px;font-size:14px;white-space:nowrap}
.tabs button.on{color:var(--red);box-shadow:0 2px var(--red)}
#follow{margin-left:auto}
#follow[aria-pressed=true]:before{content:"● ";font-size:11px;color:var(--red)}
#entries{overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:#baad92 transparent;padding-right:10px;scroll-behavior:smooth}
article{padding:19px 16px 20px;border-bottom:1px solid var(--line);border-left:3px solid transparent}
article.live{background:#fffcf3;border-left-color:var(--red)}
article button{display:flex;align-items:center;gap:16px;width:100%;text-align:left;font:600 20px var(--literary);line-height:1.5}
time{font:normal 15px Georgia;color:var(--red)}
time:before{content:"▶";font-family:Arial;font-size:11px;margin-right:6px}
p{margin:10px 0 0}
article .src{font:20px/1.9 var(--kai);white-space:pre-line;letter-spacing:.04em;color:#664b2a}
article .now{font-size:17px;line-height:1.92;text-align:justify}
.mode2 .src+.now{border-top:1px dashed var(--line);padding-top:10px}
.mode1 .src{display:none}.mode0 .now{display:none}
.note,footer,#stat{color:var(--quiet);font-size:13px}
#stat{padding:9px 0 0}
mark{background:#f0d19b;color:inherit}
footer{border-top:1px solid var(--line);padding:15px 0 20px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
dialog{border:1px solid #c5b997;max-width:min(625px,93vw);background:var(--paper);color:inherit;padding:32px}
dialog::backdrop{background:#061e1cc9}
dialog h2{font:600 24px var(--literary);margin:0 0 16px}
dialog button{float:right;color:var(--red)}
dialog p{line-height:1.95;margin:12px 0}
#err{color:var(--red);font-size:14px}
@media(max-width:1100px){#list small{display:none}#list button{font-size:16px;padding:13px 0;gap:6px}.tabs{gap:12px}#bar{gap:8px}}
@media(max-width:850px){#canvas{width:91%}header{padding:12px 0}header img{width:140px}header small{display:none}header button{font-size:13px}main{display:block;margin:16px 0}#reading{height:78dvh;min-height:480px;border:0;padding:0;margin-top:26px}#list{column-gap:9px}#list button{font-size:clamp(12px,3.6vw,17px)}#list b{font-size:11px}#bar{flex-wrap:wrap;padding:13px 0}#bar label{font-size:12px}#episode{font-size:12px}#bar h1{font-size:20px}#bar select{max-width:76px}article{padding:16px 10px}article .now{font-size:16px}article .src{font-size:18px}.tabs button{font-size:13px}.tabs{gap:16px}#bookpart{font-size:19px}}
</style></head><body>
<div id="canvas">
<header><img src="@BRUSH@" alt="性命圭旨"><span class="stamp">讲读</span><small>元 · 亨 · 利 · 贞</small><button id="about">版本与说明</button></header>
<main>
<section aria-label="播放器与选集">
<video controls playsinline id="v" preload="metadata">请使用支持 MP4 的浏览器播放。</video>
<div id="err" role="status"></div>
<div id="bar"><span id="episode"></span><h1 id="current"></h1><label><input type="checkbox" checked id="auto"> 连播</label><select id="speed" aria-label="播放速度"><option value="0.8">0.8 倍</option><option selected value="1">原速</option><option value="1.2">1.2 倍</option><option value="1.5">1.5 倍</option><option value="1.8">1.8 倍</option></select></div>
<nav id="list" aria-label="十二集目录"></nav>
</section>
<section id="reading" aria-label="对照阅读">
<div class="top"><h2 id="bookpart"></h2><a id="scan" target="_blank" rel="noopener">查看影印页 ↗</a></div>
<label class="search"><i></i><input type="search" placeholder="搜索全书原文、白话和段名" id="query" aria-label="搜索全书"></label>
<div class="tabs"><button data-mode="2" class="on">原文对照</button><button data-mode="1">只看白话</button><button data-mode="0">只看原文</button><button id="follow" aria-pressed="true">跟随播放</button></div>
<div id="entries" class="mode2"></div><div id="stat"></div>
</section>
</main>
<footer><span>四集十二讲　·　701 段正文　·　点击段名即可跳转</span><a href="性命圭旨·一山房刻本影印.pdf" target="_blank">一山房刻本影印册 ↗</a><a href="原文与白话对照.md" download>保存文字对照稿 ↓</a></footer>
</div>
<dialog id="info"><button onclick="this.parentNode.close()">关闭</button><h2>这份讲读如何使用</h2>
<p>选一集，或点击段名，从那一段听起。滚动对照稿后若想回到当前进度，点击“跟随播放”。输入词语可在十二集中检索，清空后返回当前集。连续播放可在播放器下方切换。</p>
<p>从《元集·大道说》到《贞集》第九节末偈，按原书次序用现代汉语讲述。每集引子、分段与小标题为便于观看所加。相邻引诗、重文有合讲，长段有分讲。未收卷首序跋。</p>
<p>底本采用<a href="@SOURCE@" target="_blank" rel="noopener">殆知阁电子文本</a>。书页选自<a href="https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN3303598630&PHYSID=PHYS_0007" target="_blank" rel="noopener">柏林国家图书馆藏一山房刻本</a>。电子文本中个别疑字、讹脱或异文仍保留，白话依上下文处理，未经逐字校勘。插页作图版参考。</p>
<p>画作选自克利夫兰艺术博物馆开放馆藏，经局部裁切与调色。旁白为普通话合成男声，配乐为原创合成器乐，模拟琴弦、箫与磬的音色。<a href="图版与制作说明.txt" target="_blank">查看来源清单</a></p>
<p>书中有关生理、修持及神异的说法属历史文献观点。请勿仿效服药、闭气等做法或据此治病。</p>
</dialog>
<script>
const book=@BOOK@;
const $=s=>document.getElementById(s),v=$('v'),list=$('list'),entries=$('entries'),query=$('query');
let index=-1,active=-1,follow=true,mode=2,saved=0;
const clock=x=>[Math.floor(x/60),Math.floor(x%60)].map(y=>('0'+y).slice(-2)).join(':');
const btns=book.map((b,n)=>{
 const el=document.createElement('button');el.innerHTML='<b>'+String(n+1).padStart(2,'0')+'</b>'+b.title+'<small>'+b.total+'</small>';el.title=b.volume+' · '+b.subtitle+'  '+b.total;
 el.onclick=()=>choose(n,0,true);list.appendChild(el);return el
});
function following(x){follow=x;$('follow').setAttribute('aria-pressed',x)}
$('follow').onclick=()=>{following(!follow);if(follow){query.value='';draw();sync(true)}};
$('about').onclick=()=>$('info').showModal();
$('speed').onchange=()=>v.playbackRate=Number($('speed').value);
function start(x,play){
 if(x||play)v.currentTime=x;v.playbackRate=Number($('speed').value);if(play)v.play().catch(e=>{if(e.name==='NotAllowedError')$('err').textContent='点击播放键继续。'});sync(true)
}
function choose(n,x,play){
 query.value='';$('err').textContent='';following(true);
 if(index!==n){
  index=n;const b=book[n];
  btns.forEach((el,i)=>el.classList.toggle('active',i===n));
  $('episode').textContent=b.volume+' · 第'+b.num+'集';$('current').textContent=b.title;
  $('bookpart').textContent=b.volume+' · '+b.subtitle;$('scan').href='性命圭旨·一山房刻本影印.pdf#page='+(Number(b.scan.slice(-4))-4);
  v.poster=b.media+'.jpg';v.onloadedmetadata=()=>start(x,play);v.src=b.media+'.mp4';v.load();
 }else start(x,play);
 draw()
}
function rich(el,t,key){
 if(!key){el.textContent=t;return}
 t.split(key).forEach((s,i)=>{if(i){let m=document.createElement('mark');m.textContent=key;el.append(m)}el.append(document.createTextNode(s))})
}
function draw(){
 const key=query.value.trim();entries.replaceChildren();entries.className='mode'+mode;let count=0;
 book.forEach((b,n)=>{
 if(!key&&n!==index)return;
 b.passages.forEach((p,j)=>{
  if(mode===0&&!p.src)return;
  if(key&&![p.head,mode===0?'':p.txt,mode===1?'':p.src].some(t=>t.includes(key)))return;
  const el=document.createElement('article');el.id='p'+n+'-'+j;
  const btn=document.createElement('button'),tm=document.createElement('time'),hd=document.createElement('span');tm.textContent=(key?String(n+1).padStart(2,'0')+' / ':'')+clock(p.time);rich(hd,p.head,key);
  btn.append(tm,hd);btn.onclick=()=>{if(key||index!==n)choose(n,p.time,true);else{following(true);start(p.time,true)}if(innerWidth<=850)v.scrollIntoView({behavior:'smooth',block:'start'})};
  el.append(btn);
  for(const [c,val] of [['note',p.note],['src',p.src],['now',p.txt]])if(val){let child=document.createElement('p');child.className=c;rich(child,val,key);el.append(child)}
  entries.append(el);count++
 })});
 $('stat').textContent=key?'找到 '+count+' 个匹配段落':book[index].passages.length-1+' 段正文 · '+book[index].total;
 if(!count)entries.textContent='没有找到匹配段落，试试较短的词。';
 entries.scrollTop=0;active=-1;sync(!key)
}
function sync(force){
 if(index<0)return;
 const ps=book[index].passages;let j=0;while(j+1<ps.length&&ps[j+1].time<=v.currentTime+.025)j++;
 if(j===active&&!force)return;active=j;
 const last=entries.querySelector('.live');if(last)last.classList.remove('live');
 const el=$('p'+index+'-'+j);
 if(el){el.classList.add('live');if(follow&&!query.value.trim()){const y=el.getBoundingClientRect().top-entries.getBoundingClientRect().top;entries.scrollTop+=y-5}}
}
v.addEventListener('timeupdate',()=>sync(false));
v.onended=()=>{if($('auto').checked&&index+1<book.length)choose(index+1,0,true)};
v.onerror=()=>{$('err').textContent='视频暂时无法载入。请将此页面和同名视频保存在同一文件夹，用浏览器打开。'};
v.onplay=()=>{$('err').textContent=''};
query.oninput=draw;
entries.onwheel=entries.ontouchmove=()=>following(false);
document.querySelectorAll('[data-mode]').forEach(e=>e.onclick=()=>{mode=+e.dataset.mode;document.querySelector('.on').classList.remove('on');e.classList.add('on');draw();sync(true)});
choose(0,0,false);
</script></body></html>

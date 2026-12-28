<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>经络就在身边 · 序章原画手册</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#1a413c;background:#f5f1e6;font:16px/1.8 "Microsoft YaHei",sans-serif}main{max-width:1060px;margin:auto;padding:32px 24px 72px}header{background:#13423f;border-radius:16px;overflow:hidden;color:#fffaec;display:flex;justify-content:space-between}header section{padding:27px 34px}header img{height:235px;width:200px;object-fit:cover;object-position:center 30%}h1,h2{font-family:"Songti SC",SimSun,serif;line-height:1.35;margin:8px 0}h1{font-size:32px}header small{color:#e1c795;letter-spacing:4px}header p{margin:6px 0 14px;font-size:15px}a{color:inherit;text-underline-offset:5px}header a{font-size:14px;color:#ffe4af;margin-right:16px}nav{display:flex;gap:6px;padding:15px 0;background:#f5f1e6;position:sticky;top:0;z-index:1;overflow:auto}
button{font:inherit;font-size:14px;font-weight:600;white-space:nowrap;cursor:pointer;color:#24554d;border:1px solid #bfcec3;border-radius:7px;background:transparent;padding:7px 14px}button:hover{border-color:#19544a}button.on,button.primary{background:#19544a;color:white;border-color:#19544a}article{background:#fffdf7;border:1px solid #dfdbc9;border-radius:14px;padding:23px 28px;margin-bottom:20px;scroll-margin-top:84px}article small,.sub{color:#606d63;font-size:14px}h2 b{font:600 19px Georgia;color:#a5462f;margin-right:15px}.row,footer{display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}.pill{font-size:14px;color:#97412d;background:#f7ebdc;padding:3px 10px;border-radius:6px}.refs{display:flex;gap:15px;margin-top:12px;align-items:center;flex-wrap:wrap}.refs a{display:flex;align-items:center;gap:7px;font-size:14px}.refs img{background:#eee5d2;object-fit:cover;width:58px;height:58px;border-radius:7px}article p{margin:14px 0;line-height:1.95;color:#253a34}summary{cursor:pointer;font-size:14px;color:#65766c}details{font-size:14px}footer{margin-top:14px;padding-top:14px;border-top:1px solid #e9e3d4}footer span{color:#995036;font-size:14px}button+button{margin-left:7px}#intro{font-size:15px;margin:0 0 15px}textarea{width:100%;height:180px}#msg{position:fixed;bottom:30px;left:50%;transform:translateX(-50%);background:#193f39;color:white;border-radius:30px;padding:7px 20px}#msg:empty{display:none}
@media(max-width:720px){main{padding:12px}article,header section{padding:16px}header img{display:none}h1{font-size:26px}h2{font-size:21px}nav button{padding:6px 10px}article p{font-size:15px}}
</style><main>
<header><section><small>经络就在身边　／　序章</small><h1>人活一口气，补的到底是什么？</h1><p>先用 A03 试侧脸、茶盏和手势。第一批只需 8 张，按编号保存原图。<br>人偶沿用象牙白模型，经文、穴位、圆窗和动效留到后期。</p>
<a href="优先8张.txt">优先 8 张 TXT</a><a href="全部生图提示词.txt">全部文案</a><a href="人偶入片.jpg">看人偶入片效果</a></section><a href="风格参考/山水侧颜.png" style="margin:0;display:flex"><img alt="山水侧颜" src="风格参考/山水侧颜.png"></a></header>
<nav></nav><div id="intro"></div><div id="list"></div><div role="status" id="msg"></div></main><script>
const data=__CARDS__,shots=__SHOTS__,q=x=>document.querySelector(x),list=q('#list'),nav=q('nav');
const labels=['优先 8 张','可复用 11 张','封面 3 张','全部 22 张','分镜对照'];
let timer;
async function copy(btn,k,mode){
const val=data.find(r=>r.k===k)[mode];let ok=false;
try{await navigator.clipboard.writeText(val);ok=true}catch{}
if(!ok){let t=document.createElement('textarea');btn.closest('article').append(t);t.value=val;t.focus();t.select();try{ok=document.execCommand('copy')}catch{}if(ok)t.remove()}
q('#msg').textContent=ok?k+' 已复制':'请按 Ctrl+C 复制已选内容';clearTimeout(timer);timer=setTimeout(()=>q('#msg').textContent='',2200)}
function show(i){
nav.innerHTML=labels.map((s,j)=>'<button class="'+(i===j?'on':'')+'" onclick="show('+j+')">'+s+'</button>').join('');
q('#intro').innerHTML=['端茶 A03 → A04、A05　　晨起 A06 → A07、A08　　晨练 A01 → A02<br>点缩略图打开原图。只能传一张参考图时，先选山水侧颜，后续动作优先用上一张定稿。','已有人物、道具与背景画面。想统一笔触时，再按需替换。','标题留给后期排版。横封面以竖封面为参考。','点参考图查看原图。可分别复制正向、反向，或合并成一段。','时间为整段分镜的起止时间。点编号查看对应提示词。<a href="22镜对照.txt">纯文本对照</a>'][i];
if(i===4)list.innerHTML=shots.map(x=>'<article><small>'+x.span+'</small><h2>'+x.title+'</h2><div>'+x.assets.map(link).join('　')+(x.ivory?'　象牙白人偶':'')+'</div><p>'+x.text+'</p><div class="sub">'+x.act+'</div></article>').join('');
else list.innerHTML=data.filter(x=>x.group===i||i===3).map(x=>'<article id="'+x.k+'"><div class="row"><h2><b>'+x.k+'</b>'+x.t+'</h2><span class="pill">'+x.s+'　·　'+x.k+'.png</span></div><small>'+x.span+'</small><div class="refs"><small>参考图</small>'+x.dep.map(d=>link(d.slice(0,3),d)).join('')+x.pics.map(p=>'<a href="风格参考/'+p+'.png" target="_blank"><img alt="" src="风格参考/'+p+'.png">'+p+'</a>').join('')+(x.ref==='无需参考图'?'无需参考图':'')+'</div><p>'+x.p+'</p><details><summary>反向提示词</summary>'+x.neg+'</details><footer><span>'+x.note+'</span><div>'+['p','neg','full'].map((m,j)=>'<button class="'+(j===2?'primary':'')+'" data-key="'+x.k+'" data-mode="'+m+'">'+['复制正向','复制反向','复制整条'][j]+'</button>').join('')+'</div></footer></article>').join('');
window.scrollTo(0,0)}
function link(k,d){return '<a href="#'+k+'" data-jump="'+k+'">'+(d||k)+'</a>'}
list.onclick=e=>{const b=e.target;if(b.dataset.key)copy(b,b.dataset.key,b.dataset.mode);if(b.dataset.jump){e.preventDefault();let k=b.dataset.jump;show(3);q('#'+k).scrollIntoView()}}
show(0);
</script></html>

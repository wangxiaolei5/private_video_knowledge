from pathlib import Path
p=Path(__file__).resolve().parent
r=p.parent
def read(k):
 s=(r/k).read_text('utf-8-sig')
 assert s==(p/'入库前备份'/k).read_text('utf-8-sig'),k
 return s
idx=read('刷新索引.py')
templ=read('检索页模板.txt')
def edit(s,a,b):
 assert a in s,a
 return s.replace(a,b,1)
idx=edit(idx,'simp=str.maketrans(variants)',"""zz=p/'02 原文与出处'/'庄子'
zt=p/'03 选题与改编'/'庄子寓言'
zmap=zz/'检索字表.json'
if zmap.is_file():
 for c,v in json.loads(read(zmap)).items():variants.setdefault(c,v)
simp=str.maketrans(variants)""")
idx=edit(idx," if f.parent==dao and",r""" if f.parent==zz and '### ZH-' in s:
  n=int(f.stem[:2])
  src=re.search(r'\[所据版本\]\((https://[^)]+)\)',s)[1]
  trans=re.search(r'\[白话对照与来源\]\((https://[^)]+)\)',s)[1]
  vol='内篇' if n<8 else '外篇' if n<=22 else '杂篇'
  for part in re.split(r'(?m)^### ',s)[1:]:
   head,body=part.split('\n',1)
   no=head.split(' ',1)[0][3:]
   rows.append(dict(cat='道家原著',group='庄子 · '+vol+' · '+f.stem,book='庄子',title=head,rawtitle=head,body=clean(body),source=src,translation=trans,doc=path(f),original=True,traditional=True,anchor='zz-'+no,ref=no))
 elif f.parent==zt and re.match(r'^\d\d-\d\d ',f.name):
  no=f.name[:5]
  rows.append(dict(cat='庄子寓言选题',group='ZH-'+no,title=f.stem[6:],body=clean(s),doc=path(f),anchor='idea-'+no,ref=no))
 elif f.parent.name=='一日一庄子' and '[视频定位]' in s:
  for num,part in enumerate(re.split(r'(?m)^### ',s)[1:],1):
   head,body=part.split('\n',1)
   m=re.search(r'\[视频定位\]\((.*?)#t=(\d+(?:\.\d+)?)\)',body)
   if not m:continue
   movie=(f.parent/unquote(m[1])).resolve()
   href=quote(Path(os.path.relpath(movie,p)).as_posix()) if movie.exists() and movie.suffix.lower()=='.mp4' else ''
   rows.append(dict(cat='一日一庄子片段',group='空船之喻',title=head,body=clean(body.replace(m[0],'')),doc=path(f),video=href,time=float(m[2]),anchor='clip-'+str(num),ref='20-02'))
 elif f.parent.name=='一日一庄子' and '## 口播正文' in s:
  rows.append(dict(cat='一日一庄子剧本',group='讲读定稿' if f.name.startswith('01') else '口播稿',title=f.stem,body=clean(s),doc=path(f),anchor='script-'+f.name[:2],ref='20-02' if f.name.startswith('01') else '04-04'))
 elif f.parent==dao and""")
idx=edit(idx,"template=read(p/'检索页模板.txt')","""clip=next((x for x in rows if x.get('anchor')=='clip-2'),None)
for row in rows:
 if row.get('anchor')=='zz-20-02' and clip and clip.get('video'):
  row.update(video=clip['video'],time=clip['time'],sample=True)
template=read(p/'检索页模板.txt')""")
templ=edit(templ,'<a href="#dao"','<a href="#zhuangzi" id="zzbook">庄子原文</a><a href="#zztopics" id="zztopics">庄子选题</a><a href="#dao"')
templ=edit(templ,'试着查 <button>','试着查 <button>空船之喻</button><button>无用之木</button><button>濠梁之上</button><button>')
templ=edit(templ,'<video controls','<div class="tools" id="rel" style="margin-top:8px;gap:6px 15px"></div><video controls')
templ=edit(templ,'</style>',"""#rel a{font-size:14px;color:#754f18}#rel:empty{display:none}#rel a:hover{color:#143e30}
#body b{display:inline-block;padding:2px 11px;color:#174736;background:#e6eddf;border-radius:5px;font-size:15px}
#body b[data-type="参考白话"]{background:#f6e9c5;color:#6e4a1f}
@media(max-width:1050px){header a:first-of-type{margin-left:0}}
</style>""")
templ=edit(templ,"rows.filter(r=>r.video).length","rows.filter(r=>r.video&&!r.sample).length")
templ=edit(templ,"+' 条道家原著　·　'", "+' 条道家原著（含庄子 '+rows.filter(r=>r.book==='庄子').length+' 段）　·　'+rows.filter(r=>r.cat==='庄子寓言选题').length+' 条庄子选题　·　'")
templ=edit(templ,"const esc=s=>",r"""const refs=new Map(rows.filter(r=>r.anchor).map(r=>[r.anchor,r]));
const zzAlias=s=>simple(s).toLowerCase().replace(/鴈/g,'雁').replace(/劒/g,'剑').replace(/鼔/g,'鼓').replace(/覩/g,'睹').replace(/眞/g,'真').replace(/衞/g,'卫').replace(/爲/g,'为').replace(/於/g,'于').replace(/兦/g,'亡').replace(/蜋/g,'螂');
function zlinks(r){
 const wrap=$('rel');wrap.replaceChildren();if(!r?.ref)return;
 const add=(addr,label)=>{const a=document.createElement('a');a.href=addr;a.textContent=label;if(addr.startsWith('https:')){a.target='_blank';a.rel='noopener'}wrap.append(a)};
 const go=(addr,label)=>{if(refs.has(addr)&&r.anchor!==addr)add('#'+addr,label)};
 go('zz-'+r.ref,'原文与白话');go('idea-'+r.ref,'看选题');
 if(r.ref==='04-04'||r.ref==='04-07'){go('script-02','第 2 集剧本');go(r.ref==='04-04'?'zz-04-07':'zz-04-04',r.ref==='04-04'?'核对篇末引文':'回到栎社树')}
 if(r.ref==='20-02'){go('script-01','第 1 集剧本');add('#zzfilm','分段播放')}
 if(r.translation)add(r.translation,'白话来源');
 if(r.book==='庄子'){
  const [ch,no]=r.ref.split('-');const next=delta=>'zz-'+ch+'-'+String(+no+delta).padStart(2,'0');
  go(next(-1),'上一段');go(next(1),'下一段');
 }
}
const esc=s=>""")
templ=edit(templ,' current=r;mov.pause();',' zlinks(r);current=r;mov.pause();')
templ=edit(templ,"  $('origin').href=r.source;", """  if(r.book==='庄子'){
   $('doc').textContent='打开本篇';
   $('warning').textContent='原文据维基文库贡献者整理本 · CC BY-SA 4.0。参考白话据 NiuTrans 汇编，个别句读或有出入。'+(simplified?' 简体为辅助转换。':'');
  }
  $('origin').href=r.source;""")
templ=edit(templ," $('play').hidden=!r.video;", """ $('play').textContent=r.sample?'播放空船故事 · 00:26':'从这里播放';
 $('play').hidden=!r.video;""")
templ=edit(templ," const target=r.book?searchable.get(r):body;"," const target=r.ref?zzAlias(body):r.book?searchable.get(r):body;")
templ=edit(templ,"esc(r.book?simple(t):t)","esc(r.ref?zzAlias(t):r.book?simple(t):t)")
templ=edit(templ," $('body').append(body.slice(pos));",r""" $('body').append(body.slice(pos));
 if(r.ref){
  for(const node of Array.from($('body').childNodes)){
   if(node.nodeType!==3)continue;
   const bits=node.textContent.split(/^(原文|参考白话|编者按|选题|故事提要|哲理解读|生活场景|口播开头|改编核对|口播正文|片尾题字|出处与改编)(?=\n|　|$)/gm);
   if(bits.length>1)node.replaceWith(...bits.map((s,i)=>{if(i%2===0)return s;const b=document.createElement('b');b.textContent=s;b.dataset.type=s;return b}));
  }
 }""")
templ=edit(templ,"   if(r.book){const name=", """   if(r.ref){
    if(!terms.length)return true;
    const name=zzAlias(key(r)+' '+r.title+' '+r.body+' '+(r.ref==='02-13'?'庄周梦蝶 梦为蝴蝶':'')+(r.ref==='07-06'?'混沌凿窍':'')+(r.ref==='20-02'?'虚舟 空舟 空船之喻':''));
    return terms.every(t=>name.includes(zzAlias(t)));
   }
   if(r.book){const name=""")
templ=edit(templ,"let score=r=>terms.reduce(","let score=r=>(r.ref&&r.book==='庄子'&&terms.every(t=>zzAlias(r.title+' '+r.body.split('参考白话')[0]).includes(zzAlias(t)))?16:0)+terms.reduce(")
templ=edit(templ,"current.original&&!current.traditional?",r"""current.book==='庄子'?'\n\n原文 · 维基文库贡献者 CC BY-SA 4.0'+(simplified?'（自动转简）':'')+'\n'+current.source+'\n参考白话 · NiuTrans 汇编，原来源见\n'+current.translation:current.original&&!current.traditional?""")
templ=edit(templ,"const libraries={","const libraries={'#zhuangzi':'book:庄子','#zztopics':'庄子寓言选题','#zzfilm':'一日一庄子片段',")
templ=edit(templ,"function openLibrary(hash){cat.value=libraries[hash]||'';fs.value='';search()}", """function openLibrary(hash){
 const target=refs.get(hash.slice(1));
 cat.value=target?(target.book?'book:'+target.book:target.cat):libraries[hash]||'';fs.value='';search();
 if(target){
  if(target.book)hits=hits.filter(r=>r.group===target.group);
  limit=Math.max(35,hits.indexOf(target)+1);view(target);display();
  const chosen=list.querySelector('.active');if(chosen)list.scrollTop=Math.max(0,chosen.offsetTop-list.offsetTop-35);
 }
}""")
templ=edit(templ,"['library','dao']","['library','dao','zzbook','zztopics']")
templ=edit(templ,"if(libraries[location.hash])","if(libraries[location.hash]||refs.has(location.hash.slice(1)))")
compile(idx,'刷新索引.py','exec')
(r/'刷新索引.py').write_text(idx,'utf8')
(r/'检索页模板.txt').write_text(templ,'utf8')


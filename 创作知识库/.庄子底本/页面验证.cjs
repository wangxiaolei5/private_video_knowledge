const {chromium}=require(process.argv[2]);const path=require('path');const {pathToFileURL}=require('url');const fs=require('fs');
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true,args:['--disable-gpu','--no-first-run']});
 try{
 const a=await browser.newPage({viewport:{width:1360,height:940}});
 let errors=[];a.on('pageerror',e=>errors.push(e.message));
 const base=pathToFileURL(path.resolve('..','打开知识库.html')).href;
 await a.goto(base+'#zhuangzi');
 a.setDefaultTimeout(4000);
 let el=s=>a.locator(s).innerText();
 console.log(await el('#stats'),await el('#count'),await el('#title'),errors);
 const look=async t=>{await a.locator('#find').fill(t);return [t,await el('#count'),await el('#title')]};
 for(let q of ['庄周梦蝶','虚己以游世','人能虛己以遊世','ZH-04-04','无用之木','栎社树','人皆知有用之用','庄子 秋水 濠梁','濠梁之上','曳尾涂中','齐物论','其名为鲲','其名爲鯤','空船之喻'])console.log(...await look(q));
 await a.locator('#edition').click();
 console.log('简体包含', (await el('#body')).includes('人能虚己以游世'),await el('#rel'));
 await a.locator('#play').click();
 await a.waitForFunction(()=>document.querySelector('video').readyState>=1||document.querySelector('video').error);
 console.log(await a.locator('#movie').evaluate(v=>[v.duration,v.currentTime,v.error?.message]));
 await a.locator('#rel a[href="#idea-20-02"]').click();await a.waitForURL(/idea-20-02/);
 console.log(await el('#title'),await el('#rel'));
 await a.locator('#rel a[href="#script-01"]').click();await a.waitForURL(/script-01/);
 console.log(await el('#title'),await el('#rel'));
 await a.goto(base+'#zz-04-04');
 await a.waitForFunction(()=>document.querySelector('#title').innerText.includes('栎社树'));
 console.log('深层链接', await el('#title'), await el('#count'),await el('#rel'));
 await a.screenshot({path:'核查.png'});
 await a.locator('#rel a[href="#zz-04-07"]').click();await a.waitForURL(/zz-04-07/);
 console.log(await el('#title'));
 for (let hash of ['#zztopics','#zzfilm','#classics','#taiyi','#xingming','#dao']){
  await a.goto(base+hash);await a.waitForFunction(h=>location.hash===h,hash);console.log(hash,await el('#count'),await el('#title'));
 }
 console.log('errors',errors);
 } finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

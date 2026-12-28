// صور ملف Word: خلفية الغلاف وخلفية الصفحات والأيقونات
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{fs.mkdirSync('build/dx',{recursive:true});const b=await chromium.launch();
const p=await b.newPage({viewport:{width:450,height:800},deviceScaleFactor:3});
await p.goto('file://'+process.cwd()+'/build/1-manhaj.html');await p.evaluate(()=>document.fonts.ready);
await p.addStyleTag({content:'.cover h1,.cover .k,.cover .s{visibility:hidden}'});
await p.screenshot({path:'build/dx/cover.png',clip:{x:0,y:0,width:450,height:800}});
await p.evaluate(()=>{document.querySelectorAll('.pg')[1].querySelectorAll('.top,.body,nav').forEach(e=>e.style.visibility='hidden');document.querySelectorAll('.pg')[1].scrollIntoView()});
await p.screenshot({path:'build/dx/page.png'});
await p.evaluate(()=>{const e=document.querySelectorAll('.pg')[1].appendChild(document.createElement('div'));e.style.cssText='position:absolute;left:0;top:0;width:450px;height:60px;background:#0B1F3F'});
await p.screenshot({path:'build/dx/page-dark.png'});
const names=await p.evaluate(()=>[...document.querySelectorAll('symbol')].map(s=>s.id));
for(const n of names)for(const [k,c] of [['g','#C9A24B'],['d','#80590B'],['l','#EBC977'],['w','#DCE4F1'],['n','#0B1F3F']]){
 await p.evaluate(([n,c])=>{document.body.style.background='transparent';let e=document.getElementById('zz')||document.body.appendChild(document.createElement('div'));e.id='zz';e.style.cssText='position:fixed;left:0;top:0;width:32px;height:32px;z-index:99;color:'+c;e.innerHTML='<svg class="i" style="width:32px;height:32px" viewBox="0 0 24 24"><use href="#'+n+'"/></svg>';document.querySelectorAll('.pg').forEach(x=>x.style.display='none')},[n,c]);
 await p.screenshot({path:`build/dx/${n}-${k}.png`,clip:{x:0,y:0,width:32,height:32},omitBackground:true});}
await b.close()})();

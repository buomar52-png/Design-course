const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const f=process.argv[2];const p=await b.newPage({viewport:{width:450,height:800}});
await p.goto('file://'+process.cwd()+'/build/'+f+'.html');await p.evaluate(()=>document.fonts.ready);
console.log((await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(s=>{const o=s.querySelector('.body');if(!o)return s.id;const a=s.querySelector('.art');
 const kids=[...o.children];const last=()=>kids[kids.length-1].getBoundingClientRect().bottom-s.getBoundingClientRect().top;let z=1;
 const bad=()=>a?(a.getBoundingClientRect().height<150||last()>722):last()>718;
 while(bad()&&z>.88){z-=.01;kids.forEach(c=>c.style.zoom=z)}
 let note='';
 if(!a){let r=714-last();while(714-last()>25&&z<1.1){z+=.01;kids.forEach(c=>c.style.zoom=z)}r=714-last();if(r>0)o.style.gap=Math.min(12+r/(kids.length-1),42)+'px';note=' rest='+Math.round(714-last())}
 else {while(a.getBoundingClientRect().height>330&&z<1.12){z+=.01;kids.forEach(c=>c.style.zoom=z)};note=' art='+Math.round(a.getBoundingClientRect().height)}
 return s.id+' z='+z.toFixed(2)+note+' last='+Math.round(last())}))).join('\n'));
await p.pdf({path:'build/'+f+'.pdf',width:'450px',height:'800px',printBackground:true,preferCSSPageSize:true,tagged:true});await b.close()})();

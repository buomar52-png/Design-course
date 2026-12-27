const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){const p=await b.newPage({viewport:{width:450,height:800}});
await p.goto('file://'+process.cwd()+'/build/'+f+'.html');await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>[...document.querySelectorAll('.pg:not(.cover)')].map(s=>{const o=s.querySelector('.body');const top=o.getBoundingClientRect().top;
 const fit=()=>{const l=[...o.children].pop().getBoundingClientRect().bottom;return o.getBoundingClientRect().bottom-10-l};
 let z=1,free=fit();const min=.93,max=1.09;
 if(free<0){while(fit()<0&&z>min){z-=.01;[...o.children].forEach(c=>c.style.zoom=z)}}
 else{while(fit()>18&&z<max){z+=.01;[...o.children].forEach(c=>c.style.zoom=z)} while(fit()<0){z-=.01;[...o.children].forEach(c=>c.style.zoom=z)}}
 const rest=fit(); if(rest>0){o.style.gap=Math.min(9+rest/Math.max(1,o.children.length-1),20)+'px'}
 const wide=[...o.querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&getComputedStyle(e).display!='inline').length;
 return s.id+' free='+Math.round(free)+' z='+z.toFixed(2)+' rest='+Math.round(rest)+(wide?' WIDE'+wide:'')}));
console.log(f+'\n'+r.join('\n'));
await p.pdf({path:'build/'+f+'.pdf',width:'450px',height:'800px',printBackground:true,preferCSSPageSize:true,tagged:true,outline:false});}
await b.close()})();

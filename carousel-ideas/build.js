// node build.js  →  png/*.png (2160×2700) + carousel.pdf
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>window.ready);
for(let i=1;i<5;i++)await p.locator('#s'+i).screenshot({path:`${__dirname}/png/slide-${i}.png`});
await p.pdf({path:__dirname+'/carousel.pdf',width:'1080px',height:'1350px',printBackground:true,preferCSSPageSize:true});await b.close()})()

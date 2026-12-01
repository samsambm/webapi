const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){const land=f.includes('1200x628');
 const p=await b.newPage({viewport:land?{width:1200,height:628}:{width:1080,height:1350},deviceScaleFactor:2});
 await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.waitForTimeout(1200);await p.screenshot({path:f+'.png'});await p.close();}
await b.close()})()

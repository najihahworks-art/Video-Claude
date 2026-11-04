const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:2134}});
await p.goto('file://'+process.cwd()+'/bg.html');await p.screenshot({path:'bg.png'});await b.close()})();

const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [v,dir,from,to,step]=process.argv.slice(2);const spec=JSON.parse(fs.readFileSync(`${v}_spec.json`));
fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.addInitScript(s=>{window.SPEC=s},spec);await p.goto('file://'+process.cwd()+'/overlay.html');await p.evaluate(()=>document.fonts.ready);
const N=Math.round(spec.dur*30);const a=from?+from:0,z=to?+to:N,st=step?+step:1;
for(let i=a;i<z;i+=st){await p.evaluate(t=>window.render(t),i/30);await p.screenshot({path:`${dir}/${String(i).padStart(5,'0')}.png`,omitBackground:true});}
await b.close()})();

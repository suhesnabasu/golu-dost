const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()!='log')console.log(m.text().slice(0,200))});
await p.goto('file:///home/claude/golu_pipeline/ep/index.html');await p.waitForTimeout(800);
for(const t of process.argv[2].split(',')){await p.evaluate(x=>{window.__timelines.main.seek(+x)},t);await p.waitForTimeout(60);await p.screenshot({path:`/tmp/s_${t}.png`})}await b.close()})()

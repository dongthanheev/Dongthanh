const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:390,height:800}})).newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(800);
for(const lv of [1,2,3,4]){await p.click('[data-nav="home"]');await p.waitForTimeout(150);await p.click(`[data-a="gtl"][data-l="${lv}"]`);await p.waitForTimeout(150);
 const n=await p.$$eval('.lessons',e=>e[0].querySelectorAll('.lcard').length);
 for(let i=0;i<n;i++){await p.click('[data-nav="home"]');await p.waitForTimeout(100);await p.click(`[data-a="gtl"][data-l="${lv}"]`);await p.waitForTimeout(100);
  await p.evaluate(i=>document.querySelectorAll('.lessons')[0].querySelectorAll('.lcard')[i].click(),i);await p.waitForTimeout(120);
  for(const t of ['g','r']){await p.click(`[data-a="tab"][data-t="${t}"]`);await p.waitForTimeout(120)}
  const w=await p.$$eval('.w',e=>e.length);if(!w)er.push('no read words lv'+lv+' #'+i)}
 console.log('lv',lv,n)}
const r=await p.$$eval('.w',e=>e.length);console.log('last read words',r,'errors',er);await b.close()})()

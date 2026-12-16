const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:390,height:800}})).newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(()=>{window.__sp=[];});
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(800);
await p.evaluate(()=>{const o=window.speak;});
await p.click('[data-a="gtl"][data-l="1"]');await p.evaluate(()=>document.querySelectorAll('.lessons')[0].querySelector('.lcard').click());await p.waitForTimeout(200);
await p.click('[data-a="tab"][data-t="r"]');await p.waitForTimeout(300);
const log=[];p.on('response',r=>{if(r.url().includes('/audio/'))log.push(r.url().split('/').pop())});
await p.click('#rstudyb');await p.waitForTimeout(9000);
console.log('badge',await p.textContent('#sbadge'));console.log('clips',log.length,log.slice(0,6));
await p.click('#rstudyb');await p.waitForTimeout(300);console.log('btn',await p.textContent('#rstudyb'),'errors',er);await b.close()})()

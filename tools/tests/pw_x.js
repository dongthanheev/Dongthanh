const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:390,height:800}})).newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(800);
let tot=0;
for(const lv of [1,2,3,4]){await p.click('[data-nav="home"]');await p.waitForTimeout(100);await p.click(`[data-a="gtl"][data-l="${lv}"]`);await p.waitForTimeout(100);
 const n=await p.$$eval('.lessons',e=>e[0].querySelectorAll('.lcard').length);
 for(let i=0;i<n;i++){await p.click('[data-nav="home"]');await p.waitForTimeout(60);await p.click(`[data-a="gtl"][data-l="${lv}"]`);await p.waitForTimeout(60);
  await p.evaluate(i=>document.querySelectorAll('.lessons')[0].querySelectorAll('.lcard')[i].click(),i);await p.waitForTimeout(80);
  await p.click('[data-a="tab"][data-t="r"]');await p.waitForTimeout(80);
  const k=await p.$$('[data-a="rsel"]');if(k.length!==3)er.push('sel '+lv+'/'+i+': '+k.length);
  for(let x=0;x<3;x++){await p.click(`[data-a="rsel"][data-x="${x}"]`);await p.waitForTimeout(60);const w=await p.$$eval('.w',e=>e.length);if(!w)er.push('empty '+lv+'/'+i+'/'+x);
   const nog=await p.$$eval('.gw',els=>0);tot++}}
}
console.log('checked',tot);
// gloss missing check on one passage, screenshot
await p.screenshot({path:'/tmp/w/x1.png'});
console.log('errors',er);await b.close()})()

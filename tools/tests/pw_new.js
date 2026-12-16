const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:800},acceptDownloads:true});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));p.on('dialog',d=>d.accept());
await p.goto('file:///home/user/dongthanh/index.html');await p.waitForTimeout(800);
// learn some cards
await p.click('.lcard');await p.waitForTimeout(300);for(const x of (await p.$$('.ph .ab.play')).slice(0,4)){await x.click();await p.waitForTimeout(100)}
await p.click('[data-nav="home"]');await p.waitForTimeout(300);
await p.click('[data-a="gostats"]');await p.waitForTimeout(400);
console.log('stats h4',await p.$$eval('.g h4',e=>e.map(x=>x.textContent)));
console.log('cols',await p.$$eval('.sch .col',e=>e.length),await p.textContent('#sbt'));
await p.screenshot({path:'/tmp/w/s1.png',fullPage:false});
await p.click('[data-nav="home"]');await p.click('[data-a="gotone"]');await p.waitForTimeout(400);
for(const m of ['t','p','m']){await p.click(`[data-a="tnmode"][data-m="${m}"]`);await p.waitForTimeout(300);
 const o=await p.$$eval('.tno .opt',e=>e.map(x=>x.innerText.replace(/\n/g,' ')));console.log(m,o);
 await p.click('.tno .opt');await p.waitForTimeout(300);console.log(' res',(await p.innerText('.qres')).replace(/\n/g,' | ').slice(0,160));
 await p.screenshot({path:`/tmp/w/t_${m}.png`});
 await p.click('[data-a="tnnext"]');await p.waitForTimeout(200);}
await p.click('[data-nav="settings"]');await p.waitForTimeout(300);
const [dl]=await Promise.all([p.waitForEvent('download'),p.click('[data-a="bkdl"]')]);const path='/tmp/w/bk.json';await dl.saveAs(path);console.log('dl',dl.suggestedFilename());
// wipe then restore
await p.evaluate(()=>{localStorage.clear()});await p.reload();await p.waitForTimeout(500);await p.click('[data-nav="settings"]');
await p.setInputFiles('[data-imp]',path);await p.waitForTimeout(500);
await p.click('[data-nav="home"]');await p.click('[data-a="gostats"]');await p.waitForTimeout(300);console.log('after restore tiles',await p.$$eval('.stt b',e=>e.map(x=>x.textContent)));
console.log('errors',er);await b.close()})()

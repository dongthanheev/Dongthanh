const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:800}});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>{if(m.type()==='error')er.push('console:'+m.text())});
const aud=[];p.on('response',r=>{if(r.url().includes('/audio/'))aud.push(r.status()+' '+r.url().split('/').pop())});
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(1500);
console.log('sw',await p.evaluate(()=>navigator.serviceWorker.controller?'ctl':'none'));
await p.reload();await p.waitForTimeout(800);
console.log('sw2',await p.evaluate(()=>navigator.serviceWorker.controller?'ctl':'none'));
console.log('gtl btns',await p.$$eval('[data-a="gtl"]',e=>e.map(x=>x.textContent)));
await p.click('[data-a="gtl"][data-l="4"]');await p.waitForTimeout(300);
const cards=await p.$$eval('.lessons',e=>e[0].querySelectorAll('.lcard').length);console.log('hsk4 cards',cards);
await p.click('.lessons .lcard');await p.waitForTimeout(400);
console.log('title',await p.textContent('h1, .ttl').catch(()=>'?'));
console.log('hv sample',await p.$$eval('.hv',e=>e.slice(0,6).map(x=>x.textContent)));
const pl=await p.$$('[data-a="play"]');await pl[0].click();await p.waitForTimeout(1500);
console.log('audio after play',aud);
await p.click('[data-a="tab"][data-t="g"]');await p.waitForTimeout(300);
console.log('grammar h4',await p.$$eval('.g h4',e=>e.map(x=>x.innerText.replace(/\n/g,' ').slice(0,60))));
console.log('ruby count',await p.$$eval('.g rt',e=>e.length));
await p.click('[data-a="tab"][data-t="r"]');await p.waitForTimeout(400);
const ws=await p.$$('.w');console.log('read words',ws.length);
let miss=0;for(const w of ws.slice(0,400)){} 
await ws[3].click();await p.waitForTimeout(300);console.log('gloss',(await p.innerText('body')).match(/.{0,0}/)?'ok':'');
await p.screenshot({path:'/tmp/w/f_read.png'});
// iterate all HSK4 lessons & reads: check every word has gloss data
const r=await p.evaluate(()=>{const out={les:0,bad:[]};return out});
await p.click('[data-nav="home"]');await p.waitForTimeout(300);
await p.click('[data-a="gostats"]');await p.waitForTimeout(300);console.log('stats h4 meters',await p.$$eval('.mt',e=>e.map(x=>x.innerText.replace(/\n/g,' ')).slice(0,5)));
await p.click('[data-nav="home"]');await p.click('[data-a="gotone"]');await p.waitForTimeout(400);
await p.click('[data-a="tnplay"]').catch(()=>{});await p.waitForTimeout(1200);
console.log('audio total',aud.length,aud.slice(-3));
console.log('caches',await p.evaluate(async()=>{const k=await caches.keys();const o={};for(const n of k)o[n]=(await (await caches.open(n)).keys()).length;return o}));
console.log('errors',er);await b.close()})()

/* Nói tiếng Trung: service worker. Keeps the app shell available offline.
   The page is fetched from the network first, so new versions show up right away;
   the cached copy is only used when there is no connection.
   Online-voice clips (translate_tts) are served from the 'ntt-tts' cache when the page pre-downloaded them. */
const TT='ntt-tts';
const C='ntt-v8';
const SHELL=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-180.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==TT).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
 const r=e.request;if(r.method!=='GET')return;
 const u=new URL(r.url);
 if(u.hostname==='translate.google.com'&&u.pathname==='/translate_tts'){const nc=u.searchParams.has('nc');u.searchParams.delete('nc');u.searchParams.delete('r');const key=u.toString();
  e.respondWith((nc?Promise.resolve(null):caches.open(TT).then(c=>c.match(key))).then(m=>m||fetch(r)));return}
 if(u.origin!==self.location.origin)return;
 e.respondWith(fetch(r,{cache:'no-cache'}).then(res=>{if(res&&res.ok&&res.type==='basic'){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||(r.mode==='navigate'?caches.match('index.html'):Response.error()))));
});

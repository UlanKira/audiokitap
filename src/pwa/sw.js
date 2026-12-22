// Сайт открывается из памяти телефона сразу и без интернета, а новая версия подхватывается к следующему запуску.
const C='kitap-site',FILES=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'no-cache'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin)return;
  const key=q.mode==='navigate'?new URL('./',self.registration.scope).href:u.origin+u.pathname;
  const net=fetch(key,{cache:'no-cache'}).then(async r=>{if(r.ok)await(await caches.open(C)).put(key,r.clone());return r});
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(caches.open(C).then(c=>c.match(key)).then(r=>r||net));
});

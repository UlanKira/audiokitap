// Сайт открывается из памяти телефона сразу и без интернета, а новая версия подхватывается к следующему запуску.
const C='kitap-site',FILES=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'no-cache'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin)return;
  const key=q.mode==='navigate'?new URL('./',self.registration.scope).href:u.origin+u.pathname;
  const net=fetch(key,{cache:'no-cache'}).then(async r=>{
    if(!r.ok)return r;
    const c=await caches.open(C),old=await c.match(key),tag=x=>x.headers.get('etag')||x.headers.get('last-modified');await c.put(key,r.clone());
    if(q.mode==='navigate'&&old&&tag(old)&&tag(old)!==tag(r))for(const w of await self.clients.matchAll({type:'window'}))w.postMessage('new'); // страница предложит обновиться
    return r});
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(caches.open(C).then(c=>c.match(key)).then(r=>r||net));
});

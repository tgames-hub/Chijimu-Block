const CACHE='chijimu-v13';
const ASSETS=["./", "index.html", "manifest.webmanifest", "icons/apple-touch-icon.png", "icons/favicon-32.png", "icons/favicon-64.png", "icons/icon-128.png", "icons/icon-144.png", "icons/icon-152.png", "icons/icon-168.png", "icons/icon-192.png", "icons/icon-256.png", "icons/icon-384.png", "icons/icon-48.png", "icons/icon-512.png", "icons/icon-72.png", "icons/icon-96.png", "icons/icon-maskable-192.png", "icons/icon-maskable-512.png", "icons/social-1024x512.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.allSettled(ASSETS.map(a=>c.add(a)))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('chijimu-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(res=>{
    if(res.ok){const copy=res.clone();e.waitUntil(caches.open(CACHE).then(c=>c.put(e.request,copy)))}
    return res;
  }).catch(()=>caches.match(e.request,{ignoreSearch:true})));
});

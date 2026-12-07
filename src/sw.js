const C='advent-__VERSION__';  // filled in by build.py
const FILES=['./','index.html','scene.jpg','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET'||new URL(req.url).origin!==location.origin)return;
  if(req.url.endsWith('.mp3'))return;  // sound: straight from the network (iPhone needs range requests)
  const page=req.mode==='navigate'||req.url.endsWith('.html')||req.url.endsWith('/');
  e.respondWith(caches.open(C).then(async c=>{
    if(page){
      try{const r=await fetch(req,{cache:'no-store'});if(r.ok)c.put(req,r.clone());return r}
      catch(err){return (await c.match(req,{ignoreSearch:true}))||(await c.match('index.html'))}
    }
    const hit=await c.match(req,{ignoreSearch:true});
    const net=fetch(req).then(r=>{if(r.ok)c.put(req,r.clone());return r}).catch(()=>hit);
    return hit||net;
  }));
});

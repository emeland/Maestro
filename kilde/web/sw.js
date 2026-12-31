// Maestro: lagrer appen på mobilen og bytter versjon når brukeren trykker «Oppdater»
const V='__V__',SHELL='maestro-app-'+V,DATA='maestro-data',FILES=__FILES__,CORE=__COREF__;
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(SHELL);await c.addAll(['./','manifest.webmanifest','ikon-192.png','ikon-512.png'].map(u=>new Request(u,{cache:'reload'})));
 const d=await caches.open(DATA);for(const u of CORE)if(!await d.match(u))await d.add(u)})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('maestro-app-')&&k!==SHELL)await caches.delete(k);
 const d=await caches.open(DATA),ok=new Set(FILES.map(u=>new URL(u,self.registration.scope).href));for(const r of await d.keys())if(!ok.has(r.url))await d.delete(r);await self.clients.claim()})()));
self.addEventListener('message',e=>{if(e.data==='ny')self.skipWaiting()});
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);
 // filer som deles til Maestro fra andre apper legges til side og hentes av appen
 if(q.method==='POST'&&u.pathname.endsWith('/del')&&u.href.startsWith(self.registration.scope)){e.respondWith((async()=>{try{const f=(await q.formData()).getAll('filer').slice(0,1000),c=await caches.open('maestro-delt');for(const k of await c.keys())await c.delete(k);let i=0;for(const x of f)if(x&&x.name!==undefined)await c.put('./delt/'+i++,new Response(x,{headers:{'x-navn':encodeURIComponent(x.name||'sang')}}))}catch{}return Response.redirect('./?delt=1',303)})());return}
if(q.method!=='GET'||!u.href.startsWith(self.registration.scope))return;
 if(q.mode==='navigate'){e.respondWith((async()=>(await(await caches.open(SHELL)).match('./'))||fetch(q))());return}
 e.respondWith((async()=>{const p=u.href.slice(self.registration.scope.length);if(FILES.includes(p)){const d=await caches.open(DATA),h=await d.match(q.url);if(h)return h;const r=await fetch(q);if(r.status===200)await d.put(q.url,r.clone());return r}
  return(await(await caches.open(SHELL)).match(q))||fetch(q)})())});

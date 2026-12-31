// Busca sempre a versão nova; sem internet, usa a guardada.
const C='financas-12',A=['./','fonte.woff2','atualiza.js','app.js','nuvem.js','config.js','manifest.webmanifest','logo-louro.png','icone-louro-192.png','icone-louro-512.png'];
addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('financas-')&&x!==C).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 e.respondWith(fetch(r,r.mode==='navigate'?{cache:'no-cache'}:{}).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r.mode==='navigate'?'./':r,y)))}return x}).catch(async()=>await caches.match(r.mode==='navigate'?'./':r)||Response.error()))});

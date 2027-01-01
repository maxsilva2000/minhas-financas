// Busca sempre a versão nova; sem internet, usa a guardada.
const C='financas-19',A=['./','fonte.woff2','atualiza.js?v=2027.01.01-10','app.js?v=2027.01.01-10','nuvem.js?v=2027.01.01-10','config.js?v=2027.01.01-10','manifest.webmanifest','logo-louro.png','icone-louro-192.png','icone-louro-512.png'];
addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('financas-')&&x!==C).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 e.respondWith(fetch(r,r.mode==='navigate'?{cache:'no-cache'}:{}).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r.mode==='navigate'?'./':r,y)))}return x}).catch(async()=>await caches.match(r.mode==='navigate'?'./':r)||Response.error()))});
// Lembrete das contas com o aplicativo fechado: 3 dias antes, até ser paga. Um aviso por dia.
const H=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
async function lembra(){const a=new Date,h=H(a);if(a.getHours()<7)return;if(!await caches.has('mf-lembretes'))return;const c=await caches.open('mf-lembretes'),r=await c.match('lista'),u=await c.match('ultimo');if(!r||u&&await u.text()===h)return;
 const df=d=>Math.round((new Date(d+'T12:00')-new Date(h+'T12:00'))/864e5),l=(await r.json()).map(x=>({...x,f:df(x.d)})).filter(x=>x.f<=3&&x.f>=-7).sort((x,y)=>x.f-y.f);if(!l.length)return;
 const q=f=>f<0?'atrasada':f?f===1?'vence amanhã':'vence em '+f+' dias':'vence hoje';
 await self.registration.showNotification(l.length>1?l.length+' contas para pagar':l[0].n+' '+q(l[0].f),{body:l.length>1?l.slice(0,5).map(x=>x.n+': '+q(x.f)).join('\n')+(l.length>5?'\ne mais '+(l.length-5):''):'Toque para abrir e marcar como paga.',icon:'icone-louro-192.png',tag:'contas'});await c.put('ultimo',new Response(h))}
addEventListener('periodicsync',e=>{if(e.tag==='contas')e.waitUntil(lembra())});
addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>{const c=l.find(x=>x.url.startsWith(registration.scope));return c?c.focus():clients.openWindow('./')}))});

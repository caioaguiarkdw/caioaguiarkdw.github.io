const nameCache='estante-privada-v2';
const files=['./','./biblioteca.bin','./agenda.bin','./app.webmanifest','./icone192.png','./icone512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(nameCache).then(c=>c.addAll(files)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
if(!files.some(s=>new URL(s,self.location).href===e.request.url))return;
e.respondWith(caches.open(nameCache).then(async c=>{
try{const r=await fetch(e.request,{cache:'no-cache'});if(r.ok){await c.put(e.request,r.clone());return r}}catch{}
return await c.match(e.request)||Response.error()
}))
});
'use strict';
const key='bukti-kerja-0.1.0';
const files=['./index.html','./core.js','./app.js','./style.css','./manifest.webmanifest','./icon192.png','./icon512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(key).then(c=>c.addAll(files)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('bukti-kerja-')&&k!==key).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 const url=new URL(e.request.url);
 if(e.request.method!=='GET'||url.origin!==location.origin||!url.href.startsWith(self.registration.scope))return;
 if(e.request.mode==='navigate'){e.respondWith(caches.open(key).then(c=>c.match('./index.html')).then(r=>r||fetch(e.request)));return}
 if(files.some(p=>url.href===new URL(p,self.registration.scope).href))e.respondWith(caches.open(key).then(c=>c.match(e.request)).then(r=>r||fetch(e.request)));
});
// Keeps the whole site on the device, so it opens without a connection.
const V = 'wbeast-e7d0b5a1f7', FONTS = 'wbeast-fonts', CORE = ["index.html", "manifest.webmanifest", "favicon.png", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "engine.js", "womb.js", "props.js", "bodies.js", "extra.js", "app.js", "questions.json", "topics.json"];
self.addEventListener('install', e => e.waitUntil(caches.open(V).then(c => c.addAll(['./', ...CORE].map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('wbeast-') && n !== V && n !== FONTS).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url); if (r.method !== 'GET') return;
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) { e.respondWith(caches.open(FONTS).then(async c => { const hit = await c.match(r); if (hit) return hit; const x = await fetch(r); if (x.ok || x.type === 'opaque') c.put(r, x.clone()); return x; }).catch(() => Response.error())); return; }
  if (u.origin !== location.origin) return;
  e.respondWith(caches.open(V).then(c => c.match(r.mode === 'navigate' ? './' : r, { ignoreSearch: true })).then(hit => hit || fetch(r)));
});

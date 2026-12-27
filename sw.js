// Keeps the whole site on the device, so it opens without a connection.
const V = 'wbeast-e5ddd8d863', FONTS = 'wbeast-fonts', CSS = "https://fonts.googleapis.com/css2?family=Archivo+Black&family=Erica+One&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;0,800;1,400&family=Tajawal:wght@500;700&display=swap",
  CORE = ["index.html", "manifest.webmanifest", "favicon.png", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "engine.js", "womb.js", "props.js", "bodies.js", "extra.js", "app.js", "questions.json", "topics.json"];
// ?v= skips any older copy still held between GitHub and the reader, so one version is never mixed with another.
const core = () => caches.open(V).then(c => Promise.all(['./', ...CORE].map(async u => { const r = await fetch(u + '?v=' + V, { cache: 'reload' }); if (!r.ok) throw Error(u); await c.put(u, r); })));
const fonts = async () => {
  const c = await caches.open(FONTS), r = await fetch(CSS); if (!r.ok) return;
  const need = new Set([...(await r.clone().text()).matchAll(/\/\* (?:latin|arabic) \*\/[^}]*?url\(([^)]+)\)/g)].map(m => m[1]));
  await Promise.all([...need].map(async u => { if (await c.match(u)) return; const f = await fetch(u); if (f.ok) await c.put(u, f); })); await c.put(CSS, r);
};
self.addEventListener('install', e => e.waitUntil(Promise.all([core(), Promise.race([fonts(), new Promise(r => setTimeout(r, 8000))]).catch(() => {})]).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('wbeast-') && n !== V && n !== FONTS).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url); if (r.method !== 'GET') return;
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) { e.respondWith(caches.open(FONTS).then(async c => { const hit = await c.match(r, { ignoreVary: true }); if (hit) return hit; const x = await fetch(r); if (x.ok || x.type === 'opaque') c.put(r, x.clone()); return x; }).catch(() => Response.error())); return; }
  if (u.origin !== location.origin) return;
  const home = r.mode === 'navigate' && /\/(index\.html)?$/.test(u.pathname);
  e.respondWith(caches.open(V).then(c => c.match(home ? './' : r, { ignoreSearch: true, ignoreVary: true })).then(hit => hit || fetch(r)));
});

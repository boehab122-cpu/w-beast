// Written by tools/release.py from tools/sw.template.js. Do not edit sw.js by hand.
// Keeps the whole site on the device, so it opens without a connection. An update downloads only the files that changed,
// checks every one, and takes over only when all of them have arrived. Saved progress is not kept here and is never touched.
const V = "%VERSION%", FONTS = 'wbeast-fonts', CSS = "%FONTS%", LIST = 'files.json', FILES = "%FILES%";
const sha = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 10);
async function core() {
  const c = await caches.open(V), old = [];
  for (const n of await caches.keys()) if (n.startsWith('wbeast-') && n !== FONTS) { const o = await caches.open(n), m = await o.match(LIST); if (m) old.push([o, await m.json()]); }
  await Promise.all(Object.entries(FILES).map(async ([u, h]) => {
    for (const [o, m] of old) if (m[u] === h) { const hit = await o.match(u); if (hit) { if (o !== c) await c.put(u, hit); return; } }
    // ?v= skips any older copy still held between GitHub and the reader; the fingerprint proves it is the right one
    for (let i = 0; ; i++) { const r = await fetch(`${u}?v=${h}${i ? '-' + i : ''}`, { cache: 'reload' }).catch(() => null); if (r && r.ok && await sha(await r.clone().arrayBuffer()) === h) return c.put(u, r); if (i > 1) throw Error('not ready: ' + u); await new Promise(r => setTimeout(r, 1500)); }
  }));
  await c.put(LIST, new Response(JSON.stringify(FILES), { headers: { 'content-type': 'application/json' } }));
}
const fonts = async () => {
  const c = await caches.open(FONTS); if (await c.match(CSS)) return; const r = await fetch(CSS); if (!r.ok) return;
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
  e.respondWith(caches.open(V).then(c => c.match(home ? 'index.html' : r, { ignoreSearch: true, ignoreVary: true })).then(hit => hit || fetch(r)));
});

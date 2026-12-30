// Written by tools/release.py from tools/sw.template.js. Do not edit sw.js by hand.
// Keeps the whole site on the device, so it opens without a connection. An update downloads only the files that changed,
// checks every one, and takes over only when all of them have arrived. Saved progress is not kept here and is never touched.
const V = "wbeast-caa3529fb7", FONTS = 'wbeast-fonts', CSS = "https://fonts.googleapis.com/css2?family=Archivo+Black&family=Erica+One&family=Rancho&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;0,800;1,400&family=Tajawal:wght@500;700&display=swap", LIST = 'files.json', FILES = {
 "index.html": "bd88efb4a0",
 "manifest.webmanifest": "0053da6423",
 "favicon.png": "de6d291012",
 "apple-touch-icon.png": "5ad4119104",
 "icon-192.png": "6de8361e93",
 "icon-512.png": "83c8b6fc88",
 "engine.js": "c366ea9494",
 "womb.js": "3a26da5fcc",
 "props.js": "151e0e5cf0",
 "bodies.js": "6c18af2eb2",
 "extra.js": "031a509ba2",
 "app.js": "21e7365585",
 "install.js": "9c59f563da",
 "questions.json": "c2f33fc7f8",
 "topics.json": "cb37ab7b9e",
 "art-ob.png": "313109d6dc",
 "im.json": "0ca6fc77fa",
 "im_topics.json": "b04f6598b5",
 "im.js": "e2bfb0dcd0",
 "art-im.png": "b2454157df",
 "oo.json": "e3a1ce61e9",
 "oo_topics.json": "6f136244a4",
 "mv.js": "33905e847f",
 "oo.js": "60710bf598",
 "pg.js": "ef0e0bc823",
 "art-oo.png": "66efcf39c2"
};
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

// W Beast: one app for every subject. Each subject has its own questions, its own look and its own saved progress.
// Read EDITING.md before changing ids or saved keys: published ids are permanent.
{
const $ = i => document.getElementById(i), cv = $('c'), stage = $('stage'), R3 = Renderer(cv), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const META = JSON.parse($('meta').textContent), ver = u => META.f?.[u] ? u + '?v=' + META.f[u] : u; // tools/release.py fills this in

/* ---------- subjects ---------- */
const SUBS = {
  ob: { name: 'Obstetrics', tag: 'Final', h1: 'Obstetrics Final', key: 'wq3d', q: 'questions.json', tp: 'topics.json', js: [], order: 'CRDMTIXUPALSQ', fl: ['all', 'b615', 'b62', 'fin', 'star', 'todo'], find: 'PROM, twins, SHOCK', lead: 'اقرا السؤال، جاوب في دماغك، ولو وقفت افتح المجسم.', accent: '#c2452d' },
  im: { name: 'Internal Medicine', tag: 'Final', h1: 'Internal Medicine Final', key: 'wq3d-im', q: 'im.json', tp: 'im_topics.json', js: ['im.js'], order: 'ABNKCRDSUTMIGVW', fl: ['all', 'fin', 'ex', 'todo'], find: 'AF, pneumonia, HOARDS', lead: 'اقرا، جاوب في دماغك، ولو وقفت افتح المجسم.', accent: '#2f3e4a', br: { h: 'Chest', c: 'Cardiology', n: 'Nephrology' }, groups: [['Cases', 'ABNK'], ['Written questions', 'CRDSUTMIGVW']], mix: 1 },
  oo: { name: 'Obstetrics', tag: 'OSCE', h1: 'Obstetrics OSCE', key: 'wq3d-oo', q: 'oo.json', tp: 'oo_topics.json', js: ['im.js', 'mv.js', 'oo.js', 'pg.js'], order: ['Y', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Z', 'QR', 'MD', 'IN', 'US'], fl: ['all', 'old', 'hot', 'todo'], find: 'McRoberts, fundal grip, CTG', lead: 'اقرا السؤال، قول الإجابة بصوتك زي اللجنة، وبعدها اكشف.', accent: '#7a3b8c', br: { mo: 'Models', hi: 'History', ex: 'Examination', pi: 'Picture', ca: 'Case', op: 'Operative' }, strict: 1, groups: [['Start here', ['Y']], ['Assessing the pregnant woman', ['A', 'B', 'C']], ['Early pregnancy', ['D', 'E', 'F']], ['Medical problems', ['G', 'H', 'I', 'J']], ['Late pregnancy', ['K', 'L', 'M', 'N']], ['Normal labour', ['O', 'P', 'Q']], ['Abnormal labour & emergencies', ['R', 'S', 'T', 'U', 'V']], ['Operative obstetrics', ['W', 'X']], ['Before the exam', ['Z', 'QR']], ['Models', ['MD', 'IN', 'US']]] },
};
// If a published id ever has to change, add it here as { old: 'new' }: saved progress moves with it.
const MOVED = { ob: {}, im: {}, oo: {} };
const CASES = 'ABN', isCase = q => !!q.sc, colOf = { h: [.082, .396, .663], c: [.702, .125, .227], n: [.122, .478, .302] };

/* ---------- text ---------- */
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const MIC = '<svg class="mic" viewBox="0 0 12 14" aria-label="من محاضرته"><rect x="4" y="1" width="4" height="7" rx="2"/><path d="M2 6.5a4 4 0 0 0 8 0M6 10.5V13" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>';
const AR = /[«“]?[\u0600-\u06ff][\u0600-\u06ff\s،؟!]*[»”]?/g, bdiA = s => /[A-Za-z]{3}/.test(s) && !isA(s) ? s.replace(AR, '<bdi>$&</bdi>') : s;
const fmt = s => bdiA(esc(s)).replace(/\[\[(\w+)\|(.+?)\]\]/g, '<a class="jl" data-j="$1" role="link" tabindex="0">$2</a>').replace(/\*\*(.+?)\*\*/gs, '<b>$1</b>').replace(/==(.+?)==/gs, '<mark>$1</mark>').replace(/~~(.+?)~~/gs, '<i>$1</i>').replace(/\*\*|==|~~/g, '').replace(/\[\+\]/g, '<span class="bd">+</span>').replace(/\[≠\]/g, '<span class="bd">≠</span>').replace(/\[mic\]/g, `<span class="bd">${MIC}</span>`).replace(/\n\s*/g, '<br>');
const plain = s => s.replace(/\[\[\w+\|(.+?)\]\]/g, '$1').replace(/\*\*|==|~~|\[≠\]|\[mic\]/g, '').replace(/\[\+\]/g, '+').replace(/\s+/g, ' ').trim();
const ar = s => esc(s).replace(/(?:\d+ )?[A-Za-z][A-Za-z0-9₀-₉]*(?:[ -][A-Za-z][A-Za-z0-9₀-₉]*)*/g, '<bdi>$&</bdi>');
// a line of Arabic with English terms inside: each English run keeps its own direction
const LAT = /(?:\d+ ?)?[A-Za-z](?:[A-Za-z0-9₀-₉.’'\/+-]*[A-Za-z0-9₀-₉+])?(?:[ -]+(?:[=·×] ?)?[A-Za-z0-9](?:[A-Za-z0-9₀-₉.’'\/+-]*[A-Za-z0-9₀-₉+])?%?)*/g, isA = s => { const a = (s.match(/[\u0600-\u06ff]/g) || []).length; return a > 0 && a >= (s.match(/[A-Za-z]/g) || []).length; };
const fmtA = s => fmt(s.split(/(\[\[\w+\|)/).map((p, i) => i % 2 ? p : p.replace(LAT, '\ue000$&\ue001')).join('')).replace(/\ue000/g, '<bdi>').replace(/\ue001/g, '</bdi>'), cell = s => isA(s) ? `<span class="ra" dir="rtl">${fmtA(s)}</span>` : fmt(s);
function short(t) { const cut = s => { s = s.replace(/^[\s,;:•→+/.)]+|[\s,;:•→+/(]+$/g, '').trim(); if (s.length <= 34) return s; const k = s.lastIndexOf(' ', 33); return s.slice(0, k > 14 ? k : 33) + '…'; }; const b = [...t.matchAll(/\*\*(.+?)\*\*/gs)].map(m => plain(m[1])).filter(x => x.length > 2 || /\d/.test(x)); if (b.length) { const j = b.join(', '); return cut(j.length <= 34 ? j : b[0]); } return cut(plain(t.replace(/^~~.*?~~\s*→?/, ''))); }
// the name over a model that stands alone: the whole point when it is short enough
const naming = (t, l) => { const p = plain(t).replace(/^[\s•→,;:+]+|[\s,;:→]+$/g, ''); return p && p.length <= 42 ? p : l && !/…$/.test(l) ? l : ''; };
// the OSCE book prints its numbers in bold, so a station there is named by its heading, its model or its first words
const trim = (s, n = 27) => { s = s.trim(); if (s.length > n) { const k = s.lastIndexOf(' ', n); s = s.slice(0, k > 9 ? k : n); } let o; do { o = s; s = s.replace(/[\s,;:•→+/(–≥≤≈“-]+$|\s+(?:and|or|of|the|a|an|to|in|on|with|for|by|from|at|is|if|as|its|her|then|after|before|between)$/i, ''); } while (o !== s); return s; };
const naming2 = (x, k) => { const t = plain(x.t[Math.min(k, x.t.length - 1)]), l = (x.l?.[k] || []).filter(Boolean), m = /^([^:]{3,34}):\s/.exec(t); const f = t.split(/\s*[(·;→]|\s[–-]\s|,\s/)[0]; return trim(t.length <= 29 ? t : m ? m[1].replace(/\s*\(.*$/, '') : f.length > 3 && f.length < 30 ? f : l.length === 1 ? l[0] : f, 29); };
const many = (n, one, two, few, lot) => n === 1 ? one : n === 2 ? two : `<b>${n}</b> ${n <= 10 ? few : lot}`;

/* ---------- saved progress: one box per subject, on this device ----------
   k: id -> 1 known, 2 repeat, 3 seen · g: id -> flag · t, u: when each changed · nothing here is ever deleted by an update */
const MAPS = ['k', 'g', 't', 'u'], blank = () => ({ k: {}, g: {}, t: {}, u: {}, last: null, lt: 0, f: 'all', from: '' });
const get = k => { try { return localStorage.getItem(k); } catch { return null; } }, put = (k, v) => { try { localStorage.setItem(k, v); return true; } catch { return false; } };
const parse = s => { try { const d = JSON.parse(s); return d && typeof d === 'object' ? d : null; } catch { return null; } };
function readSave(s) {
  const key = SUBS[s].key, raw = get(key); let d = parse(raw);
  if (raw && !d) { put(key + '.bad', raw); d = parse(get(key + '.bak')); }
  const o = { ...blank(), ...(d || {}) }; for (const m of MAPS) if (!o[m] || typeof o[m] !== 'object') o[m] = {};
  if (d && o.v !== META.v) { // first time this version sees the box: keep a copy, then apply any renamed ids
    if (raw) put(key + '.bak', raw);
    for (const [a, b] of Object.entries(MOVED[s] || {})) { for (const m of MAPS) if (a in o[m]) { if (!(b in o[m])) o[m][b] = o[m][a]; delete o[m][a]; } if (o.last === a) o.last = b; }
    o.v = META.v; put(key, JSON.stringify(o));
  }
  return o;
}
let sub = null, save = blank();
const keep = () => { if (sub) { save.v = META.v; put(SUBS[sub].key, JSON.stringify(save)); } };
function mergeInto(sv, d) { const go2 = (v, t) => { const A = sv[v], T = sv[t], B = d[v] || {}, S = d[t] || {}; for (const id of new Set([...Object.keys(B), ...Object.keys(S)])) { const a = T[id] || (id in A ? 1 : 0), b = S[id] || (id in B ? 1 : 0); if (b > a) { if (id in B) A[id] = B[id]; else delete A[id]; T[id] = b; } } }; go2('k', 't'); go2('g', 'u'); if ((d.lt || 0) > (sv.lt || 0)) { sv.last = d.last; sv.lt = d.lt; } }
const merge = d => { mergeInto(save, d); };
const setK = (id, v) => { save.k[id] = v; save.t[id] = Date.now(); keep(); }, setG = (id, v) => { save.g[id] = v ? 1 : 0; save.u[id] = Date.now(); keep(); };
addEventListener('storage', e => { const s = Object.keys(SUBS).find(s => SUBS[s].key === e.key), d = s && parse(e.newValue); if (!d) return; if (s === sub) { merge(d); refresh(); } else if (mode === 'land') land(); });

/* moving progress to another device: one short code for all subjects, made of letters and digits only */
const packIds = L => { const by = {}; for (const id of L) { const m = /^([A-Z]+)(\d+)$/.exec(id); if (m) (by[m[1]] ||= []).push(+m[2]); } return Object.keys(by).sort().map(c => { const n = [...new Set(by[c])].sort((a, b) => a - b), o = []; for (let i = 0; i < n.length; i++) { let j = i; while (n[j + 1] === n[j] + 1) j++; o.push(j > i + 1 ? n[i] + 'to' + n[j] : j > i ? n[i] + 'n' + n[j] : '' + n[i]); i = j; } return c + o.join('n'); }).join(''); };
const unpackIds = s => [...s.matchAll(/([A-Z]+)([0-9nto]+)/g)].flatMap(m => m[2].split('n').filter(Boolean).flatMap(r => { const [a, b] = r.split('to').map(Number); if (!(a > 0) || b - a > 2000) return []; return Array.from({ length: (b || a) - a + 1 }, (_, i) => m[1] + (a + i)); }));
function code() { const o = ['WB1']; for (const s in SUBS) { const d = s === sub ? save : readSave(s); for (const v of [1, 2, 3]) { const p = packIds(Object.keys(d.k).filter(id => d.k[id] === v)); if (p) o.push(s + v + p); } const f = packIds(Object.keys(d.g).filter(id => d.g[id] === 1)); if (f) o.push(s + 'f' + f); if (d.last) o.push(s + 'z' + d.last); } o.push('t' + Date.now().toString(36)); return o.join('-'); }
function readCode(c) {
  c = c.replace(/\s+/g, ''); const p = c.split('-'), now1 = Date.now(), good = t => t > 1.6e12 && t < now1 + 864e5, D = {}, box = s => D[s] ||= { k: {}, g: {}, t: {}, u: {}, last: null, lt: 0 }; let n = 0, ts;
  const known = (s, id, v) => { const d = s === sub ? save : readSave(s); return d.k[id] === 1 && v > 1; }; // a question already known here stays known
  const addK = (s, id, v) => { if (!known(s, id, v)) { const b = box(s); b.k[id] = v; b.t[id] = ts; n++; } }, addG = (s, id) => { const b = box(s); b.g[id] = 1; b.u[id] = ts; n++; };
  if (p[0] === 'OBS1') { if (p.length !== 5 || !good(ts = parseInt(p[4], 36))) return -1; const ok1 = id => /^[A-Z]\d+$/.test(id); p[1].split('_').forEach((L, i) => L.split('.').forEach(id => ok1(id) && addK('ob', id, i + 1))); p[2].split('.').forEach(id => ok1(id) && addG('ob', id)); if (ok1(p[3])) box('ob').last = p[3]; }
  else if (p[0] === 'WB1') { const e = p[p.length - 1]; if (e[0] !== 't' || !good(ts = parseInt(e.slice(1), 36))) return -1; for (const x of p.slice(1, -1)) { const s = x.slice(0, 2), a = x[2], r = x.slice(3); if (!SUBS[s]) continue; if (a === 'z') box(s).last = r; else unpackIds(r).forEach(id => a === 'f' ? addG(s, id) : addK(s, id, +a)); } }
  else return -1;
  for (const s in D) { const sv = s === sub ? save : readSave(s), d = D[s]; if (!sv.last && d.last) d.lt = ts; mergeInto(sv, d); if (s === sub) keep(); else put(SUBS[s].key, JSON.stringify({ ...sv, v: META.v })); }
  return n;
}

/* ---------- turning a scene word into models ---------- */
const PG = new Map(), WG = new Map(), prop = (k, fn) => { if (!PG.has(k)) PG.set(k, geo(fn)); return PG.get(k); };
const plate3 = (c, d) => b => b.lathe([[0, -.16], [1.12, -.16], [1.16, -.1], [1.16, -.05], [1.08, 0], [0, 0]], [c, c, c, d, hex('#eef6f4')], 40);
const base = plate3(C.teal, C.teal2), qm = b => b.text('?', [0, .12, 0], .8, hex('#7fb0bd'), .13);
const ground = () => cur?.br && colOf[cur.br] ? prop('base' + cur.br, plate3(colOf[cur.br], colOf[cur.br].map(v => v * .6 + .4))) : sub === 'im' ? prop('baseim', plate3(hex('#2f3e4a'), hex('#5b6d7a'))) : sub === 'oo' ? prop('baseoo', plate3(hex('#7a3b8c'), hex('#d9608c'))) : prop('base', base);
const mt = (x, y, z, s, ry = 0) => { const c = Math.cos(ry) * s, n = Math.sin(ry) * s; return [c, 0, -n, 0, 0, s, 0, 0, n, 0, c, 0, x, y, z, 1]; }, spin = a => { const c = Math.cos(a), n = Math.sin(a); return [c, n, 0, 0, -n, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]; }, wideM = (x, y, z, sx, s) => [sx, 0, 0, 0, 0, s, 0, 0, 0, 0, s, 0, x, y, z, 1];
const mulm = (A, B) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let q = 0; for (let k = 0; k < 4; k++) q += A[k * 4 + j] * B[i * 4 + k]; o[i * 4 + j] = q; } return o; };
function visual(tok) { const h = tok.indexOf('#'), txt = h >= 0 ? tok.slice(h + 1).replace(/_/g, ' ') : '', [a, ...ac] = (h >= 0 ? tok.slice(0, h) : tok).split('+').filter(Boolean), v = { txt, ac, a, kind: 'T' }; if (!a) return v; const m = /^([A-Z])\.([A-Za-z0-9]+)(?:\.(\w+))?$/.exec(a); if (m && a !== 'P.count') Object.assign(v, { kind: m[1], n: m[2], fx: m[3] }); else v.kind = 'P'; return v; }
function wombGeo(n, u) { if (u >= 1) { if (!WG.has(n)) { const { b, t } = wombAt(n, 1); WG.set(n, [{ b, dirty: true, gen: 0, n: 0 }, { b: t, dirty: true, gen: 0, n: 0 }]); } return WG.get(n); } const L = liveW[n] ||= [{ dirty: true, gen: 0, n: 0, live: 1 }, { dirty: true, gen: 0, n: 0, live: 1 }], { b, t } = wombAt(n, u); L[0].b = b; L[1].b = t; L[0].dirty = L[1].dirty = true; return L; }
let liveW = {};
// a moving scene of mv.js: drawn again for every frame while it moves, kept once it rests
const rest = {}, turned = v => { const a = ((MV[v.n].cam.az + (view ? view.az + orb.az : 0)) % 360 + 540) % 360 - 180; return Math.abs(a) < 30 ? 0 : a < 0 ? -1 : 1; }, big3 = v => MV[v.n].kind === 'belly' ? .27 : .33;
function moveGeo(v, u) { const side = turned(v), k = 'Y' + v.n + side; if (u >= 1 && WG.has(k)) { rest[v.n] = WG.get(k).R; return WG.get(k); } const { R, L } = MV.make(v.n, u, side, u < 1); rest[v.n] = R; if (u >= 1) { const g = L.filter(x => x.b.ni).map(({ b, ...o }) => ({ b, dirty: true, gen: 0, n: 0, o })); g.R = R; WG.set(k, g); return g; } const G = liveW['Y' + v.n] ||= []; L.forEach(({ b, ...o }, i) => { const g = G[i] ||= { gen: 0, n: 0, live: 1 }; g.b = b; g.dirty = true; g.o = o; }); G.length = L.length; return G; }
const moveMat = v => { const c = MV[v.n].cam, s = big3(v), a = -c.az * D, m = mt(0, 0, 0, s, a); return mulm(m, mt(-(c.x || 0), -c.y, -c.z, 1)); };
const low = n => /headout|breechout|crownhead/.test(WS[n] || '');
// a living heart beats, a lung breathes, a shaking hand shakes
const RATE = { fast: 9, svt: 11, vt: 12, vf: 24, af: 10, shock: 9, slow: 2, sick: 2, avb: 2.4, arrest: 0, angio: 0, bicus: 0 };
function life(v, time) {
  const t = time / 1000;
  if (v.kind === 'H') { const r = RATE[v.n] ?? 5; if (!r) return [1, 0]; const p = v.n === 'af' ? Math.sin(t * r) * Math.sin(t * r * .37 + 1) : v.n === 'vf' ? Math.sin(t * r) * .5 : Math.max(0, Math.sin(t * r)) ** 3 * 1.4 - .3; return [1 + .035 * p, 0]; }
  if (v.kind === 'A') return [1 + .022 * Math.sin(t * (/asthma|edema|ards|pneu/.test(v.n) ? 5 : 2.6)), 0];
  if (v.kind === 'F' && /flap|fit|tremor|tetany|trous|nod|cold|fever/.test(v.n)) return [1, .05 * Math.sin(t * 17)];
  return [1, 0];
}
function parts(v, u, time) { // instances in a 2-unit wide, 2.2 tall space standing on y=0
  const o = [], put3 = (g, x, y, z, s, t, al = 1, ol) => o.push({ g, l: mt(x, y, z, s), t, al, ol }), g2 = smooth(.35, .8, u);
  let ax = .74, ay = 1.35;
  if (v.kind === 'Y' && MV[v.n]) { const l = mulm(mt(0, 1.05, 0, 1), moveMat(v)); moveGeo(v, u).forEach(g => o.push({ g, l, al: g.o.al ?? 1, ol: g.o.ol, pre: g.o.pre, top: g.o.top })); }
  else if (v.kind === 'P') put3(prop(v.a, b => (PR[v.a] || PR.q)(b)), 0, .1, 0, 1.2);
  else if (v.kind === 'T') { const n = v.txt.length || 1, h = Math.min(.95, 1.75 / (n * .78)); put3(prop('#' + v.txt, b => b.text(v.txt, [0, 0, 0], h, C.red, .13)), 0, .75 - h / 2 + .25, 0, 1); }
  else if (v.kind === 'W') { const [q, t] = wombGeo(v.n, u), lo = low(v.n), W = wstate(v.n).P, sm = W.tub && (W.S || 1) < .62, s = lo ? .44 : sm ? .76 : .56, y = lo ? 1.5 : sm ? 1.68 : 1.3; put3(q, 0, y, 0, s); put3(t, 0, y, 0, s, null, .3); ax = .9; ay = 1.75; }
  else if (v.kind === 'B' || v.kind === 'N') { const B = v.kind === 'B', S = B ? MOM : NEW, d = S[v.n] || S.skin, s = B ? .86 : 1.02, y0 = B ? .02 : .1, big = v.fx === 'big' ? 1.85 : v.fx === 'small' ? .62 : v.fx === 'up' ? 1.2 : 1.32, tint = TINT[v.fx], pul = 1 + .07 * Math.sin(time * .006), al = v.n === 'skin' ? .8 : .26;
    put3(prop(v.kind + 'org', B ? momorg : neworg), 0, y0, 0, s, null, 1, .8); if (v.n !== 'skin') { const k = s * big * mix(.6, 1, g2) * pul, p = d[0]; put3(prop(v.kind + v.n, d[1]), p[0] * s, y0 + p[1] * s, (p[2] + .26) * s, k, tint ? [...tint, .68 * g2] : null); } put3(prop(v.kind + 'skin', B ? momskin : newskin), 0, y0, 0, s, v.n === 'skin' && tint ? [...tint, .75 * g2] : null, al); ax = .62; ay = y0 + (v.n === 'skin' ? 1.5 : d[0][1] * s) - .05; }
  else { const S = SETS[v.kind], [k, r] = life(v, time); put3(prop(v.kind + v.n, b => (S?.[v.n] || PR.q)(b)), 0, 1.08, 0, .92 * k); if (r) o[o.length - 1].l = mulm(mt(0, 1.08, 0, .92), spin(r)); ax = .9; ay = 1.7; }
  v.ac.forEach((k, i) => { const A = visual(k), s = .52 * smooth(.45, .75, u) + .001, w = time / 1000; if (A.kind === 'P') { const X = ax + (v.kind === 'B' || v.kind === 'N' ? .12 : 0), Y = Math.max(.05, ay - .35 - i * .75) + (k === 'up' ? .06 : k === 'down' ? -.06 : 0) * Math.sin(w * 4), S = s * (k === 'bolt' || k === 'warn' ? 1 + .1 * Math.sin(w * 9) : 1); put3(prop(k, b => (PR[k] || PR.q)(b)), X, Y, .55, S); if (k === 'loop') { const c = .7 * S; o[o.length - 1].l = mulm(mulm(mt(X, Y + c, .55, 1), spin(-w * 1.6)), mt(0, -c, 0, S)); } } else parts(A, 1, time).forEach(q => { q.l = mulm(mt(ax, .1, .5, .5), q.l); o.push(q); }); });
  if (v.txt && v.kind !== 'T') { const n = v.txt.length, h = Math.min(.36, 1.9 / (n * .82)); put3(prop('t' + v.txt, b => b.text(v.txt, [0, 0, 0], h, C.red, .13)), 0, v.kind === 'Y' ? .12 : .04, v.kind === 'Y' ? .35 : .98, smooth(.4, .7, u) + .001); }
  return o; }

/* ---------- question scene ---------- */
let rev = new Set(), vis = new Set(), tbl = false, flat = false, fig = null; // flat: a question without models, only its words · fig: its chart (pg.js)
let Q = [], BY = {}, cur = null, st = [], step = -1, items = [], t0 = 0, hint = false, blind = false, mode = 'land', until = 0;
const toks = v => v.split(/[~&](?=[A-Za-z#])/).map(visual);
function buildScene(q) {
  items = []; st = []; q.it.forEach((x, i) => {
    if (x.h) { items.push({ h: x.h }); return; } const it = { x, i, s: [] }; items.push(it);
    if (!x.v) { if (flat) { it.s.push(st.length); st.push({ it, k: 0, L: [], lab: '', big: '', W: 0 }); } else it.at = st.length; return; }
    x.v.forEach((v, k) => { const L = toks(v), row = x.r, own = !row && x.v.length > 1 && x.t.length === 1 && (L[0].kind === 'Y' && L.length === 1 && !x.l?.[k]?.[0] ? (MV[L[0].n].lab.find(l => l[4]) || MV[L[0].n].lab[0])[1] : (x.l?.[k] || []).filter(Boolean).join(', ')), nm = row && (/^\*\*([A-Z])\*\*/.exec(row[0]) || [])[1]; it.s.push(st.length); st.push({ it, k, L, ls: x.l?.[k], b: !k && (x.b && x.b.length < 3 ? x.b : row && q.mn && nm ? nm : ''), lab: x.sq || (row ? (plain(row[0]).length > 1 ? plain(row[0]) : plain(row[1])) : own ? sub === 'oo' ? trim(own) : short(own) : sub === 'oo' ? naming2(x, k) : short(x.t[Math.min(k, x.t.length - 1)]) || short(x.t.join(' '))), big: own && L.length === 1 ? own : x.l && !x.sq && !row && L.length === 1 ? naming(x.t[Math.min(k, x.t.length - 1)], x.l[k]?.[0]) : '', W: L.filter(a => a.kind === 'W').length }); });
  });
  if (sub === 'oo') q.it.forEach((x, i) => { // a wide table shares its width by the longest word of each column
    if (!x.h || x.h.length < 4 || x.h.w) return; const R = [x.h]; for (let j = i + 1; q.it[j]?.r; j++) R.push(q.it[j].r); x.h.w = x.h.map((_, k) => `minmax(0,${Math.max(6, ...R.flatMap(r => plain(r[k] || '').split(/[\s/–-]+/)).map(w => w.length + (w.length > 8 ? 1.5 : 0))) + (k ? 0 : 1)}fr)`).join(' '); });
  if (sub === 'oo') st.forEach(s => { const a = q.see && s.L.length === 1 && s.ls?.[0]; s.ov = trim(a || s.lab, a ? 32 : st.length > 12 ? 19 : st.length > 6 ? 26 : 32); });
  items.forEach(o => { if (o.at != null) o.s = [Math.min(o.at, st.length - 1)]; }); // a line without a model comes with its neighbour
  scene = q.sc ? { L: toks(q.sc), ls: q.sl, lab: '' } : null; if (!flat) layout();
}
let cols = 3, hero = null, scene = null, pan = 0, panMax = 0, maxR = 4;
const aspect = () => stage.clientWidth / Math.max(1, stage.clientHeight), hasHero = () => !!(cur?.mn || scene);
function layout() { const n = st.length + (hasHero() ? 1 : 0), as = aspect(); const mc = as < 1.15 ? 4 : as < 1.8 ? 5 : 6; maxR = as < 1.15 ? 4 : 3; let bs = 0; for (let c = 1; c <= Math.min(n, mc); c++) { const r = Math.min(maxR, Math.ceil(n / c)), k = Math.min(as / (c * 2.55), 1 / (r * 2.45 + .5)) * (n % c === 1 && n > c ? .9 : 1) * (Math.ceil(n / c) > maxR ? .3 : 1); if (k > bs + 1e-6) { bs = k; cols = c; } } if (n > mc * maxR) cols = mc; cols = Math.max(1, cols); const rows = Math.ceil(n / cols), pos = i => { const r = Math.floor(i / cols), inr = r === rows - 1 ? n - r * cols : cols; return [((i % cols) - (inr - 1) / 2) * 2.55, (rows - 1 - r) * 2.1, -(rows - 1 - r) * 1.9]; }; let k = 0; hero = hasHero() ? pos(k++) : null; st.forEach(s => s.p = pos(k++)); if (scene) scene.p = hero; const vr = Math.min(rows, maxR), top = rows - vr; pan = 0; panMax = top; box = { w: cols * 2.55 + .35, h: (vr - 1) * (2.1 * .945 + 1.9 * .326) + 3.3, cy: (vr - 1) * 2.1 / 2 + .8 + top * 2.1, cz: -(vr - 1) * .95 - top * 1.9 }; }
let box = { w: 4, h: 3, cy: 1, cz: 0 };
/* several models on one plate: where each stands (seen from afar, or alone in front of the reader) */
function slot(v, k, n, foc) {
  const thin = /[GVKL]/.test(v.kind);
  if (n === 1) return [0, 0, 0, 1];
  if (!foc) { const c = n <= 3 ? n : Math.ceil(n / 2), r = n <= 3 ? 0 : Math.floor(k / c), inr = n <= 3 ? n : r ? n - c : c; return [((n <= 3 ? k : k % c) - (inr - 1) / 2) * (n === 2 ? 1.18 : n === 3 ? .86 : 2.3 / c), n > 3 && !r ? 1.12 : 0, n > 3 && !r ? -.35 : 0, n === 2 ? (thin ? .53 : .62) : n === 3 ? .5 : n <= 6 ? .47 : .38]; }
  const g = rowsOf(n), r = g.length > 1 && k >= g[0] ? 1 : 0, i = r ? k - g[0] : k, m = g[r];
  return [(i - (m - 1) / 2) * gapOf(n), g.length > 1 && !r ? 1.78 : 0, g.length > 1 && !r ? -.3 : 0, thin ? .5 : .56];
}
const gapOf = n => n === 4 && rowsOf(4).length < 2 ? 1.13 : 1.24, rowsOf = n => n <= 3 || (n === 4 && aspect() > 1.18) || (n === 5 && aspect() > 1.7) ? [n] : [Math.ceil(n / 2), Math.floor(n / 2)];
const single = () => step >= 0 && step < st.length ? st[step] : step < 0 && scene ? scene : null;
function focus() {
  const as = aspect(), s = single(); if (mode === 'home') return { x: 0, y: 1.02, z: 0, sp: as < 1.1 ? 2.9 : 2.7, az: -6, el: sub === 'oo' ? 38 : 6, h: 1 };
  if (s) { const v = s.L[0], n = s.L.length;
    if (v.kind === 'Y' && n === 1 && MV[v.n]) { const c = MV[v.n].cam; return { x: s.p[0], y: s.p[1] + 1.05, z: s.p[2], sp: Math.max(c.span / as, c.span * .8) * big3(v), az: 0, el: c.el, h: 1 }; }
    if (n === 1 && (v.kind === 'B' || v.kind === 'N') && v.n !== 'skin') { const B = v.kind === 'B', d = (B ? MOM : NEW)[v.n], y = d ? d[0][1] * (B ? .86 : 1.02) : 1; return { x: s.p[0] + .12, y: s.p[1] + mix(1.05, y, .6), z: s.p[2], sp: 2.35, az: -14, el: 4, h: 1 }; }
    if (n > 1 && s.ls) { const g = rowsOf(n), sp = Math.max(g.length > 1 ? 4.3 + (s.lab ? .5 : 0) : s.lab ? 2.9 : 2.45, (Math.max(...g) * gapOf(n) + .3) / as); return { x: s.p[0], y: s.p[1] + (g.length > 1 ? 1.3 + (s.lab ? .22 : 0) : .36 + (s.lab ? .075 : 0) * sp), z: s.p[2], sp, az: 0, el: 6, h: 1 }; }
    return { x: s.p[0], y: s.p[1] + (v.txt && v.kind !== 'T' ? 1.06 : 1.13), z: s.p[2], sp: v.txt && v.kind !== 'T' ? 3.14 : 3, az: -13, el: 7, h: 1 }; }
  return { x: 0, y: box.cy - pan * 2.1, z: box.cz + pan * 1.9, sp: Math.max(box.h, box.w / as), az: 0, el: 19, h: 1 };
}

/* ---------- drawing ---------- */
let view = null, user = false, zoom = 1, raf = 0, last = 0, VP = null, orb = { az: 0, el: 0 };
const isTool = s => s.L.length === 1 && s.L[0].kind === 'Y' && MV[s.L[0].n]?.kind === 'tool'; // an instrument alone in front of the reader: its name on top, its parts with lines
const now = () => performance.now(), moves = s => s.L.length === 1 && s.L[0].kind === 'Y' && MV[s.L[0].n], DUR = s => moves(s) ? moves(s).ms : s.W && s.W < 3 ? 2700 : 1300;
const HOME3 = { ob: () => [['W.norm', 0, 0, 0, 1, 0], ['clock', -1.55, .1, -.5, .62, .3], ['drop', -1.05, .0, .35, .42, 0], ['doctor', 1.5, 0, -.35, .8, -.25], ['scalpel', 1.02, .0, .45, .42, 0]], im: () => [['A.norm', -1.38, .12, -.35, .8, .16], ['H.norm', 0, .02, .25, .98, 0], ['R.norm', 1.38, .12, -.35, .8, -.16]], oo: () => [['Y.leo2', .02, -.12, .1, 1.2, 0], ['stopwatch', -1.5, .62, -1.3, .66, .25], ['doctor', 1.38, .28, -1.5, .98, -.25]] };
function draw() { const w = stage.clientWidth, h = stage.clientHeight, dpr = Math.min(devicePixelRatio || 1, 2); if (!w || !h || !R3 || !view) return; if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
  const az = (view.az + orb.az) * D, el = clamp(view.el + orb.el, -30, 80) * D, f = 1 / Math.tan(13 * D), as = w / h, S1 = single(), dist = view.sp / 2 * f * zoom + (S1 ? 0 : .6), tg = [view.x, view.y, view.z], d = [Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)], eye = add(tg, mul(d, dist)), x = norm(cross([0, 1, 0], d)), y = cross(d, x), nr = Math.max(.5, dist - 16), fr = dist + 26;
  const V = [x[0], y[0], d[0], 0, x[1], y[1], d[1], 0, x[2], y[2], d[2], 0, -dot(x, eye), -dot(y, eye), -dot(d, eye), 1], P = [f / as, 0, 0, 0, 0, f, 0, 0, 0, 0, (fr + nr) / (nr - fr), -1, 0, 0, 2 * fr * nr / (nr - fr), 0]; VP = mulm(P, V);
  const L = [], T = now(), add2 = (o, M) => L.push({ g: o.g, m: mulm(M, o.l), t: o.t, al: o.al, ol: o.ol, pre: o.pre, top: o.top });
  if (mode === 'home') { for (const [k, X, Y, Z, s, r] of HOME3[sub]()) { const v = visual(k); if (v.kind === 'P') L.push({ g: prop(k, PR[k]), m: new Float32Array(mt(X, Y, Z, s, r)), al: 1 }); else parts(v, 1, T).forEach(o => add2(o, mt(X, Y, Z, s, r))); } }
  else if (cur) { const B = ground(), foc = !!S1, cz = foc ? S1.p[2] : 99, alone = foc && (S1.L.length > 2 && S1.ls || !!moves(S1));
    const group = (s, M, u, pop, an) => { const n = s.L.length, f1 = s === S1 && !!s.ls; s.L.forEach((v, k) => { const [X, Y, Z, sc] = slot(v, k, n, f1); parts(v, v.kind === 'W' ? an : v.kind === 'Y' && n > 1 ? 1 : u, T).forEach(o => add2(o, mulm(M, mt(X, Y, Z, sc * Math.max(.001, pop))))); }); };
    const plateAt = (s, p) => { const n = s === S1 && s.ls ? Math.max(...rowsOf(s.L.length)) : 1; L.push({ g: B, m: new Float32Array(n > 1 ? wideM(...p, Math.max(1, (n * gapOf(s.L.length) + .3) / 2.3), 1) : mt(...p, 1)), al: 1 }); };
    if (scene) { if (!alone || S1 === scene) if (!(foc && Math.abs(hero[2] - cz) > .1)) { plateAt(scene, hero); group(scene, mt(...hero, 1), 1, S1 === scene && !calm ? clamp((T - t0) / 420) || .001 : 1, 1); } }
    else if (hero && !alone && !(foc && Math.abs(hero[2] - cz) > .1)) { L.push({ g: B, m: new Float32Array(mt(...hero, 1)), al: 1 }); if (hint || step >= 0) { L.push({ g: prop('H' + cur.mn, HERO[cur.mn] || PR.q), m: new Float32Array(mt(hero[0], hero[1] + .42, hero[2] - .1, 1.12)), al: 1 }); const nm = cur.mn.startsWith('Every') ? 'EDFIERE' : cur.mn.replace(/[’“”]/g, '').replace('³', '3').replace('[', '(').replace(']', ')'), hh = Math.min(.46, 1.8 / (nm.length * .85)); L.push({ g: prop('N' + nm, b => b.text(nm, [0, 0, 0], hh, C.red, .14)), m: new Float32Array(mt(hero[0], hero[1] + .05, hero[2] + .92, 1)), al: 1 }); } else L.push({ g: prop('qm', qm), m: new Float32Array(mt(hero[0], hero[1], hero[2], 1.3)), al: 1 }); }
    if (!(scene && S1 === scene)) st.forEach((s, i) => { if (foc && (Math.abs(s.p[2] - cz) > .1 || (alone && s !== S1))) return; const M = mt(...s.p, 1); if (!(s === S1 && moves(s))) plateAt(s, s.p); const see = i < (cur.see || 0), lt = s.b && (hint || see || i <= step); if (lt && !(s === S1 && isTool(s))) L.push({ g: prop('L' + s.b, b => b.text(s.b, [0, 0, 0], .62, C.red, .14)), m: new Float32Array(mulm(M, mt(-.86 - (s === S1 && s.ls ? Math.max(0, (Math.max(...rowsOf(s.L.length)) * gapOf(s.L.length) + .3) / 2 - 1.15) : 0), .03, .78, 1))), al: 1 });
      if (i > step) { if (see) group(s, M, 1, 1, 1); else if (!lt) L.push({ g: prop('qm', qm), m: new Float32Array(M), al: 1 }); return; } const act = i === step, u = act ? clamp((T - t0) / DUR(s)) : 1, pop = act && !moves(s) ? (u >= 1 ? 1 : (() => { const q = clamp((T - t0) / 480); return q >= 1 ? 1 : 1 + 2.2 * (q - 1) ** 3 + 1.2 * (q - 1) ** 2; })()) : 1; group(s, M, u, pop, act && s.W && s.W < 3 ? u : 1); }); }
  R3.draw(VP, eye, norm(add(add(mul(d, .7), mul(y, .75)), mul(x, -.4))), L, [.17, .13, .22]); tags(w, h); }
const pr = p => { const q = [0, 1, 3].map(i => VP[i] * p[0] + VP[4 + i] * p[1] + VP[8 + i] * p[2] + VP[12 + i]); return [(q[0] / q[2] * .5 + .5) * stage.clientWidth, (.5 - q[1] / q[2] * .5) * stage.clientHeight, q[2]]; };
function pins(w, h, S1, top) { const P = $('pins'), W = $('wires'), v = S1 && moves(S1) && !blind ? S1.L[0] : null, R = v && rest[v.n]; P.hidden = W.style.display = !R ? (P.innerHTML = '', W.innerHTML = '', P.n = null, 'none') : ''; if (!R) return; P.hidden = false; const S = MV[v.n], lab = S.lab || [], u = S1.it.s[0] + S1.k === step || st[step] === S1 ? clamp((now() - t0) / S.ms) : 1; if (P.n !== v.n + step) { P.n = v.n + step; P.innerHTML = lab.map(l => `<div class="pin ${l[4] || ''}">${esc(l[1])}</div>`).join(''); }
  const M = mulm(mulm(mt(...S1.p, 1), mt(0, 1.05, 0, 1)), moveMat(v)), k = clamp(Math.min(w / 480, h / 380), .6, 1.5), sd = turned(v) > 0 ? -1 : 1, used = top ? [top] : []; let ln = '';
  lab.forEach((l, i) => { const e = P.children[i], a = R.A[l[0]]; if (!a || u < (l[5] || 0) - .001) { e.style.visibility = 'hidden'; return; } e.style.visibility = ''; const p = pr([0, 1, 2].map(j => M[j] * a[0] + M[4 + j] * a[1] + M[8 + j] * a[2] + M[12 + j])), X2 = e.offsetWidth / 2 + 4, Y2 = e.offsetHeight / 2 + 3; let X = clamp(p[0] + l[2] * k * sd, X2, w - X2), Y = clamp(p[1] + l[3] * k, Y2, h - Y2); const dn = l[3] < 0 ? 1 : -1; for (let n = 0; n < 5; n++) for (const q of used) if (X + X2 > q[0] && X - X2 < q[2] && Y + Y2 > q[1] && Y - Y2 < q[3]) Y = clamp(dn > 0 ? q[3] + Y2 : q[1] - Y2, Y2, h - Y2); used.push([X - X2, Y - Y2, X + X2, Y + Y2]); e.style.transform = `translate(${X - X2 + 4}px,${Y - Y2 + 3}px)`; ln += `<line x1="${p[0]}" y1="${p[1]}" x2="${X}" y2="${Y}"/><circle cx="${p[0]}" cy="${p[1]}" r="3.5"/>`; }); W.innerHTML = ln; }
let minis = null; // which station the small labels belong to
function tags(w, h) {
  const T = $('tags').children, S1 = single(), foc = !!S1, off = mode === 'home' || !cur || !st.length; let top = null;
  st.forEach((s, i) => { const e = T[i]; if (!e) return; const multi = foc && (moves(s) || s.ls && s.L.length > 1), on = !off && !blind && (foc ? s === S1 && (isTool(s) && s.ls?.[0] ? true : !(multi && !s.it.x.r && !s.it.x.sq) && !(moves(s) && s.lab.length > 34)) : step >= st.length); e.style.display = on ? '' : 'none'; if (!on) return; const nm = foc ? isTool(s) && s.ls?.[0] || s.big || s.lab : s.ov || s.lab; if (e.textContent !== nm) e.textContent = nm; const a = pr(add(s.p, foc ? [0, 0, 1.1] : [0, -.1, 1.15])); if (!foc && (a[1] < 30 || a[1] > h + 4)) { e.style.display = 'none'; return; } const b = pr(add(s.p, [2.4, 0, 1.1])), W = foc ? Math.min(w - 20, 330) : Math.max(58, Math.abs(b[0] - a[0]) * .98); e.style.maxWidth = W + 'px'; e.className = 'tag' + (foc ? ' big' : ''); const ew = e.offsetWidth, eh = e.offsetHeight, X = foc ? (w - ew) / 2 : clamp(a[0] - ew / 2, 4, w - ew - 4), Y = foc ? 10 : Math.min(a[1], h - eh - 2); e.style.transform = `translate(${X}px,${Y}px)`; if (foc) top = [X - 3, 4, X + ew + 3, Y + eh + 3]; });
  pins(w, h, off ? null : S1, top);
  const M = $('minis'), on = foc && !off && !blind && S1.ls && S1.L.length > 1; M.hidden = !on; if (!on) { minis = null; return; }
  if (minis !== S1) { minis = S1; M.innerHTML = S1.ls.map(l => { const [a, b] = l.includes('¦') ? l.split('¦') : ['', l]; return `<div class="mini" data-w="${Math.max(...(a + ' ' + b).split(/[\s/]+/).map(x => x.length))}">${a ? `<small>${esc(a)}</small>` : ''}${esc(b)}</div>`; }).join(''); }
  const n = S1.L.length; [...M.children].forEach((e, k) => { const [X, Y] = slot(S1.L[k], k, n, true), a = pr(add(S1.p, [X, Y - .04, .62])), b = pr(add(S1.p, [X + gapOf(n) - .04, Y - .04, .62])); const W = Math.abs(b[0] - a[0]), big = parseFloat(getComputedStyle(M).fontSize) || 13, need = (e.dataset.w || 1) * big * .56 + 16; e.style.maxWidth = W + 'px'; e.style.fontSize = need > W ? Math.max(9.5, big * W / need) + 'px' : ''; const ew = e.offsetWidth, eh = e.offsetHeight; e.style.transform = `translate(${clamp(a[0] - ew / 2, 2, w - ew - 2)}px,${Math.min(a[1], h - eh - 3)}px)`; });
}
function tick(T) { raf = 0; if (flat) return; const dt = Math.min(60, T - last || 16); last = T; const g = focus(); let more = false; if (!view) view = { ...g }; const q = calm ? 1 : 1 - Math.exp(-dt / 210); for (const k in g) { const e = g[k] - view[k]; if (Math.abs(e) > .003) { view[k] += e * q; more = true; } else view[k] = g[k]; } if (!user) for (const k in orb) { if (Math.abs(orb[k]) > .05) { orb[k] *= 1 - q; more = true; } else orb[k] = 0; } if (!user && Math.abs(zoom - 1) > .003) { zoom += (1 - zoom) * q; more = true; } draw(); if (more || now() < until) wake(); else last = 0; }
const wake = () => { if (!raf && !document.hidden) raf = requestAnimationFrame(tick); };

/* ---------- lists ---------- */
const CV = '<svg class="cv" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg>';
const FN = { all: 'الكل', lec: 'المحاضرات', b615: 'امتحان 61.5', b62: 'مراجعة 62', fin: 'جه في الفاينل', ex: 'جه في امتحان', star: 'نجمة الدكتور', old: 'جه قبل كده', hot: 'اتكرر 4 مرات أو أكتر', todo: 'لسه مثبتتش' }, isF = q => q.src.some(s => /^Final/.test(s));
const okf = q => save.f === 'fin' ? isF(q) : save.f === 'b615' ? q.src.includes('61.5') : save.f === 'b62' ? q.src.includes('62') : save.f === 'ex' ? q.src.some(s => /^(Exam|Final)/.test(s)) : save.f === 'star' ? /[MR]/.test(q.fl) || q.src.includes('61.5') : save.f === 'old' ? q.rp > 0 : save.f === 'hot' ? q.rp > 3 : save.f === 'todo' ? save.k[q.id] !== 1 : true, okb = q => !save.b || (q.br ? q.br === save.b : !SUBS[sub].strict), ok = q => okf(q) && okb(q);
let CH = [];
/* revision by lecture: each group's starred questions come first, the unstarred ones after them */
const LEC = { ob: {
  lsd: ['Shoulder Dystocia', ['Definition & risk factors', 'D32 R23 R21 D19'], ['Complications', 'C44 C28'], ['Management', 'M36 M37 X12 M38 M28 L10']],
  lnl: ['Normal Labor', ['Onset & diagnosis of labor', 'D11 L24 T5 L1 L4 P9'], ['Fetal head & mechanism', 'P29 P32 D23 P33 P34 P31 P30 T12'], ['1st stage & partogram', 'M69 M29 L6 T27 L29 L5 T6 R13 L7'], ['2nd stage & newborn', 'D35 L30 L8 L9'], ['3rd stage & ecbolics', 'D36 M30 T16 L23 L22 T28 I22 X5']],
  lal: ['Abnormal Labor', ['Occipito-posterior', 'R20 T10 M70 C24'], ['Asynclitism', 'D24 R15 T9 U35 M35 C25'], ['Face, brow & shoulder', 'T11 D31 M39 I7'], ['Breech', 'D30 R18 C29 I10 L11 L12 L26 L13 L28 L25 L27 U19'], ['ECV & version', 'D34 I19 X10 C16 R19 D33 I20 C17'], ['Cord presentation & prolapse', 'R53 M34 L14 S48']],
  lap: ['Acute Pain', ['Acute abdomen', 'R44 S12 S23 S22 S21'], ['Bacteriuria & pyelonephritis', 'P7 R50 S25 S26 C34 M53 M54 S47']],
  lcpd: ['CPD', ['Pelvis, definition & causes', 'D25 D26 R17 P35 T29 R12'], ['Diagnosis & complications', 'U34 C23 S44 S45'], ['Trial of labor & management', 'D28 M31 M32 I9']],
  lrh: ['RH Immunization', ['Definition & sensitization', 'D22 S36 S37 S38'], ['Diagnosis', 'U26 U25 U16 U27'], ['Prevention: anti-D', 'I27 T25 T32 M72 S7'], ['Management', 'M27 I28']],
} };
const starred = q => /[MR]/.test(q.fl) || q.src.includes('61.5');
function lecture(id) {
  const d = LEC[sub]?.[id]; if (!d) return null; const [n, ...G] = d, h = {}, q = [];
  for (const on of [true, false]) for (const [name, ids] of G) for (const x of ids.split(' ')) if (BY[x] && starred(BY[x]) === on) { q.push(BY[x]); h[x] = on ? name : 'مهم كمان (من غير نجمة)'; }
  return { id, n, q, h, lec: true };
}
const chOrLec = id => CH.find(c => c.id === id) || lecture(id), lecOf = q => { const l = save.from && lecture(save.from); return l && l.q.includes(q) ? l : null; };
const lecRow = id => { const c = lecture(id), d = c.q.filter(q => save.k[q.id] === 1).length; return `<button class="ch" data-c="${id}"><span class="cn">${c.n}</span><span class="cc">${d ? `<em>${d}</em> / ` : ''}${c.q.length}</span><span class="bar"><i style="width:${d / c.q.length * 100}%"></i></span></button>`; };

const PRAC = { ob: { M29: 1, L6: 1 }, im: {}, oo: {} };
const pills = q => q.src.map(s => `<span class="pl ${/^(Final|×[4-9])/.test(s) ? 'fin' : s === '61.5' ? 'e6' : s === '62' ? 'r2' : /^Essay/.test(s) ? 'ess' : /^Out/.test(s) ? 'out' : /^(History|Examination|Picture|Case|Operative|Model)$/.test(s) ? 'ty' : ''}">${esc(s)}</span>`).join('') + (q.al ? `<span class="pl">${esc(q.al)}</span>` : '') + (PRAC[sub][q.id] ? '<span class="pl out">Practical</span>' : '');
const star = q => /[MNER]/.test(q.fl) ? `<svg class="st ${/[MER]/.test(q.fl) ? 'on' : ''}" viewBox="0 0 24 24" aria-label="${/M/.test(q.fl) ? 'الدكتور أكد عليه' : /E/.test(q.fl) ? 'جه في امتحان 61.5' : /R/.test(q.fl) ? 'في بوك مراجعة 62' : 'في الـshort notes'}"><path d="M12 2.5l2.9 6.2 6.7.8-5 4.6 1.4 6.7-6-3.4-6 3.4 1.4-6.7-5-4.6 6.7-.8z"/></svg>` : '';
function chips(id) { const F = SUBS[sub].fl.slice(); if (!F.includes('star') && Q.some(q => /M/.test(q.fl))) F.splice(2, 0, 'star'); if (id === 'hf' && LEC[sub]) F.splice(1, 0, 'lec'); if (!F.includes(save.f)) save.f = 'all'; $(id).innerHTML = F.map(k => `<button data-f="${k}" aria-pressed="${save.f === k}">${FN[k]}</button>`).join(''); }
function branches(id) { const B = SUBS[sub].br; $(id).hidden = !B; if (B) $(id).innerHTML = [['', 'الكل'], ...Object.entries(B)].map(([k, n]) => `<button data-b="${k}" class="b-${k || 'x'}" aria-pressed="${(save.b || '') === k}">${n}</button>`).join(''); }
const KS = { 1: 'ثبتت', 2: 'أعيدها', 3: 'شفتها' }, FLAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V4h12.5l-3 4.5 3 4.5H6"/></svg>', flagd = q => save.g[q.id] === 1;
const noOf = q => q.id.replace(/^[A-Z]+/, ''), num = q => (isCase(q) ? '' : 'Q') + noOf(q), nameOf = q => (isCase(q) ? 'Case ' : 'Q') + noOf(q);
const rowq = q => { const k = save.k[q.id], far = mode === 'home' || (mode === 'fl' && busyBox('ch')), sm = isCase(q) ? 'Case' : ''; return `<div class="row k${k || 0}${q.br ? ' b-' + q.br : ''}"><button class="qr" data-q="${q.id}"><span class="n">${sm ? `<small>${esc(sm)}</small>` : ''}${num(q)}</span><span class="qt"><span class="${isCase(q) ? 'sty' : ''}">${isCase(q) ? esc(plain(q.q)) : fmt(q.q)}</span><span class="pls">${k ? `<span class="ks">${KS[k]}</span>` : ''}${star(q)}${far ? `<span class="pl cht">${esc(q.ch)}</span>` : ''}${pills(q)}</span></span></button><button class="fg" data-g="${q.id}" aria-pressed="${flagd(q)}" aria-label="Flag">${FLAG}</button></div>`; };
const page = (m, v) => { mode = m; flat = false; fig?.close(); fig = null; document.body.classList.remove('tx', 'chart', 'asking', 'mcq'); document.body.dataset.v = v; if (v !== 'q') { run = null; cur = null; st = []; $('tags').innerHTML = ''; } user = false; const k = here0(); if (v === 'q') document.body.classList.remove('sk'); else sbox(k); };

/* the first page: one card for each subject */
function land() {
  if (carry != null) { seek.land = carry; carry = null; } seek.home = seek.ch = ''; page('land', 'land'); sub = null; trail = null; landFind(); if (busyBox('land')) { all(landFind); $('land').scrollTop = seekY.land || 0; } delete document.body.dataset.s; delete document.body.dataset.b; document.title = 'W Beast';
  $('subs').innerHTML = Object.entries(SUBS).map(([s, S]) => { const d = readSave(s), n = META.n[s], cs = META.cases?.[s], k = Math.min(n, Object.values(d.k).filter(v => v === 1).length); return `<article class="sub s-${s}"><button class="go" data-s0="${s}"><img src="${ver(`art-${s}.png`)}" alt="" width="360" height="300"><span class="sx"><span class="sn">${S.name}</span><span class="sg">${S.tag}</span><span class="sc">${k ? `ثبت <b>${k}</b> من <b>${n}</b>` : cs ? `<b>${n - cs}</b> سؤال و<b>${cs}</b> كيس` : `<b>${n}</b> سؤال`}</span></span><span class="bar"><i style="width:${Math.min(100, k / n * 100)}%"></i></span></button>${d.last ? `<button class="rs" data-s1="${s}/q-${esc(d.last)}"><span>كمّل من مكان ما وقفت</span></button>` : ''}</article>`; }).join('');
}
function home() {
  if (carry != null) { seek.home = carry; carry = null; lim = 60; more = false; seekY.home = 0; } seek.ch = ''; page('home', 'home'); trail = null; pick = false; save.from = ''; const S = SUBS[sub]; document.title = `${S.h1} | W Beast`; $('h1').textContent = S.h1; $('leadt').textContent = S.lead; $('find').placeholder = `دوّر في ${S.h1} كله`;
  branches('hb'); chips('hf'); const V = Q.filter(okb), done = V.filter(q => save.k[q.id] === 1).length; $('sum').innerHTML = `ثبت <b>${done}</b> من <b>${V.length}</b>.`; const nf = Q.filter(flagd).length; $('fls').innerHTML = `${FLAG}<span>الأسئلة المعلّمة</span><b>${nf}</b>`; $('fls').disabled = !nf;
  const lq = BY[save.last]; $('cont').hidden = !lq; if (lq) $('cont').innerHTML = `<span>كمّل من هنا</span><span class="ce">${esc(lq.ch)} · ${nameOf(lq)}</span>`; list(); if (busyBox('home')) $('home').scrollTop = seekY.home || 0; view = null; until = now() + (sub === 'im' ? 6000 : 0); wake();
}
const chRow = c => { const V = c.q.filter(okb); if (!V.length) return ''; const L = V.filter(okf), d = V.filter(q => save.k[q.id] === 1).length; return `<button class="ch${CASES.includes(c.id) && sub === 'im' ? ' b-' + c.q[0].br : ''}" data-c="${c.id}" ${L.length ? '' : 'disabled'}><span class="cn">${esc(c.n)}${TP.st?.[c.id] ? `<i class="sr" aria-label="${TP.st[c.id]} من 5">${'★'.repeat(TP.st[c.id])}</i>` : ''}</span><span class="cc">${save.f === 'all' ? (d ? `<em>${d}</em> / ` : '') + V.length : L.length + ' / ' + V.length}</span><span class="bar"><i style="width:${d / V.length * 100}%"></i></span></button>`; };
function list() {
  if (busyBox('home')) return found($('chs'), Q, SUBS[sub].h1, ok, 'home');
  const G = SUBS[sub].groups; if (save.f === 'lec' && LEC[sub]) return void ($('chs').innerHTML = Object.keys(LEC[sub]).map(lecRow).join('')); $('chs').innerHTML = G ? G.map(([n, ids]) => { const h = CH.filter(c => ids.includes(c.id)).map(chRow).join(''); return h ? `<h2>${n}</h2>${h}` : ''; }).join('') : CH.map(chRow).join('');
}
const GP = ['Asked in the Final', 'Asked in other exams', 'Department and lecture cases', 'Not asked written yet, but ready'];
function chapter(id) {
  const c = chOrLec(id); if (!c) return up(sub); if (chOf !== id || pick) { seek.ch = ''; chOf = id; } page('ch', 'ch'); $('fch').placeholder = `دوّر في ${c.n.length < 27 ? c.n : 'الشابتر ده'} بس`; $('fch').setAttribute('aria-label', 'دوّر في ' + c.n); trail = null; save.from = ''; if (pick) { pick = false; if (!c.q.some(ok)) { save.f = 'all'; save.b = ''; keep(); } } $('cf').hidden = false; $('ct').textContent = c.n; document.title = `${c.n} | W Beast`; const cs = sub === 'im' && CASES.includes(id); if (c.lec) { save.from = id; $('cf').hidden = $('cbr').hidden = true; } else { chips('cf'); if (cs) $('cbr').hidden = true; else branches('cbr'); }
  $('dx').hidden = !cs; if (cs) $('dx').setAttribute('aria-pressed', !!save.dx); chList(); $('chap').scrollTop = busyBox('ch') ? seekY.ch || 0 : save.sc?.[0] === id ? save.sc[1] : 0;
}
function chList() {
  const id = CHID(), c = chOrLec(id), cs = sub === 'im' && CASES.includes(id); if (busyBox('ch')) return found($('ql'), c.q, c.n, ok, 'ch'); let s = null, bb = null; const L = c.lec ? c.q : c.q.filter(ok), mixed = !cs && !save.b && SUBS[sub].mix && new Set(L.map(q => q.br)).size > 1;
  const head = q => { let h = ''; if (mixed && q.br && q.br !== bb) { bb = q.br; h += `<h2 class="bh b-${bb}">${SUBS[sub].br[bb]}</h2>`; } const k = c.lec ? c.h[q.id] : cs ? GP[q.gp] : q.sec || c.n; if (k !== s) { s = k; h += `<h2${q.br ? ` class="b-${q.br}"` : ''}>${c.lec ? `<bdi>${esc(k)}</bdi>` : esc(k)}</h2>`; } return h; };
  $('ql').innerHTML = L.length ? (TP.ld?.[id] ? `<p class="ld">${fmt(TP.ld[id])}</p>` : '') + (cs ? L.slice().sort((a, b) => a.gp - b.gp || a.id.slice(1) - b.id.slice(1)) : L).map(q => head(q) + rowq(q)).join('') : '<p class="emp">مفيش أسئلة بالفلتر ده في الشابتر.</p>';
}

/* ---------- linked topics ---------- */
let TP = { t: [], q: {} }, trail = null, topic = -1; const LINK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="5.5" r="2.6"/><circle cx="18" cy="18.5" r="2.6"/><path d="M8.4 10.8l7.2-4M8.4 13.2l7.2 4"/></svg>';
const topicsOf = q => TP.q[q.id] || [], inT = (k, key = 'q') => { const S = new Set(TP.t[k]?.[key]); return Q.filter(q => S.has(q.id)); }, relN = q => topicsOf(q).length ? new Set(TP.t[topicsOf(q)[0]].q).size - 1 : 0;
const cid = q => q.c || q.id[0];
const byCh = L => CH.map(c => [c, L.filter(q => cid(q) === c.id)]).filter(x => x[1].length).map(([c, q]) => `<h3>${esc(c.n)}</h3>${q.map(rowq).join('')}`).join('');
function related(k = topicsOf(cur)[0]) { topic = k; const t = TP.t[k], L = inT(k).filter(q => q !== cur), M = inT(k, 'm').filter(q => q !== cur), all = inT(k), d = all.filter(q => save.k[q.id] === 1).length; $('rt').textContent = t.n; $('rs').innerHTML = `ثبت <b>${d}</b> من <b>${all.length}</b> في الموضوع ده`; const T = topicsOf(cur); $('rc').hidden = T.length < 2; $('rc').innerHTML = T.map(i => `<button data-t="${i}" aria-pressed="${i === k}">${esc(TP.t[i].n)}</button>`).join(''); $('rl').innerHTML = byCh(L) + (M.length ? `<details class="fd"><summary><span>مذكور كمان جوه إجابات تانية</span><b>${M.length}</b></summary>${byCh(M)}</details>` : ''); $('rl').scrollTop = 0; if (!$('rels').open) $('rels').showModal(); }
function jump(id, k = topic) { if (!BY[id]) return; if (!cur) return go('q-' + id); const first = !trail; if (first) trail = { id: cur.id, k, from: save.from, step }; else trail.k = k; if (trail.id === id) return comeBack(); $('rels').close(); go('q-' + id, first); }
let resume = null; // back to the same point of the first question
function comeBack() { const t = trail; trail = null; $('rels').close(); save.from = t.from; if (cur?.id === t.id) return; resume = { id: t.id, step: t.step }; up(sub + '/q-' + t.id); }
let open = null;
function flags() { if (chOf !== 'flags' || pick) { seek.ch = ''; chOf = 'flags'; pick = false; } page('fl', 'ch'); $('fch').placeholder = 'دوّر في الـ Flags بس'; $('fch').setAttribute('aria-label', 'دوّر في الـ Flags'); trail = null; save.from = 'flags'; $('ct').textContent = 'Flags'; document.title = 'Flags | W Beast'; $('cf').hidden = $('cbr').hidden = $('dx').hidden = true; flagList(); $('chap').scrollTop = busyBox('ch') ? seekY.ch || 0 : save.sc?.[0] === 'flags' ? save.sc[1] : 0; }
function flagList() { if (busyBox('ch')) return found($('ql'), Q.filter(flagd), 'Flags', () => true, 'ch'); const L = CH.map(c => [c, c.q.filter(flagd)]).filter(x => x[1].length); $('ql').innerHTML = L.length ? L.map(([c, q]) => `<details class="fd" data-d="${c.id}" ${open === c.id ? 'open' : ''}><summary><span class="cn">${esc(c.n)}</span><b>${q.length}</b></summary>${q.map(rowq).join('')}</details>`).join('') : '<p class="emp">مفيش أسئلة معلّمة. دوس على العلم جنب أي سؤال وهتلاقيه هنا تحت الشابتر بتاعه.</p>'; $('ql').querySelectorAll('details').forEach(d => d.ontoggle = () => { if (d.open) open = d.dataset.d; else if (open === d.dataset.d) open = null; }); }
function refresh() { if (mode === 'q') { flagb(); if ($('rels').open) related(topic); return; } if (typing()) return; route(); }

/* ---------- search: every subject, one subject, one chapter, the flags. The same words find the same questions in all of them ----------
   A question comes first when the words are in it, in its mnemonic, its heading or the name of its topic, and after that when they are only in its answer. */
const seek = { land: '', home: '', ch: '', menu: '' }, BOX = { land: 'fld', home: 'find', ch: 'fch', menu: 'fmn' }, seekY = {}; let chOf = null, carry = null, lim = 60, more = false, hits = null, run = null;
const here0 = () => mode === 'land' ? 'land' : mode === 'home' ? 'home' : 'ch', busyBox = k => !!seek[k].trim(), typing = () => Object.values(BOX).includes(document.activeElement?.id);
const nrm = s => plain(String(s)).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f\u064b-\u065f\u0640]/g, '').replace(/β/g, 'b').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/ae|oe/g, 'e').replace(/our/g, 'or').replace(/vre\b/g, 'ver').replace(/isation/g, 'ization').replace(/sulph/g, 'sulf');
const hay = s => { const n = nrm(s); return ' ' + n.replace(/[^\p{L}\p{N}]+/gu, ' ') + ' ' + (n.match(/[\p{L}\p{N}]+(?:[-–‑\/'’.][\p{L}\p{N}]+)+/gu) || []).map(w => w.replace(/[^\p{L}\p{N}]+/gu, '')).join(' ') + ' '; };
// different names of one thing: any of them finds all of them. The second list holds short forms that mean something else in another subject
const SAME = `pph|postpartum hemorrhage;aph|antepartum hemorrhage;cs|cesarean|lscs|قيصريه|قيصري;htn|hypertension|hypertensive|high blood pressure|ضغط;dm|gdm|diabetes|diabetic|سكر|السكر;twins|twin|multifetal|multiple pregnancy|توام;iugr|fgr|growth restriction;iufd|stillbirth|fetal death;prom|pprom|erom|rupture of membranes;preterm|premature labor;gtn|gtd|mole|molar|vesicular|hydatidiform;cpd|contracted pelvis|cephalopelvic;ecv|external cephalic version;ctg|cardiotocography;us|ultrasound|sonar|سونار;icp|cholestasis;mgso4|magnesium;uti|urinary tract infection|bacteriuria;dvt|venous thrombosis;anc|antenatal care;edd|expected date|due date;vbac|trial of scar;ventouse|vacuum;abruption|abruptio|accidental hemorrhage;accreta|percreta|increta|morbid placenta;convulsions|convulsion|fits|fit|seizure|seizures|epilepsy|تشنج|صرع;jaundice|icterus|يرقان|صفرا;bleeding|hemorrhage|نزيف;abortion|miscarriage|اجهاض|سقط;anemia|انيميا;postterm|post term|postdate|prolonged pregnancy;hyperemesis|hg|vomiting|ترجيع;rh|anti d|isoimmunization;steroids|steroid|corticosteroids|corticosteroid|dexamethasone|betamethasone;breech|مقعده;ie|endocarditis;tb|tuberculosis|tuberculous|درن;copd|emphysema|chronic bronchitis;hf|heart failure;ckd|chronic kidney disease|chronic renal failure;aki|acute kidney injury|acute renal failure;gn|glomerulonephritis|nephritic;ild|dpld|interstitial lung|pulmonary fibrosis;abg|blood gases|blood gas;osa|sleep apnea;ecg|رسم قلب;asthma|ربو;pneumonia|التهاب رئوي;management|manage|treatment|treat|therapy|علاج;causes|cause|etiology|اسباب;complications|complication|مضاعفات;definition|define|definitions|تعريف;investigations|investigation|investigate|تحاليل;indications|indication|دواعي;contraindications|contraindication|موانع;risk factors|risk factor|predisposing factors;side effects|adverse effects;history|تاريخ`, OWN = { im: 'pe|pulmonary embolism;mi|myocardial infarction|stemi|nstemi|acute coronary|جلطه;af|atrial fibrillation;vt|ventricular tachycardia;svt|supraventricular tachycardia;ms|mitral stenosis;mr|mitral regurgitation;ph|pulmonary hypertension;cap|community acquired;hap|hospital acquired', ob: 'pe|pet|pre eclampsia|preeclampsia;op|occipito posterior;ga|gestational age', oo: 'pe|pet|pre eclampsia|preeclampsia;op|occipito posterior;ga|gestational age' };
const SY = {}, same = s => SY[s] ||= (() => { const one = {}, two = []; for (const g of (SAME + ';' + (OWN[s] || '')).split(';').filter(Boolean)) { const P = g.split('|'); for (const p of P) { (one[p] ||= []).push(...P.filter(x => x !== p)); if (p.includes(' ')) two.push(p); } } return { one, two }; })();
const SKIP = new Set('of the in and a an to for with on is what how do you في من و على عن بتاع ال'.split(' '));
const words = (s, D) => { const { one, two } = same(D), W0 = []; let n0 = ' ' + nrm(s).replace(/\s+/g, ' ') + ' '; for (const p of two) { const k = n0.replace(/[-–‑]/g, ' ').indexOf(' ' + p + ' '); if (k >= 0) { n0 = n0.slice(0, k) + ' ' + n0.slice(k + p.length + 1); W0.push({ j: p, p: [p], alt: one[p] }); } } if (W0.length && !n0.trim()) return W0; const W = n0.trim().split(' ').map(n => ({ j: n.replace(/[^\p{L}\p{N}]+/gu, ''), p: n.split(/[^\p{L}\p{N}]+/u).filter(Boolean), alt: one[n] || one[n.replace(/[^\p{L}\p{N}]+/gu, '')] || [] })).filter(w => w.j), K = [...W0, ...W.filter(w => !SKIP.has(w.j))]; return K.length ? K : W; };
const has1 = (h, j) => h.includes(' ' + j + ' ') ? 3 : h.includes(' ' + j) ? 2 : j.length > 3 && h.includes(j) ? 1 : 0;
const inHay = (h, w) => has1(h, w.j) || (w.j.length > 4 && w.j.endsWith('s') ? has1(h, w.j.slice(0, -1)) : 0) || (w.p.length > 1 && w.p.every(p => h.includes(' ' + p + ' ')) ? 2 : 0) || (w.alt.some(a => h.includes(' ' + a + ' ')) ? 2.5 : 0);
const IX = new WeakMap(), ix = (D, q) => { let o = IX.get(q); if (!o) IX.set(q, o = { a: hay([q.q, q.mn, q.al].filter(Boolean).join(' . ')), t: hay((D.TP.q[q.id] || []).map(i => D.TP.t[i]?.n || '').filter(n => !/same mnemonic|How to solve|Same word|Clue words/.test(n)).join(' . ')), c: hay(q.ch), b: hay([q.ar, q.mt, ...q.it.flatMap(x => [x.sq, x.g, ...(x.t || []), ...(x.r || []), ...(Array.isArray(x.h) ? x.h : [])]), ...(q.nt || []).map(n => n[1])].filter(Boolean).join(' . ')) }); return o; };
function search(s, L, txt) {
  const D = LS[s].d, W = words(txt, s), A = [], B = []; if (!W.length) return { A, B };
  for (const q of L) { const o = ix(D, q); let sum = 0, own = false, deep = false, no = false; for (const w of W) { let s = inHay(o.a, w); if (s) own = true; else if (inHay(o.t, w) > 1) { s = .6; own = true; } else if (inHay(o.c, w) > 1) s = .5; else { const z = inHay(o.b, w); if (z > (w.j.length < 4 ? 2 : 1)) { deep = true; } else { no = true; break; } } sum += s; } if (!no && (own || deep)) (deep ? B : A).push([sum, q]); }
  const by = X => X.sort((a, b) => b[0] - a[0]).map(x => x[1]); return { A: by(A), B: by(B) };
}
const glow = (box, txt) => { const W = [...new Set([...txt.trim().split(/\s+/).filter(w => w.length > 1 && !SKIP.has(w.toLowerCase())), ...words(txt, sub || 'ob').flatMap(w => w.alt)])]; if (!W.length) return; const re = new RegExp(W.sort((a, b) => b.length - a.length).map(w => (/^\w{1,3}$/.test(w) ? '\\b' : '') + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/ /g, '[\\s-]') + (/^\w{1,2}$/.test(w) ? '\\b' : '')).join('|'), 'gi'); for (const e of box.querySelectorAll('.qt>span:first-child,.mq>span>span')) { const T = document.createTreeWalker(e, 4), N = []; while (T.nextNode()) N.push(T.currentNode); for (const n of N) { const s = n.data; re.lastIndex = 0; let m, i = 0; const F = document.createDocumentFragment(); while ((m = re.exec(s)) && m[0]) { F.append(s.slice(i, m.index)); const k = document.createElement('mark'); k.textContent = m[0]; F.append(k); i = re.lastIndex; } if (i) { F.append(s.slice(i)); n.replaceWith(F); } } } };
const howMany = n => many(n, 'سؤال واحد', 'سؤالين', 'أسئلة', 'سؤال');
// results inside the open subject: L is where to look, "where" its name, ok1 the filters in use
function found(box, L, where, ok1, k) {
  const txt = seek[k], R = search(sub, L, txt), A = R.A.filter(ok1), B = R.B.filter(ok1), hid = R.A.length + R.B.length - A.length - B.length; hits = { A, B };
  const ch = k === 'home' ? CH.filter(c => { const h = hay(c.n); return words(txt, sub).every(w => inHay(h, w) > 1); }).slice(0, 4).map(chRow).join('') : '', wide = k === 'ch' ? search(sub, Q, txt) : null, wn = wide && wide.A.length + wide.B.length;
  box.innerHTML = ch + (A.length || B.length ? `<p class="rcn">${A.length ? howMany(A.length) : 'مفيش سؤال عنها لوحدها'} <span>في <bdi>${esc(where)}</bdi></span></p>` : `<p class="emp">مفيش حاجة بالكلمة دي في <bdi>${esc(where)}</bdi>${hid ? ' بالفلتر ده' : ''}.${/[a-z]/i.test(txt) || hid ? '' : ` الأسئلة بالإنجليزي، جرّب كلمة زي ${SUBS[sub].find.split(',')[0]}.`}</p>`)
    + A.slice(0, lim).map(rowq).join('') + (A.length > lim ? `<button class="rw" data-w="more"><span>اعرض الباقي</span><b>${A.length - lim}</b></button>` : '')
    + (B.length ? `<details class="fd" ${more || !A.length ? 'open' : ''}><summary class="rs2"><span>${A.length ? 'مذكورة كمان جوه إجابات تانية' : 'بس مذكورة جوه الإجابات دي'}</span><b>${B.length}</b>${CV}</summary>${B.slice(0, 200).map(rowq).join('')}</details>` : '')
    + (hid ? `<button class="rw" data-w="flt"><span>الفلتر مخبّي نتايج، اعرضها</span><b>${hid}</b></button>` : '') + (wide && wn > R.A.length + R.B.length ? `<button class="rw" data-w="sub"><span>دوّر في <bdi>${SUBS[sub].h1}</bdi> كله</span><b>${wn}</b></button>` : k === 'home' ? '<button class="rw" data-w="all"><span>دوّر في كل المواد</span></button>' : '');
  const d = box.querySelector('.fd'); if (d) d.ontoggle = () => { more = d.open; }; glow(box, txt);
}
// results in every subject, for the first page and for the menu
let spot = [];
function everywhere(txt, first) {
  spot = []; let left = 0; const H = Object.keys(SUBS).sort((a, b) => (b === first) - (a === first)).map(s => { const S = SUBS[s], D = LS[s]?.d, hd = n => `<h2 class="gh s-${s}"><span class="sn">${S.name}</span><span class="sg">${S.tag}</span>${n ? `<b>${n}</b>` : ''}</h2>`; if (!D) { left++; return `<section>${hd()}<p class="emp" data-l="${s}">بيحمّل…</p></section>`; }
    const R = search(s, D.Q, txt), L = [...R.A, ...R.B]; if (!L.length) return ''; const sv = s === sub ? save : readSave(s), V = L.slice(0, 8); spot.push(...V.map(q => s + '/q-' + q.id));
    return `<section>${hd(L.length)}${V.map(q => `<button class="mq" data-go="${s}/q-${q.id}"><b>${isCase(q) ? '' : 'Q'}${noOf(q)}</b><span><span>${esc(plain(q.q))}</span><small>${esc(q.ch)}</small></span>${sv.k[q.id] === 1 ? '<i aria-label="ثبتت">✓</i>' : ''}</button>`).join('')}${L.length > 8 ? `<button class="rw" data-wide="${s}"><span>كل النتايج في <bdi>${S.h1}</bdi></span><b>${L.length}</b></button>` : ''}</section>`; }).join('');
  return H || (left ? '' : `<p class="emp">مفيش حاجة بالكلمة دي في أي مادة.${/[a-z]/i.test(txt) ? '' : ' الأسئلة بالإنجليزي، جرّب كلمة زي PROM.'}</p>`);
}
function all(again) { for (const s in SUBS) if (!LS[s]?.d) lists(s).then(again, () => { const p = document.querySelector(`[data-l="${s}"]`); if (p) p.textContent = 'ما حمّلتش. اتأكد من النت وجرّب تاني.'; }); }
function landFind() { $('lr').innerHTML = busyBox('land') ? everywhere(seek.land) : ''; glow($('lr'), seek.land); }
// put the box, its clear button and the page in step with what is being looked for
function sbox(k) { const i = $(BOX[k]); if (i.value !== seek[k]) i.value = seek[k]; i.nextElementSibling.hidden = !seek[k]; if (k !== 'menu') document.body.classList.toggle('sk', busyBox(k)); }
const look = k => { sbox(k); if (k === 'land') landFind(); else if (k === 'home') list(); else if (k === 'menu') menuList(); else mode === 'fl' ? flagList() : chList(); };
for (const k in BOX) { const i = $(BOX[k]), pane = { land: 'land', home: 'home', ch: 'chap', menu: 'ml' }[k];
  i.oninput = () => { seek[k] = i.value; lim = 60; more = false; if (k === 'land' || k === 'menu') all(() => busyBox(k) && (k === 'menu' ? $('menu').open : mode === 'land') && look(k)); look(k); $(pane).scrollTop = k === 'home' && !busyBox(k) ? $('find').parentNode.offsetTop - 70 : 0; };
  i.onkeydown = e => { if (e.key === 'Enter') i.blur(); }; i.nextElementSibling.onclick = () => { i.value = ''; i.oninput(); i.focus(); }; }
for (const b of document.querySelectorAll('.fs')) b.onclick = () => { const k = here0(), i = $(BOX[k]), p = $(k === 'home' ? 'home' : 'chap'); p.scrollTop = busyBox(k) ? 0 : i.parentNode.offsetTop - 70; i.focus({ preventScroll: true }); i.select(); };

/* ---------- the menu: every subject, its chapters, their questions, from anywhere ---------- */
let mS = null, mC = null, pick = false;
function menuList(jumpTo) {
  const here = at(), hs = here.split('/')[0], hc = cur ? cid(cur) : here.split('/c-')[1], box = $('ml'), y = box.scrollTop; if (busyBox('menu')) { box.innerHTML = everywhere(seek.menu, sub); return glow(box, seek.menu); }
  box.innerHTML = Object.entries(SUBS).map(([s, S]) => { const on = mS === s, D = LS[s]?.d; let B = '';
    if (on && !D) B = '<p class="emp">بيحمّل…</p>';
    if (on && D) { const sv = s === sub ? save : readSave(s), nf = D.Q.filter(q => sv.g[q.id] === 1).length, row = c => { const d = c.q.filter(q => sv.k[q.id] === 1).length, open1 = mC === c.id, me = s === hs && c.id === hc; let sec = null;
        return `<div class="mr${me ? ' me' : ''}${open1 ? ' op' : ''}"><button class="mt" data-go="${s}/c-${c.id}"${me ? ' aria-current="true"' : ''}><span>${esc(c.n)}</span><small>${d ? d + ' / ' : ''}${c.q.length}</small></button><button class="mx" data-mc="${c.id}" aria-expanded="${open1}" aria-label="أسئلة ${esc(c.n)}">${CV}</button></div>` + (open1 ? `<div class="mqs">${c.q.map(q => { const h = !isCase(q) && q.sec && q.sec !== sec && q.sec !== c.n ? `<h4>${esc(q.sec)}</h4>` : ''; sec = q.sec; return `${h}<button class="mq${cur === q ? ' me' : ''}" data-go="${s}/q-${q.id}"><b>${s === 'im' && CASES.includes(c.id) ? '' : 'Q'}${noOf(q)}</b><span>${esc(plain(q.q))}</span>${sv.k[q.id] === 1 ? '<i aria-label="ثبتت">✓</i>' : ''}</button>`; }).join('')}</div>` : ''); };
      B = `<div class="mh2"><button data-go="${s}">صفحة المادة</button>${nf ? `<button data-go="${s}/flags">المعلّمة <b>${nf}</b></button>` : ''}</div>` + (S.groups || [['', D.CH.map(c => c.id)]]).map(([n, ids]) => { const h = D.CH.filter(c => ids.includes(c.id)).map(row).join(''); return h ? (n ? `<h3>${n}</h3>` : '') + h : ''; }).join(''); }
    return `<section class="ms${on ? ' op' : ''}"><button class="mh s-${s}" data-ms="${s}" aria-expanded="${on}"><span class="sn">${S.name}</span><span class="sg">${S.tag}</span>${CV}</button>${B}</section>`; }).join('');
  if (mS && !LS[mS]?.d) { const s = mS; lists(s).then(() => $('menu').open && mS === s && menuList(true), () => { const p = box.querySelector('.emp'); if (p) p.textContent = 'ما حمّلتش. اتأكد من النت وجرّب تاني.'; }); }
  box.scrollTop = y; const t = jumpTo && box.querySelector(mC ? '.mr.op' : '.ms.op'); if (t) box.scrollTop += t.getBoundingClientRect().top - box.getBoundingClientRect().top - (mC ? 54 : 0);
}
function menu() { seek.menu = ''; sbox('menu'); mS = sub; mC = null; if (!$('menu').open) $('menu').showModal(); menuList(); const m = $('ml').querySelector('.mr.me'); $('ml').scrollTop = m ? m.offsetTop - $('ml').clientHeight / 2 : 0; }
function leave(x) { $('menu').close(); run = null; seek.land = seek.home = ''; const q = x.includes('/q-'); if (!(cur && x === sub + '/q-' + cur.id)) { trail = null; pick = x.includes('/'); } if (x === at()) return route(); if (under().includes(x)) up(x); else move(x, mode === 'home' ? x.startsWith(sub + '/') : mode !== 'q' && q); }

/* ---------- moving between pages ---------- */
const DB = {}; // subjects already loaded
const script = src => new Promise((ok1, no) => { const e = document.createElement('script'); e.src = src; e.async = false; e.onload = ok1; e.onerror = () => no(Error(src)); document.head.append(e); }), json = u => fetch(u).then(r => { if (!r.ok) throw Error(u); return r.json(); });
const LS = {}, lists = s => LS[s] ||= (async () => { const S = SUBS[s], [q, tp] = await Promise.all([json(ver(S.q)), json(ver(S.tp)).catch(() => ({ t: [], q: {} }))]); return LS[s].d = { Q: q, TP: tp, BY: Object.fromEntries(q.map(x => [x.id, x])), CH: [...S.order].map(id => { const L = q.filter(x => (x.c || x.id[0]) === id); return L.length ? { id, n: L[0].ch, q: L } : null; }).filter(Boolean) }; })().catch(e => { delete LS[s]; throw e; }); // the questions of a subject, without its models
async function openSub(s) {
  if (!DB[s]) { const [d] = await Promise.all([lists(s), ...SUBS[s].js.map(u => script(ver(u)))]); DB[s] = d; }
  if (sub !== s) { free(true); seek.home = seek.ch = ''; open = null; trail = null; sub = s; save = readSave(s); ({ Q, TP, BY, CH } = DB[s]); document.body.dataset.s = s; }
}
// A way out never leads back in. Each page remembers the pages under it (history.state.s): going out is a real step back, and moving from question to question leaves nothing behind.
const at = () => decodeURIComponent(location.hash.slice(1)), under = () => history.state?.s || [];
function move(x, add) { const s = under(); history[add ? 'pushState' : 'replaceState']({ s: add ? [...s, at()] : s }, '', x ? '#' + x : location.pathname + location.search); return route(); }
function up(x) { const s = under(), i = s.lastIndexOf(x); if (x === at()) route(); else if (i >= 0) history.go(i - s.length); else move(x); }
const go = (h, add = true) => { const x = sub + (h ? '/' + h : ''); if (at() === x) route(); else move(x, add); };
const outQ = () => up(run ? run.at : sub + '/' + home0()); // from a question to the list it came from
let busy = 0;
async function route() {
  if ($('menu').open) $('menu').close(); if (fresh && !trail && !run) return reload(); let h = decodeURIComponent(location.hash.slice(1)); if (/^(q-|c-|flags$)/.test(h)) { history.replaceState(history.state, '', '#ob/' + h); h = 'ob/' + h; } // links from before there were subjects
  const [s, r = ''] = [h.split('/')[0], h.split('/').slice(1).join('/')]; if (!SUBS[s]) { $('load').hidden = true; return land(); }
  if (sub !== s) { const me = ++busy; if (!DB[s]) { document.body.dataset.v = 'home'; document.body.dataset.s = s; $('load').hidden = false; $('load').textContent = 'بيحمّل الأسئلة…'; } try { await openSub(s); } catch (e) { console.error(e); $('load').textContent = 'الأسئلة ما حمّلتش. اتأكد من النت وافتح الصفحة تاني.'; return; } if (me !== busy) return; $('load').hidden = true; }
  if (r.startsWith('q-') && BY[r.slice(2)]) question(BY[r.slice(2)]); else if (r.startsWith('c-')) chapter(r.slice(2)); else if (r === 'flags') flags(); else home();
}
function free(all) { for (const L of WG.values()) L.forEach(g => R3?.free(g)); WG.clear(); for (const k in liveW) liveW[k].forEach(g => R3?.free(g)); liveW = {}; if (all || PG.size > 170) { for (const g of PG.values()) R3?.free(g); PG.clear(); } }

/* ---------- one question or one case ---------- */
// a question with choices (op, and an: the right one). While choosing, the choices take the place of the models; after it, only the right one stays, and the wrong one that was chosen
const notes = q => (q.nt || []).map(([k, t]) => k === 'ar' ? `<div class="nt ar" dir="rtl">${fmtA(t)}</div>` : `<div class="nt ${k}">${fmt(t)}</div>`).join('');
let chose = -1; const optH = q => `<div class="ops">${q.op.map((t, i) => step >= 0 && i !== q.an && i !== chose ? '' : `<button class="opt${step < 0 ? '' : i === q.an ? ' ok' : ' bad'}" ${step < 0 ? `data-o="${i}"` : 'disabled'}><b>${step < 0 ? 'abcde'[i] : i === q.an ? '✓' : '✗'}</b><span>${esc(t)}</span></button>`).join('')}</div>`;
const FIRST = () => flat || cur.see || cur.op ? 'اكشف الإجابة' : isCase(cur) ? 'اكشف التشخيص' : 'وريني المجسم';
function question(q) {
  if (pick) { pick = false; save.from = ''; } if (trail?.id === q.id) { resume = resume || { id: q.id, step: trail.step }; save.from = trail.from; trail = null; } // came back to the first question with a swipe
  free(); page('q', 'q'); cur = q; chose = -1; flat = !q.it.some(x => x.v); const ch = flat && q.fig && window.FIG?.has(q.fig); document.body.classList.toggle('tx', flat && !ch); document.body.classList.toggle('chart', !!ch); if (ch) { document.body.classList.add('asking'); fig = FIG.open($('fig'), q.fig, q.f0); } $('again').textContent = flat ? 'اكشف كله' : 'شوفها تاني'; $('hintb').hidden = !q.ar; save.last = q.id; save.lt = Date.now(); keep(); rev.clear(); vis.clear(); tbl = q.it.some(x => x.h); hint = false; step = -1; orb = { az: 0, el: 0 }; zoom = 1; minis = null; document.title = `${nameOf(q)} | W Beast`; if (q.br) document.body.dataset.b = q.br; else delete document.body.dataset.b;
  const cs = isCase(q); document.body.classList.toggle('case', cs); $('qn').innerHTML = cs ? `<small>Case</small>${q.id.slice(1)}` : 'Q' + noOf(q); story(); const lc = lecOf(q); if (lc) save.lec = lc.id; keep(); $('qp').innerHTML = (lc ? `<span class="pl pos" aria-label="السؤال ${lc.q.indexOf(q) + 1} من ${lc.q.length}">${lc.q.indexOf(q) + 1} / ${lc.q.length}</span>` : '') + star(q) + pills(q); if ($('rels').open) $('rels').close(); relb(); const o = trail && BY[trail.id]; $('ret').hidden = !o || o === q; if (o) $('ret').innerHTML = `<span>ارجع لسؤالك</span><bdi>${esc(o.ch)} · ${nameOf(o)}</bdi>`; flagb(); $('back').querySelector('small').textContent = run ? 'نتايج البحث' : save.from === 'flags' ? 'Flags' : lecOf(q)?.n || q.ch; $('show').textContent = FIRST(); $('qbar').scrollTop = 0;
  buildScene(q); $('tags').innerHTML = st.map(s => `<div class="tag" style="display:none">${esc(s.lab)}</div>`).join(''); $('tags').className = st.length > 12 ? 'dn' : ''; view = null; t0 = now(); until = t0 + (scene ? 2600 : 400); panel(); wake();
  if (resume?.id === q.id && resume.step >= 0) { const k = Math.min(resume.step, st.length); if (tbl) st.slice(0, k).forEach(s => s.it.x.r && vis.add(s.it.s[0])); resume = null; to(k); } else resume = null;
}
// the clue words of a case light up with the hint, or once the diagnosis is out
const story = () => { $('qh').innerHTML = isCase(cur) ? (hint || step >= 0 ? esc(cur.q).replace(/\*\*(.+?)\*\*/gs, '<mark>$1</mark>') : esc(plain(cur.q))) : fmt(cur.q); };
const relb = () => { const rn = relN(cur), out = !isCase(cur) || step >= 0; $('rel').hidden = rn < 1 || !out; $('rel').innerHTML = `${LINK}<span>مرتبطة</span><b>${rn}</b>`; };
function flagb() { const on = flagd(cur); $('flag').setAttribute('aria-pressed', on); $('flag').innerHTML = FLAG; $('flag').setAttribute('aria-label', on ? 'شيل الـFlag' : 'حط Flag'); }
function rowH(o, hd, end, on) { const x = o.x, a = o.s[0], vs = hd[1] === 'Item' ? 2 : 1, sh = !(end && blind) && (vis.has(a) || end); return `<div class="tr ${on ? 'on' : ''}${vs > 1 ? ' two' : ''}${isA(x.r[0]) && x.r.length > 1 ? ' rt' : ''}${nar(hd)}" data-s="${a}" style="--n:${x.r.length}${hd.w ? ';grid-template-columns:' + hd.w : ''}" role="button" tabindex="0">${x.r.map((s, k) => k < vs || sh || rev.has(a + '.' + k) ? `<span class="${k < vs ? 'as' : ''}">${cell(s)}</span>` : `<span class="hc" data-r="${a}.${k}" role="button" aria-label="اكشف الخانة">?</span>`).join('')}</div>`; }
const NAR = /^(|Ask about|Time|Line|Item|Cervix|Letter|Movement|Problem|Part|Feature|Score|Cause|Type|When|Pelvis)$/, nar = h => h?.length === 2 && NAR.test(h[0]) ? ' nar' : '';
const headH = h => `<div class="tr th${h[1] === 'Item' ? ' two' : ''}${isA(h[0]) ? ' rt' : ''}${nar(h)}" style="--n:${h.length}${h.w ? ';grid-template-columns:' + h.w : ''}">${h.map(c => isA(c) ? `<span class="ra" dir="rtl">${esc(c)}</span>` : `<span>${esc(c)}</span>`).join('')}</div>`;
const mnH = q => q.mn ? `<p class="mn"><b>${esc(q.mn)}</b> <em>${esc(q.mt || '')}</em></p>` : '';
const moreH = (q, end) => end && relN(q) > 0 ? `<button class="relb" data-rel>${LINK}<span>كمّل الموضوع:</span><bdi>${esc(TP.t[topicsOf(q)[0]].n)}</bdi></button>` : '';
function casePanel(q, end) {
  const n = st.length; if (step < 0) return `<div class="ask"><p>اقرا الكيس وقول التشخيص. ${n > 1 ? `بعده ${many(n - 1, 'سؤال واحد', 'سؤالين', 'أسئلة', 'سؤال')}${n > 2 ? '، واحد واحد' : ''}.` : ''}</p>${hint ? `<p class="hint">${ar(q.ar)}</p>` : ''}</div>`;
  let H = `<p class="hint">${ar(q.ar)}</p>`; const upto = end ? n - 1 : step; items.forEach((o, i) => { if (i > upto) return; const on = i === step; H += `<div class="cq${on ? ' on' : ''}" data-s="${i}" role="button" tabindex="0"><h3>${esc(o.x.sq)}${o.x.ad ? '<span class="ad">زيادة من المحاضرة</span>' : ''}</h3><p class="tx">${fmt(o.x.t[0])}</p></div>`; });
  if (!end && step < n - 1 && !(save.dx && step === 0)) H += `<div class="cq nx"><h3>${esc(items[step + 1].x.sq)}</h3><p>جاوب في دماغك، وبعدها اكشف.</p></div>`;
  if (end && q.rf) H += `<p class="rf">راجعها هنا: ${q.rf.filter(id => BY[id]).map(id => `<a class="jl" data-j="${id}" role="link" tabindex="0">${esc(BY[id].ch.split(' ')[0].replace(/[,:]/g, ''))} Q${id.slice(1)}</a>`).join(' ')}</p>`;
  return H + moreH(q, end);
}
function panel() {
  document.body.classList.toggle('asking', !!fig && step < 0); if (fig) fig.go(step < 0 ? cur.f0 : st[step]?.it.x.f);
  document.body.classList.toggle('mcq', !!cur.op); if (cur.op) document.body.classList.toggle('tx', step < 0);
  const q = cur, end = step >= st.length, P = $('pts'), cs = isCase(q); let H = ''; if (cs) { H = casePanel(q, end); story(); relb(); }
  else if (step < 0 && q.op) H = `<div class="ask">${hint ? `<p class="hint">${ar(q.ar)}</p>` : ''}${optH(q)}</div>`;
  else if (step < 0) { H = `<div class="ask"><p>${q.see ? q.see >= st.length ? 'بص على اللي قدامك وسمّي كل واحد بصوتك' : q.see > 1 ? 'بص على اللي قدامك وقولهم بصوتك' : 'بص على اللي قدامك وقولها بصوتك' : sub === 'oo' ? 'قولها بصوتك الأول' : 'جاوب في دماغك الأول'}. الإجابة ${flat ? many(st.length, 'نقطة واحدة', 'نقطتين', 'نقط', 'نقطة') : many(st.length, 'محطة واحدة', 'محطتين', 'محطات', 'محطة')}${q.mn && !hint ? '، وليها نيمونك' : ''}.${fig ? ' كبّر الورقة بصباعين وحرّكها بصباع.' : ''}${tbl ? ' دوس على أي خانة في الجدول تكشفها.' : ''}</p>${hint ? `<p class="hint">${ar(q.ar)}</p>${mnH(q)}` : ''}</div>`; if (tbl) { let hd = null; items.forEach(o => { if (o.h) { hd = o.h; H += headH(hd); } else if (o.x.r) H += rowH(o, hd, false, false); }); } }
  else { H = `${q.op ? optH(q) + (end ? notes(q) : '') : ''}${q.ar ? `<p class="hint">${ar(q.ar)}</p>` : ''}${mnH(q)}`; let g = null, hd = null; items.forEach(o => { if (o.h) { hd = o.h; g = null; H += headH(hd); return; } const x = o.x, a = o.s[0], z = o.s[o.s.length - 1], seen = step >= a, on = step >= a && step <= z; if (x.r) { H += rowH(o, hd, end, on); return; } if (x.g && x.g !== g && seen) { g = x.g; H += `<h3>${esc(g)}</h3>`; } if (!x.g) g = null; H += `<div class="it ${seen ? '' : 'no'} ${on ? 'on' : ''}${x.p ? ' pl0' : ''}" data-s="${a}" role="button" tabindex="0">${x.p ? '<span></span>' : x.b ? `<span class="bg ${x.b.length > 2 ? 'w' : ''}">${esc(x.b)}</span>` : x.x ? `<span class="bg y">${x.x}</span>` : '<span class="bl"></span>'}<span class="tx">${seen ? x.t.map((s, k) => `<span class="${step >= a + k || x.t.length === 1 ? (on && step === a + k && x.t.length > 1 ? 'now' : '') : 'hid'}">${fmt(s)}</span>`).join('') : '···'}</span></div>`; }); if (end && !q.op) H += notes(q); H += moreH(q, end); }
  P.innerHTML = H; P.classList.toggle('blind', blind); const onE = P.querySelector('.on'); if ((end && !cs) || step < 0) P.scrollTop = 0; else if (end) P.scrollTop = P.scrollHeight; else if (onE) P.scrollTo({ top: Math.max(0, onE.offsetTop - P.clientHeight * (cs ? .12 : .3)), behavior: calm ? 'auto' : 'smooth' });
  const dxEnd = cs && save.dx && step === 0 && st.length > 1; $('prog').innerHTML = st.map((_, i) => `<i class="${i < step ? 'd' : i === step ? 'n' : ''}"></i>`).join(''); $('ctl').className = step < 0 ? 'a' : end ? 'e' : dxEnd ? 'x' : 's'; $('hintb').disabled = hint; $('next').textContent = step === st.length - 1 ? 'شوفهم مع بعض' : cs ? 'اكشف الإجابة' : 'التالي'; $('blind').setAttribute('aria-pressed', blind); $('more').hidden = !(panMax && (end || (step < 0 && !cs)));
}
function to(k) { step = clamp(k, -1, st.length); if (st[step]?.it.x.r) vis.add(st[step].it.s[0]); if (cur && !save.k[cur.id] && (step >= st.length || (save.dx && isCase(cur) && step === 0))) setK(cur.id, 3); user = false; t0 = now(); until = t0 + (single() ? Math.max(step >= 0 ? DUR(st[step]) : 0, 5200) : 400); if (calm) t0 -= 1e4; panel(); wake(); }
function nextQ(d = 1) {
  if (trail) { const T = inT(trail.k).filter(q => q.id !== trail.id && (q === cur || save.k[q.id] !== 1)), i = T.indexOf(cur), n = i < 0 ? null : T[i + d]; return n ? go('q-' + n.id, false) : comeBack(); }
  if (run) { const i = run.L.indexOf(at()), n = i < 0 ? null : run.L[i + d]; return void (n ? move(n) : outQ()); }
  const l = lecOf(cur), L = l ? l.q : Q.filter(q => q === cur || (save.from === 'flags' ? flagd(q) : ok(q))), cs = isCase(cur) && save.from !== 'flags', M = cs ? L.filter(q => cid(q) === cid(cur)).sort((a, b) => a.gp - b.gp || a.id.slice(1) - b.id.slice(1)) : L, n = M[M.indexOf(cur) + d]; if (n) go('q-' + n.id, false); else up(sub + '/' + home0());
}
const home0 = () => save.from === 'flags' ? 'flags' : 'c-' + (lecOf(cur)?.id || cid(cur));
const mark = v => { setK(cur.id, v); nextQ(); };

/* ---------- new versions: taken by themselves, never in the middle of a question ---------- */
let fresh = false; const reload = () => { fresh = false; location.reload(); };
if (navigator.serviceWorker) {
  const had = !!navigator.serviceWorker.controller; let seen = Date.now(); navigator.serviceWorker.addEventListener('controllerchange', () => { if (!had) return; fresh = true; if (/^(land|home)$/.test(mode) && !document.querySelector('dialog[open]') && !busyBox(mode) && !typing()) reload(); else $('upd').hidden = false; });
  document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - seen > 6e5) { seen = Date.now(); navigator.serviceWorker.getRegistration().then(r => r?.update()).catch(() => {}); } });
}
$('upd').onclick = () => reload();

/* ---------- events ---------- */
document.addEventListener('click', e => {
  const b = e.target.closest('[data-q],[data-c],[data-f],[data-b],[data-s],[data-r],[data-g],[data-t],[data-rel],[data-j],[data-s0],[data-s1],[data-w],[data-o]'); if (!b || b === document.body) return; const d = b.dataset;
  if (d.o) { chose = +d.o; return to(st.length); }
  if (d.s0 || d.s1) return void move(d.s0 || d.s1, true);
  if (d.w) { const k = here0(); if (d.w === 'more') { lim += 200; look(k); } else if (d.w === 'flt') { save.f = 'all'; save.b = ''; keep(); route(); } else { carry = seek[k]; if (d.w === 'sub') up(sub); else { seekY.land = 0; up(''); } } return; }
  if (d.j) return jump(d.j, topicsOf(BY[d.j] || {})[0] ?? 0); if ('rel' in d) return related(); if (d.t) return related(+d.t); if (d.q && b.closest('#rels')) return jump(d.q);
  if (d.g) { const on = save.g[d.g] !== 1; setG(d.g, on); b.setAttribute('aria-pressed', on); return; }
  if (d.r) { const [a, k] = d.r.split('.'); rev.add(d.r); const x = st[+a].it.x.r, all = x.every((_, i) => i < 1 || rev.has(a + '.' + i) || !document.querySelector(`[data-r="${a}.${i}"]`)); if (all && step < st.length) to(+a); else { const y = $('pts').scrollTop; panel(); $('pts').scrollTop = y; } return; }
  if (d.q && mode !== 'q' && busyBox(here0())) { const k = here0(); seekY[k] = $(k === 'home' ? 'home' : 'chap').scrollTop; const L = b.closest('.fd') ? hits.B : hits.A; go('q-' + d.q); run = { at: under().at(-1), L: L.map(q => sub + '/q-' + q.id) }; $('back').querySelector('small').textContent = 'نتايج البحث'; }
  else if (d.q) { if (mode === 'ch' || mode === 'fl') { save.sc = [mode === 'fl' ? 'flags' : CHID(), $('chap').scrollTop]; keep(); } else save.from = ''; go('q-' + d.q); } else if (d.c) go('c-' + d.c);
  else if (d.f || 'b' in d) { if (d.f) save.f = d.f; else save.b = d.b; keep(); mode === 'home' ? home() : chapter(CHID()); }
  else if (d.s) { if (blind && b.classList.contains('on') | step >= st.length) b.classList.toggle('peek'); else to(+d.s); }
});
const CHID = () => location.hash.split('/c-')[1] || '';
$('lr').onclick = e => { const b = e.target.closest('[data-go],[data-wide]'); if (!b) return; const { go: x, wide: s } = b.dataset; seekY.land = $('land').scrollTop; if (s) { carry = seek.land; return void move(s, true); } run = { at: '', L: spot.slice() }; const r = run; move(x, true); run = r; };
$('cont').onclick = () => { save.from = lecture(save.lec)?.q.includes(BY[save.last]) ? save.lec : ''; go('q-' + save.last); }; $('chb').onclick = () => up(sub); $('subb').onclick = () => up(''); $('back').onclick = outQ;
for (const e of document.querySelectorAll('.mnu')) e.onclick = menu; $('mex').onclick = () => $('menu').close();
$('menu').onclick = e => { if (e.target === $('menu')) return $('menu').close(); const b = e.target.closest('[data-go],[data-ms],[data-mc],[data-wide]'); if (!b) return; const d = b.dataset; if (d.wide) { const t = seek.menu; leave(d.wide); carry = t; if (mode === 'home' && at() === sub) home(); return; } if ('go' in d) return leave(d.go); if (d.ms) { mS = mS === d.ms ? null : d.ms; mC = null; } else mC = mC === d.mc ? null : d.mc; menuList(true); };
$('dx').onclick = () => { save.dx = save.dx ? 0 : 1; keep(); $('dx').setAttribute('aria-pressed', !!save.dx); };
const moveBox = () => { $('mvc').value = code(); $('mvi').value = ''; $('mvm').textContent = ''; $('mv').showModal(); }; for (const e of document.querySelectorAll('.mvb')) e.onclick = moveBox; $('mvx').onclick = () => $('mv').close(); $('mvy').onclick = async () => { $('mvc').select(); let k = false; try { await navigator.clipboard.writeText($('mvc').value); k = true; } catch { try { k = document.execCommand('copy'); } catch {} } $('mvm').textContent = k ? 'الكود اتنسخ. افتح الموقع على الجهاز التاني والصقه هناك.' : 'الكود متحدد، انسخه بنفسك.'; }; $('mva').onclick = () => { const n = readCode($('mvi').value); if (n < 0) { $('mvm').textContent = 'الكود ده مش كامل. انسخه تاني كله.'; return; } $('mv').close(); route(); };
$('rel').onclick = () => related(); $('ret').onclick = comeBack; $('rx').onclick = () => $('rels').close(); $('rels').onclick = e => { if (e.target === $('rels')) $('rels').close(); }; $('fls').onclick = () => go('flags'); $('flag').onclick = () => { setG(cur.id, !flagd(cur)); flagb(); };
$('show').onclick = () => to(cur.op ? st.length : 0); $('hintb').onclick = () => { hint = true; panel(); wake(); }; $('know').onclick = () => mark(1); $('next').onclick = () => to(step + 1); $('prev').onclick = () => to(step - 1); $('again').onclick = () => to(flat ? st.length : step); $('yes').onclick = $('yes2').onclick = () => mark(1); $('no').onclick = $('no2').onclick = () => mark(2); $('rest').onclick = () => to(1); $('redo').onclick = () => { hint = false; chose = -1; rev.clear(); vis.clear(); to(-1); }; $('blind').onclick = () => { blind = !blind; rev.clear(); panel(); wake(); }; $('more').onclick = () => { pan = pan >= panMax - .05 ? 0 : Math.min(panMax, pan + 2); wake(); };
addEventListener('keydown', e => { const k = e.key, act = k === 'Enter' || k === ' '; if (act && e.target.dataset?.j) { e.preventDefault(); return e.target.click(); } if (mode !== 'q' || document.querySelector('dialog[open]') || e.target.matches('input,textarea')) return; if (k === 'ArrowLeft') to(step + 1); else if (k === 'ArrowRight') to(step - 1); else if (act && e.target.dataset?.s && e.target.tagName !== 'BUTTON') { e.preventDefault(); to(+e.target.dataset.s); } });
const pts = new Map(); let gap = 0, moved = 0;
stage.addEventListener('pointerdown', e => { if (e.target.closest('button') || mode === 'home') return; pts.set(e.pointerId, [e.clientX, e.clientY]); stage.setPointerCapture(e.pointerId); gap = 0; moved = 0; });
stage.addEventListener('pointermove', e => { const p = pts.get(e.pointerId); if (!p) return; const q = [e.clientX, e.clientY]; pts.set(e.pointerId, q); moved += Math.hypot(q[0] - p[0], q[1] - p[1]); if (moved < 6) return; if (fig) { if (pts.size === 1) fig.drag(q[0] - p[0], q[1] - p[1]); else { const [a, b] = [...pts.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap) fig.scale(gap / g, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); gap = g; } return; } user = true; if (pts.size === 1) { orb.az -= (q[0] - p[0]) * .45; if (panMax && !single()) { pan = clamp(pan - (q[1] - p[1]) / 90, 0, panMax); } else orb.el += (q[1] - p[1]) * .3; } else { const [a, b] = [...pts.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap) zoom = clamp(zoom * gap / g, .35, 1.7); gap = g; } wake(); });
for (const k of ['pointerup', 'pointercancel']) stage.addEventListener(k, e => { if (fig && k === 'pointerup' && pts.has(e.pointerId) && moved < 6 && step >= st.length) { const P = fig.at(e.clientX, e.clientY), i = st.findIndex(s => P.includes((s.it.x.f || '').replace(/^\w+:|@.*/g, ''))); if (i >= 0) to(i); } else if (k === 'pointerup' && pts.has(e.pointerId) && moved < 6 && mode === 'q' && VP && step >= st.length) { const r = stage.getBoundingClientRect(), X = e.clientX - r.left, Y = e.clientY - r.top; let best = null, bd = 90; st.forEach((s, i) => { const a = pr(add(s.p, [0, 1, 0])), d = Math.hypot(a[0] - X, a[1] - Y); if (d < bd) { bd = d; best = i; } }); if (best != null) to(best); } pts.delete(e.pointerId); gap = 0; });
stage.addEventListener('wheel', e => { if (mode !== 'q') return; e.preventDefault(); if (fig) return fig.scale(Math.exp(e.deltaY * .001), e.clientX, e.clientY); user = true; zoom = clamp(zoom * Math.exp(e.deltaY * .001), .35, 1.7); wake(); }, { passive: false });
let sz = 0; const ro = new ResizeObserver(() => { if (fig) return fig.fit(); const k = Math.round(aspect() * 10); if (cur && k !== sz) { sz = k; layout(); view = null; } wake(); }); ro.observe(stage); cv.addEventListener('regl', () => { free(true); wake(); }); // a phone may take the graphics memory away while the page is in the background: everything is built again
document.addEventListener('visibilitychange', () => { wake(); if (!document.hidden) setTimeout(() => { if (R3?.lost() && !document.hidden) location.reload(); }, 2500); }); addEventListener('hashchange', route);
/* ---------- how much of the screen the models get, against the question (remembered apart for tall and wide screens) ---------- */
{ const H = $('split'), wide = matchMedia('(min-width:900px) and (orientation:landscape),(orientation:landscape) and (max-height:520px)'), STEPS = [0, .3, .5, .62, .72], A = $('app');
  let S = {}; try { S = JSON.parse(localStorage.getItem('wbsplit')) || {}; } catch {}
  const key = () => wide.matches ? 'l' : 'p', size = e => wide.matches ? e.offsetWidth : e.offsetHeight, now = () => size(stage) / Math.max(1, size(stage) + size($('pan')));
  const apply = () => { const v = S[key()], on = typeof v === 'number'; document.body.classList.toggle('sp', on); document.body.classList.toggle('sp0', v === 0); if (on) { A.style.setProperty('--sa', v + 'fr'); A.style.setProperty('--sb', 1 - v + 'fr'); } };
  const set = v => { S[key()] = v < .14 ? 0 : Math.min(.72, Math.round(v * 100) / 100); apply(); try { localStorage.setItem('wbsplit', JSON.stringify(S)); } catch {} };
  // left or up: the handle goes that way and the question grows; right or down: the models grow
  const step = d => { const v = now(), n = d > 0 ? STEPS.find(x => x > v + .04) : [...STEPS].reverse().find(x => x < v - .04); if (n != null) set(n); };
  const at = e => { const r = A.getBoundingClientRect(), P = $('pan').getBoundingClientRect(), Q = $('qbar').getBoundingClientRect(); return wide.matches ? (e.clientX - r.left) / r.width : (e.clientY - Q.bottom) / Math.max(1, P.bottom - Q.bottom); };
  let p = null, drag = false;
  H.addEventListener('pointerdown', e => { p = { x: e.clientX, y: e.clientY, b: e.target.closest('button') }; drag = false; H.setPointerCapture(e.pointerId); e.preventDefault(); });
  H.addEventListener('pointermove', e => { if (!p) return; if (!drag && Math.hypot(e.clientX - p.x, e.clientY - p.y) < 8) return; drag = true; set(at(e)); });
  H.addEventListener('pointerup', () => { if (p && !drag && p.b) step(p.b === H.firstElementChild ? -1 : 1); p = null; });
  H.addEventListener('pointercancel', () => p = null);
  H.addEventListener('click', e => { const b = e.target.closest('button'); if (b && !e.detail) step(b === H.firstElementChild ? -1 : 1); }); // keyboard
  wide.addEventListener('change', apply); apply();
}

if (!R3) $('nogl').hidden = false;
if (!put('wbtry', '1')) { $('nosave').hidden = false; }
route();
window.wq = { SUBS, merge, readCode, code, readSave, openSub, get sub() { return sub; }, get save() { return save; }, get mode() { return mode; }, get Q() { return Q; }, get st() { return st; }, get cur() { return cur; }, get scene() { return scene; }, to, snap(k) { step = k; if (st[k]?.it.x.r) vis.add(st[k].it.s[0]); t0 = -1e6; until = 0; user = false; panel(); if (!flat) { view = focus(); draw(); } }, frame(ms) { t0 = now() - ms; view = focus(); draw(); }, setHint() { hint = true; panel(); draw(); }, stop() { until = 0; if (raf) cancelAnimationFrame(raf); raf = 0; } };
}

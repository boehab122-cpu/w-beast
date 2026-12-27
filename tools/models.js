// node tools/models.js          -> names of all models, set by set
// node tools/models.js --check  -> every model named in the question files must exist (tools/release.py runs this)
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..') + '/', rd = f => fs.readFileSync(root + f, 'utf8');
globalThis.window = globalThis; globalThis.document = { getElementById() { return null; }, addEventListener() {} };
const app = rd('app.js'), subs = [...app.matchAll(/^  (\w\w): \{.*?\bq: '([^']+)'.*?\bjs: \[([^\]]*)\]/gm)].map(m => ({ s: m[1], q: m[2], js: [...m[3].matchAll(/'([^']+)'/g)].map(x => x[1]) }));
const load = js => new Function(['engine.js', 'womb.js', 'props.js', 'bodies.js', 'extra.js', ...js].map(rd).join('\n;\n') + '\n;return {PR,SETS,MOM,NEW,WS,HERO,FONT,MV:typeof MV==="undefined"?{}:MV,FIG:globalThis.FIG}')();
let bad = 0;
for (const S of subs) {
  const M = load(S.js), sets = { ...M.SETS, B: M.MOM, N: M.NEW, W: M.WS, Y: Object.fromEntries(Object.entries(M.MV).filter(([, v]) => v.K)) }; // Y: the moving scenes of mv.js
  if (!process.argv.includes('--check')) { console.log(`\n=== ${S.s}\nPR: ${Object.keys(M.PR).join(' ')}`); for (const k in sets) console.log(`${k}: ${Object.keys(sets[k]).join(' ')}`); continue; }
  const check = (id, v) => v.split(/[~&](?=[A-Za-z#])/).forEach(t => {
    const h = t.indexOf('#'), txt = h < 0 ? '' : t.slice(h + 1); for (const c of txt) if (c !== '_' && !(c in M.FONT) && !(c.toUpperCase() in M.FONT)) { bad++; console.log(`${S.s} ${id}: no 3D letter for "${c}" in ${t}`); }
    (h < 0 ? t : t.slice(0, h)).split('+').filter(Boolean).forEach(a => { const m = /^([A-Z])\.([A-Za-z0-9]+)(?:\.(\w+))?$/.exec(a), ok = m && a !== 'P.count' ? sets[m[1]] && m[2] in sets[m[1]] : a in M.PR; if (!ok) { bad++; console.log(`${S.s} ${id}: no model called ${a}`); } });
  });
  for (const q of JSON.parse(rd(S.q))) { if (q.sc) check(q.id, q.sc); for (const e of q.it) (e.v || []).forEach(v => check(q.id, v)); if (q.fig) for (const f of [q.f0 || 'all', ...q.it.filter(e => !e.h).map(e => e.f || '')]) { const m = /^(?:(\w+):)?(\w+)(?:@-?[\d.]+)?$/.exec(f); if (!m || !M.FIG?.has(m[1] || q.fig) || !(m[2] in M.FIG.parts)) { bad++; console.log(`${S.s} ${q.id}: the chart has no part called ${f}`); } } if (q.mn && !(q.mn in M.HERO)) { bad++; console.log(`${S.s} ${q.id}: the mnemonic ${q.mn} has no object`); } }
}
if (process.argv.includes('--check')) { console.log(bad ? bad + ' problems' : 'all models exist'); process.exit(bad ? 1 : 0); }

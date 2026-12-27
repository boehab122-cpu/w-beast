// Models added for the doctor's confirmed questions.
{
const BO = 'S:.85,bs:0,ps:.8,liq:.1,cord:0,cxo:1,eff:1,vg:1|';
Object.assign(WS, {
  piper: BO + 'breechout:-.5|piperf', prague: BO + 'breechoutback|pragueh', spinhead: BO + 'breechoutback|spinh', armsup: BO + 'breechoutup|pull', nucharm: BO + 'breechoutone|napearm', nucharmfix: BO + 'breechoutone|napearm:1', burns: BO + 'breechoutswing',
});
Object.assign(WX, {
  piperf(b, t, E, g) { b.at([0, E.bot - 1.75 + .35 * g, .5], { s: 1.15 }, () => PR.forceps(b)); },
  breechoutback(b, t, E, g) { baby(b, { p: [0, E.bot - .3, .1], s: .95, rot: 180, yaw: -90, straight: 1, foot: 0, up: 0 }); },
  pragueh(b, t, E, g) { hand(b, [-.5, E.bot - .35, .5], [.5, .1, -.6], [.6, .3, .7], 'grip', 1.1, [-.7, -.4, .5], 0); hand(b, [.3, E.bot - 1.3, .45], [-.5, .4, -.5], [-.5, -.2, -.8], 'grip', 1.1, [.6, -.6, .3]); b.arrow(curve([[.6, E.bot - 1.3, .55], [.85, E.bot - .7, .75], [.7, E.bot - .1, .85]], 12), .055, C.navy); },
  spinh(b, t, E, g) { b.arrow(ring([0, E.bot - .35, .1], .62, 26, 'y', .5).slice(2, 20), .05, C.navy); },
  breechoutup(b, t, E, g) { baby(b, { p: [0, E.bot - .45, .1], s: .95, rot: 180, yaw: 90, straight: 1, up: 1 }); },
  breechoutone(b, t, E, g) { baby(b, { p: [0, E.bot - .4, .1], s: .95, rot: 180, yaw: 90, straight: 1, noarm: 1 }); },
  napearm(b, t, E, g, fix) { const y = E.bot - .05, a = fix ? g : 0, R = (p, q) => mixv(p, q, a); b.cap([.2, y - .22, .2], R([.42, y + .16, .28], [.4, y - .1, .42]), .08, .065, C.skin2); b.cap(R([.42, y + .16, .28], [.4, y - .1, .42]), R([-.2, y + .1, .36], [.05, y + .14, .55]), .065, .05, C.skin2); b.sph(R([-.24, y + .1, .36], [.02, y + .16, .56]), .07, C.skin2, 10, 8); if (fix) b.arrow(ring([0, y - .45, .1], .66, 26, 'y', .52).slice(2, 20).reverse(), .05, C.leaf); else b.at([-.62, y + .1, .35], { s: .3 }, () => PR.cross(b)); },
  breechoutswing(b, t, E, g) { const o = [0, E.bot + .1, .1]; b.at(o, { rx: -150 * g }, () => baby(b, { p: [0, -.55, 0], s: .92, rot: 180, yaw: 90, straight: 1 })); b.arrow(curve([[.6, o[1] - 1.5, .3], [.75, o[1] - 1.0, 1.0], [.7, o[1] - .1, 1.35]], 14), .055, C.navy); },
});
const slab = (b, x, w) => b.ell([x, .2, 0], [w, .16, .4], C.plac, 26, 12), kid = (b, x) => b.at([x, .82, .02], { s: .3 }, () => baby(b, { rot: 150, yaw: x < 0 ? -40 : -140 }));
const sacs = (b, y0) => { for (const s of [-1, 1]) b.tube(curve([[s * .06, y0, 0], [s * .1, 1.2, 0], [s * .5, 1.42, 0], [s * .92, 1.0, 0], [s * .85, .35, 0]], 26), .035, C.water, 8); };
const armp = (b, p, k = .1) => { for (let i = 0; i < p.length - 1; i++) b.cap(p[i], p[i + 1], k - i * .018, k - .018 - i * .012, C.skin); };
Object.assign(PR, {
  lambda: b => { slab(b, 0, .98); sacs(b, .6); b.ext([[-.34, .28], [.34, .28], [.05, .82], [-.05, .82]], .3, C.plac); b.tube([[-.035, .8, 0], [-.03, 1.35, 0]], .04, C.water, 8); b.tube([[.035, .8, 0], [.03, 1.35, 0]], .04, C.cream, 8); kid(b, -.48); kid(b, .48); b.tube([[-.42, .36, .3], [0, .95, .3], [.42, .36, .3]], .035, C.yellow, 8); },
  tsign: b => { slab(b, 0, .98); sacs(b, .36); b.cap([0, .34, 0], [0, 1.38, 0], .018, .018, C.water); kid(b, -.46); kid(b, .46); b.tube([[-.4, .4, .3], [.4, .4, .3]], .035, C.yellow, 8); b.tube([[0, .4, .3], [0, .95, .3]], .035, C.yellow, 8); },
  septos: b => { b.tube(ring([0, .75, 0], .78, 40, 'z', .62), .05, C.pink, 8, true); b.cap([0, .16, 0], [0, .58, 0], .035, .035, C.water); b.cap([0, .92, 0], [0, 1.34, 0], .035, .035, C.water); b.arrow([[.5, .75, .1], [-.42, .75, .1]], .07, C.blue); b.at([-.42, .32, 0], { s: .3 }, () => baby(b, { rot: 160, yaw: -40 })); b.at([.42, .42, 0], { s: .36 }, () => baby(b, { rot: 160, yaw: -140 })); b.cap([.75, 1.55, .3], [.03, .78, .05], .03, .01, C.steel); },
  dermoid: b => b.at([0, .3, .1], { rx: 48 }, () => { b.lathe([[0, .08], [.45, .14], [.72, .45], [.76, .72], [.7, .74], [.64, .46], [.4, .24], [0, .18]], C.pink, 30, false); b.ell([0, .5, 0], [.62, .2, .6], C.yellow, 24, 10); for (let i = 0; i < 9; i++) { const a = i * .7; b.tube(curve([[Math.cos(a) * .2, .6, Math.sin(a) * .2], [Math.cos(a + .6) * .45, .85 + (i % 3) * .1, Math.sin(a + .6) * .35], [Math.cos(a + 1.3) * .3, .75 + (i % 2) * .3, Math.sin(a + 1.3) * .4]], 10), .022, C.hair, 5); } for (const [x, z, r] of [[-.3, .32, -20], [.05, .42, 8], [.36, .28, 24]]) b.at([x, .62, z], { s: .24, rz: r }, () => PR.tooth(b)); }),
  oddi: b => { b.tube(ring([0, .75, 0], .42, 30, 'y', .42), .13, C.muscle, 12, true); b.tube([[-.32, 1.5, 0], [-.18, 1.15, 0], [-.02, .8, 0]], .11, C.leaf, 10); b.tube([[.5, 1.45, 0], [.22, 1.12, 0], [.04, .85, 0]], .09, C.gold, 10); b.arrow([[0, .78, .1], [0, .08, .1]], .08, C.leaf); },
  cxbleed: b => { b.ell([0, .8, -.05], [.68, .62, .28], C.pink, 28, 16); b.ell([0, .8, .2], [.16, .06, .06], C.dark, 14, 8); for (let i = 0; i < 7; i++) b.sph([.16 + (i % 3) * .13, .98 + (i % 2) * .12 - (i > 4 ? .22 : 0), .2], .1, i % 2 ? hex('#8c1c2c') : C.red, 9, 7); hand(b, [.95, 1.0, .5], [-1, 0, -.25], [0, 0, -1], 'point', .8, [1, -.2, .3]); [[.2, .5], [.02, .32], [.3, .18]].forEach(([x, y], i) => dropm(b, [x, y, .3], .3, i % 2 ? C.dark : C.blood)); },
  erb: b => { b.at([0, .15, 0], { s: 1 }, () => { b.sph([-.2, 1.1, 0], .27, C.skin); face(b, [-.2, 1.1, 0], .27, -1); b.ell([-.2, .5, 0], [.28, .4, .22], C.skin); armp(b, [[.05, .75, .05], [.18, .4, .08], [.2, .08, .05]]); b.cap([.2, .08, .05], [.12, .0, -.14], .05, .035, C.skin); b.arrow(ring([.18, .4, .05], .22, 20, 'y').slice(2, 15), .03, C.navy); }); b.text('C5-6', [.62, .95, 0], .28, C.red, .13); },
  klump: b => { b.at([0, .1, 0], { s: 1 }, () => { b.cap([-.1, 0, 0], [-.1, .62, 0], .17, .13, C.skin); b.ell([-.1, .8, .02], [.24, .24, .1], C.skin); for (let i = 0; i < 4; i++) { const x = -.28 + i * .12; b.cap([x, .96, .02], [x, 1.2, .06], .05, .045, C.skin); b.cap([x, 1.2, .06], [x, 1.12, .24], .045, .04, C.skin); b.cap([x, 1.12, .24], [x, .98, .18], .04, .03, C.skin); } b.cap([.1, .8, .04], [.24, 1.0, .1], .05, .04, C.skin); }); b.text('C8-T1', [.62, .55, 0], .25, C.red, .13); },
});
Object.assign(SETS.G, {
  lcg: b => { plate2(b); axes(b); const p = [[-.85, -.45]]; [.42, .34, .28, .24, .2].forEach((d, i) => { const [x, y] = p[p.length - 1]; p.push([x + d, y]); p.push([x + d, y + .24]); }); for (let i = 0; i < p.length - 1; i++) b.cap([...p[i], .11], [...p[i + 1], .11], .045, .045, C.leaf, C.leaf, 8, 3); },
  arrest: b => { plate2(b); axes(b); b.tube(curve([[-.9, -.45, .11], [-.5, -.3, .11], [-.2, .12, .11]], 16), .05, C.leaf, 8); b.cap([-.2, .14, .11], [.8, .14, .11], .055, .055, C.red); b.text('6', [-.2, .25, .12], .26, C.red, .13); for (const x of [.1, .4, .7]) b.cap([x, .04, .13], [x, .24, .13], .025, .025, C.ink2); },
});
HERO.HELPERR = HERO.HELPER;
}

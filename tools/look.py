#!/usr/bin/env python3
"""See the site as a reader sees it, before publishing.
python3 tools/look.py out.jpg 390x844 "oo" "oo/c-IN" "oo/q-T4" "oo/q-T4@1" "oo/q-T4@end"      screens side by side; @k = opened at that step
python3 tools/look.py out.jpg 820x1180 dark "im/q-C6@end|document.getElementById('pts').scrollTop=9999"   dark colours, and a line of JavaScript after |
python3 tools/look.py stations out oo MD,IN3,T        every station of these chapters or questions as small pictures with their words: out1.jpg, out2.jpg …
A moving scene is shown at its end. Labels of a chart come late: add  |await new Promise(r=>setTimeout(r,2500))
Needs Python with Playwright and Pillow. The fonts from Google are not loaded here, so letters look a little different."""
import sys, os, io, re, json, threading, http.server
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
        def log_message(s, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return f'http://127.0.0.1:{srv.server_port}/'
def phone(p, W, H, scheme='light'):
    c = p.chromium.launch(args=ARGS).new_context(viewport={'width': W, 'height': H}, color_scheme=scheme, service_workers='block'); c.route('**/fonts.g*/**', lambda r: r.abort()); g = c.new_page(); g.on('pageerror', lambda e: print('ERROR', str(e)[:300])); return g
def go(g, u, h):
    g.goto(u + '?' + str(abs(hash(h)) % 99999) + '#' + h, wait_until='domcontentloaded'); g.wait_for_function("window.wq && (!location.hash || location.hash === '#' || wq.sub)", timeout=30000); g.wait_for_timeout(250)
def screens(out, W, H, L, scheme):
    I = []
    with sync_playwright() as p:
        g = phone(p, W, H, scheme); u = serve()
        for a in L:
            h, _, js = a.partition('|'); h, _, k = h.partition('@'); go(g, u, h)
            if k: js = f"wq.stop(); wq.snap({'wq.st.length' if k == 'end' else k}); " + js
            if js: g.evaluate('async () => { ' + js + ' }'); g.wait_for_timeout(120)
            I.append(Image.open(io.BytesIO(g.screenshot(type='png'))).convert('RGB'))
    o = Image.new('RGB', (sum(i.width for i in I) + 10 * (len(I) - 1), I[0].height), '#888'); x = 0
    for i in I: o.paste(i, (x, 0)); x += i.width + 10
    o.save(out, quality=88); print(out, o.size)
def stations(out, sub, want, cols=6, per=42):
    W, H, w, h, th = 390, 352, 242, 218, 46; I = []; n = 1; f = '/usr/share/fonts/truetype/dejavu/DejaVuSans'; F, FB = ImageFont.truetype(f + '.ttf', 11), ImageFont.truetype(f + '-Bold.ttf', 11)
    def flush():
        nonlocal n
        o = Image.new('RGB', (cols * (w + 4), ((len(I) + cols - 1) // cols) * (h + th + 4)), '#666')
        for k, m in enumerate(I): o.paste(m, ((k % cols) * (w + 4), (k // cols) * (h + th + 4)))
        o.save(f'{out}{n}.jpg', quality=82); print(f'{out}{n}.jpg', o.size); I.clear(); n += 1
    with sync_playwright() as p:
        g = phone(p, W, H + 300); go(g, serve(), sub); g.add_style_tag(content=f'body[data-v=q] #app{{grid-template-rows:0 {H}px minmax(0,1fr)!important}}#qbar{{height:0!important;padding:0!important;overflow:hidden}}')
        for i in g.evaluate('W => wq.Q.filter(q => (W.includes(q.id) || W.includes(q.c || q.id[0])) && q.it.some(x => x.v)).map(q => q.id)', want):
            g.evaluate(f"location.hash = '{sub}/q-{i}'"); g.wait_for_function(f"wq.cur?.id === '{i}'")
            for k, t in enumerate(g.evaluate("wq.st.map(s => (s.it.x.t || s.it.x.r).join(' | ').replace(/\\*\\*|==|~~/g, ''))")):
                g.evaluate(f'wq.stop(); wq.snap({k})'); o = Image.new('RGB', (w, h + th), 'white'); o.paste(Image.open(io.BytesIO(g.locator('#stage').screenshot(type='jpeg', quality=90))).convert('RGB').resize((w, h), Image.LANCZOS), (0, 0)); d = ImageDraw.Draw(o); d.text((3, h + 1), f'{i}.{k}', fill=(190, 0, 60), font=FB); L, cur = [], ' ' * 16
                for x in t.split():
                    if d.textlength(cur + ' ' + x, font=F) > w - 8: L.append(cur); cur = x
                    else: cur += ' ' + x
                for j, l in enumerate((L + [cur])[:3]): d.text((3, h + 1 + j * 14), l, fill=(20, 20, 40), font=F)
                I.append(o); len(I) == per and flush()
    if I: flush()
if __name__ == '__main__':
    A = sys.argv[1:]
    if len(A) < 3: sys.exit(__doc__)
    if A[0] == 'stations': stations(A[1], A[2], A[3].split(','))
    else: screens(A[0], *map(int, A[1].split('x')), [a for a in A[2:] if a != 'dark'], 'dark' if 'dark' in A else 'light')

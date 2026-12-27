#!/usr/bin/env python3
"""python3 tools/art.py oo       draws art-oo.png, the picture on a subject's card, with the site's own models. A new subject: add its scene to SCENES."""
import sys, os, io, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look import ROOT, ARGS, serve
from playwright.sync_api import sync_playwright
from PIL import Image
# model, x, y, z, size, turn · then: how wide the view is, its centre (y, x), and how high the eye is in degrees
SCENES = {'oo': ([['Y.leo2', 0, -.1, .1, 1.25, 0], ['stopwatch', -.98, .78, -1.35, .6, .2], ['doctor', .72, .4, -1.5, .92, -.2]], 4.3, 1.05, .1, 38)}
JS = '''([list,sp,yc,xc,el0,W,H])=>{cv.width=W;cv.height=H;const as=W/H,f=1/Math.tan(11*D),dist=sp/2*f,el=el0*D,az=-6*D,d=[Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)],eye=add([xc,yc,0],mul(d,dist)),x=norm(cross([0,1,0],d)),y=cross(d,x),nr=Math.max(1,dist-14),fr=dist+14,V=[x[0],y[0],d[0],0,x[1],y[1],d[1],0,x[2],y[2],d[2],0,-dot(x,eye),-dot(y,eye),-dot(d,eye),1],P=[f/as,0,0,0,0,f,0,0,0,0,(fr+nr)/(nr-fr),-1,0,0,2*fr*nr/(nr-fr),0],VP=mulm(P,V),L=[];
 for(const [t,X,Y,Z,s,r] of list) parts(visual(t),1,0).forEach(o=>L.push({g:o.g,m:mulm(mt(X,Y,Z,s,r||0),o.l),t:o.t,al:o.al,ol:o.ol,pre:o.pre,top:o.top}));
 R.draw(VP,eye,norm(add(add(mul(d,.7),mul(y,.75)),mul(x,-.4))),L,[.17,.13,.22]);return cv.toDataURL('image/png')}'''
s = sys.argv[1]; scene = SCENES[s]; app = open(ROOT + '/app.js').read(); page = ROOT + '/tools/_sheet.html'
open(page, 'w').write(open(ROOT + '/tools/sheet.html').read().replace('/*PARTS*/', app[app.index('const PG = new Map()'):app.index('/* ---------- question scene')]))
try:
    with sync_playwright() as p:
        g = p.chromium.launch(args=ARGS).new_page(viewport={'width': 1000, 'height': 800}); g.on('pageerror', lambda e: print('ERROR', e)); g.goto(serve() + 'tools/_sheet.html'); d = g.evaluate(JS, [*scene, 1440, 1200])
    im = Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'); im = im.crop(im.getbbox()); k = min(356 / im.width, 296 / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    o = Image.new('RGBA', (360, 300), (0, 0, 0, 0)); o.paste(im, ((360 - im.width) // 2, (300 - im.height) // 2)); o.save(f'{ROOT}/art-{s}.png'); print(f'art-{s}.png')
finally: os.remove(page)

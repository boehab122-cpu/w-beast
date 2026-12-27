#!/usr/bin/env python3
"""Pictures of models, to look at them before using them:
python3 tools/sheet.py out.jpg H.mi A.copd "rx.r+dilat#ACEI" F.smoker"""
import sys,os,threading,http.server
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=os.path.join(ROOT,'tools/')
app=open(ROOT+'/app.js').read();page=T+'_sheet.html'
open(page,'w').write(open(T+'sheet.html').read().replace('/*PARTS*/',app[app.index('const PG = new Map()'):app.index('/* ---------- question scene')]))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1500,'height':1000});g.on('pageerror',lambda e:print('error',str(e)[:300]))
        g.goto(f'http://127.0.0.1:{srv.server_port}/tools/_sheet.html');k=sys.argv[2:];bad=g.evaluate('([t,c])=>sheet(t,c)',[k,max(3,round((len(k)*1.7)**.5))])
        if bad: print('not drawn:',bad)
        g.screenshot(path=sys.argv[1],type='jpeg',quality=85);b.close()
finally: os.remove(page)

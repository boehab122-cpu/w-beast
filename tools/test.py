#!/usr/bin/env python3
"""python3 tools/test.py            opens every question at every step on a phone size, then checks that progress survives an update
python3 tools/test.py oo 820x1180 dark     one subject, another size, dark colours
python3 tools/test.py features            only the buttons, filters, links and codes
python3 tools/test.py update OLDFOLDER     only the update check: OLDFOLDER holds the version people have now
Needs Python with Playwright and its Chromium. The fonts and the internet are not needed."""
import sys, os, re, json, time, threading, http.server, tempfile, shutil, subprocess
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
class Site:
    """A small server whose folder can be swapped while the browser is open, like publishing a new version."""
    def __init__(s, folder):
        s.folder = folder; s.down = False; s.log = []; me = s
        class H(http.server.SimpleHTTPRequestHandler):
            def translate_path(h, p): return os.path.join(me.folder, p.split('?')[0].split('#')[0].removeprefix('/w-beast').lstrip('/') or 'index.html')
            def do_GET(h):
                me.log.append(h.path)
                if me.down: h.close_connection = True; return h.connection.close()
                super().do_GET()
            def log_message(h, *a): pass
        s.srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=s.srv.serve_forever, daemon=True).start(); s.url = f'http://127.0.0.1:{s.srv.server_port}/w-beast/'
CHECK = r'''async ([sub, ids]) => { const out = [], bad = (id, k, m) => out.push(`${id} step ${k}: ${m}`), box = e => e.getBoundingClientRect(), $ = i => document.getElementById(i);
  for (const id of ids) { location.hash = `${sub}/q-${id}`; for (let i = 0; i < 400 && wq.cur?.id !== id; i++) await new Promise(r => setTimeout(r, 5)); if (wq.cur?.id !== id) { bad(id, '-', 'did not open'); continue; } wq.stop(); const n = wq.st.length;
    for (let k = -1; k <= n; k++) { try { wq.snap(k); } catch (e) { bad(id, k, 'error ' + e.message); continue; } const S = box($('stage')), P = $('pts'), words = document.body.classList.contains('tx'), chart = document.body.classList.contains('chart');
      if (document.documentElement.scrollWidth > innerWidth) bad(id, k, 'page wider than the screen'); if (P.scrollWidth > P.clientWidth + 1) bad(id, k, 'answer wider than its panel'); if ($('qbar').scrollWidth > $('qbar').clientWidth + 1) bad(id, k, 'question bar too wide');
      if (!words && S.height < 150) bad(id, k, 'model area only ' + Math.round(S.height)); if (words && P.clientHeight < Math.min(200, innerHeight * .4)) bad(id, k, 'answer area only ' + P.clientHeight); if (chart && !$('fig').querySelector('svg')) bad(id, k, 'no chart'); if (!P.textContent.trim()) bad(id, k, 'empty answer');
      for (const c of P.querySelectorAll('.tr>span')) if (c.scrollWidth > c.clientWidth + 1) { bad(id, k, 'table word cut: ' + c.textContent.slice(0, 40)); break; }
      const L = chart ? [] : [...document.querySelectorAll('#tags .tag,#minis:not([hidden]) .mini,#pins:not([hidden]) .pin')].filter(e => e.style.display !== 'none' && e.style.visibility !== 'hidden' && e.offsetWidth).map(e => [e, box(e)]);
      for (const [e, b] of L) { if (b.left < S.left - 1 || b.right > S.right + 1 || b.top < S.top - 1 || b.bottom > S.bottom + 1) bad(id, k, 'label outside: ' + e.textContent.slice(0, 40)); if (e.scrollHeight > e.clientHeight + 3) bad(id, k, 'label cut: ' + e.textContent.slice(0, 60)); }
      if (k < n) for (let i = 0; i < L.length; i++) for (let j = 0; j < i; j++) { const a = L[i][1], b = L[j][1], w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top); if (w > 4 && h > 4) bad(id, k, `labels overlap ${Math.round(w)}x${Math.round(h)}: ${L[i][0].textContent.slice(0, 24)} / ${L[j][0].textContent.slice(0, 24)}`); } } }
  return out; }'''
def every(sub, W=390, H=844, scheme='light', only=None):
    site = Site(ROOT); err = []; t = time.time()
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); c = b.new_context(viewport={'width': W, 'height': H}, color_scheme=scheme, service_workers='block'); c.route('**/fonts.g*/**', lambda r: r.abort())
        g = c.new_page(); g.on('pageerror', lambda e: err.append('page error: ' + str(e)[:300])); g.on('console', lambda m: err.append('console: ' + m.text[:200]) if m.type == 'error' and 'fonts' not in m.text and 'ERR_FAILED' not in m.text else None)
        g.goto(site.url + '#' + sub); g.wait_for_function('window.wq && wq.sub'); ids = g.evaluate('wq.Q.map(q => q.id)'); ids = [i for i in ids if not only or re.match(only, i)]; out = []
        for k in range(0, len(ids), 20): out += g.evaluate(CHECK, [sub, ids[k:k + 20]])
        b.close()
    print(f'{sub} {W}x{H} {scheme}: {len(ids)} questions in {time.time() - t:.0f}s, {len(out)} problems, {len(err)} errors'); print('\n'.join(out[:150] + err[:20])); return not out and not err
def features():
    """The things readers use: filters, search, diagnosis only, flags, linked topics and the way back, codes between devices, two open tabs."""
    bad = []; say = lambda c, m: (print(('ok    ' if c else 'WRONG ') + m), None if c else bad.append(m)); site = Site(ROOT)
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); errs = []
        def phone():
            c = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); c.route('**/fonts.g*/**', lambda r: r.abort()); g = c.new_page(); g.on('pageerror', lambda e: errs.append(str(e)[:200])); return c, g
        c, g = phone(); at = lambda h, w: (g.evaluate(f"location.hash = '{h}'"), g.wait_for_function(w)); q = lambda i: at(('im/' if i[0] in 'ABNK' else SUB[0] + '/') + 'q-' + i, f"wq.cur?.id === '{i}'"); SUB = ['im']; n = lambda e: g.locator(e).count(); txt = lambda e: g.locator(e).first.inner_text()
        g.goto(site.url); g.wait_for_function('window.wq'); say(n('.sub') == 3, 'three subjects on the first page')
        g.click('.s-im .go'); g.wait_for_function("wq.mode === 'home' && wq.sub === 'im'"); all1 = n('.ch'); g.click('#hb [data-b=c]'); say(n('.ch') < all1 and 'Cases: Chest' not in txt('#chs') and 'Cases: Cardiology' in txt('#chs'), 'Cardiology only'); left = txt('#sum'); g.click('#hb [data-b=""]'); say('778' in txt('#sum') and '778' not in left, 'counts follow the branch: ' + left)
        g.fill('#find', 'hoards'); g.wait_for_timeout(50); r = n('#chs .row'); say(0 < r < 40, f'search HOARDS: {r} questions'); g.fill('#find', 'zzz'); say('مفيش' in txt('#chs'), 'search with no result says so'); g.fill('#find', '')
        g.click('#hf [data-f=fin]'); g.click('[data-c=A]'); g.wait_for_function("wq.mode === 'ch'"); say('Asked in the Final' in txt('#ql h2') and n('#ql .row') < 46, f'Final filter in chest cases: {n("#ql .row")} cases'); g.click('#cf [data-f=all]'); say(n('#ql .row') == 46 and n('#ql h2') == 4, 'all 46 chest cases in 4 groups'); names = txt('#ql').lower(); say('diagnosis' not in names, 'the list does not give the diagnosis away')
        g.click('#dx'); first = g.locator('#ql [data-q]').first.get_attribute('data-q'); g.locator('#ql [data-q]').first.click(); g.wait_for_function(f"wq.cur?.id === '{first}'"); say(g.locator('#rel').is_hidden(), 'before the answer nothing shows the topic'); say(n('#qh mark') == 0, 'clue words are not marked yet'); g.click('#show'); say(g.locator('#rest').is_visible() and g.locator('#yes2').is_visible() and n('.cq') == 1 and n('#qh mark') > 0, 'diagnosis only: the answer, then next case or the rest'); g.click('#yes2'); g.wait_for_function(f"wq.cur && wq.cur.id !== '{first}'"); say(g.evaluate(f"wq.save.k['{first}'] === 1 && wq.cur.c === 'A'"), 'known, and the next chest case opened'); g.click('#show'); g.click('#rest'); say(n('.cq') >= 2 and g.evaluate('wq.save.dx') == 1, 'the rest of the case opens too'); g.click('#back'); g.wait_for_function("wq.mode === 'ch'"); g.click('#dx'); say(not g.evaluate('wq.save.dx'), 'diagnosis only is off again')
        case = g.evaluate("wq.Q.find(q => q.rf && q.it.length > 2).id"); q(case); g.click('#show'); g.evaluate('wq.to(wq.st.length)'); rf = n('.rf .jl'); say(rf > 0, f'end of the case: {rf} links to the written questions'); t = g.locator('.rf .jl').first.get_attribute('data-j'); g.locator('.rf .jl').first.click(); g.wait_for_function(f"wq.cur?.id === '{t}'"); say(g.locator('#ret').is_visible(), 'the way back is there'); g.click('#ret'); g.wait_for_function(f"wq.cur?.id === '{case}'"); say(n('.cq') >= 3 and n('.rf') == 1, 'back to the same point of the case')
        q('C6'); g.click('#rel'); g.wait_for_selector('#rels[open]'); k = n('#rl .row'); g.locator('#rl [data-q]').first.click(); g.wait_for_function("wq.cur?.id !== 'C6'"); g.click('#know'); g.wait_for_timeout(80); g.click('#ret'); g.wait_for_function("wq.cur?.id === 'C6'"); say(True, f'linked topic: {k} questions, and back')
        for i in ('C6', 'V10', 'A9', 'B2'): q(i); g.click('#flag')
        at('im/flags', "wq.mode === 'fl'"); say(n('#ql .fd') == 4 and txt('#ql .fd b') == '1', 'flags are grouped by chapter'); g.locator('#ql .fd summary').first.click(); say(g.locator('#ql .fd [data-q]').first.is_visible(), 'a chapter opens inside the flags page')
        q('V10'); say(n('#pts .hc') > 5, 'comparison: names shown, answers hidden'); h = n('#pts .hc'); g.locator('#pts .hc').first.click(); say(n('#pts .hc') == h - 1, 'one cell opens alone'); g.click('#show'); g.evaluate('wq.to(wq.st.length)'); say(n('#pts .hc') == 0, 'all answers at the end'); g.click('#blind'); say(n('#pts .hc') > 5, 'and hidden again for revision'); g.click('#blind')
        SUB[0] = 'ob'; at('ob', "wq.sub === 'ob' && wq.mode === 'home'"); say('0' in txt('#sum') and g.locator('#hb').is_hidden(), 'obstetrics has its own progress and no branches'); say(n('.ch') == 13, '13 obstetrics chapters'); g.click('#hf [data-f=star]'); say('/' in txt('.ch .cc'), 'the doctor star filter works'); g.click('#hf [data-f=all]')
        at('ob/q-C5', "wq.sub === 'ob' && wq.cur?.id === 'C5'"); g.click('#know'); at('ob/q-D7', "wq.cur?.id === 'D7'"); g.click('#flag'); at('ob/q-Q3', "wq.cur?.id === 'Q3'"); g.click('#show'); g.evaluate('wq.to(wq.st.length)'); g.click('#no')
        # the OSCE subject: words only, a chart, a moving scene, its own filters and progress
        at('oo', "wq.sub === 'oo' && wq.mode === 'home'"); say('322' in txt('#sum') and n('.ch') == 30, f'OSCE: {n(".ch")} chapters, its own progress'); g.click('#hb [data-b=mo]'); say('22' in txt('#sum') and n('.ch') == 3, 'the Models option shows only its own three lists'); g.click('[data-c=IN]'); g.wait_for_function("wq.mode === 'ch'"); say('ventouse' in txt('.ld') and n('#ql .row') == 9, 'instruments: what to say, and 9 questions'); g.locator('.ld .jl').first.click(); g.wait_for_function("wq.cur?.id === 'X2'"); at('oo/q-IN1', "wq.cur?.id === 'IN1'"); g.wait_for_timeout(500); say('سمّي' in txt('#pts') and txt('#qn') == 'Q1' and g.locator('#tags .tag:visible').count() == 0, 'the instruments stand there without their names'); at('oo', "wq.mode === 'home'"); g.click('#hb [data-b=op]'); g.click('#hf [data-f=hot]'); say(n('.ch:not([disabled])') < 10 and n('.ch') < 30, 'station type and asked-again filters work together'); g.click('#hb [data-b=""]'); g.click('#hf [data-f=all]'); SUB[0] = 'oo'; qq = lambda i: at('oo/q-' + i, f"wq.cur?.id === '{i}'")
        qq('Y7'); say(g.locator('#stage').is_hidden() and n('#pts .hc') == 8, 'history question: words only, answers hidden'); g.locator('#pts .hc').nth(3).click(); say(n('#pts .hc') == 7, 'one of them opens alone'); g.click('#again'); say(n('#pts .hc') == 0 and g.locator('#yes').is_visible(), 'or all of them at once'); g.click('#yes'); g.wait_for_function("wq.cur?.id === 'Y8'"); say(g.evaluate("wq.save.k.Y7") == 1, 'known, next question')
        qq('Z12'); say(g.locator('#fig svg').is_visible(), 'the partogram shows with the question'); g.click('#show'); g.wait_for_timeout(900); v0 = g.locator('#fig svg').get_attribute('viewBox'); g.click('#next'); g.click('#next'); g.wait_for_timeout(1200); v1 = g.locator('#fig svg').get_attribute('viewBox'); say(v0 != v1, 'the chart moves to the line in question'); bb = g.locator('#stage').bounding_box(); g.mouse.move(200, bb['y'] + 100); g.mouse.down(); g.mouse.move(150, bb['y'] + 60, steps=4); g.mouse.up(); say(g.locator('#fig svg').get_attribute('viewBox') != v1, 'and it can be dragged'); far = lambda: [g.mouse.move(200, bb['y'] + 100), g.mouse.down(), g.mouse.move(380, bb['y'] + 260, steps=6), g.mouse.up()]; far(); far(); far(); say(g.evaluate("(() => { const a = document.querySelector('#fig svg > rect:nth-of-type(3)').getBoundingClientRect(), s = document.getElementById('stage').getBoundingClientRect(); return a.left < s.left + 60 && a.top < s.top + 60 && a.right > s.left + 200 && a.bottom > s.top + 200; })()"), 'but not off the screen'); qq('Z16'); say(g.locator('#fig [data-h]:not(.off)').count() == 0 and g.evaluate("Math.max(...[...document.querySelectorAll('#fig [data-h]')].map(e => +getComputedStyle(e).opacity))") == 0, 'case 4 starts with an empty sheet'); g.click('#show'); g.click('#next'); say(g.locator('#fig [data-h]:not(.off)').count() > 5, 'and fills with the hours')
        qq('T4'); g.click('#show'); g.wait_for_timeout(300); one = g.locator('#pins .pin:visible').count(); g.wait_for_timeout(3500); say(one == 1 and g.locator('#pins .pin:visible').count() == 3, 'the manoeuvre moves and its labels come one after the other'); g.click('#flag'); qq('QR5'); g.click('#flag'); at('oo/flags', "wq.mode === 'fl'"); say(n('#ql .fd') == 2, 'its flags are grouped by chapter')
        # a phone takes the graphics memory away in the background and gives it back
        qq('T4'); g.click('#show'); g.evaluate('wq.to(2)'); g.wait_for_timeout(1500); pic = lambda: len(g.locator('#stage').screenshot(type='png')); p0 = pic(); g.evaluate("window.lose = document.getElementById('c').getContext('webgl').getExtension('WEBGL_lose_context'); lose.loseContext()"); g.wait_for_timeout(500); g.evaluate('lose.restoreContext()'); g.wait_for_timeout(1500); say(abs(pic() - p0) < p0 * .03, 'the models come back after the graphics memory was taken away')
        SUB[0] = 'ob'; g.evaluate("location.hash = '#q-C7'"); g.wait_for_function("wq.cur?.id === 'C7' && location.hash === '#ob/q-C7'"); say(True, 'links from the old site still open')
        code = g.evaluate('wq.code()'); boxes = g.evaluate("[localStorage.wq3d, localStorage['wq3d-im'], localStorage['wq3d-oo']]"); say(re.fullmatch(r'[A-Za-z0-9-]+', code) is not None, f'the code is letters and digits only ({len(code)} characters)')
        c2, g2 = phone(); g2.goto(site.url); g2.wait_for_function('window.wq'); g2.click('#land .mvb'); g2.fill('#mvi', code); g2.click('#mva'); g2.wait_for_timeout(150); n2 = g2.evaluate("[localStorage.wq3d, localStorage['wq3d-im'], localStorage['wq3d-oo']]")
        for x, y, s in zip(boxes, n2, ('ob', 'im', 'oo')): x, y = json.loads(x), json.loads(y); say({i: v for i, v in x['k'].items()} == y['k'] and [i for i, v in sorted(x['g'].items()) if v] == sorted(y['g']), f'the code carries {s}: {len(y["k"])} answers, {len(y["g"])} flags')
        ts = g2.evaluate('Date.now().toString(36)'); say(g2.evaluate(f"wq.readCode('OBS1-C1.C2_R3_-D1.D2-C2-{ts}')") == 5 and g2.evaluate("JSON.parse(localStorage.wq3d).k.C1 === 1"), 'a code from the old site still works'); say(g2.evaluate("wq.readCode('WB1-hello')") == -1, 'a broken code is refused')
        t2 = c.new_page(); t2.goto(site.url + '#ob/q-R1'); t2.wait_for_function("wq.cur?.id === 'R1'"); t2.click('#know'); g.wait_for_timeout(200); say(g.evaluate("wq.save.k.R1 === 1 && wq.save.k.C5 === 1"), 'two open tabs keep each other up to date')
        SUB[0] = 'ob'; at('ob', "wq.sub === 'ob' && wq.mode === 'home'"); g.click('#hf [data-f=b615]'); g.wait_for_timeout(80); L = g.evaluate("wq.Q.filter(q => q.src.includes('61.5')).length"); say(L == 55 and 'Exam' not in txt('#chs'), f'exam 61.5: {L} questions'); at('ob/c-Q', "wq.mode === 'ch'"); say(n('#ql .row') == 35, '35 MCQs of it'); g.click('#cf [data-f=all]')
        q('Q29'); say(n('.opt') == 5 and not g.locator('#stage').is_visible(), 'five choices, nothing given away'); g.click('[data-o="2"]'); g.wait_for_timeout(150); say(n('.opt.ok') == 1 and n('.opt.bad') == 1 and 'atony' in txt('.opt.ok') and g.locator('#stage').is_visible(), 'a wrong choice shows beside the right one'); g.click('#redo'); say(n('.opt') == 5 and n('.opt.bad') == 0, 'and again from the start'); g.click('[data-o="0"]'); say(n('.opt.ok') == 1 and n('.opt.bad') == 0, 'the right choice'); g.click('#yes'); g.wait_for_function("wq.cur?.id === 'Q30'"); say(n('.opt') == 5, 'the next one starts clean')
        say(not errs, 'no errors ' + '; '.join(errs[:3])); b.close()
    return not bad
def moving():
    """Getting in and out, the way a finger does it: the menu, the way back, and the swipe from the edge, which must never lead back into a question already left."""
    bad = []; say = lambda c, m: (print(('ok    ' if c else 'WRONG ') + m), None if c else bad.append(m)); site = Site(ROOT)
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); errs = []; c = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); c.route('**/fonts.g*/**', lambda r: r.abort()); g = c.new_page(); g.on('pageerror', lambda e: errs.append(str(e)[:200]))
        here = lambda: g.evaluate("[location.hash.slice(1), wq.mode, wq.cur?.id ?? null]"); mode = lambda m: g.wait_for_function(f"wq.mode === '{m}'"); on = lambda i: g.wait_for_function(f"wq.cur?.id === '{i}'"); shown = lambda e: g.locator(e).first.is_visible()
        def swipe(): h = here(); g.evaluate('history.back()'); g.wait_for_function('h => location.hash.slice(1) !== h', arg=h[0]); g.wait_for_timeout(120); return here()
        def pick(go, sub=None, open1=None):
            g.locator('.mnu:visible').first.click(); g.wait_for_selector('#menu[open]')
            if sub and not g.locator(f'[data-ms={sub}][aria-expanded=true]').count(): g.click(f'[data-ms={sub}]'); g.wait_for_selector(f'#ml [data-go="{sub}/c-C"]')
            if open1: g.click(f'[data-mc={open1}]')
            g.click(f'#menu [data-go="{go}"]'); g.wait_for_function("!document.getElementById('menu').open"); g.wait_for_timeout(150); return here()
        g.goto(site.url); g.wait_for_function('window.wq'); g.click('.s-ob .go'); mode('home'); g.click('[data-c=Q]'); mode('ch'); g.click('[data-q=Q2]'); on('Q2')
        for k in range(4): g.click('#know'); g.wait_for_timeout(60)
        say(here()[2] == 'Q6' and shown('#qbar .mnu') and shown('#back') and 'رجوع' in g.locator('#back').inner_text(), 'the menu and the way back stand in the question')
        say(swipe() == ['ob/c-Q', 'ch', None], 'after five questions one swipe leaves them'); g.evaluate("document.getElementById('chap').scrollTop = 9999"); g.wait_for_timeout(100); bb = g.locator('#chap .mnu').bounding_box(); say(bb['y'] >= 0 and bb['y'] < 60, 'the way out stays on the screen at the end of a long list')
        g.click('[data-q=Q20]'); on('Q20'); g.click('#back'); mode('ch'); g.wait_for_timeout(100); say(swipe() == ['ob', 'home', None], 'back button, then a swipe: the subject, not the question again')
        g.click('#cont'); on('Q20'); say(pick('ob/c-M') == ['ob/c-M', 'ch', None], 'from an MCQ straight to Management'); say(swipe() == ['ob', 'home', None], 'and out of it to the subject')
        g.click('#cont'); on('Q20'); say(pick('ob/q-M5', open1='M') == ['ob/q-M5', 'q', 'M5'], 'a question picked from the menu'); g.click('#back'); mode('ch'); say(here()[0] == 'ob/c-M', 'goes back to its own chapter')
        say(pick('im/c-R', 'im') == ['im/c-R', 'ch', None] and 'Causes' in g.locator('#ct').inner_text(), 'another subject, straight to a chapter of it'); g.click('#chb'); mode('home'); say(here()[0] == 'im', 'then its own first page'); say(pick('') == ['', 'land', None], 'and the main page')
        g.click('.s-ob .rs'); on('M5'); g.click('#back'); mode('ch'); say(swipe() == ['', 'land', None], 'opened from the main page: chapter, then main page')
        g.click('.s-oo .go'); mode('home'); g.click('#hb [data-b=mo]'); say(pick('oo/c-T')[1] == 'ch' and g.locator('#ql .row').count() == 6, 'a chapter picked from the menu is never empty because of a filter'); g.reload(); mode('ch'); g.click('#chb'); mode('home'); say(swipe()[0] == '', 'the way out survives a reload')
        g.click('.s-ob .go'); mode('home'); g.fill('#find', 'PPH'); g.wait_for_timeout(100); r = g.locator('#chs [data-q]').count(); g.locator('#chs [data-q]').first.click(); mode('q'); g.click('#back'); mode('home'); say(g.locator('#chs [data-q]').count() == r > 1, 'from a search result back to the results'); g.fill('#find', '')
        g.click('[data-c=C]'); mode('ch'); g.click('[data-q=C6]'); on('C6'); g.evaluate('wq.to(2)'); g.click('#rel'); g.wait_for_selector('#rels[open]'); g.locator('#rl [data-q]').first.click(); g.wait_for_function("wq.cur?.id !== 'C6'"); g.click('#know'); g.wait_for_timeout(100); h = swipe(); say(h[2] == 'C6' and g.evaluate("wq.st.length > 2 && document.querySelectorAll('#prog .n').length === 1") and not shown('#ret'), 'a swipe from a linked question returns to the first one, at the same point'); g.click('#yes2' if shown('#yes2') else '#back'); g.wait_for_timeout(150); say(here()[0] == 'ob/c-C', 'and from there to its chapter')
        g.locator('.mnu:visible').first.click(); g.wait_for_selector('#menu[open]'); say(g.locator('#menu .mr.me').count() == 1 and g.locator('#menu .ms').count() == 3 and shown('.mg'), 'the menu shows where the reader is, every subject, and the main page'); g.click('#mex'); say(not g.evaluate("document.getElementById('menu').open"), 'and closes'); say(not errs, 'no errors ' + '; '.join(errs[:3])); b.close()
    return not bad
def searching():
    """The same search in five places: every subject, one subject, one chapter, the flags, the menu. Each finds only what is inside it, and each is a list to go through and come back to."""
    bad = []; say = lambda c, m: (print(('ok    ' if c else 'WRONG ') + m), None if c else bad.append(m)); site = Site(ROOT)
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); errs = []; c = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); c.route('**/fonts.g*/**', lambda r: r.abort()); g = c.new_page(); g.on('pageerror', lambda e: errs.append(str(e)[:200]))
        here = lambda: g.evaluate("[location.hash.slice(1), wq.mode, wq.cur?.id ?? null]"); mode = lambda m: g.wait_for_function(f"wq.mode === '{m}'"); shown = lambda e: g.locator(e).first.is_visible()
        ids = lambda box: g.evaluate("b => [...document.querySelectorAll(b + ' [data-q]')].map(e => e.dataset.q)", box); gos = lambda box: g.evaluate("b => [...document.querySelectorAll(b + ' [data-go]')].map(e => e.dataset.go)", box); back = lambda: g.locator('#back small').inner_text(); typed = lambda e, t: (g.fill(e, t), g.wait_for_timeout(80))
        def cut(e): r = g.evaluate("e => { const x = document.querySelector(e).getBoundingClientRect(); return [x.left, x.right, x.top] }", e); return r[0] < 0 or r[1] > 391 or r[2] < 0
        g.goto(site.url); g.wait_for_function('window.wq'); typed('#fld', 'PPH'); g.wait_for_function("document.querySelectorAll('#lr [data-wide]').length > 1"); L = gos('#lr'); say({x[:2] for x in L} >= {'ob', 'oo'} and not shown('#subs'), f'first page: every subject at once, {len(L)} shown')
        g.locator('#lr [data-go]').nth(1).click(); mode('q'); say(here()[0] == L[1] and back() == 'نتايج البحث', 'a result opens'); g.click('#know'); g.wait_for_timeout(120); say(here()[0] == L[2], 'the next question is the next result'); g.click('#back'); mode('land'); say(gos('#lr') == L and g.input_value('#fld') == 'PPH', 'back to the same results')
        g.click('#lr [data-wide=oo]'); mode('home'); n1 = g.input_value('#find'); a = ids('#chs'); say(here()[0] == 'oo' and n1 == 'PPH' and len(a) > 8, f'all the results of one subject: {len(a)}'); g.click('#subb'); mode('land'); say(g.input_value('#fld') == 'PPH', 'and back'); g.click('.sbx:has(#fld) .sbc'); say(shown('#subs') and not gos('#lr'), 'clearing it brings the subjects back')
        g.click('.s-ob .go'); mode('home'); typed('#find', 'twins'); a = ids('#chs'); say(len(a) > 10 and not shown('#stage') and not cut('#find'), f'inside a subject: {len(a)}'); n2 = g.evaluate("a => a.every(i => wq.Q.some(q => q.id === i))", a); say(n2, 'only of that subject'); typed('#find', 'compl'); say(g.locator('#chs [data-c=C]').count() == 1, 'the name of a chapter finds the chapter'); typed('#find', '')
        say(shown('#stage') and g.locator('#chs [data-c]').count() == 13, 'cleared: the chapters again'); g.click('[data-c=C]'); mode('ch'); say(shown('#fch') and 'Complications' in g.get_attribute('#fch', 'placeholder') and not cut('#fch'), 'a search inside the chapter, with its name in it'); typed('#fch', 'pre-eclampsia'); a = ids('#ql'); say(len(a) > 1 and all(i[0] == 'C' for i in a) and 'C32' in a, f'inside a chapter, only of that chapter: {len(a)}'); typed('#fch', 'preeclampsia'); say(ids('#ql') == a, 'with a hyphen or without')
        typed('#fch', 'postpartum haemorrhage'); a = ids('#ql'); typed('#fch', 'pph'); say(sorted(ids('#ql')) == sorted(a) and len(a) > 0, f'the short name and the long one find the same: {len(a)}'); n3 = int(g.locator('#ql [data-w=sub] b').inner_text()); g.locator('#ql [data-q]').first.click(); mode('q'); say(back() == 'نتايج البحث', 'a result of the chapter opens'); g.evaluate('history.back()'); mode('ch'); g.wait_for_timeout(100); say(g.input_value('#fch') == 'pph' and len(ids('#ql')) == len(a), 'a swipe goes back to the results'); g.click('#ql [data-w=sub]'); mode('home'); say(g.input_value('#find') == 'pph' and len(ids('#chs')) == n3, f'widened to the subject: {n3}'); g.evaluate("document.getElementById('find').value = ''; document.getElementById('find').oninput()")
        g.click('[data-c=C]'); mode('ch'); say(g.input_value('#fch') == '' and g.locator('#ql .row').count() == 44, 'an old search does not stay in the chapter'); g.evaluate("document.getElementById('chap').scrollTop = 2500"); g.wait_for_timeout(60); g.click('#chap .fs'); g.wait_for_timeout(60); say(g.evaluate("document.activeElement.id") == 'fch' and not cut('#fch'), 'the lens in the bar brings the box from far down'); typed('#fch', 'zzzz'); say('مفيش' in g.inner_text('#ql'), 'nothing found says so'); typed('#fch', '')
        g.click('#cf [data-f=b615]'); typed('#fch', 'pregnancy'); k = len(ids('#ql')); g.click('#ql [data-w=flt]'); g.wait_for_timeout(80); say(len(ids('#ql')) > k and g.input_value('#fch') == 'pregnancy', 'results hidden by a filter are one press away'); typed('#fch', '')
        for i in ('C1', 'C32', 'C6'): g.click(f'#ql [data-g={i}]')
        g.click('#chb'); mode('home'); g.click('#fls'); mode('fl'); typed('#fch', 'eclampsia'); say(ids('#ql') == ['C32'], 'inside the flags, only the flags'); g.locator('#ql [data-q]').first.click(); mode('q'); g.click('#back'); mode('fl'); say(here()[0] == 'ob/flags', 'and back to them')
        g.locator('.mnu:visible').first.click(); g.wait_for_selector('#menu[open]'); typed('#fmn', 'mitral stenosis'); g.wait_for_function("document.querySelectorAll('#ml [data-go^=im]').length > 3"); x = [y for y in gos('#ml') if y[:2] == 'im'][0]; g.click(f'#ml [data-go="{x}"]'); g.wait_for_function(f"location.hash === '#{x}' && wq.mode === 'q'"); say(back() != 'نتايج البحث', 'from the menu to a question of another subject'); g.locator('.mnu:visible').first.click(); say(g.input_value('#fmn') == '' and g.locator('#ml .ms').count() == 3, 'the menu opens clean next time'); g.click('#mex')
        g.evaluate("location.hash = 'im/c-A'"); mode('ch'); typed('#fch', 'TB'); a = ids('#ql'); say(len(a) > 1 and all(i[0] == 'A' for i in a), f'inside the chest cases: {len(a)}'); g.evaluate("location.hash = 'oo/c-Y'"); g.wait_for_function("wq.sub === 'oo' && wq.mode === 'ch'"); say(g.input_value('#fch') == '' and not cut('#fch'), 'another chapter starts clean'); say(not errs, 'no errors ' + '; '.join(errs[:3])); b.close()
    return not bad
def update(old):
    """The version people have now -> this one -> one more edit, on the same phone, with progress saved in between. Then without internet."""
    bad = []; say = lambda c, m: (print(('ok    ' if c else 'WRONG ') + m), None if c else bad.append(m))
    legacy = 'const SUBS' not in open(old + '/app.js').read(); site = Site(old); K = {'ob': 'wq3d', 'im': 'wq3d-im', 'oo': 'wq3d-oo'}; three = "oo: {" in open(old + '/app.js').read()
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        b = p.chromium.launch(args=ARGS); c = b.new_context(viewport={'width': 390, 'height': 844}); c.route('**/fonts.g*/**', lambda r: r.abort()); errs = []
        g = c.new_page(); g.on('pageerror', lambda e: errs.append(str(e)[:200])); get = lambda k: json.loads(g.evaluate(f"localStorage.getItem('{k}')") or 'null')
        ready = lambda: g.wait_for_function("navigator.serviceWorker.controller && navigator.serviceWorker.controller.state === 'activated'", timeout=60000)
        same = lambda x, y: all(x[m] == y[m] for m in ('k', 'g', 't', 'u'))
        def study(sub, ids):  # through the buttons, as a reader does
            pre = '' if legacy and site.folder == old else sub + '/'
            for n, i in enumerate(ids):
                g.evaluate(f"location.hash = '{pre}q-{i}'"); g.wait_for_function(f"wq.save.last === '{i}' && document.body.dataset.v === 'q'")
                if n % 3 == 2: g.click('#flag')
                if n % 2: g.click('#show'); g.evaluate('wq.to(wq.st.length)'); g.click('#no')
                else: g.click('#know')
        g.goto(site.url); g.wait_for_function('window.wq'); ready(); study('ob', ['C1', 'C2', 'C5', 'R3', 'D7', 'M12']);
        if not legacy: study('im', ['A4', 'B3', 'C6', 'V10', 'K2', 'N9'])
        if three: study('oo', ['Y7', 'T4', 'Z12', 'QR5', 'A6', 'S7'])
        was = {s: get(k) for s, k in K.items()}; print('saved in the old version:', {s: (len(v['k']), sum(v['g'].values())) for s, v in was.items() if v})
        site.folder = ROOT; site.log.clear(); V = lambda: json.loads(re.search(r'id="meta" type="application/json">(.*?)<', open(site.folder + '/index.html').read()).group(1))['v']; ver = "JSON.parse(document.getElementById('meta')?.textContent || '{}').v"
        for n in range(4):  # opened again and again, like a person: the new version must be there by the third time
            g.goto('about:blank'); g.goto(site.url); g.wait_for_function('window.wq'); g.wait_for_timeout(4000)
            try: seen = g.evaluate(ver)
            except Exception: g.wait_for_timeout(1500); g.wait_for_function('window.wq'); seen = g.evaluate(ver)  # it was just reloading itself with the new version
            if seen == V(): break
        say(seen == V(), f'the new version is open after {n + 1} visits'); say(g.locator('.sub').count() == 3, 'the first page shows the subjects')
        for s, w in was.items():
            if w: say(same(w, get(K[s])), f'{s}: every answer and flag is still there'); say(w['last'] == get(K[s])['last'], f'{s}: it still knows the last question')
        say('<b>' in g.locator('.s-ob .sc').inner_html(), 'obstetrics card: ' + g.locator('.s-ob .sc').inner_text())
        study('oo', ['Y9', 'QR8', 'B5']); say(set(get(K['oo'])['k']) >= {'Y9', 'QR8', 'B5'}, 'the OSCE saves in its own place'); study('im', ['A5', 'B7', 'C9', 'N3']); im = get(K['im']); say(was['ob']['k'] == get(K['ob'])['k'], 'studying the others changes nothing in obstetrics')
        # one more edit: a reworded question, a new one, and a new line of code
        new = tmp + '/site'; shutil.copytree(ROOT, new, ignore=shutil.ignore_patterns('.git')); Q = json.load(open(new + '/im.json')); q = next(q for q in Q if q['id'] == 'C9'); q['q'] += ' (edited)'; x = json.loads(json.dumps(q)); x['id'] = 'C900'; Q.insert(Q.index(q) + 1, x); json.dump(Q, open(new + '/im.json', 'w'), ensure_ascii=False); open(new + '/app.js', 'a').write('\nwindow.edited = 1;\n'); r = subprocess.run([sys.executable, new + '/tools/release.py'], capture_output=True, text=True); say(r.returncode == 0, 'release: ' + r.stdout.split('\n')[0])
        g.evaluate("location.hash = 'im/q-C9'"); g.wait_for_function("wq.cur?.id === 'C9'"); g.evaluate('wq.to(1)'); site.folder = new; site.log.clear(); g.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())'); g.wait_for_selector('#upd:not([hidden])', timeout=30000)
        say(g.evaluate("wq.cur?.id === 'C9' && wq.sub === 'im'") and g.evaluate(ver) != V(), 'an update in the middle of a question waits, with a button'); got = sorted({x.split('?')[0].split('/')[-1] for x in site.log if '?v=' in x}); say(got == ['app.js', 'im.json', 'index.html'], 'only the edited files were downloaded: ' + ', '.join(got))
        g.click('#back'); g.wait_for_function('window.edited && wq.mode === "ch"'); say(g.evaluate(ver) == V(), 'it is taken at the next page'); now = get(K['im']); say(all(now['k'].get(i) == v for i, v in im['k'].items()) and all(now['g'].get(i) == v for i, v in im['g'].items()), 'im: every answer and flag is still there'); say(g.locator('[data-q="C900"]').count() == 1, 'the new question is in the list'); say(get(K['im'] + '.bak') is not None, 'a copy from before the update is kept')
        site.down = True; g.goto('about:blank'); g.goto(site.url); g.wait_for_function('window.wq'); g.click('.s-im .go'); g.wait_for_function("wq.sub === 'im' && wq.mode === 'home'"); g.evaluate("location.hash = 'im/q-A4'"); g.wait_for_function("wq.cur?.id === 'A4'"); g.click('#show'); g.evaluate("location.hash = 'oo/q-S7'"); g.wait_for_function("wq.cur?.id === 'S7'"); g.click('#show'); say(g.locator('#pts .it').count() > 3 and g.locator('#fig').count() == 1, 'it all works without internet'); say(not errs, 'no errors ' + '; '.join(errs[:3])); b.close()
    return not bad
if __name__ == '__main__':
    A = sys.argv[1:]; ok = True
    if A and A[0] == 'update' and len(A) > 1: ok = update(os.path.abspath(A[1]))
    elif A and A[0] == 'features': ok = features() & moving() & searching()
    elif A and A[0] == 'moving': ok = moving()
    elif A and A[0] == 'searching': ok = searching()
    else:
        size = next((a for a in A if re.fullmatch(r'\d+x\d+', a)), '390x844'); W, H = map(int, size.split('x')); subs = [a for a in A if re.fullmatch(r'[a-z]{2}', a)] or ['ob', 'im', 'oo']; only = next((a[1:] for a in A if a.startswith('~')), None)
        for s in subs: ok &= every(s, W, H, 'dark' if 'dark' in A else 'light', only)
        if not A:
            ok &= features() & moving() & searching()
            with tempfile.TemporaryDirectory() as t: subprocess.run(f'git -C "{ROOT}" archive HEAD | tar -x -C "{t}"', shell=True, check=True); ok &= update(t)
    sys.exit(0 if ok else 1)

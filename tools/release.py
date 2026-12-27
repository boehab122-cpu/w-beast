#!/usr/bin/env python3
"""Run this after every edit, before committing:   python3 tools/release.py

It checks the questions, protects everybody's saved progress, and prepares the update:
 1. every published question id must still be there and still ask the same thing (tools/ids.json is the list)
 2. links, chapters and duplicated ids are checked
 3. index.html gets the new version, the question counts and a fingerprint for each file
 4. sw.js is written again, so a phone downloads only the files that changed

Options: --allow C5,U12   these ids really do ask something else now (their saved progress stays on them)
         --dry            check only, write nothing"""
import json, re, sys, os, hashlib, difflib, subprocess, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
dry = '--dry' in sys.argv
allow = set(sys.argv[sys.argv.index('--allow') + 1].split(',')) if '--allow' in sys.argv else set()
read = lambda f: open(ROOT + f, encoding='utf-8').read()
def write(f, t):
    if not dry: open(ROOT + f, 'w', encoding='utf-8').write(t)
bad = []; note = []

# ---------- subjects, as app.js lists them ----------
app = read('app.js')
block = app[app.index('const SUBS = {'):app.index('\n};', app.index('const SUBS = {'))]
SUBS = {}
for m in re.finditer(r"^  (\w\w): \{(.*)\},?$", block, re.M):
    g = lambda k: (re.search(r"\b%s: '([^']*)'" % k, m.group(2)) or [None, ''])[1]
    js = re.search(r"\bjs: \[([^\]]*)\]", m.group(2)).group(1)
    order = re.search(r"\border: (?:'([^']*)'|\[([^\]]*)\])", m.group(2)); order = list(order.group(1)) if order.group(1) else re.findall(r"'([^']+)'", order.group(2))
    SUBS[m.group(1)] = dict(q=g('q'), tp=g('tp'), order=order, key=g('key'), js=re.findall(r"'([^']+)'", js))
assert SUBS, 'no subjects found in app.js'
if len({s['key'] for s in SUBS.values()}) != len(SUBS): bad.append('two subjects save in the same place (key)')
mv = re.search(r'const MOVED = \{(.*?)\};', app, re.S).group(1)
MOVED = {s: dict(re.findall(r"(\w+): '(\w+)'", (re.search(r'\b%s: \{([^}]*)\}' % s, mv) or [None, ''])[1])) for s in SUBS}

# ---------- questions ----------
plain = lambda t: re.sub(r'\s+', ' ', re.sub(r'\*\*|~~|==', '', re.sub(r'\[\[\w+\|(.+?)\]\]', r'\1', t))).strip()
reg = json.loads(read('tools/ids.json')) if os.path.exists(ROOT + 'tools/ids.json') else {}
counts = {}; cases = {}
for s, S in SUBS.items():
    Q = json.loads(read(S['q'])); ids = [q['id'] for q in Q]; have = set(ids); counts[s] = len(Q)
    n = sum('sc' in q for q in Q)
    if n: cases[s] = n
    for i in {i for i in ids if ids.count(i) > 1}: bad.append(f'{s}: {i} is used twice')
    for q in Q:
        i = q['id']
        if not re.fullmatch(r'[A-Z]{1,2}\d+', i): bad.append(f'{s}: {i} must be one or two capital letters and a number')
        if (q.get('c') or i[0]) not in S['order']: bad.append(f'{s}: chapter {(q.get("c") or i[0])} of {i} is not in the order of app.js, so nobody would see it')
        for t in re.findall(r'\[\[(\w+)\|', json.dumps(q, ensure_ascii=False)) + q.get('rf', []):
            if t not in have: bad.append(f'{s}: {i} links to {t}, which does not exist')
        shown = [e for e in q['it'] if 'h' not in e]; with3d = any(e.get('v') for e in shown)  # a question may have no models at all: then it is words only
        if not shown: bad.append(f'{s}: {i} has no answer')
        for e in shown:
            if with3d and not e.get('v') and (e.get('r') or s != 'oo'): bad.append(f'{s}: {i} has a line without a model')
            if with3d and q.get('fig'): bad.append(f'{s}: {i} has models and a chart: only one of them can be shown'); break
            if q.get('fig') and not e.get('f'): bad.append(f'{s}: {i} shows a chart, so every line needs "f": where to look')
    old = reg.get(s, {})
    for i, t in old.items():
        if i not in have:
            if MOVED[s].get(i) in have: continue
            bad.append(f'{s}: {i} was published and is gone. Keep it, or add {i}: \'newid\' to MOVED in app.js so its progress moves')
    for i, new in MOVED[s].items():
        if new not in have: bad.append(f'{s}: MOVED sends {i} to {new}, which does not exist')
        if i in have: bad.append(f'{s}: {i} is in MOVED and still used')
    now = {q['id']: plain(q['q'])[:160] for q in Q}
    for i, t in now.items():
        if i in old and old[i] != t:
            k = difflib.SequenceMatcher(None, old[i].lower(), t.lower()).ratio()
            if k < .5 and i not in allow: bad.append(f'{s}: {i} asked "{old[i][:70]}" and now asks "{t[:70]}". A different question needs a new id (or --allow {i})')
            else: note.append(f'{s}: {i} reworded')
    add = [i for i in now if i not in old]
    if old and add: note.append(f'{s}: {len(add)} new questions: {", ".join(add[:12])}{"…" if len(add) > 12 else ""}')
    reg[s] = {**{i: t for i, t in old.items() if i in MOVED[s]}, **now}
    T = json.loads(read(S['tp']))
    for t in T['t']:
        for i in t['q'] + t.get('m', []):
            if i not in have: bad.append(f'{s}: topic "{t["n"]}" lists {i}, which does not exist')
if shutil.which('node'):
    r = subprocess.run(['node', ROOT + 'tools/models.js', '--check'], capture_output=True, text=True)
    if r.returncode: bad += [x for x in (r.stdout + r.stderr).split('\n') if x.strip()][:30]
    for f in sorted(os.listdir(ROOT)):
        if f.endswith('.js') and f != 'sw.js':
            r = subprocess.run(['node', '--check', ROOT + f], capture_output=True, text=True)
            if r.returncode: bad.append(f + ' has a mistake: ' + ' '.join(r.stderr.split('\n')[:5])[:300])
else: note.append('node is not installed here, so the model names were not checked')
if bad:
    print('STOPPED, nothing was written:'); print('\n'.join(' - ' + b for b in bad)); sys.exit(1)
write('tools/ids.json', json.dumps(reg, ensure_ascii=False, indent=0))

# ---------- fingerprints, version, page ----------
sha = lambda b: hashlib.sha256(b).hexdigest()[:10]
raw = lambda f: open(ROOT + f, 'rb').read()
html = read('index.html')
scripts = re.findall(r'<script src="([\w.-]+\.js)(?:\?v=\w+)?"', html)
lazy = [f for s, S in SUBS.items() for f in [S['q'], S['tp'], *S['js'], f'art-{s}.png']]
files = {f: sha(raw(f)) for f in dict.fromkeys(['manifest.webmanifest', 'favicon.png', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', *scripts, *lazy])}
for f in scripts: html = re.sub(r'(<script src="%s)(?:\?v=\w+)?"' % re.escape(f), r'\1?v=%s"' % files[f], html)
bare = re.sub(r'(<script id="meta" type="application/json">).*?(</script>)', r'\1\2', html)
v = sha((bare + json.dumps(files, sort_keys=True)).encode())
meta = dict(v=v, n=counts, cases=cases, f={f: files[f] for f in lazy})
html = re.sub(r'(<script id="meta" type="application/json">).*?(</script>)', lambda m: m.group(1) + json.dumps(meta, separators=(',', ':')) + m.group(2), html)
write('index.html', html)
files = {'index.html': sha(html.encode()), **files}

# ---------- service worker ----------
css = re.search(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)"', html).group(1)
sw = read('tools/sw.template.js').replace('"%VERSION%"', json.dumps('wbeast-' + v)).replace('"%FONTS%"', json.dumps(css)).replace('"%FILES%"', json.dumps(files, indent=1))
prev = {}
if os.path.exists(ROOT + 'sw.js'):
    m = re.search(r'FILES = (\{.*?\n\})', read('sw.js'), re.S)
    if m: prev = json.loads(m.group(1))
write('sw.js', sw)
ch = [f for f in files if prev.get(f) != files[f]]
print('version', v, '|', ', '.join(f'{s} {n}' for s, n in counts.items()), '| a phone downloads', len(ch), 'files,', sum(len(raw(f)) for f in ch) // 1024, 'KB before compression')
for x in note: print(' -', x)

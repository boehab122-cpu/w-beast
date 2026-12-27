import pdfplumber,json,re,sys,collections
P=pdfplumber.open(sys.argv[1]) # python3 parse_im.py book.pdf
BR={'h':(.082,.396,.663),'c':(.702,.126,.228),'n':(.122,.478,.302)}
CH=['Complications','Causes & Risk Factors','Definitions','Clinical Picture & Signs','Investigations & Criteria','Classifications & Scores','Management & Treatment','Indications & Contraindications','Drugs: Side Effects','Comparisons','Explain Why']
near=lambda c,t,e=.02: bool(c) and len(c)==3 and all(abs(a-b)<e for a,b in zip(c,t))
br=lambda c: next((k for k,v in BR.items() if near(c,v)),None)
def wt(f):
    m=re.search(r'SSThree(I?)(\d+)',f);return (int(m[2]) if m else 0,bool(m and m[1]))
mid=lambda w:(w['top']+w['bottom'])/2
GRID=(.812,.851,.878)
def lines_of(ws,tol=3.4):
    L=[]
    for w in sorted(ws,key=lambda w:(w['bottom'],w['x0'])):
        k=next((l for l in L if abs(l[0]['bottom']-w['bottom'])<tol or (min(l[0]['bottom'],w['bottom'])-max(l[0]['top'],w['top'])>.55*min(w['bottom']-w['top'],l[0]['bottom']-l[0]['top']))),None)
        if k: k.append(w)
        else: L.append([w])
    for l in L: l.sort(key=lambda w:w['x0'])
    L.sort(key=lambda l:min(w['top'] for w in l))
    return L
def mark(ws):
    """words -> text with ** bold ** and ~~ cue ~~"""
    out=[];prev=None
    for l in lines_of(ws):
        for i,w in enumerate(l):
            f=w['fontname'];b=wt(f)[0]>=600;cue=br(w['non_stroking_color']) is not None and wt(f)[0]<600
            if b and br(w['non_stroking_color']): cue=False
            gap='' if prev is None else (' ' if i==0 or w['x0']-prev['x1']>1.0 else '')
            out.append((gap,w['text'],int(b),int(cue)));prev=w
    s='';cur=(0,0);O=['**','~~']
    for gap,t,*f in out:
        f=tuple(f)
        if f!=cur:
            for i in (0,1):
                if cur[i] and cur[i]!=f[i] or (cur[i] and f!=cur): s+=O[i]
            s+=gap
            for i in (1,0):
                if f[i]: s+=O[i]
            cur=f
        else: s+=gap
        s+=t
    for i in (0,1):
        if cur[i]: s+=O[i]
    s=re.sub(r'\*\*([,.;:•+/→)( ]*)\*\*',r'\1',s)
    return re.sub(r'\s+',' ',s).strip()
def grids(rec,y0,y1,lo,hi):
    g=[r for r in rec if near(r['non_stroking_color'],GRID) and y0-1<=mid(r)<=y1+1 and lo<=r['x0']<hi]
    if len(g)<6: return []
    # clusters by x-overlap of horizontal rules
    hz=[r for r in g if r['height']<1.6 and r['width']>8];C=[]
    for r in sorted(hz,key=lambda r:r['x0']):
        k=next((c for c in C if r['x0']<c[1]+3),None)
        if k: k[1]=max(k[1],r['x1'])
        else: C.append([r['x0'],r['x1']])
    T=[]
    for x0,x1 in C:
        gg=[r for r in g if x0-2<=r['x0'] and r['x1']<=x1+2]
        # split vertically where there is a gap between tables
        ys=sorted({round(r['top'],1) for r in gg if r['height']<1.6 and r['width']>8})
        def cl(a,t=2.5):
            o=[]
            for v in a:
                if not o or v-o[-1]>t:o.append(v)
            return o
        ys=cl(ys);vert=[r for r in gg if r['width']<1.6 and r['height']>4]
        groups=[[ys[0]]]
        for a,b in zip(ys,ys[1:]):
            if any(v['top']<=(a+b)/2<=v['bottom'] for v in vert): groups[-1].append(b)
            else: groups.append([b])
        for yy in groups:
            if len(yy)<2: continue
            vs=cl(sorted(round(v['x0'],1) for v in vert if yy[0]-2<=mid(v)<=yy[-1]+2))
            T.append((x0,x1,yy,vs))
    return T
def table(T,W):
    x0,x1,ys,vs=T;rows=[];used=[]
    for a,b in zip(ys,ys[1:]):
        row=[]
        for l,r in zip(vs,vs[1:]):
            c=[w for w in W if l-1<(w['x0']+w['x1'])/2<r+1 and a-.5<=mid(w)<=b+.5];used+=c;row.append(c)
        rows.append(row)
    return rows,used
Q=[];chi=-1;sec=None;warned=0
for pi in range(25,90):
    g=P.pages[pi];W=g.extract_words(extra_attrs=['fontname','size','non_stroking_color'],x_tolerance=1.0,y_tolerance=2)
    cur=[c for c in g.curves if c.get('fill')];rec=[r for r in g.rects if r.get('fill')]
    for lo,hi in ((0,421),(421,860)):
        inn=lambda o:lo<=(o['x0']+o['x1'])/2<hi and o['top']>38 and o['bottom']<577
        ws=[w for w in W if inn(w)]
        bars=sorted([r for r in rec+cur if br(r['non_stroking_color']) and r['width']>300 and r['height']>13 and inn(r)],key=lambda r:r['top'])
        bars=[b for b in bars if any(re.fullmatch(r'Q\d+',w['text']) and b['top']-2<mid(w)<b['bottom']+2 for w in ws)]
        B=[]
        for b in bars:
            if B and b['top']<B[-1]['bottom']-3: B[-1]=dict(B[-1],bottom=max(b['bottom'],B[-1]['bottom']))
            else: B.append(dict(b))
        frames=[c for c in cur+rec if near(c['non_stroking_color'],(1,1,1)) and 330<c['width']<420 and c['height']>30 and inn(c)]
        heads=[w for w in ws if wt(w['fontname'])[0]==800 and br(w['non_stroking_color']) and 10.6<=w['size']<=11.5 and not re.fullmatch(r'\d\.',w['text']) and not any(f['top']-1<mid(w)<f['bottom']+1 for f in frames)]
        H=[]
        for l in lines_of(heads):
            t=' '.join(w['text'] for w in l);H.append((min(w['top'] for w in l),t,l))
        # labels inside a box have the same font: a heading lies between boxes (its line holds page references or nothing else, x at the column edge)
        edge=min([b['x0'] for b in B] or [lo+20])
        H=[h for h in H if h[2][0]['x0']<edge+6]
        for bi,b in enumerate(B):
            fr=[f for f in frames if f['top']<=b['top']+2 and f['bottom']>=b['bottom']]
            bot=min([f['bottom'] for f in fr] or [577]);nb=[x['top'] for x in B if x['top']>b['bottom']];bot=min([bot]+nb)
            hs=[h for h in H if h[0]<b['top']]
            if hs: sec=hs[-1][1]
            bw=[w for w in ws if b['top']-1<mid(w)<b['bottom']+1];qn=next(w for w in bw if re.fullmatch(r'Q\d+',w['text']));n=int(qn['text'][1:])
            if n==1 and not (Q and Q[-1]['n']==1 and False): chi+=1
            sm=[w for w in bw if w['size']<9 and w is not qn];qt=[w for w in bw if w['size']>=9 and w is not qn]
            pills=[c for c in cur if b['top']-1<=c['top'] and c['bottom']<=b['bottom']+1 and c['x0']>qn['x1']+8 and 12<c['width']<90 and not br(c['non_stroking_color']) and lo<=c['x0']<hi]
            src=[]
            for c in sorted(pills,key=lambda c:(round(c['top']/6),c['x0'])):
                t=[w for w in sm if c['x0']-1<(w['x0']+w['x1'])/2<c['x1']+1 and c['top']-1<mid(w)<c['bottom']+1]
                if t: src.append(' '.join(w['text'] for w in sorted(t,key=lambda w:w['x0'])));sm=[w for w in sm if w not in t]
            for l in lines_of(sm): src.append(' '.join(w['text'] for w in l))
            q={'n':n,'br':br(b['non_stroking_color']),'ch':chi,'sec':sec,'pg':pi+1,'q':mark(qt),'src':[s for s in src if s]}
            R=[w for w in ws if b['bottom']-1<mid(w)<bot+1]
            C=[c for c in cur if b['bottom']-1<=mid(c)<=bot+1 and lo<=c['x0']<hi]
            q['raw']=' '.join(w['text'] for w in R)
            mw=[w for w in R if 'Archivo' in w['fontname']]
            if mw:
                q['mn']=' '.join(w['text'] for w in sorted(mw,key=lambda w:w['x0']));x1=max(w['x1'] for w in mw);y=mid(mw[0])
                mt=[w for w in R if w not in mw and abs(mid(w)-y)<5 and w['x0']>x1-1];q['mt']=re.sub(r' ([,.;:])',r'\1',' '.join(w['text'] for w in sorted(mt,key=lambda w:w['x0'])))
                R=[w for w in R if w not in mw and w not in mt]
            body=[]
            # coloured boxes = notes
            boxes=[c for c in cur+rec if b['bottom']-1<=c['top'] and c['bottom']<=bot+3 and lo<=c['x0']<hi and c['width']>50 and 11<c['height']<60 and c['non_stroking_color'] and len(c['non_stroking_color'])==3 and not br(c['non_stroking_color']) and not near(c['non_stroking_color'],(1,1,1)) and not near(c['non_stroking_color'],(.882,.91,.925)) and not near(c['non_stroking_color'],GRID)]
            TT=grids(rec,b['bottom'],bot,lo,hi)
            intab=lambda c:any(t[0]-2<=c['x0'] and c['x1']<=t[1]+2 and t[2][0]-2<=mid(c)<=t[2][-1]+2 for t in TT)
            for c in boxes:
                if intab(c): continue
                iw=[w for w in R if c['x0']-1<=w['x0'] and w['x1']<=c['x1']+2 and c['top']-1<=mid(w)<=c['bottom']+1]
                if not iw: continue
                R=[w for w in R if w not in iw];col=c['non_stroking_color'];iw=[w for w in iw if w['text'] not in('!',)]
                for w in iw: w['non_stroking_color']=(0,0,0)
                body.append((c['top'],c['x0'],{'k':'warn' if col[2]>.85 or col[1]<.95 else 'tip','t':mark(iw)}))
                C=[x for x in C if not(c['x0']-1<=x['x0'] and x['x1']<=c['x1']+2 and c['top']-1<=x['top'] and x['bottom']<=c['bottom']+1)]
            for t in TT:
                rows,used=table(t,R);R=[w for w in R if w not in used]
                hd=[' '.join(w['text'] for w in sorted(c,key=lambda w:(round(w['bottom']/5),w['x0']))) for c in rows[0]]
                ish=all(br(w['non_stroking_color']) for c in rows[0] for w in c)
                C=[c for c in C if not(t[0]-1<=c['x0'] and c['x1']<=t[1]+1 and t[2][0]-1<=mid(c)<=t[2][-1]+1)]
                body.append((t[2][0],t[0],{'k':'tb','h':hd if ish else None,'r':[[mark(c) for c in r] for r in (rows[1:] if ish else rows)]}))
            M=[]
            for c in C:
                k=br(c['non_stroking_color'])
                if not k or c['height']>16: continue
                if c['width']<6: M.append({'t':'b','x':c['x0'],'x1':c['x1'],'y':mid(c),'w':[]})
                elif c['width']<40:
                    tw=[w for w in R if c['x0']-1<=(w['x0']+w['x1'])/2<=c['x1']+1 and c['top']-1<=mid(w)<=c['bottom']+1 and near(w['non_stroking_color'],(1,1,1))]
                    if tw: R=[w for w in R if w not in tw];M.append({'t':'L','l':' '.join(w['text'] for w in tw),'x':c['x0'],'x1':c['x1'],'y':mid(c),'w':[]})
            for w in list(R):
                if re.fullmatch(r'\d\.',w['text']) and br(w['non_stroking_color']): R.remove(w);M.append({'t':'n','l':w['text'][:-1],'x':w['x0'],'x1':w['x1'],'y':mid(w),'w':[]})
                elif w['text']=='✕': R.remove(w);M.append({'t':'x','x':w['x0'],'x1':w['x1'],'y':mid(w),'w':[]})
            R=[w for w in R if not (w['size']<9 and (near(w['non_stroking_color'],(.372,.439,.49),.05) or near(w['non_stroking_color'],(.42,.482,.533),.05) or br(w['non_stroking_color'])))]
            rules=sorted(r['top'] for r in rec if near(r['non_stroking_color'],(.882,.91,.925)) and r['height']<1.6 and r['width']>20 and b['bottom']+2<r['top']<bot-2 and lo<=r['x0']<hi)
            row=lambda y:sum(1 for r in rules if r<y)
            isl=lambda w:wt(w['fontname'])[0]>=700 and br(w['non_stroking_color'])
            lab=[]
            for l in lines_of(R):
                sg=[]
                for w in l:
                    if sg and w['x0']-sg[-1][-1]['x1']<11 and not any(sg[-1][-1]['x1']-2<m['x'] and m['x1']<w['x0']+2 and abs(m['y']-mid(w))<6 for m in M): sg[-1].append(w)
                    else: sg.append([w])
                for x in sg:
                    if all(isl(w) for w in x) and not any(abs(m['y']-mid(x[0]))<6.5 and -2<=x[0]['x0']-m['x1']<16 for m in M) and not re.match(r'\(?Q\d',x[0]['text']): lab+=x
            labs=[];LL=[]
            for l in lines_of(lab,2.2):
                for w in l:
                    if LL and LL[-1]['o'] is l and w['x0']-LL[-1]['x1']<7: LL[-1]['t']+=' '+w['text'];LL[-1]['x1']=w['x1']
                    else: LL.append({'o':l,'t':w['text'],'x0':w['x0'],'x1':w['x1'],'y':w['top'],'b':w['bottom']})
            for w in sorted(LL,key=lambda l:l['y']):
                k=next((x for x in labs if abs(x['x0']-w['x0'])<3 and 0<w['b']-x['b']<17 and (not rules or row(x['b']-4)==row(w['b']-4)) and not x['t'].startswith('Then add')),None)
                if k: k['t']+=' '+w['t'];k['x1']=max(k['x1'],w['x1']);k['b']=w['b']
                else: labs.append(dict(w))
            R=[w for w in R if w not in lab]
            # attach words to markers, line by line
            free=[]
            for l in lines_of(R):
                segs=[]
                for w in l:
                    if segs and w['x0']-segs[-1][-1]['x1']<11 and not any(segs[-1][-1]['x1']-2<m['x'] and m['x1']<w['x0']+2 and abs(m['y']-mid(w))<6 for m in M): segs[-1].append(w)
                    else: segs.append([w])
                for s in segs:
                    y=mid(s[0]);x=s[0]['x0'];c0=[m for m in M if abs(m['y']-y)<6.5 and -2<=x-m['x1']<16]
                    if c0: m=max(c0,key=lambda m:m['x']);m['w']+=s;m.setdefault('tx',x);m['ly']=y;continue
                    c1=[m for m in M+free if m.get('tx') is not None and abs(m['tx']-x)<6 and 0<y-m['ly']<19]
                    if c1: m=max(c1,key=lambda m:m['ly']);m['w']+=s;m['ly']=y;continue
                    free.append({'t':'f','x':x,'x1':x,'y':y,'ly':y,'tx':x,'w':list(s)})
            left=b['x0'];then=[l for l in labs if l['t'].startswith('Then add')]
            for m in M+free:
                if not m['w']: 
                    if m['t']!='b': print('EMPTY',CH[chi],n,m['t'],m.get('l'),file=sys.stderr)
                    continue
                d={'k':'p','t':mark(m['w'])}
                if m['t'] in 'Ln': d['b' if m['t']=='L' else 'n']=m['l']
                if m['t']=='x': d['x']='✕'
                th=[l for l in then if m['x']>=l['x0']-8 and m['y']>l['y']]
                sd=[l for l in labs if l not in then and l['x1']<m['x']+3 and (l['y']-4<m['y'] or row(l['b']-4)==row(m['y']) and rules)]
                ab=[l for l in labs if l not in then and abs(l['x0']-m['x'])<8 and l['b']<m['y'] and l['x1']>m['x']]
                if m['t']=='f': d['f']=1
                own=[l for l in sd if row(l['b']-4)==row(m['y']) or not rules]
                if th and own and max(l['y'] for l in own)>min(l['y'] for l in th): d['g']=max(own,key=lambda l:l['y'])['t']
                elif th: d['a']=1
                elif sd: d['g']=(max([l for l in sd if row(l['b']-4)==row(m['y'])] or sd,key=lambda l:l['y']))['t']
                elif ab: d['g']=max(ab,key=lambda l:l['y'])['t']
                body.append((m['y']+(1000 if th else 0),m['x'],d))
            xs=sorted({round(m['x']) for m in M if m['t']=='L'});split=next((b2 for a2,b2 in zip(xs,xs[1:]) if b2-a2>90),None)
            if split: body=[(y+(500 if x>=split-3 and y<1000 else 0),x,d) for y,x,d in body]
            q['labs']=[l['t'] for l in labs]
            q['it']=[d for y,x,d in sorted(body,key=lambda t:(round(t[0]/3),t[1]))]
            Q.append(q)
json.dump(Q,open('im_raw.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter(q['ch'] for q in Q);print(len(Q),[(CH[k],v) for k,v in c.items()])
prev=None
for q in Q:
    if prev and q['ch']==prev['ch'] and q['n']!=prev['n']+1: print('GAP',CH[q['ch']],prev['n'],q['n'],q['pg'])
    prev=q
print('no items',[(CH[q['ch']],q['n']) for q in Q if not q['it']])

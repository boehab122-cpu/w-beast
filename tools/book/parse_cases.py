import re,json,sys,collections
src=open('parse_im.py').read();exec(src[:src.index("Q=[];chi=-1")])
def is_lab(w,xl): 
    c=w['non_stroking_color'];return wt(w['fontname'])[0]>=700 and (br(c) or (c and len(c)==3 and c[1]>c[0]+.15 and c[1]>c[2]+.1)) 
CS=[];TB=[];sec=None;asked=1
for pi in range(10,25):
    g=P.pages[pi];W=g.extract_words(extra_attrs=['fontname','size','non_stroking_color'],x_tolerance=1.0,y_tolerance=2)
    cur=[c for c in g.curves if c.get('fill')];rec=[r for r in g.rects if r.get('fill')]
    for lo,hi in ((0,421),(421,860)):
        inn=lambda o:lo<=(o['x0']+o['x1'])/2<hi and o['top']>38 and o['bottom']<577
        ws=[w for w in W if inn(w)]
        frs=[f for f in cur+rec if near(f['non_stroking_color'],(1,1,1)) and 330<f['width']<420 and f['height']>25 and inn(f)]
        heads=[w for w in ws if wt(w['fontname'])[0]==800 and br(w['non_stroking_color']) and 10.6<=w['size']<=11.4 and not any(f['top']-1<mid(w)<f['bottom']+1 for f in frs)]
        H=[(min(w['top'] for w in l),' '.join(w['text'] for w in l)) for l in lines_of(heads)]
        na=[w for w in ws if w['text']=='Not' and wt(w['fontname'])[0]>=600 and any(x['text']=='asked' and abs(x['top']-w['top'])<2 for x in ws)]
        bad=[w for w in ws if w['text']=='Case' and near(w['non_stroking_color'],(1,1,1)) and wt(w['fontname'])[0]==800]
        bad.sort(key=lambda w:w['top'])
        for i,b in enumerate(bad):
            num=next(w for w in ws if w['x0']>b['x1'] and w['x0']-b['x1']<8 and abs(mid(w)-mid(b))<3);br_=next(br(c['non_stroking_color']) for c in cur if c['x0']<=b['x0'] and c['x1']>=b['x1'] and c['top']<=b['top']+2 and c['bottom']>=b['bottom']-2 and br(c['non_stroking_color']))
            fr=[f for f in cur+rec if near(f['non_stroking_color'],(1,1,1)) and 330<f['width']<420 and f['top']-2<b['top'] and f['bottom']>b['bottom'] and f['height']>25 and inn(f)]
            top=b['top']-4;bot=min([f['bottom'] for f in fr] or [577])
            if i+1<len(bad): bot=min(bot,bad[i+1]['top']-4)
            hs=[h for h in H if h[0]<b['top']]
            if hs: sec=hs[-1][1]
            asked=0 if (any(n['top']<b['top'] for n in na) or (CS and CS[-1]['br']==br_ and not CS[-1]['asked'])) else 1
            if br_=='n': asked=0
            R=[w for w in ws if top<mid(w)<bot+1 and w is not b and w is not num]
            tint=[r for r in rec+cur if r['width']>300 and r['top']<=b['top']+2 and r['bottom']>=b['bottom']-2 and r['height']<90 and r['non_stroking_color'] and len(r['non_stroking_color'])==3 and not near(r['non_stroking_color'],(1,1,1)) and inn(r)]
            y1=min(tint,key=lambda r:r['height'])['bottom'] if tint else b['bottom']+14
            sm=[w for w in R if w['size']<8.9];R=[w for w in R if w not in sm]
            st=[w for w in R if mid(w)<y1];R=[w for w in R if w not in st]
            pl=[]
            for l in lines_of([w for w in sm if mid(w)<y1]): pl.append(' '.join(w['text'] for w in l))
            refs=' '.join(' '.join(w['text'] for w in l) for l in lines_of([w for w in sm if mid(w)>=y1]))
            rules=sorted({round(r['top'],1) for r in rec if near(r['non_stroking_color'],(.882,.91,.925)) and r['height']<1.8 and r['width']>20 and y1<r['top']<bot-3 and lo<=r['x0']<hi})
            ys=[y1]
            for r in rules:
                if r-ys[-1]>6: ys.append(r)
            ys.append(bot+1);rows=[]
            for a,z in zip(ys,ys[1:]):
                rw=[w for w in R if a-1<mid(w)<z];
                if not rw: continue
                xl=min(w['x0'] for w in rw);lw=[w for w in rw if is_lab(w,xl)];aw=[w for w in rw if w not in lw]
                lt=' '.join(' '.join(w['text'] for w in l) for l in lines_of(lw));rows.append([lt,mark(aw)])
            CS.append({'n':int(num['text']),'br':br_,'sec':sec,'pg':pi+1,'asked':asked,'src':pl,'story':mark(st),'rows':rows,'refs':refs})
        for t in grids(rec,38,577,lo,hi)+[]:
            rows,used=table(t,ws)
            hd=[' '.join(w['text'] for w in sorted(c,key=lambda w:(round(w['bottom']/5),w['x0']))) for c in rows[0]]
            TB.append({'pg':pi+1,'y':t[2][0],'x':t[0],'h':hd,'r':[[mark(c) for c in r] for r in rows[1:]]})
json.dump({'cases':CS,'tables':TB},open('cases_raw.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter((x['br'],x['asked']) for x in CS);print(len(CS),c)
for a,b in zip(CS,CS[1:]):
    if b['n']!=a['n']+1 and b['n']!=1: print('GAP',a['n'],b['n'],a['pg'])
for x in CS:
    print(x['br']+str(x['n']),x['sec'],x['src'],x['refs'],end=' ; ')
print([(t['pg'],t['h'],len(t['r'])) for t in TB])

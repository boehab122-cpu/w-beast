import re,json,collections,sys
from parse import Page,logical,mark,clean,isR,isL,YEL
MARKS='\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670'
from parse import nf
def fixmarks(C):
    """Arabic vowel signs are separate letters: hang each on the letter it sits on"""
    base=[];mk=[]
    for c in C:
        (mk if nf(c['t']).strip() and all(x in MARKS for x in nf(c['t']).strip()) else base).append(c)
    for m in mk:
        mx=(m['x0']+m['x1'])/2;B=[b for b in base if abs(b['y']-m['y'])<9 and isR(b['t'])]
        if not B: continue
        b=min(B,key=lambda b:(0 if b['x0']-.3<=mx<=b['x1']+.3 else min(abs(mx-b['x0']),abs(mx-b['x1'])),abs(b['y']-m['y'])))
        b['mk']=b.get('mk','')+nf(m['t']).strip()
    return base
import parse
_nf=parse.nf
def text(P,C,rtl=None,base_bold=False,sep=' '):
    """chars of one block (several lines) -> marked text"""
    C=fixmarks([dict(c) for c in C]);o=[]
    if rtl is None: rtl=sum(isR(c['t']) for c in C)>sum(isL(c['t']) for c in C)
    for l in P.lines(C):
        L=logical(l['C'],rtl and any(isR(c['t']) for c in l['C']) or (rtl and rtl!='auto'))
        L=[(t+c.get('mk','') ,c) for t,c in L]
        o.append(L)
    J=[]
    for i,L in enumerate(o):
        if i:
            prev=''.join(t for t,_ in J).rstrip()
            if re.search(r'[a-z]-$',prev) and L and re.match(r'[a-z]',L[0][0]): J.append(('\u00ad',J[-1][1]))   # broken word: marked, looked at later
            else: J.append((sep,L[0][1] if L else J[-1][1]))
        J+=L
    return clean(mark(J,base_bold))
LINE='#3e4454'
def tables(P,x0,x1):
    """ruled tables in a column -> [{y0,y1,x:[..],y:[..]}]"""
    V=[r for r in P.R if r['c']==LINE and r['w']<=1.6 and r['h']>4 and x0<=r['x0']<=x1]
    H=[r for r in P.R if r['c']==LINE and r['h']<=1.6 and r['w']>8 and x0<=r['x0']<=x1]
    F=[k for k in P.K if k['c']==LINE and k['w']>200 and k['h']>12 and x0-3<=k['x0']<=x1]
    T=[]
    for k in F: T.append([k['x0'],k['y0'],k['x1'],k['y1']])
    G=[]
    for a in T:
        for g in G:
            if a[1]<g[3]+1 and a[3]>g[1]-1: g[1]=min(g[1],a[1]);g[3]=max(g[3],a[3]);g[0]=min(g[0],a[0]);g[2]=max(g[2],a[2]);break
        else: G.append(list(a))
    out=[]
    for g in G:
        v=[r for r in V if g[1]-1<=r['y0'] and r['y1']<=g[3]+1];h=[r for r in H if g[1]-1<=r['y0']<=g[3]+1 and r['x0']>=g[0]-2]
        def uniq(a,t=3):
            o=[]
            for z in sorted(a):
                if not o or z-o[-1]>t: o.append(z)
            return o
        xs=uniq([g[0],g[2]]+[r['x0'] for r in v]);ys=uniq([g[1],g[3]]+[r['y0'] for r in h])
        out.append(dict(x0=g[0],x1=g[2],y0=g[1],y1=g[3],xs=xs,ys=ys,h=h,v=v))
    return out
def table(P,t,C):
    rows=[]
    for i in range(len(t['ys'])-1):
        a,b=t['ys'][i],t['ys'][i+1];r=[]
        for j in range(len(t['xs'])-1):
            x,y=t['xs'][j],t['xs'][j+1]
            c=[z for z in C if a-1<=(z['top']+z['bot'])/2<=b+1 and x-1<=(z['x0']+z['x1'])/2<=y+1]
            r.append(c)
        rows.append(r)
    return rows
def column(P,side):
    X0,X1=(0,421) if side==0 else (421,842);C=[c for c in P.C if X0<=(c['x0']+c['x1'])/2<X1];B=[]
    T=tables(P,X0,X1);used=set()
    NB=[r for r in P.R if r['c'] in('#eef1f8',) and r['w']>300 and X0<=r['x0']<X1]
    BAR=[r for r in P.R if r['c']=='#7a3b8c' and 1.2<r['w']<3.2 and r['h']>10 and X0<=r['x0']<X1 and r['x0']>X0+300]
    def take(f):
        o=[c for c in C if id(c) not in used and f(c)]
        for c in o: used.add(id(c))
        return o
    cy=lambda c:(c['top']+c['bot'])/2
    for t in T:
        c=take(lambda c:t['y0']-1<=cy(c)<=t['y1']+1 and t['x0']-2<=c['x0']<=t['x1']+2)
        R=table(P,t,c);H=[]
        rows=[[text(P,z) if z else '' for z in r] for r in R]
        hdr=bool(R and any(z['f'].startswith('Rancho') and abs(z['s']-11.2)<.3 or z['f'].startswith('Rancho') and abs(z['s']-10.1)<.2 for r in R[:2] for q in r for z in q))
        B.append(dict(k='tb',y=t['y0'],y1=t['y1'],rows=rows,hdr=hdr,nx=len(t['xs'])-1))
    for r in NB:
        c=take(lambda c:r['y0']-9<=cy(c)<=r['y1']+1)
        lab=[z for z in c if z['f'].startswith('Rancho')];b=[z for z in c if not z['f'].startswith('Rancho')]
        B.append(dict(k='nb',y=r['y0'],y1=r['y1'],t=text(P,b)))
    # one Arabic note can have several bars one under the other
    BAR.sort(key=lambda r:r['y0']);bars=[]
    for r in BAR:
        if bars and r['y0']-bars[-1][1]<2.5: bars[-1][1]=r['y1']
        else: bars.append([r['y0'],r['y1']])
    for a,b in bars:
        c=take(lambda c:a-2<=cy(c)<=b+2)
        if not c: continue
        ls=P.lines(fixmarks([dict(z) for z in c]));o=[];cur=[]
        for l in ls:
            en=not any(isR(z['t']) for z in l['C'])
            o.append((en,l))
        # paragraphs: a line that does not reach the left edge ends one
        par=[];
        for en,l in o:
            tx=text(P,l['C'],rtl=not en)
            par.append((en,tx,l['x0'],l['x1']))
        B.append(dict(k='ar',y=a,y1=b,lines=[[e,t,round(x0),round(x1)] for e,t,x0,x1 in par]))
    rest=[c for c in C if id(c) not in used]
    L=P.lines(rest)
    icons=sorted([(k['y0']+k['h']/2,k['x0']) for k in P.K if k['c']=='#d9608c' and 5<k['w']<7.5 and 7<k['h']<10 and X0<=k['x0']<X1])
    out=[]
    for l in L:
        c0=l['C'];st=collections.Counter((z['f'].split('-')[0],z['s'],z['c']) for z in c0 if z['t'].strip()).most_common(1)[0][0];fam,s,co=st
        ra=[z for z in c0 if z['f'].startswith('Rancho') and z['t'].strip()]
        rc=collections.Counter(z['c'] for z in ra).most_common(1)[0][0] if ra else None
        tx=''.join(z['t'] for z in c0).strip();n0=[z for z in c0 if z['t'].strip()]
        if re.match(r'^(History|Examination|Case|Picture|Operative)\b',tx) and n0[0]['c']=='#7a3b8c' and n0[0]['s']<9.6: k='meta'
        elif rc=='#1e2a30': k='topic'
        elif rc=='#ffffff' and len(ra)>1: k='part'
        elif rc=='#2e2e5e': k='sec'
        elif rc=='#c02e6c': k='q'
        elif rc=='#d9337a': k='nblab'
        elif rc: k='sub'
        elif co in('#6d5a7c',) or co=='#ffffff' and len(n0)<5: k='crumb'
        elif co=='#2f2e5e': k='cap'
        else: k='body'
        out.append(dict(k=k,y=l['y'],C=c0,x0=l['x0'],x1=l['x1'],s=s,co=co,fam=fam))
    return B,out,icons,(X0,X1)
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        P=Page(n)
        for side in (0,1):
            B,L,ic,_=column(P,side);print('=====',n,'LR'[side],'icons',[(round(y),round(x)) for y,x in ic])
            A=[(b['y'],b) for b in B]+[(l['y']-4,l) for l in L];A.sort(key=lambda z:z[0])
            for y,b in A:
                if b['k']=='tb': print('TABLE',b['hdr'],b['nx']);[print('    ',r) for r in b['rows']]
                elif b['k']=='nb': print('NB',b['t'])
                elif b['k']=='ar': print('AR');[print('    ',x) for x in b['lines']]
                else: print(b['k'],round(b['y']),round(b['x0']),b['s'],'|',text(P,b['C']))

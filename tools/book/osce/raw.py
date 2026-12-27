# the whole book -> raw.json : ordered blocks (topic, section, question, bullet, table, note, caption)
import re,json,collections,sys
from parse import Page,isR,isL
from blocks import column,text
def body(P,L,icons,X):
    """lines of running text -> bullets in reading order"""
    M=[]
    for y,x in icons: M.append(dict(y=y+2.5,x=x,l=1))
    for l in L:
        for i,c in enumerate(l['C']):
            if c['t']=='▪': M.append(dict(y=l['y'],x=c['x0'],l=2,sk=1))
            elif c['t']=='•' and (i==0 or c['x0']-l['C'][i-1]['x1']>12) and l['s']>=10: M.append(dict(y=l['y'],x=c['x0'],l=1,sk=1))
    # numbers of numbered lists: first letters of a line, "1."
    for l in L:
        t=''.join(c['t'] for c in l['C'])
        for m in re.finditer(r'(\d{1,2})\.',t):
            c=l['C'][m.start()]
            if c['c'] in('#d9337a','#be3e78','#c02e6c','#d9608c') and l['s']>=10: M.append(dict(y=l['y'],x=c['x0'],l=1,num=int(m.group(1)),skn=len(m.group(1))+1))
    M.sort(key=lambda m:(m['y'],m['x']))
    mid=X[0]+150;RM=[m for m in M if m['x']>mid]
    for m in M: m['C']=[]
    free=[]
    def owner(y,x,right,tl):
        c=[m for m in M if m['y']<=y+4 and (m in RM)==right and (not right or m['x']-4<=x)]
        return c[-1] if c else None
    # stretches where two bullets stand side by side
    for l in L:
        y=l['y'];rr=[m for m in RM if m['y']-5<=y<=m['y']+75];C=l['C'];left,right=C,[]
        if rr:
            xt=max(m['x'] for m in rr)-2
            a=[c for c in C if c['x0']<xt];b=[c for c in C if c['x0']>=xt]
            A=[c for c in a if c['t'].strip()];Bb=[c for c in b if c['t'].strip()]
            if Bb and (not A or Bb[0]['x0']-A[-1]['x1']>5): left,right=a,b
        for part,rt in((left,False),(right,True)):
            if not any(c['t'].strip() for c in part): continue
            m=owner(y,part[0]['x0'],rt,l)
            # a line further left than its bullet, or a very big gap: free paragraph
            if m is None or (not rt and part[0]['x0']<m['x']-3 and not m.get('sk')) or (m['C'] and y-max(c['y'] for c in m['C'])>24): free.append(dict(y=y,C=list(part),l=l))
            else: m['C']+=part
    for m in M:
        if m.get('sk') and m['C']:
            k=min((c for c in m['C'] if c['t'] in '▪•'),key=lambda c:(abs(c['x0']-m['x'])+abs(c['y']-m['y'])));m['C']=[c for c in m['C'] if c is not k]
        if m.get('num'):
            z=sorted([c for c in m['C'] if abs(c['y']-m['y'])<2.6 and c['x0']>=m['x']-1],key=lambda c:c['x0'])[:m['skn']];m['C']=[c for c in m['C'] if not any(c is q for q in z)]
    # order: left ones of a side-by-side stretch first
    G=[]
    for m in sorted(RM,key=lambda m:m['y']):
        if G and m['y']-G[-1][-1]['y']<62 and not any(z not in RM and z['y']>G[-1][-1]['y']+30 and z['y']<m['y']-8 and z['C'] and max(c['x1'] for c in z['C'])>mid+80 for z in M): G[-1].append(m)
        else: G.append([m])
    for g in G:
        top=g[0]['y'];end=max(max([c['y'] for c in m['C']] or [m['y']]) for m in g)
        lf=[m for m in M if m not in RM and top-6<=m['y']<=end+3 and (not m['C'] or max(c['x1'] for c in m['C'])<g[0]['x'])]
        e=max([end]+[max([c['y'] for c in m['C']] or [m['y']]) for m in lf])
        for i,m in enumerate(g): m['key']=e+.01*(i+1)
    out=[dict(k='b',l=m['l'],y=m.get('key',m['y']),yy=m['y'],x=m['x'],n=m.get('num'),t=text(P,m['C']) if m['C'] else '') for m in M]
    # free paragraphs
    f=[]
    for z in free:
        if f and z['y']-f[-1]['e']<17.5 and abs(z['C'][0]['x0']-f[-1]['x'])<14: f[-1]['C']+=z['C'];f[-1]['e']=z['y']
        else: f.append(dict(y=z['y'],e=z['y'],x=z['C'][0]['x0'],C=list(z['C'])))
    for z in f: out.append(dict(k='p',y=z['y'],x=z['x'],t=text(P,z['C'])))
    return out
def meta(P,C):
    C=sorted(C,key=lambda c:c['x0']);st=''.join(c['t'] for c in C if c['c']=='#7a3b8c').strip();rep=''.join(c['t'] for c in C if c['c'] in('#ffffff','#a3235c')).strip()
    b=[];last=None
    for c in C:
        if c['c']=='#3f2a52' and c['t'].strip():
            if last and c['x0']-last['x1']<3: b[-1]+=c['t']
            else: b.append(c['t'])
            last=c
    o=''.join(c['t'] for c in C if c['c']=='#55536a').strip()
    m=re.search(r'(\d+) times?',rep) or re.search(r'(\d+) times?',o)
    return dict(st=st,b=b,rep=int(m.group(1)) if m else (1 if 'once' in rep+o else 0),raw=(st+' | '+o+' | '+rep))
def run(pages):
    O=[]
    for n in pages:
        P=Page(n)
        for side in (0,1):
            B,L,ic,X=column(P,side);col=[]
            for b in B: col.append((b['y'],b))
            bl=[]
            i=0
            while i<len(L):
                l=L[i]
                if l['k'] in('q','sub','topic','sec','part'):
                    C=list(l['C']);j=i;y=l['y']
                    while j+1<len(L) and L[j+1]['k']==l['k'] and L[j+1]['y']-L[j]['y']<(20 if l['k']!='topic' else 26) and l['k'] in('q','topic','sub') : j+=1;C+=L[j]['C']
                    if l['k']=='sec': C=[c for c in C if c['f'].startswith('Rancho') and c['c']!='#ffffff' or c['c'] not in('#ffffff','#6d5a7c','#7a3b8c')]
                    col.append((y-6,dict(k=l['k'],y=y,t=text(P,C,base_bold=True))));i=j+1;continue
                if l['k']=='meta': col.append((l['y'],dict(k='meta',**meta(P,l['C']))));i+=1;continue
                if l['k'] in('crumb','nblab','part'): i+=1;continue
                if l['k']=='cap': col.append((l['y'],dict(k='cap',t=text(P,l['C']),y=l['y'])));i+=1;continue
                bl.append(l);i+=1
            for b in body(P,bl,ic,X): col.append((b['y'],b))
            col.sort(key=lambda z:z[0])
            for y,b in col: b.update(p=n,s='LR'[side]);b['y']=round(y,1);O.append(b)
    return O
if __name__=='__main__':
    R=run(range(1,97) if len(sys.argv)<2 else map(int,sys.argv[1:]))
    if len(sys.argv)<2: json.dump(R,open('raw.json','w'),ensure_ascii=False,indent=0);print(collections.Counter(b['k'] for b in R));sys.exit()
    for b in R:
        h=f"{b['p']}{b['s']} "
        if b['k']=='tb': print(h+'TB',b['hdr']);[print('      ',' | '.join(r)) for r in b['rows']]
        elif b['k']=='ar': [print(h+'AR',x) for x in b['lines']]
        elif b['k']=='b': print(h+'  '*b['l']+(f"{b['n']}. " if b.get('n') else '- ')+b['t'])
        elif b['k']=='meta': print(h+'META',b['st'],b['b'],b['rep'])
        else: print(h+b['k'].upper(),b['t'])

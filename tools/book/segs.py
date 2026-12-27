# splits the book's answer lines into steps and picks a model for every step
import re,json,lex
L='CRDSUTMIGVW'
def top(s,seps):
    """split s at the given separators, outside brackets and outside **bold** pairs"""
    o=[];d=0;i=0;st=0;b=False
    while i<len(s):
        if s.startswith('**',i): b=not b;i+=2;continue
        c=s[i]
        if c in '([': d+=1
        elif c in ')]': d=max(0,d-1)
        if d==0:
            for sp in seps:
                if s.startswith(sp,i) and i>st:
                    o.append(s[st:i]);st=i;i+=len(sp)-1;break
        i+=1
    o.append(s[st:]);return [x for x in o if x.strip()]
def close(parts):
    """bold opened in one part and closed in the next: close and reopen it"""
    o=[];b=False
    for p in parts:
        n=p.count('**');q=('**' if b else '')+p
        if n%2: b=not b
        if b: q+='**'
        o.append(q)
    return o
CUT=re.compile(r'^[\s,;:•→+/.&·–-]+|[\s,;:•→+/(&·–-]+$')
def lab(t,n=26):
    t=lex.plain(re.sub(r'~~.*?~~\s*→?','',t)) or lex.plain(t)
    t=re.sub(r'^(?:and|or|with|then|plus|e\.g\.)\s+','',CUT.sub('',t))
    t=CUT.sub('',t)
    if len(t)<=n: return t
    u=CUT.sub('',re.sub(r'\s*\([^()]*\)','',t))
    if 2<len(u)<=n: return u
    u=re.split(r'\s*(?:[:;→=]|\(|, | – )\s*',u)[0]
    if 2<len(u)<=n: return u
    k=t.rfind(' ',0,n);return CUT.sub('',t[:k if k>10 else n])+'…'
BR={'h':{'R.obst':'A.fb','R.stone':'A.fb'},'c':{'R.obst':'H.as'},'n':{}}
def models(s,br='n'):
    r=models0(s);return [(BR[br].get(a,a),b) for a,b in r]
def models0(s):
    """one step -> [(token, label)], at most four"""
    el=top(s,[', ','; ',' + ',' / ',' & ',' → ',' or ',' and ',' > ',' = '])
    out=[]
    if len(el)>1:
        for e in el:
            tk=lex.look(re.sub(r'~~.*?~~','',e))
            if tk and tk not in [x[0] for x in out]: out.append((tk,lab(e)))
    if len(out)>=2: return out[:4]
    tk=lex.look(re.sub(r'~~.*?~~','',s)) or lex.look(s)
    return [(tk or '?',lab(s))]
def steps(t):
    p=top(t,[' • '])
    return close(p)

def rowm(r,br='n'):
    """a table row: what the name looks like, then one model per answer cell"""
    nm=lex.look(r[0]);o=[(nm,lab(r[0]))] if nm else []
    ans=r[1:]
    cs=[models(c,br) for c in ans]
    if len(ans)==1:
        o+=[x for x in cs[0] if x[0]!='?' and x[0] not in [y[0] for y in o]]
    else:
        for c in cs:
            for x in c:
                if x[0]!='?' and x[0] not in [y[0] for y in o]: o.append(x);break
    return o[:4] or [('?',lab(r[0]))]

# Obstetrics OSCE book -> ordered blocks per page and column, with **bold**, ==highlight== kept and Arabic in reading order
import ext,re,json,unicodedata,collections
from ext import PL,col,AR
MIR={'(':')',')':'(','[':']',']':'[','{':'}','}':'{','«':'»','»':'«','“':'”','”':'“','<':'>','>':'<'}
FIX=str.maketrans({'ھ':'ه','ی':'ي','ک':'ك','ہ':'ه'})
def nf(t):
    if len(t)==1 and AR(t):
        if '\ufe70'<=t<='\ufe7f': return unicodedata.normalize('NFKC',t).replace(' ','').replace('ـ','')
        return unicodedata.normalize('NFKC',t).translate(FIX)
    return ''.join(nf(c) if len(t)>1 else c for c in t) if len(t)>1 else t
def isR(t): return any('\u0600'<=c<='\u06ff' and c not in '،؛؟ـ' or '\ufb50'<=c<='\ufeff' for c in t)
def isL(t): return bool(re.search(r'[A-Za-z0-9α-ω₀-₉]',t))
YEL='#fff6a0'
class Page:
    def __init__(s,n):
        s.n=n;p=s.p=PL.pages[n-1];s.C=[]
        for c in p.chars:
            t='\ufffd' if c['text'].startswith('(cid') else c['text'];m=c['matrix'];y=p.height-m[5]
            if c['top']>561 or c['bottom']<37: continue
            s.C.append(dict(t=t,x0=c['x0'],x1=c['x1'],y=y,top=c['top'],bot=c['bottom'],f=c['fontname'].split('+')[-1],s=round(c['size'],1),c=col(c)))
        s.R=[dict(x0=r['x0'],x1=r['x1'],y0=r['top'],y1=r['bottom'],w=r['width'],h=r['height'],c=col(r)) for r in p.rects]
        s.K=[dict(x0=r['x0'],x1=r['x1'],y0=r['top'],y1=r['bottom'],w=r['width'],h=r['height'],c=col(r)) for r in p.curves]
        Y=[r for r in s.R if r['c']==YEL]
        for c in s.C:
            mx=(c['x0']+c['x1'])/2;my=(c['top']+c['bot'])/2
            c['h']=any(r['x0']-.5<=mx<=r['x1']+.5 and r['y0']-1<=my<=r['y1']+1 for r in Y)
            c['b']='Bold' in c['f']
    def lines(s,C,tol=2.6):
        """chars -> visual lines (lists sorted left to right)"""
        C=sorted(C,key=lambda c:(c['y'],c['x0']));L=[]
        for c in C:
            for l in L[-3:]:
                if abs(l['y']-c['y'])<=tol: l['C'].append(c);break
            else: L.append({'y':c['y'],'C':[c]})
        for l in L: l['C'].sort(key=lambda c:c['x0']);l['x0']=min(c['x0'] for c in l['C'] if c['t'].strip() or 1);l['x1']=max(c['x1'] for c in l['C'])
        return sorted([l for l in L if any(c['t'].strip() for c in l['C'])],key=lambda l:l['y'])
def logical(C,rtl):
    """one visual line -> list of (text, style) in reading order"""
    C=[c for c in C]
    # a gap wider than a third of the size is a space
    V=[]
    for c in C:
        if V and c['x0']-V[-1]['x1']>c['s']*.22 and c['t']!=' ' and V[-1]['t']!=' ': V.append({**c,'t':' ','x0':V[-1]['x1'],'x1':c['x0']})
        V.append(c)
    if not rtl:
        # Arabic inside a left-to-right line is rare: turn each Arabic run round
        o=[];i=0
        while i<len(V):
            if isR(V[i]['t']):
                j=i
                while j+1<len(V) and (isR(V[j+1]['t']) or (V[j+1]['t'] in ' ،؟ـ' and any(isR(v['t']) for v in V[j+1:j+4]))): j+=1
                o+=[(nf(v['t']),v) for v in reversed(V[i:j+1])];i=j+1
            else: o.append((V[i]['t'],V[i]));i+=1
        return o
    # brackets: a pair belongs to a Latin run only when Latin text stands just before it (to its left) and nothing Arabic is inside
    st=[];own={}
    for k,v in enumerate(V):
        if v['t']=='(': st.append(k)
        elif v['t']==')' and st:
            p=st.pop();inn=V[p+1:k];q=p-1
            while q>=0 and V[q]['t']==' ': q-=1
            lat=not any(isR(z['t']) for z in inn) and any(re.match('[A-Za-z]',z['t']) for z in inn) and q>=0 and isL(V[q]['t']) and not re.match('[0-9]',next((z['t'] for z in inn if z['t'].strip()),'0'))
            own[p]=own[k]='L' if lat else 'R'
    N=len(V);T=[(v,own.get(k)) for k,v in enumerate(V)][::-1];o=[];i=0
    inrun=lambda z:isL(z[0]['t']) or z[1]=='L'
    while i<N:
        if inrun(T[i]):
            j=k=i
            while k+1<N and not isR(T[k+1][0]['t']) and T[k+1][1]!='R':
                k+=1
                if inrun(T[k]): j=k
            o+=[(v['t'],v) for v,_ in reversed(T[i:j+1])];i=j+1
        else: o.append((MIR.get(T[i][0]['t'],nf(T[i][0]['t'])),T[i][0]));i+=1
    return o
def mark(L,base_bold=False):
    """styled letters -> text with ** and == marks"""
    o='';B=H=False
    def tog(b,h):
        nonlocal o,B,H
        if B and not b: o=o.rstrip(' ')+'**'+(' ' if o.endswith(' ') else '');B=False
        if H and not h: o=o.rstrip(' ')+'=='+(' ' if o.endswith(' ') else '');H=False
        if h and not H: o+='==';H=True
        if b and not B: o+='**';B=True
    for i,(t,c) in enumerate(L):
        if t.strip()=='':
            if o and not o.endswith(' '): o+=' '
            continue
        tog((c['b'] and not base_bold),c['h']);o+=t
    tog(False,False)
    o=re.sub(r'\*\* \*\*',' ',o);o=re.sub(r'== ==',' ',o);o=re.sub(r'[ \t]+',' ',o)
    return o.strip()
def clean(t):
    t=t.replace('\u00a0',' ').replace('\u200f','').replace('\u200e','')
    t=re.sub(r'\*\*(\s*)\*\*',r'\1',t);t=re.sub(r'==(\s*)==',r'\1',t)
    return re.sub(r'\s+',' ',t).strip()
if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):
        P=Page(n)
        for side in (0,1):
            C=[c for c in P.C if (c['x0']>421)==bool(side)]
            print('=====',n,'LR'[side])
            for l in P.lines(C):
                r=sum(isR(c['t']) for c in l['C'])>sum(isL(c['t']) for c in l['C'])
                k=collections.Counter((c['f'][:12],c['s'],c['c']) for c in l['C']).most_common(1)[0][0]
                print(round(l['y']),round(l['x0']),k,'|',mark(logical(l['C'],r)))

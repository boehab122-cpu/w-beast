# raw.json -> oo_raw.json : one entry per question, extra box, checklist, core-knowledge list
import json,re,collections,sys
R=json.load(open('raw.json'))
META=re.compile(r'^\*\*(History|Examination|Case|Picture|Operative)\*\*(?: asked in batch \*\*([\d/ ]+?)(?: repeated (\d+) times?)?\*\*(?: asked (once))?)?$')
E=[];cur=None;ch=None;sec='';ty=None
def new(kind,title,b):
    global cur
    cur=dict(ch=ch,sec=sec,kind=kind,q=title,st='',b=[],rep=0,p=b['p'],s=b['s'],it=[],nb=[],ar=[],cap=[]);E.append(cur)
flag=[]
for i,b in enumerate(R):
    if b['p']<3: continue
    k=b['k'];t=b.get('t','')
    if k=='topic':
        ch=t;sec='';cur=None;continue
    if k=='part': continue
    if k=='sec':
        if t.lower().startswith('checklist') or not t: continue
        sec=t
        if t=='Core knowledge': new('core',t,b)
        else: cur=None if not cur or cur['it'] else cur
        continue
    if k=='sub':
        if re.match(r'^[A-D] \d+ · ',t) or re.match(r'^[A-D] (?:Partogram)$|^[2-6] Partogram$',t): continue
        new('x',t,b);continue
    if k=='q': new('q',t,b);continue
    if k=='meta': cur.update(st=b['st'],b=b['b'],rep=b['rep'] or (1 if b['b'] else 0));continue
    if k=='p':
        m=META.match(t)
        if m: cur.update(st=m.group(1),b=(m.group(2) or '').split(),rep=int(m.group(3) or 0) or (1 if m.group(2) else 0));continue
        if re.match(r'^(PART \d|Part \d ›)',t) or re.match(r'^\*\*[A-D]\*\* .*\d questions?',t) or re.match(r'^(\*\*\d+\*\* )',t) and b['y']<100: continue
    if k=='tb':
        h=' '.join(b['rows'][0]+(b['rows'][1] if len(b['rows'])>1 else []))
        if 'Checklist' in h or 'Can you say this' in h:
            new('check','Checklist',b);cur['it']=[dict(k='b',l=1,t=r[1]) for r in b['rows'] if re.match(r'^\*\*\d\*\*$',r[0])]
            if len(b['rows'])>8 or len(cur['it'])<4: flag.append(('check',b['p'],len(cur['it'])))
            continue
    if cur is None:
        if k in('cap','ar','nb','p','b','tb'): flag.append(('orphan',b['p'],b['s'],k,t[:60]))
        continue
    if k=='b': cur['it'].append(dict(k='b',l=b['l'],t=t,n=b.get('n'),x=b.get('x',0),yy=b.get('yy',b['y']),ps=[b['p'],b['s']]))
    elif k=='tb':
        last=next((x for x in reversed(cur['it']) if x['k']=='tb'),None);rows=b['rows']
        if last and last['h']==rows[0] and (last['p'],last['s'])!=(b['p'],b['s']): last['r']+=rows[1:];last['p'],last['s']=b['p'],b['s']
        else: cur['it'].append(dict(k='tb',h=rows[0] if b['hdr'] else [],r=rows[1:] if b['hdr'] else rows,p=b['p'],s=b['s']))
    elif k=='nb': cur['nb'].append(t)
    elif k=='ar':
        P=[];py=None
        for e,tx,x0,x1 in b['lines']: P.append([e,tx,x0,x1])
        cur['ar'].append(P)
    elif k=='cap': cur['cap'].append(t)
    elif k=='p': cur['it'].append(dict(k='p',t=t))
# a sub-point of the right column belongs to the heading beside it, not to a later one
for e in E:
    it=e['it'];ps=[]
    for z in it:
        if z.get('ps') and z['ps'] not in ps: ps.append(z['ps'])
    for P in ps:
        mid=(0 if P[1]=='L' else 421)+150
        H=[z for z in it if z.get('ps')==P and z['l']==1 and not z.get('n') and z['x']<=mid]
        for z in [z for z in it if z.get('ps')==P and z['l']==2 and z['x']>mid]:
            own=[h for h in H if h['yy']<=z['yy']+4]
            if not own: continue
            o=own[-1];i=it.index(o);k=it.index(z)
            now=next((h for h in reversed(it[:k]) if h.get('l')==1),None)
            if now is not o:
                it.pop(k);j=it.index(o)+1
                while j<len(it) and it[j].get('l')==2: j+=1
                it.insert(j,z);print('moved',e['q'][:40],'|',z['t'][:30],'->',o['t'][:40])
# lists set in two columns: left column first, then the right one; numbered lists by their number
for e in E:
    it=e['it'];i=0
    while i<len(it):
        if it[i]['k']!='b' or 'ps' not in it[i]: i+=1;continue
        j=i;num=bool(it[i].get('n'))
        while j+1<len(it) and it[j+1]['k']=='b' and it[j+1].get('ps') and it[j+1]['l']==it[i]['l'] and bool(it[j+1].get('n'))==num and (num or it[j+1]['ps']==it[i]['ps']): j+=1
        run=it[i:j+1]
        if len(run)>1 and (num or it[i]['l']==2):
            mid=(0 if run[0]['ps'][1]=='L' else 421)+150
            new=sorted(run,key=(lambda z:z['n']) if num else (lambda z:(z['x']>mid,z['yy'])))
            if new!=run: print('order',e['ch'][:14],e['q'][:30],[z['t'][:14] for z in run],'->',[z['t'][:14] for z in new])
            it[i:j+1]=new
        i=j+1
json.dump(E,open('oo_raw.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter(e['kind'] for e in E);print(len(E),c)
print(len(flag),[f for f in flag if f[1] not in(91,92,93)])
by=collections.OrderedDict()
for e in E: by.setdefault(e['ch'],[]).append(e)


#!/usr/bin/env python3
"""Text of an answer -> the line for the json file, with a model and a small name for every step.
python3 tools/suggest.py h "**Respiratory failure** • cor pulmonale, pneumothorax"      h chest, c cardiology, n nephrology
python3 tools/suggest.py h "LDH | ≤ ⅔ ULN | > ⅔ ULN"                                    a table row
Always look at the result (tools/sheet.py) and change what does not fit: it is a first guess from the words."""
import sys,re,json,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'book'))
import lex
from segs import steps,models,rowm,lab
# every drug family has its own bottle colour and a small reminder beside it
DRUG={}
for col,acc,names in [('b','turtle','BB CARVED LABETAL IVABRAD'),('p','ionCa','CCB VERAPAM NIFEDIP NICARD'),('r','dilat','ACEI ARB ENALAP'),('r','heart','ARNI VERICIG'),('k','dilat','NITRATE HYDRAL'),('k','lungs','BOSENT SILDEN RIOCIG PROSTA'),('t','tap','THIAZID LOOP_40 ACETAZ'),('t','ionK','MRA MRA_100'),('t','water','TOLVAPT'),('y','lipid','STATIN'),('g','sugar','SGLT2 METFORM'),('n','drop','WARFARIN NOAC'),('n','plt','CLOPI'),('w','eye','DIGOXIN'),('w','thyr','AMIOD'),('w','heart','QUINID RANOLAZ NICORAN'),('','battery','LITHIUM'),('','tea','THEOPH'),('','moon','MONTELU'),('','fire','NSAID'),('','F.gout','COLCH'),('','shield.weak','IMMUNO TACROL MMF CYCLO'),('g','germ','PENICIL FLUCLOX'),('','thyr','THYROX'),('','stom','PPI'),('','bonep','BISPHOS'),('','lock','BINDER'),('','baby','METHYLD'),('','R.prost','ALPHA'),('','lungs','ROFLUM')]:
    for n in names.split(): DRUG[n]=('rx.'+col if col else 'rx',acc)
def dress(tok):
    o=[]
    for t in re.split(r'~(?=[A-Za-z#])',tok):
        m=re.match(r'^rx((?:\+[A-Za-z.]+)*)#(\w+)$',t)
        if m and m.group(2) in DRUG:
            b,a=DRUG[m.group(2)];t=f"{b}+{a}{m.group(1)}#{m.group(2)}"
        t=re.sub(r'^hand(?=$|[+#])','palmh',t);t=re.sub(r'^finger(?=$|[+#])','fingr',t)
        o.append(t)
    return '~'.join(o)
NUM=re.compile(r'[<>≥≤]\s*\d[\d.,]*(?:\s*/\s*\d+)?(?:\s*[–-]\s*\d[\d.,]*)?\s*%?')
def num(s):
    m=NUM.search(lex.plain(s))
    if not m: return ''
    t=re.sub(r'\s','',m.group(0)).replace('–','-').replace(',','').rstrip('.')
    return t if len(t)<=8 else ''
def line(text,br='n',b=''):
    if ' | ' in text:
        r=[x.strip() for x in text.split(' | ')];P=rowm(r,br);e={'r':r,'v':[dress('~'.join(t for t,_ in P))]}
        if len(P)>1: e['l']=[[l for _,l in P]]
        return e
    S=steps(text);v=[];l=[]
    for s in S:
        P=models(s,br)
        if len(P)==1:
            t,n=P[0]
            if '#' not in t and t!='?' and num(s): t+='#'+num(s)
            P=[(t,n)]
        v.append(dress('~'.join(t for t,_ in P)));l.append([n for _,n in P])
    e={'t':S,'v':v,'l':l}
    if b: e['b']=b
    return e
if __name__=='__main__':
    for t in sys.argv[2:]: print(json.dumps(line(t,sys.argv[1]),ensure_ascii=False,separators=(',',':')))

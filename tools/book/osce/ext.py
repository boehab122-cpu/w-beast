# chars of the book -> lines with style, column by column, Arabic put back in reading order
import pdfplumber,unicodedata,re,sys,json,warnings,logging
logging.disable(logging.CRITICAL);warnings.filterwarnings('ignore')
import os
PL=pdfplumber.open(os.environ.get('BOOK','book.pdf'))
AR=lambda c:'\u0600'<=c<='\u06ff' or '\ufb50'<=c<='\ufdff' or '\ufe70'<=c<='\ufeff'
def norm(t): return ''.join(unicodedata.normalize('NFKC',c) if AR(c) else c for c in t)
def col(c):
    c=c.get('non_stroking_color')
    if c is None: return ''
    if isinstance(c,(int,float)): c=(c,c,c)
    if any(isinstance(x,str) for x in c): return 'pattern'
    if len(c)==1: c=(c[0],)*3
    return '#%02x%02x%02x'%tuple(round(max(0,min(1,x))*255) for x in c[:3])
def chars(n):
    p=PL.pages[n-1];o=[]
    for c in p.chars:
        t=c['text']
        if t.startswith('(cid'): t='\ufffd'
        o.append(dict(t=t,x0=c['x0'],x1=c['x1'],y0=c['top'],y1=c['bottom'],f=c['fontname'].split('+')[-1],s=round(c['size'],1),c=col(c),m=c.get('matrix')))
    return p,o
if __name__=='__main__':
    n=int(sys.argv[1]);p,C=chars(n)
    import collections
    k=collections.Counter((c['f'],c['s'],c['c']) for c in C)
    for a,b in k.most_common(): print(b,a,''.join(c['t'] for c in C if (c['f'],c['s'],c['c'])==a)[:70])
    print(len(p.rects),len(p.lines),len(p.curves))

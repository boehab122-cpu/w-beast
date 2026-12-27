# W Beast: the icon and the cover as clean vector shapes.
# python3 tools/cover/beast.py  writes icon.svg, maskable.svg, favicon.svg and cover.svg into the current folder, and cover.jpg into the site.
# A new subject: add its name to the lines of the cover below. The lettering needs the font Archivo Black on the computer.
import math,sys
INK='#12171a'
def cat(P,close=False):
    d=f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    n=len(P)
    for i in range(n-1):
        a=P[max(i-1,0)];b=P[i];c=P[i+1];e=P[min(i+2,n-1)]
        d+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d
def spl(P,u):
    n=len(P)-1;x=min(max(u,0),1)*n;i=min(n-1,int(x));t=x-i
    g=lambda k:P[min(max(k,0),n)]
    a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
    return tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1))
def coil(G,loops,r,start):
    P=list(start)
    N=loops*8
    for k in range(N+1):
        th=k/8*2*math.pi+math.pi;x,y=spl(G,k/N);P.append((x+r*math.cos(th),y-r*.62*math.sin(th)))
    return cat(P)
DEFS=f'''
<linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#eaf2f4"/></linearGradient>
<linearGradient id="shell" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8f938f"/><stop offset="1" stop-color="#5c605e"/></linearGradient>
<linearGradient id="pad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2b2f31"/><stop offset="1" stop-color="#454a4b"/></linearGradient>
<linearGradient id="gbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34393f"/><stop offset=".45" stop-color="#181b1f"/><stop offset="1" stop-color="#0c0e10"/></linearGradient>
<linearGradient id="guard" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c42a33"/><stop offset="1" stop-color="#871019"/></linearGradient>
<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f9fa"/><stop offset=".5" stop-color="#b9c2c8"/><stop offset="1" stop-color="#e2e8eb"/></linearGradient>
<linearGradient id="maple" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c780"/><stop offset="1" stop-color="#d3954a"/></linearGradient>
<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#d99a35"/></linearGradient>
<linearGradient id="drum" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2e32"/><stop offset=".35" stop-color="#565c62"/><stop offset="1" stop-color="#23272a"/></linearGradient>
<radialGradient id="skin" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#ccd4d8"/></radialGradient>
<radialGradient id="grille" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#f2f5f6"/><stop offset="1" stop-color="#8d989e"/></radialGradient>
<linearGradient id="nose" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbc3dc"/><stop offset="1" stop-color="#f08fbb"/></linearGradient>
'''
BODY='M500 290C474 290 458 312 440 340C408 392 388 462 346 522C300 588 218 662 180 756C150 830 128 900 138 986C148 1070 176 1170 226 1300L892 1300C944 1180 980 1070 976 980C974 902 936 816 904 744C870 668 828 596 792 524C758 456 720 384 672 330C654 308 636 290 610 290Z'
def mic():
    g=''
    g+=f'<path d="M172 506L208 760" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M173 512L208 760" stroke="#6d777d" stroke-width="7" stroke-linecap="round"/>'
    g+=f'<path d="M120 548C86 590 122 640 188 668" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
    g+=f'<g transform="translate(222 474) rotate(145)"><path d="M26 -25L122 -13C132 -11 132 11 122 13L26 25Z" fill="#23282c" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><path d="M44 -10L114 -4" stroke="#5c666d" stroke-width="7" stroke-linecap="round"/><rect x="22" y="-31" width="16" height="62" rx="7" fill="url(#chrome)" stroke="{INK}" stroke-width="10"/></g>'
    g+=f'<circle cx="222" cy="474" r="41" fill="url(#grille)" stroke="{INK}" stroke-width="12"/><g clip-path="url(#mg)" stroke="#6b767c" stroke-width="4" fill="none">'+''.join(f'<path d="M{150+i*17} 420L{230+i*17} 530M{300-i*17} 420L{220-i*17} 530"/>' for i in range(-1,7))+'</g><path d="M198 452C206 443 217 439 228 441" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none"/>'
    return g
def band():
    return f'''<path d="M350 290C354 190 456 144 558 144C660 144 762 190 768 290L732 298C722 216 640 188 558 188C476 188 396 216 386 298Z" fill="url(#shell)" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>
<path d="M386 298C396 216 476 188 558 188C640 188 722 216 732 298L708 306C698 244 630 217 558 217C486 217 420 244 410 306Z" fill="url(#pad)" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>
<path d="M376 246C400 194 474 164 552 163" fill="none" stroke="#c9ccc6" stroke-width="9" stroke-linecap="round" opacity=".75"/>
<path d="M352 288L388 296L374 366L332 356Z" fill="#9ea39f" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><path d="M730 296L766 288L796 352L754 366Z" fill="#9ea39f" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'''
def cup(dial=True):
    g=f'<rect x="8" y="-100" width="54" height="200" rx="27" fill="url(#pad)" stroke="{INK}" stroke-width="13"/><path d="M44 -66C49 -30 49 26 44 64" stroke="#6b7172" stroke-width="7" stroke-linecap="round" fill="none"/>'
    g+=f'<path d="M20 -88L-12 -88C-44 -82 -60 -42 -60 0C-60 42 -44 82 -12 88L20 88Z" fill="url(#shell)" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    if dial: g+=f'<path d="M-66 -42L-38 -36C-26 -20 -26 20 -38 36L-66 42Z" fill="#6d726f" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><ellipse cx="-66" cy="0" rx="21" ry="42" fill="#b2b6b1" stroke="{INK}" stroke-width="11"/><ellipse cx="-68" cy="-3" rx="8" ry="22" fill="#d9dcd7"/>'
    g+=f'<path d="M-24 -92C-18 -52 -10 -30 -6 -4" stroke="{INK}" stroke-width="35" stroke-linecap="round" fill="none"/><path d="M-24 -92C-18 -52 -10 -30 -6 -4" stroke="#aeb3ae" stroke-width="14" stroke-linecap="round" fill="none"/><circle cx="-6" cy="-4" r="6.5" fill="{INK}"/>'
    return g
def eye(cx,cy,rx,ry,rot,flip=1):
    g=f'<g transform="translate({cx} {cy}) rotate({rot})">'
    g+=f'<ellipse rx="{rx}" ry="{ry}" fill="{INK}"/>'
    for a,b,r in((3,-3,5),(-3,3,-6),(4,2,11)): g+=f'<ellipse rx="{rx+a}" ry="{ry+b}" transform="rotate({r})" fill="none" stroke="{INK}" stroke-width="6"/>'
    g+=f'<path d="M{flip*rx*.60:.1f} {-ry*.30:.1f}C{flip*rx*.72:.1f} {ry*.18:.1f} {flip*rx*.42:.1f} {ry*.62:.1f} {flip*rx*.02:.1f} {ry*.74:.1f}C{flip*rx*.30:.1f} {ry*.42:.1f} {flip*rx*.44:.1f} {ry*.08:.1f} {flip*rx*.60:.1f} {-ry*.30:.1f}Z" fill="#fff"/>'
    g+='</g>'
    a=math.radians(rot);px=-rx*.26*flip;py=-ry*.42
    x=cx+px*math.cos(a)-py*math.sin(a);y=cy+px*math.sin(a)+py*math.cos(a)
    return g+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rx*.30:.1f}" fill="#fff"/>'
def face():
    g=eye(484,414,36,52,22,1)+eye(674,420,34,49,-26,-1)
    g+=f'<path d="M555 498C536 498 526 522 516 546C508 566 516 582 536 588C548 592 562 592 574 588C594 582 602 564 594 544C586 520 576 498 555 498Z" fill="url(#nose)"/><ellipse cx="546" cy="525" rx="11" ry="15" fill="#fff" opacity=".65" transform="rotate(12 546 525)"/>'
    g+=f'<path d="M508 570C518 584 532 594 546 596M602 568C594 584 580 594 564 596" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    g+=f'<path d="M478 672C500 652 524 646 548 654C574 648 606 660 626 684C606 712 576 724 548 722C518 720 496 700 478 672Z" fill="#f49cc3"/><path d="M506 700C530 716 572 720 600 704" fill="none" stroke="#fbcfe1" stroke-width="8" stroke-linecap="round" opacity=".9"/>'
    g+=f'<path d="M478 672C502 676 522 672 536 672C552 664 574 668 586 680C600 684 614 684 626 684C612 692 598 692 586 692C574 706 550 706 536 690C518 688 498 686 478 672Z" fill="{INK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><rect x="545" y="673" width="12" height="20" rx="4" fill="#fff"/><rect x="561" y="675" width="12" height="20" rx="4" fill="#fff"/>'
    return g
GB='M100 -30C128 -40 176 -50 212 -62C238 -72 238 -106 210 -110C168 -114 120 -98 82 -94C52 -92 34 -102 12 -120C-22 -148 -84 -150 -118 -114C-160 -66 -166 24 -140 76C-114 124 -60 134 -24 110C4 92 22 82 48 86C76 92 104 108 130 98C154 86 150 58 126 46C112 40 104 36 100 30Z'
GT='translate(480 896) rotate(-24.5)'
def guitar():
    g=f'<path d="{GB}" fill="url(#gbody)" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    g+='<path d="M-122 -84C-96 -128 -38 -132 -2 -104C24 -82 52 -76 86 -80C124 -84 168 -98 204 -94" fill="none" stroke="#7c868e" stroke-width="7" stroke-linecap="round" opacity=".85"/>'
    g+='<path d="M98 -36C130 -46 166 -54 194 -64C206 -70 204 -84 190 -84C152 -84 112 -72 78 -68C42 -66 14 -76 -10 -82C-36 -86 -54 -66 -58 -40C-62 0 -60 34 -44 60C-30 80 -6 66 16 60C46 52 82 68 108 74C126 76 128 60 114 52C106 46 100 42 98 34Z" fill="url(#guard)" stroke="#f4ecdd" stroke-width="7" stroke-linejoin="round"/>'
    g+=f'<path d="M-124 -34C-118 -52 -96 -54 -86 -40L-80 -22L-80 22L-86 40C-96 54 -118 52 -124 34Z" fill="url(#chrome)" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    for x in(24,64): g+=f'<rect x="{x}" y="-36" width="20" height="72" rx="9" fill="#f7f1e6" stroke="{INK}" stroke-width="8"/>'
    g+=f'<rect x="-40" y="-34" width="22" height="68" rx="6" fill="url(#chrome)" stroke="{INK}" stroke-width="8"/>'
    for x,y in((-66,88),(-28,86)): g+=f'<circle cx="{x}" cy="{y}" r="12" fill="url(#chrome)" stroke="{INK}" stroke-width="7"/>'
    # neck and headstock
    g+=f'<path d="M438 -18C454 -20 464 -30 482 -34L546 -42C570 -44 580 -24 568 -10C560 0 568 12 556 22C540 32 502 22 480 26C462 30 452 20 438 18Z" fill="url(#maple)" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    for i in range(4): x=482+i*21;g+=f'<path d="M{x} {-34-i*2.6:.0f}L{x} {-54-i*2.6:.0f}" stroke="{INK}" stroke-width="9"/><ellipse cx="{x}" cy="{-60-i*2.6:.0f}" rx="9" ry="8" fill="#e6ebee" stroke="{INK}" stroke-width="7"/>'
    g+=f'<path d="M92 -23L440 -17L440 17L92 23Z" fill="url(#maple)" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    x=440;L=470;fr=[]
    for k in range(1,21): fr.append(440-L*(1-2**(-k/12)))
    g+=''.join(f'<path d="M{x:.0f} -16V16" stroke="#7a4a1c" stroke-width="3.6"/>' for x in fr if x>104)
    for i in(2,4,8,11,14):
        g+=f'<circle cx="{(fr[i-1]+fr[i])/2:.0f}" cy="0" r="3.9" fill="{INK}"/>'
    g+=''.join(f'<path d="M-30 {y*1.5:.1f}L438 {y:.1f}" stroke="#fdfefe" stroke-width="2.6" opacity=".9"/>' for y in(-11.5,-4.6,4.6,11.5))
    # fretting paw, from the little hand mark in the drawing
    for i in range(3): g+=f'<rect x="{268+i*27}" y="-35" width="28" height="{44-i*2}" rx="14" fill="#fff" stroke="{INK}" stroke-width="11"/>'
    return g
def tom(x,y,w,h,t=9):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="url(#drum)" stroke="{INK}" stroke-width="10"/><rect x="{x-3}" y="{y-t}" width="{w+6}" height="{t*2}" rx="{t*.8}" fill="url(#chrome)" stroke="{INK}" stroke-width="8"/><rect x="{x-3}" y="{y+h-t*.8}" width="{w+6}" height="{t*1.7}" rx="{t*.7}" fill="url(#chrome)" stroke="{INK}" stroke-width="8"/>'
def drums():
    L=lambda d,w=12:f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    g=L('M714 872V1310')+L('M952 850L938 950')+L('M902 1000L886 1310M934 1000L946 1310',11)+L('M834 900V952M866 900V952',13)
    g+=tom(742,934,80,86)+tom(884,940,70,56)
    g+=f'<circle cx="850" cy="1010" r="86" fill="#30363a" stroke="{INK}" stroke-width="13"/><circle cx="850" cy="1010" r="66" fill="url(#skin)" stroke="{INK}" stroke-width="9"/>'
    g+=f'<path d="M814 986L831 1038L850 1000L869 1038L886 986" fill="none" stroke="#c2452d" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/>'
    g+=tom(768,860,66,50)+tom(868,856,66,50)
    g+=f'<ellipse cx="714" cy="870" rx="50" ry="14" transform="rotate(13 714 870)" fill="url(#brass)" stroke="{INK}" stroke-width="10"/><ellipse cx="954" cy="846" rx="47" ry="14" transform="rotate(-12 954 846)" fill="url(#brass)" stroke="{INK}" stroke-width="10"/>'
    return g
ARM='M726 786C718 842 786 880 800 985L912 985C910 890 876 810 808 754Z'
def beast(kit=True,m=True,simple=False):
    if simple: kit=m=False
    g=''
    if m: g+=mic()
    g+=band()
    sh='#c9dbe2'
    g+=f'<path d="{BODY}" fill="url(#fur)"/><g clip-path="url(#bd)">'
    g+=f'<path d="M690 300C740 420 752 520 800 610C858 716 926 806 920 936C916 1060 870 1190 806 1300L1100 1300L1100 300Z" fill="{sh}"/><path d="M420 380C372 520 262 650 214 780C172 900 188 1090 284 1300L60 1300L60 380Z" fill="#dfebef"/>'
    g+=f'<g fill="{sh}"><rect x="8" y="-100" width="54" height="200" rx="27" transform="translate(374 430) rotate(15.5)"/><rect x="8" y="-100" width="54" height="200" rx="27" transform="translate(784 442) rotate(-24) scale(-1 1)"/>'+('' if simple else f'<g transform="translate(10 20) {GT}"><path d="{GB}" stroke="{sh}" stroke-width="13"/><path d="M92 -26H440V26H92Z"/></g>')+'</g>'
    g+=f'</g><path d="{BODY}" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    g+=face()
    if not simple:
        g+=f'<path d="{coil([(286,582),(283,680),(268,780),(248,880),(262,970),(310,1070),(352,1170),(372,1270)],25,17,[(318,506),(314,532),(292,556)])}" fill="none" stroke="{INK}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M320 498L314 534" stroke="{INK}" stroke-width="19" stroke-linecap="round"/>'
    g+=f'<g transform="translate(360 420) rotate(15.5)">{cup()}</g><g transform="translate(796 430) rotate(-24) scale(-1 1)">{cup(False)}</g>'
    if not simple:
        g+=f'<path d="{ARM}" fill="#fff"/><g clip-path="url(#ar)"><path d="M806 754C866 804 908 884 912 990" fill="none" stroke="{sh}" stroke-width="44"/></g><path d="{ARM}" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
        g+=f'<g transform="{GT}">{guitar()}</g>'
    if kit: g+=drums()
    return g
CLIPS=f'<clipPath id="bd"><path d="{BODY}"/></clipPath><clipPath id="ar"><path d="{ARM}"/></clipPath><clipPath id="mg"><circle cx="222" cy="474" r="36"/></clipPath>'
BG={
'teal':('<radialGradient id="bg" cx=".5" cy=".36" r=".78"><stop offset="0" stop-color="#5fd0d6"/><stop offset=".45" stop-color="#2391a6"/><stop offset="1" stop-color="#0d3c50"/></radialGradient>','#fff'),
'gold':('<radialGradient id="bg" cx=".5" cy=".36" r=".8"><stop offset="0" stop-color="#ffe89a"/><stop offset=".5" stop-color="#ffc23d"/><stop offset="1" stop-color="#e98f1c"/></radialGradient>','#fff'),
'red':('<radialGradient id="bg" cx=".5" cy=".36" r=".8"><stop offset="0" stop-color="#ff9a62"/><stop offset=".5" stop-color="#e2502f"/><stop offset="1" stop-color="#7f1c1f"/></radialGradient>','#fff'),
}
def backdrop(x,y,w,h,name,cx=558,cy=330):
    d,c=BG[name]
    beams=''.join(f'<path d="M{cx} {cy}L{cx+1500*math.cos(a-b):.0f} {cy+1500*math.sin(a-b):.0f}L{cx+1500*math.cos(a+b):.0f} {cy+1500*math.sin(a+b):.0f}Z"/>' for a,b in ((k*math.pi/8+math.pi/16,math.pi/32) for k in range(16)))
    return d,f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#bg)"/><g fill="{c}" opacity=".10">{beams}</g>'
def svg(view,name='teal',size=1024,**k):
    x,y,w,h=view;d,b=backdrop(x,y,w,h,name)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{size}" height="{round(size*h/w)}"><title>W Beast</title><defs>{DEFS}{d}{CLIPS}</defs>{b}{beast(**k)}</svg>'
if __name__=='__main__':
    open('icon.svg','w').write(svg((66,92,980,980)))
    open('maskable.svg','w').write(svg((-64,-30,1244,1244)))
    open('favicon.svg','w').write(svg((224,112,668,668),size=64,simple=True))
    d,b=backdrop(0,0,1200,630,'teal',cx=330,cy=250)
    T=lambda x,y,sz,t,fill,sw:f'<text x="{x}" y="{y}" font-family="Archivo Black" font-size="{sz}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round" letter-spacing="-1">{t}</text>'
    open('cover.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630"><defs>{DEFS}{d}{CLIPS}</defs>{b}<g transform="translate(-44 -66) scale(.67)">{beast()}</g>{T(646,262,112,"W Beast","#fff",19)}{T(650,334,38,"Obstetrics","#ffd966",10)}{T(650,386,38,"Internal Medicine","#ffd966",10)}{T(650,438,38,"Obstetrics OSCE","#ffd966",10)}{T(650,500,31,"answers in 3D","#fff",9)}</svg>')
    import os
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport={'width':1200,'height':630});g.set_content('<body style="margin:0">'+open('cover.svg').read()+'</body>');g.screenshot(path=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','cover.jpg'),type='jpeg',quality=90)

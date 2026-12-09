import random,math
R=random.Random(11)
P=[]
P.append("""<defs>
<linearGradient id="gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1424"/><stop offset=".55" stop-color="#26324d"/><stop offset="1" stop-color="#3e4a63"/></linearGradient>
<linearGradient id="yer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22301f"/><stop offset="1" stop-color="#0f160e"/></linearGradient>
<linearGradient id="cati" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a24"/><stop offset="1" stop-color="#4a2a12"/></linearGradient>
<radialGradient id="pencere" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".6" stop-color="#f6b54a"/><stop offset="1" stop-color="#c06a1e"/></radialGradient>
<radialGradient id="isik" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe6ff" stop-opacity=".55"/><stop offset="1" stop-color="#cfe6ff" stop-opacity="0"/></radialGradient>
<filter id="bulanik"><feGaussianBlur stdDeviation="6"/></filter><filter id="parilti"><feGaussianBlur stdDeviation="9"/></filter><filter id="ince"><feGaussianBlur stdDeviation="1.5"/></filter>
<filter id="gren" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .1 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
</defs>""")
P.append('<rect width="600" height="600" fill="url(#gok)"/>')
P.append('<ellipse cx="300" cy="460" rx="330" ry="260" fill="url(#isik)"/>')
for i in range(26):  # fırtına bulutları
    x=R.uniform(-40,640);y=R.uniform(-10,150);P.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(60,130):.0f}" ry="{R.uniform(25,50):.0f}" fill="{R.choice(["#2a3550","#33405e","#1d2740","#46557a"])}" opacity=".85" filter="url(#bulanik)"/>')
# ufuk tepeleri
P.append('<path d="M0 340 C80 322 160 332 240 326 C330 318 420 330 500 322 C550 318 580 326 600 324 V600 H0Z" fill="#1b2619"/>')
P.append('<rect x="0" y="340" width="600" height="260" fill="url(#yer)"/>')
for i in range(500):  # ıslak çimen
    x=R.uniform(0,600);y=R.uniform(345,600);s=(y-330)/270*12
    P.append(f'<path d="M{x:.0f} {y:.0f} q{R.uniform(-2,2):.1f} {-s*.6:.1f} {R.uniform(-3,3):.1f} {-s:.1f}" stroke="{R.choice(["#3d5a32","#2c4425","#55764a"])}" stroke-width="{.5+s/14:.1f}" fill="none" opacity=".75"/>')
# su birikintisi, şimşeği yansıtır
P.append('<ellipse cx="350" cy="585" rx="90" ry="12" fill="#9fc3ea" opacity=".35"/><ellipse cx="140" cy="520" rx="55" ry="7" fill="#9fc3ea" opacity=".18"/>')
# barınak: arka duvar ve ışıklı pencere (一)
P.append('<path d="M150 340 L295 150 L440 340Z" fill="#1a120c"/>')
P.append('<rect x="190" y="264" width="218" height="62" rx="4" fill="url(#pencere)" stroke="#3a2410" stroke-width="6"/>')
P.append('<path d="M262 264 V326 M336 264 V326 M190 295 H408" stroke="#3a2410" stroke-width="4"/>')
P.append('<ellipse cx="299" cy="295" rx="150" ry="55" fill="#f6b54a" opacity=".18" filter="url(#parilti)"/>')
# çatı (人): iki kanat, kiremit dokusu
for kanat in ('M295 102 L60 310 L104 344 L295 176Z','M295 102 L530 310 L498 344 L295 176Z'):
    P.append(f'<path d="{kanat}" fill="url(#cati)" stroke="#2e1a0a" stroke-width="3" stroke-linejoin="round"/>')
for i in range(1,12):
    t=i/12
    P.append(f'<path d="M{295-235*t+12:.0f} {102+208*t:.0f} L{295-0*t:.0f} {102+74*t+(176-102)*0:.0f}" stroke="#2e1a0a" stroke-width="1" opacity=".0"/>')
for i in range(1,10):
    t=i/10; yl=102+208*t; xl=295-235*t; ye=176-0
    P.append(f'<path d="M{xl:.1f} {yl:.1f} L{xl+44*t:.1f} {yl+34*t:.1f}" stroke="#2e1a0a" stroke-width="1.4" opacity=".55"/>')
    xr=295+235*t; P.append(f'<path d="M{xr:.1f} {yl:.1f} L{xr-32*t:.1f} {yl+34*t:.1f}" stroke="#2e1a0a" stroke-width="1.4" opacity=".55"/>')
P.append('<circle cx="295" cy="108" r="7" fill="#c9a46a" stroke="#2e1a0a" stroke-width="2"/>')
# yağmur
for i in range(260):
    x=R.uniform(-20,620);y=R.uniform(0,600);l=R.uniform(10,22)
    P.append(f'<path d="M{x:.0f} {y:.0f} l{-l*.25:.1f} {l:.1f}" stroke="#bcd3f0" stroke-width=".9" opacity="{R.uniform(.15,.45):.2f}"/>')
# şimşek (フ): yatay, sonra sola aşağı
def zik(noktalar,sap,adim):
    out=[noktalar[0]]
    for (x1,y1),(x2,y2) in zip(noktalar,noktalar[1:]):
        n=max(2,int(math.hypot(x2-x1,y2-y1)/adim))
        for k in range(1,n):
            t=k/n;out.append((x1+(x2-x1)*t+R.uniform(-sap,sap),y1+(y2-y1)*t+R.uniform(-sap,sap)))
        out.append((x2,y2))
    return "M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in out)
ana=zik([(128,398),(300,402),(440,400),(410,470),(372,540),(350,584)],9,26)
P.append(f'<path d="{ana}" fill="none" stroke="#9fc7ff" stroke-width="46" opacity=".35" filter="url(#parilti)" stroke-linejoin="round"/>')
P.append(f'<path d="{ana}" fill="none" stroke="#dff0ff" stroke-width="12" opacity=".9" filter="url(#ince)" stroke-linejoin="round"/>')
P.append(f'<path d="{ana}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"/>')
for (x0,y0),(x1,y1) in [((220,400),(205,436)),((360,402),(390,436)),((425,452),(462,470)),((385,515),(418,532))]:
    d=zik([(x0,y0),(x1,y1)],4,10); P.append(f'<path d="{d}" fill="none" stroke="#eaf5ff" stroke-width="2" opacity=".8"/>')
P.append('<ellipse cx="352" cy="588" rx="40" ry="10" fill="#e8f4ff" opacity=".6" filter="url(#ince)"/>')
GOVDE="".join(P)
def svg(icerik): return f'<svg viewBox="0 0 600 600" width="600" height="600" xmlns="http://www.w3.org/2000/svg">{icerik}</svg>'
GLIF='<text x="300" y="318" text-anchor="middle" dominant-baseline="central" font-size="504" font-weight="700" style="font-family:\'Noto Sans CJK JP\'">今</text>'
gren='<rect width="600" height="600" fill="#888" filter="url(#gren)"/>'
SADE=svg(GOVDE+gren)
OYUK=svg(GOVDE+gren+'<defs><mask id="m"><rect width="600" height="600" fill="#fff"/>'+GLIF.replace('<text','<text fill="#000"')+'</mask></defs><rect width="600" height="600" fill="#05070c" opacity=".62" mask="url(#m)"/>'+GLIF.replace('<text','<text fill="none" stroke="#fff7e0" stroke-width="2.5"'))
NOT="Çatının altında ışıklı pencere, önünde şimşek çakıyor: tam şimdi!"
EZBER="人 çatı + 一 ışıklı pencere + フ şimşek: çatı altındayken şimşek çaktı: şimdi"

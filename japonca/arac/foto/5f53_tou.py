import random,math
R=random.Random(33)
P=[]
P.append("""<defs>
<linearGradient id="gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb3e8"/><stop offset=".7" stop-color="#cfe8f7"/><stop offset="1" stop-color="#f3ecd2"/></linearGradient>
<linearGradient id="yer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fbf5a"/><stop offset="1" stop-color="#4f7d30"/></linearGradient>
<linearGradient id="saman" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3d27a"/><stop offset=".55" stop-color="#d9ae4f"/><stop offset="1" stop-color="#a87a2c"/></linearGradient>
<linearGradient id="direk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6e4521"/><stop offset=".5" stop-color="#9a6634"/><stop offset="1" stop-color="#5a3818"/></linearGradient>
<linearGradient id="iz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="1" stop-color="#ffffff" stop-opacity=".7"/></linearGradient>
<filter id="yumusak"><feGaussianBlur stdDeviation="5"/></filter><filter id="pus"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="gren" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .08 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
</defs>""")
P.append('<rect width="600" height="600" fill="url(#gok)"/>')
for i in range(7):  # bulutlar
    x=R.uniform(0,600);y=R.uniform(30,120);P.append(f'<g opacity=".85" filter="url(#pus)">'+"".join(f'<ellipse cx="{x+R.uniform(-40,40):.0f}" cy="{y+R.uniform(-8,8):.0f}" rx="{R.uniform(26,46):.0f}" ry="{R.uniform(12,20):.0f}" fill="#ffffff"/>' for _ in range(4))+'</g>')
P.append('<path d="M0 380 C100 350 200 370 300 356 C400 342 500 362 600 350 V600 H0Z" fill="#9cc2a0" opacity=".7"/>')
P.append('<path d="M0 420 C120 400 260 414 380 404 C470 397 540 408 600 402 V600 H0Z" fill="url(#yer)"/>')
for i in range(420):
    x=R.uniform(0,600);y=R.uniform(410,600);s=(y-400)/200*12
    P.append(f'<path d="M{x:.0f} {y:.0f} q{R.uniform(-2,2):.1f} {-s*.6:.1f} {R.uniform(-3,3):.1f} {-s:.1f}" stroke="{R.choice(["#a7cc6e","#6f9e45","#88b858"])}" stroke-width="1" fill="none" opacity=".85"/>')
for i in range(5):  # yere düşmüş oklar
    x=R.uniform(30,560);y=R.uniform(575,595);a=R.uniform(-20,20)
    P.append(f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})"><line x1="{x-34:.0f}" y1="{y:.0f}" x2="{x+34:.0f}" y2="{y:.0f}" stroke="#7a4a24" stroke-width="2.5"/><path d="M{x+34:.0f} {y-4:.0f} l8 4 l-8 4z" fill="#6d7680"/><path d="M{x-34:.0f} {y:.0f} l-8 -5 M{x-30:.0f} {y:.0f} l-8 -5 M{x-34:.0f} {y:.0f} l-8 5 M{x-30:.0f} {y:.0f} l-8 5" stroke="#d7261e" stroke-width="2"/></g>')
# ヨ: sağda direk, üç saman balyası
P.append('<rect x="430" y="276" width="66" height="312" rx="6" fill="url(#direk)" stroke="#4a2e14" stroke-width="2"/>')
for i in range(12): P.append(f'<path d="M{438+R.uniform(0,40):.0f} {290+i*24} v{R.uniform(10,18):.0f}" stroke="#4a2e14" stroke-width="1" opacity=".5"/>')
def balya(x0,y0,x1,y1):
    o=[f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="url(#saman)" stroke="#8a6224" stroke-width="2"/>']
    for _ in range(int((x1-x0)*1.6)):
        x=R.uniform(x0+4,x1-4);y=R.uniform(y0+4,y1-6)
        o.append(f'<path d="M{x:.0f} {y:.0f} l{R.uniform(-8,8):.1f} {R.uniform(3,9):.1f}" stroke="{R.choice(["#b5852f","#f7e09a","#c9973c"])}" stroke-width=".9" opacity=".8"/>')
    for bx in (x0+(x1-x0)*.3,x0+(x1-x0)*.7): o.append(f'<rect x="{bx-3:.0f}" y="{y0}" width="6" height="{y1-y0}" fill="#7a3b1f" opacity=".85"/>')
    o.append(f'<ellipse cx="{x0+6}" cy="{(y0+y1)/2}" rx="8" ry="{(y1-y0)/2-2}" fill="#e9c565" stroke="#8a6224" stroke-width="1.5"/>')
    o.append(f'<rect x="{x0}" y="{y1-4}" width="{x1-x0}" height="6" fill="#000" opacity=".15" filter="url(#pus)"/>')
    return "".join(o)
P.append(balya(110,282,436,344)); P.append(balya(128,390,436,452)); P.append(balya(98,498,436,560))
# hedef (üst balyada)
for r,c in ((28,"#ffffff"),(22,"#2f6fb0"),(16,"#d7261e"),(9,"#f6c445")): P.append(f'<circle cx="300" cy="313" r="{r}" fill="{c}" stroke="#333" stroke-width=".6"/>')
# ⺌: üç ok, hız izleriyle
def ok(x1,y1,x2,y2,iz_bas,iz_son):
    a=math.degrees(math.atan2(y2-y1,x2-x1)); L=math.hypot(x2-x1,y2-y1)
    o=[f'<line x1="{iz_bas[0]}" y1="{iz_bas[1]-30}" x2="{iz_son[0]}" y2="{iz_son[1]}" stroke="#ffffff" stroke-opacity=".22" stroke-width="50" stroke-linecap="round" filter="url(#yumusak)"/>']
    for k in range(4):
        dx=R.uniform(-20,20)
        o.append(f'<line x1="{iz_bas[0]+dx:.0f}" y1="{iz_bas[1]-40:.0f}" x2="{iz_son[0]+dx*.5:.0f}" y2="{iz_son[1]-60:.0f}" stroke="#ffffff" stroke-width="1.6" opacity=".55" stroke-linecap="round"/>')
    g=f'<g transform="rotate({a:.1f} {x1} {y1})">'
    g+=f'<rect x="{x1}" y="{y1-8}" width="{L:.1f}" height="16" rx="7" fill="#8a5a2b" stroke="#4a2e14" stroke-width="2"/>'
    g+=f'<path d="M{x1+6} {y1-7} H{L*.85+x1:.0f}" stroke="#c99a63" stroke-width="3" opacity=".7"/>'
    for s_,r in ((-1,"#d7261e"),(1,"#f2efe6")):
        g+=f'<path d="M{x1+4} {y1+s_*8} L{x1+70} {y1+s_*8} L{x1+50} {y1+s_*30} L{x1-14} {y1+s_*30}Z" fill="{r}" stroke="#7a1c16" stroke-width="1.5"/>'
        for t in range(6): g+=f'<path d="M{x1+t*10:.0f} {y1+s_*9} l-6 {s_*19}" stroke="#7a1c16" stroke-width=".8" opacity=".6"/>'
    g+=f'<rect x="{x1-16}" y="{y1-9}" width="10" height="18" rx="3" fill="#4a2e14"/></g>'
    o.append(g); return "".join(o)
P.append(ok(300,128,300,300,(300,140),(300,276)))
P.append(ok(137,150,190,312,(140,160),(176,256)))
P.append(ok(446,150,416,312,(445,160),(428,256)))
for x,y in ((300,300),(194,312),(414,312)): P.append(f'<circle cx="{x}" cy="{y+4}" r="5" fill="#5a3818" opacity=".7"/>')
GOVDE="".join(P)
def svg(icerik): return f'<svg viewBox="0 0 600 600" width="600" height="600" xmlns="http://www.w3.org/2000/svg">{icerik}</svg>'
GLIF='<text x="300" y="318" text-anchor="middle" dominant-baseline="central" font-size="504" font-weight="700" style="font-family:\'Noto Sans CJK JP\'">当</text>'
gren='<rect width="600" height="600" fill="#888" filter="url(#gren)"/>'
SADE=svg(GOVDE+gren)
OYUK=svg(GOVDE+gren+'<defs><mask id="m"><rect width="600" height="600" fill="#fff"/>'+GLIF.replace('<text','<text fill="#000"')+'</mask></defs><rect width="600" height="600" fill="#0b0d14" opacity=".6" mask="url(#m)"/>'+GLIF.replace('<text','<text fill="none" stroke="#fff7e0" stroke-width="2.5"'))
NOT="Üç ok yukarıdan iniyor (⺌), direğe bağlı üç saman balyasının (ヨ) üstündeki hedefe isabet!"
EZBER="⺌ üç ok + ヨ direğe bağlı üç saman balyası: oklar hedefe saplandı: isabet (ataru)"

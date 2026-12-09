import random,math
R=random.Random(21)
P=[]
P.append("""<defs>
<linearGradient id="gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc7e6"/><stop offset=".55" stop-color="#e9e1c4"/><stop offset="1" stop-color="#f6d79a"/></linearGradient>
<linearGradient id="yer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e9a4a"/><stop offset="1" stop-color="#3f6a2c"/></linearGradient>
<linearGradient id="kutuk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5e3b1a"/><stop offset=".5" stop-color="#8a5a2b"/><stop offset="1" stop-color="#4a2e14"/></linearGradient>
<linearGradient id="taze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3d9a8"/><stop offset="1" stop-color="#d9b47c"/></linearGradient>
<linearGradient id="celik" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6edf2"/><stop offset=".5" stop-color="#9aa8b4"/><stop offset="1" stop-color="#5f6c78"/></linearGradient>
<linearGradient id="huzme" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d6" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d6" stop-opacity="0"/></linearGradient>
<filter id="pus"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="gren" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="8"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .08 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
</defs>""")
P.append('<rect width="600" height="600" fill="url(#gok)"/>')
for i,(x,w) in enumerate([(520,90),(430,60),(250,70)]):
    P.append(f'<path d="M{x} -10 L{x+w} -10 L{x-120+w} 600 L{x-200} 600Z" fill="url(#huzme)" opacity=".6"/>')
def cam(x,y,h,renk):
    w=h*.36; return (f'<path d="M{x} {y-h} L{x+w*.5} {y-h*.6} L{x+w*.28} {y-h*.6} L{x+w*.75} {y-h*.2} L{x+w*.4} {y-h*.2} L{x+w} {y} L{x-w} {y} L{x-w*.4} {y-h*.2} L{x-w*.75} {y-h*.2} L{x-w*.28} {y-h*.6} L{x-w*.5} {y-h*.6}Z" fill="{renk}"/>')
for i in range(22): P.append(cam(R.uniform(-20,620),R.uniform(470,520),R.uniform(120,220),R.choice(["#9bb2a6","#8ea79a","#a9bdb1"])))
P.append('<rect x="0" y="440" width="600" height="80" fill="#f6efd6" opacity=".45" filter="url(#pus)"/>')
for i in range(14): P.append(cam(R.uniform(-20,620),R.uniform(560,590),R.uniform(160,260),R.choice(["#4f7350","#3f6243","#5a805a"])))
P.append('<path d="M0 560 C150 548 300 556 450 550 C520 547 570 552 600 550 V600 H0Z" fill="url(#yer)"/>')
for i in range(260):
    x=R.uniform(0,600);y=R.uniform(556,600);s=R.uniform(5,12)
    P.append(f'<path d="M{x:.0f} {y:.0f} q{R.uniform(-2,2):.1f} {-s*.6:.1f} {R.uniform(-3,3):.1f} {-s:.1f}" stroke="{R.choice(["#86a95c","#5f8a3e","#a7c46e"])}" stroke-width="1" fill="none"/>')
for i in range(40):  # talaş
    x=R.uniform(90,300);y=R.uniform(560,592)
    P.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(2,5):.1f}" ry="{R.uniform(1,2):.1f}" fill="#f0d29c" transform="rotate({R.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>')
# 木: gövde, kökler
P.append('<path d="M159 410 L142 420 L128 440 L111 460 L91 480 L68 500 L56 510 L69 522 L78 532 L87 542 L95 554 L107 542 L117 532 L127 522 L136 512 L144 502 L151 492 L159 482Z" fill="url(#kutuk)" stroke="#3a2410" stroke-width="1.5" stroke-linejoin="round"/>')
P.append('<path d="M217 418 L237 430 L250 440 L264 450 L276 460 L291 470 L281 482 L273 492 L264 502 L256 512 L250 512 L243 502 L234 492 L224 482 L217 472Z" fill="url(#kutuk)" stroke="#3a2410" stroke-width="1.5" stroke-linejoin="round"/>')
P.append('<rect x="158" y="318" width="60" height="268" fill="url(#kutuk)"/>')
for i in range(16):
    y=330+i*16; P.append(f'<path d="M{162+R.uniform(0,8):.0f} {y} q{R.uniform(4,10):.0f} 6 {R.uniform(12,20):.0f} 2 M{190+R.uniform(0,8):.0f} {y+8} q6 5 {R.uniform(10,18):.0f} 1" stroke="#3a2410" stroke-width="1.2" fill="none" opacity=".55"/>')
# 木 yatayı: iki kişilik testere
P.append('<rect x="70" y="360" width="232" height="34" rx="3" fill="url(#celik)" stroke="#4d5964" stroke-width="2"/>')
P.append('<path d="M74 394 '+" ".join(f"L{74+i*7+3.5} 410 L{74+(i+1)*7} 394" for i in range(32))+'Z" fill="#8995a1" stroke="#4d5964" stroke-width="1"/>')
for x in (64,296): P.append(f'<rect x="{x-6}" y="352" width="18" height="50" rx="6" fill="#8a5a2b" stroke="#4a2e14" stroke-width="2"/>')
P.append('<path d="M80 368 H290" stroke="#ffffff" stroke-width="2" opacity=".6"/>')
# 立 alt yatayı: taze kesilmiş kalas
P.append('<rect x="66" y="278" width="242" height="46" rx="8" fill="url(#taze)" stroke="#a67c45" stroke-width="2"/>')
for i in range(6): P.append(f'<path d="M74 {286+i*6} C150 {284+i*6+R.uniform(-2,2):.1f} 230 {288+i*6+R.uniform(-2,2):.1f} 300 {286+i*6}" stroke="#b88a52" stroke-width="1" fill="none" opacity=".6"/>')
for cx in (72,302): P.append(f'<ellipse cx="{cx}" cy="301" rx="8" ry="22" fill="#f8e6c2" stroke="#a67c45" stroke-width="1.5"/><ellipse cx="{cx}" cy="301" rx="4" ry="11" fill="none" stroke="#c9a46a" stroke-width="1"/>')
# 立: oduncu — bacaklar (noktalar), omzunda kütük (yatay), baş (üst)
P.append('<path d="M125 208 L101 219 L105 230 L108 240 L111 250 L114 260 L114 274 L144 274 L164 260 L161 250 L159 240 L156 230 L153 219 L149 208Z" fill="#2f4a6e"/><path d="M224 208 L220 219 L217 230 L214 240 L210 250 L206 260 L232 274 L255 274 L260 260 L265 250 L269 240 L273 230 L277 219 L257 208Z" fill="#2f4a6e"/>')
P.append('<rect x="108" y="266" width="58" height="12" rx="4" fill="#3a2410"/><rect x="200" y="266" width="62" height="12" rx="4" fill="#3a2410"/>')
P.append('<rect x="136" y="196" width="106" height="20" rx="6" fill="#b0473c"/>')
P.append('<rect x="72" y="160" width="232" height="46" rx="20" fill="url(#kutuk)" stroke="#3a2410" stroke-width="2"/>')
for i in range(7): P.append(f'<path d="M{90+i*30} 166 q8 16 0 34" stroke="#3a2410" stroke-width="1.3" fill="none" opacity=".5"/>')
for cx in (80,296): P.append(f'<ellipse cx="{cx}" cy="183" rx="10" ry="22" fill="#f3d9a8" stroke="#a67c45" stroke-width="1.5"/><ellipse cx="{cx}" cy="183" rx="5" ry="11" fill="none" stroke="#c9a46a"/>')
P.append('<g><path d="M118 172 q-6 10 4 18 M258 172 q6 10 -4 18" stroke="#f2c9a0" stroke-width="9" stroke-linecap="round" fill="none"/></g>')
P.append('<circle cx="188" cy="140" r="22" fill="#f2c9a0" stroke="#b0473c" stroke-width="2"/><path d="M162 132 Q188 104 214 132 Z" fill="#b0473c"/><rect x="158" y="128" width="60" height="7" rx="3" fill="#8a2f26"/>')
P.append('<circle cx="181" cy="144" r="2" fill="#3a2a1a"/><circle cx="195" cy="144" r="2" fill="#3a2a1a"/><path d="M182 152 q6 5 12 0" stroke="#3a2a1a" stroke-width="2" fill="none" stroke-linecap="round"/>')
# 斤 sol: genç huş fidanı (beyaz gövde), ノ: taze yapraklı dal
P.append('<path d="M321 150 L378 150 L378 350 L373 410 L366 450 L358 482 L347 512 L332 540 L319 562 L304 588 L296 588 L290 572 L280 562 L268 552 L258 540 L275 520 L287 500 L301 470 L310 440 L316 410 L320 360Z" fill="#f2efe6" stroke="#b7b2a5" stroke-width="2" stroke-linejoin="round"/>')
for i in range(13):
    y=225+i*28; P.append(f'<path d="M{(330 if y<420 else 330-(y-420)*.35)+R.uniform(0,14):.0f} {y} h{R.uniform(8,16):.0f}" stroke="#2b2b2b" stroke-width="{R.uniform(2,4):.1f}" stroke-linecap="round"/>')
P.append('<path d="M321 148 L391 148 L423 138 L451 128 L475 117 L492 116 L503 128 L514 138 L525 148 L531 160 L506 172 L477 182 L443 192 L402 202 L378 208 L321 212Z" fill="#9b7a55" stroke="#6e4521" stroke-width="1.5" stroke-linejoin="round"/>')
for i in range(38):
    t=R.random(); x=336+t*180+R.uniform(-8,8); y=200-t*62+R.uniform(-14,10)
    P.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(7,12):.0f}" ry="{R.uniform(4,6):.0f}" fill="{R.choice(["#7fc25a","#9bd86c","#5aa042","#b6e38a"])}" transform="rotate({R.uniform(-40,10):.0f} {x:.0f} {y:.0f})"/>')
# 斤 yatay + sağ dikey: balta (sap yere saplı, başı üstte)
P.append('<rect x="432" y="300" width="54" height="282" rx="10" fill="#a8723f" stroke="#5e3b1a" stroke-width="2"/>')
for i in range(10): P.append(f'<path d="M{440+R.uniform(0,30):.0f} {320+i*26} v{R.uniform(10,20):.0f}" stroke="#6e4521" stroke-width="1" opacity=".5"/>')
P.append('<path d="M322 286 H470 L528 268 C540 290 540 322 528 344 L470 330 H322Z" fill="url(#celik)" stroke="#4d5964" stroke-width="2.5"/>')
P.append('<path d="M520 272 C532 292 532 320 520 340" stroke="#ffffff" stroke-width="3" fill="none" opacity=".8"/><rect x="430" y="284" width="58" height="48" rx="4" fill="none" stroke="#4d5964" stroke-width="2"/>')
P.append('<path d="M330 296 H460" stroke="#ffffff" stroke-width="2" opacity=".5"/>')
GOVDE="".join(P)
def svg(icerik): return f'<svg viewBox="0 0 600 600" width="600" height="600" xmlns="http://www.w3.org/2000/svg">{icerik}</svg>'
GLIF='<text x="300" y="318" text-anchor="middle" dominant-baseline="central" font-size="504" font-weight="700" style="font-family:\'Noto Sans CJK JP\'">新</text>'
gren='<rect width="600" height="600" fill="#888" filter="url(#gren)"/>'
SADE=svg(GOVDE+gren)
OYUK=svg(GOVDE+gren+'<defs><mask id="m"><rect width="600" height="600" fill="#fff"/>'+GLIF.replace('<text','<text fill="#000"')+'</mask></defs><rect width="600" height="600" fill="#0b0d14" opacity=".6" mask="url(#m)"/>'+GLIF.replace('<text','<text fill="none" stroke="#fff7e0" stroke-width="2.5"'))
NOT="Oduncu taze kalasın üstünde (立), testere ağacı kesmiş (木); baltanın yanında yeni bir fidan (斤): yeni."
EZBER="立 kalasta duran oduncu + 木 testereyle kesilen ağaç + 斤 balta: taze kesilmiş odun, yanında yeni fidan: yeni"

import random,math
R=random.Random(7)
def sirt(y0,amp,adim,seed,x0=-20,x1=620):
    r=random.Random(seed);pts=[];y=y0
    for x in range(x0,x1+adim,adim):
        y=y0+amp*math.sin(x/97+seed)+amp*0.5*math.sin(x/37+seed*2)+r.uniform(-amp*.25,amp*.25);pts.append(f"{x},{y:.1f}")
    return "M"+" L".join(pts)+f" L{x1},600 L{x0},600Z"
P=[]
P.append("""<defs>
<linearGradient id="gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f2b4d"/><stop offset=".38" stop-color="#5b4a7a"/><stop offset=".62" stop-color="#e0796a"/><stop offset=".8" stop-color="#f6b26b"/><stop offset="1" stop-color="#fbd38d"/></linearGradient>
<radialGradient id="gunes" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7d6"/><stop offset=".25" stop-color="#ffe08a" stop-opacity=".95"/><stop offset=".6" stop-color="#ffb35c" stop-opacity=".35"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient>
<linearGradient id="cayir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f8f4e"/><stop offset=".5" stop-color="#4b6b34"/><stop offset="1" stop-color="#2c4420"/></linearGradient>
<linearGradient id="yolg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9c3a0"/><stop offset="1" stop-color="#a88763"/></linearGradient>
<linearGradient id="sug" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fd3f0"/><stop offset=".5" stop-color="#4f8fbf"/><stop offset="1" stop-color="#2d5f8a"/></linearGradient>
<linearGradient id="tahta" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8723f"/><stop offset=".5" stop-color="#8a5a2b"/><stop offset="1" stop-color="#5e3b1a"/></linearGradient>
<filter id="pus"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="gren" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
</defs>""")
P.append('<rect width="600" height="600" fill="url(#gok)"/>')
for i in range(40):  # yıldızlar
    P.append(f'<circle cx="{R.uniform(0,600):.0f}" cy="{R.uniform(0,110):.0f}" r="{R.uniform(.5,1.4):.1f}" fill="#fff" opacity="{R.uniform(.3,.9):.2f}"/>')
P.append('<circle cx="440" cy="205" r="130" fill="url(#gunes)"/><circle cx="440" cy="205" r="24" fill="#fff4cf"/>')
for y0,amp,c,s,blur in [(205,14,"#8a6f96",1,True),(222,16,"#6b5a7e",2,True),(238,10,"#4f4a64",3,False)]:
    P.append(f'<path d="{sirt(y0,amp,12,s)}" fill="{c}" {"filter=\"url(#pus)\"" if blur else ""}/>')
P.append('<rect x="0" y="246" width="600" height="354" fill="url(#cayir)"/>')
P.append(f'<path d="{sirt(250,4,10,9)}" fill="#5f7d41" opacity=".8"/>')
# nehir (𠃌): sağa, aşağı, sola kıvrılır
P.append('<path d="M276 310 C340 304 420 304 474 312 C476 380 474 460 468 520 C462 560 440 578 398 578 L270 566 L274 520 L388 518 C398 500 401 450 401 372 L278 372Z" fill="url(#sug)"/>')
for i in range(26):
    t=R.random();x=R.choice([R.uniform(285,465),R.uniform(405,465),R.uniform(280,460)]);y=R.choice([R.uniform(316,366),R.uniform(372,520),R.uniform(524,570)])
    P.append(f'<path d="M{x:.0f} {y:.0f} h{R.uniform(6,16):.0f}" stroke="#e8f6ff" stroke-width="1.4" opacity="{R.uniform(.3,.8):.2f}" stroke-linecap="round"/>')
# yol (ノ): ufuktan sol alta genişleyerek iner
P.append('<path d="M213 248 C211 300 206 350 196 388 C184 424 166 452 142 480 C112 512 80 538 18 600 L122 600 C158 560 192 526 214 495 C236 462 252 428 262 378 C274 330 282 290 285 248Z" fill="url(#yolg)"/>')
P.append('<path d="M213 248 C211 300 206 350 196 388 C184 424 166 452 142 480 C112 512 80 538 18 600" fill="none" stroke="#7d6346" stroke-width="2" opacity=".6"/>')
for i in range(220):
    t=R.random(); y=248+t*350; xl=213-(t**1.6)*195; xr=285-(t**1.3)*163
    x=R.uniform(min(xl,xr),max(xl,xr)); P.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{0.4+t*1.6:.1f}" fill="#6e5a43" opacity="{R.uniform(.25,.6):.2f}"/>')
# ağaçlar
def cam(x,y,h):
    w=h*.38; return (f'<rect x="{x-1.5}" y="{y-h*.18}" width="3" height="{h*.2}" fill="#3b2a1a"/>'
      f'<path d="M{x} {y-h} L{x+w*.55} {y-h*.55} L{x+w*.3} {y-h*.55} L{x+w*.75} {y-h*.15} L{x-w*.75} {y-h*.15} L{x-w*.3} {y-h*.55} L{x-w*.55} {y-h*.55}Z" fill="#23402a"/>')
for x,y,h in [(510,300,44),(545,306,52),(575,296,40),(530,380,70),(575,420,86),(520,500,96),(585,560,110),(60,300,40),(30,345,56),(120,330,46),(160,290,30)]:
    P.append(cam(x,y,h))
# çimen ve çiçekler (ön plan detayı)
for i in range(650):
    x=R.uniform(0,600);y=R.uniform(252,600)
    if 306<y<580 and 270<x<476: continue
    s=(y-240)/360*14
    P.append(f'<path d="M{x:.0f} {y:.0f} q{R.uniform(-3,3):.1f} {-s*.6:.1f} {R.uniform(-4,4):.1f} {-s:.1f}" stroke="{R.choice(["#86a95c","#5f8a3e","#a7c46e","#3f6a2c"])}" stroke-width="{.6+s/12:.1f}" fill="none" opacity=".8"/>')
for i in range(70):
    x=R.uniform(0,600);y=R.uniform(380,600)
    if 306<y<580 and 270<x<476: continue
    P.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(1.5,3.2):.1f}" fill="{R.choice(["#f4d35e","#f6f1e9","#e07a9a","#c3a6ff"])}"/>')
# yolcu (yolun üstünde, sol alta yürür)
P.append('''<g transform="translate(205 432) scale(1.15)"><ellipse cx="2" cy="40" rx="14" ry="3" fill="#000" opacity=".25"/>
<path d="M-2 14 L-8 38 M4 14 L10 37" stroke="#2f3b52" stroke-width="5" stroke-linecap="round"/>
<rect x="-8" y="-12" width="16" height="28" rx="6" fill="#b0473c"/><rect x="4" y="-10" width="11" height="18" rx="3" fill="#6b4a2b"/>
<path d="M-8 -2 L-18 14" stroke="#f2c9a0" stroke-width="4" stroke-linecap="round"/><path d="M-19 -6 L-22 40" stroke="#8a5a2b" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="0" cy="-19" r="7" fill="#f2c9a0"/><path d="M-11 -21 Q0 -34 11 -21Z" fill="#c9a46a"/></g>''')
# tabela (亠): direk ve sağı gösteren uzun tahta
P.append('<rect x="272" y="112" width="52" height="200" fill="url(#tahta)"/><path d="M272 112 L298 92 L324 112Z" fill="#5e3b1a"/><path d="M282 118 V300 M300 116 V305 M314 120 V300" stroke="#4a2e14" stroke-width=".8" opacity=".4"/>')
P.append('<path d="M72 190 H526 L560 218 L526 246 H72Z" fill="url(#tahta)" stroke="#4a2e14" stroke-width="2"/>')
for i in range(9):
    y=195+i*6;P.append(f'<path d="M80 {y} C200 {y+R.uniform(-2,2):.1f} 360 {y+R.uniform(-2,2):.1f} 520 {y}" stroke="#4a2e14" stroke-width=".7" opacity=".45" fill="none"/>')
P.append('<g fill="#3a2410"><circle cx="92" cy="218" r="4"/><circle cx="298" cy="218" r="4"/><circle cx="505" cy="218" r="4"/></g>')
GOVDE="".join(P)
def svg(icerik,boy=600): return f'<svg viewBox="0 0 600 600" width="{boy}" height="{boy}" xmlns="http://www.w3.org/2000/svg">{icerik}</svg>'
GLIF='<text x="300" y="318" text-anchor="middle" dominant-baseline="central" font-size="504" font-weight="700" style="font-family:\'Noto Sans CJK JP\'">方</text>'
gren='<rect width="600" height="600" fill="#888" filter="url(#gren)"/>'
SADE=svg(GOVDE+gren)
SILUET=svg(GOVDE+gren+GLIF.replace('<text','<text fill="#0b0d14" fill-opacity=".38" stroke="#fff7e0" stroke-opacity=".9" stroke-width="3"'))
OYUK=svg(GOVDE+gren+'<defs><mask id="m"><rect width="600" height="600" fill="#fff"/>'+GLIF.replace('<text','<text fill="#000"')+'</mask></defs><rect width="600" height="600" fill="#0b0d14" opacity=".62" mask="url(#m)"/>'+GLIF.replace('<text','<text fill="none" stroke="#fff7e0" stroke-width="2.5"'))

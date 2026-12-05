import json,sys
s=open("sablon.html").read()
k=json.dumps(json.load(open("kana.json")),ensure_ascii=False)
import subprocess, glob, re
YASAK=re.compile(r"<\s*(script|text|image|foreignObject|a|use|style)\b|\son\w+\s*=|href|javascript:|url\(",re.I)
def cizim_yukle():
    C=json.load(open("cizim_jp.json"))
    for f in sorted(glob.glob("cizim_parti_*.json")+glob.glob("sahne_parti_*.json")):
        try: P=json.load(open(f))
        except Exception as e: print("atlandı",f,e); continue
        for k,v in (P.get("resim") or {}).items():
            if not isinstance(v,str) or YASAK.search(v) or len(v)>4000: print("reddedildi",f,k); continue
            C["resim"].setdefault(k,v)
        C.setdefault("sahne",{})
        for k,v in (P.get("sahne") or {}).items():
            if not isinstance(v,str) or YASAK.search(v) or len(v)>5000: print("reddedildi",f,k); continue
            C["sahne"].setdefault(k,v)
        for k,v in (P.get("not") or {}).items():
            if (k in C["resim"] or k in C["sahne"]) and isinstance(v,str): C["not"].setdefault(k,v[:120])
    json.dump(C,open("cizim_tum.json","w"),ensure_ascii=False)
    print("çizim:",len(C["resim"]),"sahne:",len(C.get("sahne",{})))
    return C
subprocess.run(["python3","birlestir.py"],check=True)
K=json.load(open("kanji_tum.json"))
j=json.dumps(K,ensure_ascii=False)
open("gunesten_kanjiye.html","w").write(s.replace("__KANA__",k).replace("__KANJI__",j).replace("__EXTFONT__",open("ext_font.b64").read().strip() if __import__("os").path.exists("ext_font.b64") else "").replace("__CIZIM__",json.dumps(cizim_yukle(),ensure_ascii=False).replace("</","<\\/")))
print("ok")

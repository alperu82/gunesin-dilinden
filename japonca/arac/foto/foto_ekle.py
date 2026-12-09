"""Detaylı sahne ya da gerçek fotoğrafı karta ekler (yalnız veri/ dosyalarına yazar, sonra derler).
Kullanım: python3 -I foto_ekle.py <kanji> <harfli.png> <harfsiz.png> --not "..." --ezber "..." [--kaynak "Fotoğraf: ..., lisans"]
Görseller 800x800 WebP olur: veri/foto/<kod>-pencere.webp, <kod>-sade.webp."""
import sys,json,base64,os,argparse,subprocess
from PIL import Image
K=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a=argparse.ArgumentParser();a.add_argument("kanji");a.add_argument("harfli");a.add_argument("harfsiz")
a.add_argument("--not",dest="not_");a.add_argument("--ezber");a.add_argument("--kaynak");g=a.parse_args()
k=g.kanji;kod="-".join(format(ord(c),"x") for c in k);F={}
for ad,dosya in (("pencere",g.harfli),("sade",g.harfsiz)):
    p=f"{K}/veri/foto/{kod}-{ad}.webp";Image.open(dosya).convert("RGB").resize((800,800),Image.LANCZOS).save(p,"WEBP",quality=80,method=6)
    F[ad]="data:image/webp;base64,"+base64.b64encode(open(p,"rb").read()).decode()
if g.kaynak:F["kaynak"]=g.kaynak
yaz=lambda p,d:open(p,"w",encoding="utf-8").write(json.dumps(d,ensure_ascii=False,indent=1)+"\n")
fj=json.load(open(f"{K}/veri/foto.json",encoding="utf-8"));fj["foto"][k]=F;yaz(f"{K}/veri/foto.json",fj)
if g.not_:
    c=json.load(open(f"{K}/veri/cizim_tum.json",encoding="utf-8"));c["not"][k]=g.not_;yaz(f"{K}/veri/cizim_tum.json",c)
if g.ezber:
    kt=json.load(open(f"{K}/veri/kanji_tum.json",encoding="utf-8"))
    for x in kt:
        if x["kanji"]==k:x["ezber"]=g.ezber
    open(f"{K}/veri/kanji_tum.json","w",encoding="utf-8").write(json.dumps(kt,ensure_ascii=False,indent=1))
subprocess.run([sys.executable,"-I",f"{K}/arac/derle.py"],check=True);print("eklendi",k,kod)

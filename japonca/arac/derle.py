"""Sayfayı yalnız depodaki dosyalardan üretir: arac/sablon.html + veri/*.json + arac/ext_font.b64 → index.html
Kullanım: python3 -I arac/derle.py            (japonca/ klasöründen)
          python3 -I arac/derle.py --kontrol  (yazmadan, mevcut index.html ile aynı mı bakar)"""
import json,sys,os
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
oku=lambda p:open(os.path.join(K,p),encoding="utf-8").read()
js=lambda v:json.dumps(v,ensure_ascii=False)
def derle():
    s=oku("arac/sablon.html")
    foto=json.loads(oku("veri/foto.json"))["foto"]
    z=json.loads(oku("veri/zincir.json"))
    yer={"__KANA__":js(json.loads(oku("veri/kana.json"))),
         "__KANJI__":js(json.loads(oku("veri/kanji_tum.json"))),
         "__EXTFONT__":oku("arac/ext_font.b64").strip(),
         "__OKUMA__":js(json.loads(oku("veri/okuma_tum.json"))).replace("</","<\\/"),
         "__CIZIM__":js(json.loads(oku("veri/cizim_tum.json"))).replace("</","<\\/"),
         "__FOTO__":json.dumps(foto),
         "__OTOFOTO__":js(json.loads(oku("veri/foto_oto.json"))["foto"]).replace("</","<\\/"),
         "__ZINCIR__":js({"sira":z["sira"],"bag":z["bag"]}).replace("</","<\\/")}
    for a,b in yer.items():
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    return s
if __name__=="__main__":
    yeni=derle(); hedef=os.path.join(K,"index.html")
    if "--kontrol" in sys.argv:
        eski=open(hedef,encoding="utf-8").read()
        if eski==yeni: print("AYNI: index.html depodaki verilerle birebir üretiliyor"); sys.exit(0)
        i=next(i for i,(a,b) in enumerate(zip(eski,yeni)) if a!=b) if any(a!=b for a,b in zip(eski,yeni)) else min(len(eski),len(yeni))
        print("FARKLI, ilk fark karakter",i); print("eski:",eski[max(0,i-80):i+80]); print("yeni:",yeni[max(0,i-80):i+80]); sys.exit(1)
    open(hedef,"w",encoding="utf-8").write(yeni); print("yazıldı",len(yeni))

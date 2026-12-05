"""KANJIDIC2 (EDRDG, CC BY-SA 4.0) → kalan kanjilerin iskeleti: okunuş, çizgi, bileşen, sıklık.
Hedef: tüm jōyō (grade 1–6, 8) + en sık jinmeiyō (grade 9–10) ile toplam ≥ 2500.
Çıktı: iskelet.json (sıralı), partiler/parti_NNN.json"""
import json, os, sqlite3, glob
import jamdict_data
from jamdict import Jamdict

DB = glob.glob(os.path.dirname(jamdict_data.__file__) + "/*.db")[0]
c = sqlite3.connect(DB)
J = Jamdict()
HEDEF = 2500

mevcut = {k["kanji"] for k in json.load(open("kanji_tum.json"))}
rows = [(a,b,int(cc),int(d),int(e) if e else None,int(f) if f else None) for a,b,cc,d,e,f in c.execute("select ID,literal,stroke_count,grade,freq,jlpt from character where grade is not null").fetchall()]
joyo = [r for r in rows if r[3] in (1, 2, 3, 4, 5, 6, 8)]
jin = sorted([r for r in rows if r[3] in (9, 10)], key=lambda r: (r[4] is None, r[4] or 99999))
print("jōyō", len(joyo), "jinmeiyō", len(jin))
ek = HEDEF - len(joyo) - len([1 for k in mevcut if k not in {r[1] for r in joyo}])
secim = joyo + jin[:max(ek + 20, 0)]

K2R = str.maketrans({})
def kata2hira(s): return "".join(chr(ord(ch) - 0x60) if "ァ" <= ch <= "ヶ" else ch for ch in s)
try:
    import pykakasi
    kks = pykakasi.kakasi()
    def romaji(s): return "".join(x["hepburn"] for x in kks.convert(s))
except Exception:
    romaji = None

def okunuslar(cid):
    out = []
    for (gid,) in c.execute("select ID from rm_group where cid=?", (cid,)):
        for t, v in c.execute("select r_type,value from reading where gid=? and r_type in ('ja_on','ja_kun')", (gid,)):
            out.append({"tip": "on" if t == "ja_on" else "kun", "kana": v})
    return out

def anlam_en(cid):
    out = []
    for (gid,) in c.execute("select ID from rm_group where cid=?", (cid,)):
        out += [v for (v, l) in c.execute("select value,m_lang from meaning where gid=?", (gid,)) if not l or l == "en"]
    return out[:5]

iskelet = []
for cid, lit, sc, gr, fr, jl in secim:
    if lit in mevcut: continue
    try: kr = list(J.krad[lit])
    except Exception: kr = []
    iskelet.append({"kanji": lit, "cizgi": sc, "grade": gr, "freq": fr, "jlpt": jl,
                    "okunuslar_kd2": okunuslar(cid), "anlam_en": anlam_en(cid), "parcalar_krad": kr})
print("yeni iskelet:", len(iskelet), "toplam olacak:", len(iskelet) + len(mevcut))
json.dump(iskelet, open("iskelet.json", "w"), ensure_ascii=False, indent=0)

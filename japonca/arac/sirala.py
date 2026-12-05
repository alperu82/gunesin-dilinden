"""iskelet.json → öğrenme sırası, kök/dal ataması, kitap biçiminde okunuşlar, aday bileşikler, partiler.
Kaynak: KANJIDIC2 + JMdict (EDRDG, CC BY-SA 4.0) — yalnız iskelet ve doğrulama için.
Çıktı: partiler/p001.json … (her parti PARTI kanji), sira.json (özet)"""
import json, os, re, sqlite3, glob
import jamdict_data, pykakasi

PARTI = 80
DB = glob.glob(os.path.dirname(jamdict_data.__file__) + "/*.db")[0]
c = sqlite3.connect(DB)
kks = pykakasi.kakasi()


def hep(s):
    return "".join(x["hepburn"] for x in kks.convert(s))


def kun_bicim(v):
    """KANJIDIC 'つ.ぐ' → ('つ(ぐ)', 'tsu(gu)'); '-び' → ('-び', '-bi'); 'あ.かす' …"""
    on_ek = v.startswith("-")
    son_ek = v.endswith("-")
    g = v.strip("-")
    if "." in g:
        a, b = g.split(".", 1)
        kana, r = f"{a}({b})", f"{hep(a)}({hep(b)})"
    else:
        kana, r = g, hep(g)
    if on_ek: kana, r = "-" + kana, "-" + r
    if son_ek: kana, r = kana + "-", r + "-"
    return kana, r


def makron(r):
    for a, b in (("ou", "ō"), ("oo", "ō"), ("uu", "ū"), ("aa", "ā"), ("ii", "ī"), ("ee", "ē")):
        r = r.replace(a, b)
    return r


def on_bicim(v):
    return v, makron(hep(v)).upper().replace("Ō", "Ō")


VAR = {"⺅": "人", "亻": "人", "氵": "水", "扌": "手", "忄": "心", "灬": "火", "礻": "示", "衤": "衣",
       "犭": "犬", "⺌": "小", "⺾": "艹", "辶": "辶", "⻌": "辶", "⺍": "小", "⺹": "老", "⻖": "阝", "⻏": "阝",
       "罒": "目", "⺣": "火", "⺡": "水", "⺘": "手", "⺖": "心", "⺗": "心", "王": "王", "⺼": "月", "⻂": "衣"}

# ---- JMdict: yaygın kelimeler (öncelik etiketli) ----
PRI = {"news1": 3, "ichi1": 3, "spec1": 2, "gai1": 1, "news2": 1, "ichi2": 1, "spec2": 1}
kelime = {}
for kid, idseq, text in c.execute("select Kanji.ID, Kanji.idseq, Kanji.text from Kanji"):
    if not (2 <= len(text) <= 4): continue
    kelime.setdefault(text, [idseq, kid, 0])
for kid, p in c.execute("select kid, text from KJP"):
    pass
pri_by_kid = {}
for kid, p in c.execute("select kid, text from KJP"):
    pri_by_kid[kid] = max(pri_by_kid.get(kid, 0), PRI.get(p, 0) + (1 if p.startswith("nf") and int(p[2:] or 99) <= 12 else 0))
yaygin = {}
for text, (idseq, kid, _) in kelime.items():
    p = pri_by_kid.get(kid, 0)
    if p >= 2: yaygin[text] = (idseq, p)
print("yaygın bileşik:", len(yaygin))


def okunus_kelime(idseq):
    r = c.execute("select text from Kana where idseq=? limit 1", (idseq,)).fetchone()
    return r[0] if r else ""


def gloss(idseq):
    sid = c.execute("select ID from Sense where idseq=? limit 1", (idseq,)).fetchone()
    if not sid: return ""
    g = [t for (t,) in c.execute("select text from SenseGloss where sid=? and (lang is null or lang='eng') limit 3", (sid[0],))]
    return "; ".join(g)


HAN = re.compile(r"[一-鿿㐀-䶿々]")

tum = json.load(open("kanji_tum.json"))
iskelet = json.load(open("iskelet.json"))
# sıra: grade (1–6, 8, 9, 10), sonra sıklık (yoksa sona), sonra çizgi
iskelet.sort(key=lambda x: ({1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 8: 7, 9: 8, 10: 9}[x["grade"]], x["freq"] or 9999, x["cizgi"]))

bilinen = {k["kanji"]: int(k["id"][1:]) for k in tum}
no = max(bilinen.values())
out = []
for x in iskelet:
    no += 1
    lit = x["kanji"]
    parca = [VAR.get(p, p) for p in x["parcalar_krad"]]
    kokler = [p for p in dict.fromkeys(parca) if p in bilinen and p != lit]
    oku = []
    for o in x["okunuslar_kd2"]:
        if o["tip"] == "on":
            k, r = on_bicim(o["kana"]); oku.append({"tip": "on", "kana": k, "r": r})
        else:
            k, r = kun_bicim(o["kana"]); oku.append({"tip": "kun", "kana": k, "r": r})
    oku.sort(key=lambda o: o["tip"] != "on")
    # aday bileşikler: bu kanjiyi içeren yaygın kelimeler; diğer kanjileri önceden bilinenler öne
    adaylar = []
    for w, (idseq, p) in yaygin.items():
        if lit not in w: continue
        diger = [ch for ch in HAN.findall(w) if ch != lit and ch != "々"]
        bil = sum(1 for ch in diger if ch in bilinen)
        adaylar.append((bil == len(diger), p, bil, -len(w), w, idseq))
    adaylar.sort(reverse=True)
    aday = [{"jp": w, "kana": okunus_kelime(i), "r": makron(hep(okunus_kelime(i))), "en": gloss(i),
             "hepsi_bilinen": hb} for hb, p, b, l, w, i in adaylar[:10]]
    out.append({"no": no, "kanji": lit, "cizgi": x["cizgi"], "grade": x["grade"], "jlpt": x["jlpt"], "freq": x["freq"],
                "okunuslar_taslak": oku, "anlam_en": x["anlam_en"], "parcalar_krad": x["parcalar_krad"],
                "kok_adaylari": kokler, "tur": "turemis" if kokler else "kok", "aday_bilesikler": aday})
    bilinen[lit] = no

os.makedirs("partiler", exist_ok=True)
for i in range(0, len(out), PARTI):
    json.dump(out[i:i + PARTI], open(f"partiler/p{i // PARTI + 1:03d}.json", "w"), ensure_ascii=False, indent=1)
json.dump([{"no": o["no"], "kanji": o["kanji"], "tur": o["tur"], "grade": o["grade"]} for o in out],
          open("sira.json", "w"), ensure_ascii=False)
import collections
print(len(out), "kanji,", (len(out) + PARTI - 1) // PARTI, "parti;", collections.Counter(o["tur"] for o in out))
print(json.dumps(out[0], ensure_ascii=False)[:900])

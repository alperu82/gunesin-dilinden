"""Okuma metni doğrulayıcı. Kullanım: python3 -I okuma_kontrol.py okuma_parca_01.json [...]
Hata: sınır dışı kanji, eksik/yanlış biçimli okunuş, yapı. Uyarı: pykakasi okunuş farkı, düşük kapsama."""
import json, re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(os.path.join(D, "kanji_tum.json"), encoding="utf-8"))
NO = {k["kanji"]: int(k["id"][1:]) for k in K}
KANJI = re.compile(r"[㐀-䶿一-鿿豈-﫿\U00020000-\U0002ffff々]")
HIRA = re.compile(r"^[ぁ-ゟー]+$")
try:
    import pykakasi
    KKS = pykakasi.kakasi()
    def oku(s): return "".join(x["hira"] for x in KKS.convert(s))
except Exception:
    oku = None


def kontrol(m):
    hata, uyari = [], []
    no = m.get("no")
    a, b = m.get("aralik", [None, None])
    if not isinstance(no, int) or [a, b] != [50 * (no - 1) + 1, min(50 * no, 2520)]:
        hata.append(f"no/aralik tutarsız: {no} {a}-{b}")
        return hata, uyari, set()
    kul = set()
    def belirtecler(ts, yer):
        if not isinstance(ts, list) or not ts:
            hata.append(f"{yer}: belirteç listesi boş"); return
        for t in ts:
            if not (isinstance(t, list) and len(t) == 2 and isinstance(t[0], str) and t[0]):
                hata.append(f"{yer}: bozuk belirteç {t}"); continue
            y, r = t
            kj = KANJI.findall(y)
            for c in kj:
                if c == "々":
                    continue
                n = NO.get(c)
                if n is None:
                    hata.append(f"{yer}: kartı olmayan kanji {c} ({y})")
                elif n > b:
                    hata.append(f"{yer}: henüz öğrenilmemiş kanji {c} J{n:04d} ({y})")
                else:
                    kul.add(c)
            if kj:
                if not (isinstance(r, str) and HIRA.match(r)):
                    hata.append(f"{yer}: '{y}' için okunuş hiragana olmalı: {r}")
            elif r is not None:
                hata.append(f"{yer}: kanjisiz belirteçte okunuş olmamalı: {t}")
        if oku and all(isinstance(t, list) and len(t) == 2 for t in ts):
            yaz = "".join(t[0] for t in ts)
            bizim = "".join(t[1] if t[1] else oku(t[0]) for t in ts)
            o = oku(yaz)
            if o != bizim:
                uyari.append(f"{yer}: okunuş farkı (bizim: {bizim} / pykakasi: {o})")
    bas = m.get("baslik") or {}
    belirtecler(bas.get("jp"), "başlık")
    if not bas.get("tr"):
        hata.append("başlık tr yok")
    cs = m.get("cumleler") or []
    if not 6 <= len(cs) <= 14:
        uyari.append(f"cümle sayısı {len(cs)}")
    for i, c in enumerate(cs, 1):
        belirtecler(c.get("t"), f"c{i}")
        if not c.get("tr"):
            hata.append(f"c{i}: tr yok")
    yeni = {k["kanji"] for k in K if a <= int(k["id"][1:]) <= b}
    oran = len(yeni & kul) / len(yeni)
    if oran < 0.5:
        uyari.append(f"yeni kanji kapsaması %{oran*100:.0f} ({len(yeni & kul)}/{len(yeni)})")
    return hata, uyari, yeni & kul


if __name__ == "__main__":
    toplam_hata = 0
    for f in sys.argv[1:]:
        d = json.load(open(f, encoding="utf-8"))
        for m in (d if isinstance(d, list) else d.get("metinler", [])):
            h, u, y = kontrol(m)
            toplam_hata += len(h)
            print(f"== Metin {m.get('no')}: {len(h)} hata, {len(u)} uyarı, yeni kanji {len(y)}")
            for x in h: print("  HATA", x)
            for x in u: print("  uyarı", x)
    sys.exit(1 if toplam_hata else 0)

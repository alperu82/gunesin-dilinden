#!/usr/bin/env python3
"""corap.py — "çorap söküğü" kanji sırası (zincir.py'nin yerine).

Kullanım:
  python3 -I corap.py IDS KANJI_JSON [--katman 250] [--okuma OKUMA_JSON] [--cikti sira.json] [--sessiz]

Fikir
  1. IDS ağacı (konumlu) açılır; B'nin içinde DÜĞÜM olarak geçen her kartlı kanji A, B'nin parçasıdır.
     (Prototip yaprak kümesine bakıyordu: 立↔半 gibi sahte eşleşmeler ve döngü oradan geliyordu.)
  2. Kenar A→B yalnız cizgi[A] < cizgi[B] ise vardır  →  çizge kesin DAG, döngü olamaz.
     Aynı ağaca sahip çiftler (土/士) "ikiz" sayılır: biri ötekinin ebeveyni olmaz, ayrı listelenir.
  3. IDS'in atom saydığı "bir çizgi ekle" çiftleri (木→本, 牛→生, 大→犬) küçük bir el tablosuyla eklenir.
  4. Ebeveynler = B'nin EN BÜYÜK parçaları (başka bir parçanın içinde olmayanlar). 明 → {日, 月}.
     "En küçük ek" ölçüsü: (ek parça sayısı, ek çizgi) ; ek parça = A'dan B'ye ağaç yolundaki kardeş sayısı.
  5. Sıklık katmanı: eski id sırası (sınıf + sıklık) K'lık dilimlere bölünür. Bir kanji kendi katmanından
     önce gelemez → 悼 gibi seyrek kanjiler öne sıçramaz. K=50 → okuma metinleri aynen geçerli kalır.
  6. Önkoşul: B, kendi katmanında ya da önceki katmanlarda olan bütün ebeveynleri görüldükten sonra gelir.
  7. Gezinme: katman içinde en büyük eşleme (yol örtüsü) ile A→B zincirleri kurulur; zincir bitince
     yığından geri dönülüp aynı ebeveynin öteki çocukları (kardeşler) art arda verilir; o da bitince
     en sık kalan kanjiden yeni zincir başlar. Ebeveyni eski katmandaysa "çapa" olarak yığına konur,
     böylece kardeşleri (aynı parça + başka ek) yan yana gelir.
"""
import json, re, sys, argparse
from collections import defaultdict, Counter

sys.setrecursionlimit(10000)
OP2 = set("⿰⿱⿴⿵⿶⿷⿸⿹⿺⿻")
OP3 = set("⿲⿳")
OPS = OP2 | OP3
# radikal biçimi → kartlı kanji (yalnız zayıf "aynı radikal" bağı ve bağ cümlesindeki anlam için)
VAR = {"亻": "人", "氵": "水", "扌": "手", "忄": "心", "灬": "火", "礻": "示", "衤": "衣", "犭": "犬",
       "⺌": "小", "𭕄": "小", "罒": "目", "⺼": "月", "刂": "刀", "飠": "食", "釒": "金", "糹": "糸", "訁": "言",
       "⺮": "竹", "𥫗": "竹", "⻗": "雨", "牜": "牛", "𧾷": "足", "⺩": "王"}
# kartı olmayan sık radikallerin sade Türkçe adı (bağ cümlesi iskeleti için)
RAD_AD = {"艹": "ot", "宀": "çatı", "辶": "yol", "阝": "tepe", "冖": "örtü", "广": "saçak", "疒": "hasta yatağı",
          "囗": "çerçeve", "⺊": "değnek", "丶": "nokta", "一": "çizgi", "丨": "çubuk", "丿": "eğik çizgi",
          "亠": "kapak", "勹": "sarma", "厂": "yamaç", "尸": "bayrak", "彳": "adım", "攵": "vurma", "夂": "ayak",
          "彡": "kıl", "厶": "kol", "儿": "bacak", "冂": "kapı", "凵": "çukur", "匚": "kutu", "廴": "uzun adım",
          "𠂉": "eğik çatı", "丷": "boynuz", "⺈": "kanca", "𠂇": "sol el", "丆": "yamaç", "冫": "buz",
          "爫": "pençe", "癶": "ayak izi", "虍": "kaplan postu", "隹": "kuş", "頁": "baş", "尢": "topal"}
# IDS'in atom saydığı / gizlediği "bir-iki çizgi ekle" çiftleri: (A, B, eklenen)
ELLE = [("一", "二", "一"), ("二", "三", "一"), ("一", "十", "丨"), ("人", "大", "一"), ("大", "犬", "丶"),
        ("木", "本", "一"), ("木", "未", "一"), ("木", "末", "一"), ("牛", "生", "一"), ("日", "白", "丿"),
        ("日", "目", "一"), ("目", "自", "丿"), ("十", "干", "一"), ("十", "千", "丿"), ("王", "主", "丶"),
        ("了", "子", "一"), ("刀", "刃", "丶"), ("口", "中", "丨"), ("口", "日", "一"), ("日", "田", "丨"),
        ("田", "由", "丨"), ("田", "甲", "丨"), ("田", "申", "丨"), ("万", "方", "丶"), ("小", "少", "丿"),
        ("水", "氷", "丶"), ("水", "永", "丶"), ("月", "用", "丨"), ("止", "正", "一"), ("夫", "失", "丿"),
        ("大", "夫", "一"), ("干", "牛", "丿"), ("午", "牛", "丨"), ("鳥", "島", "山"), ("烏", "鳥", "一"),
        ("免", "兔", "丶"), ("土", "王", "一"), ("人", "火", "丷"), ("力", "刀", None), ("皿", "血", "丿"),
        ("心", "必", "丿"), ("今", "令", "丶"), ("束", "東", "一"), ("木", "束", "口"), ("東", "車", None)]
ELLE = [e for e in ELLE if e[2] is not None]


def ids_oku(yol):
    I = {}
    for line in open(yol, encoding="utf-8"):
        if line.startswith("#"): continue
        p = line.rstrip("\n").split("\t")
        if len(p) < 3: continue
        sec = [x for x in p[2:] if re.search(r"\[[^\]]*J", x)] or p[2:]
        I[p[1]] = re.sub(r"\[.*?\]", "", sec[0])
    return I


class Agac:
    """IDS → düğüm ağacı. Düğüm: (etiket | None, [çocuklar]). Operatör düğümü etiketsizdir."""

    def __init__(self, I):
        self.I = I; self.onb = {}

    def _coz(self, s, i):
        ch = s[i]
        if ch in OP2 or ch in OP3:
            n = 3 if ch in OP3 else 2; cs = []; i += 1
            for _ in range(n):
                if i >= len(s): break
                c, i = self._coz(s, i); cs.append(c)
            return (ch, cs), i
        return self.ac(ch), i + 1

    def ac(self, c, yol=()):
        if c in self.onb: return self.onb[c]
        d = self.I.get(c)
        if not d or d == c or len(d) == 1 or c in yol or len(yol) > 12:
            if d and len(d) == 1 and d != c and d not in yol:   # tek harfli eşleme (varyant)
                r = (c, [self.ac(d, yol + (c,))])
            else:
                r = (c, [])
        else:
            self._yol = yol + (c,)
            alt, _ = self._coz_yol(d, yol + (c,))
            r = (c, alt[1], alt[0]) if alt[0] in OPS else (c, [alt])
        self.onb[c] = r
        return r

    def _coz_yol(self, s, yol):
        eski = self.ac
        def ac2(ch, y=yol): return eski(ch, y)
        self.ac = ac2
        try: return self._coz(s, 0)
        finally: self.ac = eski


def parcalar(agac):
    """Kök hariç bütün etiketli düğümler → {etiket: en küçük ek parça}. ek parça = yol üstündeki kardeş sayısı."""
    out = {}
    def gez(dugum, ek):
        cs = dugum[1]
        for c in cs:
            e2 = ek + len(cs) - 1
            if c[0] not in OPS and not re.match(r"[①-⑳]", c[0]):
                if c[0] not in out or out[c[0]] > e2: out[c[0]] = e2
            gez(c, e2)
    gez(agac, 0)
    return out


def imza(agac):
    et, cs = agac[0], agac[1]
    if not cs: return et
    op = et if et in OPS else (agac[2] if len(agac) > 2 else "")
    return op + "(" + ",".join(imza(c) for c in cs) + ")"


def kur(ids_yol, kanji_yol):
    I = ids_oku(ids_yol)
    K = sorted(json.load(open(kanji_yol, encoding="utf-8")), key=lambda k: int(k["id"][1:]))
    ESKI = [k["kanji"] for k in K]
    SET = set(ESKI)
    RANK = {k: i + 1 for i, k in enumerate(ESKI)}
    CIZ = {k["kanji"]: k.get("cizgi") or 0 for k in K}
    ANLAM = {k["kanji"]: re.sub(r"\s*\(.*", "", k["anlam"]).split(",")[0].split(";")[0].strip() for k in K}
    A = Agac(I)
    AG = {k: A.ac(k) for k in ESKI}
    PAR = {k: parcalar(AG[k]) for k in ESKI}             # bütün alt düğümler (kanji olsun olmasın)
    KC = {}                                               # kartlı kanji parçaları {A: ek parça}
    for b in ESKI:
        KC[b] = {a: e for a, e in PAR[b].items() if a in SET and a != b and 1 < CIZ[a] < CIZ[b]}
    elle = {}
    for a, b, x in ELLE:
        if a in SET and b in SET and CIZ[a] < CIZ[b]:
            KC[b][a] = 1; elle[(a, b)] = x
    # geçişli kapanış (elle eklenenler için): A⊂B ve B⊂C ise A⊂C
    for b in sorted(ESKI, key=lambda k: CIZ[k]):
        for a in list(KC[b]):
            for g, e in KC[a].items():
                if g not in KC[b] and CIZ[g] < CIZ[b]: KC[b][g] = KC[b][a] + e
    # ebeveyn = en büyük parçalar
    # Belirginlik: A ya B'nin üst düzey parçasıdır (radikal gibi görünür) ya da B'nin en az üçte biridir.
    # Derinde kalmış küçük parça (熱 içindeki 土, 漢 içindeki 十) ebeveyn sayılmaz.
    EB = {}; RADK = {}
    for b in ESKI:
        ust = [c[0] for c in AG[b][1]]
        ks = {a: e for a, e in KC[b].items() if a in ust or 3 * CIZ[a] >= CIZ[b] or (a, b) in elle}
        EB[b] = [a for a in ks if not any(a in KC[o] for o in ks if o != a)]
        EB[b].sort(key=lambda a: (ks[a], -CIZ[a], RANK[a]))
        RADK[b] = [VAR[c] for c in ust if c in VAR and VAR[c] in SET and VAR[c] != b]
        if not EB[b]: EB[b] = RADK[b][:1]          # zayıf bağ: yalnız radikal biçimi ortak (氵 → 水)
    # ikizler: aynı ağaç imzası ya da el tablosu dışı aynı yapı
    im = defaultdict(list)
    for k in ESKI:
        s = imza(AG[k])
        if s != k and not re.search(r"[①-⑳]", s): im[s].append(k)
    IKIZ = [v for v in im.values() if len(v) > 1]
    return dict(I=I, K=K, ESKI=ESKI, SET=SET, RANK=RANK, CIZ=CIZ, ANLAM=ANLAM, AG=AG, PAR=PAR, KC=KC, EB=EB,
                IKIZ=IKIZ, elle=elle)


def esle(dugumler, kenar):
    """İki parçalı en büyük eşleme (Kuhn). kenar[a] = a'dan sonra gelebilecek b'ler (küçük ek önce).
    Dönen: sonra[a]=b, once[b]=a. Yol örtüsü: zincir sayısı = N − |eşleme|."""
    once = {}; sonra = {}
    for a in dugumler:                                   # açgözlü başlangıç
        for b in kenar.get(a, ()):
            if b not in once: once[b] = a; sonra[a] = b; break
    def dene(a, gor):
        for b in kenar.get(a, ()):
            if b in gor: continue
            gor.add(b)
            if b not in once or dene(once[b], gor):
                once[b] = a; sonra[a] = b; return True
        return False
    for a in dugumler:
        if a not in sonra: dene(a, set())
    return sonra, once


def sirala(D, katman=None, cek=False):
    """Yeni sıra. katman=None → saf zincir (sıklık yalnız eşitlik bozucu)."""
    ESKI, RANK, CIZ, KC, EB = D["ESKI"], D["RANK"], D["CIZ"], D["KC"], D["EB"]
    N = len(ESKI)
    KAT = {k: ((RANK[k] - 1) // katman if katman else 0) for k in ESKI}
    if cek and katman:
        # Heisig usulü öne çekme: bir kanjinin en büyük parçası (ana ebeveyn) ondan geç kalamaz
        ana = {b: max(EB[b], key=lambda a: (CIZ[a], -RANK[a])) for b in ESKI if EB[b]}
        for b in sorted(ESKI, key=lambda k: -CIZ[k]):
            if b in ana and KAT[ana[b]] > KAT[b]: KAT[ana[b]] = KAT[b]
    kat = KAT.get
    # katmana göre etkin ebeveyn: kendi katmanında ya da daha önce olanlar
    EBK = {b: [a for a in EB[b] if kat(a) <= kat(b)] for b in ESKI}
    # ebeveynlerin hepsi sonraki katmandaysa: daha küçük (içteki) uygun parçaya düş
    for b in ESKI:
        if not EBK[b] and KC[b]:
            uy = [a for a in KC[b] if kat(a) <= kat(b) and 3 * CIZ[a] >= CIZ[b]]
            uy = [a for a in uy if not any(a in KC[o] for o in uy if o != a)]
            EBK[b] = sorted(uy, key=lambda a: (KC[b][a], -CIZ[a], RANK[a]))
    COC = defaultdict(list)
    for b in ESKI:
        for a in EBK[b]: COC[a].append(b)
    agir = lambda a, b: (KC[b].get(a, 9), CIZ[b] - CIZ[a], RANK[b])
    for a in COC: COC[a].sort(key=lambda b: agir(a, b))
    sira = []; gorulen = set(); bag = {}; ust_sinir = 0
    katmanlar = defaultdict(list)
    for k in ESKI: katmanlar[kat(k)].append(k)
    cekilen = sum(1 for k in ESKI if katman and KAT[k] != (RANK[k] - 1) // katman)
    for kn in sorted(katmanlar):
        uye = katmanlar[kn]; kalan = set(uye)
        ic = {a: [b for b in COC.get(a, ()) if b in kalan] for a in uye}
        sonra, once = esle(uye, ic)
        ust_sinir += len(sonra)
        hazir = lambda b: b in kalan and all(a in gorulen for a in EBK[b])
        def cocuk_sec(a, dogrudan):
            if dogrudan:
                s = sonra.get(a)
                if s and hazir(s): return s
            ad = [b for b in COC.get(a, ()) if hazir(b)]
            if not ad: return None
            # başkasının eşlenmiş ardılı olmayanı yeğle (ilerideki doğrudan bağı bozma), sonra en küçük ek
            ad.sort(key=lambda b: (0 if once.get(b) in (None, a) else 1, agir(a, b)))
            return ad[0]
        yigin = []; cur = None
        while kalan:
            nxt = None; tip = None; kimden = None
            if cur is not None:
                nxt = cocuk_sec(cur, True)
                if nxt: tip, kimden = "ek", cur
            while nxt is None and yigin:
                tepe = yigin[-1]
                if tepe == cur: yigin.pop(); continue
                nxt = cocuk_sec(tepe, False)
                if nxt: tip, kimden = "kardeş", tepe
                else: yigin.pop()
            if nxt is None:
                ad = [b for b in uye if hazir(b)]
                # yeni zincir başı: en sık olan; ama zincir başı olabilecek (çocuğu olan) biraz öne
                nxt = min(ad, key=lambda b: RANK[b])
                esk = [a for a in EBK[nxt]]
                if esk:
                    # çapa: en çok hazır kardeşi olan eski ebeveyn
                    c = max(esk, key=lambda a: (sum(1 for b in COC[a] if hazir(b)), CIZ[a]))
                    yigin = [c]; tip, kimden = "çapa", c
                else:
                    yigin = []; tip, kimden = "kök", None
            sira.append(nxt); gorulen.add(nxt); kalan.discard(nxt)
            bag[nxt] = (tip, kimden)
            yigin.append(nxt); cur = nxt
    D["_cekilen"] = cekilen
    return sira, bag, EBK, ust_sinir


def olc(D, sira, okuma=None):
    ESKI, RANK, CIZ, KC, EB = D["ESKI"], D["RANK"], D["CIZ"], D["KC"], D["EB"]
    N = len(sira); pos = {k: i for i, k in enumerate(sira)}
    ek = 0; kard = 0; rad = 0; ekp = []; ekc = []; yakin = 0
    kosu = enuz = 0; enuz_bas = 0; kosu2 = enuz2 = 0; cogu = 0
    ortak = lambda a, b: set(D["PAR"][a]) & set(D["PAR"][b])
    for i in range(1, N):
        a, b = sira[i - 1], sira[i]
        if a in KC[b]:
            ek += 1; ekp.append(KC[b][a]); ekc.append(CIZ[b] - CIZ[a]); kosu += 1; kosu2 += 1
            if kosu > enuz: enuz, enuz_bas = kosu, i - kosu
        else:
            kosu = 0
            if set(EB[a]) & set(EB[b]) or (b in KC[a]):
                kard += 1; kosu2 += 1
            elif ortak(a, b):
                rad += 1; kosu2 += 1
            else: kosu2 = 0
        enuz2 = max(enuz2, kosu2)
        if abs(CIZ[a] - CIZ[b]) <= 1 and (a in KC[b] or b in KC[a]): yakin += 1
        if a in KC[b]: pay = CIZ[a]
        elif b in KC[a]: pay = CIZ[b]
        else: pay = max([CIZ[p] for p in set(KC[a]) & set(KC[b])] or [0])
        if 2 * pay >= CIZ[b]: cogu += 1
    # hazır bilgi: en büyük parçalarının hepsi daha önce görülmüş mü
    ebli = [b for b in sira if EB[b]]
    tam = sum(1 for b in ebli if all(pos[a] < pos[b] for a in EB[b]))
    biri = sum(1 for b in ebli if any(pos[a] < pos[b] for a in list(KC[b]) + EB[b]))
    ilk = sira[:300]
    r = dict(ek_yuzde=100 * ek / (N - 1), kardes_yuzde=100 * kard / (N - 1), ortak_parca_yuzde=100 * rad / (N - 1),
             cogu_ayni_yuzde=100 * cogu / (N - 1),
             ort_ek_parca=sum(ekp) / max(1, len(ekp)), ort_ek_cizgi=sum(ekc) / max(1, len(ekc)),
             ilk300_ort_sira=sum(RANK[k] for k in ilk) / len(ilk), ilk300_1000ustu=sum(1 for k in ilk if RANK[k] > 1000),
             en_uzun_zincir=enuz + 1, en_uzun_zincir_ornek="".join(sira[enuz_bas:enuz_bas + enuz + 1]),
             en_uzun_bagli_kosu=enuz2 + 1, onkosul_tam_yuzde=100 * tam / len(ebli), onkosul_biri_yuzde=100 * biri / len(ebli),
             ikiz_komsu=yakin, ort_kayma=sum(abs(pos[k] + 1 - RANK[k]) for k in sira) / N)
    if okuma:
        ihl = 0; met = 0; yeni_tut = []
        for m in okuma:
            a, b = m["aralik"]
            ks = set(ch for c in [m["baslik"]["jp"]] + [c["t"] for c in m["cumleler"]] for t in c for ch in t[0] if ch in pos)
            dis = [k for k in ks if pos[k] + 1 > b]
            ihl += len(dis); met += bool(dis)
            eski_yeni = set(ESKI[a - 1:b]); yeni_yeni = set(sira[a - 1:b])
            yeni_tut.append(len(eski_yeni & yeni_yeni) / len(eski_yeni))
        r.update(okuma_ihlal_kanji=ihl, okuma_ihlalli_metin=met, okuma_aralik_ortusme=100 * sum(yeni_tut) / len(yeni_tut))
    return r


def bag_iskelet(D, b, a):
    """A → B geçişi için 'A + X = B' iskeleti (X: kalan parçalar, anlamlarıyla)."""
    ANLAM, SET, PAR = D["ANLAM"], D["SET"], D["PAR"]
    if (a, b) in D["elle"]:
        x = D["elle"][(a, b)]; xs = [x]
    else:
        # A'ya giden yolun kardeşleri
        yol = []
        def bul(d):
            cs = d[1]
            for i, c in enumerate(cs):
                if c[0] == a: yol.append([s for j, s in enumerate(cs) if j != i]); return True
                if bul(c): yol.append([s for j, s in enumerate(cs) if j != i]); return True
            return False
        bul(D["AG"][b])
        def ad(d):
            if d[0] not in OPS: return [d[0]]
            return [x for c in d[1] for x in ad(c)]
        xs = [x for grp in yol for s in grp for x in ad(s)]
    def an(x):
        k = VAR.get(x, x)
        if k in ANLAM: return f"{x} ({ANLAM[k]})"
        if x in RAD_AD: return f"{x} ({RAD_AD[x]})"
        return x
    return f"{a} ({ANLAM[a]}) + " + " + ".join(an(x) for x in xs) + f" → {b} ({ANLAM[b]})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids"); ap.add_argument("kanji")
    ap.add_argument("--katman", type=int, default=250, help="sıklık katmanı genişliği; 0 = saf zincir")
    ap.add_argument("--cek", action="store_true", help="ana ebeveyni çocuğunun katmanına öne çek (Heisig usulü)")
    ap.add_argument("--okuma"); ap.add_argument("--cikti"); ap.add_argument("--karsilastir", action="store_true")
    a = ap.parse_args()
    D = kur(a.ids, a.kanji)
    ESKI, EB, KC = D["ESKI"], D["EB"], D["KC"]
    okuma = json.load(open(a.okuma, encoding="utf-8"))["metinler"] if a.okuma else None
    n_eb = sum(1 for k in ESKI if EB[k])
    n_rad = sum(1 for k in ESKI if EB[k] and EB[k][0] not in KC[k])
    print(f"ebeveyn türü: kanjinin kendisi içinde geçen {n_eb - n_rad} · yalnız radikal biçimi ortak {n_rad}")
    print(f"kanji {len(ESKI)} · ebeveynli {n_eb} · kök {len(ESKI) - n_eb} · ikiz grubu {len(D['IKIZ'])}: "
          + " ".join("".join(g) for g in D["IKIZ"][:12]))
    d = Counter()
    for b in ESKI:
        if EB[b]: d[min(3, KC[b].get(EB[b][0], 1))] += 1
    print("en iyi ebeveyne göre ek parça dağılımı (1 / 2 / 3+):", d[1], d[2], d[3])
    dc = Counter()
    for b in ESKI:
        if EB[b]:
            f = min(D["CIZ"][b] - D["CIZ"][x] for x in EB[b]); dc["1-2" if f <= 2 else "3-4" if f <= 4 else "5-7" if f <= 7 else "8+"] += 1
    print("en yakın ebeveyne ek çizgi dağılımı:", dict(dc))
    def yaz(ad, r):
        print(f"\n[{ad}]")
        for k, v in r.items(): print(f"  {k}: {v:.1f}" if isinstance(v, float) else f"  {k}: {v}")
    if a.karsilastir:
        yaz("eski sıra (id)", olc(D, ESKI, okuma))
        print("\nkatman | ek% | kardeş% | ortak% | çoğu aynı% | ek parça | ek çizgi | ilk300 ort | >1000 | en uzun | önkoşul% | ikiz komşu | üst sınır% | okuma ihlal (metin) | aralık örtüşme%")
        for kt, ck in ((0, 0), (1000, 0), (500, 0), (250, 0), (150, 0), (100, 0), (50, 0), (500, 1), (250, 1), (100, 1)):
            s, bag, EBK, ust = sirala(D, kt or None, ck)
            r = olc(D, s, okuma)
            print(f"{str(kt or 'yok') + ('+çek' if ck else ''):>8} | {r['ek_yuzde']:.1f} | {r['kardes_yuzde']:.1f} | {r['ortak_parca_yuzde']:.1f} | {r['cogu_ayni_yuzde']:.1f} | {r['ort_ek_parca']:.2f} | {r['ort_ek_cizgi']:.2f} | "
                  f"{r['ilk300_ort_sira']:.0f} | {r['ilk300_1000ustu']} | {r['en_uzun_zincir']} | {r['onkosul_tam_yuzde']:.1f} | {r['ikiz_komsu']} | "
                  f"{100 * ust / (len(ESKI) - 1):.1f} | {r.get('okuma_ihlal_kanji', '-')} ({r.get('okuma_ihlalli_metin', '-')}) | {r.get('okuma_aralik_ortusme', 0):.0f}"
                  + (f" | öne çekilen {D['_cekilen']}" if ck else ""))
    s, bag, EBK, ust = sirala(D, a.katman or None, a.cek)
    r = olc(D, s, okuma)
    # öz denetim: her kanji bir kez; her kenarda çizgi artar (döngü yok); önkoşul (etkin ebeveynler önce)
    pos = {k: i for i, k in enumerate(s)}
    assert sorted(s) == sorted(ESKI) and len(set(s)) == len(s)
    assert all(D["CIZ"][x] < D["CIZ"][b] for b in ESKI for x in KC[b])
    assert all(pos[x] < pos[b] for b in ESKI for x in EBK[b]), "önkoşul bozuk"
    if a.katman and not a.cek: assert all((pos[k]) // a.katman == (D["RANK"][k] - 1) // a.katman for k in ESKI), "katman bozuk"
    print("öz denetim: tamam (tek geçiş, döngü yok, önkoşul ve katman korunuyor)")
    yaz(f"yeni sıra · katman={a.katman or 'yok'}", r)
    print("\neski ilk 80:", "".join(ESKI[:80]))
    print("yeni ilk 80:", "".join(s[:80]))
    # örnek zincirler: ardışık 'ek' koşuları
    kos = []; bas = 0
    for i in range(1, len(s) + 1):
        if i == len(s) or s[i - 1] not in KC[s[i]]:
            if i - bas >= 4: kos.append(s[bas:i])
            bas = i
    kos.sort(key=len, reverse=True)
    print("\nörnek zincirler (ardışık 'öncekine ek'):")
    for z in kos[:8] + kos[len(kos) // 2:len(kos) // 2 + 4]: print("  " + " → ".join(z))
    print("\nbağ iskeleti örnekleri:")
    say = 0
    for i in range(1, len(s)):
        if s[i - 1] in KC[s[i]] and say < 14 and i % 37 < 3:
            print("  " + bag_iskelet(D, s[i], s[i - 1])); say += 1
    if a.cikti:
        out = {"katman": a.katman, "sira": s, "olcut": r,
               "bag": {k: {"tip": t, "kimden": p, "ebeveyn": EBK[k],
                           "iskelet": bag_iskelet(D, k, p) if p and p in KC[k] else None} for k, (t, p) in bag.items()}}
        json.dump(out, open(a.cikti, "w", encoding="utf-8"), ensure_ascii=False)
        print("\nyazıldı:", a.cikti)


if __name__ == "__main__":
    main()

# Kanji çizimleri — ajan kuralları (K21)

Çizimler kart verisinden AYRIDIR. Kart dosyalarına (kanji_*.json) ve cizim_jp.json'a DOKUNMA; yalnız kendi çıktı dosyanı yaz.

## Amaç
Her kök kanji için, kanjinin ŞEKLİNDEN esinlenen küçük bir resim (piktogram). Resim, kanjinin çizgileriyle hizalı olmalı: kanji resmin üstüne bindirildiğinde (sayfada 2. kare) çizgiler resmin ana parçalarına oturmalı. Örnekler cizim_jp.json "resim" alanında (山 = üç tepe, 木 = gövde + dal + kök, 川 = üç akıntı, 日 = güneş, 人 = yürüyen insan, 門 = iki kanatlı kapı). Önce bunları incele.

## Teknik biçim
- 100 × 100 koordinat alanı için SVG İÇERİĞİ (dış <svg> etiketi YOK). Sayfa bunu `<svg viewBox="0 0 100 100">` içine koyar.
- Yalnız temel öğeler: path, circle, ellipse, rect, line, polygon, polyline, g. <text>, <image>, filter, gradient, script, dış bağlantı YOK.
- Öznitelik tırnakları TEK tırnak (') olsun (JSON içinde kaçış gerekmesin).
- Bir çizim en fazla ~1.500 karakter. 4–10 şekil yeterli; az ama net.
- Kenarlardan 4 birim boşluk bırak.
- Renk paleti (yalnız bunlar ve tonları): güneş/ateş kızılı #d7261e, turuncu #f08a24, sarı #f6c445, su mavisi #2f6fb0, açık mavi #8cc0ea, bitki yeşili #3b8a3e, açık yeşil #7aa56b, toprak #8a5a2b, açık toprak #c9a46a, ten #f2c9a0, mürekkep #1b1c20, gri #5a6b7a, kırmızı-kahve #b0473c, mor #6b4fa0, açık mor #b9a6e0, beyaz #ffffff.
- Çizgi kalınlığı 3–7; stroke-linecap='round'.

## İçerik
- Kanjinin anlamını ve şeklini birlikte göster: 糸 = bükülmüş iplik çilesi; 貝 = kabuk; 心 = kalp; 手 = beş parmaklı el; 女 = diz çökmüş, kolları kavuşmuş kadın figürü (saygılı, sade); 車 = yukarıdan görülen tekerlekli araba; 金 = toprakta parlayan külçeler.
- Soyut kanjilerde (ör. 一, 上, 正) kanjinin çizgilerini bir nesneye/sahneye bağla (上 = çizginin üstündeki top), ya da en akılda kalıcı sahneyi seç. Uydurma köken iddiası yazma (K13): "not" alanı yalnız RESMİ anlatır, kanjinin tarihini değil.
- İnsan figürleri sade ve saygılı; şiddet, silah ayrıntısı, dini sembol karikatürü yok. Telifli karakter/logo YOK.

## Çıktı
`/home/claude/japonca/cizim_parti_NN.json`:
```json
{"resim": {"糸": "<path d='…' …/>…", …}, "not": {"糸": "Bükülmüş iplik çilesi; üstte düğüm.", …}}
```
"not" ≤ 70 karakter, sade Türkçe.

## Kendi kontrolün (zorunlu)
Her çizimi Playwright ile PNG'ye çevir ve GÖZLE kontrol et (Read aracıyla görüntüyü aç): 
```python
from playwright.sync_api import sync_playwright
html = "<html><body style='margin:0;display:flex;flex-wrap:wrap;gap:8px'>" + "".join(
  f"<div style='width:120px;text-align:center'><svg viewBox='0 0 100 100' width='110' height='110' style='border:1px solid #ccc'>{svg}</svg>"
  f"<svg viewBox='0 0 100 100' width='110' height='110' style='border:1px solid #ccc'><g opacity='.38'>{svg}</g><text x='50' y='53' text-anchor='middle' dominant-baseline='central' font-size='84' fill='#d7261e'>{k}</text></svg></div>"
  for k, svg in resim.items()) + "</body></html>"
```
Sayfayı page.set_content(html) ile açıp ekran görüntüsü al (gerekirse 20'şerli sayfalara böl). Kanji bindirildiğinde çizgiler resimle hizalı değilse ya da resim tanınmıyorsa düzelt. JSON'un geçerli olduğunu ve her çizimin tek tırnak kullandığını python3 -I ile doğrula.

## Rapor
Kısa Türkçe: kaç çizim, zorlandıkların, hizalaması zayıf kalanlar, dosya yolu.

## SAHNE çizimleri (türeyen kanjiler)
Türeyen kanjiler (kartında `parca` ve `kokler` olanlar) için ayrı bir SAHNE çizilir. Amaç: kanjiyi RADİKALLERİNDEN hatırlatmak.
- Sahnede kanjinin bileşenleri, kanjideki YERLERİNDE durur (sol-sağ, üst-alt, çerçeve-iç). Ör. 暑 (atsui, sıcak hava) = üstte 日 → tepede yakıcı güneş; altta 者 → altında terleyen kişi. 休 = solda 亻 insan, sağda 木 ağaç → ağaca yaslanmış dinlenen kişi. 明 = solda güneş, sağda ay.
- Bileşenlerin onaylı resimleri cizim_jp.json ve cizim_parti_*.json "resim" alanında; aynı bileşeni AYNI görsel dille çiz (aynı renk ve biçim), sahnede küçültüp yerine koy.
- Sahne, kartın `ezber` cümlesini görselleştirir (iş dosyasında verilir); ezberle çelişme.
- Kanji bindirildiğinde bileşenler kendi bölgelerine oturmalı (2. kare).
- Biçim, palet, sınırlar yukarıdakiyle aynı; tek sahne ≤ 2.000 karakter.
Çıktı: `{"sahne": {"暑": "<…>", …}, "not": {"暑": "Tepede yakan güneş, altında terleyen kişi.", …}}` (not ≤ 80 karakter).
Kontrol: Playwright ile sahne + sahne üstüne kırmızı kanji bindirmesi; bileşenler doğru bölgede mi gözle bak.

## Geçici dosyalar
Her ajan kendine ÖZEL bir geçici klasör kullanır: /tmp/<iş-adı>_<rastgele>/ (ör. /tmp/sahne04_x7k/). Başka ajanların klasörlerine yazma.

## Hafıza sarayı: görsel olarak birbirine benzeyen kanjiler (kullanıcı kararı)
Bir kanji, önceden çizilmiş başka bir kanjiye bir-iki çizgi eklenerek ya da çıkarılarak elde edilebiliyorsa (ör. 牛 sığır → 生 yaşamak/doğmak; 木 → 本 → 未/末; 大 → 太/犬/天; 日 → 白/目/旧; 王 → 玉/主), ikinci kanjinin resmini İLKİNİN resminden yola çıkarak çiz: aynı figür/sahne, eklenen çizgi yeni bir nesne ya da olay olarak (ör. 生 = 牛'nin sahnesinde ineğin yanında yeni doğan buzağı/filiz). Böylece kanjiler bir "hafıza sarayı" zinciriyle birbirine bağlanır. Bu yol uygun olduğu her yerde kullanılır; notta "← 牛'den bir çizgi" gibi zinciri belirt. Uydurma köken iddiası yazma (K13): bağ yalnız görsel benzerliktir.

## Haç benzeri biçimler (2026-12-05 kararı)
Yalnız tek başına duran ve dini simge gibi okunabilen haç/artı biçimlerinden kaçın (özellikle mezar, tümsek, kapı, mühür, parıltı gibi bağlamlarda). Ağaç dalı (木), el (扌), 十, 土 gibi onaylı parçaların doğal kesişimleri sorun değildir; onları değiştirme, üstünü yaprakla örtme.

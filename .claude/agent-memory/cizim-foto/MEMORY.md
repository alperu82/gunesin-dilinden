# Rol hafızası: çizim ve fotoğraf

- Yazarın zorlandığı kanjide detaylı sahne ya da gerçek fotoğraf; harfin her çizgisi sahnede bir nesneye denk gelir, ilgisiz süs yok.
- Önce ölç: `python3 -I japonca/arac/foto/olc.py <kanji>` (Noto Sans CJK JP Bold, 504 px, 600 tuval, merkez 300,318). Sahne bu koordinatlara kurulur. Göz kararı yerleştirme hep kaydı; ölçüm şart.
- Görünüm: "harf penceresi" (harf dışı %60 karartılır, ince açık kenar); dokununca harfsiz sahne. 800x800 WebP.
- Ekleme: `python3 -I japonca/arac/foto/foto_ekle.py <kanji> harfli.png harfsiz.png --not ... --ezber ... [--kaynak ...]`.
- Sahne üreticileri `japonca/arac/foto/<kod>_<okunuş>.py`. Örnekler: 方 (tabela/yol/nehir), 今 (çatı/pencere/şimşek), 新 (oduncu/testere/balta+fidan).
- Gerçek fotoğraf: çalışma alanından fotoğraf sitelerine erişim yok. Kullanıcının Chrome'uyla Wikimedia Commons API'sinden aranır, kırpılıp İndirilenler'e kaydedilir, cihaz köprüsüyle alınır. Yalnız CC0 / CC BY / CC BY-SA. BY-SA fotoğrafın harfli hâli de BY-SA kalır; kaynak kartta ve README'de yazılır. İlk örnek: 当 (Jack Soley, CC BY-SA 4.0).
- Yazarın benzetmeleri (değiştirme): 買 başında merdiven taşıyan adam; 忘 tahta + terleyen öğrenci; 意 güneşin üstündeki sevgili + kalp; 前 raf + merdiven + kütük (EJable'dan esinlenme); 回 dönme animasyonu (SVG animateTransform serbest).
- Chrome aynı sitede ikinci otomatik indirmeyi sessizce engelliyor. Kullanıcı adres çubuğundaki indirme simgesinden commons.wikimedia.org ve upload.wikimedia.org için otomatik indirmeye izin vermeli; vermediyse fotoğrafı kendisi kaydedip eklesin.
- Açık iş: 用 için seçilen fotoğraf: LACMA, "Mizusashi (water container for Tea Ceremony) in the form of a Wooden Bucket" M.2009.16a-c (2 of 7), kamu malı, Wikimedia Commons. Kırpma (1569x2100 aslında): x 70, y 360, 1400x1400 → 1200. Kovanın tutamak tahtası 用'nin üst çizgisi, iki dikmesi yan çizgiler, çemberleri yatay çizgiler.
- Toplu otomatik foto (2026-12-09): Wikidata SPARQL ile Türkçe anlam etiketi (ilk kelime) → P18; yoksa ilk İngilizce anlam (kanji-data, küçük harf, tr etiketi olan öğe). Eserler, yerler, kişiler, taksonlar (İngilizcede) elendi; yalnız jpg/webp/tif, en az 1000 px. Commons'tan Special:FilePath?width=1280 ile bağlanır (depoya kopyalanmaz). wbsearchentities 429 veriyor, SPARQL hızlı. İngilizce eşleşmeler daha gürültülü; yazar beğenmediğini söylerse foto_oto.json'dan sil.

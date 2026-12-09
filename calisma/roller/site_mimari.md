# Rol hafızası: yazılım mimarı ve site sorumlusu

- `japonca/index.html` derlenmiş çıktıdır. Kaynakları: `arac/sablon.html` (kod) ve `veri/*.json` (veri). Derleme `arac/derle.py`. Eski tam boru hattı `arac/build.py` (ajan parti dosyalarını birleştirir) de aynı yer tutucuları doldurur.
- Şablondaki yer tutucular: __KANA__, __KANJI__, __CIZIM__, __OKUMA__, __FOTO__, __ZINCIR__, __EXTFONT__.
- Kart çizimi: `CIZ.resim` (tek resim), `CIZ.sahne` (parçalardan sahne), `FOTO` (detaylı sahne ya da fotoğraf; harfli/harfsiz, kaynak). Kart verisindeki SVG'de script, text, image, use, href, url( yasak (build.py YASAK).
- Sıra: `SIRA_ID` (id, okuma metinleri buna bağlı), `SIRA_Z` (çizim zinciri). Etkin `SIRA` kullanıcı ayarından.
- Ayarlar: `gdt-jp-ayar` (localStorage) ve `data/users/<id>/ayar` (filtre, son kart, okuma ayarları, sıra). Öğrenme: `gdt-jp-ogrenme-v1` ve `data/users/<id>/ogrenme`. Türkçe gizleme: `gdt-jp-gizle`.
- Öneri kutusu kuralları: `oneriler` read admin / write owner; `oneriler/{self}` read+write interact; `ezberler` read view / write owner. Öneri göndermek için paylaşım en az Contributor.
- GitHub Pages'te `claude.use` yok; hesap kaydı ve öneri kutusu görünmez. Planlanan: isteğe bağlı Google girişiyle Firebase (Spark planı).
- Test: yerel Playwright ile `file://.../japonca/index.html`; sayfa değişkenlerine `page.evaluate` ile erişilemez (blok kapsamı), DOM'dan doğrula. `git('買')` gibi fonksiyonlar çağrılabilir.

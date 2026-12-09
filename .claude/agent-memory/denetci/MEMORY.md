# Rol hafızası: denetçi (QA ve kod gözden geçirme)

- Tam test pahalı; yalnız etki analizine göre test et. Tagalog sitesi: `python3 tests/etki.py` (değişen dosya ve fonksiyonlara göre UC seçer; tam koşu `--hepsi`, yalnız gerçekten gerekirse).
- Japonca: `cd japonca && python3 -I arac/derle.py --kontrol` index.html'in depodan birebir üretildiğini doğrular. Sayfa testleri Playwright ile `file://`; sayfa değişkenleri blok kapsamında, DOM'dan doğrula; `git('<kanji>')` çağrılabilir.
- Görsel değişiklikte telefon genişliğinde (390 px) ekran görüntüsü al ve bak.
- Python'u `-I` ile çalıştır; indirilen dosyaları kendi klasörlerinde tut.
- Kontrol listesi: hata konsolu boş mu, gizli modda anlam sızıyor mu, ayarlar yenilemede kalıyor mu, okuma metinleri id sırasında mı.

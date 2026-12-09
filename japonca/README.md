# Güneşten Kanjiye — Japonca kolu (K18–K22)

Türkçe bilenler için Güneş Dil Teorisi (GDT) yöntemiyle Japonca: 46 kana ve 2.500+ kanji hedefi (2.136 jōyō + en sık jinmeiyō). Kartlar partiler halinde ekleniyor.

- **Sayfa:** `index.html` — 日 merkezli kanji haritası, kartlar, çizimler, öğrenme işareti. GitHub Pages'te öğrenme işaretleri tarayıcıda saklanır; claude.ai sürümünde Claude hesabına kaydedilir.
- **Veri:** `veri/kanji_tum.json` (kanji kartları), `veri/kana.json`, `veri/cizim_tum.json` (kök resimleri ve sahneler; kart verisinden ayrı katman, K21).
- **Araçlar:** `arac/` — sayfa şablonu, derleme ve birleştirme betikleri, sıralama, ajan kuralları (`KURALLAR.md`, `CIZIM_KURALLAR.md`, `ajan_gorev.md`).

## Kaynaklar ve lisans
- GDT değerleri: Atatürk, *Güneş-Dil Teorisi* (1935), Alaca Yayınları 2019 baskısı. Kitabın metni yayımlanmaz.
- Okunuş, çizgi sayısı ve bileşik doğrulaması: KANJIDIC2 ve JMdict — © Electronic Dictionary Research and Development Group (EDRDG), CC BY-SA 4.0.
- Okunuş ve bileşik düzeni Hadamitzky & Spahn, *Kanji & Kana* biçiminden esinlenir; kitabın listeleri kopyalanmaz. Harita sırası kanji60s'ten esinlenir, aynısı değildir.
- Seyrek parça karakterleri (𠆢 vb.) için sayfaya gömülü küçük yazı tipi alt kümesi: Noto Serif CJK JP — © Adobe / Google, SIL Open Font License 1.1.
- Proje içeriği: CC BY-NC-SA 4.0 (K16). EDRDG verisinin CC BY-SA koşullarıyla uyum yayın öncesi ayrıca denetlenecek.
- Yapay zekâ notu: Claude (Anthropic) desteğiyle hazırlandı; denetim sürüyor.

## Çizim zinciri ve bağ satırı (09.12.2026)
- `veri/zincir.json`: 250'lik sıklık katmanları içinde "öncekine küçük ek" sırası ve her kanji için bağ satırı (A + X → B). Üreten betik: `arac/corap.py`.
- Parça ilişkileri hesaplanırken cjkvi-ids (CHISE IDS) verisi yalnız araç olarak kullanıldı; bu veri depoda yok. Sıra ve bağ metinleri projenin kendi çıktısıdır.
- Okuma metinleri ve bileşik etiketleri her zaman sıklık (id) sırasına bağlıdır; çizim zinciri yalnız gezinme sırasını değiştirir.

## Gerçek fotoğraflar
- 当: Jack Soley, "Archery Arrows in Paper Target", Wikimedia Commons, CC BY-SA 4.0. Harf bindirmeli hâli (veri/foto/5f53-foto-*.webp) de CC BY-SA 4.0 lisanslıdır; deponun geri kalanının lisansından ayrıdır.

## Hatırlatıcı fotoğraflar (otomatik)

692 kanji kartında Wikimedia Commons'tan büyük (HD) bir hatırlatıcı fotoğraf gösterilir. Fotoğraflar depoya kopyalanmaz, Commons'tan bağlanır; her birinin yazarı ve lisansı kartta yazar ve dosya sayfasına bağlanır. Yalnız CC0, CC BY, CC BY-SA ve kamu malı. Liste: `veri/foto_oto.json` (Wikidata P18 eşleştirmesi, otomatik). Elle hazırlanmış foto kartları (`veri/foto.json`) önceliklidir.

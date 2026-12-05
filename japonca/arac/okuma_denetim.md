# Okuma metinleri — dil ve süreklilik denetimi

Önce oku: OKUMA_KURALLAR.md (tümü), okuma_kontrol.py. Tüm metinlerin birleşik görünümü: okuma_tum.json (yalnız okumak için; düzenleme kaynak okuma_parca_XX.json dosyalarında).

Görevin: sana verilen metinleri ana dili Japonca olan bir editör ve bir Türkçe editör gözüyle denetle ve DÜZELT (yalnız sana verilen dosyalar).
1. Japonca: doğallık, dilbilgisi, edat, zaman uyumu, kelime seçimi, seviyeye uygunluk; garip/zorlama cümleler (yalnız kanji kapsamak için yazılmış gibi duranlar) daha doğal hale gelsin — kapsama %50'nin altına düşmesin (zaten altındaysa düşmesin).
2. Okunuşlar: her kanjili belirtecin okunuşu bağlamda doğru mu (rendaku, 日/人/今日/一日 gibi). pykakasi uyarıları kılavuz, karar senin.
3. Türkçe çeviri: anlam doğruluğu, sade ve doğal Türkçe (K11).
4. Süreklilik kararları (uygula):
   - Deniz: 17 yaşında lise (高校) öğrencisi. Yuki: ortaokul 3. sınıf (kışın lise sınavı). Ken: Deniz'in sınıf arkadaşı.
   - Sınıf öğretmeni her yerde **井上先生** (J533; 11. metinden önce gerekirse いのうえ先生). 荻野亮先生 ve sınıf öğretmeni olarak geçen başka adlar 井上先生 olur. Başka derslerin öğretmenleri (佐々木先生 fen, 嶋田先生 hat, 橘先生 edebiyat) kalabilir.
   - 9. metin Mayıs tatili (港町). 13. metin (Nara) Mayıs tatili değil: "haziran başında bir pazar günü aileyle" olsun.
   - 34. metin okul gezisi Kyoto'ya (Nara'yı tekrar etmesin).
   - 28. metin okulun 文化祭'ı (Ekim). 38. metin 文化祭 olmasın: Ken'in ağabeyinin üniversitesindeki 学園祭'a gidip お化け屋敷'na girerler (kanji sınırı izin verdiği ölçüde).
   - 49. metnin başlığı 9 ve 27 ile karışmasın (港町 yerine başka bir başlık).
5. Her düzeltmeden sonra `python3 -I okuma_kontrol.py <dosya>` → 0 HATA. Cümle sayısı en çok 14.
6. İkinci gözle son okuma.

Başka dosyaya dokunma; yedeği kendine özgü /tmp klasörüne al. Rapor (Türkçe, kısa): metin başına kaç düzeltme, önemli olanlar, emin olamadıkların.

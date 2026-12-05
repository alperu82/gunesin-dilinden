# Görev: Japonca GDT kanji kartları — bir parti

Rolün: Japonca dilbilimci + Güneş Dil Teorisi (Atatürk 1935) uzmanı. Türkçe→Japonca öğrenme kitabı için kart yazıyorsun. Her kartı iki kez kontrol et.

## Oku
1. /home/claude/japonca/KURALLAR.md — tüm kurallar (zorunlu).
2. Onaylı örnek kartlar: /home/claude/japonca/kanji_tum.json içinden birkaç kart (ör. 明, 男, 熱, 無). Aynı alanlar, aynı üslup.
3. Girdi partin: /home/claude/japonca/partiler/pNNN.json — her kayıtta: no (kalıcı J numarası), kanji, cizgi, grade, okunuslar_taslak (KANJIDIC2'den, kitap biçimine çevrilmiş), anlam_en, parcalar_krad, kok_adaylari (bileşenlerden kartı olanlar), tur, aday_bilesikler (JMdict yaygın kelimeleri; hepsi_bilinen = diğer kanjileri önceden öğrenilmiş).

## Üret
Çıktı: /home/claude/japonca/kanji_pNNN.json — girdideki her kanji için bir kart, aynı sırada. id = "J" + no (3 haneyi aşarsa 4 hane: J0186 değil J186; ör. no 1234 → "J1234").
Alanlar: id, kanji, anlam (Türkçe), cizgi, okunuslar [{tip, kana, r, anlam}], kun_r, grup, seg, kutular, ezber, guc, dayanak, not, ses_kopru, bilesikler (tam 4), dallar ([] — dalları birleştirmede ağaç kuracak), ve türemişse parca + kokler.

Kurallar (KURALLAR.md'ye ek):
- okunuslar: okunuslar_taslak'tan al. Romaji'de uzun ünlüleri makronla yaz (ō, ū: SHŌ, kyū; ou→ō yalnız gerçekten uzun ünlüyse). Her okunuşa kısa Türkçe anlam ekle. Çok nadir ya da eski okunuşları (jōyō dışı) çıkarabilirsin ama kartın bileşiklerinde kullanılan okunuş listede kalmalı.
- bilesikler: aday_bilesikler'den 4 tane seç (hepsi_bilinen = true olanlar öncelikli, yaygın ve öğretici olanlar). Kana ve romaji'yi kontrol et (makron), İngilizce anlamı Türkçeye çevir, düzensiz okunuşa ozel_okunus: true. Adaylar uygun değilse kendi bildiğin yaygın kelimeyi yaz.
- tur / kokler: kok_adaylari mekanik çıkarıldı. YALNIZ görsel olarak tanınan ve anlamlı bileşenleri kokler'e yaz (tek çizgi 一, ノ, 丨 gibi parçalar kök sayılmaz; 一 yalnız anlamın parçasıysa). parca alanını GÖRSEL sırayla yaz (soldan sağa, yukarıdan aşağı), kokler'in ilki parça yazımında ilk gelen kök olsun. Uygun kök yoksa kokler ve parca alanlarını hiç yazma (kart kök olur).
- grup: kanjinin ANLAMINA göre G1–G10 (S = sayılar). G6'yı gereksiz şişirme; en uygun anlam grubunu seç.
- GDT: genelde kun okunuşunun gövdesi; kun yoksa on (not ile). Güç neredeyse hep köprü; emsal yalnız KURALLAR'daki kitap örnekleriyle gerçekten aynı yolsa.
- Ezberde kanjinin görsel parçalarını kullan (ör. 休 = insan + ağaç → dinlenmek); GDT okumasıyla birlikte, ≤ 42 karakter.
- Uygunsuz/aşağılayıcı bileşik seçme.

## Doğrula (zorunlu)
Yerel sözlük kurulu: `python3 -c "from jamdict import Jamdict; j=Jamdict(); r=j.lookup('漢'); print(r.chars[0].stroke_count)"`; kelime için `j.lookup('漢字').entries`. Her kartın çizgi sayısını ve 4 bileşiğin kana okunuşunu bununla doğrula. Sonra python3 -I ile: JSON geçerli, kart sayısı = girdi, sınırlar (kutu anlamı ≤11, ezber ≤42, dayanak ≤22, ≤3 kutu, tam bir ana=1), sondaki ğ "tamamlar", 4 bileşik.

## Rapor
Kısa Türkçe: kart sayısı, kök/türemiş sayısı, güç dağılımı, ses köprüleri, emin olmadıkların. Kaynak dosyalara (kanji_tum.json, KURALLAR.md, partiler/) DOKUNMA.

## Ek kurallar (birikmiş kararlar, zorunlu)
- kokler: yalnız kartı daha önce yazılmış (numarası bu kanjiden küçük) ve kanjide GÖRSEL olarak açıkça, değişmeden seçilen VE anlamca o kökü temsil eden bileşenler. Kabul edilen değişmiş biçimler yalnız: 亻→人, 氵→水 (su anlamındaysa), 扌→手, 忄→心, ⺮→竹, 灬→火 (ateş anlamındaysa), 刂→刀, ⻊→足, 飠→食.
- Kök sayılmaz: başka parçanın içinde gizli parça; yalnız benzer görünen (罒≠目, 毋≠母, 礻≠示, 衤≠衣, 耂≠老, 氐≠氏); yalnız ses veren (ses bileşeni); farklı anlamda kullanılan (beden anlamındaki ⺼/月 ≠ ay; yeşim anlamındaki 王 ≠ kral; ayak anlamındaki 灬 ≠ ateş). Emin değilsen kök bırak. Tek çizgi parçalar (一 ノ 丨) kök değil.
- parca: temel CJK karakterleri; Ext-A/B glifi yerine kısa açıklama.
- ses_kopru: yalnız ses ve anlam birlikte güçlüyse (cha ≈ çay, kuro ≈ kara, tane ≈ tane, kata ≈ katı, kizamu ≈ kazımak); zayıfsa null.
- Bileşikler: tek kanjili kelime bileşik sayılmaz, mümkünse 2+ kanjili yaygın kelime.

- Geçici dosyalar: kendine ÖZEL klasör (/tmp/pNNN_<rastgele>/); başka ajanların klasörlerine yazma.

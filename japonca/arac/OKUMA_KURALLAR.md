# Japonca okuma metinleri (K24)

Tagalog kitabındaki okuma metinlerinin (K17) Japonca karşılığı. Kanjiler J001–J2520 sırasıyla öğrenilir; her 50 kanjide bir kısa okuma metni gelir.

## Gruplar
- Metin N, J(50·(N−1)+1) – J(50·N) aralığını kapatır. 51 metin var; 51. metin J2501–J2520 (20 kanji).
- Metinde yalnız **o ana kadar öğrenilmiş** kanjiler kullanılır: J001 … J(50·N). Daha sonraki bir kanjiyle yazılan kelime **kana** ile yazılır (hiragana; yabancı kelime ve ad katakana).
- Metin, **kendi grubunun yeni kanjilerinden olabildiğince çoğunu** doğal biçimde kullanmalı (hedef: en az %50'si; ilk metinlerde daha az olabilir). Önceki grupların kanjileri serbestçe tekrar edilebilir.
- Eski yazım/ad kanjileri (龍, 萬, 冨 …) ve çok seyrek ad kanjileri zorlanmaz; doğal kullanılamıyorsa atlanır.

## Biçim (dosyaya JSON olarak)
```json
{
  "no": 3,
  "aralik": [101, 150],
  "baslik": {"jp": [["朝","あさ"],["の",null],["市場","いちば"]], "tr": "Sabah pazarı"},
  "cumleler": [
    {"t": [["朝","あさ"],["、",null],["デニズ",null],["は",null],["市場","いちば"],["へ",null],["行","い"],["きます",null],["。",null]],
     "tr": "Sabah Deniz pazara gider."}
  ]
}
```
- `t`: belirteçler listesi. Her belirteç `[yazı, okunuş]`. Kanji içeren belirteçte okunuş **zorunlu** ve yalnız hiragana (bütün belirtecin okunuşu: `["行","い"]`, `["市場","いちば"]`). Kanjisiz belirteçte okunuş `null`.
- Okurigana ayrı belirteç olabilir (`["行","い"]`, `["きます",null]`) ya da aynı belirteçte (`["行きます","いきます"]`); ikisi de geçerli, ama okunuş belirtecin tam okunuşu olmalı.
- `tr`: doğal Türkçe çeviri (sade Türkçe, K11).
- 6–12 cümle. Cümleler kısa ve günlük Japonca (です／ます biçimi; ilk metinler çok basit). Seviyeye göre uzunluk artabilir.

## İçerik
- Ortak karakterler (süreklilik): **デニズ (Deniz)** Japonya'da okuyan Türk öğrenci; ev sahibi aile **田中さん** (田中 baba, 田中 anne), kızları **ゆき**; okul arkadaşı **ケン**. Her metin kendi başına okunabilen kısa bir sahne/olay; sırayla okununca Deniz'in Japonya'daki yılı gibi ilerler (mevsimler, okul, şehir, yolculuk, işler, haberler).
- Konu, grubun yeni kanjilerine göre seçilir (ör. hava kanjileri → yağmurlu gün; beden kanjileri → doktor).
- Dini/siyasi propaganda, şiddet, damgalayıcı ifade, yetişkin içerik yok. Hassas kanjiler (戦, 殺, 死 vb.) gerekirse tarafsız bağlamda (tarih dersi, haber başlığı) ya da hiç.
- Gerçek kişi, marka adı yok.

## Kontrol
`python3 -I okuma_kontrol.py okuma_parca_XX.json` hatasız geçmeli: sınır dışı kanji yok, okunuşlar hiragana, yapı doğru. Uyarılar (okunuş pykakasi ile uyuşmuyor, kapsama düşük) tek tek gözden geçirilir; okunuş gerçekten doğruysa uyarı kalabilir.

## Zaman çizgisi (süreklilik için)
- Metin 1–13: ilkbahar — Deniz Japonya'ya gelir, aileyle tanışır, okul başlar.
- Metin 14–26: yaz — tatil, deniz, festival, yolculuk.
- Metin 27–39: sonbahar — okul işleri, şehir hayatı, iş deneyimi, haberler.
- Metin 40–51: kış — yılbaşı, kar, sınav, Türkiye'ye dönüş hazırlığı ve veda.
Her yazar kendi metin aralığında bu çizgiye uyar; önceki parçalarda olanı bilmesi gerekmez.

## Süreklilik notu (metin 1'den)
Deniz 17 yaşında, lise (高校) öğrencisi. Tanaka ailesi 1–3. metinlerde 「たなか」 diye kana, 4'ten sonra 田中. Yuki ortaokulda (kışın lise sınavına girer). Öğretmenler: 井上先生 (sınıf), 佐々木先生 (fen), 嶋田先生 (hat), 橘先生 (edebiyat).

# Japonca GDT kartları — ajanlar için kural özeti (kart_sema_jp.md v1.3 + kart_sema_v2 + Atatürk 1935)

Örnek ve üslup: kanji_pilot.json, kanji_dal.json, kanji_kok2.json (onaylı 102 kart). Aynı alanları kullan.

## Alanlar
id, kanji, anlam, cizgi, okunuslar [{tip: on|kun, kana, r, anlam}], kun_r, grup, seg, kutular, ezber, guc, dayanak, not, ses_kopru, bilesikler [4 × {jp, kana, r, tr, ozel_okunus}], dallar [{k, parca, r: "kun / on", tr, grup}]
Türeyen kanjide ek alanlar: parca ("日 + 月"), kokler (bileşen olan kartlı kanjiler; ANA KÖK = parça yazımında ilk gelen; 亻→人, 氵→水, 扌→手).

## Okunuş biçimi (Hadamitzky & Spahn)
ON büyük harfle (NICHI), kun küçük harfle, okurigana parantezde: aka(rui), i(kiru). Bileşik biçimi tireyle: ko-, ama-. Her okunuşun Türkçe anlamı.
Bileşikler: 4 yaygın kelime; mümkünse daha önce kartı olan kanjilerden. Düzensiz okunuş (大人 otona, 七夕 Tanabata) ozel_okunus: true. Hadamitzky'nin listeleri kopyalanmaz. Kaba / ırkçı / aşağılayıcı kelime yok.

## GDT segmentasyonu (AUD s.99)
- Ünsüzle başlayan kelimede düşmüş ünlü parantezde geri konur: ta → (a)t + ağ
- Ünlüyle biten kelimede sona ğ eklenir: ki → (i)k + iğ
- Birimler (V + K). Okurigana (-i, -ru, -mu, -ku…) analiz dışı, yalnız gövde.
- つ (tsu) tek birim "ts". ch (ç), sh (ş), j (c) tek ünsüz.
- Kutu: [glif, anlam ≤ 11 karakter, ana 0/1]; en fazla 3 kutu; tam bir kutu ana = 1. Ezber ≤ 42 karakter. Dayanak ≤ 22 karakter.

## Saha (alan) değerleri — ABr s.204–207 (sade Türkçe)
| Unsur | Değer |
|---|---|
| a, e, ı, i | yakın |
| o, u, ö, ü | uzak, büyük alan |
| m (p, b, v, f, ğ, y aynı sahada) | en yakın alan, sahiplik |
| n | bize bitişik, sınırlı alan; şimdiki zaman |
| s | oldukça geniş alan |
| z | daha büyük alan; uzaklık, yokluk |
| ş, c, ç, j | dar, değişen alan; beraberlik |
| l | uzak, belirsiz; enginlik |
| t, d | yapıcılık, yapılmış olmak |
| k, g, h | tamamlar, anlamı belirler, hareket verir |
| r | yakın, kesin alan; ayırt etme |
| ts | tabloda yok → "yapıcı", köprü |
| w | tabloda yok → m grubu, köprü |

## Ağ'ın 9 anlamı (ABr s.213–214) — yalnız buna dayanan okuma KÖPRÜDÜR (K14)
1 güneş · 2 ışık, parlaklık · 3 sıcaklık · 4 ateş · 5 yükseklik, büyüklük, kuvvet, sahip · 6 hareket, zaman, hayat, büyüme · 7 renk, su · 8 yer, toprak · 9 ses, söz

## Güç etiketi
- kaynak: kanji kartlarında kullanılmaz (alan değerinden anlama geçiş bir çıkarımdır).
- emsal: YALNIZ kitapta aynı yolla (aynı kök biçimi ve ek) çözümlenmiş kelime varsa, sayfasıyla. Bilinen örnekler: akşam = ak+as+am s.101; gece = eg+ec+eğ s.104; yatsı s.110 (ay = bitmek); yok = ay+ok s.112; ne = en+eğ s.234; mez = em+ez (ez = yokluk) s.232; güneş = üg+ün+eş s.155; ağız = ağ+ız s.155; göz = ög+öz s.138; dudak s.139; kuvvet = uk+uv+eğ+et s.42; umut = um+ut s.40; zaman = uğ+uz+am+an s.18.
- köprü: diğer her şey. Şüphede köprü. Yanlış "emsal" demek, "köprü" demekten çok daha kötüdür.
- Sondaki ğ kutusu her zaman "tamamlar".

## Diğer kurallar
- K13: Etimoloji, Eski Japonca, Çince köken bilgisi YAZILMAZ.
- Kun okunuşu yoksa on okunuşu analiz edilir; not: "On okunuşu analiz edildi; Japonca testi sayılmaz."
- K9 ses köprüsü: yalnız doğal ve gerçek bir Türkçe kelimeye benziyorsa (yama ≈ yamaç, ta ≈ tarla, yon ≈ yön); yoksa null.
- Ezberde kanjinin görsel parçaları kullanılabilir (明 = güneş + ay).
- Sade Türkçe (K11).
- grup: kanjinin ANLAMINA göre G1–G10 (S = sayılar). G10 = yokluk, olumsuzluk, uzaklaşma, bitme.
- Japonca doğruluk: okunuş, çizgi sayısı, anlam jisho.org (https://jisho.org/search/<kanji>%23kanji) ile doğrulanır.

## Topluluk ezberleri ve yazarın ezberi (09.12.2026)
- Yazarın kendi benzetmesi kartın resmini ve ezber cümlesini değiştirir (ilk örnek: 買 = başında merdiven taşıyan adam). Yeni derlemede bu kayıt korunur: cizim_tum.json / kanji_tum.json içindeki 買 satırları elle düzeltildi.
- claude.ai sayfasında okurlar karta kendi ezberini önerir (db: oneriler/<kullanıcı>). Yalnız sayfa sahibi öneri listesini görür; "Yayınla" dediği öneri ezberler/<kanji kodu> altında herkese görünür. Ad gösterilmez.
- Öneri gönderebilmek için sayfa kişiyle en az "Contributor" düzeyinde paylaşılmalı; görüntüleyenler yalnız yayınlananları okur. GitHub Pages sürümünde bu bölüm görünmez (sunucu yok).

## Detaylı sahne (foto) kartları (09.12.2026)
- Yazarın zorlandığı kanjilerde basit çizim yerine harfin çizgilerine birebir oturan detaylı bir sahne kullanılır. Kartta "harf penceresi" görünür (sahne karartılır, harfin içi aydınlık); dokununca harfsiz sahneye geçer.
- Görseller veri/foto/<kod>-pencere.webp ve <kod>-sade.webp (800 px), sayfaya veri/foto.json'dan gömülür (build.py __FOTO__). Sahne kaynağı arac/foto/<kod>_<okunuş>.py.
- Sahnedeki her detay bir çizgiyi taşır; harfle ilgisiz süs konmaz. Önce yazı tipindeki çizgi konumları piksel olarak ölçülür, sahne ona göre kurulur.
- İlk örnek: 方 (tabela = 亠, yol = ノ, nehir = 𠃌).

## Çizim zinciri (09.12.2026, 7 rollü tartışmanın uzlaşısı)
- Ana sıra (id) ve 51 okuma metni değişmez. "Çizim zinciri" ikinci sıradır: 250'lik sıklık katmanları içinde aile/zincir (veri/zincir.json). Seçim kullanıcı ayarında saklanır.
- Her kartta bağ satırı: "A (anlam) + X (anlam) → B (anlam)", türü: öncekine ek / aynı aileden / hatırla. Köken iddiası taşımaz (K13).
- Yazarın kendi benzetmesi olan kartlarda bağ satırı o benzetmeye uyar (買, 忘, 意, 前, 今, 新).
- Yazılı bağ cümlesi en çok 60 karakter, sade Türkçe; önce ilk 250 kanji için partiler hâlinde.
- Bir iki çizgi farklı komşu çiftlerde (牛/生) fark vurgulanır, resim öncekinden türetilir (hafıza sarayı kuralı).

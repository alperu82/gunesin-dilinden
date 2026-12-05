# Düzeltme turu görevi (reviewer + piktogram tasarımcısı)

Önce oku: CIZIM_KURALLAR.md (tümü; özellikle "Haç benzeri biçimler"), kanji_tum.json (anlam, parca, kokler, ezber için).

Yalnız SANA VERİLEN dosyaları düzenle (yerinde; aynı JSON biçimi {"resim"|"sahne":{…},"not":{…}}). Başka dosyaya dokunma.
Başlamadan önce dosyalarının yedeğini kendi /tmp/duz_<ad>_<rastgele>/ klasörüne al. PNG'leri yalnız orada üret.

Adımlar:
1. Tüm çizimlerini Playwright ile 4×5'lik ızgaralarda hem tek başına hem kırmızı kanji bindirilmiş görüntüle (font-size 84, merkez 50,53) ve hepsine gözle bak.
2. Şu sorunları bul ve düzelt:
   a. Okunmayan / anlamla bağı kopuk / aşırı kalabalık / kanjinin kopyası gibi duran çizimler → yeniden çiz (bileşen resimlerini koruyarak).
   b. "Haç olmasın" diye onaylı 木, 扌, 十, 土, 甲, 寺, 文 gibi parçaların değiştirildiği yerler (yaprakla örtülen kesişim, V kollar, T dikiş, kaldırılmış çizgi) → onaylı biçime geri döndür. Yalnız tek başına duran, dini simge gibi okunan artı/haç kaçınılır.
   c. Ortak parçaların farklı çizimleri → kanonik biçime getir: 刂 = 別 sahnesindeki mutfak bıçağı; 灬 = 点 sahnesindeki alevler; 阝 sol = 陽 sahnesindeki yeşil tepe, 阝 sağ = 都 sahnesindeki bayrak; 頁 = 順 sahnesindeki yüz; 月 (ay) = cizim_jp.json 月 resmi; beden 月 = 肌 sahnesi.
   d. Kenardan taşan, 4 birimlik kenar payı olmayan öğeler.
3. Sınırlar: resim ≤1500, sahne ≤2000 karakter; not ≤70 (resim) / ≤80 (sahne). Tek tırnak; yalnız path/circle/ellipse/rect/line/polygon/polyline/g. Dini/siyasi sembol, şiddet, silah, damgalayıcı tasvir yok.
4. Düzelttiklerini yeniden görüntüleyip ikinci gözle kontrol et. python3 -I ile JSON'u doğrula.

Rapor (Türkçe, kısa): kaç çizim incelendi, kaç tanesi hangi nedenle değişti (a/b/c/d), hâlâ zayıf kalanlar.

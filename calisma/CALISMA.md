# Çalışma düzeni: oturumlar, roller, yayın

Bu depo birden çok Claude Code oturumunda (ya da claude.ai sohbetinde) ve rol ajanlarıyla aynı anda geliştirilir. Rol ajanları `.claude/agents/`, hafızaları `.claude/agent-memory/<rol>/MEMORY.md`. Ortak zemin bu depodur. Kurallar ve kararlar burada ve `japonca/arac/KURALLAR.md` içinde durur.

## İş alanları (her biri ayrı bir oturum)

| Oturum | Alan | Yazdığı dosyalar |
|---|---|---|
| 1 · Site ve altyapı | Japonca sayfa kodu, Firebase/kullanıcı kaydı, testler, Tagalog sitesi kodu | `japonca/arac/sablon.html`, `japonca/arac/*.py`, kök site dosyaları, `tests/` |
| 2 · Japonca çizim ve fotoğraf | Detaylı sahneler, gerçek fotoğraflar, yazarın benzetmeleri | `japonca/veri/foto*`, `japonca/veri/cizim_tum.json`, `japonca/arac/foto/` |
| 3 · Japonca ezber ve bağlar | Bağ cümleleri, ezber cümleleri, çizim zinciri | `japonca/veri/zincir.json`, `japonca/veri/kanji_tum.json` (ezber alanı) |
| 4 · Tagalog kitabı | Kartlar, kitap PDF'leri, okuma metinleri | `data/`, `pdf/`, Tagalog kitap dosyaları |

Bir sohbet başka alanın dosyasına ancak gerekirse ve küçük dokunur; commit mesajında belirtir.

## Her işin akışı

1. `git pull` (sığ klonda: `git fetch --depth=50 origin main && git rebase origin/main`).
2. Yalnız kendi alanının dosyalarını değiştir. `japonca/index.html` dosyasını elle düzenleme.
3. Japonca için sayfayı derle: `cd japonca && python3 -I arac/derle.py`. Derleme sonucu `index.html`'dir; elle düzenlemeye gerek kalmaz.
4. Etki analizine göre gerekli testleri çalıştır (tam test yalnız gerçekten gerekirse).
5. Commit, sonra `git -c push.negotiate=true push origin HEAD:main`. Reddedilirse yeniden çek, yeniden derle, yeniden gönder.
6. claude.ai sayfasını yayınla (aşağıda). GitHub Pages `main`'den kendiliğinden güncellenir.

## claude.ai sayfası (Güneşten Kanjiye)

- Bağlantı: https://claude.ai/artifact/24Qqe6sKEZnfdG3gdirhZf
- Yayın: push ettikten sonra `get_artifact` ile canlı sürümü al, `publish_files` ile `japonca/index.html` dosyasını o sürümün üstüne gönder.
- Sürüm çakışırsa (başka sohbet önce yayınladıysa) yayın reddedilir: yeniden çek, derle, yeniden gönder. Böylece kimse ötekinin işini ezmez.
- Veritabanı: öğrenme işaretleri ve ayarlar `data/users/<id>/`, öneri kutusu `oneriler/`, yayınlanan topluluk ezberleri `ezberler/`.

## Veri dosyaları

- `japonca/veri/*.json` kayıt başına satırdır; git farklı kartlardaki değişiklikleri kendisi birleştirir.
- `derle.py --kontrol`, `index.html`'in depodan birebir üretildiğini doğrular.

## Kullanıcının kalıcı kuralları (özet)

- Sade Türkçe. GDT değerleri Atatürk 1935 kaynağından. Gerçek etimoloji kullanılmaz.
- Yazarın kendi benzetmesi her zaman önceliklidir; kart, bağ satırı ve çizim ona uyar.
- Yanıt vermeden önce iki kez düşün; roller kendi işini ikinci gözle denetler.
- Yalnız etkilenen yerleri test et. Gereksiz büyük işlere girme.
- Kod git ile sürümlenir. Her push'tan önce origin'den son hâl alınır.
- Grafiklerde uluslararası danışmanlık biçimi, görsellerde altın oran.
- Fotoğraflar yalnız serbest lisanslı (CC0, CC BY, CC BY-SA) ya da yazarın kendi fotoğrafı; kaynak kartta yazılır.

## Paralel oturumlar (Claude Code)
- Her iş alanı için ayrı bir Claude Code oturumu aç (ayrı terminal, masaüstü uygulamasında ayrı oturum ya da web'de ayrı görev).
- Aynı makinede çakışmamak için her oturum kendi git worktree'sinde çalışabilir: `git worktree add ../gd-cizim main` gibi; ya da ajan tanımında `isolation: worktree`.
- Başlangıç metinleri `calisma/baslangic/` altında.

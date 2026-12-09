# Güneşin Dilinden: proje talimatları

Güneş Dil Teorisi (GDT, Atatürk 1935) ile dil öğreten ücretsiz kart kitapları ve siteler:
- **Tagalog ↔ Türkçe** (ana karar: iki yönlü; ayrıca İngilizce baskılar). Kök dizindeki site (`index.html`, `app.js`, `tr/ fil/ en/`, `data/`, `pdf/`).
- **Güneşten Kanjiye** (Japonca, 2.520 kanji): `japonca/`. claude.ai sayfası: https://claude.ai/artifact/24Qqe6sKEZnfdG3gdirhZf

Yazar: Alper Ulusoy. Lisans: CC BY-NC-SA 4.0 (CC BY-SA fotoğraflar hariç, README'ye bak).

## Çalışma kuralları
- İletişim Türkçe, sade dille. Yanıt vermeden önce iki kez düşün; hata ve eksik için ikinci gözle bak.
- Proaktif öner, büyük resmi birlikte gör; ama gereksiz büyük işlere girme.
- Uzman rollerle çalış (`.claude/agents/`): site-mimari, cizim-foto, ezber-bag, gdt-uzmani, ux-psikolog, denetci. Önemli kararlarda rolleri paralel çalıştırıp tartıştır, uzlaşıyı ve uzlaşılamayan noktaları ver. Her rol öğrendiğini kendi hafızasına (`.claude/agent-memory/<rol>/MEMORY.md`) yazar.
- Testleri yalnız etki analizine göre çalıştır (`tests/etki.py`; Japonca için `japonca/arac/derle.py --kontrol` + hedefli Playwright). Tam test yalnız gerçekten gerekirse.
- Kod git ile sürümlenir. Her push'tan önce origin'den son hâli al; birleştirmeyi kendin yap.
- Görsellerde altın oran; grafiklerde uluslararası danışmanlık biçimi.
- GDT değerleri yalnız 1935–36 kaynaklarından; gerçek etimoloji kullanılmaz. Yazarın kendi benzetmeleri her zaman önceliklidir.

## Japonca kolunun akışı
1. Yalnız kaynakları değiştir: `japonca/arac/sablon.html` (kod), `japonca/veri/*.json` (veri). `japonca/index.html` elle düzenlenmez.
2. Derle: `cd japonca && python3 -I arac/derle.py`.
3. Etkilenen yeri test et, commit, `git push`.
4. claude.ai sayfasını sürüm kontrolüyle yayınla (canlı sürümü al, `index.html`'i onun üstüne gönder; çakışırsa yeniden çek ve derle). GitHub Pages `main`'den kendiliğinden güncellenir.

İş bölümü, paralel oturumlar ve dosya sahipliği: `calisma/CALISMA.md`. Kanji kuralları: `japonca/arac/KURALLAR.md`.

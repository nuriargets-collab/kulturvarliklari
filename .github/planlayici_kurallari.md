# Okul gezisi planlayıcısı: uygunluk kuralı (16 Ara 2026)

Planlayıcıya (gezi-planla.html, `P` dizisi) yalnızca **kültür varlıkları** alınır; liste `.github/scripts/planlayici_uret.py` ile katalogdan (data.json) üretilir ve her yayında doğrulanır (`yayin_dogrula.py`).

- **Alınan türler:** Müze, Ören Yeri, Kale & Tarihi Yapı, Dini Yapı, Yeraltı Şehri.
- **İstisna:** tarihî bağı belgelenmiş doğal alanlar tek tek eklenir (şu an: Y1589 İstiklal Yolu). Otomatik ekleme yapılmaz.
- **Dışarıda bırakılan:** şelale, kanyon, göl, doğal alan, kayak merkezi, koy ve plaj, akarsu, rafting, yürüyüş yolu gibi doğa türleri. 16 Aralık itibarıyla 67 kayıt (34 şelale, 11 kanyon, 10 göl, 6 doğal alan, 3 kayak merkezi, 2 koy ve plaj, 1 akarsu). Bunlar hata değildir; okul gezisi kâğıtları müze ve ören yeri muhatabına göre hazırlanır.
- **Muhatap:** müzelerde boş bırakılır (uydurma muhatap yazılmaz); diğerlerinde "<il> İl Kültür ve Turizm Müdürlüğü".
- **İller:** 81 il ve KKTC'nin 6 ilçesi ayrı gruplarda gösterilir (Türkiye / KKTC). İl adı katalogdaki tek yazımdan gelir (ör. Elazığ).
- Kararların tam listesi: `.github/planlayici_kararlar.csv`.

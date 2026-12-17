# Okul gezisi kâğıtları — her çalıştırmada uygulanacak yöntem

Amaç: öğretmen kutusunda "Okul gezisi kâğıdı" olmayan bütün yerlere TR + EN gezi kâğıdı (kullanıcı, 17 Ara 2026: "öğretmen kâğıdı, hikâye ve açıklamalar 2122 kültür varlığı bitene kadar tamamlansın").
Kuyruk: `gezi_kuyrugu.json` (kaynak dalı). Araç: `gezi_kagit.py`. Örnek kayıt: `g/gz001.py` (Saraçhane Köprüsü). Biçim, eski gezi kâğıtlarıyla aynıdır (ör. ogretmen/efes-gezi.pdf).

## 0. Hazırlık
TAMAMLAMA.md 0. adımın aynısı. Ek olarak PDF için Chrome gerekir: `/usr/bin/google-chrome` yoksa `npx playwright install chromium` ile kur ve `ws_zaman.py`'deki `CHROME` yolunu o kurulumla değiştirme; bunun yerine `ln -s <chromium yolu> /usr/bin/google-chrome` yap.

## 1. Rezervasyon
`gezi_kuyrugu.json`'da `kuyruk`un ilk **25** kaydını `isleniyor`a (sid, UTC tarih-saat) taşı; commit "rezerve gzNNN"; hemen `git push origin kaynak`. Reddedilirse `git fetch && git reset --hard origin/kaynak` ve sıradaki 25 ile yeniden dene. `isleniyor`da 3 saatten eski kayıt varsa onları da işle.

## 2. İçerik (her yer, TR ve EN)
Önce yerin sayfasını ve açıklamasını oku (`api/texts.json[sid]`), sonra web araması ile doğrula.
- `ad`: kâğıt başlığı (TR: sayfadaki ad; EN: `data.json` n.en).
- `once`: 2–3 cümle; ne, nerede, ne zaman, neden önemli. Yalnız doğrulanmış bilgi.
- `dusun`: gezi öncesi tahmin sorusu (açık uçlu).
- `bul`: 4–6 madde [başlık, soru]. **Yerinde gerçekten görülebilen** şeyler (yapı öğesi, salon/bölüm, kalıntı, manzara, bilgi levhası). Cevabı yerinde gözlemle bulunur ya da doğrulanmış bilgiyle verilir. Emin olunmayan sayı/ayrıntı sorulmaz; gerekirse "bilgi levhasına bak" denir.
  - Müze: salonlar/öne çıkan eser türleri (yalnız doğrulanmış koleksiyon bilgisi; belirli bir eser adı ancak doğrulanmışsa).
  - İbadet yeri: mihrap, minber, minare, kubbe, avlu, şadırvan, kitabe gibi öğeler (varlığı doğrulanmışsa).
  - Doğa alanı: yer şekli, su, bitki örtüsü, güvenli gözlem; tehlikeli etkinlik önerilmez.
- `sonra`: 2 açık uçlu soru (karşılaştırma, kartpostal, çizim).
- `cevap`: bul sorularının cevapları; gözleme dayalılar için "gözleme dayalıdır" de.
- `kucuk`: 3–5. sınıf için 2 kısa soru + bir çizim. `lise`: neden-sonuç/karşılaştırma sorusu + (İpucu: …).
Yasak: cavac.at; muze.gov.tr metni; ücret/saat/gün; uydurma bilgi. Kapalı (durum.json'da kapali) yerde `once`'a "Yer şu an ziyarete kapalı olabilir; gitmeden önce resmî kaynaklardan kontrol edin." ekle.

## 3. Uygula
`g/gzNNN.py` (NNN sıradaki; `ls g | grep gz`): `G = {'SID': {'tr': dict(ad=..., once=..., dusun=..., bul=[[...],...], sonra=[...,...], cevap=..., kucuk=..., lise=...), 'en': dict(...)}}`
`cd /home/claude/kaynak && python3 gezi_kagit.py gzNNN` → her yer "tamam"; 1–2 PDF'i `pdftoppm -r 60` ile görsel kontrol et (taşma yok, 2 sayfa).

## 4. Ek iş (kuyrukta varken önce bunu yap): eksik "Zamanda yolculuk" kâğıtları
`gezi_kuyrugu.json` → `zaman_kagidi_kuyruk` boş değilse, bu turda önce onları yap: `g/ws76.py` biçiminde `g/wsNN.py` yaz ve `python3 ws_ekle.py wsNN` çalıştır; işleneni `zaman_kagidi_tamamlanan`a taşı.

## 5. Kayıt ve yayın
- `gezi_kuyrugu.json`: işlenenleri `isleniyor`dan `tamamlanan`a taşı. kaynak: commit "gzNNN", `git pull --rebase`, `git push origin kaynak`.
- site: `git add -A` (PDF'ler dahil), commit "Okul gezisi kâğıtları gzNNN: N yer (TR + EN)", `git pull --rebase`, `timeout 300 git push -q origin HEAD:main`.
  Tek satırlık JSON'larda (ogretmen/kagitlar.json, api/texts.json) ya da ogretmenler.html'de rebase çakışırsa: `git rebase --abort; git fetch; git reset --hard origin/main`, `python3 gezi_kagit.py gzNNN` yeniden (PDF'ler yeniden üretilir), tekrar commit/push.
- Deploy sürüyorsa itmeden önce bitmesini bekle.

## 6. Sınırlar
Yalnız bu iş. Başlık/meta/JSON-LD/URL'lere dokunma. Sonunda kısa Türkçe özet: kaç yer, atlananlar (sebep), kalan.

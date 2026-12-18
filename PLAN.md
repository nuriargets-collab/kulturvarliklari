# Kültür Varlıkları — üretici araçların yeniden kurulumu (13.12.2026)
Eski sitegen/gen.py ortam sıfırlanınca kayboldu (GitHub'da hiç yoktu). Bu dal (kaynak) artık tüm araçların yedeği.

## Mevcut veri kaynakları (main dalında, yayınlanmış site)
- data.json: 1938 yer {sid, slug, name, city, region, type, sub, img, n{dil}, c{dil}, lat, lng}
- api/texts.json: 3453 kayıt, sid -> {tr,en,de,...} uzun metinler
- metinler.json: sid -> [tr metin, ...] (1934)
- fotokunye.json: görsel künyeleri
- api/catalog.txt, sitemap-*.xml, gezilecek/<il>.html, yer/<slug>.html x 8 dil
- Bir yere atıf yapan dosyalar (örnek mavi-kosk): 8 dilde kendi sayfası + 8 komşu yer sayfası (yakındakiler),
  gezilecek/<il>.html (8 dil), sitemap-*.xml, sitemap-gorsel.xml, index.html (8 dil), zaman-cizelgesi.html, oyun.html,
  ogretmenler.html, ogretmen/kagitlar.json, mufredat.html, gezi-planla.html, derleme-*.html

## Plan
1. yer_ekle.py: g{N}.py biçimindeki yeni yerleri alır; data.json / texts / metinler / catalog günceller;
   aynı türden mevcut bir sayfayı kalıp alarak 8 dilde yer sayfası üretir; il sayfaları, site haritaları,
   komşu sayfaların "yakındakiler" listelerini günceller.
2. Önce mevcut bir yeri (ör. Y1567) yeniden üretip canlıdaki sayfayla karşılaştır (fark testi).
3. metin_guncelle.py (uzatma görevi için), ws (öğretmen kâğıdı) üretimi sonra.

## Bulgular (13.12 akşam)
- TR metinlerde yumuşak tire: lib/heceler.py (min 8 harf, sol/sağ ≥3, son ünsüzden önce böl) canlıyla birebir. Diğer dillerde tire yok.
- Ses dosyası adı: SID-sha1(texts.json[sid][dil])[:8].mp3 (api/seslendir.php ile aynı). Zaman hikâyesi: ZSID-....mp3.
- Aynı türden iki yer sayfasının farkı 132 bölge: head (title/desc/og/keywords/JSON-LD), dil bağlantıları (slug),
  hero (eyebrow tür·alt tür·il, h1), crumb (bölge, il slug), facts (konum, bölge, tür, dönem), eylemler (koordinat, sid),
  dinle mp3, story, zaman kutusu (3 SVG çizim: coğrafya verisinden; tablo, başlık, hikâye 4 cümle, mp3), öğretmen pdf bağlantıları,
  atıf (cite), SSS (konum, süre, MüzeKart, dönem, yakındakiler), quiz (5 soru, çeldiriciler başka yerlerden), formlar (sid),
  GetYourGuide sorgusu, Google Maps otel/restoran sorguları, hava/minimap koordinat, foto/düzeltme formları (sid), tur kutusu,
  Yakındaki yerler (6 kart: slug, img, ad, il, ~km), KV_TEXT (8 dil metin JSON).
- Yöntem: aynı tür + aynı dildeki güncel bir sayfayı kalıp al, bu bölgeleri yeni verilerle değiştir (yer_ekle.py).
- Açık iş: zaman SVG çizimlerinin üreticisi kayıp → yeniden yaz ya da ilk sürümde SVG'siz zaman kutusu.

## Durum (13.12 gece)
- yer_ekle.py: kalıp sayfadan 8 dilde yer sayfası üretimi HAZIR. Test: Orhan Camii (Çalık kalıbıyla) ve Çalık Camii (Orhan kalıbıyla)
  8 dilde canlıyla birebir (çizim ve yarışma şıkları hariç). Rastgele 8 yerde kalan farklar eski sayfa düzeni / yere özgü ekler.
- Yere özgü bölümler örnek sayfalardan: Ne zaman gidilir (bölge+tür), MüzeKart (giriş sınıfı), ders konuları (tür+dönem çoğunluğu),
  JSON-LD @type (alt tür çoğunluğu), sameAs (qid), ücretsiz giriş (ibadet), özgün ad (alternateName / p.orig).
- Giriş sınıfları: liste_disi, bakanlik, duzensiz, ibadet, kurum, kktc, ozel, yok (doğal alan).
- Sıradaki: site geneli güncelleyiciler (data.json, texts, metinler, catalog, sitemap, il sayfaları, komşu sayfalar, index KV listeleri,
  zaman-cizelgesi, oyun, ogretmenler/kagitlar/mufredat/gezi-planla, derleme-*), zaman çizimi (cizim.py), og kartı, zaman PDF.

## Durum (14.12 sabah)
- ws_zaman.py: zaman kâğıdı üreticisi (HTML → headless Chrome → A4 PDF, çizimler sayfadaki zaman kutusundan, QR sayfa#zaman).
  pdf_oku() mevcut kâğıttan içerik okur (onarım için); yeni_kayit() elle yazılan içerikten kayıt kurar.
- ws_onar.py + ws_toplu.py: çizimsiz kalmış 621 kâğıt (TR+EN) çizimli yeniden üretildi.
- ws_ekle.py gNN: yeni kâğıtları üretir ve sayfa/kagitlar.json/ogretmenler/teachers/gezi-planla/mufredat/sayıları günceller.
  İçerik dosyası biçimi: g/ws76.py.
- Yeni grup eklenince: g/wsNN.py yaz → python3 ws_ekle.py wsNN.
- metin_guncelle.py gNN: var olan yerin metnini 8 dilde günceller (texts.json, metinler.json, catalog, index TEXTS, 8 dil sayfa:
  meta/og/ld açıklama, hikâye, KV_TEXT, ses adı). uzatilan.json: uzatılan yerlerin listesi (tekrar seçme).
- 14.12: 2. tur uzatma (g/uzat2.py): İznik surları, Lystra, Beykoz Cam ve Billur, Tavium, Bursa Kent Müzesi.
  Tavium konumu Sorgun → Büyüknefes (Yozgat merkez) düzeltildi (sayfalar, katalog, index, gezi-planla, öğretmenler, kâğıtlar).
  Sayaç raporu bu turda okunamadı (parolalı, bilgisayar bağlı değildi): seçim en kısa metinli tanınmış yerlerden yapıldı.
- eser_ekle.py gNN (14.12): yıldız eser ekleyici yeniden kuruldu (8 dil sayfa, eserler dizini+sayılar+ItemList, müze/buluntu yeri
  sayfaları, haftanın gizemi, site haritaları, kagitlar/ogretmenler, TR/EN eser inceleme PDF). Görsel: gorsel-aday.yml (aday → secim.json → indir),
  /tmp/eser_img/<eid>.jpg. İlk grup g/eser92.py: E92 Trabzon Hermes, E93 Salamis Artemis (Güzelyurt), E94 Amasya Teşup.
  Eksik: ilim/<il>.html dönem kartları güncellenmiyor.

- 14 Ara: ilim_eser.py ile 7 eser ilim sayfalarına eklendi. Y138 Misis Mozaik Müzesi: kapatıldı, mozaikler Adana Müze Kompleksi Mozaik Teşhir Salonu (2018) — kullanıcıya soruldu.

- 14 Ara: ilim_dil.py — TR ilim sayfalarından 7 dil üretir (ilim_eser.py ya da TR ilim değişikliğinden sonra yeniden çalıştır). ark_dil.py — arkeoloji.html 7 dil. surum.py ESKI YENI — JS/CSS sürüm etiketi.

## Kültür varlığı sayısı (14 Ara 2026)
- Tek kaynak data.json. Yer ekleyip/sildikten sonra: `python3 .github/scripts/sayi_esitle.py` (ana sayfa, basın, destek; 8 dil; meta + istatistik + xcount). yer_sil.py bunu kendisi çağırır.
- Metindeki sayılar <span data-kvsay>; /sayi.js canlıda /api/sayi.php'den (data.json'u okur) günceller.

## Fotoğraf ekleme (14 Ara 2026)
- Fotoğrafsız yere görsel: img/, img/md, img/hd (+webp) hazırla → foto_ekle.py kayit.json → kunye_satir.py (künye satırı). Mükerrer silme: yer_sil.py SID SLUG yer/HEDEF.html; sonra .htaccess kuralını /$1yer/... yap, gezilecek 'stop' ve zaman bağlantılarını kontrol et.

## Kalıcı kural (15 Ara 2026, kullanıcı)
- Türkçe sayfa her zaman esastır. Diğer dillerin sayfa yapısı (bölüm sırası, bölümler) Türkçe ana sayfaya göre olur. TR değişince ana_dil.py yeniden çalıştırılır.

## Tur 2-3 ekleme süreci (15.12.2026)
- Karar listesi: Claude-Eksik-Yerler-Karar-Tur2-Tur3.csv (Karar sütunu güncel tutulur).
- Gruplar g82'den itibaren il il; her yer web'de doğrulanır, koordinat Nominatim (tarayıcı sekmesi "seed").
- yer_ekle.py: başka yerin kalıbından gelen zaman kutusu artık otomatik kaldırılıyor.

## İç sayfa tasarımı (16 Ara 2026)
- Kaynak: kulturvarliklari/.github/onizleme/ic.css + ic.js → `python3 .github/onizleme/ic_birlestir.py` ds.css sonuna ve app.js başına (IC-BASLA/IC-BITIR) yazar. HTML'e dokunulmaz; yeni sayfalar da otomatik alır.
- Cloudflare css/js'yi 7 gün saklıyor (?v= aynı kalınca). ds.css/app.js değişince Cloudflare > Caching > Custom Purge ile ds.css?v=20261215b ve app.js?v=20261215b temizlenmeli.
- Yer sayfası sekmeleri yapıya göre (id/sınıf) dağıtılır: #zaman→Tarih (hikâye Genel bakışa kart), #kazi/.planbox→Tarih, eserler/ bağlantılı .glinks→Eserler, .whenbox/#erisim/sponsorlu tur→Ziyaret, öğretmen/#odev/.quiz→Eğitim, gerisi Genel bakış.

- 16 Ara: eser95.py — E95 Sagalassos Poseidon (Burdur Müzesi), E96 Nakoleia Herakles (Eti Arkeoloji Müzesi). gorsel-aday.yml artık itmeyle de çalışır: aday.txt/secim.json itilince; commit mesajında [indir] varsa indir modu (tarayıcı gerekmez). Kahramanmaraş/Sinop/Kastamonu/Tokat için uygun Commons eser fotoğrafı bulunamadı.

- 16 Ara: il sayfası rota bandı, dönem ve ilçe filtresi (ic.js). Yer ekleyince/dönem-konum değişince: python3 .github/scripts/donem_uret.py (donem.json + ilce.json). ds.css/app.js değişince Cloudflare purge.

- 16 Ara: 3. tur uzatma (g/uzat3.py): Kyzikos, Selge, Nikomedia, Sillyon, Pompeiopolis. Pompeiopolis metni güncellendi: kazılar 2024ten beri Karabük Ün. (Geleceğe Miras); 2026 bazilika mozaiği. Sayaç raporu okunamadı (bilgisayar bağlı değildi); seçim en kısa metinli tanınmış antik kentlerden.

## Kalıcı metin kuralları (17 Ara 2026, kullanıcı kararı)
- Geriye dönük toplu değişiklik yok: mevcutlar BİR KEZ düzeltiliyor (tamamlama_kuyrugu.json, hikaye_kuyrugu.json; saatlik görevler), kurala uyanlara dokunulmuyor.
- Yeni yer: açıklama 60–200 kelime (hedef 100–160), 8 dil. ekle76.py kural dışı kaydı reddeder.
- Zamanda yolculuk hikâyesi: 50–200 kelime, yerin önemine göre (HIKAYE.md).
- Mevcut sayfaların başlık/meta/JSON-LD/URL'si değiştirilmez (SEO).
- Türkçe seste sayılar/MÖ/MS/UNESCO api/_okunus.php ile okunur (yalnız yeni üretilen sesler).

## 18 Ara 2026 – eser97
- E97 Maraş Aslanı (KMM02, bul Y1404). Diğer adaylar (Sardes sinagog mozaiği: Commons fotoğrafları yerindeki kopyalar; Mardin, Tokat, Elazığ, Kastamonu: uygun Commons fotoğrafı yok) atlandı.
- eser_ekle.py: kahraman başlığı (h1 + dönem) artık değiştiriliyor; E91–E96 sayfaları onarıldı.

## Rusça (9. dil) — kullanıcı onayı 18 Ara 2026 21:15
- Kullanıcı: "ruscayıda ekleyelim". Sıra: mevcut açıklama/hikâye düzeltmeleri bitince, yeni yerlere geçmeden ÖNCE.
- Gerekçe: 2025'te en çok ziyaretçi gönderen ülke Rusya (6,90 milyon).
- Kapsam: /ru/ altında tüm sayfalar (yerler, kentler, müzeler, eserler, statik sayfalar), arayüz metinleri, texts.json'a 'ru'.
- Mevcut sayfalara yalnız dil menüsüne "Русский" ve hreflang ru bağlantısı eklenir; mevcut title/meta/og/JSON-LD/URL'ye dokunulmaz (kullanıcı Rusça eklemeyi onayladı).
- Ses: ru TOPLU üretilir (kullanıcı 18 Ara 21:20: "üç dili üretelim" — TR, EN, RU). toplu-ses.yml lang=tr,en,ru hazır; ru, $LANGS ve texts.json'a eklenince kendiliğinden üretilir. Hikâyeler yalnız TR/EN kalır. seslendir.php $LANGS'a ru (Chirp 3 HD ru-RU) eklenecek.
- Metin kesinleşmeden çeviri yapılmaz (kuyruklar bitmeli), yoksa iki kez çeviri olur.
- Dil menüsü sırası (kullanıcı 18 Ara 21:21): Türkçe, English, Русский, 日本語, Deutsch, sonra 中文, हिन्दी, Español, العربية (Almanca 5. sıraya — kullanıcı "ok tamam" 21:22). Rusça eklenirken tüm sayfalarda menü bu sıraya tek seferde getirilir (sayfalara iki kez dokunmamak için). Yalnız görünen menü; head içindeki hreflang/title/meta'ya dokunulmaz (ru hreflang eklemek hariç).

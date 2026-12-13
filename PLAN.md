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

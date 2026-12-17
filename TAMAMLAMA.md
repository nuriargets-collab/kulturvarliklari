# Açıklama tamamlama — her çalıştırmada uygulanacak yöntem

Amaç: kulturvarliklari.com.tr'deki tüm yer açıklamalarını tek bir düzene getirmek.
Kuyruk: `tamamlama_kuyrugu.json` (kaynak dalı). Önce 200 kelimeyi aşanlar kısaltılır, sonra 50 kelimenin altındakiler, sonra 50–79 kelime olanlar genişletilir.

## 0. Hazırlık
```
cd /home/claude
[ -d kulturvarliklari/.git ] || git clone -q https://github.com/nuriargets-collab/kulturvarliklari.git kulturvarliklari
[ -d kaynak/.git ] || git clone -q -b kaynak https://github.com/nuriargets-collab/kulturvarliklari.git kaynak
cd kulturvarliklari && git pull -q --rebase && cd ../kaynak && git pull -q --rebase
```
Deploy çalışıyorsa (aşağıdaki komut `in_progress`/`queued` derse) itmeden önce bekle:
`curl -s "https://api.github.com/repos/nuriargets-collab/kulturvarliklari/actions/workflows/deploy.yml/runs?per_page=1"`

## 1. Parti
Kuyruğun başından **22 yer** al. Turlar saatte bir başlar ve üst üste binebilir; bu yüzden ÖNCE ayır:
- `tamamlama_kuyrugu.json`'da ilk 22 kaydı `kuyruk`tan çıkarıp `isleniyor` listesine (sid, tarih-saat UTC) taşı; commit ("rezerve tamNNN") ve `git push origin kaynak`. Push reddedilirse `git fetch && git reset --hard origin/kaynak` yapıp sıradaki 22 ile yeniden dene.
- `isleniyor`da 3 saatten eski kayıt varsa (yarıda kalmış tur) onları da bu turda işle.
Her yer için:
- Mevcut Türkçe metni oku: `api/texts.json[sid]['tr']`; sayfa: `yer/<slug>.html` (slug `data.json`'da).
- **Web araması ile doğrula** (WebSearch). Resmî/akademik kaynakları tercih et (kulturportali.gov.tr, belediye/valilik, üniversite, TTK, UNESCO, Wikipedia yalnız yardımcı).
  YASAK: cavac.at hiç kullanılmaz; muze.gov.tr metni ve fotoğrafı kopyalanmaz; ücret, saat, gün yazılmaz; doğrulanamayan bilgi yazılmaz.
- **Türkçe metin**: en çok 200 kelime. Hedef: kaynağı yeterli yerde 100–160 kelime; az belgelenmiş yerde 60–100 kelime yeterli. Sırf sayıya ulaşmak için dolgu yazma.
  - `kisalt` işi: 200'ün altına indir (150–190), ana bilgiler kalsın; ayrıntıyı at.
  - `duzelt` işi: kayıttaki `not` alanındaki hatayı kaynağıyla doğrulayıp metinde düzelt (uzunluk kuralı yine geçerli: 60–200). Sayfa başlığı/yer adı değiştirilmez.
  - `genislet` işi: konum, dönem ve yaptıran/kuran, yerinde görülebilen başlıca kalıntılar/öğeler, önemi, ziyaret ipucu (ücretsiz/kapalı gibi bilgiler mevcut metinde varsa koru). Mevcut metindeki doğru bilgileri koru, onlarla çelişme.
  - Akıcı, sesli okunacak düz yazı; madde işareti, parantez yığını, kaynak adı yok. Sayılar rakamla yazılabilir (ses kuralı onları okur).
- **Çeviriler** Türkçe metinden: en, de, es, ar, zh, hi, ja. Anlam aynı; İngilizce de en çok 200 kelime. Yer adları o dilde yerleşik biçimiyle.

## 2. Uygula
`g/tamNNN.py` dosyası yaz (NNN = sıradaki numara; `ls g | grep tam`):
```
U = {'SID': {'tr': '...', 'en': '...', 'de': '...', 'es': '...', 'ar': '...', 'zh': '...', 'hi': '...', 'ja': '...'}, ...}
```
Sonra: `cd /home/claude/kaynak && python3 metin_guncelle.py tamNNN`
(Araç `SEO_KORU = True` ile çalışır: meta/og/JSON-LD açıklaması ve ana sayfa kartı DEĞİŞMEZ; yalnız sayfadaki metin, KV_TEXT, texts.json, metinler.json, katalog ilk cümlesi ve ses dosyası adı güncellenir.)

Kontrol: her yer için 8 dilde `n>=3` raporu; `python3 -c` ile TR ≤200 kelime.

## 3. Kayıt ve yayın
- `tamamlama_kuyrugu.json`: işlenen sid'leri `isleniyor`dan çıkar, `tamamlanan`a ekle (sid, tarih).
- `uzatilan.json`'a `tamNNN_<tarih>` anahtarıyla sid listesi ekle.
- kaynak: `git add -A && git -c user.name=kv -c user.email=kv@local commit -qm "tamNNN" && git pull -q --rebase && git push -q origin kaynak`
- site: `api/texts.json` ve `metinler.json` tek satırdır; başka turla çakışırsa rebase'i elle çözme: `git rebase --abort; git fetch; git reset --hard origin/main`, sonra `python3 metin_guncelle.py tamNNN` komutunu yeniden çalıştırıp tekrar commit/push et.
- site: `git add -A && git -c user.name=kv -c user.email=kv@local commit -qm "Açıklama tamamlama tamNNN: <yer adları> (8 dil)" && git pull -q --rebase && timeout 300 git push -q origin HEAD:main`

## 4. Sınırlar
- Bu iş dışında HİÇBİR dosyaya dokunma (başlık, meta, URL, sitemap, CSS/JS, ses dosyaları).
- Mevcut ses dosyalarını toplu üretme; yeni ses, ilk dinlemede kendiliğinden üretilir.
- Şüpheli/çelişkili bilgi varsa o yeri atla, `kuyruk`ta sona taşı ve `not` alanına sebebini yaz.
- Sonunda kısa Türkçe özet: kaç yer, hangileri, kalan kuyruk sayısı.

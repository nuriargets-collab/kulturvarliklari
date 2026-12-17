# Zamanda yolculuk hikâyeleri (ZY) — her çalıştırmada uygulanacak yöntem

Kural (kullanıcı, 17 Ara 2026): hikâyeler yerin durumuna göre **50 ile 200 kelime** arası.
- Küçük/az belgelenmiş yer (köy camisi, küçük han, köprü, kale kalıntısı): 50–80 kelime.
- Orta önemde yer: 80–130 kelime.
- Büyük antik kent, UNESCO alanı, önemli müze kenti: 130–200 kelime.
Kuyruk: `hikaye_kuyrugu.json` (kaynak dalı). Araç: `zaman_guncelle.py`. Örnek: `g/zam001.py` (Saraçhane Köprüsü).

## 0. Hazırlık
TAMAMLAMA.md'deki 0. adımın aynısı (main → /home/claude/kulturvarliklari, kaynak → /home/claude/kaynak, git pull --rebase).

## 1. Rezervasyon
`hikaye_kuyrugu.json`'da ilk **40** kaydı `kuyruk`tan `isleniyor`a (zid, UTC tarih-saat) taşı, commit ("rezerve zamNNN") ve hemen `git push origin kaynak`. Reddedilirse `git fetch && git reset --hard origin/kaynak` ve sıradaki 40 ile yeniden dene. `isleniyor`da 3 saatten eski kayıt varsa onları da işle.

## 2. Yazım (her hikâye)
- Mevcut hikâyeyi oku (`api/texts.json[zid]['tr']` ve `['en']`) ve yerin açıklamasını (`api/texts.json[sid]['tr']`, sid = zid[1:]).
- Biçimi koru: yıl ya da dönemle başlayan ilk cümle ("Yıl 1451." / "MÖ 2. yüzyıl."), ikinci tekil şahıs bir rol ("Sen ... çocuğusun."), o güne ait canlı ama doğru sahne, "Bugün ..." ile başlayan, yerin şimdiki hâlini anlatan son cümle.
- Olgular (tarih, yaptıran, işlev, o döneme ait ayrıntı) web aramasıyla doğrulanır ve yer açıklamasıyla çelişmez. Kurgu yalnız rol ve sahnede; tarihî olgu uydurulmaz. cavac.at yok; muze.gov.tr metni kopyalanmaz; ücret/saat yok.
- Cümleler kısa ve sesli okunmaya uygun. Liste halinde ver: her cümle ayrı öğe (sayfada her cümle ayrı paragraf olur).
- İngilizce: Türkçenin aynı anlamlı çevirisi, cümle cümle.

## 3. Uygula
`g/zamNNN.py` (NNN sıradaki; `ls g | grep zam`): `U = {'ZY123': {'tr': [...], 'en': [...]}, ...}`
`cd /home/claude/kaynak && python3 zaman_guncelle.py zamNNN` → her kayıt için `tr:11 en:11` görülmeli; TR kelime sayısı 50–200.

## 4. Kayıt ve yayın
- `hikaye_kuyrugu.json`: işlenenleri `isleniyor`dan `tamamlanan`a taşı. kaynak: commit "zamNNN", `git pull --rebase`, `git push origin kaynak`.
- site: commit "Zamanda yolculuk hikâyeleri zamNNN (TR/EN, N hikâye)", `git pull --rebase`, `timeout 300 git push -q origin HEAD:main`.
  `api/texts.json` tek satırdır; rebase çakışırsa: `git rebase --abort; git fetch; git reset --hard origin/main`, `python3 zaman_guncelle.py zamNNN` yeniden, tekrar commit/push.
- Deploy sürüyorsa itmeden önce bitmesini bekle.

## 5. Sınırlar
Yalnız bu iş. Başlık/meta/JSON-LD, URL, CSS/JS, PDF'ler ve ses dosyalarına dokunma. Yeni ses ilk dinlemede kendiliğinden üretilir. Sonunda kısa Türkçe özet.

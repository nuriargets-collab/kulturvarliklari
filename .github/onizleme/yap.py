"""Yeni ana sayfa önizlemesi: index.html'deki bütün betikler ve kimlikler korunarak yeni düzen (yeni-ana-sayfa.html, noindex)."""
import re, json, html, os
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
s = open('index.html', encoding='utf-8').read()
K = json.load(open('fotokunye.json', encoding='utf-8'))
e = lambda t: html.escape(t, quote=True)

def kunye(sid):
    k = K[sid]; m = re.match(r'CC (BY(?:-SA)?) ([\d.]+)', k['l'])
    lic = f'<a href="https://creativecommons.org/licenses/{m.group(1).lower()}/{m.group(2)}/" target="_blank" rel="noopener">{e(k["l"])}</a>' if m else e(k['l'])
    return f'Fotoğraf: <a href="{e(k["p"])}" target="_blank" rel="noopener">{e(k["a"])}</a> · {lic}'

head = s[:s.index('<body')]
head = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?', '', head)
head = head.replace('<meta name="robots" content="max-image-preview:large">', '<meta name="robots" content="noindex, nofollow">')
head = re.sub(r'<title>[^<]*</title>', '<title>Önizleme · Yeni ana sayfa | Kültür Varlıkları</title>', head, count=1)
css = open('.github/onizleme/yeni.css', encoding='utf-8').read()
head = head.replace('</head>', '<style id="yeni-css">' + css + '</style>\n</head>', 1)

ilim_sel = re.search(r'<select id="ilimSel".*?</select>', s, re.S).group(0)
ilim_sel = re.sub(r' style="[^"]*"', '', ilim_sel)
trmap = open('.github/onizleme/trmap.svg', encoding='utf-8').read()
header = re.search(r'<header>.*?</header>', s, re.S).group(0)
langs = re.search(r'<details class="hlangs".*?</details>', header, re.S).group(0)
logo = re.search(r'<a class="logo".*?</a>', header, re.S).group(0)
filters_main = s[s.index('<div class="filters" id="filters">'):s.index('<div class="tbwrap">')]
rehber = re.search(r'<div class="feat guide" id="rehber">.*?</div>\s*</section>', s, re.S).group(0)
rehber = rehber[:rehber.rindex('</section>')]
tourlang = re.search(r'<select id="tourLang".*?</select>', s, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', s, re.S).group(0)
nlform = re.search(r'<form class="nlform".*?</form>', footer, re.S).group(0)
footer = footer.replace(nlform, '')
footer = re.sub(r'<div class="fcol"><b>(.*?)</b>(.*?)</div>', r'<details class="fcol" open><summary><b>\1</b></summary><div>\2</div></details>', footer)
tail = s[s.index('</footer>') + 9:]

def ikon(ad):
    I = {
     'muze': '<path d="M4 10 16 4l12 6"/><path d="M6 10v13M11 10v13M16 10v13M21 10v13M26 10v13"/><path d="M3 26h26"/>',
     'antik': '<path d="M5 8h22"/><path d="M7 8c0-2 2-3 4-3h10c2 0 4 1 4 3"/><path d="M9 8v16M14 8v16M18 8v16M23 8v16"/><path d="M5 26h22"/>',
     'kale': '<path d="M6 26V10h3V7h3v3h2V7h4v3h2V7h3v3h3v16z"/><path d="M14 26v-6a2 2 0 0 1 4 0v6"/>',
     'dini': '<path d="M16 4v3"/><path d="M8 26v-8a8 8 0 0 1 16 0v8"/><path d="M4 26V12M28 26V12"/><path d="M3 26h26"/><path d="M14 26v-4a2 2 0 0 1 4 0v4"/>',
     'doga': '<path d="M3 25 12 11l5 8 4-5 8 11z"/><path d="M22 9a3 3 0 1 0 0-.1"/>',
     'unesco': '<rect x="4" y="6" width="24" height="20" rx="1"/><path d="M8 11h16M8 21h16M11 11v10M16 11v10M21 11v10"/>',
     'tur': '<path d="M6 6h14l4 3-4 3H6z"/><path d="M12 12v14M8 26h8"/>',
     'kart': '<rect x="4" y="8" width="24" height="16" rx="2"/><path d="M4 13h24M8 19h6"/>',
     'takvim': '<rect x="5" y="7" width="22" height="19" rx="2"/><path d="M5 12h22M11 4v6M21 4v6"/>',
     'engel': '<circle cx="15" cy="5" r="2"/><path d="M15 9v8h7l3 7"/><path d="M11 12a8 8 0 1 0 9 11"/>',
     'indir': '<path d="M16 4v15M10 13l6 6 6-6"/><path d="M5 24v3h22v-3"/>',
     'ok': '<path d="M5 12h14M13 6l6 6-6 6"/>',
     'film': '<rect x="4" y="6" width="24" height="20" rx="2"/><path d="M9 6v20M23 6v20M4 11h5M4 16h5M4 21h5M23 11h5M23 16h5M23 21h5"/>',
     'mikrofon': '<rect x="12" y="4" width="8" height="14" rx="4"/><path d="M8 15a8 8 0 0 0 16 0M16 23v4"/>',
     'blog': '<path d="M7 4h13l5 5v19H7z"/><path d="M11 13h10M11 18h10M11 23h6"/>',
     'harita': '<path d="M11 5 4 8v19l7-3 10 3 7-3V5l-7 3z"/><path d="M11 5v19M21 8v19"/>',
     'konum': '<path d="M16 28s-8-8-8-14a8 8 0 0 1 16 0c0 6-8 14-8 14z"/><circle cx="16" cy="14" r="3"/>',
     'ara': '<circle cx="14" cy="14" r="8"/><path d="m20 20 7 7"/>',
     'kalp': '<path d="M16 26s-10-6-10-13a5 5 0 0 1 10-2 5 5 0 0 1 10 2c0 7-10 13-10 13z"/>',
     'bilim': '<path d="M12 4v9L6 25a2 2 0 0 0 2 3h16a2 2 0 0 0 2-3l-6-12V4"/><path d="M10 4h12M9 19h14"/>',
     'ogretmen': '<path d="M3 12 16 6l13 6-13 6z"/><path d="M9 15v6c3 3 11 3 14 0v-6"/>',
     'grup': '<circle cx="11" cy="11" r="4"/><circle cx="22" cy="12" r="3"/><path d="M4 26c0-5 3-8 7-8s7 3 7 8M18 26c0-4 2-7 5-7s5 3 5 7"/>',
     'kitap': '<path d="M16 8c-3-2-7-3-11-2v19c4-1 8 0 11 2 3-2 7-3 11-2V6c-4-1-8 0-11 2z"/><path d="M16 8v19"/>',
     'oyun': '<rect x="4" y="10" width="24" height="14" rx="7"/><path d="M10 14v6M7 17h6"/><circle cx="21" cy="15" r="1"/><circle cx="24" cy="18" r="1"/>',
     'soru': '<path d="M5 7h22v14H14l-6 5v-5H5z"/><path d="M11 13h.01M16 13h.01M21 13h.01"/>',
     'kulak': '<path d="M6 19v-3a10 10 0 0 1 20 0v3"/><rect x="4" y="18" width="5" height="8" rx="2"/><rect x="23" y="18" width="5" height="8" rx="2"/>',
    }
    return f'<svg class="ik" viewBox="0 0 32 32" aria-hidden="true">{I[ad]}</svg>'

govde = f'''<body class="yeni">
<a class="skip" href="#icerik">İçeriğe geç</a>
<div class="onz-bant" role="note">Önizleme · Yeni ana sayfa taslağı. Arama motorlarına kapalıdır; yayındaki ana sayfa değişmedi. <a href="./">Mevcut ana sayfa ▸</a></div>
<header>
  {logo}
  <button type="button" class="hsrch" data-ksrch aria-label="Ara" title="Ara">🔍</button><nav aria-label="Ana menü"><a href="#kesfet">Keşfet</a><a href="harita.html">Harita</a><a href="#tarih">Tarih</a><a href="rotalar/">Rotalar</a><a href="#akademi">Akademi</a><a href="listem.html">Listem</a><a href="#ara" class="nsrch" data-ksrch>Ara</a></nav><details class="more"><summary><span class="mtx">Daha fazla</span><span class="mham" aria-hidden="true">☰</span><span class="sr">Menü</span></summary><div class="more-in"><a class="mob" href="#kesfet">Keşfet</a><a class="mob" href="harita.html">Harita</a><a class="mob" href="#tarih">Tarih</a><a class="mob" href="rotalar/">Rotalar</a><a class="mob" href="#akademi">Akademi</a><a class="mob" href="listem.html">Listem</a><a href="uygarliklar/">Uygarlıklar</a><a href="tanitim/">Tanıtım filmleri</a><a href="arkeoloji.html">Arkeoloji ve Bilim</a><a href="eserler/">Yıldız eserler</a><a href="doga/">Doğa</a><a href="zaman-cizelgesi.html">Zaman Çizelgesi</a><a href="#rehber">Rehbere Sor</a><a href="ogretmenler.html">Öğretmenler için</a><a href="https://muze.gov.tr/MuseumPass" target="_blank" rel="noopener">MüzeKart ↗</a></div></details>{langs}
</header>
<section class="slider" id="slider" aria-hidden="true"></section>

<section class="nhero" aria-labelledby="nh1">
  <div class="nhero-in">
    <div class="nhero-txt">
      <div class="neye">Türkiye kültür atlası</div>
      <h1 id="nh1">Anadolu’nun binlerce yıllık mirası</h1>
      <form class="nsearch" id="heroSearch" role="search"><label class="sr" for="heroQ">Ara</label>{ikon('ara')}<input id="heroQ" type="search" placeholder="Şehir, eser veya uygarlık ara" autocomplete="off"><button type="submit">Ara</button></form>
      <div class="nhero-links"><a href="harita.html">{ikon('harita')}Haritada keşfet</a><button type="button" id="heroNear">{ikon('konum')}Yakınımdakiler</button></div>
      <div class="stats" id="stats"></div>
    </div>
    <figure class="nhero-img"><img src="img/hd/EFS01.jpg" alt="Efes'teki Celsus Kütüphanesi'nin iki katlı sütunlu cephesi" fetchpriority="high" decoding="async"><figcaption><span>📍 Celsus Kütüphanesi · Efes, İzmir</span><small>{kunye('EFS01')}</small></figcaption></figure>
  </div>
</section>

<nav class="ncat" aria-label="Türe göre keşfet">
  <button type="button" data-ntype="Müze">{ikon('muze')}<span>Müzeler</span></button>
  <button type="button" data-ntype="Ören Yeri">{ikon('antik')}<span>Antik Kentler</span></button>
  <button type="button" data-ntype="Kale &amp; Tarihi Yapı">{ikon('kale')}<span>Kaleler</span></button>
  <button type="button" data-ntype="Dini Yapı">{ikon('dini')}<span>Dini Yapılar</span></button>
  <a href="doga/">{ikon('doga')}<span>Doğal Miras</span></a>
  <button type="button" data-nq="UNESCO">{ikon('unesco')}<span>UNESCO</span></button>
</nav>

<section class="nsec" id="kesfet" aria-labelledby="bkh">
  <div class="nhd"><h2 id="bkh">Bugünün keşifleri</h2><a class="nmore" href="#icerik">Tümünü gör {ikon('ok')}</a></div>
  <div class="ncards" id="bugun"></div>
</section>

<main id="icerik">
  {filters_main}
</main>

<section class="nilim" aria-labelledby="ilh">
  <div class="nilim-in">
    <div class="nilim-txt">
      <h2 id="ilh">Benim İlim</h2>
      <p class="nsub">81 il ve KKTC</p>
      <p>İlini seç; ilk köylerden bugüne zaman yolculuğunu izle, kartını paylaş.</p>
      <div class="nilim-row">{ilim_sel}<a class="nbtn" href="ilim/">Haritayı aç {ikon('ok')}</a></div>
    </div>
    <div class="nilim-map">{trmap}<small>Harita: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> katkıda bulunanlar (ODbL) · Natural Earth</small></div>
  </div>
  <div class="nreg" role="group" aria-label="Bölgeler">
    <button type="button" data-nreg="Ege">Ege</button><button type="button" data-nreg="Akdeniz">Akdeniz</button><button type="button" data-nreg="Marmara">Marmara</button><button type="button" data-nreg="İç Anadolu">İç Anadolu</button><button type="button" data-nreg="Karadeniz">Karadeniz</button><button type="button" data-nreg="Doğu Anadolu">Doğu Anadolu</button><button type="button" data-nreg="Güneydoğu Anadolu">Güneydoğu Anadolu</button><button type="button" data-nreg="KKTC">KKTC</button>
  </div>
</section>

<section class="ntarih" id="tarih" aria-labelledby="tyh">
  <div class="nhd"><h2 id="tyh">Tarihte yolculuk</h2><div class="nlinks"><a href="uygarliklar/">Uygarlıklar</a><a href="zaman-cizelgesi.html">Zaman Çizelgesi</a><a href="eserler/">Yıldız Eserler</a></div></div>
  <div class="nwide">
    <a class="nbig" href="tasin-dili.html"><img loading="lazy" src="img/hd/WDV01.jpg" alt="Divriği Ulu Camii'nin oymalı taş kapısından ayrıntı"><span><em>Görsel keşif</em><b>Taşın Dili</b><i>Bir ayrıntı seç, on tarihî yapı arasında taşın izini sür.</i></span></a>
    <a class="nbig" href="suyun-izinde.html"><img loading="lazy" src="img/hd/Y1449.jpg" alt="Ormanlık bir vadide iki katlı Mağlova Su Kemeri"><span><em>Dört haftalık seri · 21 Aralık’ta başlıyor</em><b>Suyun İzinde</b><i>Her pazartesi bir su yapısı, bir fotoğraf, bir soru.</i></span></a>
  </div>
  <p class="nkun">Görseller: Divriği Ulu Camii — {kunye('WDV01')} · Mağlova Su Kemeri — {kunye('Y1449')}</p>
</section>

<section class="nsec" id="rotalar-bolum" aria-labelledby="krh">
  <div class="nhd"><h2 id="krh">Kültür rotaları</h2><details class="nmevsim"><summary>Mevsimine göre</summary><div id="buay" hidden><h3 id="buayh"></h3><div class="igrid" id="buayg"></div></div></details></div>
  <div class="ncards">
    <button type="button" class="ncard" data-nq="Hitit"><img loading="lazy" src="img/md/BGO02.jpg" alt="Hattuşa'daki Aslanlı Kapı"><b>Hitit izleri</b></button>
    <button type="button" class="ncard" data-nq="Likya"><img loading="lazy" src="img/md/PTR01.jpg" alt="Patara antik kenti kalıntıları"><b>Likya kentleri</b></button>
    <button type="button" class="ncard" data-nq="mozaik"><img loading="lazy" src="img/md/GZN01.jpg" alt="Zeugma Mozaik Müzesi'nden bir mozaik"><b>Mozaik hazineleri</b></button>
  </div>
  <div class="ntlinks"><button type="button" data-nq="tiyatro">Antik tiyatrolar</button><button type="button" data-nq="yeraltı şehri">Yeraltı şehirleri</button><button type="button" data-nq="UNESCO">UNESCO mirası</button><a href="sualti.html">Su altındaki miras</a><a href="rotalar/">Tüm rotalar</a><a href="gezilecek/">İl il gezilecek yerler</a><a href="derlemeler.html">Derlemeler</a></div>
  <p class="nkun">Görseller: Hattuşa — {kunye('BGO02')} · Patara — {kunye('PTR01')} · Zeugma — {kunye('GZN01')}</p>
</section>

<section class="nsec ngezi" id="ozellikler" aria-labelledby="grh">
  <div class="nhd"><h2 id="grh">Gezi rehberi</h2></div>
  <div class="npanels">
    {rehber}
    <div class="feat ntour"><div class="nptitle">{ikon('kulak')}<h3>Sesli tur</h3></div>
      <p>Öne çıkan yerlerin anlatımı seçtiğiniz dilde art arda okunur. Alttaki çubuktan ileri, geri alabilir ya da durdurabilirsiniz.</p>
      <div class="frow">{tourlang}<button type="button" class="btn btn-terra" id="tourStart">▶ Turu başlat</button></div>
      <div class="nwave" aria-hidden="true">{''.join(f'<i style="height:{h}px"></i>' for h in [8,14,22,12,30,18,26,10,20,28,16,9,24,14,30,12,22,8,18,26,12,20])}</div>
    </div>
  </div>
  <div class="nshort">
    <a href="turlar.html">{ikon('tur')}<span>Turlar ve Rehberler</span></a>
    <a href="https://muze.gov.tr/MuseumPass" target="_blank" rel="noopener">{ikon('kart')}<span>MüzeKart ↗</span></a>
    <a href="etkinlikler.html">{ikon('takvim')}<span>Etkinlik takvimi</span></a>
    <a href="engelsiz.html">{ikon('engel')}<span>Engelsiz erişim</span></a>
    <a href="listem.html">{ikon('indir')}<span>Listem ve çevrimdışı kayıt</span></a>
    <a href="pratik.html">{ikon('kitap')}<span>Pratik bilgiler</span></a>
  </div>
</section>

<section class="nsec nakad" id="akademi" aria-labelledby="akh">
  <div class="nhd"><h2 id="akh">Akademi</h2></div>
  <div class="nakad-in">
    <figure><img loading="lazy" src="img/hd/SGT01.jpg" alt="Göbeklitepe kazı alanında dikili taşlar ve koruma çatısı yürüyüş yolları"><figcaption>Göbeklitepe · Şanlıurfa — {kunye('SGT01')}</figcaption></figure>
    <ul class="nlist">
      <li><a href="arkeoloji.html">{ikon('bilim')}Arkeoloji ve Bilim<span>{ikon('ok')}</span></a></li>
      <li><a href="ogretmenler.html">{ikon('ogretmen')}Öğretmenler için<span>{ikon('ok')}</span></a></li>
      <li><a href="gezi-planla.html">{ikon('grup')}Okul gezisi planla<span>{ikon('ok')}</span></a></li>
      <li><a href="mufredat.html">{ikon('kitap')}Müfredata göre yer bul<span>{ikon('ok')}</span></a></li>
      <li><a href="oyun.html">{ikon('oyun')}Günün oyunu<span>{ikon('ok')}</span></a></li>
      <li><a href="haberler/">{ikon('blog')}Kazılardan haberler<span>{ikon('ok')}</span></a></li>
      <li><a href="miras.html">{ikon('kalp')}Mirası koru<span>{ikon('ok')}</span></a></li>
      <li><a href="istatistik.html">{ikon('unesco')}Müze ve ören yeri istatistikleri<span>{ikon('ok')}</span></a></li>
    </ul>
  </div>
  <div class="nmedia">
    <a href="tanitim/">{ikon('film')}Tanıtım filmleri</a>
    <a href="https://open.spotify.com/show/7FxqPERLxaEIVjCzqRnns5" target="_blank" rel="noopener">{ikon('mikrofon')}Podcast (Spotify)</a>
    <a href="https://www.youtube.com/@kulturvarliklari-tr?sub_confirmation=1" target="_blank" rel="noopener"><svg class="ik" viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#e62117" stroke="none"/><path d="M11 5.5v9l7.8-4.5z" fill="#fff" stroke="none"/></svg>YouTube</a>
    <a href="blog/">{ikon('blog')}Blog</a>
  </div>
</section>

<section class="nbulten" aria-label="Kazılardan haberler bülteni">
  <div class="nbulten-in">{nlform}</div>
</section>

{footer}{tail}'''
out = head + govde
# sayfaya özel betik (ana betiklerden sonra)
js = open('.github/onizleme/yeni.js', encoding='utf-8').read()
out = out.replace('</body>', '<script>' + js + '</script>\n</body>', 1)
open('yeni-ana-sayfa.html', 'w', encoding='utf-8').write(out)
print(len(out))

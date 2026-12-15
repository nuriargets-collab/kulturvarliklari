#!/usr/bin/env python3
"""7 dilin ana sayfasını Türkçe yeni tasarıma göre yeniden düzenler (16 Ara 2026).
ana_dil.py'nin ürettiği blokları (<!--ana--> … <!--/ana-->, <!--ana2--> … <!--/ana2-->) alır, aynı işaretlerin içinde yeni düzenle yazar.
Liste (main), altbilgi ve betikler korunur. ana_dil.py yeniden çalışırsa bu betik de yeniden çalıştırılmalıdır (ana_dil.py sonunda çağırır).
Tekrar çalıştırmak güvenlidir: <!--yeni--> işareti varsa sayfayı atlar."""
import json, re, html, os, sys
sys.path.insert(0, '/home/claude/kaynak/g')
from ana_yeni_s import Y
KOK = '/home/claude/kulturvarliklari'; os.chdir(KOK)
V = sys.argv[1] if len(sys.argv) > 1 else '20261216a'
e = lambda t: html.escape(t, quote=True)
D = {x['sid']: x for x in json.load(open('data.json'))}
K = json.load(open('fotokunye.json'))
F = ["EFS01", "SGT01", "GRM01", "PMK01", "ASP01", "Y073", "TRV01", "BGO02", "AKR01", "SML01", "Y034", "ANI01", "PRG01", "IAR01", "Y126", "MEV01", "AFR01", "Y113", "KAU02", "HAR01", "Y280", "MYR01", "Y230", "Y228"]
TRMAP = open('.github/onizleme/trmap.svg').read()
SEO_H1 = {'en': "Türkiye's museums and ancient cities", 'de': 'Museen und antike Städte der Türkei', 'es': 'Museos y ciudades antiguas de Turquía',
          'ar': 'متاحف تركيا ومدنها القديمة', 'zh': '土耳其的博物馆与古城', 'ja': 'トルコの博物館と古代都市', 'hi': 'तुर्किये के संग्रहालय और प्राचीन नगर'}
GTYPE = ['g:Müze', 'g:Ören Yeri', 'g:Kale & Tarihi Yapı', 'g:Dini Yapı', None, None]
ik_src = open('.github/onizleme/yap.py').read()
_i = ik_src.index('I = {'); IK = dict(re.findall(r"'(\w+)': '(<[^']*)'", ik_src[_i:ik_src.index('return f', _i)]))
def ikon(a): return f'<svg class="ik" viewBox="0 0 32 32" aria-hidden="true">{IK[a]}</svg>'

def kunye(sid, s):
    k = K[sid]; m = re.match(r'CC (BY(?:-SA)?) ([\d.]+)', k['l'])
    lic = f'<a href="https://creativecommons.org/licenses/{m.group(1).lower()}/{m.group(2)}/" target="_blank" rel="noopener">{e(k["l"])}</a>' if m else e(k['l'])
    return f'{e(s["photo"])}: <a href="{e(k["p"])}" target="_blank" rel="noopener">{e(k["a"])}</a> · {lic}'

def bul(t, rx): m = re.search(rx, t, re.S); return m.group(0) if m else ''
def lnk(t, suf):
    m = re.search(r'<a [^>]*href="([^"]*' + re.escape(suf) + r')"[^>]*>([^<]*)</a>', t)
    return (m.group(1), html.unescape(m.group(2))) if m else None

for L, s in Y.items():
    f = f'{L}/index.html'; t = open(f, encoding='utf-8').read()
    if '<!--yeni-->' in t: print(L, 'zaten yeni'); continue
    a1 = t.index('<!--ana-->'); a2 = t.index('<!--/ana-->') + len('<!--/ana-->')
    b1 = t.index('<!--ana2-->'); b2 = t.index('<!--/ana2-->') + len('<!--/ana2-->')
    ana, ana2 = t[a1:a2], t[b1:b2]
    slider = bul(ana, r'<section class="slider" id="slider".*?</section>')
    ilsel = re.sub(r' style="[^"]*"', '', bul(ana, r'<select id="ilimSel".*?</select>'))
    il_h = html.unescape(re.search(r'font-size:28px[^>]*>(.*?)</b>', ana).group(1))
    il_p = html.unescape(re.search(r'opacity:\.85;font-size:14\.5px">(.*?)</span>', ana).group(1))
    stats = bul(ana, r'<div class="stats">.*?</div></div>')
    if not stats.endswith('</div></div>'): raise SystemExit(L + ': stats')
    stats = stats if stats.count('<div>') == 4 else stats
    igrid = bul(ana, r'<div class="igrid">.*?</div>')
    insp = re.search(r'<span class="eyebrow">([^<]*)</span><h2 id="ilhamh">', ana).group(1)
    regs = bul(ana, r'<div class="ihd"><span class="eyebrow">[^<]*</span><h2>[^<]*</h2></div><div class="rgrid2 xreg">.*?</div>')
    buay = bul(ana, r'<div id="buay" hidden>.*?</div></div><script>.*?</script>')
    gband = bul(ana, r'<a class="gband".*?</a>')
    tband = bul(ana2, r'<div class="tbwrap">.*?</div>')
    tourfeat = bul(ana2, r'<div class="feat"><div class="ftag">.*?</button></div></div>')
    rehber = bul(ana2, r'<div class="feat guide" id="rehber">.*?<div class="gnote">.*?</div></div>')
    for ad, v in [('slider', slider), ('ilsel', ilsel), ('igrid', igrid), ('regs', regs), ('buay', buay), ('gband', gband), ('tband', tband), ('tour', tourfeat), ('rehber', rehber)]:
        if not v: raise SystemExit(f'{L}: {ad} bulunamadı')
    tour_h = re.search(r'<div class="ftag">([^<]*)</div>', tourfeat).group(1)
    tour_p = re.search(r'<p>(.*?)</p>', tourfeat).group(1)
    tour_btn = re.search(r'<button[^>]*id="tourStart">.*?</button>', tourfeat).group(0)
    rtl = L == 'ar'
    X = lambda suf: lnk(t, suf)
    teach, uyg, zam, ese = X('teachers.html'), X('uygarliklar/'), X('zaman-cizelgesi.html'), X('eserler/')
    etk, pra, mir, ist = X('etkinlikler.html'), X('pratik.html'), X('miras.html'), X('istatistik.html')
    eng, lis, tur, mk = X('engelsiz.html'), X('listem.html'), X('turlar.html'), X('MuseumPass')
    gez = X('gezilecek/')
    near = re.search(r'<a class="act" href="(harita\.html\?yakin=1)">([^<]*)</a>', t)
    near_lbl = re.sub(r'^📍\s*', '', near.group(2)) if near else ''
    ph = re.search(r'id="xq" type="search" placeholder="([^"]*)"', t).group(1)
    today_data = [[D[x]['n'].get(L) or D[x]['name'], (D[x].get('c') or {}).get(L) or D[x]['city'], D[x]['slug'], x] for x in F if x in D]
    ok = ikon('ok')
    def kat(i):
        lbl = e(s['cats'][i]); ic = ['muze', 'antik', 'kale', 'dini', 'doga', 'unesco'][i]
        if i == 4: return f'<a href="doga/">{ikon(ic)}<span>{lbl}</span></a>'
        if i == 5: return f'<button type="button" data-xq="unesco">{ikon(ic)}<span>{lbl}</span></button>'
        return f'<button type="button" data-xtype="{e(GTYPE[i])}">{ikon(ic)}<span>{lbl}</span></button>'
    ust = f'''<!--ana--><!--yeni-->
<section class="nhero" aria-labelledby="nh1"><div class="nhero-in">
  <div class="nhero-txt">
    <div class="neye">{e(s['eye'])}</div>
    <h1 id="nh1"><span class="sr">{e(SEO_H1[L])}: </span>{e(s['h'])}</h1>
    <form class="nsearch" id="heroSearch" role="search"><label class="sr" for="heroQ">{e(s['btn'])}</label>{ikon('ara')}<input id="heroQ" type="search" placeholder="{e(ph)}" autocomplete="off"><button type="submit">{e(s['btn'])}</button></form>
    <div class="nhero-links"><a href="harita.html">{ikon('harita')}{e(s['map'])}</a>{f'<a href="harita.html?yakin=1">{ikon("konum")}{e(near_lbl)}</a>' if near else ''}</div>
    {stats}
  </div>
  <div class="nhero-sl">{slider}</div>
</div></section>
<nav class="ncat" aria-label="{e(s['today'])}">{''.join(kat(i) for i in range(6))}</nav>
<section class="nsec" id="bugunb" aria-labelledby="bkh"><div class="nhd"><h2 id="bkh">{e(s['today'])}</h2><a class="nmore" href="#kesfet">{e(s['all'])} {ok}</a></div>
  <div class="ncards" id="bugun"></div><div class="ilham ngb">{gband}</div></section>
<script>window.KV_BUGUN={json.dumps(today_data, ensure_ascii=False).replace("</", "<\\/")};</script>
<!--/ana-->'''
    sh = lambda p: f'<a href="{e(p[0])}">' if p else ''
    kisa = ''.join(x for x in [
        f'<a href="{e(tur[0])}">{ikon("tur")}<span>{e(tur[1])}</span></a>' if tur else '',
        f'<a href="{e(mk[0])}" target="_blank" rel="noopener">{ikon("kart")}<span>{e(mk[1])}</span></a>' if mk else '',
        f'<a href="{e(etk[0])}">{ikon("takvim")}<span>{e(etk[1])}</span></a>' if etk else '',
        f'<a href="{e(eng[0])}">{ikon("engel")}<span>{e(eng[1])}</span></a>' if eng else '',
        f'<a href="{e(lis[0]) if lis else "listem.html"}">{ikon("indir")}<span>{e(s["mylist"])}</span></a>',
        f'<a href="acil.html" class="n112k">{ikon("tel")}<span>{e(s["emer"])}</span></a>',
        f'<a href="{e(pra[0])}">{ikon("kitap")}<span>{e(pra[1])}</span></a>' if pra else ''])
    akad = ''.join(f'<li><a href="{e(h)}">{ikon(ic)}{e(lb)}<span>{ok}</span></a></li>' for h, ic, lb in [
        (f'arkeoloji.html', 'bilim', s['ark']), (teach[0] if teach else '', 'ogretmen', teach[1] if teach else ''),
        ('oyun.html', 'oyun', s['game']), ('../haberler/', 'blog', s['news']),
        (mir[0] if mir else '', 'kalp', mir[1] if mir else ''), (ist[0] if ist else '', 'unesco', ist[1] if ist else '')] if h and lb)
    alt2 = f'''<!--ana2--><!--yeni2-->
</main>
<section class="nilim" aria-labelledby="ilh"><div class="nilim-in">
  <div class="nilim-txt"><h2 id="ilh">{e(s['il_h'])}</h2><p class="nsub">{e(s['il_sub'])}</p><p class="nlead">{e(il_h)}</p><p>{e(il_p)}</p>
    <div class="nilim-row">{ilsel}<a class="nbtn" href="ilim/">{e(s['il_btn'])} {ok}</a></div></div>
  <div class="nilim-map">{TRMAP.replace('aria-label="KKTC"', f'aria-label="{e(s["kktc"])}"').replace('<title>KKTC</title>', f'<title>{e(s["kktc"])}</title>').replace('aria-label="Türkiye ve KKTC il haritası"', f'aria-label="{e(s["il_sub"])}"')}<small>{s['mapc'].replace('OpenStreetMap', '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>')}</small></div>
</div><div class="ilham nbolge">{regs}</div></section>
<section class="ntarih" id="tarih" aria-labelledby="tyh"><div class="nhd"><h2 id="tyh">{e(s['hist'])}</h2><div class="nlinks">{''.join(f'<a href="{e(p[0])}">{e(p[1])}</a>' for p in (uyg, zam, ese) if p)}</div></div>
  <div class="nwide">
    <a class="nbig" href="../tasin-dili.html" hreflang="tr"><img loading="lazy" src="../img/hd/WDV01.jpg" alt=""><span><em>{e(s['tas_e'])}</em><b>Taşın Dili</b><i>{e(s['tas_p'])}</i></span></a>
    <a class="nbig" href="../suyun-izinde.html" hreflang="tr"><img loading="lazy" src="../img/hd/Y1449.jpg" alt=""><span><em>{e(s['su_e'])}</em><b>Suyun İzinde</b><i>{e(s['su_p'])}</i></span></a>
  </div><p class="nkun">{kunye('WDV01', s)} · {kunye('Y1449', s)}</p></section>
<section class="nsec" id="rotalar-bolum" aria-labelledby="krh"><div class="nhd"><h2 id="krh">{e(s['routes'])}</h2><a class="nmore" href="#buay">{e(s['season'])} {ok}</a></div>
  <div class="ilham ntema"><span class="eyebrow">{insp}</span>{igrid}</div>
  <div class="ilham nbuay">{buay}</div>
  <div class="ntlinks">{''.join(f'<a href="{e(p[0])}">{e(p[1])}</a>' for p in (X('sualti.html'), gez, X('derlemeler.html')) if p)}<a href="rotalar/">{e(s['routes'])}</a></div></section>
<section class="nsec ngezi" id="ozellikler" aria-labelledby="grh"><div class="nhd"><h2 id="grh">{e(s['guide'])}</h2></div>
  <div class="npanels">{rehber}
    <div class="feat ntour"><div class="nptitle">{ikon('kulak')}<h3>{tour_h}</h3></div><p>{tour_p}</p><div class="frow">{tour_btn}</div>
      <div class="nwave" aria-hidden="true">{''.join(f'<i style="height:{h}px"></i>' for h in [8,14,22,12,30,18,26,10,20,28,16,9,24,14,30,12,22,8,18,26,12,20])}</div></div></div>
  {tband}<div class="nshort">{kisa}</div></section>
<section class="nsec nakad" id="akademi" aria-labelledby="akh"><div class="nhd"><h2 id="akh">{e(s['acad'])}</h2></div>
  <div class="nakad-in"><figure><img loading="lazy" src="../img/hd/SGT01.jpg" alt=""><figcaption>Göbeklitepe · {kunye('SGT01', s)}</figcaption></figure><ul class="nlist">{akad}</ul></div>
  <div class="nmedia"><a href="tanitim/">{ikon('film')}{e(s['films'])}</a><a href="https://open.spotify.com/show/7FxqPERLxaEIVjCzqRnns5" target="_blank" rel="noopener">{ikon('mikrofon')}{e(s['podcast'])}</a><a href="https://www.youtube.com/@kulturvarliklari-tr?sub_confirmation=1" target="_blank" rel="noopener"><svg class="ik" viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#e62117" stroke="none"/><path d="M11 5.5v9l7.8-4.5z" fill="#fff" stroke="none"/></svg>YouTube</a><a href="../blog/">{ikon('blog')}{e(s['blog'])}</a></div></section>
<main class="nsonu" hidden></main><!--/ana2-->'''
    # gizli SEO başlığını kaldır (yeni h1 içinde korunuyor)
    t2 = t[:a1] + ust + t[a2:b1] + alt2 + t[b2:]
    t2 = re.sub(r'<h1 style="position:absolute[^>]*>.*?</h1>\n?(?=<!--hero-gizli-->)', '', t2, count=1)
    # liste kapanışı: ana2 içinde </main> açtık; asıl </main> artık boş <main hidden> kapatır
    # gövde sınıfı, stil ve betik
    t2 = re.sub(r'<body class="([^"]*)">', lambda m: f'<body class="{m.group(1)}{"" if "yeni" in m.group(1).split() else " yeni"}">', t2, count=1)
    if 'ana-yeni.css' not in t2:
        t2 = t2.replace('</head>', f'<link rel="stylesheet" href="../ana-yeni.css?v={V}">\n</head>', 1)
    else:
        t2 = re.sub(r'ana-yeni\.css\?v=[\w.]+', f'ana-yeni.css?v={V}', t2)
    if 'ana-yeni.js' not in t2:
        t2 = t2.replace('</body>', f'<script src="../ana-yeni.js?v={V}" defer></script>\n</body>', 1)
    else:
        t2 = re.sub(r'ana-yeni\.js\?v=[\w.]+', f'ana-yeni.js?v={V}', t2)
    # üst çubuğa 112
    if 'class="n112"' not in t2:
        t2 = re.sub(r'(<header class="top"><a class="logo".*?</a>)', lambda m: m.group(1) + '<a class="n112" href="acil.html"><span aria-hidden="true">🚑</span> 112</a>', t2, count=1, flags=re.S)
    # altbilgi sütunları akordeon
    t2 = re.sub(r'<div class="fcol"><b>(.*?)</b>(.*?)</div>', r'<details class="fcol" open><summary><b>\1</b></summary><div>\2</div></details>', t2)
    open(f, 'w', encoding='utf-8').write(t2); print(L, len(t2))

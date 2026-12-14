"""Öğretmen 'Zamanda yolculuk' etkinlik kâğıdı (TR + EN PDF) üreticisi.

İçerik iki yoldan gelir:
  - pdf_oku(): mevcut bir kâğıttan (yeniden üretim / onarım için)
  - g/ws*.py içindeki elle yazılmış kayıtlar (yeni yerler için)
Çizimler ve tablo, yerin kendi sayfasındaki zaman kutusundan alınır.
Çıktı: Chrome (headless) ile A4 PDF.
"""
import base64, html, io, json, os, re, subprocess, tempfile
import qrcode
import qrcode.image.svg

SITE = 'https://kulturvarliklari.com.tr'
CHROME = '/usr/bin/google-chrome'

M = {
 'tr': dict(ust='KÜLTÜR VARLIKLARI · ÖĞRETMEN ETKİNLİK KÂĞIDI', bas='Zamanda yolculuk', qr='Sesli rehberi dinle',
            ad='Ad Soyad:', sinif='Sınıf:', tarih='Tarih:', s_ciz='Çizimi incele', s_sira='Zaman sırasına koy',
            s_sira2="(kutulara 1'den başlayarak numara yaz)", s_tab='Tabloyu tamamla', t_o='O zaman', t_b='Bugün buna ne karşılık gelir? Sen yaz',
            s_dus='Düşün ve yaz', gercek='gerçek coğrafya', kaynak='Kaynak ve sesli anlatım',
            serbest='Bu kâğıt sınıf içinde ücretsiz çoğaltılabilir.', cevap='CEVAP ANAHTARI', yer='yer/'),
 'en': dict(ust='KÜLTÜR VARLIKLARI · CLASSROOM ACTIVITY SHEET', bas='Journey through time', qr='Listen to the audio guide',
            ad='Name:', sinif='Class:', tarih='Date:', s_ciz='Study the map', s_sira='Put in order',
            s_sira2='(number the boxes starting from 1)', s_tab='Complete the table', t_o='Then', t_b='What is it like today? Write your own',
            s_dus='Think and write', gercek='real geography', kaynak='Source and audio guide',
            serbest='This sheet may be copied freely for classroom use.', cevap='ANSWER KEY', yer='en/yer/'),
}

CSS = """
@page{size:A4;margin:11mm 13mm 10mm}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,sans-serif;color:#2a231d;font-size:9.6pt;line-height:1.35}
.ust{color:#b5532f;font-weight:800;font-size:7.4pt;letter-spacing:.09em}
h1{font-family:'DejaVu Serif',Georgia,serif;font-weight:700;font-size:16pt;line-height:1.2;margin:2pt 0 3pt;color:#16120f}
.bas{display:flex;justify-content:space-between;gap:10pt;border-bottom:1.6pt solid #b5532f;padding-bottom:4pt}
.bas .sol{flex:1}
.kucuk{font-size:7.6pt;color:#4a3f35;margin:1pt 0}
.qr{width:78pt;text-align:center;font-size:6.4pt;color:#4a3f35}
.qr svg{width:58pt;height:58pt;display:block;margin:0 auto 2pt}
.kimlik{display:flex;gap:12pt;margin:10pt 0 6pt}
.kimlik div{flex:1;border-bottom:.6pt solid #2a231d;font-size:8.2pt;padding-bottom:2pt}
h2{font-size:9.6pt;color:#8a3a1e;margin:9pt 0 4pt;font-weight:700;display:flex;align-items:center;gap:5pt}
h2 i{font-style:normal;background:#b5532f;color:#fff;border-radius:50%;width:12pt;height:12pt;display:inline-flex;align-items:center;justify-content:center;font-size:7.4pt}
h2 small{font-weight:400;color:#2a231d;font-size:7.6pt}
.ciz{display:flex;gap:9pt}
.ciz svg{flex:1;width:100%;height:auto}
.alt{font-size:7.4pt;color:#4a3f35;text-align:center;margin-top:3pt}
.ev{display:flex;align-items:center;gap:9pt;border-bottom:.6pt dashed #a99a86;padding:3.6pt 0;font-size:9pt}
.ev b{width:12pt;height:12pt;border:.8pt solid #2a231d;display:inline-block;flex:none}
table{width:100%;border-collapse:collapse;font-size:8.8pt}
th,td{border:.6pt solid #cfc3b0;padding:4pt 5pt;text-align:left;height:18pt}
th{background:#f3ece0;font-weight:700;font-size:7.8pt}
th:first-child,td:first-child{width:48%}
.soru{margin:7pt 0 2pt;font-size:9pt}
.cizgi{border-bottom:.6pt solid #a99a86;height:13pt}
.ayak{margin-top:9pt;border-top:.6pt solid #a99a86;padding-top:3pt;font-size:6.6pt;color:#6b5f52}
.yeni{break-before:page}
.c h3{font-size:9.4pt;color:#8a3a1e;margin:11pt 0 5pt}
.c p{margin:0;font-size:8.8pt;line-height:1.5}
"""


def _q(s):
    return html.escape(s, quote=False)


def qr_svg(url):
    im = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); im.save(b)
    s = b.getvalue().decode()
    return s[s.find('<svg'):]


# ---------------------------------------------------------------- mevcut PDF'ten okuma
def pdf_oku(yol):
    ham = subprocess.run(['pdftotext', yol, '-'], capture_output=True, text=True).stdout
    bilgi = subprocess.run(['pdfinfo', yol], capture_output=True, text=True).stdout
    baslik = re.search(r'^Title:\s*(.*)$', bilgi, re.M).group(1).strip()
    ad = re.split(r' – (Zamanda yolculuk|Journey through time)$', baslik)[0]
    s1, s2 = ham.split('\f')[0], '\f'.join(ham.split('\f')[1:])
    L1 = [l.strip() for l in s1.split('\n')]
    r = {'ad': ad}
    i = next(k for k, l in enumerate(L1) if l.startswith(('Düzey:', 'Level:')))
    r['duzey'] = L1[i]
    mf = []
    for l in L1[i + 1:]:
        if l.startswith(('Ad Soyad:', 'Name:')):
            break
        if not l or l in ('Sesli rehberi dinle', 'Listen to the audio', 'guide', 'Listen to the audio guide'):
            continue
        if ' · ' in l or not mf:
            mf.append(l)
        else:
            mf[-1] += ' ' + l
    r['mufredat'] = mf
    a = next(k for k, l in enumerate(L1) if re.match(r'^\d (Zaman sırasına koy|Put in order)', l))
    b = next(k for k, l in enumerate(L1) if re.match(r'^\d (Tabloyu tamamla|Complete the table)', l))
    r['olaylar'] = [l for l in L1[a + 1:b] if l]
    t = '\n'.join(L1)
    m = re.search(r'\n(a\) .*?)\n(b\) .*?)\n(Kaynak ve sesli|Source and audio)', t, re.S)
    mk = re.search(r'— (?:gerçek coğrafya|real geography): (.*)', t)
    if mk:
        r['konum'] = mk.group(1).strip()
    r['sorular'] = [re.sub(r'\s+', ' ', m.group(1))[3:], re.sub(r'\s+', ' ', m.group(2))[3:]]
    # cevap sayfası: boş satırla ayrılmış bloklar; ilk satır başlık
    bloklar = [x.strip() for x in re.split(r'\n\s*\n', s2) if x.strip()]
    r['cevap_bas'] = bloklar[0]
    r['cevap'] = []
    for bl in bloklar[1:]:
        sat = bl.split('\n')
        r['cevap'].append([sat[0].strip(), re.sub(r'\s+', ' ', ' '.join(sat[1:])).strip()])
    sira = [x.strip() for x in r['cevap'][0][1].split(' → ')]
    if sorted(sira) != sorted(r['olaylar']):
        raise ValueError(f'{yol}: zaman sırası eşleşmedi')
    return r


# ---------------------------------------------------------------- sayfadan çizim ve tablo
def sayfa_zaman(kok, L, slug):
    s = open(os.path.join(kok, M[L]['yer'] + slug + '.html'), encoding='utf-8').read()
    i = s.find('id="zaman"')
    if i < 0:
        return None
    z = s[i:s.find('</section>', i)]
    svgs = re.findall(r'<svg.*?</svg>', z, re.S)
    satir = re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', z)
    yerel = re.search(r'<span class="pc-b">', s)  # kullanılmıyor
    return {'svg': svgs, 'tablo': [html.unescape(re.sub('<[^>]+>', '', a)).replace('\xad', '') for a, _ in satir]}


def konum_metni(kok, L, slug):
    """'Osmangazi, Bursa' gibi gerçek konum (sayfanın künye kutusundan)."""
    s = open(os.path.join(kok, M[L]['yer'] + slug + '.html'), encoding='utf-8').read()
    m = re.search(r'<div class="facts">(.*?)</div>', s, re.S)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', m.group(1)))).replace('\xad', '')
    m2 = re.search(r'(?:Konum|Location)\s+(.*?)\s+(?:Bölge|Region)\b', t)
    return m2.group(1).strip() if m2 else ''


# ---------------------------------------------------------------- HTML ve PDF
def html_kagit(r, L, slug, z, konum):
    T = M[L]
    url = f"{SITE}/{T['yer']}{slug}.html#zaman"
    bas = f"{r['ad']} – {T['bas']}"
    n = 0
    def h(baslik, ek=''):
        nonlocal n; n += 1
        return f"<h2><i>{n}</i>{_q(baslik)} {('<small>' + _q(ek) + '</small>') if ek else ''}</h2>"
    p = [f"<!DOCTYPE html><html lang='{L}'><head><meta charset='utf-8'><title>{_q(bas)}</title><style>{CSS}</style></head><body>"]
    p.append(f"<div class='bas'><div class='sol'><div class='ust'>{T['ust']}</div><h1>{_q(bas)}</h1>"
             f"<div class='kucuk'>{_q(r['duzey'])}</div>" + ''.join(f"<div class='kucuk'>{_q(x)}</div>" for x in r['mufredat']) +
             f"</div><div class='qr'>{qr_svg(url)}{T['qr']}</div></div>")
    p.append(f"<div class='kimlik'><div>{T['ad']}</div><div>{T['sinif']}</div><div>{T['tarih']}</div></div>")
    if z and len(z['svg']) == 3:
        p.append(h(T['s_ciz']))
        p.append("<div class='ciz'>" + ''.join(z['svg']) + "</div>")
        p.append(f"<div class='alt'>{_q(r['ad'])} — {T['gercek']}: {_q(konum)}</div>")
    p.append(h(T['s_sira'], T['s_sira2']))
    p += [f"<div class='ev'><b></b>{_q(e)}</div>" for e in r['olaylar']]
    p.append(h(T['s_tab']))
    tab = (z or {}).get('tablo') or r.get('tablo') or []
    p.append(f"<table><tr><th>{T['t_o']} ({_q(r['ad'])})</th><th>{T['t_b']}</th></tr>" +
             ''.join(f"<tr><td>{_q(x)}</td><td></td></tr>" for x in tab) + "</table>")
    p.append(h(T['s_dus']))
    for k, s in zip('ab', r['sorular']):
        p.append(f"<div class='soru'>{k}) {_q(s)}</div><div class='cizgi'></div><div class='cizgi'></div>")
    p.append(f"<div class='ayak'>{T['kaynak']}: {url} · {T['serbest']}</div>")
    p.append(f"<div class='yeni c'><div class='ust'>{_q(r['cevap_bas'])}</div>")
    for hb, metin in r['cevap']:
        p.append(f"<h3>{_q(hb)}</h3><p>{_q(metin)}</p>")
    p.append("</div></body></html>")
    return ''.join(p)


def pdf_yap(htm, cikti):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 'k.html')
        open(f, 'w', encoding='utf-8').write(htm)
        subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={cikti}', 'file://' + f], capture_output=True, timeout=120)
    if not os.path.exists(cikti):
        raise RuntimeError('PDF üretilemedi: ' + cikti)


def uret(kok, slug, L, r, cikti=None):
    z = sayfa_zaman(kok, L, slug)
    konum = r.get('konum') or konum_metni(kok, L, slug)
    cikti = cikti or os.path.join(kok, 'ogretmen', f"{slug}-zaman{'-en' if L == 'en' else ''}.pdf")
    pdf_yap(html_kagit(r, L, slug, z, konum), cikti)
    return cikti


def yeni_kayit(ad, L, duzey, mufredat, olaylar_sirali, karisik, sorular, tablo_cevap, dusun, kucuk=None, lise=None):
    """Elle yazılan içerikten kayıt: olaylar doğru sırada verilir, kâğıtta 'karisik' dizinine göre gösterilir."""
    T = M[L]
    tr = L == 'tr'
    c = [['Zaman sırası' if tr else 'Order', ' → '.join(olaylar_sirali)],
         ['Tabloyu tamamla (örnek yanıtlar)' if tr else 'Complete the table (sample answers)', tablo_cevap],
         ['Düşün ve yaz' if tr else 'Think and write', dusun]]
    if kucuk:
        c.append(['Sınıfınıza göre uyarlayın · Küçükler (3–5. sınıf)', kucuk])
    if lise:
        c.append(['Sınıfınıza göre uyarlayın · Büyükler (lise)', lise])
    c.append(['Değerlendirme önerisi', 'Açık uçlu sorularda doğru-yanlış yerine metindeki bilgiyi kullanma, karşılaştırma yapma ve gerekçe gösterme becerisine bakın.']
             if tr else ['Assessment tip', 'For open questions, look for use of information from the text, comparison and reasoning rather than a single right answer.'])
    return {'ad': ad, 'duzey': duzey, 'mufredat': mufredat, 'olaylar': [olaylar_sirali[i] for i in karisik],
            'sorular': sorular, 'cevap_bas': f"{T['cevap']} · {ad.upper() if not tr else ad.replace('i', 'İ').upper()} – {T['bas'].upper() if not tr else 'ZAMANDA YOLCULUK'}",
            'cevap': c}

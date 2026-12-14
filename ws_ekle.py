"""Yeni 'Zamanda yolculuk' kâğıtlarını üretir ve siteye bağlar.
Kullanım: python3 ws_ekle.py ws76   (g/ws76.py içindeki K sözlüğü)
Güncellenen yerler: ogretmen/*.pdf, yer sayfası (TR, EN), ogretmen/kagitlar.json, ogretmenler.html,
en/teachers.html, gezi-planla.html, mufredat.html, toplam kâğıt sayısı.
"""
import html, importlib, json, os, re, sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/g')
import ws_zaman as w

KOK = '/home/claude/kulturvarliklari'
DUZEY = {'tr': 'Düzey: 6–9. sınıf · Süre: 1 ders saati', 'en': 'Level: Ages 11–15 · Time: 1 lesson'}
MUF = {'tr': ['Sosyal Bilgiler 5. sınıf · SB.5.3.3 Mezopotamya ve Anadolu medeniyetlerinin ortak mirasa katkılarını karşılaştırabilme',
              'Tarih 9. sınıf · Eski Çağ Medeniyetleri ünitesi'],
       'en': ['Cultural heritage of Türkiye · English A2–B1+']}
TRK = str.maketrans({'ç': 'c~', 'ğ': 'g~', 'ı': 'h~', 'i': 'i', 'ö': 'o~', 'ş': 's~', 'ü': 'u~', 'Ç': 'c~', 'Ğ': 'g~', 'İ': 'i', 'Ö': 'o~', 'Ş': 's~', 'Ü': 'u~', 'I': 'h~'})


def anahtar(t):
    return t.translate(TRK).lower()


def oku(p):
    return open(os.path.join(KOK, p), encoding='utf-8').read()


def yaz(p, s):
    open(os.path.join(KOK, p), 'w', encoding='utf-8').write(s)


def bolum_adi(slug):
    """Sayfa eyebrow'undan 'Tür · Alt tür' ve konumdaki ilçe."""
    s = oku(f'yer/{slug}.html').replace('\xad', '')
    eb = html.unescape(re.search(r'<div class="eyebrow">(.*?)</div>', s).group(1))
    parca = [x.strip() for x in eb.split('·')]
    tur = ' · '.join(parca[:2])
    m = re.search(r'<div class="facts">(.*?)</div>', s, re.S)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', m.group(1))))
    konum = re.search(r'Konum\s+(.*?)\s+Bölge\b', t).group(1)
    ilce = re.split(r'[,(]', konum)[0].strip()
    mfd = re.findall(r'mufredat\.html#([\w-]+)', s)
    return tur, ilce, mfd


def main(modul):
    K = importlib.import_module(modul).K
    data = {x['sid']: x for x in json.load(open(os.path.join(KOK, 'data.json')))}
    kag = json.load(open(os.path.join(KOK, 'ogretmen/kagitlar.json')))
    ogr = oku('ogretmenler.html'); ent = oku('en/teachers.html'); gp = oku('gezi-planla.html'); muf = oku('mufredat.html')
    tr_kalip = re.search(r'<a class="btn" href="\.\./ogretmen/abdal-koprusu-zaman\.pdf" download>(.*?)</a><a class="act" href="\.\./ogretmen/abdal-koprusu-zaman-en\.pdf" download>(.*?)</a>', oku('yer/abdal-koprusu.html'))
    act_kalip = re.search(r'alalah-zaman\.pdf" download>(.*?)</a>', oku('yer/accana-hoyuk-alalah.html')).group(1)
    eklenen = 0
    for sid, (tr, en) in K.items():
        x = data[sid]; slug = x['slug']; ad = x['name']; ad_en = x['n']['en']
        for L, c, a in (('tr', tr, ad), ('en', en, ad_en)):
            r = w.yeni_kayit(a, L, DUZEY[L], MUF[L], c[0], c[1], c[2], c[3], c[4], *(c[5:7] if L == 'tr' else ()))
            w.uret(KOK, slug, L, r)
            eklenen += 1
        # yer sayfaları
        p = f'yer/{slug}.html'; s = oku(p)
        if f'{slug}-zaman.pdf' not in s:
            i = s.find('<p class="actions" style="flex-wrap:wrap">', s.find('id="odev"') - 3000)
            j = s.find('<button type="button" class="act" data-sun>', i)
            if s[i:j].endswith('flex-wrap:wrap">'):
                ek = (f'<a class="btn" href="../ogretmen/{slug}-zaman.pdf" download>{tr_kalip.group(1)}</a>'
                      f'<a class="act" href="../ogretmen/{slug}-zaman-en.pdf" download>{tr_kalip.group(2)}</a>')
            else:
                ek = (f'<a class="act" href="../ogretmen/{slug}-zaman.pdf" download>{act_kalip}</a>'
                      f'<a class="act" href="../ogretmen/{slug}-zaman-en.pdf" download>{tr_kalip.group(2)}</a>')
            s = s[:j] + ek + s[j:]
            yaz(p, s)
        p = f'en/yer/{slug}.html'; s = oku(p)
        if f'{slug}-zaman-en.pdf' not in s:
            i = s.find('<p class="actions" style="flex-wrap:wrap">', s.find('id="odev"') - 3000) + len('<p class="actions" style="flex-wrap:wrap">')
            j = s.find('<button type="button" class="act" data-sun>', i)
            orta = s[i:j].replace('<a class="btn"', '<a class="act"')
            s = s[:i] + f'<a class="btn" href="../../ogretmen/{slug}-zaman-en.pdf" download>📄 {html.escape(ad_en, quote=False)} – Journey through time</a>' + orta + s[j:]
            yaz(p, s)
        tur, ilce, mfd = bolum_adi(slug)
        # kagitlar.json
        if not any(k['p'] == f'{slug}-zaman' for k in kag):
            son = max(i for i, k in enumerate(kag) if k['k'] == 'zaman')
            kag.insert(son + 1, {'t': ad, 'k': 'zaman', 'p': f'{slug}-zaman', 'u': f'yer/{slug}.html#zaman', 'c': x['city'],
                                 'l': ['orta', 'lise'], 'e': f'{slug}-zaman-en', 's': '', 'q': f"{ad} {x['city']} {x['region']} {tur} {ilce}"})
        # ogretmenler.html kartı
        if f'ogretmen/{slug}-zaman.pdf' not in ogr:
            grup = {'Ören Yeri': 'oren-yeri-' + {'Marmara': 'marmara', 'Ege': 'ege', 'Akdeniz': 'akdeniz', 'İç Anadolu': 'ic-anadolu', 'Karadeniz': 'karadeniz',
                                                  'Doğu Anadolu': 'dogu-anadolu', 'Güneydoğu Anadolu': 'guneydogu-anadolu', 'KKTC': 'kktc'}[x['region']],
                    'Kale & Tarihi Yapı': 'kale-tarihi-yapi', 'Dini Yapı': 'dini-yapi', 'Müze': 'muze', 'Doğal Alan': 'dogal-alan'}.get(x['type'], 'diger')
            q = html.escape(f"{ad} 6–9. sınıf zaman {x['type']} {ad} {x['city']} {x['region']} {tur} {ilce}")
            kart = (f'<article class="ocard" data-oq="{q}"><h3><a href="yer/{slug}.html#zaman">{html.escape(ad, quote=False)}</a></h3><div class="olv">6–9. sınıf</div>'
                    f'<div class="oact"><a class="btn" href="ogretmen/{slug}-zaman.pdf" download>📄 PDF</a><a href="yer/{slug}.html#zaman">Zamanda yolculuk ▸</a></div>'
                    f'<div class="olev">Diğer düzey: <a href="ogretmen/{slug}-zaman-en.pdf" download>English</a> · Uyarlama önerileri cevap sayfasında</div></article>')
            i = ogr.find(f'<details class="ogrp" id="z-{grup}">')
            assert i > 0, grup
            j = ogr.find('</div></details>', i)
            ogr = ogr[:j] + kart + ogr[j:]
        # en/teachers.html
        if f'ogretmen/{slug}-zaman-en.pdf' not in ent:
            i = ent.find('Journey through time</h2>'); j = ent.find('</ul>', i)
            li = f'<li><a href="../ogretmen/{slug}-zaman-en.pdf" download>📄 {html.escape(ad_en, quote=False)} – Journey through time</a> · <a href="yer/{slug}.html">{html.escape(ad_en, quote=False)}</a></li>'
            ogeler = [(m.start() + i, m.group(1)) for m in re.finditer(r'<li><a href="\.\./ogretmen/[^"]*" download>📄 (.*?) – Journey through time</a>', ent[i:j])]
            yer = next((pos for pos, t in ogeler if anahtar(html.unescape(t)) > anahtar(ad_en)), j)
            ent = ent[:yer] + li + ent[yer:]
        # gezi-planla.html
        m = re.search(r'\{"s":"' + re.escape(slug) + r'",.*?"ks":\[', gp)
        if m and f'"{slug}-zaman"' not in gp:
            gp = gp[:m.end()] + json.dumps([[f'{slug}-zaman', f'{ad} – Zamanda yolculuk', '6–9. sınıf'],
                                            [f'{slug}-zaman-en', f'{ad_en} – Journey through time', 'Ages 11–15']], ensure_ascii=False)[1:-1] + ',' + gp[m.end():]
        # mufredat.html
        m = re.search(r'\["' + re.escape(slug) + r'","[^"]*","[^"]*","[^"]*",\[', muf)
        if m:
            if f'"{slug}-zaman"' not in muf:
                muf = muf[:m.end()] + f'"{slug}-zaman",' + muf[m.end():]
        elif mfd:
            yeni = json.dumps([slug, ad, x['city'], x['sub'], [f'{slug}-zaman'], mfd], ensure_ascii=False, separators=(',', ':'))
            i = muf.find('D=[[') + 3
            muf = muf[:i] + yeni + ',' + muf[i:]
        print(sid, slug, 'tamam')
    # sayılar
    def artir(s, rx):
        return re.sub(rx, lambda m: m.group(1) + str(int(m.group(2)) + eklenen) + m.group(3), s)
    ogr = artir(ogr, r'(content=")(\d{4})( ücretsiz, yazdırılabilir)')
    ogr = artir(ogr, r'(<p>)(\d{4})( ücret)')
    ent = re.sub(r'(Journey through time</h2> <span class="note">\()(\d+)(\))', lambda m: m.group(1) + str(len(re.findall(r'-zaman-en\.pdf" download>📄', ent))) + m.group(3), ent)
    json.dump(kag, open(os.path.join(KOK, 'ogretmen/kagitlar.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    yaz('ogretmenler.html', ogr); yaz('en/teachers.html', ent); yaz('gezi-planla.html', gp); yaz('mufredat.html', muf)
    print('PDF:', eklenen)


if __name__ == '__main__':
    main(sys.argv[1])

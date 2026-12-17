"""Okul gezisi kâğıdı (TR + EN PDF) üretir ve siteye bağlar (17 Ara 2026).
Kullanım: python3 gezi_kagit.py gzNNN     (g/gzNNN.py içinde G = {sid: {'tr': {...}, 'en': {...}}})
Her dil kaydı:
  ad        kâğıt başlığındaki ad (ör. 'Efes Ören Yeri')
  once      'Gezmeden önce' paragrafı (2–3 cümle, doğrulanmış)
  dusun     gezi öncesi düşün-yaz sorusu
  bul       [[başlık, soru], ...]  gezide bul-işaretle (4–6 madde; yerinde görülebilen şeyler)
  sonra     [a, b] gezi sonrası iki soru
  cevap     bul sorularının cevapları (tek paragraf; yalnız doğrulanmış bilgi, emin olunmayan yerde 'bilgi levhasına bakın')
  kucuk     küçükler (3–5. sınıf) için uyarlama
  lise      lise için uyarlama
Güncellenen: ogretmen/<slug>-gezi(.pdf|-en.pdf), yer/<slug>.html ve en/yer/<slug>.html öğretmen kutusu,
ogretmen/kagitlar.json, ogretmenler.html (gezi grubu + sayılar), en/teachers.html, gezi-planla.html, mufredat.html.
Başlık/meta/JSON-LD'ye dokunulmaz.
"""
import html, importlib, json, os, re, sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/g')
import ws_zaman as w
from ws_ekle import bolum_adi, anahtar

KOK = '/home/claude/kulturvarliklari'
DOGA = {'Şelale', 'Göl', 'Koy & Plaj', 'Kayak Merkezi', 'Doğal Alan', 'Kanyon', 'Akarsu', 'Rafting', 'Yürüyüş Rotası', 'Mağara',
        'Milli Park', 'Tabiat Parkı', 'Yayla', 'Dağ', 'Kaplıca'}
M = {
    'tr': dict(ust='KÜLTÜR VARLIKLARI · ÖĞRETMEN ETKİNLİK KÂĞIDI', bas='Okul gezisi kâğıdı', qr='Sesli rehberi dinle',
               duzey='Düzey: 5–8. sınıf · Süre: Gezi öncesi 15 dk · gezi boyunca · gezi sonrası 20 dk',
               muf=['Sosyal Bilgiler 5. sınıf · SB.5.3.3 Mezopotamya ve Anadolu medeniyetlerinin ortak mirasa katkılarını karşılaştırabilme', 'Okul dışı öğrenme etkinliği'],
               muf_doga=['Sosyal Bilgiler 5. sınıf · Bölgemizi tanıyalım (yer şekilleri ve doğal varlıklar)', 'Okul dışı öğrenme etkinliği'],
               ad='Ad Soyad:', sinif='Sınıf:', tarih='Tarih:', once='Gezi öncesi', sirasinda='Gezi sırasında', sonra='Gezi sonrası',
               h_once='Gezmeden önce', h_dusun='Düşün ve yaz', h_bul='Bul ve işaretle', h_bul2='(bulduğunda kutuyu işaretle, soruyu yanıtla)',
               uyari={'acik': '⚠️ Eserlere dokunmuyoruz, üzerlerine çıkmıyoruz; işaretli yollardan yürüyoruz; grubumuzdan ayrılmıyoruz. Yanımızda su ve şapka bulunduruyoruz.',
                      'muze': '⚠️ Eserlere ve vitrinlere dokunmuyoruz; sessiz konuşuyoruz; flaşla fotoğraf çekmiyoruz; grubumuzdan ayrılmıyoruz.',
                      'ibadet': '⚠️ Burası bir ibadet yeri: sessiz oluyoruz, ibadet edenleri rahatsız etmiyoruz; uygun giyiniyoruz ve gerekiyorsa ayakkabılarımızı çıkarıyoruz.',
                      'doga': '⚠️ İşaretli yoldan ayrılmıyoruz; bitkileri koparmıyor, hayvanları beslemiyoruz; çöpümüzü geri getiriyoruz; suya ve kayalık kenarlara yaklaşmıyoruz.'},
               kaynak='Kaynak ve sesli anlatım', serbest='Bu kâğıt sınıf içinde ücretsiz çoğaltılabilir.', cevap='CEVAP ANAHTARI',
               c_bul='Gezi sırasında', c_acik='Gezi öncesi ve sonrası', c_acik_m='Açık uçlu; öğrencinin tahminleriyle gördüklerini karşılaştırmasına dikkat edin.',
               c_kucuk='Sınıfınıza göre uyarlayın · Küçükler (3–5. sınıf)', c_lise='Sınıfınıza göre uyarlayın · Büyükler (lise)',
               c_deg='Değerlendirme önerisi', c_deg_m='Açık uçlu sorularda doğru-yanlış yerine metindeki bilgiyi kullanma, karşılaştırma yapma ve gerekçe gösterme becerisine bakın.',
               yer='yer/', etiket='5–8. sınıf'),
    'en': dict(ust='KÜLTÜR VARLIKLARI · CLASSROOM ACTIVITY SHEET', bas='School trip worksheet', qr='Listen to the audio guide',
               duzey='Level: Ages 10–14 · Time: 15 min before the trip · during the visit · 20 min after',
               muf=['Cultural heritage of Türkiye · English A2–B1+', 'Out-of-school learning activity'],
               muf_doga=['Natural heritage of Türkiye · English A2–B1+', 'Out-of-school learning activity'],
               ad='Name:', sinif='Class:', tarih='Date:', once='Before the trip', sirasinda='During the trip', sonra='After the trip',
               h_once='Before you go', h_dusun='Think and write', h_bul='Find and tick', h_bul2='(tick the box when you find it and answer the question)',
               uyari={'acik': '⚠️ We do not touch or climb on the remains; we stay on marked paths and with our group. We bring water and a hat.',
                      'muze': '⚠️ We do not touch objects or display cases; we speak quietly; no flash photography; we stay with our group.',
                      'ibadet': '⚠️ This is a place of worship: we stay quiet and do not disturb worshippers; we dress modestly and take off our shoes if asked.',
                      'doga': '⚠️ We stay on the marked path; we do not pick plants or feed animals; we take our litter home; we keep away from water and cliff edges.'},
               kaynak='Source and audio guide', serbest='This sheet may be copied freely for classroom use.', cevap='ANSWER KEY',
               c_bul='During the trip', c_acik='Before and after the trip', c_acik_m='Open-ended; look for students comparing their predictions with what they saw.',
               c_kucuk='Adapt for your class · Younger pupils (ages 8–10)', c_lise='Adapt for your class · Older students (ages 15–18)',
               c_deg='Assessment tip', c_deg_m='For open questions, look for use of information, comparison and reasoning rather than a single right answer.',
               yer='en/yer/', etiket='Ages 10–14'),
}


def oku(p):
    return open(os.path.join(KOK, p), encoding='utf-8').read()


def yaz(p, s):
    open(os.path.join(KOK, p), 'w', encoding='utf-8').write(s)


def tur_sinif(x):
    if x['type'] in DOGA or x.get('sub', '').startswith('d_'):
        return 'doga'
    if x['type'] == 'Müze':
        return 'muze'
    if x['type'] == 'Dini Yapı':
        return 'ibadet'
    return 'acik'


def html_kagit(r, L, slug, sinif):
    T = M[L]; q = w._q
    url = f"{w.SITE}/{T['yer']}{slug}.html"
    bas = f"{r['ad']} – {T['bas']}"
    muf = T['muf_doga'] if sinif == 'doga' else T['muf']
    p = [f"<!DOCTYPE html><html lang='{L}'><head><meta charset='utf-8'><title>{q(bas)}</title><style>{w.CSS}"
         ".bol{margin:10pt 0 2pt;font-weight:800;font-size:8.4pt;color:#fff;background:#8a3a1e;display:inline-block;padding:2pt 7pt;border-radius:3pt}"
         ".once{font-size:9pt;line-height:1.45;margin:2pt 0 4pt}.uy{margin:8pt 0 2pt;font-size:8pt;background:#f7efe2;padding:5pt 7pt;border-radius:4pt}"
         ".bul{border-bottom:.6pt dashed #a99a86;padding:4pt 0 9pt;font-size:9pt}.bul b{display:inline-block;width:11pt;height:11pt;border:.8pt solid #2a231d;vertical-align:-2pt;margin-right:6pt}"
         ".bul div{margin:2pt 0 0 17pt;font-size:8.6pt;color:#3a3028}</style></head><body>"]
    p.append(f"<div class='bas'><div class='sol'><div class='ust'>{T['ust']}</div><h1>{q(bas)}</h1>"
             f"<div class='kucuk'>{q(T['duzey'])}</div>" + ''.join(f"<div class='kucuk'>{q(x)}</div>" for x in muf) +
             f"</div><div class='qr'>{w.qr_svg(url)}{T['qr']}</div></div>")
    p.append(f"<div class='kimlik'><div>{T['ad']}</div><div>{T['sinif']}</div><div>{T['tarih']}</div></div>")
    p.append(f"<div class='bol'>{T['once']}</div><h2><i>1</i>{T['h_once']}</h2><p class='once'>{q(r['once'])}</p>")
    p.append(f"<h2><i>2</i>{T['h_dusun']}</h2><div class='soru'>a) {q(r['dusun'])}</div><div class='cizgi'></div><div class='cizgi'></div>")
    p.append(f"<div class='bol'>{T['sirasinda']}</div><h2><i>3</i>{T['h_bul']} <small>{T['h_bul2']}</small></h2>")
    p += [f"<div class='bul'><b></b><strong>{q(a)}</strong><div>{q(s)}</div></div>" for a, s in r['bul']]
    p.append(f"<div class='uy'>{T['uyari'][sinif]}</div>")
    p.append(f"<div class='bol'>{T['sonra']}</div><h2><i>4</i>{T['h_dusun']}</h2>")
    for k, s in zip('ab', r['sonra']):
        p.append(f"<div class='soru'>{k}) {q(s)}</div><div class='cizgi'></div><div class='cizgi'></div>")
    p.append(f"<div class='ayak'>{T['kaynak']}: {url} · {T['serbest']}</div>")
    ust = (r['ad'].replace('i', 'İ').upper() if L == 'tr' else r['ad'].upper()) + ' – ' + (T['bas'].replace('i', 'İ').upper() if L == 'tr' else T['bas'].upper())
    p.append(f"<div class='yeni c'><div class='ust'>{T['cevap']} · {q(ust)}</div>")
    for hb, metin in ((T['c_bul'], r['cevap']), (T['c_acik'], T['c_acik_m']), (T['c_kucuk'], r['kucuk']), (T['c_lise'], r['lise']), (T['c_deg'], T['c_deg_m'])):
        p.append(f"<h3>{q(hb)}</h3><p>{q(metin)}</p>")
    p.append("</div></body></html>")
    return ''.join(p)


def kutu_ekle(s, slug, L, ad):
    """Yer sayfasının öğretmen kutusuna gezi kâğıdı düğmesini ilk sıraya ekler."""
    on = '../' if L == 'tr' else '../../'
    i = s.find('<h2>Öğretmenler için</h2>') if L == 'tr' else s.find('id="odev"') - 3000
    i = s.find('<p class="actions" style="flex-wrap:wrap">', i)
    if i < 0:
        return s, False
    i += len('<p class="actions" style="flex-wrap:wrap">')
    j = s.find('<button type="button" class="act" data-sun>', i)
    orta = s[i:j].replace('<a class="btn"', '<a class="act"')
    if L == 'tr':
        bt = f'<a class="btn" href="{on}ogretmen/{slug}-gezi.pdf" download>📄 Okul gezisi kâğıdı</a>'
        en = f'<a class="act" href="{on}ogretmen/{slug}-gezi-en.pdf" download>English worksheet</a>'
        k = orta.find('English works')
        if k >= 0:
            k = orta.rfind('<a ', 0, k); orta = orta[:k] + en + orta[k:]
        else:
            orta += en
    else:
        bt = f'<a class="btn" href="{on}ogretmen/{slug}-gezi-en.pdf" download>📄 {html.escape(ad, quote=False)} – School trip</a>'
    return s[:i] + bt + orta + s[j:], True


def main(modul):
    G = importlib.import_module(modul).G
    data = {x['sid']: x for x in json.load(open(os.path.join(KOK, 'data.json')))}
    kag = json.load(open(os.path.join(KOK, 'ogretmen/kagitlar.json')))
    ogr = oku('ogretmenler.html'); ent = oku('en/teachers.html'); gp = oku('gezi-planla.html'); muf = oku('mufredat.html')
    pdf_n = 0; kayit_n = 0
    for sid, R in G.items():
        x = data[sid]; slug = x['slug']; sinif = tur_sinif(x)
        if f'{slug}-gezi' in {k['p'] for k in kag} or os.path.exists(os.path.join(KOK, f'ogretmen/{slug}-gezi.pdf')):
            print(sid, 'zaten var, atlandı'); continue
        for L in ('tr', 'en'):
            cikti = os.path.join(KOK, 'ogretmen', f"{slug}-gezi{'-en' if L == 'en' else ''}.pdf")
            w.pdf_yap(html_kagit(R[L], L, slug, sinif), cikti); pdf_n += 1
        ad, ad_en = R['tr']['ad'], R['en']['ad']
        for L, p in (('tr', f'yer/{slug}.html'), ('en', f'en/yer/{slug}.html')):
            s, ok = kutu_ekle(oku(p), slug, L, ad_en)
            if ok:
                yaz(p, s)
            else:
                print(sid, L, 'öğretmen kutusu bulunamadı')
        tur, ilce, mfd = bolum_adi(slug)
        son = max(i for i, k in enumerate(kag) if k['k'] == 'gezi')
        kag.insert(son + 1, {'t': ad, 'k': 'gezi', 'p': f'{slug}-gezi', 'u': f'yer/{slug}.html', 'c': x['city'], 'l': ['orta'],
                             'e': f'{slug}-gezi-en', 's': '', 'q': f"{x['name']} {x['city']} {x['region']} {tur} {ilce}"})
        kayit_n += 1
        q = html.escape(f"{ad} 5–8. sınıf gezi {x['name']} {x['city']} {x['region']} {tur} {ilce}")
        kart = (f'<article class="ocard" data-oq="{q}"><h3><a href="yer/{slug}.html">{html.escape(ad, quote=False)}</a></h3><div class="olv">5–8. sınıf</div>'
                f'<div class="oact"><a class="btn" href="ogretmen/{slug}-gezi.pdf" download>📄 PDF</a><a href="yer/{slug}.html">Yer sayfası ▸</a></div>'
                f'<div class="olev">Diğer düzey: <a href="ogretmen/{slug}-gezi-en.pdf" download>English</a> · Uyarlama önerileri cevap sayfasında</div></article>')
        i = ogr.find('<details class="ogrp" id="o-gezi">'); j = ogr.find('</div></details>', i)
        ogr = ogr[:j] + kart + ogr[j:]
        i = ent.find('School trip worksheets</h2>'); j = ent.find('</ul>', i)
        li = f'<li><a href="../ogretmen/{slug}-gezi-en.pdf" download>📄 {html.escape(ad_en, quote=False)} – School trip</a> · <a href="yer/{slug}.html">{html.escape(x["n"]["en"], quote=False)}</a></li>'
        ogeler = [(m.start() + i, m.group(1)) for m in re.finditer(r'<li><a href="\.\./ogretmen/[^"]*" download>📄 (.*?) – School trip</a>', ent[i:j])]
        yer = next((pos for pos, t in ogeler if anahtar(html.unescape(t)) > anahtar(ad_en)), j)
        ent = ent[:yer] + li + ent[yer:]
        m = re.search(r'\{"s":"' + re.escape(slug) + r'",.*?"ks":\[', gp)
        if m and f'"{slug}-gezi"' not in gp:
            gp = gp[:m.end()] + json.dumps([[f'{slug}-gezi', f'{ad} – gezi kâğıdı', '5–8. sınıf'], [f'{slug}-gezi-en', f'{ad_en} – School trip', 'Ages 10–14']],
                                            ensure_ascii=False)[1:-1] + ',' + gp[m.end():]
        m = re.search(r'\["' + re.escape(slug) + r'","[^"]*","[^"]*","[^"]*",\[', muf)
        if m and f'"{slug}-gezi"' not in muf:
            muf = muf[:m.end()] + f'"{slug}-gezi",' + muf[m.end():]
        print(sid, slug, sinif, 'tamam')
    def artir(s, rx, n):
        return re.sub(rx, lambda m: m.group(1) + str(int(m.group(2)) + n) + m.group(3), s)
    ogr = artir(ogr, r'(content=")(\d{4})( ücretsiz, yazdırılabilir)', pdf_n)
    ogr = artir(ogr, r'(<p>)(\d{4})( ücret)', pdf_n)
    ogr = artir(ogr, r'(<b>Ortaokul</b><small>5–8\. sınıf</small><span class="dzn">)(\d+)( kâğıt)', pdf_n)
    ent = re.sub(r'(School trip worksheets</h2> <span class="note">\()(\d+)(\))', lambda m: m.group(1) + str(len(re.findall(r'-gezi-en\.pdf" download>📄', ent))) + m.group(3), ent)
    json.dump(kag, open(os.path.join(KOK, 'ogretmen/kagitlar.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    yaz('ogretmenler.html', ogr); yaz('en/teachers.html', ent); yaz('gezi-planla.html', gp); yaz('mufredat.html', muf)
    print('PDF:', pdf_n, 'kayıt:', kayit_n)


if __name__ == '__main__':
    main(sys.argv[1])

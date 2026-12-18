"""Yıldız eser ekleyici: 8 dilde eser sayfası + site geneli bağlantılar + TR/EN eser inceleme kâğıdı.
Kullanım: python3 eser_ekle.py eser92   (g/eser92.py içinde E = [dict(eid, slug, era, muze, bul, img, n, d, t), ...])
Fotoğraf: /tmp/eser_img/<eid>.jpg (Commons tam boy) → img/eser/<eid>.jpg (900x600) + .webp
Güncellenir: eserler/<slug>.html (8 dil), eserler/index.html (8 dil: kutu, sayılar, ItemList), müze ve buluntu yeri sayfaları
(8 dil), haftanin-gizemi.html, sitemap-*.xml, ogretmen/kagitlar.json, ogretmenler.html, ogretmen/eser-<slug>(-en).pdf.
"""
import html, importlib, io, json, os, re, sys, datetime
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
from PIL import Image, ImageFilter
from heceler import hecele
from yer_ekle import Site
import ws_zaman as W

KOK = '/home/claude/kulturvarliklari'
DILLER = ['tr', 'en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
KALIP = 'amazonlar-lahdi'; KEID = 'E90'
SITE = 'https://kulturvarliklari.com.tr/'
BUGUN = datetime.date.today().isoformat()


def pre(L):
    return '' if L == 'tr' else L + '/'


def oku(p):
    return open(os.path.join(KOK, p), encoding='utf-8').read()


def yaz(p, s):
    os.makedirs(os.path.dirname(os.path.join(KOK, p)) or '.', exist_ok=True)
    open(os.path.join(KOK, p), 'w', encoding='utf-8').write(s)


def kisalt(t, n=155):
    if len(t) <= n:
        return t
    k = t[:n]
    sp = k.rfind(' ')
    k = k[:sp] if sp > n * 0.6 else k
    return k.rstrip(' ,;:、，') + '…'


def esc(s):
    return html.escape(s, quote=True)


class EserEkle:
    def __init__(self, E):
        self.E = E
        self.S = Site(KOK)
        self.data = {x['sid']: x for x in json.load(open(os.path.join(KOK, 'data.json')))}

    def yer_ad(self, sid, L):
        x = self.data[sid]
        return x['name'] if L == 'tr' else (x['n'].get(L) or x['name'])

    def il(self, sid, L):
        return self.S.il(self.data[sid], L)

    # ---------------------------------------------------------------- görsel
    def gorsel(self, e):
        src = f"/tmp/eser_img/{e['eid']}.jpg"
        im = Image.open(src).convert('RGB')
        W_, H_ = 900, 600
        if im.width / im.height > 1.2:   # yatay: kırp
            r = max(W_ / im.width, H_ / im.height)
            im2 = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
            x = (im2.width - W_) // 2; y = (im2.height - H_) // 2
            out = im2.crop((x, y, x + W_, y + H_))
        else:                            # dikey: bulanık zemine ortala
            bg = im.resize((W_, round(im.height * W_ / im.width)), Image.LANCZOS)
            bg = bg.crop((0, (bg.height - H_) // 2, W_, (bg.height - H_) // 2 + H_)).filter(ImageFilter.GaussianBlur(28))
            bg = Image.blend(bg, Image.new('RGB', bg.size, (22, 18, 15)), 0.35)
            r = H_ / im.height
            fg = im.resize((round(im.width * r), H_), Image.LANCZOS)
            bg.paste(fg, ((W_ - fg.width) // 2, 0)); out = bg
        out.save(os.path.join(KOK, f"img/eser/{e['eid']}.jpg"), quality=86)
        out.save(os.path.join(KOK, f"img/eser/{e['eid']}.webp"), quality=82)

    def kredi(self, e):
        i = e['img']
        url = 'https://commons.wikimedia.org/wiki/' + i['dosya'].replace(' ', '_')
        return url, i['sahip'], i['lis']

    # ---------------------------------------------------------------- eser sayfası
    def sayfa(self, e, L):
        s = oku(f'{pre(L)}eserler/{KALIP}.html')
        k_ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
        ad, d, t = e['n'][L], e['d'][L], e['t'][L]
        muze = self.yer_ad(e['muze'], L); il = self.il(e['muze'], L)
        # başlık, açıklama
        s = re.sub(r'<title>.*?</title>', f'<title>{esc(ad)} – {esc(muze)}</title>', s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(f'{ad} – {muze}'), s, count=1)
        ds = esc(kisalt(f'{ad} – {t}'))
        s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + ds, s, count=1)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + ds, s, count=1)
        # kahraman başlığı (18 Ara 2026: kalıptaki ad/dönem kalıyordu)
        h_ad = esc(hecele(ad)) if L == 'tr' else esc(ad)
        h_d = esc(hecele(d)) if L == 'tr' else esc(d)
        s = re.sub(r'(<section class="hero sm"><div class="in">.*?<h1>).*?(</h1><p>).*?(</p>)', lambda mm: mm.group(1) + h_ad + mm.group(2) + h_d + mm.group(3), s, count=1, flags=re.S)
        # JSON-LD
        ld = dict(k_ld); ld['name'] = ad; ld['description'] = t; ld['temporalCoverage'] = d
        ld['image'] = f"{SITE}img/eser/{e['eid']}.jpg"; ld['url'] = f"{SITE}{pre(L)}eserler/{e['slug']}.html"
        ld['isPartOf'] = {'@type': 'Museum', 'name': muze, 'url': f"{SITE}{pre(L)}yer/{self.data[e['muze']]['slug']}.html"}
        if e.get('bul'):
            ld['locationCreated'] = {'@type': 'Place', 'name': self.yer_ad(e['bul'], L), 'url': f"{SITE}{pre(L)}yer/{self.data[e['bul']]['slug']}.html"}
        else:
            ld.pop('locationCreated', None)
        s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
        # makale
        m = re.search(r'<article class="ecard epage">.*?</article>', s, re.S)
        a = m.group(0)
        yerk = '../' if L == 'tr' else '../../' + L + '/'
        p_txt = esc(hecele(t)) if L == 'tr' else esc(t)
        a = re.sub(r'(<img src="[^"]*eser/)E\d+(\.jpg" alt=")[^"]*(")', lambda mm: mm.group(1) + e['eid'] + mm.group(2) + esc(ad) + mm.group(3), a, count=1)
        a = re.sub(r'(<div><p>).*?(</p>)', lambda mm: mm.group(1) + p_txt + mm.group(2), a, count=1, flags=re.S)
        wh = re.findall(r'<p class="ewhere">.*?</p>', a, re.S)
        def where(p, sid):
            return re.sub(r'<a href="[^"]*">.*?</a> · .*?</p>', f'<a href="{yerk}yer/{self.data[sid]["slug"]}.html">{esc(self.yer_ad(sid, L))}</a> · {esc(self.il(sid, L))}</p>', p, count=1, flags=re.S)
        yeni_wh = where(wh[0], e['muze']) + (where(wh[1], e['bul']) if e.get('bul') and len(wh) > 1 else '')
        a = a.replace(''.join(wh), yeni_wh) if ''.join(wh) in a else a.replace(wh[0], yeni_wh).replace(wh[1] if len(wh) > 1 else '\0', '')
        a = re.sub(r'(<p><a class="btn" href=")[^"]*(")', lambda mm: mm.group(1) + f'{yerk}yer/{self.data[e["muze"]]["slug"]}.html' + mm.group(2), a, count=1)
        url, sahip, lis = self.kredi(e)
        a = re.sub(r'<p class="ecr">.*?</p>', f'<p class="ecr">📷 <a href="{esc(url)}" target="_blank" rel="noopener">{esc(sahip)}</a> · {lis} · Wikimedia Commons</p>', a, count=1, flags=re.S)
        s = s[:m.start()] + a + s[m.end():]
        # kalan kalıp izleri: slug, eid
        s = s.replace(f'/{KALIP}.html', f'/{e["slug"]}.html').replace(f'eser-{KALIP}', f'eser-{e["slug"]}').replace(f'img/eser/{KEID}.', f'img/eser/{e["eid"]}.')
        for kal in (KALIP, 'Kütahya Müzesi', 'Aizanoi', KEID):
            if kal in s:
                raise SystemExit(f'kalıp izi kaldı: {kal} ({L} {e["eid"]})')
        yaz(f'{pre(L)}eserler/{e["slug"]}.html', s)

    # ---------------------------------------------------------------- eserler/index.html
    def dizin(self, L, yeni):
        p = f'{pre(L)}eserler/index.html'; s = oku(p)
        kal = re.search(r'<a class="etile" id="E90".*?</a>', s, re.S).group(0)
        ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        j = json.loads(ld.group(1)); items = j['itemListElement']
        for e in yeni:
            if f'id="{e["eid"]}"' in s:
                continue
            ad, d = e['n'][L], e['d'][L]
            m = e['muze']; muze = self.yer_ad(m, L); il = self.il(m, L)
            q = f"{ad} {d} {muze} {il} {self.yer_ad(m, 'tr')} {self.il(m, 'tr')} {e['n']['tr']}" + (f" {self.yer_ad(e['bul'], L)}" if e.get('bul') else '')
            img = re.search(r'<img loading="lazy" src="([^"]*)eser/E90\.jpg"', kal).group(1)
            t = (f'<a class="etile" id="{e["eid"]}" href="{e["slug"]}.html" data-era="{e["era"]}" data-q="{esc(q)}">'
                 f'<img loading="lazy" src="{img}eser/{e["eid"]}.jpg" alt="" width="400" height="300"><span class="etx"><b>{esc(ad)}</b><i>{esc(d)}</i>'
                 f'<small>🏛 {esc(muze)} · {esc(il)}</small></span></a>')
            son = [mm for mm in re.finditer(r'<a class="etile" id="E\d+".*?</a>', s, re.S)][-1]
            s = s[:son.end()] + t + s[son.end():]
            items.append({'@type': 'ListItem', 'position': len(items) + 1, 'item': {'@type': 'CreativeWork', 'name': ad, 'description': e['t'][L],
                          'temporalCoverage': d, 'image': f"{SITE}img/eser/{e['eid']}.jpg", 'url': f"{SITE}{pre(L)}eserler/#{e['eid']}",
                          'isPartOf': {'@type': 'Museum', 'name': muze, 'url': f"{SITE}{pre(L)}yer/{self.data[m]['slug']}.html"}}})
            # sayılar
            def art(rx):
                nonlocal s
                s = re.sub(rx, lambda mm: mm.group(1) + str(int(mm.group(2)) + 1) + mm.group(3), s, count=1)
            art(r'(<button type="button" class="on" data-era="">[^<]*<span>)(\d+)(</span>)')
            art(r'(<button type="button" data-era="' + e['era'] + r'">[^<]*<span>)(\d+)(</span>)')
        s = s[:ld.start(1)] + json.dumps(j, ensure_ascii=False) + s[ld.end(1):]
        yaz(p, s)

    # ---------------------------------------------------------------- müze / buluntu yeri sayfaları
    def yer_bolum(self, sid, L, baslik_kalip, kart):
        p = f'{pre(L)}yer/{self.data[sid]["slug"]}.html'; s = oku(p)
        if kart in s:
            return
        m = re.search(r'<section class="box"><h2>' + re.escape(baslik_kalip) + r'</h2><div class="glinks">', s)
        if m:
            s = s[:m.end()] + kart + s[m.end():]
        else:
            g = re.search(r'<section class="box"><h2>[^<]*</h2><p><a class="btn" href="https://www\.getyourguide', s)
            yerine = g.start() if g else s.find('</main>')
            s = s[:yerine] + f'<section class="box"><h2>{baslik_kalip}</h2><div class="glinks">{kart}</div></section>' + s[yerine:]
        yaz(p, s)

    def yerler(self, e):
        for L in DILLER:
            ms = oku(f'{pre(L)}yer/kutahya-muzesi.html'); fs = oku(f'{pre(L)}yer/aizanoi-orenyeri.html')
            hm = re.search(r'<section class="box"><h2>([^<]*)</h2><div class="glinks"><a href="[^"]*eserler/amazonlar', ms).group(1)
            hf = re.search(r'<section class="box"><h2>([^<]*)</h2><div class="glinks"><a href="[^"]*eserler/amazonlar', fs).group(1)
            ek = '../' if L == 'tr' else '../../' + L + '/'
            href = f'{ek}eserler/{e["slug"]}.html'
            self.yer_bolum(e['muze'], L, hm, f'<a href="{href}"><b>{esc(e["n"][L])}</b><span>{esc(e["d"][L])}</span></a>')
            if e.get('bul'):
                self.yer_bolum(e['bul'], L, hf, f'<a href="{href}"><b>{esc(e["n"][L])}</b><span>{esc(self.yer_ad(e["muze"], L))} · {esc(self.il(e["muze"], L))}</span></a>')

    # ---------------------------------------------------------------- diğerleri
    def gizem(self, e):
        s = oku('haftanin-gizemi.html')
        if f'eserler/{e["slug"]}.html' in s:
            return
        m = re.search(r'\{"n": "Amazonlar Lahdi".*?\}', s)
        url, sahip, lis = self.kredi(e)
        yeni = json.dumps({'n': e['n']['tr'], 'd': e['d']['tr'], 'm': self.yer_ad(e['muze'], 'tr'), 'c': self.il(e['muze'], 'tr'),
                           'u': f'eserler/{e["slug"]}.html', 'i': f'img/eser/{e["eid"]}.jpg', 'cr': f'{sahip} · {lis} · Wikimedia Commons',
                           'p': f'ogretmen/eser-{e["slug"]}.pdf'}, ensure_ascii=False)
        s = s[:m.end()] + ', ' + yeni + s[m.end():]
        yaz('haftanin-gizemi.html', s)

    def site_haritasi(self, e):
        for L in DILLER:
            p = f'sitemap-{L}.xml'; s = oku(p)
            if f'eserler/{e["slug"]}.html</loc>' in s:
                continue
            kal = re.search(r'<url><loc>[^<]*eserler/amazonlar-lahdi\.html</loc>.*?</url>', s, re.S).group(0)
            yeni = kal.replace('amazonlar-lahdi', e['slug'])
            yeni = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{BUGUN}</lastmod>', yeni)
            s = s.replace(kal, kal + yeni, 1)
            yaz(p, s)

    def ogretmen(self, e):
        k = json.load(open(os.path.join(KOK, 'ogretmen/kagitlar.json')))
        x = self.data[e['muze']]
        tur = re.sub(r'\s+', ' ', html.unescape(re.search(r'<div class="eyebrow">(.*?)</div>', oku(f'yer/{x["slug"]}.html')).group(1).replace('\xad', '')))
        tur = ' · '.join(p.strip() for p in tur.split('·')[:2])
        m = re.search(r'<b>Konum</b>\s*([^<]*)</span>', oku(f'yer/{x["slug"]}.html').replace('\xad', ''))
        ilce = re.split(r'[,(]', html.unescape(m.group(1)))[0].strip() if m else ''
        q = f"eser {x['name']} {x['city']} {x['region']} {tur} {ilce}"
        if not any(y['p'] == f'eser-{e["slug"]}' for y in k):
            son = max(i for i, y in enumerate(k) if y['k'] == 'eser')
            k.insert(son + 1, {'t': e['n']['tr'], 'k': 'eser', 'p': f'eser-{e["slug"]}', 'u': f'eserler/{e["slug"]}.html', 'c': x['city'],
                               'l': ['orta'], 'e': f'eser-{e["slug"]}-en', 's': x['name'], 'q': q})
            json.dump(k, open(os.path.join(KOK, 'ogretmen/kagitlar.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        s = oku('ogretmenler.html')
        if f'ogretmen/eser-{e["slug"]}.pdf' not in s:
            kart = (f'<article class="ocard" data-oq="{esc(e["n"]["tr"] + " " + e["d"]["tr"] + " · " + x["name"] + " " + q)}"><h3><a href="eserler/{e["slug"]}.html">{esc(e["n"]["tr"])}</a></h3>'
                    f'<div class="olv">{esc(e["d"]["tr"])} · {esc(x["name"])}</div><div class="oact"><a class="btn" href="ogretmen/eser-{e["slug"]}.pdf" download>📄 PDF</a>'
                    f'<a href="eserler/{e["slug"]}.html">Eser sayfası ▸</a></div><div class="olev">Diğer düzey: <a href="ogretmen/eser-{e["slug"]}-en.pdf" download>English</a></div></article>')
            i = s.find('id="o-eser"'); j = s.find('</div></details>', i)
            s = s[:j] + kart + s[j:]
            s = re.sub(r'(content=")(\d{4})( ücretsiz, yazdırılabilir)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 2) + mm.group(3), s)
            s = re.sub(r'(<p>)(\d{4})( ücret)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 2) + mm.group(3), s)
            yaz('ogretmenler.html', s)

    # ---------------------------------------------------------------- PDF
    def pdf(self, e, L):
        tr = L == 'tr'
        ad = e['n'][L]; d = e['d'][L]; t = e['t'][L]
        url, sahip, lis = self.kredi(e)
        muze = self.yer_ad(e['muze'], L); il = self.il(e['muze'], L)
        bul = (self.yer_ad(e['bul'], L) + ', ' + self.il(e['bul'], L)) if e.get('bul') else il
        sayfa_url = f"{SITE}{pre(L)}eserler/{e['slug']}.html"
        T = (dict(ust='KÜLTÜR VARLIKLARI · ÖĞRETMEN ETKİNLİK KÂĞIDI', bas='Eser inceleme kâğıdı', duz='Düzey: 4–8. sınıf · Süre: 1 ders saati · müzede ya da sınıfta',
                  ders='Sosyal Bilgiler · Görsel Sanatlar', rut='Düşünme rutini: Gözlemle – Düşün – Merak et', qr='Sesli rehberi dinle', ad='Ad Soyad:', sn='Sınıf:', tr_='Tarih:',
                  foto='Fotoğraf', g='👁 Gözlemle', ga='Fotoğrafa bir dakika sessizce bak. Gördüğün üç ayrıntıyı yaz (biçim, renk, figür, yazı…).',
                  du='💭 Düşün', da='Bu eser ne işe yaramış ya da ne anlatıyor olabilir? Neden böyle düşünüyorsun?', db='Sence bu eseri yapanlar hangi malzemeleri ve aletleri kullandı?',
                  hk='Eserin hikâyesi', tb='Tabloyu tamamla', s1='Soru', s2='Cevabın', r=['Eserin adı', 'Dönemi', 'Nerede bulundu ya da yapıldı?', 'Bugün nerede sergileniyor?', 'Neden önemli? (bir cümle)'],
                  me='❓ Merak et', ma='Bu eserle ilgili merak ettiğin iki soruyu yaz.', mb='Bu eser sence neden müzede korunmalı?',
                  ku='✏️ Küratör sen ol', ka='Müzede bu eserin yanına konacak, en fazla iki cümlelik bir tanıtım etiketi yaz ve eserin küçük bir çizimini yap.',
                  kay='Kaynak ve sesli anlatım', ser='Bu kâğıt sınıf içinde ücretsiz çoğaltılabilir.', cev='CEVAP ANAHTARI',
                  c=[('Tabloyu tamamla', f'Eserin adı: {ad}. Dönemi: {d}. Bulunduğu ya da yapıldığı yer: {bul}. Sergilendiği yer: {muze}, {il}. Önemi: öğrencinin metinden kendi cümlesiyle çıkarması beklenir.'),
                     ('Gözlemle, düşün, merak et', 'Açık uçlu. Gözlemde yalnızca görüleni (yorum katmadan), düşün bölümünde gerekçeyi, merak et bölümünde araştırılabilir soruları değerlendirin. Öğrencilerin sorularını sınıfta birlikte yanıt aramak için kullanabilirsiniz.'),
                     ('Küratör sen ol', "Etiketin kısa, doğru ve ilgi çekici olmasına bakın: eserin adı, dönemi ve bir 'neden önemli' bilgisi yeterlidir."),
                     ('Değerlendirme önerisi', 'Açık uçlu sorularda doğru-yanlış yerine metindeki bilgiyi kullanma, karşılaştırma yapma ve gerekçe gösterme becerisine bakın.')])
             if tr else
             dict(ust='KÜLTÜR VARLIKLARI · CLASSROOM ACTIVITY SHEET', bas='Object study sheet', duz='Level: Ages 9–14 · Time: 1 lesson · in the museum or in class',
                  ders='History · Art · English A2–B1+', rut='Thinking routine: See – Think – Wonder', qr='Listen to the audio guide', ad='Name:', sn='Class:', tr_='Date:',
                  foto='Photo', g='👁 See', ga='Look at the photo quietly for one minute. Write three details you notice (shape, colour, figures, writing…).',
                  du='💭 Think', da='What might this object have been used for, or what might it show? Why do you think so?', db='What materials and tools do you think its makers used?',
                  hk='The story of the object', tb='Complete the table', s1='Question', s2='Your answer', r=['Name of the object', 'Date', 'Where was it found or made?', 'Where is it displayed today?', 'Why is it important? (one sentence)'],
                  me='❓ Wonder', ma='Write two questions you would like to ask about this object.', mb='Why do you think this object should be kept in a museum?',
                  ku='✏️ Be the curator', ka='Write a museum label of no more than two sentences to go next to this object, and make a small drawing of it.',
                  kay='Source and audio guide', ser='This sheet may be copied freely for classroom use.', cev='ANSWER KEY',
                  c=[('Complete the table', f'Name: {ad}. Date: {d}. Found or made at: {bul}. Displayed at: {muze}, {il}. Importance: students should put it in their own words from the text.'),
                     ('See, think, wonder', 'Open-ended. In "See" look for observation without interpretation, in "Think" for reasons, and in "Wonder" for questions that can be researched. You can use the students\' questions for a class research task.'),
                     ('Be the curator', "Look for a label that is short, accurate and engaging: the name, the date and one 'why it matters' fact are enough."),
                     ('Assessment tip', 'For open questions, look for use of information from the text, comparison and reasoning rather than a single right answer.')]))
        q = W._q
        img = os.path.join(KOK, f"img/eser/{e['eid']}.jpg")
        b64 = __import__('base64').b64encode(open(f"/tmp/eser_img/{e['eid']}_pdf.jpg", 'rb').read()).decode()
        css = W.CSS + """
.foto{text-align:center;margin:6pt 0 2pt}.foto img{max-height:150pt;max-width:100%;border-radius:3pt}
.kr{font-size:6.6pt;color:#6b5f52;text-align:center;margin-bottom:4pt}
.hik{background:#f6efe3;border-radius:4pt;padding:6pt 8pt;font-size:8.4pt;line-height:1.5;text-align:justify}
.kutu{border:.8pt dashed #a99a86;border-radius:4pt;height:150pt;margin-top:6pt}
"""
        n = [0]
        def h(x):
            n[0] += 1
            return f"<h2><i>{n[0]}</i>{q(x)}</h2>"
        p = [f"<!DOCTYPE html><html lang='{L}'><head><meta charset='utf-8'><title>{q(ad)} – {T['bas']}</title><style>{css}</style></head><body>"]
        p.append(f"<div class='bas'><div class='sol'><div class='ust'>{T['ust']}</div><h1>{q(ad)} – {T['bas']}</h1><div class='kucuk'>{T['duz']}</div>"
                 f"<div class='kucuk'>{T['ders']}</div><div class='kucuk'>{T['rut']}</div></div><div class='qr'>{W.qr_svg(sayfa_url)}{T['qr']}</div></div>")
        p.append(f"<div class='kimlik'><div>{T['ad']}</div><div>{T['sn']}</div><div>{T['tr_']}</div></div>")
        p.append(f"<div class='foto'><img src='data:image/jpeg;base64,{b64}'></div><div class='kr'>{T['foto']}: {q(sahip)} · {lis} · Wikimedia Commons</div>")
        p.append(h(T['g']) + f"<div class='soru'>a) {q(T['ga'])}</div><div class='cizgi'></div><div class='cizgi'></div>")
        p.append(h(T['du']) + f"<div class='soru'>a) {q(T['da'])}</div><div class='cizgi'></div><div class='cizgi'></div><div class='soru'>b) {q(T['db'])}</div><div class='cizgi'></div><div class='cizgi'></div>")
        p.append(h(T['hk']) + f"<div class='hik'>{q(t)}</div>")
        p.append(h(T['tb']) + f"<table><tr><th>{T['s1']}</th><th>{T['s2']}</th></tr>" + ''.join(f"<tr><td>{q(r)}</td><td></td></tr>" for r in T['r']) + "</table>")
        p.append(h(T['me']) + f"<div class='soru'>a) {q(T['ma'])}</div><div class='cizgi'></div><div class='cizgi'></div><div class='soru'>b) {q(T['mb'])}</div><div class='cizgi'></div><div class='cizgi'></div>")
        p.append(h(T['ku']) + f"<div class='soru'>{q(T['ka'])}</div><div class='kutu'></div>")
        p.append(f"<div class='ayak'>{T['kay']}: {sayfa_url} · {T['ser']}</div>")
        cb = (ad.replace('i', 'İ').upper() if tr else ad.upper()) + ' – ' + (T['bas'].replace('i', 'İ').upper() if tr else T['bas'].upper())
        p.append(f"<div class='yeni c'><div class='ust'>{T['cev']} · {q(cb)}</div>" + ''.join(f"<h3>{q(a)}</h3><p>{q(b)}</p>" for a, b in T['c']) + "</div></body></html>")
        W.pdf_yap(''.join(p), os.path.join(KOK, f"ogretmen/eser-{e['slug']}{'' if tr else '-en'}.pdf"))

    def pdf_foto(self, e):
        im = Image.open(f"/tmp/eser_img/{e['eid']}.jpg").convert('RGB')
        im.thumbnail((1000, 1000)); im.save(f"/tmp/eser_img/{e['eid']}_pdf.jpg", quality=82)

    def hepsi(self):
        for e in self.E:
            self.gorsel(e); self.pdf_foto(e)
            for L in DILLER:
                self.sayfa(e, L)
            self.yerler(e); self.gizem(e); self.site_haritasi(e); self.ogretmen(e)
            self.pdf(e, 'tr'); self.pdf(e, 'en')
            print(e['eid'], e['slug'], 'tamam')
        for L in DILLER:
            self.dizin(L, self.E)


if __name__ == '__main__':
    EserEkle(importlib.import_module(sys.argv[1]).E).hepsi()

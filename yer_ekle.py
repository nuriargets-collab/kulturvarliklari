#!/usr/bin/env python3
"""Yer sayfası üreticisi (yeniden kurulum, 13.12.2026).

Yöntem: aynı alt tür, aynı görsel durumu ve aynı bölge grubundaki (KKTC / Türkiye) mevcut bir yerin
sayfası her dilde kalıp alınır; yer'e özgü değerler değiştirilir, değişken bloklar
(metin, zaman kutusu, yarışma, yakındaki yerler, KV_TEXT, açıklama) yeniden üretilir.

Kullanım (kütüphane olarak):  from yer_ekle import Site; s = Site(SITE); html = s.sayfa(rec, 'tr', kalip_sid)
"""
import os, re, json, math, html, hashlib, random, urllib.parse, collections, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'))
from heceler import hecele

DILLER = ['tr', 'en', 'zh', 'hi', 'es', 'ar', 'ja', 'de']
DONEM_SORU = {"tr": "{ad} en çok hangi dönemle ilişkilidir?", "en": "Which period is {ad} most associated with?",
              "zh": "{ad}主要与哪个时期相关？", "hi": "{ad} मुख्य रूप से किस काल से जुड़ा है?",
              "es": "¿Con qué periodo se asocia sobre todo {ad}?", "ar": "بأي حقبة يرتبط {ad} أكثر من غيرها؟",
              "ja": "{ad}と最も関係の深い時代はどれですか？", "de": "Mit welcher Epoche ist {ad} vor allem verbunden?"}
# Başlık eki: (uzun, kısa, sınır) — başlık (site adı hariç) sınırı aşarsa kısa ek (canlı sayfalardan çıkarıldı)
BASLIK_EK = {'tr': ('Gezi Rehberi ve Sesli Anlatım', 'Sesli Rehber', 65), 'en': ('Visitor Guide & Audio Tour', 'Audio Guide', 65),
             'es': ('Guía de visita y audioguía', 'Audioguía', 65), 'de': ('Reiseführer & Audioguide', 'Audioguide', 65),
             'hi': ('यात्रा गाइड और ऑडियो टूर', 'ऑडियो गाइड', 65), 'ar': ('دليل الزيارة والدليل الصوتي', 'دليل صوتي', 65),
             'zh': ('参观指南、实用信息与语音导览', '参观指南与语音导览', 45), 'ja': ('観光ガイド・見学情報・音声ガイド', '観光ガイド・音声ガイド', 45)}
SHY = '­'


def esc(s):
    return html.escape(s, quote=True)


def km(a, b):
    R = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def kisalt(t, n=155):
    """Açıklama kısaltması: ilk n karakteri al, son boşlukta kes, '…' ekle (canlı sayfalarla doğrulandı)."""
    if len(t) <= n:
        return t
    k = t[:n]
    k = k[:k.rfind(' ')] if ' ' in k else k
    return k.rstrip(' ,;:') + '…'


def mp3ad(sid, metin):
    return f"{sid}-{hashlib.sha1(metin.encode()).hexdigest()[:8]}.mp3"


class Site:
    def __init__(self, kok):
        self.kok = kok
        self.data = json.load(open(os.path.join(kok, 'data.json'), encoding='utf-8'))
        self.by = {x['sid']: x for x in self.data}
        self.texts = json.load(open(os.path.join(kok, 'api/texts.json'), encoding='utf-8'))
        self.cat = {}
        for l in open(os.path.join(kok, 'api/catalog.txt'), encoding='utf-8'):
            p = l.rstrip('\n').split(' | ')
            if len(p) >= 7:
                self.cat[p[0]] = p
        self._bolge = None
        self._ilslug = None

    # ---- yardımcı veri ----
    def p(self, *a):
        return os.path.join(self.kok, *a)

    def dosya(self, L, slug):
        return self.p(('' if L == 'tr' else L + '/') + f'yer/{slug}.html')

    def bolgeler(self):
        """Bölge ve il adlarının dillere göre karşılıkları, il sayfa adları (sayfalardaki yol izinden)."""
        if self._bolge is None:
            reg = collections.defaultdict(dict); ils = {}
            for x in self.data:
                if x['region'] in reg and len(reg[x['region']]) == 8 and x['city'] in ils:
                    continue
                for L in DILLER:
                    try:
                        s = open(self.dosya(L, x['slug']), encoding='utf-8').read(20000)
                    except OSError:
                        continue
                    m = re.search(r'<div class="crumb"><a href="[^"]*">[^<]*</a> › ([^<]*?) › <a href="[^"]*gezilecek/([^"]+)\.html">', s)
                    if m:
                        reg[x['region']][L] = m.group(1); ils[x['city']] = m.group(2)
            self._bolge, self._ilslug = dict(reg), ils
        return self._bolge

    def ilslug(self, il):
        self.bolgeler()
        if il in self._ilslug:
            return self._ilslug[il]
        t = il.lower().translate(str.maketrans('çğıöşüâîû', 'cgiosuaiu')).replace('i̇', 'i')
        return re.sub(r'[^a-z0-9]+', '-', t).strip('-')

    def kayit(self, sid):
        """Sitede zaten olan bir yerin kaydı (kalıp ve test için)."""
        x = dict(self.by[sid]); c = self.cat.get(sid)
        kon = c[2] if c else x['city']
        x['konum'] = kon.rsplit('/', 1)[0] if '/' in kon else kon
        x['donem'] = c[4] if c else ''
        x['durum'] = c[5] if c else ''
        x['texts'] = self.texts.get(sid, {})
        x['z'] = self.texts.get('Z' + sid)
        return x

    def ad(self, x, L):
        return x['name'] if L == 'tr' else (x.get('n') or {}).get(L, x['name'])

    def il(self, x, L):
        return x['city'] if L == 'tr' else (x.get('c') or {}).get(L, x['city'])

    def bolge(self, x, L):
        return self.bolgeler().get(x['region'], {}).get(L, x['region'])

    def yakin(self, x, n=6):
        a = (x['lat'], x['lng'])
        r = [(km(a, (y['lat'], y['lng'])), y) for y in self.data if y['sid'] != x['sid'] and y.get('lat') is not None]
        r.sort(key=lambda t: t[0])
        return r[:n]

    # ---- kalıp seçimi ----
    def kalip_sec(self, x, haric=()):
        def puan(y):
            s = 0
            s += 8 if y.get('sub') == x.get('sub') else 0
            s += 6 if y['type'] == x['type'] else 0
            s += 4 if bool(y.get('img')) == bool(x.get('img')) else 0
            s += 4 if (y['region'] == 'KKTC') == (x['region'] == 'KKTC') else 0
            c = self.cat.get(y['sid']); s += 2 if c and c[5] == x.get('durum', '') else 0
            s += 1 if y['sid'].startswith('Y1') and len(y['sid']) >= 5 else 0  # güncel sayfa yapısı
            s += 2 if y['region'] == x['region'] else 0
            return s
        oz = self.ozellik()
        aday = [y for y in self.data if y['sid'] != x['sid'] and y['sid'] not in haric and not oz.get(y['sid'], {}).get('ozel', True)
                and all(os.path.exists(self.dosya(L, y['slug'])) for L in DILLER)]
        aday.sort(key=lambda y: (-puan(y), y['sid']))
        return aday[0]['sid']

    # ---- sayfa üretimi ----
    def _degis(self, s, eslem):
        """Tek geçişte çoklu değiştirme (en uzun anahtar önce)."""
        eslem = {k: v for k, v in eslem.items() if k and k != v}
        if not eslem:
            return s, {}
        anah = sorted(eslem, key=len, reverse=True)
        rx = re.compile('|'.join(re.escape(k) for k in anah))
        say = collections.Counter()
        def f(m):
            say[m.group(0)] += 1
            return eslem[m.group(0)]
        return rx.sub(f, s), say

    def _varyant(self, eslem, a, b, tr):
        """a -> b eşlemesine kaçışlı ve hecelenmiş biçimleri de ekle."""
        if not a or a == b:
            return
        for f in ([lambda z: z, esc] + ([lambda z: hecele(z), lambda z: esc(hecele(z)), lambda z: hecele(esc(z))] if tr else [])):
            eslem.setdefault(f(a), f(b))

    def sayfa(self, x, L, ksid, kalip=None):
        k = self.kayit(ksid)
        s = kalip if kalip is not None else open(self.dosya(L, k['slug']), encoding='utf-8').read()
        self._kalip_sayfa = s
        tr = L == 'tr'
        metin = x['texts'].get(L) or ''
        kmetin = k['texts'].get(L) or ''
        # 1) yeniden üretilen bloklar (önce: değiştirme bu bloklara dokunmasın diye yer tutucu)
        tut = {}
        def koy(ad, deger):
            tut[f'\x00{ad}\x00'] = deger
            return f'\x00{ad}\x00'
        # açıklamalar
        kd, yd = kisalt(kmetin), kisalt(metin)
        s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + koy('desc', esc(yd)) + m.group(2), s, count=1)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + koy('ogdesc', esc(yd)) + m.group(2), s, count=1)
        # öykü metni
        s = re.sub(r'(<p class="story" id="story" lang="[^"]*">)(.*?)(</p>)',
                   lambda m: m.group(1) + koy('story', esc(hecele(metin)) if tr else esc(metin)) + m.group(3), s, count=1, flags=re.S)
        # KV_TEXT
        s = re.sub(r'window\.KV_TEXT=\{.*?\};', lambda m: koy('kvt', 'window.KV_TEXT=' + json.dumps({L: metin}, ensure_ascii=False) + ';'), s, count=1, flags=re.S)
        # ses dosyaları
        def sesdegis(m):
            dil, zs = m.group(1), m.group(2)
            if zs:
                zt = (x.get('z') or {}).get(dil)
                return f'ses/{dil}/' + (mp3ad('Z' + x['sid'], zt) if zt else f"Z{x['sid']}-00000000.mp3")
            t = x['texts'].get(dil)
            return f'ses/{dil}/' + (mp3ad(x['sid'], t) if t else f"{x['sid']}-00000000.mp3")
        s = re.sub(r'ses/(\w+)/(Z?)' + re.escape(k['sid']) + r'-[0-9a-f]{8}\.mp3', lambda m: koy('mp3' + str(len(tut)), sesdegis(m)), s)
        # yakındaki yerler: kartlar ve SSS cevabı
        ky, yy = self.yakin(k), self.yakin(x)
        mb = re.search(r'<span class="pc-b"><b>[^<]*</b><span>[^<]* · ~\d+ ([^<]*)</span>', s)
        birim = mb.group(1) if mb else 'km'
        def liste(yk):
            return ', '.join(f'{self.ad(y, L)} (~{max(1, round(d))} {birim})' for d, y in yk[:3])
        for a, b in [(liste(ky), liste(yy))]:
            for f in ([lambda z: z, esc] + ([lambda z: esc(hecele(z)), hecele] if tr else [])):
                if f(a) in s:
                    s = s.replace(f(a), koy('yk' + str(len(tut)), f(b)))
        kok = '../' if tr else '../../'
        mb = re.search(r'<span class="pc-b"><b>[^<]*</b><span>[^<]* · ~\d+ ([^<]*)</span>', s)
        birim = mb.group(1) if mb else 'km'
        def kart(d, y):
            img = f'<img loading="lazy" src="{kok}{y["img"]}" alt="" width="320" height="200">' if y.get('img') else '<span class="noimg"></span>'
            return (f'<a class="pcard" href="{y["slug"]}.html">{img}<span class="pc-b"><b>{esc(self.ad(y, L))}</b>'
                    f'<span>{esc(self.il(y, L))} · ~{round(d)} {birim}</span></span></a>')
        s = re.sub(r'(<section class="rel"><h2>[^<]*</h2><div class="cards">)(.*?)(</div></section>)',
                   lambda m: m.group(1) + koy('rel', ''.join(kart(d, y) for d, y in yy)) + m.group(3), s, count=1, flags=re.S)
        # yarışma
        s = re.sub(r'<section class="box quiz yq".*?</section>', lambda m: koy('quiz', self.yarisma(m.group(0), x, k, L)), s, count=1, flags=re.S)
        # zaman kutusu
        if x.get('z') and '<section class="box zbox"' in s:
            s = re.sub(r'<section class="box zbox".*?</section>', lambda m: koy('zaman', self.zaman(m.group(0), x, k, L)), s, count=1, flags=re.S)
        elif not x.get('z') and k['sid'] != x['sid']:
            s = re.sub(r'<section class="box zbox" id="zaman">.*?</section>\s*', '', s, count=1, flags=re.S)  # başka yerin zaman kutusu taşınmaz
        # dış bağlantı sorguları
        def q(t):
            return urllib.parse.quote(t, safe='')
        s = s.replace('q=' + q(f"{k['name']} {k['city']}") + '&', 'q=' + koy('gyg', q(f"{x['name']} {x['city']}")) + '&')
        kq = q(k['konum'] + ', ' + self.il(k, L)).replace('%2F', '/')
        s = re.sub(r'(maps/search/\?api=1&amp;query=[^"]*?%20)' + re.escape(kq) + '"',
                   lambda m: m.group(1) + koy('hq' + str(len(tut)), q(x['konum'] + ', ' + self.il(x, L)).replace('%2F', '/')) + '"', s)
        # JSON-LD açıklaması
        s = s.replace(json.dumps(kd, ensure_ascii=False)[1:-1], koy('ldd', json.dumps(yd, ensure_ascii=False)[1:-1]))
        # 2) değer değiştirme
        e = {}
        for a, b in [(self.ad(k, L), self.ad(x, L)), (k['name'], x['name'])]:
            self._varyant(e, a, b, tr)
        self._varyant(e, f"{k['konum']}, {self.il(k, L)}", f"{x['konum']}, {self.il(x, L)}", tr)
        self._varyant(e, k['konum'], x['konum'], tr)
        if k['type'] != x['type']:
            tt = self.turetiket()
            self._varyant(e, tt.get(k['type'], {}).get(L, k['type']), tt.get(x['type'], {}).get(L, x['type']), tr)
            self._varyant(e, f'data-t="{k["type"]}"', f'data-t="{x["type"]}"', False)
        self._varyant(e, self.donem(k, L, s), self.donem(x, L), tr)
        e[f'"addressRegion": "{k["city"]}"'] = f'"addressRegion": "{x["city"]}"'
        e[k['slug']] = x['slug']
        if tr:
            e.setdefault(hecele(k['slug']), hecele(x['slug']))
        e[f'gezilecek/{self.ilslug(k["city"])}.html'] = f'gezilecek/{self.ilslug(x["city"])}.html'
        for a, b in [(f'{k["lat"]:.5f}', f'{x["lat"]:.5f}'), (f'{k["lng"]:.5f}', f'{x["lng"]:.5f}')]:
            e[a] = b
        e[json.dumps(k['lat'])] = json.dumps(x['lat']); e[json.dumps(k['lng'])] = json.dumps(x['lng'])
        s, say = self._degis(s, e)
        # SID (sınırlı)
        s = re.sub(r'(?<![A-Za-z0-9])' + re.escape(k['sid']) + r'(?![0-9])', x['sid'], s)
        # il ve bölge: yalnız bilinen yerlerde
        parca = re.split(r'(<script(?! type="application/ld\+json")\b.*?</script>)', s, flags=re.S)
        for i in range(0, len(parca), 2):
            for a, b in [(self.il(k, L), self.il(x, L)), (self.bolge(k, L), self.bolge(x, L))]:
                if a == b:
                    continue
                for f in ([lambda z: z, esc] + ([hecele, lambda z: esc(hecele(z))] if tr else [])):
                    parca[i] = re.sub(r'(?<=[ >(（,，、:·"])' + re.escape(f(a)) + r'(?=[<)）,.，。、 ·\]"])', f(b), parca[i])
        s = ''.join(parca)
        uz, ks, sinir = BASLIK_EK[L]
        bas = f"{self.ad(x, L)}, {self.il(x, L)}"
        bsl = bas + ' – ' + (uz if len(bas) + 3 + len(uz) <= sinir else ks)
        if len(bsl) + len(' | Kültür Varlıkları') <= 65:
            bsl += ' | Kültür Varlıkları'
        s = re.sub(r'<title>[^<]*</title>', lambda m: f'<title>{esc(bsl)}</title>', s, count=1)
        s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{esc(bsl)}">', s, count=1)
        if self.ad(x, L) == x['name']:
            s = s.replace(f'content="{esc(x["name"])}, {esc(x["name"])}, ', f'content="{esc(x["name"])}, ', 1)
        while '\x00' in s:
            for kk, v in tut.items():
                s = s.replace(kk, v)
        s = self.ozel_bolumler(s, x, k, L)
        if tr:
            s = self.tr_hecele(s)
        return s

    def ozel_bolumler(self, s, x, k, L):
        tr = L == 'tr'
        oz = self.ozellik()
        ko = oz.get(k['sid'], {})
        # 1) Ne zaman gidilir? (bölge + tür)
        o = self.ornek(lambda y, z: y['region'] == x['region'] and y['type'] == x['type'], haric=(x['sid'],))
        if o and oz[o]['ne_zaman'] != ko.get('ne_zaman'):
            s = self.bolum_aktar(s, L, r'<section class="box whenbox">.*?</section>', o, x)
        # 2) Ders konuları (tür + dönem)
        xm = x.get('mfd')
        if xm is None:
            for kosul in (lambda y: y['type'] == x['type'] and self.cat.get(y['sid'], [''] * 8)[4] == x.get('donem'),
                          lambda y: self.cat.get(y['sid'], [''] * 8)[4] == x.get('donem'),
                          lambda y: y['type'] == x['type'] and self.cat.get(y['sid'], [''] * 8)[4].split(' (')[0] == (x.get('donem') or '').split(' (')[0]):
                say = collections.Counter(oz[y['sid']]['mfd'] for y in self.data if y['sid'] != x['sid'] and y['sid'] in oz and kosul(y))
                if say:
                    xm = say.most_common(1)[0][0]; break
        o = self.ornek(lambda y, z: z['mfd'] == tuple(xm), haric=(x['sid'],)) if xm else None
        if o and oz[o]['mfd'] != ko.get('mfd') and oz[o]['mfd'] and ko.get('mfd'):
            s = self.bolum_aktar(s, L, r'<details class="mfd">.*?</details>', o, x)
        # 3) MüzeKart / giriş
        xg = x.get('giris') or oz.get(x['sid'], {}).get('giris')
        if xg and xg != ko.get('giris') and ko.get('giris') not in (None, 'yok'):
            o = self.ornek(lambda y, z: z['giris'] == xg and y['type'] == x['type'], haric=(x['sid'],)) or self.ornek(lambda y, z: z['giris'] == xg, haric=(x['sid'],))
            if o:
                def cevap(sayfa):
                    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', sayfa, re.S).group(1))
                    faq = next(t for t in ld if t.get('@type') == 'FAQPage')
                    return faq['mainEntity'][2]['acceptedAnswer']['text']
                a = cevap(s); b = cevap(open(self.dosya(L, self.by[o]['slug']), encoding='utf-8').read())
                s = s.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
                for f in [esc] + ([lambda z: esc(hecele(z))] if tr else []):
                    s = s.replace(f(a), f(b))
        # 4) JSON-LD: sameAs, ücretsiz giriş, özgün ad
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
        ld = json.loads(m.group(2)); a0 = ld[0]
        a0['description'] = kisalt(x['texts'].get(L) or '')
        lt = oz.get(k['sid'], {}).get('ldtip')
        say = collections.Counter(json.dumps(z.get('ldtip')) for y in self.data if y.get('sub') == x.get('sub') and (z := oz.get(y['sid'])) and z.get('ldtip'))
        if say:
            a0['@type'] = json.loads(say.most_common(1)[0][0])
        qid = x.get('qid', oz.get(x['sid'], {}).get('qid'))
        if 'sameAs' in a0:
            ss = a0['sameAs'] if isinstance(a0['sameAs'], list) else [a0['sameAs']]
            ss = [u for u in ss if 'wikidata.org' not in u] + ([f'https://www.wikidata.org/wiki/{qid}'] if qid else [])
            ss = [u for u in ss if self.by.get(k['sid'], {}).get('slug', '#') not in u]
            if ss:
                a0['sameAs'] = ss if isinstance(a0['sameAs'], list) or len(ss) > 1 else ss[0]
            else:
                del a0['sameAs']
        if xg == 'ibadet':
            if 'isAccessibleForFree' not in a0:
                ks = list(a0.items()); i = [kk for kk, _ in ks].index('geo') if 'geo' in a0 else len(ks)
                a0.clear(); a0.update(ks[:i] + [('isAccessibleForFree', True)] + ks[i:])
        elif xg:
            a0.pop('isAccessibleForFree', None)
        ozgun = self.ad(x, L) != x['name']
        if not tr:
            if ozgun and 'alternateName' not in a0:
                ks = list(a0.items()); i = [kk for kk, _ in ks].index('name') + 1
                a0.clear(); a0.update(ks[:i] + [('alternateName', x['name'])] + ks[i:])
            elif not ozgun:
                a0.pop('alternateName', None)
            if ozgun and '<p class="orig"' not in s:
                s = re.sub(r'(<h1>[^<]*</h1>)', lambda mm: mm.group(1) + f'<p class="orig" lang="tr" dir="ltr">{esc(x["name"])}</p>', s, count=1)
            elif not ozgun:
                s = re.sub(r'<p class="orig" lang="tr" dir="ltr">[^<]*</p>', '', s, count=1)
        s = s[:m.start(2)] + json.dumps(ld, ensure_ascii=False) + s[m.end(2):]
        return s

    def tr_hecele(self, s):
        """Gövdedeki <p> öğelerinin metin düğümlerini yeniden hecele (yumuşak tire)."""
        bas, gov = s.split('<body', 1)
        def p(m):
            ic = re.sub(r'>([^<]+)<', lambda n: '>' + hecele(n.group(1).replace(SHY, '')) + '<', '>' + m.group(2) + '<')[1:-1]
            return m.group(1) + ic + m.group(3)
        parca = re.split(r'(<script\b.*?</script>|<svg\b.*?</svg>)', gov, flags=re.S)
        for i in range(0, len(parca), 2):
            parca[i] = re.sub(r'(<p\b[^>]*>)(.*?)(</p>)', p, parca[i], flags=re.S)
        return bas + '<body' + ''.join(parca)

    def donem_harita(self):
        """TR dönem adı -> {dil: çeviri} (sayfalardaki 'Dönem' bilgisinden)."""
        if getattr(self, '_don', None) is None:
            h = collections.defaultdict(dict)
            for x in self.data:
                c = self.cat.get(x['sid'])
                if not c or not c[4]:
                    continue
                for L in DILLER[1:]:
                    try:
                        s = open(self.dosya(L, x['slug']), encoding='utf-8').read(40000)
                    except OSError:
                        continue
                    m = re.search(r'<div class="facts">.*?<span class="fact"><b>[^<]*</b> ([^<]*)</span></div>', s, re.S)
                    if m:
                        v = html.unescape(m.group(1))
                        if v != c[4]:
                            h[c[4]][L] = v
            self._don = dict(h)
        return self._don

    def donem(self, x, L, sayfa=None):
        """Bir yerin dönem adının L dilindeki karşılığı; yoksa Türkçesi."""
        if L == 'tr' or not x.get('donem'):
            return x.get('donem', '')
        if sayfa is not None:
            m = re.search(r'<div class="facts">.*?<span class="fact"><b>[^<]*</b> ([^<]*)</span></div>', sayfa, re.S)
            if m:
                return html.unescape(m.group(1))
        if x.get('donem_c', {}).get(L):
            return x['donem_c'][L]
        h = self.donem_harita()
        if x['donem'] in h and L in h[x['donem']]:
            return h[x['donem']][L]
        m = re.match(r'(.*?) (\(.*\))$', x['donem'])
        if m:
            for tr_, d in h.items():
                mm = re.match(r'(.*?) (\(.*\))$', tr_)
                if mm and mm.group(1) == m.group(1) and L in d:
                    md = re.match(r'(.*?) (\(.*\))$', d[L])
                    if md:
                        return md.group(1) + ' ' + m.group(2)
        return x['donem']

    # ---- yarışma ----
    def turetiket(self):
        """Tür adlarının dillere göre karşılığı (sayfa üst satırından)."""
        if getattr(self, '_tur', None) is None:
            t = collections.defaultdict(dict)
            for x in self.data:
                if x['type'] in t and len(t[x['type']]) == 8:
                    continue
                for L in DILLER:
                    try:
                        s = open(self.dosya(L, x['slug']), encoding='utf-8').read(30000)
                    except OSError:
                        continue
                    m = re.search(r'<div class="eyebrow">([^<]*?) · ', s)
                    if m:
                        t[x['type']][L] = html.unescape(m.group(1))
            self._tur = dict(t)
        return self._tur

    def yarisma(self, blok, x, k, L):
        tr = L == 'tr'
        rng = random.Random(x['sid'] + L)
        tur = self.turetiket()
        def tl(y): return tur.get(y['type'], {}).get(L, y['type'])
        iller = sorted({self.il(y, L) for y in self.data if y['region'] != 'KKTC'})
        bolgeler = sorted({self.bolge(y, L) for y in self.data if y['region'] != 'KKTC'})
        donemler = sorted({c[4] for c in self.cat.values() if c[4] and len(c[4]) < 40}) if tr else \
            sorted({d[L] for d in self.donem_harita().values() if L in d and len(d[L]) < 50})
        kdon = self.donem(k, L, self._kalip_sayfa)
        turler = sorted({v.get(L) for v in tur.values() if v.get(L)})
        yk = self.yakin(x, 1)[0][1]
        uzak = [y for y in self.data if km((x['lat'], x['lng']), (y['lat'], y['lng'])) > 150]
        def secenek(dogru, havuz):
            h = [z for z in havuz if z != dogru]
            o = rng.sample(h, 3) + [dogru]
            rng.shuffle(o)
            return o, o.index(dogru)
        kad = [self.ad(k, L), k['name']]
        def soru_degis(t):
            for a in kad:
                for f in ([lambda z: z, esc] + ([lambda z: esc(hecele(z)), hecele] if tr else [])):
                    t = t.replace(f(a), f(self.ad(x, L)))
            return t
        def qq(m):
            a, no, soru, opts = int(m.group(1)), m.group(2), m.group(3), m.group(4)
            ol = [html.unescape(o) for o in re.findall(r'<button type="button" class="qo" data-i="\d">(.*?)</button>', opts)]
            dogru = ol[a] if a < len(ol) else ''
            if dogru == self.il(k, L):
                o, i = secenek(self.il(x, L), iller)
            elif dogru == self.bolge(k, L):
                o, i = secenek(self.bolge(x, L), bolgeler)
            elif dogru == kdon:
                if L != 'tr' and self.donem(x, L) == x['donem']:
                    return ''
                o, i = secenek(self.donem(x, L), donemler)
            elif dogru == tl(k):
                o, i = secenek(tl(x), turler)
            else:
                o, i = secenek(self.ad(yk, L), [self.ad(y, L) for y in rng.sample(uzak, 12)])
            bt = ''.join(f'<button type="button" class="qo" data-i="{j}">{esc(z)}</button>' for j, z in enumerate(o))
            return f'<div class="qq" data-a="{i}"><p><b>{no}.</b> {soru_degis(soru)}</p><div class="qopts">{bt}</div></div>'
        donem_var = [False]
        def qq2(m):
            r = qq(m)
            if r and m.group(4) and kdon and html.unescape(re.findall(r'<button type="button" class="qo" data-i="\d">(.*?)</button>', m.group(4))[int(m.group(1))]) == kdon:
                donem_var[0] = True
            return r
        blok = re.sub(r'<div class="qq" data-a="(\d)"><p><b>(\d+)\.</b> (.*?)</p><div class="qopts">(.*?)</div></div>', qq2, blok, flags=re.S)
        if not donem_var[0] and x.get('donem') and (tr or self.donem(x, L) != x['donem']):
            o, i = secenek(self.donem(x, L), donemler)
            sor = DONEM_SORU[L].format(ad=self.ad(x, L))
            bt = ''.join(f'<button type="button" class="qo" data-i="{j}">{esc(z)}</button>' for j, z in enumerate(o))
            yeni = f'<div class="qq" data-a="{i}"><p><b>3.</b> {esc(hecele(sor)) if tr else esc(sor)}</p><div class="qopts">{bt}</div></div>'
            qs = list(re.finditer(r'<div class="qq" data-a="\d">.*?</div></div>', blok, flags=re.S))
            if len(qs) >= 2:
                blok = blok[:qs[1].end()] + yeni + blok[qs[1].end():]
        no = iter(range(1, 20))
        blok = re.sub(r'(<div class="qq" data-a="\d"><p><b>)\d+(\.</b>)', lambda m: m.group(1) + str(next(no)) + m.group(2), blok)
        return re.sub(r'data-sid="[^"]*"', f'data-sid="{x["sid"]}"', blok, count=1)

    # ---- zaman kutusu ----
    def zaman(self, blok, x, k, L):
        tr = L == 'tr'
        zs = x.get('zs')
        if not zs:
            return blok if k['sid'] == x['sid'] else ''  # başka yerin kalıbından gelen zaman kutusu taşınmaz
        tt, te, ft, fe, st, se = zs
        baslik, olgu, oyku = (tt, ft, st) if tr else (te, fe, se)
        h = (lambda z: esc(hecele(z))) if tr else esc
        govde = ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>' for a, b in olgu)
        blok = re.sub(r'(<table class="ztbl"><thead>.*?</thead><tbody>).*?(</tbody></table>)', lambda m: m.group(1) + govde + m.group(2), blok, count=1, flags=re.S)
        blok = re.sub(r'(</table><h3>).*?(</h3>)', lambda m: m.group(1) + esc(baslik) + m.group(2), blok, count=1, flags=re.S)
        blok = re.sub(r'(<div class="zstory">).*?(</div>)', lambda m: m.group(1) + ''.join(f'<p class="story">{h(c)}</p>' for c in oyku) + m.group(2), blok, count=1, flags=re.S)
        blok = blok.replace(f'data-zsid="Z{k["sid"]}"', f'data-zsid="Z{x["sid"]}"')
        cz = self.zaman_cizim(x, L, blok)
        if cz:
            blok = re.sub(r'(<div class="zgrid[^"]*"[^>]*>).*?(</div><table class="ztbl">)', lambda m: m.group(1) + cz + m.group(2), blok, count=1, flags=re.S)
        elif cz == '':
            blok = re.sub(r'<div class="zgrid[^"]*"[^>]*>.*?</div>(<table class="ztbl">)', r'\1', blok, count=1, flags=re.S)
        return blok

    def zaman_cizim(self, x, L, blok):
        """Coğrafya verisi varsa üç çizim (cizim.py); yoksa çizim alanı kaldırılır."""
        cog = x.get('cog')
        if not cog:
            return ''
        import cizim
        return cizim.cizimler(cog, x['sid'], self.ad(x, L), L, x.get('type'))

    # ---- örnek sayfalardan alınan bölümler ----
    GIRIS = [('liste_disi', 'Bu alan Bakanlığın biletli'), ('bakanlik', 'Bakanlığa bağlı müze'), ('duzensiz', 'Bu alan ziyarete düzenlenmiş'),
             ('ibadet', 'İbadet yeri'), ('kurum', 'Bu yer başka bir kurum'), ('kktc', "KKTC'deki yerler"), ('ozel', 'Özel müze')]

    def ozellik(self):
        """Her yerin Türkçe sayfasından: giriş sınıfı, ders konuları, 'ne zaman' kutusu, özel bölümler."""
        if getattr(self, '_oz', None) is None:
            oz = {}
            for x in self.data:
                try:
                    s = open(self.dosya('tr', x['slug']), encoding='utf-8').read()
                except OSError:
                    continue
                m = re.search(r'için MüzeKart geçerli mi\?", "acceptedAnswer": \{"@type": "Answer", "text": "([^"]*)"', s)
                g = 'yok'
                if m:
                    g = next((kod for kod, bas in self.GIRIS if m.group(1).startswith(bas)), 'diger')
                i = s.find('<section class="box whenbox">'); j = s.find('</section>', i)
                oz[x['sid']] = dict(giris=g, mfd=tuple(re.findall(r'mufredat\.html#([\w-]+)', s)),
                                    ne_zaman=hashlib.md5(s[i:j].replace(SHY, '').replace(x['name'], '').encode()).hexdigest()[:8],
                                    ldtip=(json.loads(mm.group(1))[0].get('@type') if (mm := re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)) else None),
                                    ozel=('id="kazi"' in s) or ('class="acch"' in s) or ('id="kazi-' in s),
                                    qid=(re.search(r'"sameAs": \[?"https://www\.wikidata\.org/wiki/(Q\d+)"', s) or [None, None])[1])
            self._oz = oz
        return self._oz

    def ornek(self, kosul, haric=()):
        for y in sorted(self.data, key=lambda y: (not (y['sid'].startswith('Y1') and len(y['sid']) == 5), y['sid'])):
            if y['sid'] in haric or y['sid'] not in self.ozellik():
                continue
            if kosul(y, self._oz[y['sid']]):
                return y['sid']
        return None

    def _bolum(self, s, rx):
        m = re.search(rx, s, re.S)
        return m.group(0) if m else None

    def bolum_aktar(self, s, L, rx, osid, x):
        """s'deki rx bölümünü, osid örnek yerinin L sayfasındaki aynı bölümle değiştir (ad ve yer değerleri uyarlanır)."""
        if not osid:
            return s
        o = self.kayit(osid)
        os_ = open(self.dosya(L, o['slug']), encoding='utf-8').read()
        b = self._bolum(os_, rx)
        a = self._bolum(s, rx)
        if not b or not a:
            return s
        e = {}
        for p, q in [(self.ad(o, L), self.ad(x, L)), (o['name'], x['name'])]:
            self._varyant(e, p, q, L == 'tr')
        b, _ = self._degis(b, e)
        return s.replace(a, b, 1)

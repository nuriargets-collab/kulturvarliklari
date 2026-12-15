#!/usr/bin/env python3
"""Yeni yerleri siteye ekler: veri dosyaları, yer sayfaları (8 dil), il sayfaları, ana sayfa listeleri,
zaman çizelgesi, oyun, KKTC derlemesi, site haritaları, komşu sayfaların 'yakındaki yerler' bölümü, paylaşım kartı.

Girdi kaydı (dict):
  sid, slug, name, city, region, type, sub, lat, lng, img (None ya da 'img/<SID>.jpg'),
  n{dil: ad}, konum, donem, kod (ACIK/MRK/KORUMA/IBADET/DIGER/KKTC/OZEL/DOGA...), qid (isteğe bağlı),
  texts{tr,en,de,zh,hi,es,ar,ja}, zs=(baslik_tr, baslik_en, olgular_tr, olgular_en, oyku_tr, oyku_en),
  kunye={a,l,p} (fotoğraf varsa), cog (coğrafya verisi, isteğe bağlı)
"""
import os, re, json, html, math, collections, datetime
from yer_ekle import Site, DILLER, esc, kisalt, km
from heceler import hecele

KOD_GIRIS = {'ACIK': 'liste_disi', 'MRK': 'bakanlik', 'KORUMA': 'duzensiz', 'IBADET': 'ibadet', 'DIGER': 'kurum',
             'KKTC': 'kktc', 'OZEL': 'ozel'}
SITE_URL = 'https://kulturvarliklari.com.tr/'


def ilk_cumle(t):
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    return m.group(1) if m else t


class Ekle:
    def __init__(self, kok, kayitlar, log=print):
        self.kok = kok
        self.S = Site(kok)
        self.K = kayitlar
        self.log = log
        self.bugun = datetime.date.today().isoformat()

    def p(self, *a):
        return os.path.join(self.kok, *a)

    def oku(self, yol):
        return open(self.p(yol), encoding='utf-8').read()

    def yaz(self, yol, s):
        os.makedirs(os.path.dirname(self.p(yol)) or '.', exist_ok=True)
        open(self.p(yol), 'w', encoding='utf-8').write(s)

    def dpre(self, L):
        return '' if L == 'tr' else L + '/'

    # ---------------- 1) veri dosyaları ----------------
    def veri(self):
        S = self.S
        data = json.load(open(self.p('data.json'), encoding='utf-8'))
        texts = json.load(open(self.p('api/texts.json'), encoding='utf-8'))
        met = json.load(open(self.p('metinler.json'), encoding='utf-8'))
        kun = json.load(open(self.p('fotokunye.json'), encoding='utf-8'))
        mevcut = {x['sid'] for x in data}
        cat = self.oku('api/catalog.txt').rstrip('\n').split('\n')
        cog = self.oku('.github/gorsel/cografya.txt').rstrip('\n').split('\n')
        def sade(t):
            t = t.lower().replace('ı', 'i').replace('İ', 'i')
            t = t.translate(str.maketrans('çğöşüâîû', 'cgosuaiu'))
            return re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', t))
        for x in self.K:
            for y in data:
                if y['sid'] == x['sid'] or y['sid'] in x.get('ayri', ()):
                    continue
                if y['slug'] == x['slug'] or (sade(y['name']) == sade(x['name'])) or \
                   (y['city'] == x['city'] and min(len(sade(y['name'])), len(sade(x['name']))) > 6 and
                    (sade(y['name']) in sade(x['name']) or sade(x['name']) in sade(y['name']))):
                    raise SystemExit(f"MÜKERRER: {x['sid']} {x['name']} ~ {y['sid']} {y['name']} ({y['slug']})")
        for x in self.K:
            # il adının diğer dillerdeki karşılığı (aynı ildeki bir yerden)
            ayni = next((y for y in data if y['city'] == x['city'] and y.get('c')), None)
            x['c'] = dict(ayni['c']) if ayni else {L: x['city'] for L in DILLER[1:]}
            g = {'sid': x['sid'], 'slug': x['slug'], 'name': x['name'], 'city': x['city'], 'region': x['region'], 'type': x['type'],
                 'sub': x['sub'], 'img': x.get('img'), 'n': {L: x['n'][L] for L in ['zh', 'hi', 'es', 'ar', 'ja', 'en', 'de'] if L in x['n']},
                 'c': x['c'], 'lat': x['lat'], 'lng': x['lng']}
            if x['sid'] in mevcut:
                data = [g if y['sid'] == x['sid'] else y for y in data]
            else:
                data.append(g)
            texts[x['sid']] = {**{L: x['texts'][L] for L in DILLER if x['texts'].get(L)}, 'name': x['name']}
            if x.get('zs'):
                texts['Z' + x['sid']] = {'tr': ' '.join(x['zs'][4]), 'en': ' '.join(x['zs'][5]), 'name': x['zs'][0]}
            met[x['sid']] = [x['texts'][L] for L in ['tr', 'en', 'de', 'zh', 'hi', 'es', 'ar', 'ja'] if x['texts'].get(L)]
            if x.get('img') and x.get('kunye'):
                kun[x['sid']] = x['kunye']
            cat = [c for c in cat if not c.startswith(x['sid'] + ' | ')]
            cat.append(f"{x['sid']} | {x['name']} | {x['konum']}/{x['city']} | {x['type']} | {x['donem']} |  | {x['lat']:.2f},{x['lng']:.2f} | {kisalt(ilk_cumle(x['texts']['tr']), 145)}")
            cog = [c for c in cog if not c.startswith(x['sid'] + '|')]
            cog.append(f"{x['sid']}|{x['lat']:.5f}|{x['lng']:.5f}|5.0|{x['name']}")
        SK = (',', ':')
        self.yaz('data.json', json.dumps(data, ensure_ascii=False, separators=SK))
        self.yaz('api/texts.json', json.dumps(texts, ensure_ascii=False))
        self.yaz('metinler.json', json.dumps(met, ensure_ascii=False, separators=SK))
        self.yaz('fotokunye.json', json.dumps(kun, ensure_ascii=False, separators=SK))
        self.yaz('api/catalog.txt', '\n'.join(cat) + '\n')
        self.yaz('.github/gorsel/cografya.txt', '\n'.join(cog) + '\n')
        self.S = Site(self.kok)  # yeni verilerle yeniden yükle
        self.log('veri dosyaları güncellendi')


    # ---------------- yardımcılar ----------------
    TR_SIRA = {c: i for i, c in enumerate('0123456789aâbcçdefgğhıiîjklmnoöpqrsştuüûvwxyz')}

    def tr_anahtar(self, s):
        s = s.replace('I', 'ı').replace('İ', 'i').lower()
        return [self.TR_SIRA.get(c, 100 + ord(c)) for c in s]

    def ad_slug(self, slug):
        y = next((y for y in self.S.data if y['slug'] == slug), None)
        return y['name'] if y else slug

    def kart_sirali(self, liste, yeni_kart, yeni_ad):
        """'<a class="pcard" ...>...</a>' dizisine TR alfabe sırasıyla ekle."""
        kartlar = list(re.finditer(r'<a class="pcard" href="[^"]*?yer/([^"/]+)\.html".*?</a>', liste, re.S))
        ya = self.tr_anahtar(yeni_ad)
        for m in kartlar:
            if self.tr_anahtar(self.ad_slug(m.group(1))) > ya:
                return liste[:m.start()] + yeni_kart + liste[m.start():]
        return liste + yeni_kart

    def tur_etiket(self, x, L):
        return self.S.turetiket().get(x['type'], {}).get(L, x['type'])

    def alt_etiket(self, x, L):
        """Alt tür adı (sayfa üst satırının ikinci parçası), aynı alt türden bir sayfadan."""
        if not hasattr(self, '_alt'):
            self._alt = {}
        key = (x.get('sub'), L)
        if key not in self._alt:
            v = None
            for y in self.S.data:
                if y.get('sub') == x.get('sub') and y['sid'] != x['sid']:
                    try:
                        s = open(self.S.dosya(L, y['slug']), encoding='utf-8').read(30000)
                    except OSError:
                        continue
                    m = re.search(r'<div class="eyebrow">[^<]*? · ([^<]*?) · [^<]*</div>', s)
                    if m:
                        v = html.unescape(m.group(1)); break
            self._alt[key] = v or self.tur_etiket(x, L)
        return self._alt[key]

    def img_html(self, x, kok):
        if x.get('img'):
            return f'<img loading="lazy" src="{kok}{x["img"]}" alt="" width="320" height="200">'
        return '<span class="noimg"></span>'

    # ---------------- 2) yer sayfaları + paylaşım kartı ----------------
    def sayfalar(self):
        S = self.S
        for x in self.K:
            rec = dict(S.kayit(x['sid'])); rec.update(x)
            rec['giris'] = KOD_GIRIS.get(x.get('kod'), 'yok' if x.get('kod') in ('DOGA', 'PLAJ', 'KAYAK', 'RAFT', 'AKARSU', 'YURUYUS') else None)
            rec['z'] = {'tr': ' '.join(x['zs'][4]), 'en': ' '.join(x['zs'][5])} if x.get('zs') else None
            k = x.get('kalip') or S.kalip_sec(rec)
            for L in DILLER:
                s = S.sayfa(rec, L, k)
                kok = '../' if L == 'tr' else '../../'
                # olmayan öğretmen kâğıtlarına bağlantı verme
                def pdf(m):
                    return m.group(0) if os.path.exists(self.p('ogretmen', m.group(1))) else ''
                s = re.sub(r'<a class="(?:btn|act)" href="' + re.escape(kok) + r'ogretmen/([^"]+\.pdf)" download>.*?</a>', pdf, s)
                if not x.get('img'):
                    s = s.replace(f'img/hd/{x["sid"]}.jpg', f'img/og/{x["sid"]}.jpg')
                    # görselli kalıptan gelen hero görseli ve fotoğraf künyesini kaldır (görselsiz düzen)
                    s = re.sub(r'<section class="hero hero-place" style="">\s*<img [^>]*>\s*(<a class="fkun"[^>]*>.*?</a>)?\s*',
                               '<section class="hero hero-place" style="background:linear-gradient(135deg,#2a1a12,#8c5a34)">\n', s, count=1, flags=re.S)
                    s = re.sub(r'data-offline="([./]*)img/(?:og/)?' + x['sid'] + r'\.jpg"', r'data-offline="\1"', s)
                self.yaz(f'{self.dpre(L)}yer/{x["slug"]}.html', s)
            if not x.get('img'):
                import ogkart
                ogkart.kart(self.kok, dict(rec), self.p('img/og', x['sid'] + '.jpg'))
            self.log(f'{x["sid"]} {x["name"]}: 8 dilde sayfa (kalıp {k})')

    # ---------------- 3) ana sayfa (TR: JS verisi; diğer diller: kart listesi) ----------------
    def ana_sayfa(self):
        s = self.oku('index.html')
        def ekle_obj(s, ad, anahtar, deger):
            m = re.search(r'const ' + ad + r'\s*=\s*\{', s)
            if not m:
                return s
            i = m.end() - 1
            obj, son = json.JSONDecoder().raw_decode(s[i:])
            obj[anahtar] = deger
            return s[:i] + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + s[i + son:]
        for x in self.K:
            m = re.search(r'const CATALOG\s*=\s*', s); i = m.end()
            arr, son = json.JSONDecoder().raw_decode(s[i:])
            arr = [r for r in arr if r[4] != x['sid']] + [[x['name'], x['city'], x['region'], x['type'], x['sid'], x.get('kod', 'ACIK'), x['sub']]]
            s = s[:i] + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + s[i + son:]
            s = ekle_obj(s, 'TEXTS', x['sid'], {'d': x['konum'], 'p': x['donem'], 's': ilk_cumle(x['texts']['tr'])})
            s = ekle_obj(s, 'SLUGS', x['sid'], x['slug'])
            s = ekle_obj(s, 'GEO', x['sid'], [round(x['lat'], 4), round(x['lng'], 4)])
            if x.get('img'):
                s = ekle_obj(s, 'HASIMG', x['sid'], 1)
                m = re.search(r'const HD\s*=\s*new Set\(', s); i = m.end()
                arr, son = json.JSONDecoder().raw_decode(s[i:])
                arr = sorted(set(arr) | {x['sid'], x['sid'] + '.'})
                s = s[:i] + json.dumps(arr, ensure_ascii=False) + s[i + son:]
        self.yaz('index.html', s)
        for L in DILLER[1:]:
            yol = f'{L}/index.html'; s = self.oku(yol)
            for x in self.K:
                if f'href="yer/{x["slug"]}.html"' in s:
                    continue
                ornek = re.search(r'<a class="pcard" href="yer/[^"]+" data-s="[^"]*" data-r="[^"]*" data-t="' + re.escape(x['type']) + r'" data-g="([^"]*)"', s)
                g = ornek.group(1) if ornek else x['type']
                ds = ' '.join([self.S.ad(x, L), x['name'], self.S.il(x, L), x['city'], x['konum'], self.S.bolge(x, L),
                               f'{self.tur_etiket(x, L)} · {self.alt_etiket(x, L)}', self.S.donem(x, L), ilk_cumle(x['texts'].get(L) or x['texts']['en'])])
                kart = (f'<a class="pcard" href="yer/{x["slug"]}.html" data-s="{esc(ds)}" data-r="{esc(x["region"])}" data-t="{esc(x["type"])}" '
                        f'data-g="{esc(g)}" data-u="{esc(x["sub"])}">{self.img_html(x, "../")}<span class="pc-b"><b>{esc(self.S.ad(x, L))}</b>'
                        f'<span>{esc(self.S.il(x, L))} · {esc(self.alt_etiket(x, L))}</span></span></a>')
                m = re.search(r'<div class="cards xgrid">', s)
                if m:
                    son = s.find('</div>', m.end())
                    s = s[:m.end()] + self.kart_sirali(s[m.end():son], kart, x['name']) + s[son:]
                    s = re.sub(r'(<b id="xcount">)(\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1), s, count=1)
                    for v in (f'g:{x["type"]}', f's:{x["sub"]}'):
                        s = re.sub(r'(<option value="' + re.escape(esc(v)) + r'">[^<]*\()(\d+)(\)</option>)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1) + mm.group(3), s, count=1)
            self.yaz(yol, s)
        self.log('ana sayfalar güncellendi')

    # ---------------- 4) il sayfaları ----------------
    def il_sayfalari(self):
        S = self.S
        for x in self.K:
            il = S.ilslug(x['city'])
            for L in DILLER:
                yol = f'{self.dpre(L)}gezilecek/{il}.html'
                if not os.path.exists(self.p(yol)):
                    self.log(f'  il sayfası yok: {yol}'); continue
                s = self.oku(yol)
                if f'yer/{x["slug"]}.html"' in s:
                    continue
                kok = '../' if L == 'tr' else '../../'
                pre = kok + self.dpre(L)
                href = f'{pre}yer/{x["slug"]}.html'
                kart = f'<a class="pcard" href="{href}">{self.img_html(x, kok)}<span class="pc-b"><b>{esc(S.ad(x, L))}</b><span>{esc(self.tur_etiket(x, L))}</span></span></a>'
                tl = esc(self.tur_etiket(x, L))
                m = re.search(r'(<h3 style="margin:18px 0 10px">' + re.escape(tl) + r' <small style="color:var\(--stone\)">\()(\d+)(\)</small></h3><div class="cards">)(.*?)(</div>)', s, re.S)
                if m:
                    s = s[:m.start()] + m.group(1) + str(int(m.group(2)) + 1) + m.group(3) + m.group(4) + kart + m.group(5) + s[m.end():]
                else:
                    m2 = re.search(r'(<section class="box"><h2>[^<]*\(\d+\)</h2>.*?)(</section>)', s, re.S)
                    if m2:
                        s = s[:m2.end(1)] + f'<h3 style="margin:18px 0 10px">{tl} <small style="color:var(--stone)">(1)</small></h3><div class="cards">{kart}</div>' + s[m2.end(1):]
                # sayılar
                s = re.sub(r'(<section class="box"><h2>[^<(]*\()(\d+)(\)</h2>)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1) + mm.group(3), s, count=1)
                s = re.sub(r'("numberOfItems": )(\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1), s, count=1)
                s = re.sub(r'(<meta name="description" content="(?:[^"\d&]|&#x?\w+;)*?)(\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1), s, count=1)
                s = re.sub(r'(<meta property="og:description" content="(?:[^"\d&]|&#x?\w+;)*?)(\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1), s, count=1)
                s = re.sub(r'(<p class="story lead">(?:[^<\d&]|&#x?\w+;)*?)(\d+)', lambda mm: mm.group(1) + str(int(mm.group(2)) + 1), s, count=1)
                # JSON-LD öğe listesi
                m = re.search(r'("itemListElement": \[)(.*?)(\]\})', s, re.S)
                if m:
                    n = len(re.findall(r'"@type": "ListItem"', m.group(2)))
                    url = SITE_URL + f'{self.dpre(L)}yer/{x["slug"]}.html'
                    yeni = json.dumps({"@type": "ListItem", "position": n + 1, "url": url, "name": S.ad(x, L)}, ensure_ascii=False)
                    s = s[:m.end(2)] + ', ' + yeni + s[m.end(2):]
                # harita noktaları
                m = re.search(r"(<div class=\"minimap\"[^>]*data-pts=')(\[.*?\])(')", s, re.S)
                if m:
                    pts = json.loads(m.group(2)); pts.append([x['lat'], x['lng'], S.ad(x, L), 0, len(pts) + 1])
                    s = s[:m.start(2)] + json.dumps(pts, ensure_ascii=False).replace("'", '&#x27;') + s[m.end(2):]
                # zamanda yolculuk bağlantısı
                if x.get('zs'):
                    zt = x['zs'][0] if L == 'tr' else x['zs'][1]
                    m = re.search(r'(<div class="glinks">.*?)(</div>)', s, re.S)
                    if m and L in ('tr', 'en'):
                        s = s[:m.end(1)] + f'<a href="{href}#zaman"><b>{esc(S.ad(x, L))}</b><span>{esc(zt)}</span></a>' + s[m.end(1):]
                if L == 'tr':
                    s = S.tr_hecele(s)
                self.yaz(yol, s)
        self.log('il sayfaları güncellendi')

    # ---------------- 5) zaman çizelgesi ----------------
    DONEM_CAG = [('prehistorya', r'neolit|kalkolit|paleolit|tarih öncesi|mezolit'), ('tunc', r'tunç|hitit|asur ticaret|bronz'),
                 ('demir', r'demir|urartu|frig|lidya|lid|karia|likya|geç hitit|pers|kimmer'), ('klasik', r'klasik|arkaik|hel+enistik|pers'),
                 ('roma', r'roma'), ('bizans', r'bizans|orta ?çağ|ortaçağ|lüzinyan|venedik|ceneviz|ermeni|kilikya|gürcü|haçlı'),
                 ('selcuklu', r'selçuk|beylik|artuklu|saltuk|mengücek|danişmend|karaman|eretna|ilhanl|akkoyun|karakoyun|eyyubi|memlük'),
                 ('osmanli', r'osmanl|1[5-8]\. ?(yy|yüzyıl)|19\. ?(yy|yüzyıl)'), ('cumhuriyet', r'cumhuriyet|kurtuluş|20\. ?(yy|yüzyıl)|günümüz|çağdaş|modern')]

    def caglar(self, x):
        d = (x.get('donem') or '').lower()
        ayni = [y for y in self.S.data if self.S.cat.get(y['sid'], [''] * 8)[4] == x.get('donem') and y['sid'] != x['sid']]
        if ayni and hasattr(self, '_cag_harita'):
            v = self._cag_harita.get(ayni[0]['slug'])
            if v:
                return v
        return [c for c, rx in self.DONEM_CAG if re.search(rx, d)]

    def zaman_cizelgesi(self):
        S = self.S
        t = self.oku('zaman-cizelgesi.html')
        self._cag_harita = collections.defaultdict(list)
        for m in re.finditer(r'<section class="era" id="era-(\w+)">(.*?)</section>', t, re.S):
            for sl in re.findall(r'href="yer/([^"]+)\.html"', m.group(2)):
                self._cag_harita[sl].append(m.group(1))
        for L in DILLER:
            yol = f'{self.dpre(L)}zaman-cizelgesi.html'; s = self.oku(yol)
            kok = '' if L == 'tr' else '../'
            for x in self.K:
                if f'href="yer/{x["slug"]}.html"' in s:
                    continue
                kart = (f'<a class="pcard" href="yer/{x["slug"]}.html">{self.img_html(x, kok)}<span class="pc-b"><b>{esc(S.ad(x, L))}</b>'
                        f'<span>{esc(S.il(x, L))} · {esc(S.donem(x, L))}</span></span></a>')
                for c in self.caglar(x):
                    m = re.search(r'(<section class="era" id="era-' + c + r'">.*?<div class="dates">[^<]*?)(\d+)([^<]*</div><div class="cards">)(.*?)(</div></section>)', s, re.S)
                    if m:
                        s = s[:m.start(2)] + str(int(m.group(2)) + 1) + m.group(3) + self.kart_sirali(m.group(4), kart, x['name']) + m.group(5) + s[m.end():]
            self.yaz(yol, s)
        self.log('zaman çizelgesi güncellendi')

    # ---------------- 6) oyun (yalnız fotoğraflı yerler) ----------------
    def oyun(self):
        s = self.oku('oyun.html')
        m = re.search(r'\[\["[a-z0-9-]+","[^"]*","[^"]*","[^"]*","img/[^"]*","[^"]*","[^"]*"\]', s)
        if not m:
            return
        i = m.start(); arr, son = json.JSONDecoder().raw_decode(s[i:])
        for x in self.K:
            if x.get('img') and x.get('kunye') and not any(r[0] == x['slug'] for r in arr):
                k = x['kunye']
                arr.append([x['slug'], x['name'], x['city'], x['type'], x['img'], f"{k['a']} · {k['l']}", x['city']])
        arr.sort(key=lambda r: r[0])
        self.yaz('oyun.html', s[:i] + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + s[i + son:])
        self.log('oyun güncellendi')

    # ---------------- 7) site haritaları ----------------
    def site_haritalari(self):
        for L in DILLER:
            yol = f'sitemap-{L}.xml'; s = self.oku(yol)
            ornek = re.search(r'<url><loc>[^<]*/yer/[^<]+</loc>.*?</url>', s, re.S).group(0)
            osl = re.search(r'/yer/([^<]+)\.html</loc>', ornek).group(1)
            for x in self.K:
                if f'/yer/{x["slug"]}.html</loc>' in s:
                    continue
                yeni = ornek.replace(f'/yer/{osl}.html', f'/yer/{x["slug"]}.html')
                yeni = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{self.bugun}</lastmod>', yeni)
                s = s.replace('</urlset>', yeni + '\n</urlset>')
            self.yaz(yol, s)
        s = self.oku('sitemap-gorsel.xml')
        for x in self.K:
            if x.get('img') and f'/yer/{x["slug"]}.html</loc>' not in s:
                ek = ''.join(f'<url><loc>{SITE_URL}{self.dpre(L)}yer/{x["slug"]}.html</loc><image:image><image:loc>{SITE_URL}img/hd/{x["sid"]}.jpg</image:loc></image:image></url>\n' for L in DILLER)
                s = s.replace('</urlset>', ek + '</urlset>')
        self.yaz('sitemap-gorsel.xml', s)
        self.log('site haritaları güncellendi')

    # ---------------- 8) KKTC derlemesi ----------------
    def derleme_kktc(self):
        xs = [x for x in self.K if x['region'] == 'KKTC']
        if not xs:
            return
        yol = 'derleme-kuzey-kibris.html'; s = self.oku(yol)
        for x in xs:
            if f'href="yer/{x["slug"]}.html"' in s:
                continue
            satir = (f'<tr><td><a href="yer/{x["slug"]}.html"><b>{esc(x["name"])}</b></a></td><td>{esc(x["city"])} / {esc(x["konum"])}</td>'
                     f'<td>{esc(x["donem"])}</td><td>{esc(kisalt(x["texts"]["tr"], 155))}</td></tr>')
            m = list(re.finditer(r'<tr><td><a href="yer/[^"]+"><b>.*?</tr>', s, re.S))
            if m:
                s = s[:m[-1].end()] + satir + s[m[-1].end():]
            m = re.search(r'("itemListElement": \[)(.*?)(\]\})', s, re.S)
            if m:
                n = len(re.findall(r'"@type": "ListItem"', m.group(2)))
                yeni = json.dumps({"@type": "ListItem", "position": n + 1, "name": x['name'], "url": SITE_URL + f'yer/{x["slug"]}.html'}, ensure_ascii=False)
                s = s[:m.end(2)] + ', ' + yeni + s[m.end(2):]
        self.yaz(yol, self.S.tr_hecele(s))
        self.log('KKTC derlemesi güncellendi')

    # ---------------- 9) komşu sayfalar ----------------
    def komsular(self):
        """Yeni yer, en yakın 6 yerinden biri olan sayfaların 'Yakındaki yerler' ve SSS cevabını güncelle."""
        S = self.S
        yeni = {x['sid'] for x in self.K}
        etkilenen = set()
        for x in self.K:
            for d, y in S.yakin(x, 40):
                if y['sid'] in yeni:
                    continue
                if any(z['sid'] in yeni for _, z in S.yakin(y, 6)):
                    etkilenen.add(y['sid'])
        for sid in sorted(etkilenen):
            y = S.kayit(sid)
            yy = S.yakin(y)
            for L in DILLER:
                yol = S.dosya(L, y['slug'])
                if not os.path.exists(yol):
                    continue
                s = open(yol, encoding='utf-8').read()
                if L == 'tr':  # <p> içindeki yumuşak tireleri kaldır (sonra yeniden hecelenir)
                    s = re.sub(r'(<p\b[^>]*>)(.*?)(</p>)', lambda m: m.group(1) + m.group(2).replace('\u00ad', '') + m.group(3), s, flags=re.S)
                kok = '../' if L == 'tr' else '../../'
                mb = re.search(r'<span class="pc-b"><b>[^<]*</b><span>[^<]* · ~\d+ ([^<]*)</span>', s)
                birim = mb.group(1) if mb else 'km'
                kartlar = ''.join(
                    f'<a class="pcard" href="{z["slug"]}.html">{self.img_html(z, kok)}<span class="pc-b"><b>{esc(S.ad(z, L))}</b>'
                    f'<span>{esc(S.il(z, L))} · ~{round(d)} {birim}</span></span></a>' for d, z in yy)
                s = re.sub(r'(<section class="rel"><h2>[^<]*</h2><div class="cards">)(.*?)(</div></section>)', lambda m: m.group(1) + kartlar + m.group(3), s, count=1, flags=re.S)
                # SSS: eski 3'lü liste -> yeni
                m = re.search(r'"acceptedAnswer": \{"@type": "Answer", "text": "([^"]*\(~\d+ [^"]*\)[^"]*)"\}', s)
                if m:
                    eski = m.group(1)
                    bas = re.match(r'(.*?[:：]\s*)', eski)
                    son = re.search(r'([.。।]?)$', eski).group(1)
                    if bas:
                        yeni_l = bas.group(1) + ', '.join(f'{S.ad(z, L)} (~{max(1, round(d))} {birim})' for d, z in yy[:3]) + son
                        s = s.replace(eski, yeni_l)
                        s = s.replace(esc(eski), esc(yeni_l))
                if L == 'tr':
                    s = S.tr_hecele(s)
                open(yol, 'w', encoding='utf-8').write(s)
        self.log(f'komşu sayfalar güncellendi: {len(etkilenen)} yer')

    def hepsi(self):
        self.veri()
        self.sayfalar()
        self.ana_sayfa()
        self.il_sayfalari()
        self.zaman_cizelgesi()
        self.oyun()
        self.site_haritalari()
        self.derleme_kktc()
        self.komsular()

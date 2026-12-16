"""Yer sayfaları JSON-LD düzeni (16 Ara 2026, GPT Schema raporu) — 8 dil, her yayında çalışır, tekrar çalıştırmak güvenlidir.
Yer nesnesi (TouristAttraction / Museum / …): fiziksel yer. Kalıcı ortak kimlik: Türkçe adres + '#place' (8 dil aynı).
  inLanguage ve temporalCoverage yer nesnesinden çıkarılır.
WebPage nesnesi (her dilin kendi sayfası): @id = canonical + '#webpage', url = canonical, inLanguage = sayfa dili,
  mainEntity → yer kimliği; temporalCoverage yalnız belirli bir dönem yazıyorsa (Doğal Alan, Çok Dönemli gibi genel etiketler atlanır).
publicAccess: durum.json'da kaydı olan (kapalı / kısmen / belirsiz) yerlerde kaldırılır (geçici kapanışa false yazılmaz); diğerlerinde true.
BreadcrumbList ve FAQPage olduğu gibi kalır; yer nesnesi listenin ilk öğesi olarak kalır (diğer betikler buna dayanır).
Kullanım: python3 .github/scripts/schema_yer.py [dil ...]  (dil verilmezse 8 dil)"""
import json, os, re, glob
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
SITE = 'https://kulturvarliklari.com.tr/'
import sys
LS = sys.argv[1:] or ['tr', 'en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
GENEL = {'Doğal Alan', 'Çok Dönemli', 'Günümüz', 'Doğal', 'Doğa Tarihi', 'Doğal oluşum', 'Jeolojik Dönemler', 'Çağdaş', 'Çağdaş Sanat'}
data = json.load(open('data.json', encoding='utf-8'))
SLUG = {d['slug']: d['sid'] for d in data}
DURUM = json.load(open('durum.json', encoding='utf-8'))
YER_TUR = lambda o: not (isinstance(o.get('@type'), str) and o['@type'] in ('BreadcrumbList', 'FAQPage', 'WebPage'))

# Türkçe dönem değeri (genel mi?) — sid'e göre, diğer diller aynı kararı alır
tr_genel = {}
for f in glob.glob('yer/*.html'):
    t = open(f, encoding='utf-8').read()
    m = LD.search(t)
    if not m or 'http-equiv="refresh"' in t: continue
    j = json.loads(m.group(2)); p = j[0] if isinstance(j, list) else j
    sl = os.path.basename(f)[:-5]
    tc = p.get('temporalCoverage')
    if tc is None:
        for x in (j if isinstance(j, list) else []):
            if isinstance(x, dict) and x.get('@type') == 'WebPage': tc = x.get('temporalCoverage', '__yok__')
    tr_genel[sl] = (tc is None) or (tc == '__yok__') or (str(tc).strip() in GENEL)

degisen = 0; sorun = []
for L in LS:
    for f in sorted(glob.glob(('' if L == 'tr' else L + '/') + 'yer/*.html')):
        t = open(f, encoding='utf-8').read()
        if 'http-equiv="refresh"' in t: continue
        m = LD.search(t)
        if not m: sorun.append(f + ': JSON-LD yok'); continue
        j = json.loads(m.group(2))
        if isinstance(j, dict): j = [j]
        sl = os.path.basename(f)[:-5]
        can = re.search(r'<link rel="canonical" href="([^"]+)"', t)
        can = can.group(1) if can else SITE + ('' if L == 'tr' else L + '/') + 'yer/' + sl + '.html'
        trh = re.search(r'<link rel="alternate" hreflang="tr" href="([^"]+)"', t)
        pid = (trh.group(1) if trh else SITE + 'yer/' + sl + '.html') + '#place'
        p = j[0]
        if not YER_TUR(p): sorun.append(f + ': ilk öğe yer değil'); continue
        wp = next((x for x in j if isinstance(x, dict) and x.get('@type') == 'WebPage'), None)
        tc = p.pop('temporalCoverage', None)
        if tc is None and wp: tc = wp.get('temporalCoverage')
        p.pop('inLanguage', None)
        yeni_p = {'@context': 'https://schema.org'} if '@context' in p else {}
        yeni_p.update({k: v for k, v in p.items() if k != '@context'}); yeni_p['@id'] = pid
        sid = SLUG.get(sl)
        if sid in DURUM: yeni_p.pop('publicAccess', None)
        elif 'publicAccess' not in yeni_p:
            # tekrar açılan yer: geo'dan önceye koy (sıra yalnız okunurluk için)
            yeni_p = {**{k: v for k, v in yeni_p.items() if k != 'geo' and k != '@id'}, 'publicAccess': True, **({'geo': yeni_p['geo']} if 'geo' in yeni_p else {}), '@id': pid}
        w = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': can + '#webpage', 'url': can, 'name': p.get('name', ''), 'inLanguage': L, 'mainEntity': {'@id': pid}}
        if tc and not tr_genel.get(sl, False) and str(tc).strip() not in GENEL: w['temporalCoverage'] = tc
        j2 = [yeni_p] + [x for x in j[1:] if not (isinstance(x, dict) and x.get('@type') == 'WebPage')] + [w]
        s = json.dumps(j2, ensure_ascii=False)
        if s != m.group(2):
            t = t[:m.start(2)] + s + t[m.end(2):]
            open(f, 'w', encoding='utf-8').write(t); degisen += 1
print(f'schema_yer: {degisen} sayfa güncellendi; sorun: {len(sorun)}')
for x in sorun[:20]: print('  ', x)

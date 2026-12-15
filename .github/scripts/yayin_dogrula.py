"""Yayın öncesi zorunlu doğrulama (15 Ara 2026). Üretilen bütün çıktıları aynı katalog sürümüne (data.json) karşı denetler.
Bir sorun bulursa ::error:: yazar ve 1 ile çıkar; yayın iş akışı bu durumda yükleme yapmaz.
Denetlenenler: katalog bütünlüğü, ana sayfa CATALOG/GEO, ara.json ve metin/<dil>.json, 8 dilde yer sayfaları,
dil site haritaları, durum.json ve sayfa uyarı kutuları, Taşın Dili/Suyun İzinde durakları, okul gezisi planlayıcısı."""
import json, os, re, sys, csv
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
oku = lambda p: open(p, encoding='utf-8').read()
DILLER = ['tr', 'en', 'zh', 'hi', 'es', 'ar', 'ja', 'de']
hata = []
def js(t, k):
    i = t.index(k) + len(k)
    while t[i] in ' \n\t': i += 1
    return json.JSONDecoder().raw_decode(t, i)[0]
def h(m): hata.append(m); print('::error::' + m)

D = json.load(open('data.json', encoding='utf-8'))
SID = [r['sid'] for r in D]; SLUG = [r['slug'] for r in D]; N = len(D)
if len(set(SID)) != N: h('data.json: yinelenen kimlik')
if len(set(SLUG)) != N: h('data.json: yinelenen kısa ad')
sids, slugs = set(SID), set(SLUG)

# ana sayfa
x = oku('index.html')
cat = js(x, 'const CATALOG =')
geo = js(x, 'const GEO =')
if {c[4] for c in cat} != sids: h(f'index.html CATALOG ({len(cat)}) katalogla eşleşmiyor ({N})')
if set(geo) != sids: h(f'index.html GEO ({len(geo)}) katalogla eşleşmiyor')

# arama dizini ve dil metinleri
try:
    a = json.load(open('ara.json', encoding='utf-8'))
    if set(a) != sids: h(f'ara.json ({len(a)}) katalogla eşleşmiyor')
except Exception as e: h(f'ara.json okunamadı: {e}')
for d in DILLER:
    try:
        m = json.load(open(f'metin/{d}.json', encoding='utf-8'))
        if set(m) != sids: h(f'metin/{d}.json ({len(m)}) katalogla eşleşmiyor')
    except Exception as e: h(f'metin/{d}.json okunamadı: {e}')

# yer sayfaları ve site haritaları
for d in DILLER:
    kok = 'yer' if d == 'tr' else f'{d}/yer'
    eksik = [s for s in SLUG if not os.path.exists(f'{kok}/{s}.html')]
    if eksik: h(f'{kok}: {len(eksik)} yer sayfası eksik (ör. {eksik[0]})')
    try:
        sm = set(re.findall(r'<loc>https://kulturvarliklari\.com\.tr/' + ('' if d == 'tr' else d + '/') + r'yer/([^<]+)\.html</loc>', oku(f'sitemap-{d}.xml')))
        if sm != slugs: h(f'sitemap-{d}.xml: {len(sm)} yer, katalog {N}')
    except Exception as e: h(f'sitemap-{d}.xml okunamadı: {e}')

# ziyaret durumu
durum = json.load(open('durum.json', encoding='utf-8'))
by = {r['sid']: r for r in D}
for k, v in durum.items():
    if k not in sids: h(f'durum.json: katalog dışı kimlik {k}'); continue
    if 'class="durum' not in oku(f"yer/{by[k]['slug']}.html"): h(f'durum kutusu yok: yer/{by[k]["slug"]}.html')

# keşif sayfaları
for dosya, kimlik in [('tasin-dili.html', 'tasin-veri'), ('suyun-izinde.html', 'su-veri')]:
    v = json.loads(re.search(r'id="' + kimlik + r'">(.*?)</script>', oku(dosya), re.S).group(1))
    v = v['bolumler'] if isinstance(v, dict) else v
    for b in v:
        if b['sid'] not in sids or by[b['sid']]['slug'] != b['slug']: h(f'{dosya}: {b["sid"]}/{b["slug"]} katalogla eşleşmiyor')
if 'tasin-dili.html' not in oku('sitemap-tr.xml'): h('sitemap-tr.xml: tasin-dili.html yok')

# okul gezisi planlayıcısı
P = js(oku('gezi-planla.html'), 'const P=')
ps = [p['s'] for p in P]
if len(set(ps)) != len(ps): h('planlayıcı: yinelenen kayıt')
if set(ps) - slugs: h(f'planlayıcı: katalog dışı {len(set(ps) - slugs)} kayıt')
kar = list(csv.reader(open('.github/planlayici_kararlar.csv', encoding='utf-8'), delimiter=';'))[1:]
if {k[0] for k in kar} != sids: h('planlayıcı kararları her kimliği kapsamıyor')
uygun = {by[k[0]]['slug'] for k in kar if k[4] == 'uygun'}
if uygun != set(ps): h(f'planlayıcı: uygun olup listede olmayan {len(uygun - set(ps))}, listede olup uygun olmayan {len(set(ps) - uygun)}')

if hata:
    print(f'Doğrulama başarısız: {len(hata)} sorun. Yükleme yapılmayacak.'); sys.exit(1)
print(f'Doğrulama tamam: {N} yer · 8 dil · {len(P)} planlayıcı kaydı · {len(durum)} durum kaydı.')

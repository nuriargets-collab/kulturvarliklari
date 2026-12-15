"""Okul gezisi planlayıcısını (gezi-planla.html içindeki P dizisi) ana katalogdan (data.json) üretir — 15 Ara 2026.
Her kimlik için bir uygunluk kararı verir; kararlar .github/planlayici_kararlar.csv dosyasına yazılır.
  • Mevcut kayıtların elle girilmiş alanları (muhatap kurum m, k, bağlantı u, süre dk, not no, kâğıtlar ks) korunur.
  • Katalogda olmayan kayıtlar planlayıcıdan çıkar; katalogdaki ad, il ve koordinat her yayında yenilenir.
  • Yeni kayıtlar yalnız kültür varlığı türlerinden (müze, ören yeri, kale ve tarihî yapı, dinî yapı, yeraltı şehri) alınır.
    Doğal alan türleri yeni eklenmez (tarihî/kültürel bağ belgelenmedikçe); İSTİSNA listesi elle tutulur.
  • Kurum bilgisi bilinmeyen müzelerde muhatap boş bırakılır (uydurulmaz).
  • durum.json'daki kapalı/kısmen açık/belirsiz bilgisi kayda "dz" olarak eklenir; sayfa uyarı gösterir.
Tekrar çalıştırmak güvenlidir. Hata olursa çıkış kodu 1 (yayın durur)."""
import json, os, re, sys, csv
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
oku = lambda p: open(p, encoding='utf-8').read()

KULTUR = {'Müze', 'Ören Yeri', 'Kale & Tarihi Yapı', 'Dini Yapı', 'Yeraltı Şehri'}
# Doğal türde olup belgeli tarihî bağı olan yeni kayıtlar (gerekçesiyle)
ISTISNA = {'Y1589': 'Kurtuluş Savaşı cephane yolu; İstiklal Yolu Tarihi Milli Parkı'}
SURE = {'Müze': 90, 'Ören Yeri': 150, 'Dini Yapı': 45, 'Kale & Tarihi Yapı': 75, 'Yeraltı Şehri': 60}

s = oku('gezi-planla.html')
i = s.index('const P=') + 8; j = s.index('];\n', i) + 1
eski = {p['s']: p for p in json.loads(re.sub(r',\s*\]', ']', s[i:j]))}
D = json.load(open('data.json', encoding='utf-8'))
durum = json.load(open('durum.json', encoding='utf-8')) if os.path.exists('durum.json') else {}
x = oku('index.html'); k = x.index('TEXTS = ') + 8
TEXTS = json.JSONDecoder().raw_decode(x, k)[0]

# türe göre varsayılan not, ile göre il kâğıdı (mevcut kayıtlardan öğrenilir)
from collections import Counter
NOT = {t: Counter(p['no'] for p in eski.values() if p['t'] == t).most_common(1)[0][0] for t in {p['t'] for p in eski.values()}}
IL_KAGIT = {}
for p in eski.values():
    for q in p['ks']:
        if q[0].startswith('il-') and not q[0].endswith('-en'): IL_KAGIT.setdefault(p['c'], q)

P, kararlar, yeni = [], [], 0
for r in D:
    sid, slug, t = r['sid'], r['slug'], r['type']
    g = [round(r['lat'], 4), round(r['lng'], 4)] if r.get('lat') else [0, 0]
    dz = durum.get(sid, {}).get('d')
    if slug in eski:
        p = dict(eski[slug]); p.update(n=r['name'], c=r['city'], t=t, g=g)
        karar, neden = 'uygun', 'mevcut planlayıcı kaydı'
    elif t in KULTUR or sid in ISTISNA:
        p = {'s': slug, 'n': r['name'], 'c': r['city'], 'd': re.sub(r'\s*\(.*?\)', '', TEXTS.get(sid, {}).get('d', '')).split(',')[0].strip(), 't': t,
             'm': '' if t == 'Müze' else f"{r['city']} İl Kültür ve Turizm Müdürlüğü", 'k': 0, 'u': '',
             'dk': SURE.get(t, 120), 'g': g, 'no': NOT.get(t, NOT.get('Doğal Alan', '')), 'ks': []}
        if r['city'] in IL_KAGIT: p['ks'].append(IL_KAGIT[r['city']])
        karar, neden = 'uygun', ISTISNA.get(sid, 'kültür varlığı türü'); yeni += 1
    else:
        kararlar.append([sid, r['name'], r['city'], t, 'dışarıda', 'doğal alan / tarihî bağ belgelenmedi']); continue
    if dz: p['dz'] = dz
    else: p.pop('dz', None)
    if dz == 'kapali': neden += '; geçici kapalı uyarısı'
    P.append(p); kararlar.append([sid, r['name'], r['city'], t, karar, neden])

katalog = {r['slug'] for r in D}
cikan = sorted(set(eski) - katalog)
P.sort(key=lambda p: (p['c'], p['n']))
# denetim
assert len({p['s'] for p in P}) == len(P), 'yinelenen kayıt'
assert all(p['s'] in katalog for p in P), 'katalog dışı kayıt'
assert len(kararlar) == len(D), 'karar sayısı katalogla eşit değil'
yeni_s = s[:i] + json.dumps(P, ensure_ascii=False, separators=(',', ':')) + s[j:]
if yeni_s != s:
    open('gezi-planla.html', 'w', encoding='utf-8').write(yeni_s)
with open('.github/planlayici_kararlar.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['Kimlik', 'Yer', 'İl', 'Tür', 'Karar', 'Gerekçe']); w.writerows(sorted(kararlar))
dis = sum(1 for k in kararlar if k[4] != 'uygun')
print(f'Planlayıcı: {len(P)} yer (yeni {yeni}), dışarıda {dis}, katalog dışı çıkarılan {len(cikan)}, kapalı uyarılı {sum(1 for p in P if p.get("dz"))}')

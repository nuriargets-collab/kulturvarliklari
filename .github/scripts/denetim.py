#!/usr/bin/env python3
"""Haftalık denetim: sitedeki kırık iç bağlantıları ve eksik görselleri bulur,
dış bağlantıları (tekil adresler) yoklar. Sonucu rapor.md olarak yazar."""
import os, re, sys, json, concurrent.futures as cf, urllib.request, urllib.parse, ssl
KOK = sys.argv[1] if len(sys.argv) > 1 else '.'
DIS_KONTROL = '--dis' in sys.argv
ATLA = ('api/', 'ses/', 'kv_cache/', 'yonetim/', 'vendor/')
ATTR = re.compile(r'''(?:href|src|poster)\s*=\s*["']([^"'#][^"']*)["']''', re.I)
SRCSET = re.compile(r'''srcset\s*=\s*["']([^"']+)["']''', re.I)
eksik, dis = {}, {}
dosyalar = set()
for d, ds, fs in os.walk(KOK):
    ds[:] = [x for x in ds if not x.startswith('.')]
    for f in fs:
        dosyalar.add(os.path.relpath(os.path.join(d, f), KOK).replace(os.sep, '/'))
def coz(sayfa, u):
    u = urllib.parse.unquote(u.split('#')[0].split('?')[0]).replace('&amp;', '&')
    if not u: return None
    if u.startswith('/'): p = u.lstrip('/')
    else: p = os.path.normpath(os.path.join(os.path.dirname(sayfa), u)).replace(os.sep, '/')
    if p.startswith('./'): p = p[2:]
    if p in ('.', ''): p = 'index.html'
    if u.endswith('/') or p + '/index.html' in dosyalar: p = (p.rstrip('/') + '/index.html') if not p.endswith('index.html') else p
    return p
sayi = 0
for s in sorted(x for x in dosyalar if x.endswith('.html')):
    if s.startswith(ATLA): continue
    sayi += 1
    t = open(os.path.join(KOK, s), encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script\b[^>]*>.*?</script>', '', t, flags=re.S | re.I)
    adresler = ATTR.findall(t) + [p.strip().split(' ')[0] for m in SRCSET.findall(t) for p in m.split(',')]
    for u in adresler:
        u = u.strip()
        if u.startswith(('http://', 'https://', '//')):
            if 'kulturvarliklari.com.tr' not in u and not re.match(r'https?://(maps\.apple\.com|www\.google\.com|maps\.google\.|policies\.google\.com|www\.getyourguide\.com)', u): dis.setdefault(u if not u.startswith('//') else 'https:' + u, s)
            continue
        if u.startswith(('mailto:', 'tel:', 'data:', 'javascript:', '{', '$')) or '{' in u: continue
        p = coz(s, u)
        if not p or p.startswith(ATLA) or p.startswith('..'): continue
        if p not in dosyalar: eksik.setdefault(p, []).append(s)
kirik_dis, ulasilamayan = [], []
if DIS_KONTROL and dis:
    ctx = ssl.create_default_context()
    def yokla(u):
        for yontem in ('HEAD', 'GET'):
            try:
                uq = urllib.parse.quote(u, safe=':/?&=%#@+,;~!$*()[]')
                r = urllib.request.Request(uq, method=yontem, headers={'User-Agent': 'Mozilla/5.0 (kv-denetim)'})
                with urllib.request.urlopen(r, timeout=20, context=ctx) as y: return u, y.status
            except urllib.error.HTTPError as e:
                if yontem == 'GET' or e.code not in (403, 405, 400, 429): return u, e.code
            except Exception as e:
                if yontem == 'GET': return u, type(e).__name__
        return u, '?'
    with cf.ThreadPoolExecutor(16) as ex:
        for u, c in ex.map(yokla, sorted(dis)):
            if c in (404, 410): kirik_dis.append((u, c, dis[u]))
            elif isinstance(c, str): ulasilamayan.append((u, c, dis[u]))
with open('rapor.md', 'w', encoding='utf-8') as r:
    r.write(f'Taranan sayfa: {sayi} · Tekil dış adres: {len(dis)}\n\n')
    r.write(f'## Eksik iç dosya / görsel: {len(eksik)}\n')
    for p, ss in sorted(eksik.items())[:300]:
        r.write(f'- `{p}` ({len(ss)} sayfada, ör. `{ss[0]}`)\n')
    if DIS_KONTROL:
        r.write(f'\n## Kırık dış bağlantı (404/410/erişilemiyor): {len(kirik_dis)}\n')
        for u, c, s in kirik_dis[:300]: r.write(f'- {u} → {c} (ör. `{s}`)\n')
        r.write(f'\n## Denetim sunucusundan ulaşılamayan (bilgi; Türkiye\'den açılıyor olabilir): {len(ulasilamayan)}\n')
        for u, c, s in ulasilamayan[:300]: r.write(f'- {u} → {c}\n')
print(open('rapor.md').read()[:4000])
json.dump({'eksik': len(eksik), 'dis': len(kirik_dis)}, open('ozet.json', 'w'))

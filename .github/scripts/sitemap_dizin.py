"""sitemap.xml dizinindeki her <lastmod> değerini, ilgili alt haritanın içindeki en yeni lastmod değerinden üretir.
Kullanım: python3 .github/scripts/sitemap_dizin.py  (depo kökünden)"""
import re, os, datetime
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
t = open('sitemap.xml', encoding='utf-8').read(); bugun = datetime.date.today().isoformat(); n = 0
def yap(m):
    global n
    ad = m.group(1).rsplit('/', 1)[-1]
    try: alt = open(ad, encoding='utf-8').read()
    except OSError: return m.group(0)
    tarihler = re.findall(r'<lastmod>([0-9-]{10})', alt)
    yeni = max(tarihler) if tarihler else datetime.date.fromtimestamp(os.path.getmtime(ad)).isoformat()
    if yeni != m.group(2): n += 1
    return f'<loc>{m.group(1)}</loc><lastmod>{yeni}</lastmod>'
t2 = re.sub(r'<loc>([^<]+)</loc><lastmod>([^<]*)</lastmod>', yap, t)
if t2 != t: open('sitemap.xml', 'w', encoding='utf-8').write(t2)
print('sitemap dizini:', n, 'tarih güncellendi')

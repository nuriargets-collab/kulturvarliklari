#!/usr/bin/env python3
"""İç sayfa tasarımını ortak dosyalara yerleştirir (16 Ara 2026).
Kaynak: .github/onizleme/ic.css ve ic.js. Hedef: ds.css sonu ve app.js başı (işaretler arasında).
Böylece bütün sayfalar (yeni eklenenler dahil) HTML'e dokunmadan yeni tasarımı alır.
Değiştirdikten sonra: Cloudflare'de ds.css?v=… ve app.js?v=… adreslerini temizleyin (7 gün önbellek)."""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
css = open('.github/onizleme/ic.css', encoding='utf-8').read().strip()
js = open('.github/onizleme/ic.js', encoding='utf-8').read().strip()
A, Z = '/* IC-BASLA (ic_birlestir.py yazar; elle değiştirmeyin) */', '/* IC-BITIR */'
gizle = ('\n/* yer sayfası düzeni kurulana dek kısa gizleme (JS yoksa 1,2 sn sonra görünür) */\n'
         'body.p-place:not(.ic) .pg{opacity:0;animation:icgor 0s 1.2s forwards}@keyframes icgor{to{opacity:1}}\n')
def koy(f, blok, bas):
    t = open(f, encoding='utf-8').read()
    t = re.sub(re.escape(A) + r'.*?' + re.escape(Z) + r'\n?', '', t, flags=re.S)
    b = A + '\n' + blok + '\n' + Z + '\n'
    t = (b + t) if bas else (t.rstrip('\n') + '\n' + b)
    open(f, 'w', encoding='utf-8').write(t)
koy('ds.css', css + gizle, False)
koy('app.js', js, True)
print('ds.css', os.path.getsize('ds.css'), 'app.js', os.path.getsize('app.js'))

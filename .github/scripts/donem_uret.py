#!/usr/bin/env python3
"""İl sayfası filtreleri için donem.json ve ilce.json üretir (16 Ara 2026).
Kaynak: TR yer sayfalarındaki "Dönem" olgusu. Çıktı: {slug: [kova, ...]}; kovalar ic.js'deki sırayla."""
import re, glob, json, html, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
K = [('pre', r'Paleolitik|Neolitik|Kalkolitik|Tunç|Çanak|Epipaleolitik|Tarih öncesi|Prehistor'),
     ('hitit', r'(?<!Geç )Hitit|Asur Ticaret|Hatti'),
     ('demir', r'Urartu|Frig|Lidya|Likya|Karya|Geç Hitit|Pers|Arkaik|Demir|Paflagonya|Pisidya|Kilikya'),
     ('klasik', r'Klasik|Hel+enistik|Kommagene|Pontus|Galat'),
     ('roma', r'Roma'),
     ('biz', r'Bizans|Hristiyan|Gürcü|Ermeni|Bagratlı|Lüzinyan|Venedik|Ceneviz|Ortaçağ|Orta Çağ|Komnen|Trabzon İmp'),
     ('selc', r'Selçuklu|Beylik|Karamanoğulları|İlhanlı|Akkoyunlu|Karakoyunlu|Artuklu|Danişmend|Saltuklu|Mengücek|Eyyubi|Memlük|Dulkadir|Ramazanoğulları|Germiyan|Aydınoğulları|Menteşe|Candaroğulları|Osmanlı öncesi'),
     ('osm', r'Osmanlı|Mimar Sinan|Lale Devri'),
     ('cum', r'Cumhuriyet|Günümüz|Çağdaş|Kurtuluş|Dünya Savaşı|Milli Mücadele|20\. ?y')]
out = {}; ilce = {}
D = {x['slug']: x for x in json.load(open('data.json', encoding='utf-8'))}
for f in sorted(glob.glob('yer/*.html')):
    t = open(f, encoding='utf-8').read(2_000_000)
    m = re.search(r'<span class="fact"><b>Dönem</b> (.*?)</span>', t)
    s = html.unescape(m.group(1)) if m else ''
    k = [a for a, rx in K if re.search(rx, s)]
    if k: out[os.path.basename(f)[:-5]] = k
    sl = os.path.basename(f)[:-5]; m2 = re.search(r'<span class="fact"><b>Konum</b> (.*?)</span>', t)
    p = [x.strip() for x in html.unescape(m2.group(1)).split(',')] if m2 else []
    city = D.get(sl, {}).get('city', '')
    if p: p[0] = re.sub(r'\s*\(.*?\)', '', p[0]).strip()
    if len(p) >= 2 and p[-1] == city and p[0]: ilce[sl] = '' if p[0] == city else p[0]   # '' = Merkez
json.dump(out, open('donem.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(ilce, open('ilce.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('donem.json', len(out), 'yer; ilce.json', len(ilce))

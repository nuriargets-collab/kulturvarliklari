#!/usr/bin/env python3
"""İl rehberi (gezilecek/*.html, 8 dil) giriş cümlesindeki tür sayılarını sayfanın güncel listesinden yeniden yazar (16 Ara 2026).
Kaynak: aynı sayfadaki tür başlıkları (<h3>Tür <small>(N)</small>) — bunlar katalogla üretilir. Toplamı tutmayan sayfayı bildirir."""
import re, glob, html, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
deg = hata = 0
ETK = {}
for f0 in glob.glob('gezilecek/*.html') + glob.glob('*/gezilecek/*.html'):
    L0 = f0.split('/')[0] if f0.count('/') == 2 else 'tr'
    for a in re.findall(r'<h3 style="margin:18px 0 10px">(.*?) <small', open(f0, encoding='utf-8').read()):
        ETK.setdefault(L0, set()).add(html.unescape(a).strip())
for f in sorted(glob.glob('gezilecek/*.html') + glob.glob('*/gezilecek/*.html')):
    t = open(f, encoding='utf-8').read()
    G = [(html.unescape(a).strip(), int(b)) for a, b in re.findall(r'<h3 style="margin:18px 0 10px">(.*?) <small[^>]*>\((\d+)\)</small></h3>', t)]
    if not G: continue
    top = sum(n for _, n in G)
    # giriş paragrafı: tür adlarının çoğunu içeren ilk <p>
    best = None
    for m in re.finditer(r'<p[^>]*>([^<]{20,900})</p>', t):
        raw = html.unescape(m.group(1)).replace('\xad', '')
        k = sum(1 for lb, _ in G if lb.lower() in raw.lower())
        if k >= max(1, len(G) - 1) and (best is None or k > best[0]): best = (k, m)
    # meta açıklamalarındaki toplam (ilk sayı) da güncel olsun
    def _meta(mm):
        c = mm.group(2); n0 = re.search(r'(?<![#0-9A-Za-z])[0-9]+(?![0-9;])', c)
        if n0 and int(n0.group(0)) != top: c = c[:n0.start()] + str(top) + c[n0.end():]
        return mm.group(1) + c + '"'
    t2 = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")([^"]*)"', _meta, t)
    if t2 != t: t = t2; open(f, 'w', encoding='utf-8').write(t); deg += 1
    if not best: continue
    m = best[1]; seg = m.group(1)
    # HTML varlıklarını (&#x27; gibi) sayılardan korumak için geçici olarak maskele
    ENT = re.findall(r'&#?\w+;', seg); yeni = re.sub(r'&#?\w+;', '\x00', seg)
    for lb, n in G:
        e = re.escape(html.escape(lb, quote=False)).replace('\\ ', r'[\s\xad]*') 
        harf = ''.join(re.escape(c) + '\xad?' for c in lb.replace('&', '\x00'))
        for pat in (r'(\d+)(\s*)(' + harf + ')', r'(' + harf + r')(\s*)(\d+)'):
            rx = re.compile(pat, re.I)
            if rx.search(yeni):
                if pat.startswith('(\\d'): yeni = rx.sub(lambda x: str(n) + x.group(2) + x.group(3), yeni, count=1)
                else: yeni = rx.sub(lambda x: x.group(1) + x.group(2) + str(n), yeni, count=1)
                break
    Lf = f.split('/')[0] if f.count('/') == 2 else 'tr'
    gl = {lb.lower() for lb, _ in G}
    for lb in sorted(ETK.get(Lf, ()), key=len, reverse=True):
        if lb.lower() in gl: continue
        harf = ''.join(re.escape(c) + '\xad?' for c in lb.replace('&', '\x00'))
        yeni = re.sub(r'(,|،|、)\s*\d+\s*' + harf + r'(?![^\W\d_])', '', yeni, count=1, flags=re.I)
        yeni = re.sub(r'(?<=[:：])\s*\d+\s*' + harf + r'\s*(,|،|、)\s*', ' ', yeni, count=1, flags=re.I)
    # toplam: cümledeki ilk sayı
    m0 = re.search(r'\d+', yeni)
    if m0 and int(m0.group(0)) != top and int(m0.group(0)) in range(top - 5, top + 6): yeni = yeni[:m0.start()] + str(top) + yeni[m0.end():]
    # cümlede olmayan türleri listenin sonuna ekle (ayraç ve büyük/küçük harf cümleden alınır)
    plain = lambda s: s.replace('\x00', '&').replace('\x01', '&').replace('\xad', '')
    eks = [(lb, n) for lb, n in G if lb.lower() not in plain(yeni).lower()]
    if eks:
        yer = []
        for lb, n in G:
            if lb.lower() in plain(yeni).lower():
                harf = ''.join(re.escape(c) + '\xad?' for c in lb.replace('&', '\x00'))
                for pat in (r'\d+\s*' + harf, harf + r'\s*\d+'):
                    mm = re.search(pat, yeni, re.I)
                    if mm: yer.append(mm); break
        if len(yer) >= 2:
            yer.sort(key=lambda x: x.start())
            ayrac = yeni[yer[0].end():yer[1].start()]
            ilk = yer[0].group(0); sayi_once = ilk[0].isdigit()
            kucuk = not any(ch.isupper() for ch in re.sub(r'[\d\s\xad]', '', ilk)[:1])
            def bic(lb, n):
                l2 = lb.replace('&', '\x01')
                if kucuk: l2 = l2.lower() if not lb[:1] in 'İI' else l2.lower()
                bosluk = ' ' if re.search(r'\d\s', ilk) or re.search(r'\D\s\d', ilk) else ''
                return (str(n) + bosluk + l2) if sayi_once else (l2 + bosluk + str(n))
            son = yer[-1].end()
            yeni = yeni[:son] + ''.join(ayrac + bic(lb, n) for lb, n in eks) + yeni[son:]
    _it = iter(ENT); yeni = re.sub('\x00', lambda _: next(_it), yeni).replace('\x01', '&amp;')
    if yeni != seg:
        t = t[:m.start(1)] + yeni + t[m.end(1):]; open(f, 'w', encoding='utf-8').write(t); deg += 1
    sayi = [int(x) for x in re.findall(r'\d+', html.unescape(yeni).replace('\xad', ''))]
    if top not in sayi or sum(x for x in sayi if x != top) != top:
        hata += 1; print('KONTROL:', f, top, sayi[:8], file=sys.stderr)
print('değişen', deg, 'uyarı', hata)

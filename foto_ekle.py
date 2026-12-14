"""Fotoğrafı olmayan mevcut yerlere ana görsel ekler (görseller img/, img/md, img/hd içinde hazır olmalı).
Kullanım: python3 foto_ekle.py kayit.json   ({sid: {"a": eser sahibi, "l": lisans, "p": Commons sayfası}})"""
import re, json, glob, os, sys, html
os.chdir('/home/claude/kulturvarliklari')
K = json.load(open(sys.argv[1], encoding='utf-8'))
data = json.load(open('data.json', encoding='utf-8')); D = {d['sid']: d for d in data}
kun = json.load(open('fotokunye.json', encoding='utf-8'))
B = 'https://kulturvarliklari.com.tr/'
for sid in K:
    assert not D[sid].get('img'), sid
    for d in ('', 'md/', 'hd/'): assert os.path.exists(f'img/{d}{sid}.jpg'), sid
    D[sid]['img'] = f'img/{sid}.jpg'; kun[sid] = K[sid]
open('data.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
open('fotokunye.json', 'w', encoding='utf-8').write(json.dumps(kun, ensure_ascii=False, separators=(',', ':')))
SL = {D[s]['slug']: s for s in K}
rx = re.compile(r'(href="[^"]*?(?:^|/|")(' + '|'.join(map(re.escape, SL)) + r')\.html"[^>]*>\s*)<span class="noimg"></span>')
say = {'kart': 0, 'yer': 0}
for f in glob.glob('**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read(); t0 = t
    kok = '../' * f.count('/')
    if any(sl in t for sl in SL):
        t = re.sub(r'(href="(?:[^"]*/)?(' + '|'.join(map(re.escape, SL)) + r')\.html"[^>]*>\s*)<span class="noimg"></span>',
                   lambda m: m.group(1) + f'<img loading="lazy" src="{kok}img/{SL[m.group(2)]}.jpg" alt="" width="320" height="200">', t)
        say['kart'] += t.count('<img loading="lazy"') - t0.count('<img loading="lazy"')
    m = re.search(r'(?:^|/)yer/([a-z0-9-]+)\.html$', f)
    if m and m.group(1) in SL:
        sid = SL[m.group(1)]; ad = html.escape(re.search(r'<h1>(.*?)</h1>', t).group(1) if '<h1>' in t else '', quote=True)
        ad = re.sub(r'<[^>]+>', '', html.unescape(ad)).replace('\xad', '')
        t, n = re.subn(r'<section class="hero hero-place" style="[^"]*">',
                       f'<section class="hero hero-place" style=""><img src="{kok}img/hd/{sid}.jpg" srcset="{kok}img/{sid}.jpg 640w, {kok}img/md/{sid}.jpg 1280w, {kok}img/hd/{sid}.jpg 1920w" sizes="100vw" alt="{html.escape(ad, quote=True)}" fetchpriority="high">', t, count=1)
        assert n == 1, f
        t = t.replace(f'{B}img/og/{sid}.jpg', f'{B}img/hd/{sid}.jpg')
        if f'"image": "{B}img/hd/{sid}.jpg"' not in t:
            t, n = re.subn(r'("publicAccess": (?:true|false), "geo": \{[^}]*\})', r'\1, "image": "' + B + f'img/hd/{sid}.jpg"', t, count=1)
            if not n: t, n = re.subn(r'("geo": \{[^}]*\})', r'\1, "image": "' + B + f'img/hd/{sid}.jpg"', t, count=1)
            assert n == 1, ('jsonld', f)
        t, n = re.subn(r'<section class="box ftbox">.*?</section>\s?', '', t, count=1, flags=re.S)
        say['yer'] += 1
    if t != t0: open(f, 'w', encoding='utf-8').write(t)
# görsel site haritası
sm = open('sitemap-gorsel.xml', encoding='utf-8').read()
ek = ''
for sl, sid in SL.items():
    for L in ['', 'en/', 'de/', 'es/', 'ar/', 'zh/', 'hi/', 'ja/']:
        u = f'{B}{L}yer/{sl}.html'
        if f'<loc>{u}</loc>' not in sm:
            ek += f'<url><loc>{u}</loc><image:image><image:loc>{B}img/hd/{sid}.jpg</image:loc></image:image></url>\n'
sm = sm.replace('</urlset>', ek + '</urlset>')
open('sitemap-gorsel.xml', 'w', encoding='utf-8').write(sm)
for sid in K:
    if os.path.exists(f'img/og/{sid}.jpg'): os.remove(f'img/og/{sid}.jpg')
print(say, 'sitemap+', ek.count('<url>'))

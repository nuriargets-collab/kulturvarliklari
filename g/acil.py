#!/usr/bin/env python3
"""acil.html sayfasını 8 dilde engelsiz.html şablonundan üretir.
Kullanım: python3 acil.py /home/claude/kulturvarliklari"""
import sys, os, re, html
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))
sys.path.insert(0, os.path.dirname(__file__))
from heceler import hecele
from acil_metin import M, CUMLE_TR

SITE = sys.argv[1]
DILLER = ['tr', 'en', 'zh', 'hi', 'es', 'ar', 'ja', 'de']

def hecele_html(s):
    # yalnız etiket dışındaki metni hecele
    return re.sub(r'>([^<]+)<', lambda m: '>' + hecele(m.group(1)) + '<', s)

for L in DILLER:
    yol = os.path.join(SITE, '' if L == 'tr' else L, 'engelsiz.html')
    s = open(yol, encoding='utf-8').read()
    d = M[L]
    t, desc = d['title'], d['desc']
    bas, gov = s.split('</header>', 1)
    # baş kısım ve dil menüsü: engelsiz.html -> acil.html
    bas = bas.replace('engelsiz.html', 'acil.html')
    eski_t = re.search(r'<title>(.*?) \| ', bas).group(1)
    bas = bas.replace(eski_t + ' | Kültür Varlıkları', html.escape(t, quote=False) + ' | Kültür Varlıkları')
    bas = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), bas)
    bas = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), bas)
    # cümle kartları
    kart = '<div class="acil-cumle">' + ''.join(
        f'<div lang="tr"><b>{html.escape(tr)}</b>' + (f'<span lang="{L if L!="tr" else "en"}">{html.escape(k)}</span>') + '</div>'
        for tr, k in zip(CUMLE_TR, d['cum'])) + '</div>'
    govde = d['body'].replace('{CUMLELER}', kart).strip()
    if L == 'tr':
        govde = hecele_html(govde)
        # cümle kartındaki Türkçe metin gösterilecek; heceleme zararsız (yumuşak tire)
    h1 = hecele(t) if L == 'tr' else html.escape(t)
    main_eski = re.search(r'<section class="hero sm">.*?</main>', gov, re.S).group(0)
    yeni = (f'<section class="hero sm acil-hero"><div class="in"><div class="eyebrow">Kültür Varlıkları</div>'
            f'<h1>🚑 {h1}</h1></div></section><main id="icerik" class="prose acil">{govde}</main>')
    gov = gov.replace(main_eski, yeni)
    gov = re.sub(r'(ds\.css|app\.js)\?v=[0-9a-f]+', r'\1?v=20261213b', gov); bas = re.sub(r'(ds\.css|app\.js)\?v=[0-9a-f]+', r'\1?v=20261213a', bas)
    cikis = os.path.join(SITE, '' if L == 'tr' else L, 'acil.html')
    open(cikis, 'w', encoding='utf-8').write(bas + '</header>' + gov)
    print('yazıldı', cikis, len(bas + gov))

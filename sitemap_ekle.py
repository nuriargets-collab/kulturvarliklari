import re, os, glob
os.chdir('/home/claude/kulturvarliklari')
B = 'https://kulturvarliklari.com.tr/'
HL = [('tr', 'tr'), ('en', 'en'), ('zh', 'zh-Hans'), ('hi', 'hi'), ('es', 'es'), ('ar', 'ar'), ('ja', 'ja'), ('de', 'de')]
urls = ['derlemeler.html'] + sorted(os.path.basename(x) for x in glob.glob('derleme-*.html')) + ['oyun.html', 'sualti.html', 'destek.html', 'haftanin-gizemi.html', 'kaynaklar.html', 'tanitim/'] + sorted(d[:-10] for d in glob.glob('tanitim/*/index.html'))
loc = lambda L, u: B + ('' if L == 'tr' else L + '/') + u
for L, _ in HL:
    p = f'sitemap-{L}.xml'; t = open(p, encoding='utf-8').read()
    for u in urls:
        t = re.sub(r'<url><loc>' + re.escape(loc(L, u)) + r'</loc>.*?</url>\n?', '', t, flags=re.S)
    add = ''.join('<url><loc>' + loc(L, u) + '</loc><lastmod>2026-12-14</lastmod>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{loc(c, u)}"/>' for c, h in HL) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{loc("tr", u)}"/></url>\n' for u in urls)
    if 'xmlns:xhtml' not in t: t = t.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml"', 1)
    t = t.replace('</urlset>', add + '</urlset>')
    open(p, 'w', encoding='utf-8').write(t)
print(len(urls))

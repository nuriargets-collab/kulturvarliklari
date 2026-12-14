#!/usr/bin/env python3
"""arkeoloji.html (Arkeoloji ve Bilim) sayfasını 7 dile üretir; Türkçe sayfaya dil bağlantılarını ekler."""
import re, json, html, os, sys
sys.path.insert(0, '/home/claude/kaynak/g')
from ark_s import TR, S
os.chdir('/home/claude/kulturvarliklari')
D = json.load(open('data.json'))
BYSLUG = {x['slug']: x for x in D}
CITY = {}
for x in D:
    for L, v in (x.get('c') or {}).items(): CITY.setdefault(L, {})[x['city']] = v
E_ = lambda s: html.escape(s, quote=True)
src = open('arkeoloji.html', encoding='utf-8').read()
src0 = src.replace('\xad', '')
a = src0.index('<section class="hero sm">'); b = src0.index('</main>') + len('</main>')
body = src0[a:b]
extra = re.search(r'</main>\s*(<style>\.akgrid.*?</style>\s*<script>\(function\(\)\{var q=document\.getElementById\("akq"\).*?</script>)', src0, re.S).group(1)

def ceviri(body, L):
    d = S[L]; t = body
    t = re.sub(r'(<h1>)Arkeoloji ve Bilim(</h1>)', lambda m: m.group(1) + E_(d['h1']) + m.group(2), t)
    for k in sorted(TR, key=lambda k: -len(TR[k])):
        if k in ('h1',): continue
        tr = TR[k]
        if '{n}' in tr:
            pat = re.escape(tr).replace(r'\{n\}', r'(\d+)')
            t, c = re.subn(pat, lambda m: d[k].replace('{n}', m.group(1)), t)
        else:
            c = t.count(tr)
            t = t.replace(tr, d[k])
        assert c, (L, k)
    # bağlantılar
    t = t.replace('href="haberler/"', 'href="../haberler/"')
    def ad(m):
        x = BYSLUG.get(m.group(1))
        nm = (x['n'].get(L) or x['name']) if x else m.group(3)
        return f'<a href="yer/{m.group(1)}.html{m.group(2) or ""}">{E_(nm)}</a>'
    t = re.sub(r'<a href="yer/([a-z0-9-]+)\.html(#kazi)?">([^<]*)</a>', ad, t)
    # tablo: il adı ve arama metni
    def satir(m):
        q, rest = m.group(1), m.group(2)
        rest = re.sub(r'(</a></td><td>)([^<]+)(</td>)', lambda n: n.group(1) + E_(CITY.get(L, {}).get(html.unescape(n.group(2)), html.unescape(n.group(2)))) + n.group(3), rest, count=1)
        ek = ' '.join(re.findall(r'>([^<>]+)<', rest)).lower()
        return f'<tr data-q="{q} {E_(html.unescape(ek))}">{rest}</tr>'
    t = re.sub(r'<tr data-q="([^"]*)">(.*?)</tr>', satir, t, flags=re.S)
    return t

for L in S:
    tpl = open(f'{L}/katki.html', encoding='utf-8').read()
    hb = tpl.index('<section class="hero sm">'); he = tpl.index('</main>') + len('</main>')
    head = tpl[:hb].replace('katki.html', 'arkeoloji.html')
    d = S[L]
    head = re.sub(r'<title>[^|<]*\|', lambda m: f'<title>{E_(d["title"])} |', head, count=1)
    for p in ('<meta name="description" content="', '<meta property="og:description" content="', '<meta name="twitter:description" content="'):
        head = re.sub(re.escape(p) + r'[^"]*', lambda m: p + E_(d['hero']), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"|]*', lambda m: m.group(1) + E_(d['title']) + ' ', head)
    out = head + ceviri(body, L) + '\n' + extra + tpl[he:]
    if L == 'ar': out = out  # dir=rtl şablondan gelir
    open(f'{L}/arkeoloji.html', 'w', encoding='utf-8').write(out)
    print(L, len(out))

# Türkçe sayfa: dil bağlantıları ve hreflang
k = open('katki.html', encoding='utf-8').read()
alts = ''.join(l + '\n' for l in re.findall(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', k)).replace('katki.html', 'arkeoloji.html')
langs = re.search(r'<details class="langs".*?</details>', k).group(0).replace('katki.html', 'arkeoloji.html')
t = open('arkeoloji.html', encoding='utf-8').read()
t = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?)+', alts, t, count=1)
t = re.sub(r'<details class="langs".*?</details>', langs, t, count=1)
open('arkeoloji.html', 'w', encoding='utf-8').write(t)
print('tr tamam')

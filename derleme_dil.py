#!/usr/bin/env python3
"""Derleme sayfalarını (derlemeler.html + 6 liste) İngilizce sürümden de/es/ar/zh/hi/ja'ya üretir."""
import re, json, html, os, sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/g')
from dilsayfa import kur, e, KOK
from derleme_s import P, C, SU, U
os.chdir(KOK)
D = json.load(open('data.json')); BY = {x['slug']: x for x in D}
TX = json.load(open('api/texts.json'))
LANGS = ['de', 'es', 'ar', 'zh', 'hi', 'ja']
def ilk(t, n=150):
    if not t: return ''
    if re.search(r'[぀-ヿ一-鿿]', t): n = 70
    m = re.match(r'(.+?(?:[。！？]|[.!?।؟](?=\s|$)))', t); s = m.group(1) if m else t
    return s if len(s) <= n else (s[:n].rsplit(' ', 1)[0] if ' ' in s[:n] else s[:n]) + '…'
TC = {}
def donem(L, slug):
    k = (L, slug)
    if k not in TC:
        p = f'{L}/yer/{slug}.html'
        t = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
        m = re.search(r'"temporalCoverage": "([^"]*)"', t)
        TC[k] = html.unescape(m.group(1)) if m else ''
    return TC[k]
STYLE = '<style>.dtab{width:100%;border-collapse:collapse;font-size:.95rem}.dtab th,.dtab td{text-align:start;padding:.5rem .6rem;border-bottom:1px solid #0001;vertical-align:top}.dtab th{background:#0000000a}</style>'
for name in [k for k in P if k != 'derlemeler']:
    en = open(f'en/{name}.html', encoding='utf-8').read()
    rows = re.findall(r'<tr><td><a href="yer/([a-z0-9-]+)\.html"><b>[^<]*</b></a></td><td>([^<]*)</td><td>([^<]*)</td><td>[^<]*</td></tr>', en)
    date = re.search(r'Last updated: ([\d-]+)', en).group(1)
    for L in LANGS:
        h1, p = P[name][L]
        tr = []
        for slug, ild, per in rows:
            x = BY.get(slug)
            if not x: continue
            il = x['city']; ilce = html.unescape(ild).split(' / ', 1)[1] if ' / ' in html.unescape(ild) else ''
            ill = (x.get('c') or {}).get(L) or il
            un = re.search(r'· UNESCO (\d{4})', html.unescape(per))
            dn = donem(L, slug) or html.unescape(per)
            if un and 'UNESCO' not in dn: dn += f' · UNESCO {un.group(1)}'
            tr.append(f'<tr><td><a href="yer/{slug}.html"><b>{e(x["n"].get(L) or x["name"])}</b></a></td><td>{e(ill)}{" / " + e(ilce) if ilce else ""}</td><td>{e(dn)}</td><td>{e(ilk((TX.get(x["sid"]) or {}).get(L, ""), 160))}</td></tr>')
        th = ''.join(f'<th>{e(s)}</th>' for s in U['th'][L])
        govde = (f'<section class="hero sm"><div class="in"><h1>{e(h1)}</h1><p>{e(p)}</p></div></section><main id="icerik" class="prose"><p class="note">{e(U["note"][L].replace("{n}", str(len(tr))).replace("{d}", date))}</p>'
                 f'<div style="overflow-x:auto"><table class="dtab"><thead><tr>{th}</tr></thead><tbody>{"".join(tr)}</tbody></table></div><p><a href="derlemeler.html">{e(U["back"][L])}</a></p></main>')
        kur(L, f'{name}.html', h1, p, govde, STYLE)
# derlemeler
en = open('en/derlemeler.html', encoding='utf-8').read()
cnt = dict(re.findall(r'href="(derleme-[a-z-]+)\.html"[^>]*><b>[^<]*</b><br><small>(\d+) places', en))
for L in LANGS:
    h1, p = P['derlemeler'][L]
    kart = ''
    for k, (ic, ds) in C.items():
        kart += (f'<a class="box" href="{k}.html" style="display:block;text-decoration:none"><b>{ic} {e(P[k][L][0])}</b><br><small>{e(U["places"][L].replace("{n}", cnt.get(k, "")))}</small><p style="margin:.4rem 0 0">{e(ds[L])}</p></a>')
    kart += f'<a class="box" href="sualti.html" style="display:block;text-decoration:none"><b>{e(SU[L])}</b></a>'
    govde = f'<section class="hero sm"><div class="in"><h1>{e(h1)}</h1><p>{e(p)}</p></div></section><main id="icerik" class="prose"><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem">{kart}</div></main>'
    kur(L, 'derlemeler.html', h1, p, govde)
print('tamam')

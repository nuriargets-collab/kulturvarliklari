#!/usr/bin/env python3
"""Kısa film (tanitim) sayfalarını İngilizce sürümden 6 dile üretir; filmler İngilizce kalır."""
import re, json, html, os, sys, glob
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/g')
from dilsayfa import kur, e, KOK
from tanitim_s import SPEC, CITYKEY, TAG, U
from ilim_s import TYPE
os.chdir(KOK)
D = json.load(open('data.json')); BY = {x['slug']: x for x in D}
TX = json.load(open('api/texts.json'))
CITY = {}
for x in D:
    for L, v in (x.get('c') or {}).items(): CITY.setdefault(L, {}).setdefault(x['city'], v)
TYPE_EN = {v['en']: k for k, v in TYPE.items()}
LANGS = ['de', 'es', 'ar', 'zh', 'hi', 'ja']
def ilk(t, n=150):
    if not t: return ''
    if re.search(r'[぀-ヿ一-鿿]', t): n = 70
    m = re.match(r'(.+?(?:[。！？]|[.!?।؟](?=\s|$)))', t); s = m.group(1) if m else t
    return s if len(s) <= n else (s[:n].rsplit(' ', 1)[0] if ' ' in s[:n] else s[:n]) + '…'
EN = open('en/tanitim/index.html', encoding='utf-8').read()
REG = {k: (html.unescape(nm), html.unescape(tg)) for k, nm, tg in re.findall(r'<div class="tv" id="([a-z]+)">.*?<h3><a[^>]*>([^<]*)</a></h3><p>([^<]*)</p>', EN, re.S)}
def rad(k, L): return SPEC[k][L] if k in SPEC else CITY[L].get(CITYKEY[k], CITYKEY[k])
def cevir(t, L):
    t = t.replace('/en/', f'/{L}/')
    for k, (nm, tg) in REG.items():
        ln = rad(k, L); enm = e(nm)
        t = t.replace(f'alt="{enm} short film"', f'alt="{e(U["alt"][L].replace("{x}", ln))}"')
        t = t.replace(f'aria-label="Play the {enm} film"', f'aria-label="{e(U["play"][L].replace("{x}", ln))}"')
        t = t.replace(f'<b>Explore {enm}</b>', f'<b>{e(U["explore"][L].replace("{x}", ln))}</b>')
        t = re.sub(r'(<a href="[^"]*tanitim/' + k + r'/">)' + re.escape(enm) + r'(</a></h[23]><p>)' + re.escape(e(tg)) + '(</p>)', lambda m: m.group(1) + e(ln) + m.group(2) + e(TAG[k][L]) + m.group(3), t)
    def yer(m):
        x = BY.get(m.group(2)); 
        if not x: return m.group(0)
        nm = e(x['n'].get(L) or x['name']); txt = m.group(3)
        if txt.startswith('→ '): return f'{m.group(1)}→ {nm}</a>'
        if txt.endswith(' →'): return f'{m.group(1)}{nm} →</a>'
        return m.group(0)
    t = re.sub(r'(<a href="[^"]*/yer/([a-z0-9-]+)\.html">)([^<]*)</a>', yer, t)
    def stop(m):
        x = BY.get(m.group(2)); 
        if not x: return m.group(0)
        n, city, typ = re.match(r'(\d+) · (.*?) · (.*)', html.unescape(m.group(4))).groups()
        tk = TYPE_EN.get(typ); tl = TYPE[tk][L] if tk else typ
        cl = CITY[L].get(x['city'], x['city'])
        return f'{m.group(1)}{m.group(3)}<div><small>{n} · {e(cl)} · {e(tl)}</small><b>{e(x["n"].get(L) or x["name"])}</b><p>{e(ilk((TX.get(x["sid"]) or {}).get(L, "")))}</p></div></a>'
    t = re.sub(r'(<a class="stop" href="[^"]*/yer/([a-z0-9-]+)\.html">)(<img[^>]*>)<div><small>([^<]*)</small><b>[^<]*</b><p>[^<]*</p></div></a>', stop, t)
    t = t.replace('>↻ Watch again<', f'>{e(U["again"][L])}<').replace('>Visit these places →<', f'>{e(U["visit"][L])}<')
    t = t.replace('<div class="tvcr">Photos: ', f'<div class="tvcr">{e(U["photos"][L])} ')
    t = t.replace('<h2 id="yerler">Places in this film</h2>', f'<h2 id="yerler">{e(U["inthis"][L])}</h2>').replace('>← All short films<', f'>{e(U["all"][L])}<')
    t = re.sub(r'<p class="note">The photos in these films[^<]*</p>', f'<p class="note">{e(U["note"][L])}</p>', t)
    return t
for L in LANGS:
    for f in ['en/tanitim/index.html'] + sorted(glob.glob('en/tanitim/*/index.html')):
        s = open(f, encoding='utf-8').read()
        a = s.index('</header>') + len('</header>'); b = s.index('<footer')
        body = cevir(s[a:b], L)
        rel = f[3:]
        k = rel.split('/')[1] if rel.count('/') == 2 else None
        if k:
            ln = rad(k, L)
            body = re.sub(r'(<div class="eyebrow"><a href="\.\./">)Short films(</a></div><h1>)[^<]*(</h1><p>)[^<]*(</p>)', lambda m: m.group(1) + e(U['films'][L]) + m.group(2) + e(ln) + m.group(3) + e(TAG[k][L]) + ' · ' + e(U['en'][L]) + m.group(4), body)
            title, desc = f'{ln} – {U["films"][L]}', TAG[k][L]
        else:
            body = re.sub(r'(<h1>)Short films(</h1><p>)[^<]*(</p>)', lambda m: m.group(1) + e(U['films'][L]) + m.group(2) + e(U['hero'][L]) + m.group(3), body)
            title, desc = U['films'][L], U['hero'][L]
        i = body.rindex('</main>') + len('</main>')
        kur(L, rel, title, desc, body[:i], body[i:], langs=('en', 'zh', 'hi', 'es', 'ar', 'ja', 'de'))
    print(L)

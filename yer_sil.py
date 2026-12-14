#!/usr/bin/env python3
"""Bir yeri siteden kaldırır: yer_sil.py SID SLUG HEDEF_URL(yer/... .html, yönlendirme)"""
import re, sys, json, os, subprocess
SID, SLUG, HEDEF = sys.argv[1:4]
os.chdir('/home/claude/kulturvarliklari')
LANGS = ['en','de','es','ar','zh','hi','ja']
files = subprocess.run(['git','grep','-l','-I','-E',r'%s|\b%s\b' % (SLUG, SID)], capture_output=True, text=True).stdout.split()

def eslesen(t, i):
    # i: açılış parantezi; kapanışın indeksini döndür
    ac = t[i]; kp = {'{':'}','[':']'}[ac]; d = 0; s = False; k = False
    for j in range(i, len(t)):
        c = t[j]
        if s:
            if k: k = False
            elif c == '\\': k = True
            elif c == '"': s = False
            continue
        if c == '"': s = True
        elif c in '{[': d += 1
        elif c in '}]':
            d -= 1
            if d == 0: return j
    raise ValueError

def deger_sonu(t, i):
    while t[i] in ' \n': i += 1
    if t[i] in '{[': return eslesen(t, i) + 1
    if t[i] == '"':
        j = i + 1
        while True:
            if t[j] == '\\': j += 2; continue
            if t[j] == '"': return j + 1
            j += 1
    m = re.match(r'[^,}\]]*', t[i:]); return i + m.end()

def virgul_sil(t, a, b):
    # [a,b) öğesini ve bir virgülü kaldır
    j = b
    while j < len(t) and t[j] in ' \n': j += 1
    if j < len(t) and t[j] == ',':
        return t[:a] + t[j+1:].lstrip(' ') if False else t[:a] + t[j+1:]
    i = a - 1
    while i >= 0 and t[i] in ' \n': i -= 1
    if t[i] == ',': return t[:i] + t[b:]
    return t[:a] + t[b:]

def anahtar_sil(t, key):
    while True:
        m = re.search(r'"%s"\s*:' % re.escape(key), t)
        if not m: return t
        t = virgul_sil(t, m.start(), deger_sonu(t, m.end()))

def dizi_ogesi_sil(t, ic):
    # ic dizgesini içeren en içteki [..] ya da {..} öğesini kaldır
    while True:
        k = t.find(ic)
        if k < 0: return t
        # geriye doğru en yakın açılışı bul (dengeli)
        d = 0; i = k
        while i >= 0:
            c = t[i]
            if c in ']}': d += 1
            elif c in '[{':
                if d == 0: break
                d -= 1
            i -= 1
        if i < 0 or k - i > 5000:
            print('  atlandı', ic); return t
        t = virgul_sil(t, i, eslesen(t, i) + 1)

out = []
for f in files:
    if f.endswith(('.pdf', '.jpg', '.png', '.webp', '.mp3')): continue
    if re.match(r'^((%s)/)?yer/%s\.html$' % ('|'.join(LANGS), SLUG), f): continue
    t0 = t = open(f, encoding='utf-8').read()
    # kartlar
    t = re.sub(r'<a class="pcard[^"]*" href="[^"]*?%s\.html"[^>]*>.*?</a>' % SLUG, '', t, flags=re.S)
    t = re.sub(r'<article class="ocard"[^>]*>(?:(?!</article>).)*?yer/%s\.html.*?</article>' % SLUG, '', t, flags=re.S)
    t = re.sub(r'<li>(?:(?!</li>).)*?%s(?:(?!</li>).)*</li>' % SLUG, '', t, flags=re.S)
    t = re.sub(r'<url>(?:(?!</url>).)*?/yer/%s\.html.*?</url>\n?' % SLUG, '', t, flags=re.S)
    # satır tabanlı
    if f.endswith('.txt'):
        t = '\n'.join(l for l in t.split('\n') if not re.match(r'^%s\s*\|' % SID, l))
    # JSON anahtarları ve dizi öğeleri
    t = anahtar_sil(t, SID)
    t = re.sub(r'"%s\.?",\s*' % SID, '', t)
    for ic in ['"%s"' % SID, '"%s"' % SLUG, '"yer/%s.html"' % SLUG, 'yer/%s.html"' % SLUG]:
        if ic in t: t = dizi_ogesi_sil(t, ic)
    if t != t0:
        open(f, 'w', encoding='utf-8').write(t); out.append(f)
# JSON-LD ListItem konumlarını yeniden numarala
for f in out:
    t = open(f, encoding='utf-8').read()
    if '"ListItem"' in t:
        n = iter(range(1, 100000))
        def rn(m):
            return m.group(1) + str(next(n))
        for blk in re.findall(r'"itemListElement": \[.*?\]\}', t, flags=re.S):
            n = iter(range(1, 100000))
            t = t.replace(blk, re.sub(r'("position": )\d+', rn, blk))
        open(f, 'w', encoding='utf-8').write(t)
# yer sayfaları, kâğıtlar, görseller, ses
sil = [f for f in subprocess.run(['git','ls-files'], capture_output=True, text=True).stdout.split()
       if re.search(r'(^|/)yer/%s\.html$|^ogretmen/%s-|^img/(hd/|og/|kucuk/)?%s\.|/%s-[0-9a-f]{8}\.mp3$|^og/%s' % (SLUG, SLUG, SID, SID, SLUG), f)]
subprocess.run(['git','rm','-q'] + sil)
# yönlendirme
h = open('.htaccess', encoding='utf-8').read()
kural = 'RewriteRule ^(.*/)?yer/%s\\.html$ /%s [L,R=301]\n' % (SLUG.replace('-', '-'), HEDEF)
if SLUG + '\\.html' not in h:
    i = h.index('RewriteRule ^(.*/)?yer/')
    h = h[:i] + kural + h[i:]
    open('.htaccess', 'w', encoding='utf-8').write(h)
print('değişen', len(out)); print('silinen', len(sil)); print('\n'.join(sil))
left = subprocess.run(['git','grep','-n','-I','-E',r'%s|\b%s\b' % (SLUG, SID)], capture_output=True, text=True).stdout
print('KALAN:\n' + left[:3000])

import subprocess as _sp
_sp.run(['python3', '.github/scripts/sayi_esitle.py'])

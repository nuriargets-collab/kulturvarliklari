"""Var olan bir yerin tanıtım metnini 8 dilde günceller (metin uzatma görevi).
Kullanım: python3 metin_guncelle.py uzat2     (g/uzat2.py içinde U = {sid: {tr,en,de,es,ar,zh,hi,ja}})
Güncellenir: api/texts.json, metinler.json, api/catalog.txt (ilk cümle), index.html TEXTS.s,
yer sayfaları (8 dil): meta/og açıklaması, JSON-LD description, hikâye paragrafı, KV_TEXT, ses dosyası adı.
Ses dosyası sunucuda (api/seslendir.php) ilk dinlemede yeni adla üretilir.
"""
import html, importlib, json, os, re, sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
from yer_ekle import esc, kisalt, mp3ad
from guncelle import ilk_cumle
from heceler import hecele

KOK = '/home/claude/kulturvarliklari'
DILLER = ['tr', 'en', 'de', 'zh', 'hi', 'es', 'ar', 'ja']   # metinler.json sırası


def p(x):
    return os.path.join(KOK, x)


def sayfa(sid, slug, L, eski, yeni):
    yol = p(('' if L == 'tr' else L + '/') + f'yer/{slug}.html')
    s = open(yol, encoding='utf-8').read()
    o = s
    yd = kisalt(yeni)
    n = 0
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    kd_esc = m.group(1) if m else esc(kisalt(eski))
    kd = html.unescape(kd_esc)
    SEO_KORU = True   # 17 Ara 2026: mevcut sayfaların meta/og/JSON-LD açıklamasına dokunulmaz (SEO)
    for a in (() if SEO_KORU else ('<meta name="description" content="', '<meta property="og:description" content="')):
        if a + kd_esc + '"' in s:
            s = s.replace(a + kd_esc + '"', a + esc(yd) + '"', 1); n += 1
    jd = lambda t: json.dumps(t, ensure_ascii=False)
    if not SEO_KORU and '"description": ' + jd(kd) in s:
        s = s.replace('"description": ' + jd(kd), '"description": ' + jd(yd)); n += 1
    s, k = re.subn(r'(<p class="story" id="story" lang="[^"]*">)(.*?)(</p>)',
                   lambda m: m.group(1) + (esc(hecele(yeni)) if L == 'tr' else esc(yeni)) + m.group(3), s, count=1, flags=re.S); n += k
    s, k = re.subn(r'window\.KV_TEXT=\{.*?\};', lambda m: 'window.KV_TEXT=' + json.dumps({L: yeni}, ensure_ascii=False) + ';', s, count=1, flags=re.S); n += k
    s, k = re.subn(r'ses/' + L + '/' + re.escape(sid) + r'-[0-9a-f]{8}\.mp3', 'ses/' + L + '/' + mp3ad(sid, yeni), s); n += min(k, 1)
    if s != o:
        open(yol, 'w', encoding='utf-8').write(s)
    return n


def main(modul):
    U = importlib.import_module(modul).U
    data = {x['sid']: x for x in json.load(open(p('data.json')))}
    texts = json.load(open(p('api/texts.json'), encoding='utf-8'))
    met = json.load(open(p('metinler.json'), encoding='utf-8'))
    cat = open(p('api/catalog.txt'), encoding='utf-8').read()
    idx = open(p('index.html'), encoding='utf-8').read()
    for sid, M in U.items():
        x = data[sid]
        rapor = []
        texts_eski_tr = texts[sid]['tr']
        for L in DILLER:
            yeni = M[L].strip(); eski = texts[sid][L]
            rapor.append(f'{L}:{sayfa(sid, x["slug"], L, eski, yeni)}')
            texts[sid][L] = yeni
            met[sid][DILLER.index(L)] = yeni
        # katalog ilk cümle
        satir = re.search(r'^' + re.escape(sid) + r' \|.*$', cat, re.M)
        if satir and ilk_cumle(M['tr'].strip()) != ilk_cumle(texts_eski_tr):
            parca = satir.group(0).split(' | ')
            parca[-1] = kisalt(ilk_cumle(M['tr'].strip()), 145)
            cat = cat[:satir.start()] + ' | '.join(parca) + cat[satir.end():]
        # index.html TEXTS
        m = re.search(r'"' + re.escape(sid) + r'":\{"d":(".*?"),"p":(".*?"),"s":(".*?")\}', idx)
        if False and m and ilk_cumle(M['tr'].strip()) != ilk_cumle(texts_eski_tr):   # ana sayfa kartı korunur (SEO)
            yeni_s = json.dumps(ilk_cumle(M['tr'].strip()), ensure_ascii=False)
            idx = idx[:m.start(3)] + yeni_s + idx[m.end(3):]
        print(sid, x['name'], ' '.join(rapor), f"(tr {len(M['tr'])} karakter)")
    open(p('api/texts.json'), 'w', encoding='utf-8').write(json.dumps(texts, ensure_ascii=False))
    open(p('metinler.json'), 'w', encoding='utf-8').write(json.dumps(met, ensure_ascii=False, separators=(',', ':')))
    open(p('api/catalog.txt'), 'w', encoding='utf-8').write(cat)
    open(p('index.html'), 'w', encoding='utf-8').write(idx)


if __name__ == '__main__':
    main(sys.argv[1])

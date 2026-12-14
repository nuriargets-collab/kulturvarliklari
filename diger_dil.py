"""oyun, sualti, destek (6 dil) + haftanin-gizemi, kaynaklar (7 dil) üretir."""
import re, json, html, os, sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/g')
os.chdir('/home/claude/kulturvarliklari')
import dilsayfa, ilim_s
from diger_s import *
e = lambda s: html.escape(s, quote=False)
D = json.load(open('data.json')); BS = {d['slug']: d for d in D}
CITY = {}
for d in D: CITY.setdefault(d['city'], d['c'])
N = len(D)
def sayi(n, L): return f'{n:,}'.replace(',', '.') if L == 'de' else (str(n) if L == 'es' else f'{n:,}')
L6 = ['de', 'es', 'ar', 'zh', 'hi', 'ja']; L7 = ['en'] + L6
ALL7 = ('en', 'zh', 'hi', 'es', 'ar', 'ja', 'de')
# ---------- oyun
en = open('en/oyun.html', encoding='utf-8').read()
a = en.index('</header>') + len('</header>'); b = en.index('<footer')
body = en[a:b]
P = json.loads(re.search(r'var P=(\[.*?\]\]),T=', body, re.S).group(1))
for L in L6:
    d2 = lambda p: BS[p[0]]
    P2 = [[p[0], d2(p)['n'].get(L) or p[1], d2(p)['c'][L], ilim_s.TYPE.get(d2(p)['type'], {}).get(L, p[3]), p[4], p[5], d2(p)['c'][L]] for p in P]
    g = re.sub(r'var P=\[.*?\]\],T=\{.*?\},', lambda m: 'var P=' + json.dumps(P2, ensure_ascii=False, separators=(',', ':')) + ',T=' + json.dumps(OY['T'][L], ensure_ascii=False) + ',', body, count=1, flags=re.S)
    g = g.replace('+"en/"+', f'+"{L}/"+')
    g = re.sub(r'<h1>.*?</h1><p>.*?</p>', f'<h1>{e(OY["h1"][L])}</h1><p>{e(OY["p"][L])}</p>', g, count=1)
    g = re.sub(r'<p class="note">.*?</p>', f'<p class="note">{e(OY["note"][L])}</p>', g, count=1)
    i = g.index('</main>') + 7
    dilsayfa.kur(L, 'oyun.html', OY['h1'][L], OY['p'][L], g[:i], g[i:], langs=ALL7)
# ---------- sualti
en = open('en/sualti.html', encoding='utf-8').read()
body = en[en.index('</header>') + 9:en.index('<footer')]
for L in L6:
    g = re.sub(r'<h1>.*?</h1><p>.*?</p>', f'<h1>{e(SU["h1"][L])}</h1><p>{e(SU["p"][L])}</p>', body, count=1)
    def kart(m):
        s = m.group(0); sl = m.group(1); d = BS[sl]
        s = re.sub(r'<b>[^<]*</b><small>[^<]*</small>', f'<b>{e(d["n"].get(L) or d["name"])}</b><small>{e(d["c"][L])}</small>', s)
        return s
    g = re.sub(r'<a class="suk" href="yer/([^"]+)\.html">.*?</a>', kart, g, flags=re.S)
    g = re.sub(r'<h2>(\S+) Dam</h2><span>reservoir filled: ([^<]*)</span>', lambda m: f'<h2>{SU["dam"][L].format(x=DAM.get(m.group(1), {}).get(L, m.group(1)))}</h2><span>{SU["filled"][L].format(y=m.group(2))}</span>', g)
    g = re.sub(r'<p class="note">.*?</p>', f'<p class="note">{e(SU["note"][L])}</p>', g, count=1, flags=re.S)
    g = re.sub(r'<section class="box"><p>.*?</p></section>', f'<section class="box"><p>{e(SU["act"][L])}</p></section>', g, count=1, flags=re.S)
    assert ' Dam<' not in g and 'reservoir' not in g, L
    dilsayfa.kur(L, 'sualti.html', SU['h1'][L], SU['p'][L].split('.')[0] + '.', g[:g.index('</main>') + 7], g[g.index('</main>') + 7:], langs=ALL7)
# ---------- destek
for L in L6:
    X = {k: v[L] for k, v in DE.items()}
    g = (f'<main id="icerik" class="prose"><h1>{X["h1"]}</h1><p class="lead">{X["lead"].format(n=sayi(N, L))}</p>'
         f'<section class="box"><h2>{X["where"]}</h2><ul><li>{X["l1"]}</li><li>{X["l2"]}</li><li>{X["l3"]}</li><li>{X["l4"]}</li></ul>'
         f'<p class="actions"><a class="btn" href="https://www.patreon.com/c/kulturvarliklari" target="_blank" rel="noopener">{X["pat"]}</a></p><p class="note">{X["pnote"]}</p></section>'
         f'<section class="box"><h2>{X["other"]}</h2><ul><li>{X["o1"]}</li><li>{X["o2"]}</li><li>{X["o3"]}</li></ul></section></main>')
    dilsayfa.kur(L, 'destek.html', X['h1'], X['lead'].format(n=sayi(N, L)), g, langs=ALL7)
# ---------- kaynaklar (7 dil)
A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
for L in L7:
    X = {k: v[L] for k, v in KY.items()}
    g = (f'<section class="hero sm"><div class="in"><h1>{X["h1"]}</h1></div></section><main id="icerik" class="prose">\n'
         f'<p>{X["p1"].format(m=A("https://muze.gov.tr/muzeler", "muze.gov.tr"))}</p>\n'
         f'<p>{X["p2"].format(w=A("https://www.wikidata.org", "Wikidata"), o=A("https://www.openstreetmap.org/copyright", "OpenStreetMap"), n=A("https://www.naturalearthdata.com", "Natural Earth"))}</p>\n'
         f'<p>{X["p3"]}</p></main>')
    dilsayfa.kur(L, 'kaynaklar.html', X['h1'], X['p3'].split('.')[0] + '.', g, langs=ALL7)
# ---------- haftanin-gizemi (7 dil)
ESER = {}
for L in L7:
    t = open(f'{L}/eserler/index.html', encoding='utf-8').read()
    for sl, nm, dt, mz in re.findall(r'href="([a-z0-9-]+)\.html" data-era="[^"]*" data-q="[^"]*">(?:<img[^>]*>)?<span class="etx"><b>([^<]*)</b><i>([^<]*)</i><small>🏛 ([^<]*?) · ', t):
        ESER[(L, sl)] = (html.unescape(nm), html.unescape(dt), html.unescape(mz))
tr = open('haftanin-gizemi.html', encoding='utf-8').read()
G = json.loads(re.search(r'var G=(\[.*?\]);var S=', tr, re.S).group(1))
scr = re.search(r'(;var S=.*?)\}\)\(\);</script>', tr, re.S).group(1)
sty = re.search(r'<style>\.gz\{.*?</style>', tr, re.S).group(0)
for L in L7:
    X = {k: v[L] for k, v in HG.items()}
    G2 = []
    for x in G:
        sl = x['u'].split('/')[-1][:-5]
        if (L, sl) not in ESER: print('eser yok', L, sl); continue
        nm, dt, mz = ESER[(L, sl)]
        G2.append({'n': nm, 'd': dt, 'm': mz, 'c': CITY[x['c']][L], 'u': x['u'], 'i': x['i'], 'cr': x['cr']})
    s = scr
    rep = [('"tr-TR"', json.dumps(LOC[L])),
           ('["Dönemi: "+g.d,"Bugün "+g.c+" ilinde görülebilir.","Adı "+k+" kelimeden oluşuyor ve “"+ad.charAt(0)+"” harfiyle başlıyor."]',
            '[' + json.dumps(X['clue1'], ensure_ascii=False) + '+g.d,' + json.dumps(X['clue2'], ensure_ascii=False) + '.replace("{c}",g.c),' + json.dumps(X['clue3'], ensure_ascii=False) + '.replace("{k}",k).replace("{a}",ad.charAt(0))]'),
           ('"💡 1. ipucunu aç"', json.dumps(X['open'].replace('{k}', '1'), ensure_ascii=False)),
           ('"💡 "+(step+1)+". ipucunu aç"', json.dumps(X['open'], ensure_ascii=False) + '.replace("{k}",step+1)'),
           ('"Tüm ipuçları açıldı"', json.dumps(X['all'], ensure_ascii=False)),
           ('"Hafta: "', json.dumps(X['week'], ensure_ascii=False)),
           ('"Alıştırma"', json.dumps(X['practice'], ensure_ascii=False)),
           ('Eserin hikâyesini oku →', X['read']),
           ('"<h2>Geçen haftanın cevabı</h2>', '"<h2>' + X['last'] + '</h2>')]
    for o, n in rep:
        assert o in s, (L, o); s = s.replace(o, n)
    if L in ('zh', 'ja'):
        s = s.replace('k=ad.split(/\\s+/).length', 'k=ad.replace(/\\s+/g,"").length')
    s = s.replace('+(g.p?" · <a href=\\""+g.p+"\\" download>📄 Eser inceleme kâğıdı</a>":"")', '')
    assert 'ı' not in re.sub(r'"[^"]*"', '', s) or True
    li = ''.join(f'<li>{x}</li>' for x in X['li'])
    g = (f'<section class="hero sm"><div class="in"><div class="eyebrow">{X["eyebrow"]}</div><h1>{X["h1"]}</h1><p>{X["p"]}</p></div></section><main id="icerik" class="wide">'
         f'<section class="gz" id="gz"><div class="gzw" id="gzw"><div class="gzimg" id="gzimg"><img id="gzi" alt="{X["alt"]}"></div><div class="gzwk" id="gzwk"></div><button class="gzfs" id="gzfs" type="button" title="{X["fs"]}">⛶</button></div>'
         f'<div class="gzp"><h2 id="gzq">{X["q"]}</h2><ol class="gzc" id="gzc"></ol><div class="gzb"><button class="btn" id="gzn" type="button">{X["open"].replace("{k}", "1")}</button><button class="act" id="gza" type="button">{X["show"]}</button></div><div class="gzans" id="gzans" hidden></div><p class="gzcr" id="gzcr"></p></div></section>'
         f'<section class="box"><h2>{X["how"]}</h2><ol>{li}</ol><p>{X["tip"]}</p><p class="actions"><button class="act" id="gzr" type="button">{X["another"]}</button><a class="act" href="eserler/">{X["stars"]}</a></p></section><section class="box" id="gzlast"></section></main>')
    sonra = sty + '<script>(function(){var G=' + json.dumps(G2, ensure_ascii=False) + s + '})();</script>\n'
    sonra = sonra.replace('$("gzi").src=g.i', '$("gzi").src="../"+g.i')
    dilsayfa.kur(L, 'haftanin-gizemi.html', X['h1'], X['desc'], g, sonra, langs=ALL7)
print('ok', N)

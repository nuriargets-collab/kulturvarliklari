"""Kısa karar bloklarını (.github/ek_bloklar.json) 8 dildeki sayfalara yerleştirir; tekrar çalışınca günceller.
Bloklar <!--ek:ID--> ... <!--/ek:ID--> işaretleri arasındadır. JSON'dan silinen blok sayfadan da kalkar.
Kullanım: python3 .github/scripts/ek_bloklar.py"""
import json, os, re, glob
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
B = {k: v for k, v in json.load(open('.github/ek_bloklar.json', encoding='utf-8')).items() if not k.startswith('_')}
DIL = ['tr', 'en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
STIL = 'border:1px solid #e3dccb;border-radius:12px;padding:14px 18px;margin:18px 0;background:#fffdf8;text-align:start'
ESKI = re.compile(r'\n?<!--ek:([\w-]+)-->.*?<!--/ek:\1-->', re.S)
YER = {'rota-story': (re.compile(r'(<p class="story">.*?</p>)', re.S), 'sonra'),
       'il-lead': (re.compile(r'(<p class="story lead">.*?</p>)', re.S), 'sonra'),
       'yer-sss': (re.compile(r'(<section class="box faq" id="sss">)'), 'once')}
# il sayfaları: o ilden durak geçen hazır rotaların bağlantıları (otomatik)
BAS = {'tr': 'Bu ilden geçen hazır rotalar:', 'en': 'Ready-made routes through this province:', 'de': 'Fertige Routen durch diese Provinz:',
       'es': 'Rutas listas que pasan por esta provincia:', 'ar': 'مسارات جاهزة تمر بهذه الولاية:', 'zh': '途经本省的现成路线：',
       'hi': 'इस प्रांत से गुज़रने वाले तैयार मार्ग:', 'ja': 'この県を通るおすすめコース：'}
_data = {x['slug']: x for x in json.load(open('data.json', encoding='utf-8'))}
_il_dosya = {}
for f in glob.glob('gezilecek/*.html'):
    m = re.search(r'<div class="crumb">.*?›[^›]*›\s*([^<]+)</div>', open(f, encoding='utf-8').read())
    if m: _il_dosya[m.group(1).strip()] = os.path.basename(f)
_il_rota = {}
for f in sorted(glob.glob('rotalar/*.html')):
    ad = os.path.basename(f)
    if ad in ('index.html', 'planla.html'): continue
    sl = re.findall(r'<a class="stop[^"]*"[^>]*href="\.\./yer/([a-z0-9-]+)\.html"', open(f, encoding='utf-8').read())
    for il in {_data[s]['city'] for s in sl if s in _data}:
        if il in _il_dosya: _il_rota.setdefault(_il_dosya[il], []).append(ad)
for il_f, rotalar in _il_rota.items():
    b = {'sayfa': f'gezilecek/{il_f}', 'yer': 'il-lead'}
    for L in DIL:
        linkler = []
        for r in rotalar:
            rp = f'rotalar/{r}' if L == 'tr' else f'{L}/rotalar/{r}'
            if not os.path.exists(rp): continue
            h = re.search(r'<h1>(.*?)</h1>', open(rp, encoding='utf-8').read(), re.S)
            if h: linkler.append(f'<a href="../rotalar/{r}">{h.group(1).strip()}</a>')
        if linkler: b[L] = f'<p style="margin:0"><b>{BAS[L]}</b> ' + ' · '.join(linkler) + '</p>'
    B['il-rotalar-' + il_f[:-5]] = b
sayfalar = {}
for k, b in B.items():
    for L in DIL:
        p = b['sayfa'] if L == 'tr' else f"{L}/{b['sayfa']}"
        if os.path.exists(p) and b.get(L): sayfalar.setdefault(p, []).append((k, b, L))
# işaret taşıyan ama artık listede olmayan sayfalar da temizlensin
for p in glob.glob('**/*.html', recursive=True):
    if p not in sayfalar and '<!--ek:' in open(p, encoding='utf-8').read(): sayfalar[p] = []
n = 0
for p, liste in sayfalar.items():
    s = open(p, encoding='utf-8').read(); s0 = s
    s = ESKI.sub('', s)
    for k, b, L in liste:
        rx, yon = YER[b['yer']]
        blok = f'<!--ek:{k}--><section class="ek-blok" style="{STIL}">{b[L]}</section><!--/ek:{k}-->'
        s, c = rx.subn((lambda m: m.group(1) + '\n' + blok) if yon == 'sonra' else (lambda m: blok + '\n' + m.group(1)), s, count=1)
        if not c: print('  yer bulunamadı:', p, k)
    if s != s0: open(p, 'w', encoding='utf-8').write(s); n += 1
print('ek_bloklar:', len(B), 'blok ·', n, 'sayfa güncellendi')

# yabancı dil yer sayfalarında İngilizce kalmış "Excavations and research" etiketini yerelleştir
KAZI = {'de': 'Ausgrabungen und Forschung', 'es': 'Excavaciones e investigación', 'ar': 'الحفريات والأبحاث',
        'zh': '发掘与研究', 'hi': 'उत्खनन और शोध', 'ja': '発掘と研究'}
k_n = 0
for L, ad in KAZI.items():
    for p in glob.glob(f'{L}/yer/*.html'):
        s = open(p, encoding='utf-8').read()
        if 'Excavations and research' not in s: continue
        s2 = s.replace('href="#kazi">Excavations and research', f'href="#kazi">{ad}').replace('id="kazi"><h2>Excavations and research', f'id="kazi"><h2>{ad}')
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2); k_n += 1
print('kazı etiketi yerelleştirildi:', k_n, 'sayfa')

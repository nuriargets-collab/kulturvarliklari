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

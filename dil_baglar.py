"""Verilen sayfaların tüm dil sürümlerinde hreflang + dil menüsünü 8 dile göre yeniler."""
import re, os, sys, glob
sys.path.insert(0, '/home/claude/kaynak'); import dilsayfa
os.chdir('/home/claude/kulturvarliklari')
LL = ['tr', 'en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
def isle(rel, url):
    var = [L for L in LL if os.path.exists(rel if L == 'tr' else f'{L}/{rel}')]
    if var != LL: print('eksik', rel, var); return
    for L in LL:
        p = rel if L == 'tr' else f'{L}/{rel}'
        t = open(p, encoding='utf-8').read()
        dep = rel.count('/') + (0 if L == 'tr' else 1)
        t2 = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?)+', lambda m: dilsayfa.hreflang(url, ('en', 'zh', 'hi', 'es', 'ar', 'ja', 'de')), t, count=1)
        t2 = re.sub(r'<details class="langs".*?</details>', lambda m: dilsayfa.langs_nav(url, L, '../' * dep), t2, count=1, flags=re.S)
        if t2 != t: open(p, 'w', encoding='utf-8').write(t2)
rels = ['derlemeler.html'] + sorted(os.path.basename(x) for x in glob.glob('derleme-*.html')) + ['oyun.html', 'sualti.html', 'destek.html', 'haftanin-gizemi.html', 'kaynaklar.html']
for r in rels: isle(r, r)
isle('tanitim/index.html', 'tanitim/')
for d in sorted(glob.glob('tanitim/*/index.html')):
    isle(d, d[:-len('index.html')])
print('tamam')

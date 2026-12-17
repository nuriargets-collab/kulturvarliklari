"""Kültür varlığı sayısını data.json'dan alıp ana sayfa, basın ve destek sayfalarına (8 dil) yazar.
Metin içindeki sayılar <span data-kvsay> ile işaretlenir; sayi.js bunları canlıda api/sayi.php'den günceller.
Kullanım: python3 .github/scripts/sayi_esitle.py  (depo kökünden)"""
import re, json, os, sys
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(KOK)
D = json.load(open('data.json', encoding='utf-8')); N = len(D)
ST = [N, sum(1 for x in D if x['type'] == 'Müze'), sum(1 for x in D if x['type'] == 'Ören Yeri'), len({x['city'] for x in D if x.get('region') != 'KKTC'})]
def fmt(n, L):
    if L in ('tr', 'de'): return f'{n:,}'.replace(',', '.')
    if L == 'es' and n < 10000: return str(n)
    return f'{n:,}'
KW = {'tr': r"müze|kültür varl", 'en': r'museums', 'de': r'Museen', 'es': r'museos', 'ar': r'متحف',
      'zh': r'处|座', 'hi': r'संग्रहालय', 'ja': r'の博物館|か所'}
SAY = r'(?<![\d.,])1[.,]?\d{3}(?![\d])'
SAYFALAR = ['index.html', 'basin.html', 'destek.html', 'hakkimizda.html', 'reklam.html']
degisen = []
for L in KW:
    for s in SAYFALAR:
        p = s if L == 'tr' else f'{L}/{s}'
        if not os.path.exists(p): continue
        t = open(p, encoding='utf-8').read()
        # korunan bölgeler: script, style, title ve etiket içleri (öznitelikler)
        kor = [(m.start(), m.end()) for m in re.finditer(r'<script\b.*?</script>|<style\b.*?</style>|<title>.*?</title>|<[^>]*>', t, re.S)]
        def ic(i): return any(a <= i < b for a, b in kor)
        out, son = [], 0
        kw = '|'.join('\xad?'.join(re.escape(c) for c in k) for k in KW[L].split('|'))
        rx = re.compile(r'(<span data-kvsay>)?(' + SAY + r')(</span>)?(\s?(?:' + kw + r'))', re.I)
        for m in rx.finditer(t):
            if m.group(1):  # zaten işaretli
                yeni = f'<span data-kvsay>{fmt(N, L)}</span>' + m.group(4)
            elif ic(m.start(2)):
                if '<script' in t[max(0, t.rfind('<', 0, m.start(2))):m.start(2)] or re.search(r'<script\b[^>]*>(?:(?!</script>).)*$', t[:m.start(2)], re.S):
                    continue  # betik içi: dokunma
                yeni = fmt(N, L) + m.group(4)
            else:
                yeni = f'<span data-kvsay>{fmt(N, L)}</span>' + m.group(4)
            out.append(t[son:m.start()]); out.append(yeni); son = m.end()
        out.append(t[son:]); t2 = ''.join(out)
        if s == 'index.html':
            t2 = re.sub(r'(id="xcount">)\d+<', lambda m: m.group(1) + str(N) + '<', t2)
            def st(m):
                b = re.findall(r'<div><b>[^<]*</b>', m.group(0)); r = m.group(0)
                for old, v in zip(b, ST): r = r.replace(old, f'<div><b>{v}</b>', 1)
                return r
            t2 = re.sub(r'<div class="stats">.*?</div></div>', st, t2, count=1, flags=re.S)
        if s == 'index.html':
            import collections as _c
            _R = _c.Counter(x['region'] for x in json.load(open('data.json', encoding='utf-8')))
            t2 = re.sub(r'(data-x?reg="([^"]+)">(?:(?!</button>).)*?<em>)(\d+)', lambda m: m.group(1) + str(_R.get(m.group(2), m.group(3))), t2, flags=re.S)
        if '<span data-kvsay>' in t2 and 'sayi.js' not in t2:
            t2 = t2.replace('</body>', '<script src="/sayi.js" defer></script></body>', 1) if '</body>' in t2 else t2 + '<script src="/sayi.js" defer></script>\n'
        if t2 != t:
            open(p, 'w', encoding='utf-8').write(t2); degisen.append(p)
print('sayı', N, '· güncellenen:', ' '.join(degisen) or '-')

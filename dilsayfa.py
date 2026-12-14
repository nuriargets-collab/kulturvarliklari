"""Ortak yardımcı: L/katki.html şablonunun başlık/üst menü/altlığıyla yeni bir dil sayfası kurar."""
import re, html, os
KOK = '/home/claude/kulturvarliklari'
HL = {'tr': 'tr', 'en': 'en', 'de': 'de', 'es': 'es', 'ar': 'ar', 'zh': 'zh-Hans', 'hi': 'hi', 'ja': 'ja'}
e = lambda s: html.escape(s, quote=True)
def hreflang(rel, langs=('en', 'zh', 'hi', 'es', 'ar', 'ja', 'de'), tr=True):
    B = 'https://kulturvarliklari.com.tr/'
    a = [f'<link rel="alternate" hreflang="tr" href="{B}{rel}">'] if tr else []
    a += [f'<link rel="alternate" hreflang="{HL[L]}" href="{B}{L}/{rel}">' for L in langs]
    a.append(f'<link rel="alternate" hreflang="x-default" href="{B}{rel if tr else "en/" + rel}">')
    return '\n'.join(a) + '\n'
def langs_nav(rel, cur, kok, langs=None):
    T = [('tr', 'tr', 'Türkçe', 'TR'), ('en', 'en', 'English', 'EN'), ('zh', 'zh-Hans', '中文', '中文'), ('hi', 'hi', 'हिन्दी', 'हिन्दी'), ('es', 'es', 'Español', 'ES'), ('ar', 'ar', 'العربية', 'عربي'), ('ja', 'ja', '日本語', '日本語'), ('de', 'de', 'Deutsch', 'DE')]
    if langs: T = [x for x in T if x[0] in langs]
    s = ''.join(f'<a href="{kok}{"" if c == "tr" else c + "/"}{rel}"{" class=on" if c == cur else ""} hreflang="{h}" lang="{h}" title="{n}">{k}</a>' for c, h, n, k in T)
    lab = [k for c, h, n, k in T if c == cur][0]
    return f'<details class="langs" translate="no"><summary aria-label="Language">{lab}</summary><nav aria-label="Language">{s}</nav></details>'
def kur(L, rel, title, desc, govde, sonra='', tr=True, langs=None, sablon=None):
    """govde: </header> sonrası, </main> dahil HTML. rel: L/ altındaki yol (ör. derleme-unesco.html)."""
    sp = sablon or f'{KOK}/{L}/katki.html'
    tpl = open(sp, encoding='utf-8').read()
    ta = tpl.index('</header>') + len('</header>'); tb = tpl.index('</main>') + len('</main>')
    head = tpl[:ta].replace('katki.html', rel)
    derinlik = rel.count('/')
    if derinlik:
        head = re.sub(r'((?:href|src)=")((?!https?:|/|#|data:|mailto:)[^"]*)"', lambda m: m.group(1) + '../' * derinlik + m.group(2) + '"', head)
        # dil menüsü ve canonical yeniden yazılacak
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', '', head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + f'https://kulturvarliklari.com.tr/{L}/{rel}', head)
    head = head.replace('<link rel="canonical"', hreflang(rel, langs or ('en', 'zh', 'hi', 'es', 'ar', 'ja', 'de'), tr) + '<link rel="canonical"', 1)
    head = re.sub(r'<title>[^<]*</title>', f'<title>{e(title)} | Kültür Varlıkları</title>', head, count=1)
    for p in ('<meta name="description" content="', '<meta property="og:description" content="', '<meta name="twitter:description" content="'):
        head = re.sub(re.escape(p) + r'[^"]*', lambda m: p + e(desc), head)
    for p in ('<meta property="og:title" content="', '<meta name="twitter:title" content="'):
        head = re.sub(re.escape(p) + r'[^"]*', lambda m: p + e(title) + ' | Kültür Varlıkları', head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + f'https://kulturvarliklari.com.tr/{L}/{rel}', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head = re.sub(r'<details class="langs".*?</details>', langs_nav(rel, L, '../' * (derinlik + 1), (['tr'] if tr else []) + list(langs or ['en', 'zh', 'hi', 'es', 'ar', 'ja', 'de'])), head, count=1, flags=re.S)
    alt = tpl[tb:]
    if derinlik:
        alt = re.sub(r'((?:href|src)=")((?!https?:|/|#|data:|mailto:)[^"]*)"', lambda m: m.group(1) + '../' * derinlik + m.group(2) + '"', alt)
    out = head + '\n' + govde + sonra + alt
    p = f'{KOK}/{L}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(out)
    return p

"""Yer sayfalarının üst fotoğrafına künye satırı ekler/günceller (fotokunye.json). Tekrar çalıştırılabilir."""
import re, json, glob, os, html
os.chdir('/home/claude/kulturvarliklari')
D = {d['sid']: d for d in json.load(open('data.json', encoding='utf-8'))}
K = json.load(open('fotokunye.json', encoding='utf-8'))
SL = {d['slug']: s for s, d in D.items() if d.get('img') and s in K}
ST = 'position:absolute;right:12px;bottom:8px;z-index:3;max-width:60%;font-size:11px;line-height:1.3;color:#fff;opacity:.72;text-shadow:0 1px 2px #000;text-decoration:none;text-align:right'
def satir(sid):
    k = K[sid]; a = re.sub(r'<[^>]+>', '', html.unescape(k.get('a') or '')).strip()
    a = re.sub(r'\s*\(talk\)$', '', a); a = a if len(a) <= 48 else a[:46].rstrip() + '…'
    l = (k.get('l') or '').strip(); t = '📷 ' + ' · '.join(x for x in (a, l, 'Wikimedia Commons' if 'wikimedia' in (k.get('p') or '') else '') if x)
    return f'<a class="fkun" href="{html.escape(k.get("p") or "#", quote=True)}" target="_blank" rel="noopener" style="{ST}">{html.escape(t)}</a>'
n = 0
for f in glob.glob('**/yer/*.html', recursive=True) + glob.glob('yer/*.html'):
    sl = os.path.basename(f)[:-5]
    if sl not in SL: continue
    t = open(f, encoding='utf-8').read(); t0 = t
    t = re.sub(r'<a class="fkun"[^>]*>.*?</a>', '', t)
    t, c = re.subn(r'(<section class="hero hero-place" style="[^"]*"><img [^>]*>)', lambda m: m.group(1) + satir(SL[sl]), t, count=1)
    if c and t != t0: open(f, 'w', encoding='utf-8').write(t); n += 1
print('sayfa', n, 'künyeli yer', len(SL))

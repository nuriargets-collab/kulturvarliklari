#!/usr/bin/env python3
"""ilim/*.html (Benim ilim) sayfalarını Türkçeden 7 dile üretir. Tekrar çalıştırılabilir; Türkçe sayfalara dil bağlantıları ekler."""
import re, json, html, os, sys, glob
sys.path.insert(0, '/home/claude/kaynak/g')
from ilim_s import ERA, DESC, TYPE, U
from ana_s import S as AS
KOK = '/home/claude/kulturvarliklari'; os.chdir(KOK)
LANGS = ['en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
HL = {'en': 'en', 'de': 'de', 'es': 'es', 'ar': 'ar', 'zh': 'zh-Hans', 'hi': 'hi', 'ja': 'ja'}
LOC = {'en': 'en', 'de': 'de', 'es': 'es', 'ar': 'ar', 'zh': 'zh', 'hi': 'hi', 'ja': 'ja'}
D = json.load(open('data.json')); BYSLUG = {x['slug']: x for x in D}
TX = json.load(open('api/texts.json'))
CITY = {L: {} for L in LANGS}
for x in D:
    for L in LANGS:
        v = (x.get('c') or {}).get(L)
        if v: CITY[L].setdefault(x['city'], v)
e = lambda s: html.escape(s, quote=True)
def u(k, L, **kw):
    s = U[k][L]
    for a, b in kw.items(): s = s.replace('{' + a + '}', str(b))
    return s
def il_ad(il, L): return CITY[L].get(il, il)
def num(n, L):
    n = int(str(n).replace('.', ''))
    return f'{n:,}'.replace(',', '.' if L in ('de', 'es') else ',') if L not in ('zh', 'ja') else str(n)
def ilk(t, n=150):
    if not t: return ''
    if re.search(r'[぀-ヿ一-鿿]', t): n = 60
    m = re.match(r'(.+?(?:[。！？]|[.!?।؟](?=\s|$)))', t); s = m.group(1) if m else t
    return s if len(s) <= n else (s[:n].rsplit(' ', 1)[0] if ' ' in s[:n] else s[:n]) + '…'

# ---- tarih aralıkları
BC = {'en': '{x} BC', 'de': '{x} v. Chr.', 'es': '{x} a. C.', 'ar': '{x} ق.م', 'zh': '公元前{x}年', 'hi': '{x} ई.पू.', 'ja': '紀元前{x}年'}
AD = {'en': 'AD {x}', 'de': '{x} n. Chr.', 'es': '{x} d. C.', 'ar': '{x} م', 'zh': '公元{x}年', 'hi': '{x} ई.', 'ja': '{x}年'}
def cent(n, L, bc=False):
    n = int(n)
    if L == 'en': s = f'{n}{"th" if 10 <= n % 100 <= 20 else {1:"st",2:"nd",3:"rd"}.get(n%10,"th")} century'; return s + (' BC' if bc else '')
    if L == 'de': return f'{n}. Jh.' + (' v. Chr.' if bc else '')
    if L == 'es':
        R = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX']
        return f'siglo {R[n]}' + (' a. C.' if bc else '')
    if L == 'ar': return f'القرن {n}' + (' ق.م' if bc else '')
    if L == 'zh': return ('公元前' if bc else '') + f'{n}世纪'
    if L == 'hi': return f'{n}वीं सदी' + (' ई.पू.' if bc else '')
    if L == 'ja': return ('紀元前' if bc else '') + f'{n}世紀'
TODAY = {'en': 'today', 'de': 'heute', 'es': 'hoy', 'ar': 'اليوم', 'zh': '今', 'hi': 'आज', 'ja': '現在'}
def rng(s, L):
    s = html.unescape(s)
    if s.startswith('yaklaşık'):
        a, b = re.findall(r'[\d.]+', s)
        return {'en': f'c. {num(a,L)} – {num(b,L)} years ago', 'de': f'vor ca. {num(a,L)} – {num(b,L)} Jahren', 'es': f'hace c. {num(a,L)} – {num(b,L)} años',
                'ar': f'قبل نحو {num(a,L)} – {num(b,L)} عام', 'zh': f'约{num(a,L)}–{num(b,L)}年前', 'hi': f'लगभग {num(a,L)} – {num(b,L)} वर्ष पहले', 'ja': f'約{num(a,L)}〜{num(b,L)}年前'}[L]
    if re.fullmatch(r'\d{4}', s): return s
    l, r = [x.strip() for x in s.split('–')]
    def part(p, bc_ctx):
        bc = p.startswith('MÖ'); ms = p.startswith('MS'); p = re.sub(r'^(MÖ|MS)\s*', '', p)
        if p == 'bugün': return TODAY[L], False
        m = re.match(r'(\d+)\. yüzyıl', p)
        if m: return ('C', m.group(1)), bc
        return ('N', p), bc
    lp, lbc = part(l, False); rp, rbc = part(r, False)
    if l.startswith('MÖ') and not r.startswith('MS') and r != 'bugün': rbc = True
    def fmt(p, bc):
        if isinstance(p, str): return p
        k, v = p
        if k == 'C': return cent(v, L, bc)
        return (BC if bc else AD)[L].replace('{x}', num(v, L)) if bc else num(v, L)
    if lbc and rbc and lp[0] == 'N' and rp[0] == 'N':
        return BC[L].replace('{x}', f'{num(lp[1],L)} – {num(rp[1],L)}' if L not in ('zh', 'ja') else f'{num(lp[1],L)}–{num(rp[1],L)}')
    a = fmt(lp, lbc); b = fmt(rp, rbc)
    if lbc and not rbc and rp[0] == 'N': b = AD[L].replace('{x}', num(rp[1], L))
    return f'{a} – {b}' if L not in ('zh', 'ja') else f'{a}〜{b}' if L == 'ja' else f'{a}–{b}'

# ---- yıldız eserler (diller arası)
ESER = {}
for L in LANGS:
    t = open(f'{L}/eserler/index.html', encoding='utf-8').read()
    for sl, nm, dt, mz in re.findall(r'href="([a-z0-9-]+)\.html" data-era="[^"]*" data-q="[^"]*">(?:<img[^>]*>)?<span class="etx"><b>([^<]*)</b><i>([^<]*)</i><small>🏛 ([^<]*?) · ', t):
        ESER[(L, sl)] = (nm, dt, mz)

ESER_TR = {}
_t = open('eserler/index.html', encoding='utf-8').read()
for sl, nm in re.findall(r'href="([a-z0-9-]+)\.html" data-era="[^"]*" data-q="[^"]*">(?:<img[^>]*>)?<span class="etx"><b>([^<]*)</b>', _t):
    ESER_TR[html.unescape(nm)] = sl
BYNAME = {x['name']: x for x in D}

def yol(href, L, depth_tr='../'):
    # TR ilim sayfasında "../X" → L/ilim'den: L'de varsa "../X", yoksa "../../X"
    if not href.startswith('../') or href.startswith('../../'): return href
    x = href[3:]
    if x == '' or x.startswith('#'): return href
    p = x.split('#')[0].split('?')[0]
    if p.endswith('/') or p == '': cand = f'{L}/{p}index.html'
    else: cand = f'{L}/{p}'
    if p.startswith(('img/', 'ogretmen/', 'fonts/', 'vendor/')) or not os.path.exists(cand): return '../' + href
    return href

def cevir(src, L, il, kktc):
    t = src.replace('\xad', '')
    il_l = il_ad(il, L)
    # başlık (h2/h1/JSON)
    def bas(m):
        s = html.unescape(m.group(0))
        if 'yüz binlerce' in s: return e(u('title_h', L, il=il_l))
        if 'zaman yolculuğu' in s: return e(u('title_z', L, il=il_l))
        n = re.search(r'([\d.]+) yılı', s).group(1)
        return e(u('title_y', L, il=il_l, n=num(n, L)))
    t = re.sub(re.escape(e(il)).replace("'", "(?:'|&#x27;)") + r"(?:'|&#x27;)[a-zığüşöç]{1,3} (?:[\d.]+ yılı|yüz binlerce yılı|zaman yolculuğu)", bas, t)
    t = re.sub(re.escape(il) + r"'[a-zığüşöç]{1,3} (?:[\d.]+ yılı|yüz binlerce yılı|zaman yolculuğu)", lambda m: u('title_h', L, il=il_l) if 'yüz binlerce' in m.group(0) else u('title_z', L, il=il_l) if 'zaman yolculuğu' in m.group(0) else u('title_y', L, il=il_l, n=num(re.search(r'([\d.]+) yılı', m.group(0)).group(1), L)), t)
    eyeb = u('eyebrow', L, il=il_l) + (' · ' + U['kktc'][L] if kktc else '')
    t = re.sub(r'<div class="eyebrow">Benim ilim · [^<]*</div>', f'<div class="eyebrow">{e(eyeb)}</div>', t)
    t = re.sub(r'<p>' + re.escape(e(il)) + r'(?: \(KKTC\))? topraklarında[^<]*</p>', f'<p>{e(u("lead", L, il=il_l))}</p>', t)
    t = re.sub(r'<div class="crumb"><a href="\.\./">Ana sayfa</a> › <a href="\.\./ilim/">Benim ilim</a> › [^<]*</div>',
               f'<div class="crumb"><a href="../">{e(U["home"][L])}</a> › <a href="../ilim/">{e(U["my"][L])}</a> › {e(il_l)}</div>', t)
    t = re.sub(r'⏳ ~([\d.]+) yıl', lambda m: u('st_y', L, n=num(m.group(1), L)), t)
    t = t.replace('⏳ yüz binlerce yıl', U['st_h'][L])
    t = re.sub(r'🗓 (\d+) dönem', lambda m: u('st_d', L, n=m.group(1)), t)
    t = re.sub(r'📍 (\d+) tarihi yer', lambda m: u('st_p', L, n=m.group(1)), t)
    t = re.sub(r'⭐ (\d+) yıldız eser', lambda m: u('st_e', L, n=m.group(1)), t)
    t = t.replace('İlinin zaman yolculuğunu tek bir kartta paylaş: Instagram hikâyesi, WhatsApp durumu…', e(U['share_p'][L]))
    t = t.replace('>Kartımı oluştur<', f'>{e(U["share_b"][L])}<')
    # dönemler
    def era(m):
        h, r, p = m.group(1), m.group(2), m.group(3)
        hh = ERA.get(html.unescape(h), {}).get(L, h)
        pp = html.unescape(p)
        if pp in DESC: pp = DESC[pp][L]
        else:
            mm = re.match(r'(.+?) ilinde Kültür Varlıkları rehberinde (\d+) tarihi yer ve müze(?:, (\d+) doğal alan)? var\.', pp)
            if mm: pp = u('today_pn', L, il=il_l, n=mm.group(2), m=mm.group(3)) if mm.group(3) else u('today_p', L, il=il_l, n=mm.group(2))
        rr = r if r == '2026' else e(rng(r, L))
        return f'<h2>{e(hh)}</h2><div class="rng">{rr}</div><p>{e(pp)}</p>'
    t = re.sub(r'<h2>([^<]*)</h2><div class="rng">([^<]*)</div><p>(.*?)</p>', era, t)
    # kartlar: yer adları ve tür etiketleri
    def kart(m):
        sl, body = m.group(2), m.group(3)
        x = BYSLUG.get(sl)
        if x: body = re.sub(r'<b>[^<]*</b>', f'<b>{e(x["n"].get(L) or x["name"])}</b>', body, count=1)
        def tur(mm):
            s = html.unescape(mm.group(1))
            m2 = re.match(r'(.+?) · UNESCO (\d{4})$', s)
            if m2: return f'<span>{e(TYPE.get(m2.group(1), {}).get(L, m2.group(1)))} · UNESCO {m2.group(2)}</span>'
            m3 = re.match(r'(.+?) · ~(\d+) km$', s)
            if m3: return f'<span>{e(il_ad(m3.group(1), L))} · ~{m3.group(2)} km</span>'
            return f'<span>{e(TYPE.get(s, {}).get(L, s))}</span>'
        body = re.sub(r'(?<=</b>)<span>([^<]*)</span>', tur, body, count=1)
        body = re.sub(r'<span class=tg>[^<]*</span>', lambda mm: f'<span class="tg">{e(ilk((TX.get(x["sid"]) or {}).get(L, ""), 110))}</span>' if x else '', body)
        body = re.sub(r'<span class="tg">([^<]*)</span>', lambda mm: '<span class="tg">' + e(il_ad(re.match(r'(.+?) · ~(\d+) km', html.unescape(mm.group(1))).group(1), L)) + ' · ~' + re.match(r'(.+?) · ~(\d+) km', html.unescape(mm.group(1))).group(2) + ' km</span>' if re.match(r'.+? · ~\d+ km$', html.unescape(mm.group(1))) else mm.group(0), body)
        return m.group(1) + body + '</a>'
    t = re.sub(r'(<a class="pcard" href="\.\./yer/([a-z0-9-]+)\.html">)(.*?)</a>', kart, t, flags=re.S)
    def star(m):
        sl = m.group(2); v = ESER.get((L, sl))
        body = m.group(3)
        if not v:
            def fb(mm):
                b0 = html.unescape(mm.group(1)); dt = html.unescape(mm.group(2)); mz = html.unescape(mm.group(3)).replace('Bugün: ', '')
                x = BYNAME.get(mz); mzl = (x['n'].get(L) or x['name']) if x else mz
                r = re.match(r'MÖ (\d+)\.–(\d+)\. yüzyıl', dt)
                if r: dt = cent(r.group(1), L, True).replace(' BC', '') + '–' + cent(r.group(2), L, True) if L == 'en' else cent(r.group(1), L, True) + ' – ' + cent(r.group(2), L, True)
                return f'<b>{e(b0)}</b><span>{e(dt)}</span><span class="tg">{e(u("today", L, x=mzl))}</span>'
            body = re.sub(r'<b>([^<]*)</b><span>([^<]*)</span><span class="tg">([^<]*)</span>', fb, body)
        if v:
            nm, dt, mz = v
            body = re.sub(r'<b>[^<]*</b><span>[^<]*</span><span class="tg">[^<]*</span>', f'<b>{e(html.unescape(nm))}</b><span>{e(html.unescape(dt))}</span><span class="tg">{e(u("today", L, x=html.unescape(mz)))}</span>', body)
        return m.group(1) + body + '</a>'
    t = re.sub(r'(<a class="pcard star" href="\.\./eserler/([a-z0-9-]+)\.html">)(.*?)</a>', star, t, flags=re.S)
    # kutular ve bağlantılar
    t = re.sub(r'(<a class="act" href="\.\./gezilecek/[a-z-]+\.html">)[^<]*(</a>)', lambda m: m.group(1) + e(u('gez', L, il=il_l)) + m.group(2), t)
    t = re.sub(r'(<a class="act" href="\.\./ogretmen/[^"]*" download>)[^<]*(</a>)', lambda m: m.group(1) + e(u('ws', L, il=il_l)) + m.group(2), t)
    t = t.replace('>Okul gezisi planla<', f'>{e(U["trip"][L])}<')
    t = t.replace('<h2>Bütün dönemleri anlatan yerler</h2>', f'<h2>{e(U["all_h"][L])}</h2>')
    t = re.sub(r'<p>Bu müze ve alanlarda [^<]*</p>', f'<p>{e(u("all_p", L, il=il_l))}</p>', t)
    t = t.replace('<h2>Doğal güzellikler</h2>', f'<h2>{e(U["nat"][L])}</h2>')
    t = t.replace('<h2>Komşu illerden</h2>', f'<h2>{e(U["nb_h"][L])}</h2>')
    t = re.sub(r'<p>[^<]* ilinden sitemizde henüz az yer var\.[^<]*</p>', f'<p>{e(u("nb_p", L, il=il_l))}</p>', t)
    t = re.sub(r'<h2>[^<]* ilinde eksik gördüğünüz bir yer var mı\?</h2>', f'<h2>{e(u("miss_h", L, il=il_l))}</h2>', t)
    t = t.replace('Bu sayfa sitemizdeki kayıtlardan oluşuyor. İlinizde eklenmesini istediğiniz bir müze, ören yeri ya da tarihi yapı varsa ', e(U['miss_p'][L]))
    t = t.replace('>bize yazın<', f'>{e(U["write"][L])}<')
    t = re.sub(r'Dönem açıklamaları Anadolu tarihinin[^<]*için ', e(U['foot_a'][L]), t)
    t = re.sub(r'Dönem açıklamaları Kıbrıs tarihinin[^<]*için ', e(U['foot_c'][L]), t)
    t = t.replace('>kaynaklar</a>.', f'>{e(U["sources"][L])}</a>.').replace('>kaynaklar</a>', f'>{e(U["sources"][L])}</a>')
    t = re.sub(r'\+ (\d+) yer daha:', lambda m: e(u('more', L, n=m.group(1))), t)
    t = t.replace('>tüm liste<', f'>{e(U["all"][L])}<')
    # yollar
    t = re.sub(r'((?:href|src)=")(\.\./[^"]*)"', lambda m: m.group(1) + yol(m.group(2), L) + '"', t)
    return t

def kart_js(t, L, il, il_l, body=''):
    m = re.search(r'window\.ILIM=(\{.*?\});', t)
    if not m: return t
    d = json.loads(m.group(1))
    tt = re.search(r'<div class="sharebox"><div><h2>([^<]*)</h2>', body)
    d['title'] = html.unescape(tt.group(1)) if tt else il_l
    rows = []
    for h, p in d['rows']:
        x = BYNAME.get(p)
        nm = (x['n'].get(L) or x['name']) if x else p
        if not x and p in ESER_TR and (L, ESER_TR[p]) in ESER: nm = html.unescape(ESER[(L, ESER_TR[p])][0])
        rows.append([ERA.get(h, {}).get(L, h), nm])
    d['rows'] = rows; d['img'] = '../' + d['img'] if d.get('img', '').startswith('../img') else d.get('img')
    t = t[:m.start(1)] + json.dumps(d, ensure_ascii=False) + t[m.end(1):]
    t = t.replace("'BENİM İLİM'", json.dumps(U['card_top'][L], ensure_ascii=False)).replace("toLocaleUpperCase('tr')", f"toLocaleUpperCase('{L}')")
    t = t.replace("'Sen de ilinin zaman yolculuğunu keşfet → /ilim'", json.dumps(U['card_bot'][L], ensure_ascii=False))
    t = t.replace("'Kart indirildi. Instagram hikâyesine ya da WhatsApp durumuna ekleyebilirsin.'", json.dumps(U['card_ok'][L], ensure_ascii=False))
    return t

def sablon(L, il_slug):
    p = f'{L}/gezilecek/{il_slug}.html'
    if not os.path.exists(p): p = f'{L}/gezilecek/index.html'
    return open(p, encoding='utf-8').read(), p

def hreflang(rel):
    a = [f'<link rel="alternate" hreflang="tr" href="https://kulturvarliklari.com.tr/{rel}">']
    for L in ['en', 'zh', 'hi', 'es', 'ar', 'ja', 'de']: a.append(f'<link rel="alternate" hreflang="{HL[L]}" href="https://kulturvarliklari.com.tr/{L}/{rel}">')
    a.append(f'<link rel="alternate" hreflang="x-default" href="https://kulturvarliklari.com.tr/{rel}">')
    return '\n'.join(a) + '\n'

def langs_nav(rel, cur, kok):
    T = [('tr', 'tr', 'Türkçe', 'TR'), ('en', 'en', 'English', 'EN'), ('zh', 'zh-Hans', '中文', '中文'), ('hi', 'hi', 'हिन्दी', 'हिन्दी'), ('es', 'es', 'Español', 'ES'), ('ar', 'ar', 'العربية', 'عربي'), ('ja', 'ja', '日本語', '日本語'), ('de', 'de', 'Deutsch', 'DE')]
    s = ''.join(f'<a href="{kok}{"" if c == "tr" else c + "/"}{rel}"{" class=on" if c == cur else ""} hreflang="{h}" lang="{h}" title="{n}">{k}</a>' for c, h, n, k in T)
    lab = dict(T)[cur] if False else [k for c, h, n, k in T if c == cur][0]
    return f'<details class="langs" translate="no"><summary aria-label="Language">{lab}</summary><nav aria-label="Language">{s}</nav></details>'

def sayfa(trf, L):
    src = open(trf, encoding='utf-8').read()
    slug = os.path.basename(trf)[:-5]
    idx = slug == 'index'
    m = re.search(r'<div class="eyebrow">Benim ilim · ([^<·]+?)(?: · KKTC)?</div>', src.replace('\xad', ''))
    il = m.group(1).strip() if m else ''
    kktc = '· KKTC' in src[:200000] and not idx and 'Kıbrıs tarihinin' in src.replace('\xad', '')
    tpl, tp = sablon(L, 'index' if idx else slug)
    # gövde: </header> ile </main> arası + sonrasındaki ILIM betiği
    s0 = src.replace('\xad', '')
    a = s0.index('</header>') + len('</header>'); b = s0.index('</main>') + len('</main>')
    body = s0[a:b]
    js = ''
    mj = re.search(r'<script>window\.ILIM=.*?</script>', s0, re.S)
    if mj: js = mj.group(0)
    mi = re.search(r'<script>document\.getElementById\("ilsel"\).*?</script>', s0, re.S)
    if mi: js += mi.group(0)
    il_l = il_ad(il, L) if il else ''
    if idx: body = cevir_idx(body, L)
    else:
        body = cevir(body, L, il, kktc); js = kart_js(js, L, il, il_l, body)
    ta = tpl.index('</header>') + len('</header>'); tb = tpl.index('</main>') + len('</main>')
    head = tpl[:ta]
    rel = f'ilim/{slug}.html'
    trel = os.path.relpath(tp, L)  # gezilecek/x.html
    head = head.replace(trel, rel).replace('gezilecek/index.html', rel)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', '', head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + f'https://kulturvarliklari.com.tr/{L}/{rel}', head)
    head = head.replace('<link rel="canonical"', hreflang(rel) + '<link rel="canonical"', 1)
    if idx:
        tit = U['idx_t'][L]; desc = AS[L]['il_h'] + ' ' + AS[L]['il_p']
    else:
        tit = html.unescape(re.search(r'<h1>([^<]*)</h1>', body).group(1)); desc = u('lead', L, il=il_l)
    head = re.sub(r'<title>[^<]*</title>', f'<title>{e(tit)} | Kültür Varlıkları</title>', head, count=1)
    for p in ('<meta name="description" content="', '<meta property="og:description" content="', '<meta name="twitter:description" content="'):
        head = re.sub(re.escape(p) + r'[^"]*', lambda m: p + e(desc), head)
    for p in ('<meta property="og:title" content="', '<meta name="twitter:title" content="'):
        head = re.sub(re.escape(p) + r'[^"]*', lambda m: p + e(tit) + ' | Kültür Varlıkları', head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + f'https://kulturvarliklari.com.tr/{L}/{rel}', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head = re.sub(r'<details class="langs".*?</details>', langs_nav(rel, L, '../../'), head, count=1, flags=re.S)
    out = head + body + '\n' + js + tpl[tb:]
    os.makedirs(f'{L}/ilim', exist_ok=True)
    open(f'{L}/ilim/{slug}.html', 'w', encoding='utf-8').write(out)
    return il

IDX = {
'h1': AS, }
def cevir_idx(t, L):
    t = re.sub(r'<div class="eyebrow">Benim ilim</div>', f'<div class="eyebrow">{e(U["my"][L])}</div>', t)
    t = re.sub(r'<h1>[^<]*</h1>', f'<h1>{e(AS[L]["il_h"])}</h1>', t, count=1)
    hp = {'en': 'A journey of thousands of years for Türkiye’s 81 provinces and the 6 districts of Northern Cyprus: from the first villages to the Republic, with places you can visit today and star pieces from every period. Then create and share your own card.',
          'de': 'Eine Reise durch Jahrtausende für die 81 Provinzen der Türkei und die 6 Bezirke Nordzyperns: von den ersten Dörfern bis zur Republik, mit heute besuchbaren Orten und Meisterwerken jeder Epoche. Zum Schluss eigene Karte erstellen und teilen.',
          'es': 'Un viaje de miles de años por las 81 provincias de Turquía y los 6 distritos del norte de Chipre: de las primeras aldeas a la República, con lugares que visitar hoy y piezas estrella de cada época. Al final, crea y comparte tu tarjeta.',
          'ar': 'رحلة عبر آلاف السنين في ولايات تركيا الـ81 وأقضية شمال قبرص الست: من القرى الأولى إلى الجمهورية، مع أماكن يمكن زيارتها اليوم وقطع نجمة من كل حقبة. ثم أنشئ بطاقتك وشاركها.',
          'zh': '土耳其81个省和北塞浦路斯6个区的千年之旅：从最早的村落到共和国时代，各个时期今天可参观的地方和明星文物。最后制作并分享你自己的卡片。',
          'hi': 'तुर्किये के 81 प्रांतों और उत्तरी साइप्रस के 6 ज़िलों की हज़ारों वर्षों की यात्रा: पहले गाँवों से गणराज्य तक, हर काल के आज देखे जा सकने वाले स्थान और प्रमुख कृतियाँ। अंत में अपना कार्ड बनाकर साझा करें।',
          'ja': 'トルコの81県と北キプロスの6地区をめぐる数千年の旅。最初の村から共和国まで、各時代の今訪ねられる場所と名品を紹介します。最後に自分のカードを作って共有しましょう。'}[L]
    t = re.sub(r'(<section class="hero sm"><div class="in">.*?<p>)[^<]*(</p>)', lambda m: m.group(1) + e(hp) + m.group(2), t, count=1, flags=re.S)
    t = t.replace('aria-label="İl seçin"', f'aria-label="{e(AS[L]["il_sel"])}"').replace('>İlini seç…<', f'>{e(AS[L]["il_sel"])}<')
    t = t.replace('>Zaman yolculuğuna başla ▸<', '>' + e({'en': 'Start the journey', 'de': 'Zeitreise starten', 'es': 'Empezar el viaje', 'ar': 'ابدأ الرحلة', 'zh': '开始时光之旅', 'hi': 'यात्रा शुरू करें', 'ja': '旅を始める'}[L]) + ' ▸<')
    t = t.replace('>En eski tarihten bugüne 81 il<', '>' + e({'en': '81 provinces, from the oldest history to today', 'de': '81 Provinzen – von der ältesten Geschichte bis heute', 'es': '81 provincias, de la historia más antigua a hoy', 'ar': '81 ولاية من أقدم التاريخ إلى اليوم', 'zh': '81个省：从最古老的历史到今天', 'hi': '81 प्रांत: सबसे पुराने इतिहास से आज तक', 'ja': '最古の歴史から現在まで：81県'}[L]) + '<')
    t = t.replace('>Kuzey Kıbrıs Türk Cumhuriyeti<', '>' + e(U['kktc'][L]) + '<').replace('<optgroup label="KKTC">', f'<optgroup label="{e(U["kktc"][L])}">')
    t = t.replace('<optgroup label="Türkiye">', '<optgroup label="Türkiye">')
    def opt(m): return f'<option value="{m.group(1)}">{e(il_ad(html.unescape(m.group(2)), L))}</option>'
    t = re.sub(r'<option value="([a-z]+)">([^<]*)</option>', opt, t)
    def grd(m):
        nm = e(il_ad(html.unescape(m.group(2)), L)); s = html.unescape(m.group(3))
        parts = []
        for p in s.split(' · '):
            if p == 'yüz binlerce yıl': parts.append(U['st_h'][L][2:])
            elif re.match(r'~[\d.]+ yıl', p): parts.append(u('st_y', L, n=num(re.search(r'[\d.]+', p).group(0), L))[2:])
            elif re.match(r'\d+ dönem', p): parts.append(u('st_d', L, n=p.split()[0])[2:])
            else: parts.append(p)
        return f'<a href="{m.group(1)}"><b>{nm}</b><span>{e(" · ".join(parts))}</span></a>'
    t = re.sub(r'<a href="([a-z]+\.html)"><b>([^<]*)</b><span>([^<]*)</span></a>', grd, t)
    t = re.sub(r'((?:href|src)=")(\.\./[^"]*)"', lambda m: m.group(1) + yol(m.group(2), L) + '"', t)
    return t

if __name__ == '__main__':
    fs = sorted(glob.glob('ilim/*.html'))
    for L in LANGS:
        for f in fs: sayfa(f, L)
        print(L, len(fs))
    # Türkçe sayfalar: hreflang ve dil menüsü
    for f in fs:
        slug = os.path.basename(f)[:-5]; rel = f'ilim/{slug}.html'
        t = open(f, encoding='utf-8').read()
        t = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?)+', '', t)
        t = t.replace('<link rel="canonical"', hreflang(rel) + '<link rel="canonical"', 1)
        t = re.sub(r'<details class="langs".*?</details>', langs_nav(rel, 'tr', '../'), t, count=1, flags=re.S)
        open(f, 'w', encoding='utf-8').write(t)
    print('tr tamam')

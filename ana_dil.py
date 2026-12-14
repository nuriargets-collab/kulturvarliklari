#!/usr/bin/env python3
"""Türkçe dışındaki 7 ana sayfayı Türkçe düzene getirir: slayt, Benim ilim şeridi, istatistik, ilham kartları,
rehber bandı, sesli tur ve Rehbere sor. Tekrar çalıştırılabilir (<!--ana--> işaretleri)."""
import json, re, html, os, sys
sys.path.insert(0, '/home/claude/kaynak/g')
from ana_s import S
KOK = '/home/claude/kulturvarliklari'; os.chdir(KOK)
V = sys.argv[1] if len(sys.argv) > 1 else '20261214e'
D = {x['sid']: x for x in json.load(open('data.json'))}
TX = json.load(open('api/texts.json'))
F = ["EFS01", "SGT01", "GRM01", "PMK01", "ASP01", "Y073", "TRV01", "BGO02", "AKR01", "SML01", "Y034", "ANI01", "PRG01", "IAR01", "Y126", "MEV01", "AFR01", "Y113", "KAU02", "HAR01", "Y280", "MYR01", "Y230", "Y228"]
ICARD = ['ASP01', 'GZN01', 'DKY01', 'BGO02', 'PTR01', 'AKR01']
VOICE = {'en': 'en-GB', 'de': 'de-DE', 'es': 'es-ES', 'ar': 'ar-SA', 'zh': 'zh-CN', 'hi': 'hi-IN', 'ja': 'ja-JP'}
e = lambda s: html.escape(s, quote=True)
tr_index = open('index.html').read()
ilsel = re.search(r'(<optgroup label="Türkiye">.*?</select>)', tr_index, re.S).group(1)

def ilk(t, n=170):
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t): n = 70
    m = re.match(r'(.+?(?:[。！？]|[.!?।؟](?=\s|$)))', t)
    s = m.group(1) if m else t
    return s if len(s) <= n else (s[:n].rsplit(' ', 1)[0] if ' ' in s[:n] else s[:n]) + '…'

def nm(x, L): return x['n'].get(L) or x['name']
def ct(x, L): return (x.get('c') or {}).get(L) or x['city']

for L, s in S.items():
    f = f'{L}/index.html'; t = open(f).read()
    rtl = L == 'ar'
    # ---- slayt
    sl = []
    for i, sid in enumerate(F):
        x = D[sid]; tx = (TX.get(sid) or {}).get(L) or ''
        a = 'src' if i == 0 else 'data-src'; b = 'srcset' if i == 0 else 'data-srcset'
        sl.append(f'<div class="slide{" active" if i == 0 else ""}" aria-hidden="{"false" if i == 0 else "true"}"{"" if i == 0 else " inert"}><div class="art"><img class="bgimg" {a}="../img/hd/{sid}.jpg" {b}="../img/{sid}.jpg 640w, ../img/md/{sid}.jpg 1280w, ../img/hd/{sid}.jpg 1920w" sizes="100vw" alt="{e(nm(x, L))}"{" fetchpriority=\"high\"" if i == 0 else " loading=\"lazy\""}></div><div class="shade"></div>'
                  f'<div class="txt"><div class="eyebrow">{e(ct(x, L))}</div><h2>{e(nm(x, L))}</h2><p>{e(ilk(tx))}</p><div class="actions"><a class="btn btn-gold" href="yer/{x["slug"]}.html">{e(s["explore"])}</a><button type="button" class="btn btn-ghost" data-tour="{i}"><svg class="play-ic" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg> {e(s["listen"])}</button></div></div></div>')
    ctrl = (f'<div class="ctrl"><div class="counter" id="counter">01 / {len(F):02d}</div><div class="dots">' +
            ''.join(f'<button class="dot{" active" if i == 0 else ""}" aria-label="{e(s["slide"])} {i+1}" data-go="{i}"><span></span></button>' for i in range(len(F))) +
            f'</div><div class="arrows"><button class="arrow" id="prev" aria-label="{e(s["prev"])}">{"›" if rtl else "‹"}</button><button class="arrow" id="next" aria-label="{e(s["next"])}">{"‹" if rtl else "›"}</button></div></div>')
    slider = f'<section class="slider" id="slider" aria-roledescription="carousel">{"".join(sl)}{ctrl}</section>'
    # ---- Benim ilim
    ilim = (f'<section class="ilimband" style="max-width:1440px;margin:22px auto 0;padding:0 clamp(16px,4vw,48px)"><div style="background:#16120f;color:#fff;border-radius:18px;padding:20px 24px;display:flex;gap:16px;align-items:center;flex-wrap:wrap"><div style="flex:1;min-width:240px"><div style="color:#e0b95a;font-size:12px;font-weight:800;letter-spacing:.12em">{e(s["il_tag"])}</div><b style="font-family:Cormorant Garamond,Georgia,serif;font-size:28px;line-height:1.1;display:block;margin-top:4px">{e(s["il_h"])}</b><span style="opacity:.85;font-size:14.5px">{e(s["il_p"])}</span></div>'
            f'<select id="ilimSel" aria-label="{e(s["il_sel"])}" style="font:inherit;font-size:16px;padding:10px 12px;border-radius:10px;min-height:46px;max-width:100%" onchange="if(this.value)location.href=\'../ilim/\'+this.value+\'.html\'"><option value="">{e(s["il_sel"])}</option>{ilsel}<a href="../ilim/" style="color:#e0b95a;font-weight:700">{e(s["il_all"])}</a></div></section>')
    # ---- istatistik + ilham + rehber bandı
    vals = list(D.values())
    st = [len(vals), sum(1 for x in vals if x['type'] == 'Müze'), sum(1 for x in vals if x['type'] == 'Ören Yeri'), len({x['city'] for x in vals})]
    stats = '<div class="stats">' + ''.join(f'<div><b>{n}</b><span>{e(lbl)}</span></div>' for n, lbl in zip(st, s['st'])) + '</div>'
    cards = ''.join(f'<button type="button" class="icard" data-q="{e(q)}"><img loading="lazy" src="../img/md/{sid}.jpg" alt="{e(nm(D[sid], L)) if sid in D else ""}"><span>{e(c)}</span></button>' for sid, c, q in zip(ICARD, s['cards'], s['q']))
    gband = f'<a class="gband" href="#rehber" data-ask-focus><span class="gi" aria-hidden="true">🤖</span><span><span class="eyebrow">{e(s["g_tag"])}</span><b>{e(s["g_b"])}</b><em>{e(s["g_em"])}</em></span><i>{e(s["g_i"])}</i></a>'
    ilham = f'<section class="ilham" aria-labelledby="ilhamh">{stats}<div class="ihd"><span class="eyebrow">{e(s["insp"])}</span><h2 id="ilhamh">{e(s["insp_h"])}</h2></div><div class="igrid">{cards}</div>{gband}</section>'
    ust = f'<!--ana-->{slider}\n{ilim}\n{ilham}<!--/ana-->'
    # ---- sesli tur + rehber
    feat = (f'<!--ana2--><section class="features" id="ozellikler"><div class="feat"><div class="ftag">{e(s["t_tag"])}</div><h4>{e(s["t_h"])}</h4><p>{e(s["t_p"])}</p><div class="frow"><button type="button" class="btn btn-terra" id="tourStart">{e(s["t_btn"])}</button></div></div>'
            f'<div class="feat guide" id="rehber"><div class="ftag">{e(s["g_tag"])}</div><h4>{e(s["a_h"])}</h4><div class="chat" id="chat" aria-live="polite"></div><form class="askform" id="askForm"><input id="askIn" autocomplete="off" placeholder="{e(s["a_ph"])}" aria-label="{e(s["a_ph"])}"><button class="btn btn-terra" type="submit">{e(s["a_btn"])}</button></form>'
            f'<div class="fchips">' + ''.join(f'<button type="button" data-ask="{e(q)}">{e(q)}</button>' for q in s['a_chips']) + f'</div><div class="gnote">{e(s["a_note"])}</div></div></section><!--/ana2-->')
    tour = [[nm(D[sid], L), (TX.get(sid) or {}).get(L) or '', D[sid]['slug'], f'img/{sid}.jpg', sid] for sid in F]
    cfg = {'lang': L, 'rtl': rtl, 'voice': VOICE[L], 'tour': tour, 's': {k: s[k] for k in ('prev', 'next', 'tour', 't_unsup', 't_novoice', 'a_hi', 'a_err', 'a_busy')}}
    scr = f'<!--ana3--><script>window.KV_ANA={json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")};</script><script src="../ana.js?v={V}" defer></script><!--/ana3-->'
    css = f'<!--ana4--><link rel="stylesheet" href="../ana.css?v={V}"><!--/ana4-->'
    # ---- yerleştir
    for a, b in (('<!--ana-->', '<!--/ana-->'), ('<!--ana2-->', '<!--/ana2-->'), ('<!--ana3-->', '<!--/ana3-->'), ('<!--ana4-->', '<!--/ana4-->')):
        t = re.sub(re.escape(a) + '.*?' + re.escape(b) + r'\n?', '', t, flags=re.S)
    if '<section class="hero">' in t:
        i = t.index('<section class="hero">'); j = t.index('</section>', i) + len('</section>')
        hero = t[i:j]
        h1 = re.search(r'<h1>(.*?)</h1>', hero).group(1)
        t = t[:i] + f'<h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">{h1}</h1>\n<!--hero-gizli-->' + t[j:]
    t = t.replace('<!--hero-gizli-->', '<!--hero-gizli-->' + ust, 1)
    i = t.index('</main>', t.index('id="kesfet"')); t = t[:i] + feat + t[i:]
    t = t.replace('</head>', css + '</head>', 1)
    t = t.replace('</body>', scr + '</body>', 1)
    open(f, 'w').write(t); print(L, len(t))

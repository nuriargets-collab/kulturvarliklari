"""Ziyaret durumu (açık değil / kısmen / belirsiz) — tek kaynak: durum.json  (15 Ara 2026)
durum.json: {SID: {"d": "kapali|kismen|belirsiz", "t": "YYYY-AA-GG (son kontrol)", "k": "kaynak URL", "not": {dil: metin}}}
Listede olmayan yer = normal (açık) kabul edilir. Bir yer yeniden açılınca kaydı silin; betik uyarıyı kaldırır.
Her dildeki yer sayfasında:
  • kırıntı çubuğunun altına tek tip uyarı kutusu (durum + not + son kontrol tarihi + kaynak) yazar / günceller / kaldırır
  • "kapali" ise SSS'den ziyaret süresi ve MüzeKart sorularını (görünen + JSON-LD) çıkarır
Yayın iş akışı her yayında çalıştırır. Kullanım: python3 .github/scripts/durum_uygula.py"""
import json, os, re, html
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
LS = ['en', 'de', 'es', 'ar', 'zh', 'hi', 'ja', 'tr']   # tr en sonda: SSS indeksleri TR'den okunur
ET = {'kapali': {'tr': 'Ziyarete kapalı', 'en': 'Closed to visitors', 'de': 'Für Besucher geschlossen', 'es': 'Cerrado a las visitas', 'ar': 'مغلق أمام الزوار', 'zh': '暂停开放', 'hi': 'आगंतुकों के लिए बंद', 'ja': '見学不可'},
      'kismen': {'tr': 'Kısmen açık', 'en': 'Partly open', 'de': 'Teilweise geöffnet', 'es': 'Parcialmente abierto', 'ar': 'مفتوح جزئيًا', 'zh': '部分开放', 'hi': 'आंशिक रूप से खुला', 'ja': '一部見学可'},
      'belirsiz': {'tr': 'Açık olup olmadığı belirsiz', 'en': 'Opening status uncertain', 'de': 'Öffnungsstatus unklar', 'es': 'Estado de apertura incierto', 'ar': 'حالة الفتح غير مؤكدة', 'zh': '开放状态不确定', 'hi': 'खुलने की स्थिति अनिश्चित', 'ja': '開館状況は不明'}}
SK = {'tr': 'Son kontrol', 'en': 'Last checked', 'de': 'Zuletzt geprüft', 'es': 'Última comprobación', 'ar': 'آخر تحقق', 'zh': '最后核实', 'hi': 'अंतिम जाँच', 'ja': '最終確認'}
KY = {'tr': 'Kaynak', 'en': 'Source', 'de': 'Quelle', 'es': 'Fuente', 'ar': 'المصدر', 'zh': '来源', 'hi': 'स्रोत', 'ja': '出典'}
D = json.load(open('durum.json', encoding='utf-8'))
data = {x['sid']: x for x in json.load(open('data.json', encoding='utf-8'))}
KUTU = re.compile(r'\n?<div class="kapali[^"]*"[^>]*>.*?</div>', re.S)
CRUMB = re.compile(r'(<div class="crumb">.*?</div>)', re.S)
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)

def kutu(sid, e, L):
    d = e['d']; n = (e.get('not') or {}).get(L) or (e.get('not') or {}).get('en') or (e.get('not') or {}).get('tr') or ''
    k = e.get('k', ''); t = e.get('t', '')
    alt = f'{SK[L]}: {t}' + (f' · <a href="{html.escape(k)}" target="_blank" rel="noopener">{KY[L]}</a>' if k else '')
    return (f'<div class="kapali durum-{d}" role="alert" data-durum="{sid}">⚠️ <b>{ET[d][L]}</b>' + (f': {html.escape(n)}' if n else '') +
            f' <small class="durum-alt">{alt}</small></div>')

def sss_indeks(s):
    for b in LD.findall(s):
        j = json.loads(b); j = j if isinstance(j, list) else [j]
        for o in j:
            if o.get('@type') == 'FAQPage':
                ad = [q['name'] for q in o['mainEntity']]
                return [i for i, n in enumerate(ad) if 'ne kadar sürede gezilir' in n or 'MüzeKart geçerli' in n], len(ad)
    return [], 0

def sss_cikar(s, idx, N):
    if not idx: return s
    tamam = [False]
    def f(m):
        j = json.loads(m.group(1)); lst = j if isinstance(j, list) else [j]
        for o in lst:
            if o.get('@type') == 'FAQPage' and len(o['mainEntity']) == N:
                for i in sorted(idx, reverse=True): del o['mainEntity'][i]
                tamam[0] = True
        return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
    s2 = LD.sub(f, s)
    a = s2.find('<section class="box faq" id="sss">'); e = s2.find('</section>', a)
    if not tamam[0] or a < 0: return s
    sec = s2[a:e]; ds = list(re.finditer(r'<details>.*?</details>', sec, re.S))
    if len(ds) != N: return s
    for i in sorted(idx, reverse=True): sec = sec[:ds[i].start()] + sec[ds[i].end():]
    return s2[:a] + sec + s2[e:]

degisen = 0
for sid, x in data.items():
    e = D.get(sid)
    tr_yol = f"yer/{x['slug']}.html"
    if not os.path.exists(tr_yol): continue
    tr0 = open(tr_yol, encoding='utf-8').read()
    if not e and 'class="kapali' not in tr0: continue
    idx, N = sss_indeks(tr0) if (e and e['d'] == 'kapali') else ([], 0)
    for L in LS:
        p = tr_yol if L == 'tr' else f'{L}/{tr_yol}'
        if not os.path.exists(p): continue
        s = open(p, encoding='utf-8').read(); s0 = s
        s = KUTU.sub('', s)
        s = s.replace('<a class="mksale" hidden data-durum-gizli ', '<a class="mksale" ')
        if e and e['d'] == 'kapali':
            s = s.replace('<a class="mksale" ', '<a class="mksale" hidden data-durum-gizli ')
        if e:
            s = CRUMB.sub(lambda m: m.group(1) + '\n' + kutu(sid, e, L), s, count=1)
            s = sss_cikar(s, idx, N)
        if s != s0: open(p, 'w', encoding='utf-8').write(s); degisen += 1
print('durum_uygula:', len(D), 'kayıt ·', degisen, 'sayfa güncellendi')

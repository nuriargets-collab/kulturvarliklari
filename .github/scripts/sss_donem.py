"""Yer sayfalarındaki "hangi döneme ait?" sorusunu doğal dile çevirir (15 Ara 2026). Tekrar çalıştırmak güvenlidir.
  • Dönem "çok dönemli" ise (8 dilde): soru "hangi dönemlere ait?" olur, yanıt tek döneme bağlamaz.
  • Türkçe ve İngilizcede diğer dönemler: "X, P dönemine tarihlenir." kalıbı yerine "X için kayıtlı dönem: P."
    (ör. "Cumhuriyet (müze 2019) dönemine" gibi bozuk cümleler oluşmasın).
JSON-LD (FAQPage) ve sayfadaki görünür <details> birlikte değiştirilir."""
import os, re, json, html, glob, sys
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
Q = {  # eski soru kalıbı (X yakalanır)
 'tr': r'^(.+) hangi döneme ait\?$', 'en': r'^What period does (.+) date from\?$', 'de': r'^Aus welcher Epoche stammt (.+)\?$',
 'es': r'^¿De qué época es (.+)\?$', 'zh': r'^(.+)属于哪个时期？$', 'hi': r'^(.+) किस काल का है\?$', 'ar': r'^إلى أي حقبة يعود (.+)؟$',
 'ja': r'^(.+)はどの時代のものですか？$'}
COK = {'tr': 'Çok Dönemli', 'en': 'Multi-period', 'de': 'Mehrere Epochen', 'es': 'Varios periodos', 'zh': '多时期', 'hi': 'बहु-कालीन',
       'ar': 'متعدد الحقب', 'ja': '複数の時代'}
YENI = {
 'tr': ('{x} hangi dönemlere ait?', '{x} tek bir döneme bağlı değildir; farklı dönemlerden eser ve izler barındırır. Ayrıntılar bu sayfada anlatılır.'),
 'en': ('Which periods does {x} cover?', '{x} is not tied to a single period; it holds works and traces from several eras, described on this page.'),
 'de': ('Welche Epochen umfasst {x}?', '{x} gehört nicht zu einer einzigen Epoche; es vereint Werke und Spuren aus mehreren Zeiten, die auf dieser Seite beschrieben werden.'),
 'es': ('¿Qué épocas abarca {x}?', '{x} no pertenece a una sola época: reúne obras y huellas de varios periodos, descritos en esta página.'),
 'zh': ('{x}涵盖哪些时期？', '{x}不属于单一时期，汇集了多个时期的文物与遗迹，详见本页介绍。'),
 'hi': ('{x} किन कालों से जुड़ा है?', '{x} किसी एक काल तक सीमित नहीं है; इसमें कई कालों की कृतियाँ और निशान हैं, जिनका वर्णन इस पृष्ठ पर है।'),
 'ar': ('ما الحقب التي يغطيها {x}؟', 'لا يرتبط {x} بحقبة واحدة؛ فهو يضم أعمالًا وآثارًا من حقب متعددة موصوفة في هذه الصفحة.'),
 'ja': ('{x}はどの時代にわたりますか？', '{x}は一つの時代に限られず、複数の時代の作品や痕跡を伝えています。詳しくはこのページで紹介しています。')}
GENEL = {'tr': (r'^(.+), (.+) dönemine tarihlenir\.$', '{x} için kayıtlı dönem: {p}.'),
         'en': (r'^(.+) dates from the (.+) period\.$', 'Recorded period for {x}: {p}.')}

def gorunur(s, eq, ea, nq, na):
    """<summary>eski soru</summary><p>…</p> → yeni soru/yanıt (yanıttaki yumuşak tireler önemsenmez)."""
    es = lambda t: html.escape(t, quote=False)
    for q in {es(eq), eq, html.escape(eq).replace('&#x27;', "&#x27;"), es(eq).replace("'", '&#x27;'), es(eq).replace('"', '&quot;').replace("'", '&#x27;')}:
        k = s.find('<summary>' + q + '</summary><p>')
        if k >= 0:
            e = s.index('</p>', k)
            return s[:k] + '<summary>' + html.escape(nq) + '</summary><p>' + html.escape(na) + s[e:], True
    return s, False

say = {}; sorun = 0
for d in Q:
    for f in glob.glob('yer/*.html' if d == 'tr' else f'{d}/yer/*.html'):
        s = oku = open(f, encoding='utf-8').read(); deg = False
        for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try: j = json.loads(b)
            except Exception: continue
            for x in (j if isinstance(j, list) else [j]):
                if not isinstance(x, dict) or x.get('@type') != 'FAQPage': continue
                for it in x.get('mainEntity', []):
                    eq, ea = it.get('name', ''), it.get('acceptedAnswer', {}).get('text', '')
                    m = re.match(Q[d], eq)
                    if not m: continue
                    ad = m.group(1)
                    kalan = ea.replace(ad, '')
                    if COK[d] in kalan and '/' not in kalan and '–' not in kalan:
                        nq, na = YENI[d][0].format(x=ad), YENI[d][1].format(x=ad)
                    elif d in GENEL and re.match(GENEL[d][0], ea):
                        g = re.match(GENEL[d][0], ea); nq, na = eq, GENEL[d][1].format(x=g.group(1), p=g.group(2))
                    else: continue
                    a1, a2 = json.dumps(eq, ensure_ascii=False), json.dumps(ea, ensure_ascii=False)
                    if s.count(a1) != 1 or s.count(a2) != 1:
                        print(f'::warning::{f}: JSON-LD metni tek değil, atlandı'); sorun += 1; continue
                    s2, ok = gorunur(s, eq, ea, nq, na)
                    if not ok: print(f'::warning::{f}: görünür SSS bulunamadı, atlandı'); sorun += 1; continue
                    s = s2.replace(a1, json.dumps(nq, ensure_ascii=False)).replace(a2, json.dumps(na, ensure_ascii=False)); deg = True
        if deg:
            for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(b)
            open(f, 'w', encoding='utf-8').write(s); say[d] = say.get(d, 0) + 1
print('SSS dönem düzeltmesi:', say or 'değişiklik yok', '· atlanan', sorun)
